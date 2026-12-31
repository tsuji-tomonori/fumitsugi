const assert = require("node:assert/strict");
const {mkdir,readFile} = require("node:fs/promises");
const {join} = require("node:path");

const title = "表示切替を確認する長い文書";
const sectionTitle = "出張の精算";
const quote = "旅費精算は帰着後8営業日以内です。";
const deepQuote = "代替の備品代は毎月20日までに精算します。";
const paragraph = "この段落は表示切替の確認に使う合成テキストです。".repeat(2);
const attachmentName = "読み順の確認.txt";
const attachmentBytes = Buffer.from("読み順を検証する合成の添付ファイル。");

async function publishLongDocument(browser, origin) {
  const context = await browser.newContext();
  try {
    const post = async (actor, resource, data) => {
      const reply = await context.request.post(new URL("api/"+resource,origin).href,{
        headers:{Authorization:"Bearer "+actor+"-fixture"},data,
      });
      assert.ok(reply.ok(), resource+" "+reply.status());
      return reply.json();
    };
    const audience = await post("browser","groups",{
      kind:"プロジェクト",name:"読み位置の検証（閲覧）",leaders:["writer"],members:["reader"],
    });
    const project = await post("browser","groups",{
      kind:"プロジェクト",name:"読み位置の検証（執筆）",leaders:["writer"],
    });
    const doc = await post("editor","documents",{project:project.id,viewers:[audience.id],steps:[]});
    const sections = ["出発前の準備",sectionTitle,"旅程の報告","末尾の短い確認"].map((heading,i)=>({
      heading,text:i===3?"短い節にも目次から移動できます。":(i===1 ? quote+"\n\n==文書の重要箇所==\n\n" : "")+
        Array.from({length:31},(_,j)=>paragraph+" "+i+"/"+j).join("\n\n")+(i===1 ? "\n\n"+deepQuote : ""),
    }));
    const saved = await post("editor","documents/"+doc.id+"/revisions",{expected:doc.sequence,title,sections,
      attachments:[{name:attachmentName,data:attachmentBytes.toString("base64")}],
    });
    assert.match(saved.published,/^[a-f0-9]{32}$/);
    return {id:doc.id, revision:saved.published};
  } finally {
    await context.close();
  }
}

async function clickable(control, description) {
  const visible = await control.evaluate(node=>{
    const {top,bottom,left,right} = node.getBoundingClientRect();
    return top>=0 && bottom<=innerHeight && left>=0 && right<=innerWidth &&
      node.contains(document.elementFromPoint((left+right)/2,(top+bottom)/2));
  });
  assert.ok(visible, description);
}

async function exposed(heading, description) {
  const position = await heading.evaluate(node=>{
    const y = node.getBoundingClientRect().top;
    return {y, bar:document.querySelector(".view-modes").getBoundingClientRect().bottom, height:innerHeight};
  });
  assert.ok(position.y>position.bar+2 && position.y<position.height-40,
    description+": "+JSON.stringify(position));
  return position.y;
}

async function capture(page, name) {
  const dir = process.env.FUMITSUGI_READER_ANCHOR_EVIDENCE_DIR;
  if (!dir) return;
  assert.doesNotMatch(await page.locator("body").innerText(), /[\w.+-]+@[\w.-]+\.[a-z]{2,}|Bearer\s+\S+/i);
  await mkdir(dir,{recursive:true});
  await page.screenshot({path:join(dir,name+".png"),animations:"disabled"});
}

async function bodyFirst(page, doc, width, touch) {
  const card = page.locator(".reader-card"), side = page.locator("#reader-side");
  const heading = card.getByRole("heading",{name:title,level:1,exact:true});
  const first = card.locator("#read-section-1 h3");
  assert.ok(await card.evaluate(node =>
    node.compareDocumentPosition(document.getElementById("reader-side")) & Node.DOCUMENT_POSITION_FOLLOWING),
    "[reader-body-before-side-dom] 読み上げ順・フォーカス順も本文を先にする");
  const [bodyRect, sideRect] = await Promise.all([card.boundingBox(),side.boundingBox()]);
  if (!touch) {
    assert.ok(bodyRect.x+bodyRect.width < sideRect.x,"PCでは補助情報を本文の右側に保つ");
    assert.equal(await page.getByRole("button",{name:"添付ファイルへ移動"}).isVisible(),false);
    return;
  }
  assert.ok(bodyRect.y+bodyRect.height <= sideRect.y,
    "[reader-body-before-side] 狭幅では本文を先に読む");
  const titleRect = await heading.boundingBox(), firstRect = await first.boundingBox();
  assert.ok(titleRect.y>=0 && titleRect.y+titleRect.height<=850 &&
    firstRect.y+firstRect.height<=850,"[reader-first-screen] タイトルと本文の最初の節が最初の画面に見える");
  await capture(page,width+"-reading-first");
  const controls = [
    page.getByRole("button",{name:"プレビュー",exact:true}),
    page.getByRole("button",{name:"原文",exact:true}),
    page.getByRole("button",{name:"目次を開く",exact:true}),
    page.getByRole("button",{name:"AIを開く",exact:true}),
    page.getByRole("button",{name:"添付ファイルへ移動",exact:true}),
  ];
  await controls[0].focus();
  for (const control of controls.slice(1)) {
    await page.keyboard.press("Tab");
    assert.ok(await control.evaluate(node=>node===document.activeElement),"本文表示→目次→AI→添付の順");
    await clickable(control,"本文を読み始めた位置から補助情報を開ける");
  }
  const fileHeading = side.getByRole("heading",{name:"添付ファイル",exact:true});
  await controls.at(-1).press("Enter");
  await fileHeading.waitFor();
  assert.ok(await fileHeading.evaluate(node=>node===document.activeElement));
  await clickable(fileHeading,"長い本文の末尾にある添付へ直接移動");
  await page.keyboard.press("Tab");
  const file = side.getByRole("button",{name:"添付 · "+attachmentName,exact:true});
  assert.ok(await file.evaluate(node=>node===document.activeElement));
  await capture(page,width+"-reading-attachment-focus");
  const request = page.waitForRequest(req=>new URL(req.url()).pathname.endsWith("/attachments/"+encodeURIComponent(attachmentName)));
  const download = page.waitForEvent("download");
  await file.press("Enter");
  assert.equal(new URL((await request).url()).searchParams.get("revision"),doc.revision);
  const item = await download;
  assert.equal(item.suggestedFilename(),attachmentName);
  assert.deepEqual(await readFile(await item.path()),attachmentBytes);
  await page.getByText("「"+attachmentName+"」を取得し、ブラウザーでダウンロードを開始しました。",{exact:true}).waitFor();
  await page.evaluate(()=>window.scrollTo(0,0));
}

async function desktopQuestionPosition(page,doc,raw,preview) {
  const panel=page.locator("#reader-panel-ai"),source=page.locator("[data-source-section='1']");
  const question=panel.getByRole("textbox",{name:"質問を入力"});
  const ask=panel.getByRole("button",{name:"質問する",exact:true});
  const isAnswer=url=>new URL(url).pathname==="/api/answers";
  assert.equal(await preview.getAttribute("aria-pressed"),"true");
  await raw.click();
  const location=page.url(), before=await panel.locator(".reader-turn").count();
  for(const status of [504,503,200]){
    let release,entered,finished,intercepted=false;
    const held=new Promise(resolve=>release=resolve);
    const ready=new Promise(resolve=>entered=resolve);
    const done=new Promise(resolve=>finished=resolve);
    const match=url=>isAnswer(url.href);
    await page.route(match,async route=>{
      try {
        intercepted=true;entered();
        if(status===200){
          const result=await route.fetch();
          assert.equal(result.status(),200);
          await held;
          await route.fulfill({response:result});
        }else{
          await held;
          await route.fulfill({status,json:{detail:"テスト用の一時的な失敗"}});
        }
      }finally{finished();}
    },{times:1});
    try{
      if(status===504)await question.fill("備品代");
      else assert.equal(await question.inputValue(),"備品代");
      const response=page.waitForResponse(r=>isAnswer(r.url()));
      await ask.click();
      await ready;
      // 回答待ちの途中でも読んでいる節を移動する。送信時ではなく現在の位置が正本。
      await source.evaluate(el=>el.scrollIntoView());
      await page.evaluate(()=>window.scrollBy(0,170));
      if(status===200) await question.fill("領収書の保管方法は？");
      const expectedY=await source.evaluate(el=>el.getBoundingClientRect().top);
      assert.ok(expectedY<0);
      release();
      const actual=await response;
      assert.equal(actual.status(),status);
      assert.deepEqual(actual.request().postDataJSON(),{query:"備品代",document:doc.id});
      if(status===200){
        const result=await actual.json();
        assert.deepEqual(result.citations.map(c=>[c.document,c.revision,c.section]),[[doc.id,doc.revision,2]]);
        assert.equal(result.answer,deepQuote);
        await page.waitForFunction(n=>document.querySelectorAll("#reader-panel-ai .reader-turn").length===n,before+1);
        assert.equal(await question.inputValue(),"領収書の保管方法は？","[reader-next-question]");
      }else{
        const alert=page.locator("#operation-status[role=alert]");
        await alert.filter({hasText:status===504?/時間内/:/一時的な失敗/}).waitFor();
        assert.equal(await question.inputValue(),"備品代");
        assert.equal(await panel.locator(".reader-turn").count(),before);
      }
      await page.waitForFunction(()=>document.getElementById("view-source").getAttribute("aria-pressed")==="true");
      const current=await source.evaluate(el=>el.getBoundingClientRect().top);
      assert.ok(Math.abs(current-expectedY)<=3,"[reader-desktop-current-position] "+status+":"+expectedY+" -> "+current);
      assert.equal(await preview.getAttribute("aria-pressed"),"false");
      assert.equal(page.url(),location);
    }finally{
      release();
      if(intercepted)await done;
      await page.unroute(match);
    }
  }
  assert.equal(await panel.locator(".reader-turn").last().getByText(deepQuote,{exact:true}).count(),1,"[reader-desktop-retry-once]");
  await capture(page,"1440-question-original-position");
  await preview.click();
}

async function drawerFlow(page, doc, width, heading, raw, preview) {
  const dialog = page.locator("#reader-drawer");
  const ai = page.getByRole("button",{name:"AIを開く",exact:true});
  const toc = page.getByRole("button",{name:"目次を開く",exact:true});
  if (width===1440) {
    assert.equal(await ai.count(),0);
    assert.equal(await toc.count(),0);
    assert.equal(await dialog.isVisible(),false);
    const anchored = await page.locator(".reader-ai").evaluate(node=>
      node.parentElement.matches(".reading-side") &&
      node.getBoundingClientRect().left > document.querySelector(".reader-card").getBoundingClientRect().right
    );
    assert.ok(anchored,"PCは従来の右側に会話を表示する");
    await desktopQuestionPosition(page,doc,raw,preview);
    return {};
  }
  await page.evaluate(()=>window.scrollBy(0,-240));
  const y = node => node.evaluate(el=>el.getBoundingClientRect().top);
  const gap = (before,after) => Number(Math.abs(before-after).toFixed(2));
  const before = await y(heading);
  assert.ok(before<-100,"見出しより下の節本文で操作する");
  await clickable(raw,"本文途中で原文に切り替える");
  await raw.tap();
  const source = page.locator("[data-source-section='1']");
  const rawY = await y(source);
  assert.ok(gap(before,rawY)<=3);
  const draft = "備品代";
  const close = dialog.getByRole("button",{name:"本文に戻る",exact:true});
  const field = dialog.getByRole("textbox",{name:"質問を入力"});
  const focused = node=>node.evaluate(el=>el===document.activeElement);

  // Do not scroll the floating buttons into view: they must already be at the reading position.
  assert.equal(await ai.count(),1,`${width}: 本文途中からAIを開く入口がある`);
  await clickable(ai,"節の途中から会話の入口をタップ");
  await ai.tap();
  await dialog.waitFor();
  assert.equal(await dialog.getAttribute("aria-labelledby"),"reader-drawer-title");
  assert.equal(await dialog.locator("#reader-drawer-title").innerText(),"文継 AI");
  assert.ok(await focused(close));
  assert.ok(await page.locator(".view-modes").isHidden(),"ダイアログの背後に本文の操作を重ねない");
  assert.equal(await page.locator("#reader-open-ai").getAttribute("aria-expanded"),"true");
  await page.keyboard.press("Tab");
  assert.ok(await dialog.evaluate(el=>el.contains(document.activeElement)));
  await field.fill(draft);
  await capture(page,width+"-ai-drawer");
  await page.keyboard.press("Escape");
  await dialog.waitFor({state:"hidden"});
  assert.equal(await ai.getAttribute("aria-expanded"),"false");
  assert.ok(await focused(ai),"会話を閉じると起点にフォーカス");
  const afterEscape = await y(source);
  assert.ok(gap(rawY,afterEscape)<=3,`${width}: 会話を閉じて同じ位置 ${rawY} -> ${afterEscape}`);

  await clickable(toc,"節の途中から目次の入口が見える");
  await toc.press("Enter");
  await dialog.waitFor();
  assert.equal(await dialog.locator("#reader-drawer-title").innerText(),"目次");
  assert.ok(await focused(close));
  await dialog.getByRole("button",{name:sectionTitle,exact:true}).waitFor();
  await capture(page,width+"-toc-drawer");
  await close.tap();
  await dialog.waitFor({state:"hidden"});
  assert.ok(await focused(toc),"目次を閉じると起点にフォーカス");
  const afterToc = await y(source);
  assert.ok(gap(rawY,afterToc)<=3,`${width}: 目次を閉じて同じ位置 ${rawY} -> ${afterToc}`);
  await capture(page,width+"-drawer-return");

  // デモ #145: 目次の項目へ移った後も Escape で閲覧位置と直前の会話入力を保つ。
  if (width===390) {
    await toc.press("Enter");
    await dialog.getByRole("button",{name:"出発前の準備",exact:true}).waitFor();
    await page.keyboard.press("Tab");
    assert.ok(await focused(dialog.getByRole("button",{name:"出発前の準備",exact:true})),
      "[reader-toc-keyboard-item] 閉じるボタンから目次の項目へ移る");
    await page.keyboard.press("Escape");
    await dialog.waitFor({state:"hidden"});
    assert.ok(await focused(toc),"[reader-toc-keyboard-return] 目次を開いたボタンに戻る");
    assert.ok(gap(rawY,await y(source))<=3,"[reader-toc-keyboard-position] 原文の同じ位置に戻る");
  }

  await ai.press("Enter");
  assert.equal(await field.inputValue(),draft,"閉じた会話の書きかけを保持");
  const ask = dialog.getByRole("button",{name:"質問する",exact:true});
  if(width===390){
    const past=await dialog.locator(".reader-turn").count();
    await page.route("**/api/answers",route=>route.fulfill({status:503,json:{detail:"テスト用の一時的な失敗"}}),{times:1});
    await ask.tap();
    await dialog.getByRole("alert").filter({hasText:/一時的な失敗/}).waitFor();
    assert.equal(await field.inputValue(),draft);
    assert.equal(await dialog.locator(".reader-turn").count(),past);
    await close.tap();
    await dialog.waitFor({state:"hidden"});
    assert.equal(await raw.getAttribute("aria-pressed"),"true");
    assert.ok(gap(rawY,await y(source))<=3,"[reader-drawer-service-error-position]");
    await ai.tap();
    assert.equal(await field.inputValue(),draft);
  }
  await page.route("**/api/answers",route=>route.fulfill({status:504,json:{detail:"テスト用の応答期限切れ"}}),{times:1});
  await ask.tap();
  await dialog.getByRole("alert").filter({hasText:/時間内/}).waitFor();
  assert.equal(await field.inputValue(),draft);
  const past = await dialog.locator(".reader-turn").count();
  await ask.tap();
  await page.waitForFunction(count=>document.querySelectorAll("#reader-drawer .reader-turn").length===count+1,past);
  assert.equal(await dialog.locator(".reader-turn").last().getByText(deepQuote,{exact:true}).count(),1);
  assert.equal(await field.inputValue(),"");
  assert.ok(await focused(close),"回答で再描画してもモーダル内のフォーカスを維持");
  await close.tap();
  await dialog.waitFor({state:"hidden"});
  assert.equal(await raw.getAttribute("aria-pressed"),"true");
  const afterReply = await y(source);
  assert.ok(gap(rawY,afterReply)<=3,`${width}: 回答更新後も原文位置 ${rawY} -> ${afterReply}`);

  await ai.tap();
  const reply = dialog.locator(".reader-turn").last();
  assert.equal(await reply.getByText(deepQuote,{exact:true}).count(),1);
  await reply.getByRole("button",{name:"引用した版と節を開く"}).tap();
  await dialog.waitFor({state:"hidden"});
  const deep = page.locator("#read-section-2 [data-reader-quote]").getByText(deepQuote,{exact:true});
  await deep.waitFor();
  assert.equal(await preview.getAttribute("aria-pressed"),"true");
  assert.match(new URL(page.url()).hash,new RegExp("revision="+doc.revision+"&section=2$"));
  const cited = await exposed(deep,"以前の原文位置より引用が優先される");
  assert.ok(await focused(deep),"引用先の強調にフォーカス");
  await capture(page,width+"-drawer-citation");

  await toc.tap();
  await dialog.getByRole("button",{name:"旅程の報告",exact:true}).press("Enter");
  await dialog.waitFor({state:"hidden"});
  const next = page.locator("#read-section-3 h3");
  await exposed(next,"目次で選んだ節を開始位置より優先");
  assert.ok(await focused(next));
  return {rawY, afterEscape, afterToc, afterReply, cited};
}

async function checkLongQuestion(page, doc, width, guideCapture) {
  const mobile = width===390;
  const panel = page.locator("#reader-panel-ai");
  if (mobile) {
    await page.getByRole("button",{name:"目次を開く",exact:true}).tap();
    await page.locator("#reader-drawer").getByRole("button",{name:sectionTitle,exact:true}).tap();
    await page.locator("#reader-drawer").waitFor({state:"hidden"});
    await page.getByRole("button",{name:"AIを開く",exact:true}).tap();
    await page.locator("#reader-drawer").waitFor();
  } else if (!(await panel.evaluate(node=>node.open))) {
    await panel.locator("summary").press("Enter");
  }
  const focus = panel.getByRole("textbox",{name:"質問を入力"});
  const ask = panel.getByRole("button",{name:"質問する",exact:true});
  const location = page.url();
  const turns = panel.locator(".reader-turn");
  const history = await turns.allTextContents();
  assert.ok(history.length>=2);
  const posts = [];
  const isAnswer = req=>req.method()==="POST" && new URL(req.url()).pathname==="/api/answers";
  const observe = req=>{if (isAnswer(req)) posts.push(req.postDataJSON());};
  page.on("request",observe);
  try {
    await focus.fill("");
    await focus.focus();
    const tooLong = "問".repeat(201);
    await page.keyboard.insertText(tooLong);
    assert.equal((await focus.inputValue()).length,201,"[reader-question-keeps-original]");
    await ask.click();
    await panel.getByText("200文字以内で入力してください。",{exact:true}).waitFor();
    assert.equal(await focus.inputValue(),tooLong);
    assert.equal(await focus.getAttribute("aria-invalid"),"true");
    assert.match(await focus.getAttribute("aria-describedby"),/validation-for-reader-question/);
    assert.ok(await focus.evaluate(el=>document.activeElement===el));
    assert.deepEqual(posts,[],"[reader-question-before-request]");
    assert.deepEqual(await turns.allTextContents(),history);
    assert.equal(page.url(),location);
    await capture(page,width+"-reader-question-too-long");
    if(guideCapture && width===1440) await guideCapture(page,"100-reader-question-limit",focus);
    await focus.fill("旅費精算");
    const answer = page.waitForResponse(out=>isAnswer(out.request()));
    await ask.click();
    assert.equal((await answer).status(),200);
    await page.waitForFunction(count=>document.querySelectorAll(".reader-turn").length===count,history.length+1);
    assert.deepEqual(posts,[{query:"旅費精算",document:doc.id}]);
    assert.deepEqual((await turns.allTextContents()).slice(0,-1),history);
    assert.equal(await turns.last().getByText(quote,{exact:true}).count(),1);
    assert.equal(await focus.inputValue(),"");
    assert.equal(await focus.getAttribute("aria-invalid"),null);
    assert.equal(page.url(),location);
    await capture(page,width+"-reader-question-corrected");
    if(mobile) {
      const reply=turns.last().locator("h3 + p");
      await clickable(reply,"再質問の回答が会話内に見える");
      await clickable(ask,"次の質問を送信できる");
      if(guideCapture) await guideCapture(page,"145-followup-mobile",reply);
    }
  } finally {
    page.off("request",observe);
  }
  if (mobile) {
    const drawer = page.locator("#reader-drawer");
    await drawer.getByRole("button",{name:"本文に戻る",exact:true}).tap();
    await drawer.waitFor({state:"hidden"});
  }
}

async function compactReader(browser, origin, doc) {
  const context = await browser.newContext({locale:"ja-JP",viewport:{width:320,height:640},hasTouch:true,isMobile:true});
  try {
    await context.addInitScript(()=>localStorage.setItem("access","reader-fixture"));
    const page = await context.newPage();
    await page.goto(new URL("#document/"+doc.id,origin).href);
    await page.getByRole("heading",{name:title,level:1,exact:true}).waitFor();
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),320);
    const launcher = page.getByRole("button",{name:"目次を開く",exact:true});
    await launcher.tap();
    const dialog = page.getByRole("dialog");
    await dialog.getByRole("button",{name:sectionTitle,exact:true}).tap();
    await dialog.waitFor({state:"hidden"});
    const heading = page.locator("#read-section-2 h3"), original = page.locator("[data-source-section='1']");
    const toolbar = page.locator(".view-modes");
    const toolbarHeight = await toolbar.evaluate(node=>node.getBoundingClientRect().height);
    assert.ok(toolbarHeight>96,"[reader-compact-wrap] 320pxで操作バーが折り返された条件を再現");
    const before = await exposed(heading,"320px: 目次から開いた本文");
    const raw = page.getByRole("button",{name:"原文",exact:true});
    await clickable(raw,"折り返された操作バーでも原文へ切替可能");
    await raw.tap();
    const source = await exposed(original,"320px: 原文の同じ節");
    assert.ok(Math.abs(before-source)<=3,"[reader-compact-position] 折り返し時も同じ節を保つ");
    await page.getByRole("button",{name:"プレビュー",exact:true}).tap();
    const after = await exposed(heading,"320px: プレビューの同じ節");
    assert.ok(Math.abs(before-after)<=3);
    await capture(page,"320-reading-first-compact-citation");
    return {width:320,toolbarHeight,before,source,after};
  } finally { await context.close(); }
}


async function readerAnchorFlow(browser, origin, guideCapture) {
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const doc = await publishLongDocument(browser,origin);
  const positions = [];
  for (const width of [1440,820,768,390]) {
    const touch = width < 1120;
    const context = await browser.newContext({
      locale:"ja-JP",viewport:{width,height:850},isMobile:touch,hasTouch:touch,
    });
    try {
      await context.addInitScript(()=>localStorage.setItem("access","reader-fixture"));
      const page = await context.newPage();
      const activate = node => touch ? node.tap() : node.press("Enter");
      await page.goto(new URL("#document/"+doc.id,origin).href);
      const search = page.getByRole("combobox",{name:"画面・文書・ガイドを検索"});
      await page.getByRole("heading",{name:title,level:1,exact:true}).waitFor();
      assert.equal(await page.evaluate(()=>innerWidth),width);
      assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
      await bodyFirst(page,doc,width,touch);
      const toc = page.locator(".reading-toc");
      if (touch) {
        const summary = toc.locator("summary");
        await summary.scrollIntoViewIfNeeded();
        await clickable(summary,width+": 目次を開く");
        await activate(summary);
      }
      const jump = toc.getByRole("button",{name:sectionTitle,exact:true});
      await jump.scrollIntoViewIfNeeded();
      await clickable(jump,width+": 目次の節へ移動");
      await activate(jump);
      const section = page.locator("#read-section-2");
      const heading = section.getByRole("heading",{level:3});
      assert.ok(await heading.evaluate(node=>node===document.activeElement));
      assert.ok(await page.evaluate(()=>scrollY)>400);
      const raw = page.getByRole("button",{name:"原文",exact:true});
      const preview = page.getByRole("button",{name:"プレビュー",exact:true});
      const before = await exposed(heading,width+": 切替前の見出し");
      await clickable(raw,width+": 読んでいる位置で原文に切り替え");
      await activate(raw);
      assert.equal(await raw.getAttribute("aria-pressed"),"true");
      const original = page.locator("[data-source-section='1']");
      assert.match(await original.innerText(),/^## 出張の精算\n旅費精算は帰着後8営業日以内です。/);
      const originalY = await exposed(original,width+": 原文で同じ節を表示");
      assert.ok(Math.abs(before-originalY)<=3,`${width}: preview ${before} -> original ${originalY}`);
      await capture(page,width+"-source");
      await clickable(preview,width+": 読んでいる位置でプレビューに戻る");
      await activate(preview);
      assert.equal(await preview.getAttribute("aria-pressed"),"true");
      const after = await exposed(heading,width+": プレビューで同じ節を表示");
      assert.ok(Math.abs(before-after)<=3,`${width}: preview ${before} -> preview ${after}`);
      await capture(page,width+"-preview");

      await page.evaluate(()=>window.scrollBy(0,240));
      const mid = await heading.evaluate(node=>node.getBoundingClientRect().top);
      assert.ok(mid < -100);
      await clickable(raw,width+": 節の途中で原文に切り替え");
      await activate(raw);
      const rawMid = await original.evaluate(node=>{
        const rect = node.getBoundingClientRect();
        return {y:rect.top,bottom:rect.bottom,height:innerHeight};
      });
      assert.ok(rawMid.bottom>rawMid.height/2,width+": 原文が同じ長い節の範囲");
      assert.ok(Math.abs(mid-rawMid.y)<=3,`${width}: mid-section ${mid} -> ${rawMid.y}`);
      await clickable(preview,width+": 節の途中でプレビューに戻る");
      await activate(preview);
      assert.ok(Math.abs(await heading.evaluate(node=>node.getBoundingClientRect().top)-mid)<=3);

      await search.scrollIntoViewIfNeeded();
      await clickable(search,width+": 全体検索");
      if (touch) await search.tap();
      else {
        await search.focus();
        assert.ok(await search.evaluate(node=>node.matches(":focus-visible")));
      }
      assert.ok(await search.evaluate(node=>node===document.activeElement));
      await search.press("Escape");

      const panel = page.locator(".reader-ai");
      if (!(await panel.evaluate(node=>node.open))) await activate(panel.locator("summary"));
      await panel.getByRole("textbox",{name:"質問を入力"}).fill("旅費精算");
      await activate(panel.getByRole("button",{name:"質問する",exact:true}));
      await panel.getByText(quote,{exact:true}).waitFor();
      await activate(panel.getByRole("button",{name:"引用した版と節を開く"}));
      await page.waitForURL(url=>url.hash.endsWith("revision="+doc.revision+"&section=2"));
      const highlight = section.locator("mark").getByText(quote,{exact:true});
      await highlight.waitFor();
      const citationY = await exposed(heading,width+": 引用先の見出し");
      const highlightY = await exposed(highlight,width+": 引用先の強調");
      assert.ok(await section.evaluate(node=>node.classList.contains("citation-selected")));
      assert.ok(await panel.getByText(quote,{exact:true}).isVisible());
      await capture(page,width+"-citation");

      await panel.getByRole("textbox",{name:"質問を入力"}).fill("備品代");
      await activate(panel.getByRole("button",{name:"質問する",exact:true}));
      await panel.getByText(deepQuote,{exact:true}).waitFor();
      await activate(panel.getByRole("button",{name:"引用した版と節を開く"}).last());
      const deepHighlight = section.locator("mark").getByText(deepQuote,{exact:true});
      await deepHighlight.waitFor();
      const deepY = await exposed(deepHighlight,width+": 長い節の末尾を引用したときの強調");
      assert.ok(await deepHighlight.evaluate(node=>node===document.activeElement));
      assert.equal(await section.locator("mark").getByText("文書の重要箇所",{exact:true})
        .getAttribute("data-reader-quote"),null,"文書自体のマーカーを引用に使わない");
      assert.match(new URL(page.url()).hash,new RegExp("revision="+doc.revision+"&section=2$"));
      assert.ok(await panel.getByText(quote,{exact:true}).isVisible(),"同じ文書で前の回答を保持");
      if(width===1440){
        const view=await page.evaluate(()=>({
          top:document.querySelector(".mast").getBoundingClientRect().top,
          article:document.querySelector(".reader-paper").scrollTop,
          chat:document.querySelector(".chat-window").getBoundingClientRect().bottom,
          height:innerHeight,
        }));
        assert.ok(view.top>=0 && view.article>0 && view.chat<=view.height,
          "[citation-split-scroll] 本文だけを送り検索と回答を画面に保つ "+JSON.stringify(view));
        const answer=panel.locator(".reader-turn").last().locator("h3 + p");
        assert.equal(await answer.innerText(),deepQuote);
        await clickable(answer,"[reader-answer-alongside-quote] 長い節の末尾でも右側に引用した回答が見える");
        await clickable(deepHighlight,"同じ画面で引用文を確認できる");
        if(guideCapture) await guideCapture(page,"145-answer-beside-quote",answer);
      }
      await capture(page,width+"-deep-citation");
      const drawer = await drawerFlow(page,doc,width,heading,raw,preview);
      if (width===390 || width===768) {
        // 原文で最後の節を選ぶ。ページ末尾でも同じ見出しに戻れる。
        await activate(raw);
        const launcher = page.getByRole("button",{name:"目次を開く",exact:true});
        await activate(launcher);
        const dialog = page.locator("#reader-drawer");
        await activate(dialog.getByRole("button",{name:"末尾の短い確認",exact:true}));
        const endSource = page.locator("[data-source-section='3']");
        const endPreview = page.locator("#read-section-4 h3");
        const endY = await exposed(endSource,width+": 原文の目次で選んだ末尾");
        assert.ok(await endSource.evaluate(node=>node===document.activeElement));
        await activate(preview);
        const endPreviewY = await exposed(endPreview,width+": プレビューでも目次の末尾を表示");
        await activate(raw);
        const endAgain = await exposed(endSource,width+": 原文に戻っても同じ末尾を表示");
        assert.ok(Math.abs(endAgain-endY)<=3,
          `[reader-toc-last] ${width}:${endY} -> ${endPreviewY} -> ${endAgain}`);
      }

      if (width===1440 || width===390) await checkLongQuestion(page,doc,width,guideCapture);

      positions.push({width,height:850,touch,before,original:originalY,after,mid,rawMid:rawMid.y,citationY,highlightY,deepY,drawer});
    } finally {
      await context.close();
    }
  }
  positions.push(await compactReader(browser,origin,doc));
  return positions;
}

module.exports = readerAnchorFlow;
if (require.main===module) {
  (async()=>{
    const {chromium} = require("playwright");
    const browser = await chromium.launch();
    try { console.log(JSON.stringify(await readerAnchorFlow(browser,process.argv[2]))); }
    finally { await browser.close(); }
  })().catch(error=>{ console.error(error); process.exitCode=1; });
}
