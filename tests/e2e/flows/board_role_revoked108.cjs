const assert = require("node:assert/strict");
const {mkdir} = require("node:fs/promises");
const {join} = require("node:path");

module.exports = async function boardRoleRevoked(browser,portal,evidence) {
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const fixture=await browser.newContext();
  const captures=[];
  const admin="browser-fixture", reviewer="review-fixture", writer="editor-fixture", reader="reader-fixture";
  async function api(resource,token,status,method="GET",data) {
    const response=await fixture.request.fetch(new URL("api/"+resource,portal).href,{
      method,data,headers:{Authorization:"Bearer "+token},
    });
    assert.equal(response.status(),status,method+" "+resource);
    return response.json();
  }
  async function capture(page,id) {
    if (!evidence) return;
    assert.doesNotMatch(await page.locator("body").innerText(),
      /(?:browser|reader|review|login)-fixture|[\w.+-]+@[\w.-]+\.[a-z]{2,}|Bearer\s+\S+/i);
    await mkdir(evidence,{recursive:true});
    await page.screenshot({path:join(evidence,id+".png"),animations:"disabled"});
    captures.push(id);
  }
  try {
    for (const width of [390,1280]) {
      const group={kind:"プロジェクト",name:"合成・承認担当交代 "+width,leaders:["reviewer"],members:["writer"]};
      const project=await api("groups",admin,201,"POST",group);
      const doc=await api("documents",writer,201,"POST",{project:project.id});
      const resource="documents/"+doc.id;
      const title="合成・所属変更の承認 "+width;
      const revise=(expected,text)=>api(resource+"/revisions",writer,201,"POST",
        {title,expected,sections:[{heading:"手順",text}]});
      const base=await revise(doc.sequence,"合成・公開済みの手順");
      const configured=await api(resource+"/settings",writer,200,"PUT",{
        project:project.id,expected:base.sequence,steps:["project_leader"],access_steps:["project_leader"],
      });
      const access=await api(resource+"/access-requests",reader,201,"POST");
      const pending=await revise(configured.sequence,"合成・申請した手順");
      assert.equal(pending.published,base.published);
      const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:width===390?844:900}});
      try {
        await context.addInitScript(token=>localStorage.setItem("access",token),reviewer);
        const publication=await context.newPage(), reviewAccess=await context.newPage();
        function address(kind) {
          return new URL("#/activity-history?"+new URLSearchParams({board:kind,pending:"1"}),portal).href;
        }
        async function open(page,kind,id,label) {
          await page.goto(address(kind));
          const card=page.locator('[data-ticket="'+id+'"]');
          const link=card.getByRole("link",{name:title,exact:true});
          const category=page.getByRole("navigation",{name:"タスクの絞り込み"}).getByRole("link",{name:new RegExp("^"+kind+"（")});
          await category.waitFor();
          const count=await category.innerText();
          const total=Number(count.match(/（(\d+)）/)[1]);
          let index=1;
          while (await link.count()===0 && index<Math.ceil(total/10)) {
            const next=page.getByRole("navigation",{name:"タスクのページ"}).getByRole("link",{name:String(++index),exact:true});
            await next.press("Enter");
            await next.and(page.locator('[aria-current="page"]')).waitFor();
          }
          await link.waitFor();
          const board=page.url();
          const returned=index>Math.max(1,Math.ceil((total-(kind==="閲覧承認"?1:0))/10))
            ? new URL("#/activity-history?"+new URLSearchParams({board:kind,pending:"1",...(index>2?{p:String(index-1)}:{})}),portal).href : board;
          await link.press("Enter");
          const vote=page.getByRole("button",{name:label,exact:true});
          await vote.waitFor();
          assert.equal(new URL(await page.getByRole("link",{name:"タスク一覧へ戻る",exact:true}).getAttribute("href"),portal).href,board);
          return {page,vote,board,returned,card,link,count,kind};
        }
        const pub=await open(publication,"公開承認",doc.id,"この版を承認");
        const grant=await open(reviewAccess,"閲覧承認",access.id,"閲覧を承認");
        // 確認画面を開いたまま、担当リーダーだけを変更する。文書と申請の世代は変えない。
        const transferred=await api("groups/"+project.id,admin,200,"PUT",{
          ...group,expected:project.generation,leaders:["writer"],members:["reviewer"],
        });
        assert.equal(transferred.generation,project.generation+1);
        const fresh=await api(resource+"?workspace=true",reviewer,200);
        assert.equal(fresh.settings.sequence,pending.sequence);
        assert.equal(fresh.id,pending.draft);
        assert.equal(fresh.progress.can_vote,false);
        const currentGrant=(await api("access-requests",reader,200)).find(row=>row.id===access.id);
        assert.equal(currentGrant.generation,access.generation);
        assert.equal(currentGrant.status,"承認待ち");

        async function rejectAndReturn(target,endpoint,expected) {
          const {page,vote,returned,kind}=target;
          assert.ok(await vote.isEnabled(),"実画面には担当変更前の操作が残っている状態を再現");
          const received=page.waitForResponse(res=>new URL(res.url()).pathname==="/api/"+endpoint &&
            res.request().method()==="POST");
          if (width===1280) {
            // 投票の403は実API、直後の一覧再取得の失敗だけを合成し、旧操作を無効にすることを確認する。
            await page.route("**/api/inquiry-threads",route=>route.fulfill({
              status:503,json:{detail:"合成・タスク一覧を取得できません。"},
            }),{times:1});
          }
          await vote.press("Enter");
          const response=await received;
          assert.equal(response.status(),403,"[board-role-revoked-403] 世代は同じだが担当者の権限が失効した");
          assert.equal(response.request().postDataJSON().expected,expected);
          if (width===1280) {
            await page.getByRole("alert").filter({hasText:"合成・タスク一覧を取得できません。"}).waitFor();
            assert.equal(await vote.count(),0,"[board-role-revoked-no-retry] 一覧取得失敗でも古い承認操作は残さない");
            await page.getByRole("link",{name:"タスク一覧へ戻る",exact:true}).press("Enter");
          }
          await page.waitForURL(returned,{timeout:6000}).catch(async cause=>{
            throw new Error("[board-role-revoked-return] "+kind+"：権限が失効したら元のタスク一覧に戻り、古い承認操作を残さない（旧操作："+await vote.count()+"件）",{cause});
          });
          await page.getByRole("heading",{name:"承認待ち",exact:true}).waitFor();
          if (width===390) await page.getByText("承認権限が変わりました。最新の承認状況を表示しました。",{exact:true}).waitFor();
          assert.equal(await vote.count(),0);
          assert.equal(await page.getByRole("navigation",{name:"タスクの絞り込み"}).getByRole("link",{name:new RegExp("^"+kind+"（")}).getAttribute("aria-current"),"page");
          assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
        }
        const outcomes = await Promise.allSettled([
          rejectAndReturn(pub,resource+"/votes",pending.sequence),
          rejectAndReturn(grant,"access-requests/"+access.id+"/votes",access.generation),
        ]);
        const failures = outcomes.filter(outcome=>outcome.status==="rejected").map(outcome=>outcome.reason);
        if (failures.length) throw new AggregateError(failures,failures.map(error=>error.message).join("\n"));
        await pub.card.getByText("担当者の決定を待つ",{exact:true}).waitFor();
        assert.equal(await pub.link.evaluate(el=>el===document.activeElement),true,"[board-role-return-focus] 同じカードに戻る");
        assert.equal(await publication.getByRole("navigation",{name:"タスクの絞り込み"}).getByRole("link",{name:new RegExp("^公開承認（")}).innerText(),pub.count);
        await capture(publication,"108-publication-role-lost-"+width);
        await pub.link.press("Enter");
        await publication.getByRole("complementary",{name:"承認状況"}).waitFor();
        assert.equal(await pub.vote.count(),0);
        await publication.getByRole("link",{name:"タスク一覧へ戻る",exact:true}).press("Enter");
        await publication.waitForURL(pub.board);

        await grant.card.waitFor({state:"detached"});
        assert.equal(await reviewAccess.locator("article h1").evaluate(el=>el===document.activeElement),true,
          "[board-role-return-heading] 開いたカードが対象外なら一覧見出しに戻る");
        const before=Number(grant.count.match(/（(\d+)）/)[1]);
        await reviewAccess.getByRole("navigation",{name:"タスクの絞り込み"})
          .getByRole("link",{name:"閲覧承認（"+(before-1)+"）",exact:true}).waitFor();
        await capture(reviewAccess,"108-access-role-lost-"+width);

        const unchanged=await api(resource+"?workspace=true",writer,200);
        assert.equal(unchanged.id,pending.draft);
        assert.equal(unchanged.settings.published,base.published);
        assert.equal(unchanged.settings.sequence,pending.sequence);
        assert.equal(unchanged.progress.status,"承認待ち");
        assert.equal(unchanged.progress.can_vote,false,"執筆者は担当になっても自己承認できない");
        const stillWaiting=(await api("access-requests",reader,200)).find(row=>row.id===access.id);
        assert.deepEqual([stillWaiting.status,stillWaiting.generation,stillWaiting.votes],
          ["承認待ち",access.generation,[]]);
      } finally {
        await context.close();
      }
    }
    return captures;
  } finally { await fixture.close(); }
};

if(require.main===module) (async()=>{
  const browser=await require("playwright").chromium.launch();
  try {
    await module.exports(browser,"http://127.0.0.1:"+process.env.FUMITSUGI_TEST_PORT+"/",process.env.FUMITSUGI_BOARD_EVIDENCE_DIR);
  } finally {
    await browser.close();
  }
})().catch(error=>{console.error(error);process.exitCode=1;});
