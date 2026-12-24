const assert = require("node:assert/strict");
const {chromium} = require("playwright");
const {mkdir} = require("node:fs/promises");
const {join} = require("node:path");

async function boardStatus(principal, origin, evidence) {
  assert.equal(new URL(origin).hostname, "127.0.0.1");
  const operator="review-fixture", writer="editor-fixture", reader="reader-fixture";
  const fixture=await principal.newContext();
  const captures=[];
  async function api(path, actor, {method="GET", data, headers={}, status=200}={}) {
    const result=await fixture.request.fetch(new URL("api/"+path,origin).href,{
      method,data,headers:{...headers,Authorization:"Bearer "+actor},
    });
    assert.equal(result.status(),status,method+" "+path+" "+await result.text());
    return result.json();
  }
  const create=(path,actor,data,headers)=>api(path,actor,{method:"POST",data,headers,status:201});
  const change=(path,actor,data)=>api(path,actor,{method:"POST",data});
  const address=(kind="すべて", opt={})=>new URL("#/activity-history?"+new URLSearchParams({board:kind,...opt}),origin).href;
  const title="合成・閲覧の判断";
  const pendingTitle="合成・公開の判断";
  async function existing() {
    const [threads,access,work]=await Promise.all([
      api("inquiry-threads",operator),api("access-requests",operator),api("documents?workspace=true",operator),
    ]);
    const publication=work.filter(row=>row.progress && row.applicant);
    return {
      inquiry:threads.length,access:access.length,publication:publication.length,
      pending:access.filter(row=>row.status==="承認待ち").length+
        publication.filter(row=>row.progress.status==="承認待ち").length,
    };
  }
  async function capture(page, card, key) {
    if (!evidence) return;
    assert.doesNotMatch(await page.locator("body").innerText(),
      /(?:browser|reader|review|login)-fixture|[\w.+-]+@[\w.-]+\.[a-z]{2,}|Bearer\s+\S+/i);
    await mkdir(evidence,{recursive:true});
    await card.scrollIntoViewIfNeeded();
    await page.screenshot({path:join(evidence,key+".png"),animations:"disabled"});
    captures.push(key);
  }
  try {
    const before=await existing();
    const audience=await create("groups","browser-fixture",{kind:"プロジェクト",name:"合成・閲覧範囲",leaders:["writer"],members:["reader","reviewer"]});
    const project=await create("groups","browser-fixture",{kind:"プロジェクト",name:"合成・執筆範囲",leaders:["writer"],viewers:[audience.id]});
    const steps=["person/reviewer"];
    const settings={project:project.id,steps,access_steps:steps,viewers:[audience.id]};
    async function revision(name) {
      const doc=await create("documents",writer,settings);
      const path="documents/"+doc.id;
      const version=await create(path+"/revisions",writer,{title:name,expected:doc.sequence,expected_route:steps,
        sections:[{heading:"資料",text:"合成データ。"}]});
      assert.ok(version.draft && !version.published);
      return [doc.id, path, version];
    }
    const [, pub, draft]=await revision(title);
    const published=await change(pub+"/votes",operator,{revision:draft.draft,accept:true,expected:draft.sequence});
    assert.equal(published.published,draft.draft);
    const access=await create(pub+"/access-requests",reader);
    const [publishId]=await revision(pendingTitle);
    const tickets=[];
    for(let idx=0; idx<10; idx++) {
      const receipt=await change("answers",reader,{query:"合成・同一時点の件数 "+idx});
      const ticket=await api("activity/"+receipt.request_id+"/inquiries",reader,{
        method:"POST",headers:{"X-Fumitsugi-Answer":receipt.inquiry_proof},
      });
      tickets.push(ticket.id);
    }
    const context=await principal.newContext({locale:"ja-JP",viewport:{width:390,height:844}});
    async function category(page,kind,count) {
      const menu=page.getByRole("navigation",{name:"タスクの絞り込み"});
      await menu.getByRole("link",{name:kind+"（"+count+"）",exact:true}).waitFor();
      return menu.getByRole("link",{name:kind+"（"+count+"）",exact:true});
    }
    const card=(page,id)=>page.locator('[data-ticket="'+id+'"]');
    async function visible(page) {
      await page.getByRole("navigation",{name:"タスクの絞り込み"}).waitFor();
      assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
      return page.locator("[data-ticket]").evaluateAll(nodes=>nodes.map(node=>node.dataset.ticket));
    }
    try {
      await context.addInitScript(t=>localStorage.setItem("access",t),operator);
      const page=await context.newPage();
      await page.goto(address());

      const totals={問い合わせ:before.inquiry+10,閲覧承認:before.access+1,公開承認:before.publication+1};
      const all=Object.values(totals).reduce((sum,n)=>sum+n,0);
      assert.ok(all>10);
      await category(page,"すべて",all);
      for (const [kind,count] of Object.entries(totals)) await category(page,kind,count);
      const collected=new Set();
      for (let index=1; index<=Math.ceil(all/10); index++) {
        if (index>1) {
          const pager=page.getByRole("navigation",{name:"タスクのページ"});
          const next=pager.getByRole("link",{name:String(index),exact:true});
          await next.click();
          await next.and(pager.locator('[aria-current="page"]')).waitFor();
          assert.equal(page.url(),address("すべて",{p:String(index)}));
        }
        const rows=await visible(page);
        assert.equal(rows.length,Math.min(10,all-10*(index-1)));
        for (const key of rows) {
          assert.ok(!collected.has(key),"同じ依頼を複数ページに重複して表示しない");
          collected.add(key);
        }
      }
      assert.equal(collected.size,all);
      for (const key of [...tickets,access.id,publishId]) assert.ok(collected.has(key));
      await page.goto(address("すべて",{pending:"1"}));
      await category(page,"すべて",before.pending+2);
      const empty=await category(page,"問い合わせ",0);
      await empty.click();
      await page.getByText("該当するタスクはありません。",{exact:true}).waitFor();
      assert.deepEqual(await visible(page),[]);
      await page.goto(address("閲覧承認"));
      const valid=card(page,access.id);
      const link=valid.getByRole("link",{name:title,exact:true});
      await link.waitFor();
      assert.match(await valid.innerText(),/申請者\s+reader\s+担当\s+reviewer/);
      assert.match(await valid.innerText(),/受付.*経過/s);
      await link.press("Enter");
      await page.getByRole("button",{name:"閲覧を承認",exact:true}).waitFor();
      const back=page.getByRole("link",{name:"タスク一覧へ戻る",exact:true});
      assert.equal(new URL(await back.getAttribute("href"),origin).href,address("閲覧承認"));
      await back.press("Enter");
      await link.waitFor();
      assert.ok(await link.evaluate(node=>node===document.activeElement));
      await link.press("Enter");
      const vote=page.getByRole("button",{name:"閲覧を承認",exact:true});
      await vote.waitFor();
      const decision=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/access-requests/"+access.id+"/votes" &&
        r.request().method()==="POST");
      await vote.press("Enter");
      const reply=await decision;
      assert.equal(reply.status(),200);
      const accepted=await reply.json();
      assert.equal(accepted.generation,access.generation+1);
      await page.waitForURL(address("閲覧承認"));
      await valid.getByRole("heading",{name:"閲覧承認 ・ 承認済み",exact:true}).waitFor();
      const revoked=await change("access-requests/"+access.id+"/revocation",writer,{expected:accepted.generation});
      assert.equal(revoked.status,"取消済み");
      await page.reload();
      await valid.getByRole("heading",{name:"閲覧承認 ・ 取消済み",exact:true}).waitFor();
      assert.equal(await link.count(),0,"[board-expired-link] 取り消し済みカードに開けない承認リンクを残さない");
      await valid.getByText(title,{exact:true}).waitFor();
      assert.equal(await valid.getByText("処理結果を確認",{exact:true}).count(),0);
      await category(page,"閲覧承認",totals.閲覧承認);
      assert.equal(await valid.getByRole("button",{name:"閲覧を承認",exact:true}).count(),0);
      await capture(page,valid,"108-access-revoked-board");

      const resubmitted=await create(pub+"/access-requests",reader);
      assert.equal(resubmitted.id,access.id);
      assert.equal(resubmitted.status,"承認待ち");
      await page.reload();
      await link.waitFor();
      const updated=await api(pub+"/settings",writer,{method:"PUT",data:{
        ...settings,expected:published.sequence,access_steps:[...steps,"project_leader"],
      }});
      assert.equal(updated.sequence,published.sequence+1);
      await page.reload();
      await valid.getByRole("heading",{name:"閲覧承認 ・ 再申請が必要",exact:true}).waitFor();
      assert.equal(await link.count(),0,"[board-expired-link] 前の承認経路を開くリンクは残さない");
      await valid.getByText(title,{exact:true}).waitFor();
      await category(page,"閲覧承認",totals.閲覧承認);
      await capture(page,valid,"108-access-review-changed-board");
    } finally { await context.close(); }
    const other=await principal.newContext({locale:"ja-JP",viewport:{width:390,height:844}});
    try {
      await other.addCookies([{name:"fixture_second_account",value:"1",url:origin}]);
      const page=await other.newPage();
      await page.goto(address());
      await page.getByRole("button",{name:"社内アカウントでログイン",exact:true}).click();
      await category(page,"すべて",0);
      await page.getByText("該当するタスクはありません。",{exact:true}).waitFor();
      assert.deepEqual(await visible(page),[]);
    } finally { await other.close(); }
    captures.push(...await require("./board_role_revoked108.cjs")(principal,origin,evidence));
    captures.push(...await require("./board_stale_actions108.cjs")(principal,origin,evidence));
    return captures;
  } finally { await fixture.close(); }
}
if(require.main===module) (async()=>{
  const browser=await chromium.launch();
  try { await boardStatus(browser,"http://127.0.0.1:"+process.env.FUMITSUGI_TEST_PORT+"/",process.env.FUMITSUGI_BOARD_EVIDENCE_DIR); }
  finally { await browser.close(); }
})().catch(e=>{console.error(e);process.exitCode=1;});
module.exports=boardStatus;
