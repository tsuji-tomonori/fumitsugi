const assert = require("node:assert/strict");
const {createHash} = require("node:crypto");
const {execFileSync} = require("node:child_process");
const fs = require("node:fs/promises");
const path = require("node:path");

const origin = "http://127.0.0.1:" + (process.env.FUMITSUGI_TEST_PORT || "8043");
const title = "国内出張ガイド（合成）";
const firstAnswer = "精算は帰着後3営業日以内です。";
const secondAnswer = "領収書をシステムに添付します。";
const discontinuedAnswer = "遠隔監査は共有チェック表を使います。";
const latestAnswer = "精算は帰着後17営業日以内です。";
const oldQuestions = ["精算", "領収書"];
const unavailableMessage = "引用した版を参照できません。別の版への切り替えは行いません。";
const deadlineMessage = "回答が時間内に届きませんでした。質問を残したまま再試行できます。";

async function request(context, route, status, body) {
  const response = await context.request.fetch(origin + "/api/" + route, {
    method: body ? "POST" : "GET", headers: {Authorization: "Bearer editor-fixture"}, data: body,
  });
  assert.equal(response.status(), status, route);
  return response.json();
}

async function read(browser, doc, size={width:1440,height:900}) {
  const context = await browser.newContext({viewport:size, locale:"ja-JP"});
  await context.addInitScript(() => localStorage.setItem("access", "reader-fixture"));
  const page = await context.newPage();
  await page.goto(origin + "/#document/" + doc.id);
  await page.getByRole("heading", {name:doc.title, level:1, exact:true}).waitFor();
  const panel = page.locator(".reader-ai");
  await panel.locator("summary").click();
  return {context,page,panel,field:panel.getByRole("textbox",{name:"質問を入力"}),button:panel.getByRole("button",{name:"質問する",exact:true})};
}

async function submit(reader, question, document, status=200) {
  await reader.field.fill(question);
  const pending = reader.page.waitForResponse(result => new URL(result.url()).pathname === "/api/answers");
  await reader.button.click();
  const response = await pending;
  assert.equal(response.status(),status);
  assert.deepEqual(response.request().postDataJSON(),document ? {query:question,document} : {query:question});
  return response.json();
}

function citation(reader, question) {
  return reader.panel.locator(".reader-turn").filter({
    has:reader.page.getByText(question,{exact:true}),
  }).getByRole("button",{name:"引用した版と節を開く",exact:true});
}

function expectAnswer(body, doc, section, expected) {
  assert.equal(body.status,"引用");
  assert.equal(body.answer,expected);
  assert.deepEqual(body.citations.map(hit => [hit.document,hit.revision,hit.section]),[[doc.id,doc.published,section]]);
}

async function manifestFor(browser, output, evidence) {
  const head = execFileSync("git",["rev-parse","HEAD"],{encoding:"utf8"}).trim();
  const overlay = execFileSync("git",["diff","HEAD","--binary"]);
  const manifest = {base:head, overlaySha256:createHash("sha256").update(overlay).digest("hex"),
    browser:"Chromium "+browser.version(), input:"実SQLite／合成データ", evidence};
  await fs.writeFile(path.join(output,"manifest.json"),JSON.stringify(manifest,null,2));
}

async function checkDrawerDeadline(browser, doc, viewport, screenshot,guideCapture) {
  const context = await browser.newContext({viewport,locale:"ja-JP"});
  try {
    await context.addInitScript(() => localStorage.setItem("access","reader-fixture"));
    const page = await context.newPage();
    await page.goto(origin + "/#document/" + doc.id);
    await page.getByRole("heading",{name:doc.title,level:1,exact:true}).waitFor();
    const launcher = page.getByRole("button",{name:"AIを開く",exact:true});
    await launcher.evaluate(el=>el.scrollIntoView({block:"center"}));
    const position = await page.evaluate(()=>scrollY), url=page.url();
    await launcher.press("Enter");
    const dialog = page.getByRole("dialog",{name:"文継 AI",exact:true});
    await dialog.waitFor();
    const panel = dialog.locator(".reader-ai");
    const reader = {page,panel,field:panel.getByRole("textbox",{name:"質問を入力"}),
      button:panel.getByRole("button",{name:"質問する",exact:true})};
    const first = await submit(reader,"領収書",doc.id);
    expectAnswer(first,doc,2,secondAnswer);
    await panel.getByText(secondAnswer,{exact:true}).waitFor();
    const feedback = panel.locator("[data-reader-answer-feedback]");
    const inDialog = item => {
      const a=item.getBoundingClientRect(), bounds=item.closest("dialog").getBoundingClientRect();
      return a.height>0 && a.top>=bounds.top && a.bottom<=bounds.bottom;
    };
    let reject;
    const hold = new Promise(resolve=>{reject=resolve;});
    await page.route("**/api/answers",async route=>{
      await hold;
      await route.fulfill({status:504,json:{detail:"試験用の応答期限切れ"}});
    },{times:1});
    const sent = page.waitForRequest(req=>new URL(req.url()).pathname==="/api/answers");
    const pending = submit(reader,"精算期限",doc.id,504);
    pending.catch(()=>{});
    try {
      await sent;
      assert.ok(await feedback.innerText()==="回答を待っています…" && await feedback.evaluate(inDialog),
        "[reader-drawer-pending] モーダル内の質問位置に待機中の案内が見える");
    } finally {
      reject();
    }
    await pending;
    const notice = dialog.getByRole("alert").filter({hasText:deadlineMessage});
    await notice.waitFor({state:"attached"});
    assert.equal(await notice.count(),1);
    assert.equal(await feedback.getAttribute("aria-hidden"),"true","同じ案内の読み上げは1回");
    assert.ok(await feedback.innerText()===deadlineMessage && await feedback.evaluate(inDialog),
      "[reader-drawer-deadline] モーダル内の質問位置に時間切れの案内が見える");
    assert.equal(await reader.field.inputValue(),"精算期限");
    assert.equal(await panel.locator(".reader-question").count(),1);
    assert.equal(page.url(),url);
    if(guideCapture && viewport.width===390) await guideCapture(page,"100-reader-deadline-drawer",feedback);
    await screenshot(reader,"drawer-deadline-"+viewport.width);
    await page.keyboard.press("Escape");
    await dialog.waitFor({state:"hidden"});
    assert.equal(await launcher.evaluate(el=>document.activeElement===el),true);
    assert.ok(Math.abs(await page.evaluate(()=>scrollY)-position)<=1,"本文の位置を保持する");
    await launcher.press("Enter");
    await dialog.waitFor();
    assert.equal(await reader.field.inputValue(),"精算期限");
    expectAnswer(await submit(reader,"精算期限",doc.id),doc,1,firstAnswer);
    await panel.getByText(firstAnswer,{exact:true}).waitFor();
    assert.equal(await feedback.isVisible(),false,"[reader-drawer-cleared] 再試行成功後に案内は残らない");
  } finally {
    await context.close();
  }
}

async function readerPanelFlow(browser, output, guideCapture) {
  await fs.mkdir(output,{recursive:true});
  const evidence = [];
  const mismatches = [];
  async function screenshot(reader, name) {
    const image = await reader.page.screenshot({path:path.join(output,name+".png"),fullPage:true});
    evidence.push({name,image:name+".png",sha256:createHash("sha256").update(image).digest("hex"),
      viewport:reader.page.viewportSize(), url:new URL(reader.page.url()).hash});
  }
  const operator = await browser.newContext();
  try {
    const project = await request(operator,"groups",201,{
      kind:"プロジェクト",name:"引用検証用スペース",leaders:["writer"],members:[],
    });
    async function newDocument(displayTitle, sections) {
      const baseline = await request(operator,"documents",201,{project:project.id,steps:[]});
      const published = await request(operator,"documents/"+baseline.id+"/revisions",201,{
        title:displayTitle,expected:baseline.sequence,sections,
      });
      return {...published,title:displayTitle};
    }
    const main = await newDocument(title,[{heading:"精算期限",text:firstAnswer},{heading:"領収書",text:secondAnswer},
      {heading:"社内規程",text:"業務の資料は所定のフォルダーに保管します。\n\n".repeat(38)}]);
    const distinct = await newDocument("遠隔監査の手順（合成）",[{heading:"遠隔監査",text:discontinuedAnswer}]);
    const reader = await read(browser,main);
    try {
      const {page,panel}=reader;
      const heading = page.getByRole("heading",{name:title,level:1,exact:true});
      const [where,source] = await Promise.all([panel.boundingBox(),heading.boundingBox()]);
      assert.ok(where.x > source.x + source.width,"PCでAIパネルが文書の右にある");
      const startUrl = page.url();
      expectAnswer(await submit(reader,oldQuestions[0],main.id),main,1,firstAnswer);
      await panel.getByText(firstAnswer,{exact:true}).waitFor();
      const second = await submit(reader,oldQuestions[1],main.id);
      expectAnswer(second,main,2,secondAnswer);
      await panel.getByText(secondAnswer,{exact:true}).waitFor();
      assert.equal(page.url(),startUrl);
      assert.equal(await panel.locator(".reader-question").count(),2);
      await screenshot(reader,"two-questions");
      await citation(reader,oldQuestions[1]).click();
      await page.waitForURL(new RegExp("revision="+main.published+"&section=2$"));
      await panel.getByText("参照元："+title+" · 第"+second.citations[0].number+"版 · §2 領収書",{exact:true}).waitFor();
      await page.locator("#read-section-2 mark").getByText(secondAnswer,{exact:true}).waitFor();
      assert.equal(await page.locator(":focus").getAttribute("id"),"read-section-2");
      assert.equal(await panel.locator(".reader-question").count(),2);
      assert.equal(await panel.getByText(firstAnswer,{exact:true}).count(),1);
      await screenshot(reader,"exact-second-section");
      const noEvidence = "xenonblankf145";
      const missing = await submit(reader,noEvidence,main.id);
      assert.equal(missing.status,"根拠不足");
      assert.deepEqual(missing.citations,[]);
      const missingTurn = panel.locator(".reader-turn").filter({has:page.getByText(noEvidence,{exact:true})});
      await missingTurn.getByRole("heading",{name:"根拠不足",exact:true}).waitFor();
      assert.equal(await missingTurn.getByRole("button").count(),0);
      await screenshot(reader,"no-evidence");
      const retry = "精算期限";
      await page.setViewportSize({width:1440,height:600});
      await reader.button.evaluate(el=>el.scrollIntoView({block:"center"}));
      const feedback = panel.locator("[data-reader-answer-feedback]");
      const global = page.locator("#operation-status");
      let release;
      const held = new Promise(resolve=>{release=resolve;});
      await page.route("**/api/answers",async route=>{
        await held;
        await route.fulfill({status:504,json:{detail:"試験用の応答期限切れ"}});
      },{times:1});
      const sent = page.waitForRequest(request=>new URL(request.url()).pathname==="/api/answers");
      const inFlight = submit(reader,retry,main.id,504);
      inFlight.catch(()=>{});
      try {
        await sent;
        assert.ok(await feedback.count()===1 && await feedback.evaluate(item=>{
          const area=item.getBoundingClientRect();
          return item.textContent==="回答を待っています…" && area.height>0&&area.top>=0&&area.bottom<=innerHeight;
        }),"[reader-deadline-pending] 回答待ちが質問ボタンのそばで見える");
      } finally {
        release();
      }
      await inFlight;
      await global.filter({hasText:deadlineMessage}).waitFor();
      assert.equal(await global.getAttribute("role"),"alert");
      assert.ok(await global.evaluate(node=>node.getBoundingClientRect().bottom<=0),
        "ページ上部の通知が見えない状態を再現");
      assert.equal(await feedback.innerText(),deadlineMessage);
      assert.ok(await feedback.evaluate(item=>{
        const area=item.getBoundingClientRect();
        return area.height>0&&area.top>=0&&area.bottom<=innerHeight;
      }),"[reader-deadline-inline] 期限切れの案内が質問のそばで見える");
      assert.equal(await reader.field.inputValue(),retry);
      assert.ok(await reader.button.isEnabled());
      assert.equal(await panel.locator(".reader-question").count(),3);
      assert.equal(await panel.getByRole("heading",{name:"根拠不足",exact:true}).count(),1);
      if(guideCapture) await guideCapture(page,"100-reader-deadline-inline",feedback);
      await screenshot(reader,"deadline-keeps-question");
      const incoming = page.waitForResponse(r => new URL(r.url()).pathname === "/api/answers");
      await reader.button.click();
      assert.equal((await incoming).status(),200);
      await panel.getByText(retry,{exact:true}).waitFor();
      assert.equal(await reader.field.inputValue(),"");
      assert.equal(await feedback.isVisible(),false,"[reader-deadline-cleared] 再試行の成功後に案内は残らない");
      await page.setViewportSize({width:1440,height:900});
      await panel.getByLabel("検索範囲",{exact:true}).selectOption("all");
      expectAnswer(await submit(reader,"遠隔監査",undefined),distinct,1,discontinuedAnswer);
      await panel.getByText(discontinuedAnswer,{exact:true}).waitFor();
      await request(operator,"documents/"+distinct.id+"/publication",200,{action:"掲載停止",expected:distinct.sequence});
      const previous = page.url(), history = await page.evaluate(()=>history.length);
      const denied = page.waitForResponse(r=>new URL(r.url()).pathname==="/api/documents/"+distinct.id);
      await citation(reader,"遠隔監査").click();
      const target = await denied;
      assert.equal(target.status(),404);
      assert.equal(new URL(target.url()).searchParams.get("revision"),distinct.published);
      await page.getByText(unavailableMessage,{exact:true}).waitFor();
      assert.equal(page.url(),previous);
      assert.equal(await panel.getByText(discontinuedAnswer,{exact:true}).count(),0);
      await panel.getByText("引用した版を参照できません。",{exact:true}).waitFor();
      const firstTurn = panel.locator(".reader-turn").filter({has:page.getByText(oldQuestions[0],{exact:true})});
      assert.equal(await firstTurn.getByText(firstAnswer,{exact:true}).count(),1);
      const after = await page.evaluate(()=>history.length);
      if (after!==history) mismatches.push(`参照できない引用の履歴が増えた: ${history} → ${after}`);
      await screenshot(reader,"unavailable-other-document");
    } finally {
      await reader.context.close();
    }

    await checkDrawerDeadline(browser,main,{width:390,height:560},screenshot,guideCapture);
    await checkDrawerDeadline(browser,main,{width:820,height:600},screenshot);

    const stale = await read(browser,main,{width:390,height:844});
    try {
      const {page,panel} = stale;
      expectAnswer(await submit(stale,oldQuestions[0],main.id),main,1,firstAnswer);
      await panel.getByText(firstAnswer,{exact:true}).waitFor();
      const latest = await request(operator,"documents/"+main.id+"/revisions",201,{
        title,expected:main.sequence,sections:[{heading:"精算期限",text:latestAnswer}],
      });
      assert.notEqual(latest.published,main.published);
      const reads = [];
      page.on("request",req => {
        const url = new URL(req.url());
        if (url.pathname==="/api/documents/"+main.id) reads.push(url.searchParams.get("revision"));
      });
      const denied = page.waitForResponse(result=>new URL(result.url()).pathname==="/api/documents/"+main.id);
      await citation(stale,oldQuestions[0]).click();
      assert.equal((await denied).status(),404);
      await page.getByText(unavailableMessage,{exact:true}).waitFor();
      if (JSON.stringify(reads)!==JSON.stringify([main.published])) mismatches.push(`旧版を選んだあと版指定なしも取得した: ${JSON.stringify(reads)}`);
      if (await page.getByText(latestAnswer,{exact:true}).count()) mismatches.push("旧版の代わりに新しい本文を表示した");
      assert.equal(await page.getByText(firstAnswer,{exact:true}).count(),0);
      if (new URL(page.url()).hash!=="#/documents") mismatches.push("旧版を閉じても文書一覧へ戻らなかった");
      await screenshot(stale,"revoked-current-revision");
    } finally {
      await stale.context.close();
    }
  } finally {
    await operator.close();
    await manifestFor(browser,output,evidence);
  }
  assert.deepEqual(mismatches,[]);
}

module.exports = {readerPanelFlow};

if(require.main===module) {
  const {chromium}=require("playwright");
  (async()=>{
    const browser=await chromium.launch({headless:true});
    try {
      await readerPanelFlow(browser,process.env.READER_PANEL_OUTPUT || "build/evidence/reader-panel");
      console.log("reader panel recovery: confirmed through local real portal");
    } finally {
      await browser.close();
    }
  })().catch(error=>{console.error(error);process.exitCode=1;});
}
