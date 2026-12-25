const assert = require("node:assert/strict");
const {mkdir} = require("node:fs/promises");
const {join} = require("node:path");
const {submitPublication} = require("./publication145.cjs");

const title = "出張資料の取り込み再試行（合成）";
const sourceName = title+".md";
const stable = "旅費精算書.xlsx";
const transient = "旅程表.xlsx";
const replaced = "承認用の一覧.xlsx";
const MIME_XLSX = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet";
const failure = transient+"：読み込めません。再試行するか、このファイルを選び直してください。";
const truncated = replaced+"：サイズが選択時と異なります。このファイルを選び直してください。";

async function capture(page, name) {
  const dir = process.env.FUMITSUGI_INTAKE_RETRY_EVIDENCE_DIR;
  if (!dir) return;
  assert.doesNotMatch(await page.locator("body").innerText(),/[\w.+-]+@[\w.-]+\.[a-z]{2,}|Bearer\s+\S+/i);
  await mkdir(dir,{recursive:true});
  await page.locator("article").screenshot({path:join(dir,name+".png"),animations:"disabled"});
}

/** 読み込めない添付だけを再試行し、残りの入力とバイト列を保って一つの文書を保存できる。 */
async function intakeRetry(browser, origin, workbook) {
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const context = await browser.newContext({
    locale:"ja-JP",viewport:{width:390,height:844},isMobile:true,hasTouch:true,
  });
  try {
    const page = await context.newPage();
    page.setDefaultTimeout(25000);
    await context.addInitScript(names=>{
      localStorage.setItem("access","browser-fixture");
      const actual = File.prototype.arrayBuffer;
      window.intakeReads = {};
      File.prototype.arrayBuffer = async function() {
        if (!names.all.includes(this.name)) return actual.call(this);
        const reads = window.intakeReads;
        reads[this.name] = (reads[this.name] || 0) + 1;
        if (this.name===names.transient && reads[this.name]===1) {
          throw new DOMException("合成：一時的に読み込めません","NotReadableError");
        }
        const bytes = await actual.call(this);
        return this.name===names.replaced && reads[this.name]===1 ? bytes.slice(0,-1) : bytes;
      };
    },{all:[sourceName,stable,transient,replaced],transient,replaced});

    const headers = {Authorization:"Bearer browser-fixture"};
    const api = (resource, options={})=>context.request.fetch(new URL("api/"+resource,origin).href,{
      headers,...options,
    });
    const group = await api("groups",{method:"POST",data:{
      name:"取込再試行の検証",kind:"プロジェクト",leaders:["browser-user"],
    }});
    assert.equal(group.status(),201);
    const project = (await group.json()).id;
    await page.goto(new URL("#/workspace",origin).href);
    await page.locator("details.create > summary").tap();
    await page.locator("#project").selectOption(project);

    const expected = new Map([[stable,workbook(13)],[transient,workbook(14)],[replaced,workbook(16)]]);
    const selected = expected.entries();
    const source = {
      name:sourceName,mimeType:"text/markdown",buffer:Buffer.from(
        "# "+title+"\n\n## 精算手順\n明細と別紙を確認します。\n\n"+
        [...expected.keys()].map(name=>"["+name+"](./"+name+")").join("\n")+"\n"
      ),
    };
    const xlsx = (name,buffer)=>({name,mimeType:MIME_XLSX,buffer});
    const uploads = [...selected].map(([name,bytes])=>xlsx(name,name===replaced ? workbook(15) : bytes));
    const button = page.getByRole("button",{name:"取り込んで編集",exact:true});
    const chooser = page.getByLabel("ファイルを選択",{exact:true});
    const queue = page.getByLabel("選択中のファイル");
    const panel = page.locator("#import-errors");
    const status = page.locator('#operation-status[role="alert"]');
    const writes=[];
    page.on("request",request=>{
      const url = new URL(request.url());
      if (request.method()!=="GET" && url.pathname.startsWith("/api/documents")) {
        writes.push({path:url.pathname,method:request.method(),data:request.postDataJSON()});
      }
    });

    await chooser.setInputFiles([source,...uploads]);
    await button.press("Enter");
    await page.waitForFunction(()=>document.getElementById("title") ||
      document.querySelector("#import-errors li"));
    if (await page.locator("#title").isVisible()) {
      await page.getByRole("button",{name:"下書きを保存",exact:true}).tap();
      await status.waitFor();
      await capture(page,"before-generic-editor-error");
      assert.fail("読めない添付があるのに文書作成と編集画面への移動が発生した。");
    }
    await panel.getByText(failure,{exact:true}).waitFor();
    await panel.getByText(truncated,{exact:true}).waitFor();
    assert.equal(await panel.getByRole("listitem").count(),2);
    const items = queue.getByRole("listitem");
    const focused = await page.evaluate(()=>document.activeElement?.id);
    assert.equal(focused,"import-queue-item-2","[intake-error-row-focus] 最初に直す添付の行へ戻る");
    for (const [index, message] of [[2,failure],[3,truncated]]) {
      const row=items.nth(index);
      const description=await row.getAttribute("aria-describedby");
      assert.ok(description,"添付の行にエラーの説明がある");
      assert.equal(await page.locator("#"+description).innerText(),message);
      assert.equal(await row.getByRole("button").getAttribute("aria-describedby"),description);
      assert.equal(await row.getByText("要確認",{exact:true}).count(),1);
    }
    for (const index of [0,1]) {
      assert.equal(await items.nth(index).getAttribute("aria-describedby"),null);
      assert.equal(await items.nth(index).getByText("要確認",{exact:true}).count(),0);
    }
    assert.deepEqual(writes,[],"ファイル読取失敗で書込みや部分アップロードを行わない");
    assert.deepEqual(await page.evaluate(()=>window.intakeReads),{
      [sourceName]:1,[stable]:1,[transient]:1,[replaced]:1,
    });
    assert.equal(await queue.getByRole("listitem").count(),4);
    assert.equal(await queue.getByText(/旅費精算書.*読み込み済み/).count(),1);
    assert.equal(await page.locator("#project").inputValue(),project);
    await capture(page,"after-item-errors");
    const dismiss = status.locator("..").getByRole("button",{name:"閉じる",exact:true});
    assert.ok(await dismiss.evaluate(button=>{
      const range=document.createRange();
      range.selectNodeContents(button);
      const glyphs=[...range.getClientRects()];
      return glyphs.length && Math.max(...glyphs.map(box=>box.top)) < Math.min(...glyphs.map(box=>box.bottom));
    }),"[notice-close-one-line] スマートフォン幅でも閉じるを一行で読む");
    assert.ok(await dismiss.evaluate(button=>button.getBoundingClientRect().height>=44),
      "[notice-close-target] 通知を閉じるボタンの高さは44px以上");
    await dismiss.press("Enter");
    await status.waitFor({state:"hidden"});
    const titleHeading=page.getByRole("heading",{name:"編集・承認",level:1,exact:true});
    assert.ok(await titleHeading.evaluate(el=>document.activeElement===el),"[notice-close-focus]");
    assert.equal(await queue.getByRole("listitem").count(),4);
    assert.equal(await page.locator("#project").inputValue(),project);
    assert.deepEqual(writes,[],"通知を閉じる操作で編集内容を送らない");
    await capture(page,"after-notice-dismiss");

    await queue.getByRole("button",{name:replaced+"（4件目）を外す",exact:true}).tap();
    await chooser.setInputFiles(xlsx(replaced,expected.get(replaced)));
    await panel.getByText(failure,{exact:true}).waitFor();
    assert.equal(await panel.getByText(truncated,{exact:true}).count(),0,"差し替えた対象の失敗だけが解消");
    assert.equal(await items.nth(3).getAttribute("aria-describedby"),null);
    assert.equal(await items.nth(3).getByText("要確認",{exact:true}).count(),0);
    assert.equal(await queue.getByRole("listitem").count(),4);

    const opening = url=>/^\/api\/documents\/[a-f0-9]{32}\/personal-draft$/.test(url.pathname);
    const expectOpeningFailure = page.waitForResponse(response=>opening(new URL(response.url()))&&response.status()===503);
    await page.route(url=>opening(url),route=>route.fulfill({status:503,json:{detail:"合成：作業版の取得を再試行"}}),{times:1});
    const created = page.waitForResponse(response=>new URL(response.url()).pathname==="/api/documents" &&
      response.request().method()==="POST");
    await button.tap();
    const createdResponse = await created;
    assert.equal(createdResponse.status(),201);
    const doc = (await createdResponse.json()).id;
    assert.match(doc,/^[a-f0-9]{32}$/);
    await expectOpeningFailure;
    await status.filter({hasText:"文書は作成済みです。同じ条件で文書を開き直してください。"}).waitFor();
    assert.equal((await status.innerText()).trim(),"文書は作成済みです。同じ条件で文書を開き直してください。");
    assert.equal(page.url(),new URL("#/workspace",origin).href,"復帰前に作成済み文書URLへ移動しない");
    assert.equal(await page.locator("#project").inputValue(),project);
    assert.deepEqual(writes.map(row=>[row.method,row.path]),[["POST","/api/documents"]]);
    assert.equal(await queue.getByRole("listitem").count(),4);
    assert.equal(await queue.getByText(/読み込み済み/).count(),4);
    const counted = {[sourceName]:1,[stable]:1,[transient]:2,[replaced]:2};
    assert.deepEqual(await page.evaluate(()=>window.intakeReads),counted);
    await capture(page,"after-open-retry");

    const reopened=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/documents/"+doc+"/personal-draft"&&r.request().method()==="GET");
    await button.tap();
    assert.equal((await reopened).status(),200,"作成済みの同じ文書の作業版を再取得する");
    await page.locator("#title").waitFor();
    assert.equal(await page.locator("#title").inputValue(),title);
    assert.match(new URL(page.url()).hash,new RegExp(doc+"$"));
    assert.equal(writes.length,1,"既知の作成済み文書を開くだけで、二重作成しない");
    for (const name of expected.keys()) {
      assert.ok(await page.getByRole("checkbox",{name:new RegExp(name)}).isChecked());
      assert.ok((await page.locator("#body").inputValue()).includes("./"+name));
    }
    assert.deepEqual(await page.evaluate(()=>window.intakeReads),counted);
    await capture(page,"after-editor-restored");

    const draftBody = page.waitForRequest(request=>request.method()==="PUT" &&
      new URL(request.url()).pathname==="/api/documents/"+doc+"/personal-draft");
    await page.getByRole("button",{name:"下書きを保存",exact:true}).tap();
    const payload = (await draftBody).postDataJSON();
    assert.deepEqual(payload.attachments,[...expected].map(([name,buffer])=>({name,data:buffer.toString("base64")})));
    await page.getByText("下書きを保存しました。",{exact:true}).waitFor();
    assert.deepEqual(await page.evaluate(()=>window.intakeReads),counted);
    assert.equal((await api("documents/"+doc)).status(),404,"個人下書きは公開されない");

    await page.reload();
    await page.getByRole("button",{name:"自分の作業を読み込む",exact:true}).tap();
    await page.getByRole("option",{name:replaced,exact:true}).waitFor();
    await submitPublication(page);
    await page.getByText("公開しました。",{exact:true}).waitFor();
    const live = await api("documents/"+doc);
    assert.equal(live.status(),200);
    const revision = await live.json();
    assert.deepEqual(revision.attachments,[...expected.keys()]);
    for (const [name,contents] of expected) {
      const transfer = await api("documents/"+doc+"/attachments/"+encodeURIComponent(name)+"?revision="+revision.id);
      assert.equal(transfer.status(),200);
      assert.deepEqual(await transfer.body(),contents);
    }
    assert.deepEqual(writes.map(row=>[row.method,row.path]),[
      ["POST","/api/documents"],["PUT","/api/documents/"+doc+"/personal-draft"],
      ["POST","/api/documents/"+doc+"/revisions"],
    ]);
    return {width:390,readCounts:counted,localFailures:2,failedOpenings:1,createdDocuments:1,
      draftRequests:1,revisionRequests:1,verifiedOriginalBytes:expected.size};
  } finally {
    await context.close();
  }
}

module.exports = intakeRetry;
if (require.main===module) {
  (async()=>{
    const browser = await require("playwright").chromium.launch();
    try { console.log(JSON.stringify(await intakeRetry(browser,process.argv[2],require("../markdown-intake.cjs").workbookFixture))); }
    finally { await browser.close(); }
  })().catch(error=>{console.error(error);process.exitCode=1;});
}
