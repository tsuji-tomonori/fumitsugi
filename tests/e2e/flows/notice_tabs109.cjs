const assert = require("node:assert/strict");
const {mkdir} = require("node:fs/promises");
const {join} = require("node:path");

module.exports = async function noticeTabs(browser, portal, evidence, guideCapture) {
  assert.equal(new URL(portal).hostname, "127.0.0.1");
  const reviewer = await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:900}});
  const reader = await browser.newContext({locale:"ja-JP",viewport:{width:390,height:844}});
  const bulletin = "合成・タブ間で共有する連絡";
  const pending = "合成・既読でも残る承認";
  try {
    async function call(token, route, data) {
      const res = await reviewer.request.fetch(new URL("api/"+route,portal).href,{
        method:data?"POST":"GET", data, headers:{Authorization:"Bearer "+token},
      });
      assert.ok(res.ok(), route);
      return res.json();
    }
    const owner = "browser-fixture", first = "review-fixture", other = "reader-fixture";
    const group = await call(owner,"groups",{
      kind:"部署",name:"合成・タブ間の通知",leaders:["browser-user"],members:["reviewer","reader"],
    });
    const data = {target:group.id,title:bulletin,nonce:"synthetic-notice-tabs"};
    const preview = await call(owner,"bulletins",data);
    assert.equal(preview.sent,false);
    assert.equal((await call(owner,"bulletins",{...data,receipt:preview.receipt})).sent,true);
    const project = await call(owner,"groups",{
      kind:"プロジェクト",name:"合成・二つ目のタブの承認",leaders:["writer"],members:["reviewer"],
    });
    const steps = ["person/reviewer"];
    const doc = await call("editor-fixture","documents",{project:project.id,steps});
    await call("editor-fixture","documents/"+doc.id+"/revisions",{
      title:pending,expected:doc.sequence,expected_route:steps,
      sections:[{heading:"作業",text:"合成データの承認待ちを確認します。"}],
    });
    const [initial, secondInitial] = await Promise.all([call(first,"messages"),call(other,"messages")]);
    assert.ok(initial.items.some(item=>item.title===pending && item.action && !item.read));
    assert.ok(secondInitial.items.some(item=>item.title===bulletin && !item.read));
    for (const [context, token] of [[reviewer,first],[reader,other]]) {
      await context.addInitScript(value=>{
        if (localStorage.getItem("access")!==value) localStorage.setItem("access",value);
      },token);
    }
    const primary = await reviewer.newPage(), companion = await reviewer.newPage(), isolated = await reader.newPage();
    for (const page of [primary,companion,isolated]) {
      await page.goto(portal);
      await page.getByRole("link",{name:"公開通知を開く",exact:true}).click();
      await page.getByRole("heading",{name:"公開通知",exact:true}).waitFor();
    }
    const count = page=>page.locator("#notice-count");
    const counter = (page,text)=>count(page).and(page.getByText(text,{exact:true}));
    const row = (page,title)=>page.locator(".entry").filter({has:page.locator("strong").filter({hasText:title})});
    const label = (unread, tasks)=>`未読 ${unread}件　要対応 ${tasks}件`;
    const unread = (page,title)=>row(page,title).getByRole("button",{name:"既読にする",exact:true});
    await counter(companion,label(initial.unread,initial.pending)).waitFor();
    await unread(companion,bulletin).waitFor();
    await unread(isolated,bulletin).waitFor();

    // ヘッドレス環境のウィンドウ切替の差を避け、別タブそのものは残して可視状態だけを切り替える。
    async function visibility(hidden) {
      await companion.evaluate(value=>{
        Object.defineProperty(document,"hidden",{configurable:true,value});
        document.dispatchEvent(new Event("visibilitychange"));
      },hidden);
    }
    await visibility(true);
    assert.equal(await count(companion).count(),0,"[notice-tab-hides-stale] 非表示中は以前の件数を残さない");
    for (const title of [bulletin,pending]) {
      await unread(primary,title).press("Enter");
      await row(primary,title).getByText("既読",{exact:true}).waitFor();
    }
    const response = companion.waitForResponse(res=>new URL(res.url()).pathname==="/api/messages" &&
      res.request().method()==="GET",{timeout:8000}).catch(()=>null);
    await visibility(false);
    const refreshed = await response;
    assert.ok(refreshed?.ok(),"[notice-tab-refetch] 表示に戻ったタブは最新の通知を取り直す");
    const twoRead = label(initial.unread-2,initial.pending);
    await counter(primary,twoRead).waitFor();
    await counter(companion,twoRead).waitFor();
    assert.equal(await unread(companion,bulletin).count(),0,"[notice-tab-same-user] 同じ利用者の別タブで既読になる");
    assert.equal(await row(companion,pending).getByRole("link",{name:"対応する",exact:true}).count(),1,
      "[notice-tab-pending-retained] 既読にしても未対応の承認を残す");
    await isolated.reload();
    await unread(isolated,bulletin).waitFor();
    const independent = label(secondInitial.unread,secondInitial.pending);
    await counter(isolated,independent).waitFor();
    assert.equal(await row(isolated,pending).count(),0,"[notice-tab-other-user] 別人の一覧に担当外の件名を出さない");
    await row(primary,pending).getByRole("link",{name:"対応する",exact:true}).click();
    await primary.getByRole("heading",{name:"自分のタスク",exact:true}).waitFor();
    // 「すべて」は問い合わせ・閲覧承認も先に含め、1ページ10件で表示する。
    const work = await call(first,"documents?workspace=true");
    const approvals = work.filter(item=>item.progress && item.applicant);
    const position = approvals.findIndex(item=>item.id===doc.id);
    assert.ok(position>=0,"[notice-link-workspace-id]");
    assert.equal(approvals[position].title,pending,"[notice-link-workspace-title]");
    assert.equal(approvals[position].progress.status,"承認待ち","[notice-link-workspace-status]");
    const filters = primary.getByRole("navigation",{name:"タスクの絞り込み"});
    const publication = filters.getByRole("link",{name:/^公開承認（/});
    await publication.click();
    await publication.and(primary.locator('[aria-current="page"]')).waitFor();
    const expectedPage = Math.floor(position/10)+1;
    const pagination = primary.getByRole("navigation",{name:"タスクのページ"});
    for (let number=2; number<=expectedPage; number++) {
      const next = pagination.getByRole("link",{name:String(number),exact:true});
      await next.click();
      await next.and(primary.locator('[aria-current="page"]')).waitFor();
    }
    const target = primary.locator(`[data-ticket="${doc.id}"]`);
    await target.getByRole("link",{name:pending,exact:true}).waitFor();
    await target.getByRole("heading",{name:"公開承認 ・ 承認待ち",exact:true}).waitFor();
    if (!evidence) return [];
    await mkdir(evidence,{recursive:true});
    const id = "109-notice-tab-read";
    if(guideCapture) {
      await guideCapture(companion,"109-notice-tab-read",row(companion,pending));
      return [];
    }
    await companion.screenshot({path:join(evidence,id+".png"),animations:"disabled"});
    return [id];
  } finally {
    await Promise.all([reviewer.close(),reader.close()]);
  }
};
