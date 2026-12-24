const assert = require("node:assert/strict");
const {mkdir} = require("node:fs/promises");
const {join} = require("node:path");

module.exports = async function boardStaleActions(browser,portal,evidence) {
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const fixture=await browser.newContext();
  const writer="editor-fixture", reviewer="review-fixture", reader="reader-fixture";
  const captures=[];
  async function api(path,token,status,method="GET",data) {
    const reply=await fixture.request.fetch(new URL("api/"+path,portal).href,{method,data,headers:{Authorization:"Bearer "+token}});
    assert.equal(reply.status(),status,path+" "+await reply.text());
    return reply.json();
  }
  try {
    const audience=await api("groups","browser-fixture",201,"POST",{
      kind:"プロジェクト",name:"合成・申請競合の閲覧範囲",leaders:["writer"],members:["reader","reviewer"],
    });
    const project=await api("groups","browser-fixture",201,"POST",{
      kind:"プロジェクト",name:"合成・申請の確定競合",leaders:["writer","reviewer"],viewers:[audience.id],
    });
    const doc=await api("documents",writer,201,"POST",{
      project:project.id,steps:["person/reviewer"],access_steps:["person/reviewer"],viewers:[audience.id],
    });
    const resource="documents/"+doc.id, title="合成・先に確定した申請";
    const proposed=await api(resource+"/revisions",writer,201,"POST",{
      title,expected:doc.sequence,sections:[{heading:"確認",text:"合成の本文。"}],
    });
    const width=390;
    function address(kind,pending) {
      const options={board:kind,...(pending?{pending:"1"}:{})};
      return new URL("#/activity-history?"+new URLSearchParams(options),portal).href;
    }
    async function actor(token,kind,id,label,pending=true,revoke=false) {
      const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:844}});
      try {
        await context.addInitScript(t=>localStorage.setItem("access",t),token);
        const page=await context.newPage();
        await page.goto(address(kind,pending));
        const category=page.getByRole("navigation",{name:"タスクの絞り込み"}).getByRole("link",{name:new RegExp("^"+kind+"（")});
        await category.waitFor();
        const before=Number((await category.innerText()).match(/（(\d+)）/)[1]);
        const card=page.locator('[data-ticket="'+id+'"]');
        const link=card.getByRole("link",{name:title,exact:true});
        let index=1;
        while(await link.count()===0 && index<Math.ceil(before/10)) {
          const next=page.getByRole("navigation",{name:"タスクのページ"}).getByRole("link",{name:String(++index),exact:true});
          await next.press("Enter");
          await next.and(page.locator('[aria-current="page"]')).waitFor();
        }
        await link.waitFor();
        const board=page.url(), last=Math.max(1,Math.ceil((before-1)/10));
        const returned=index>last ? new URL("#/activity-history?"+new URLSearchParams({
          board:kind,...(pending?{pending:"1"}:{}),...(last>1?{p:String(last)}:{}),
        }),portal).href : board;
        await link.press("Enter");
        if (revoke) await page.getByText("閲覧承認の取消",{exact:true}).click();
        const action=page.getByRole("button",{name:label,exact:true});
        await action.waitFor();
        return {context,page,action,kind,card,category,before,board,returned};
      } catch (error) { await context.close(); throw error; }
    }
    async function rejectAndReturn(view,path,expected,screen,{refreshFailed=false}={}) {
      const {page,action,returned,card,category,before}=view;
      const received=page.waitForResponse(reply=>new URL(reply.url()).pathname==="/api/"+path &&
        reply.request().method()==="POST");
      if (refreshFailed) {
        await page.route("**/api/inquiry-threads",route=>route.fulfill({
          status:503,json:{detail:"合成・一覧再取得失敗"},
        }),{times:1});
      }
      await action.press("Enter");
      const denied=await received;
      assert.equal(denied.status(),409,"[board-stale-action-409] 先に正当な操作が確定した後の古い操作は拒否");
      assert.deepEqual(denied.request().postDataJSON(),{expected});
      if (refreshFailed) {
        await page.getByRole("alert").filter({hasText:"合成・一覧再取得失敗"}).waitFor({timeout:5000}).catch(async cause=>{throw new Error("[board-stale-action-refresh] "+screen+"：再取得なし、表示中旧操作数 "+await action.count(),{cause});});
        assert.equal(await action.count(),0,"[board-stale-action-fail-closed] 再取得失敗でも旧操作を残さない");
        await page.getByRole("link",{name:"タスク一覧へ戻る",exact:true}).press("Enter");
      }
      await page.waitForURL(returned,{timeout:6000}).catch(async cause=>{
        throw new Error("[board-stale-action-return] "+screen+"：競合後に一覧へ戻らず旧操作 "+await action.count()+" 件",{cause});
      });
      await category.waitFor();
      await category.filter({hasText:"（"+(before-1)+"）"}).waitFor();
      assert.equal(await action.count(),0);
      assert.equal(await page.getByRole("button",{name:"この版を承認",exact:true}).count(),0);
      await card.waitFor({state:"detached"});
      assert.equal(await page.locator("article h1").evaluate(el=>el===document.activeElement),true,
        "[board-stale-action-focus] 消えたカードから一覧見出しへ戻る");
      assert.equal(await category.getAttribute("aria-current"),"page");
      assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
      if (evidence) {
        assert.doesNotMatch(await page.locator("body").innerText(),/(?:browser|reader|review|login)-fixture|[\w.+-]+@[\w.-]+\.[a-z]{2,}|Bearer\s+\S+/i);
        await mkdir(evidence,{recursive:true});
        await page.screenshot({path:join(evidence,screen+".png"),animations:"disabled"});
        captures.push(screen);
      }
    }

    const publication=await actor(writer,"公開承認",doc.id,"公開申請を取り下げる");
    try {
      const released=await api(resource+"/votes",reviewer,200,"POST",{
        expected:proposed.sequence,revision:proposed.draft,accept:true,
      });
      assert.equal(released.published,proposed.draft);
      await rejectAndReturn(publication,resource+"/withdrawal",proposed.sequence,"108-stale-publication-withdraw");
      const unchanged=await api(resource+"?workspace=true",writer,200);
      assert.equal(unchanged.settings.sequence,released.sequence);
      assert.equal(unchanged.settings.published,released.published);
    } finally { await publication.context.close(); }

    const grant=await api(resource+"/access-requests",reader,201,"POST");
    const withdrawing=await actor(reader,"閲覧承認",grant.id,"閲覧申請を取り下げる");
    let approved;
    try {
      approved=await api("access-requests/"+grant.id+"/votes",reviewer,200,"POST",{expected:grant.generation,accept:true});
      assert.equal(approved.status,"承認済み");
      await rejectAndReturn(withdrawing,"access-requests/"+grant.id+"/withdrawal",grant.generation,"108-stale-access-withdraw");
      const unchanged=(await api("access-requests",reader,200)).find(row=>row.id===grant.id);
      assert.equal(unchanged.generation,approved.generation);
      assert.equal(unchanged.status,"承認済み");
    } finally { await withdrawing.context.close(); }

    const revoking=await actor(writer,"閲覧承認",grant.id,"取消を確定",false,true);
    try {
      const revoked=await api("access-requests/"+grant.id+"/revocation",reviewer,200,"POST",{expected:approved.generation});
      assert.equal(revoked.status,"取消済み");
      await rejectAndReturn(revoking,"access-requests/"+grant.id+"/revocation",approved.generation,"108-stale-access-revoke",{refreshFailed:true});
      const unchanged=(await api("access-requests",reader,200)).find(row=>row.id===grant.id);
      assert.equal(unchanged.generation,revoked.generation);
      assert.equal(unchanged.status,"取消済み");
      await api(resource,reader,404);
    } finally { await revoking.context.close(); }
    return captures;
  } finally { await fixture.close(); }
};

if(require.main===module) (async()=>{
  const browser=await require("playwright").chromium.launch();
  try { await module.exports(browser,"http://127.0.0.1:"+process.env.FUMITSUGI_TEST_PORT+"/",process.env.FUMITSUGI_BOARD_EVIDENCE_DIR); }
  finally { await browser.close(); }
})().catch(e=>{console.error(e);process.exitCode=1;});
