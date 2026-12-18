const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const path = require("node:path");
const {attachmentFlow, questionFlow} = require("./reader145.cjs");
const {openPublication} = require("./publication145.cjs");

async function assertMobileLayout(page, mobileWidth, stage) {
  if (!mobileWidth) return;
  const dimensions=await page.evaluate(()=>({
    width:innerWidth, content:document.documentElement.scrollWidth, touchPoints:navigator.maxTouchPoints,
  }));
  assert.equal(dimensions.width,mobileWidth,stage+"の表示幅");
  assert.ok(dimensions.touchPoints>0 && dimensions.content<=dimensions.width,stage+JSON.stringify(dimensions));
}

async function screenshot(page, name, folder) {
  if (!folder) return;
  await fs.mkdir(folder,{recursive:true});
  await page.screenshot({path:path.join(folder,name+".png"),fullPage:true,animations:"disabled"});
}

async function send(page, portal, token, resource, status, method="GET", data) {
  const reply = await page.request.fetch(new URL("api/"+resource,portal).href,{
    method,headers:{Authorization:"Bearer "+token},data,
  });
  assert.equal(reply.status(),status,resource);
  return reply.json();
}

async function respond(page, suffix, button, status, method="POST") {
  const received = page.waitForResponse(r => r.request().method()===method && new URL(r.url()).pathname===suffix);
  await button.click();
  const reply = await received;
  assert.equal(reply.status(),status,suffix);
  return reply.json();
}

async function asActor(browser, token, browserOptions) {
  const context = await browser.newContext({locale:"ja-JP",viewport:{width:1440,height:900},...browserOptions});
  await context.addInitScript(value=>localStorage.setItem("access",value),token);
  return context;
}

async function editFormat(writer, button, longDeadline, shortDeadline, formats) {
  await button("整形編集").click();
  const paragraph = writer.locator("#rich-body p[data-rich-block=p]").first();
  assert.equal(await paragraph.innerText(),longDeadline+"。");
  await paragraph.click();
  await writer.keyboard.press("Home");
  await writer.keyboard.press("Shift+End");
  await writer.keyboard.insertText(shortDeadline+"。");
  await writer.waitForFunction(text=>document.querySelector("#rich-body p[data-rich-block=p]").innerText===text,shortDeadline+"。");
  async function select(){
    await writer.keyboard.press("Home");
    for (const _character of shortDeadline) await writer.keyboard.press("Shift+ArrowRight");
    assert.equal(await writer.evaluate(()=>window.getSelection().toString()),shortDeadline);
  }
  await select();
  await button("太字").click();
  await select();
  await button("マーカー").click();
  await writer.waitForFunction(values=>values.some(value=>document.querySelector("#body").value.includes(value)),formats);
  return writer.locator("#body").inputValue();
}

async function sameDocumentRevision(browser, writer, portal, imported, browserOptions = {}, evidenceFolder = process.env.FUMITSUGI_VERTICAL_EVIDENCE_DIR) {
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const {group, document, title, revision, filename, contents, scenario} = imported;
  const {originalDeadline: longDeadline, revisedDeadline: shortDeadline, question} = scenario;
  const formats = [`**==${shortDeadline}==**。`,`==**${shortDeadline}**==。`];
  const assertStyled = text=>assert.ok(formats.some(value=>text.includes(value)),"太字とマーカーを原文に保存");
  const mobileWidth = browserOptions.isMobile ? browserOptions.viewport.width : null;
  const evidence = mobileWidth===820 ? "same-document-tablet" : !mobileWidth ? "same-document" : null;
  const resource = "documents/"+document;
  const owner = (endpoint,status,method,data)=>send(writer,portal,"browser-fixture",endpoint,status,method,data);
  const work = await owner(resource+"?workspace=true",200);
  await owner(resource+"/settings",200,"PUT",{
    expected:work.settings.sequence,project:group,steps:["person/reviewer","person/writer"],
  });
  const button = name=>writer.getByRole("button",{name,exact:true});
  const edit = new URL("#/workspace/"+document,portal).href;
  await writer.goto(edit);
  const written = await editFormat(writer,button,longDeadline,shortDeadline,formats);
  assertStyled(written);
  await assertMobileLayout(writer,mobileWidth,"整形編集");
  assert.ok(written.includes("|明細|経理|") && written.includes("./"+filename));
  await respond(writer,"/api/"+resource+"/personal-draft",button("下書きを保存"),200,"PUT");
  await writer.getByText("下書きを保存しました。",{exact:true}).waitFor();
  assert.equal((await owner(resource+"/personal-draft",200)).draft.text,written);
  await writer.reload();
  await button("自分の作業を読み込む").click();
  await writer.waitForFunction(text=>document.querySelector("#body")?.value===text,written);
  const confirmation = await openPublication(writer);
  assert.deepEqual((await confirmation.getByRole("listitem").allTextContents()).map(s=>s.trim()),["reviewer","writer"]);
  await confirmation.getByRole("button",{name:"キャンセル",exact:true}).click();
  assert.equal((await owner(resource+"/personal-draft",200)).draft.text,written);
  await assertMobileLayout(writer,mobileWidth,"下書きの再読込");
  if (evidence) await screenshot(writer,evidence+"-personal-draft",evidenceFolder);
  const sending = await openPublication(writer);
  const pending = await respond(writer,"/api/"+resource+"/revisions",sending.getByRole("button",{name:"申請する",exact:true}),201);
  assert.ok(pending.draft && pending.draft!==revision);

  const reader = await asActor(browser,"reader-fixture",browserOptions);
  const first = await asActor(browser,"review-fixture",browserOptions);
  const second = await asActor(browser,"editor-fixture",browserOptions);
  try {
    const read = await reader.newPage();
    const readerApi = (endpoint,status,method,data)=>send(read,portal,"reader-fixture",endpoint,status,method,data);
    async function published(expected, deadline) {
      const current = await readerApi(resource,200);
      assert.equal(current.id,expected);
      assert.ok(current.sections[0].text.includes(deadline));
      const reply = await readerApi("answers",200,"POST",{query:question,document});
      assert.ok(reply.answer.includes(deadline),JSON.stringify({query:question,expected:deadline,
        answer:reply.answer,citations:reply.citations}));
      assert.deepEqual(reply.citations.map(hit=>[hit.document,hit.revision,hit.section]),[[document,expected,1]]);
    }
    await published(revision,longDeadline);
    const approveRoute = new URL("#/workspace/"+document+"?revision="+pending.draft,portal).href;
    const review1 = await first.newPage();
    await review1.goto(approveRoute);
    await respond(review1,"/api/"+resource+"/votes",review1.getByRole("button",{name:"この版を承認",exact:true}),200);
    await published(revision,longDeadline);
    // KNOW-006 / #145: 一段だけ承認した時も、実際の読者画面の引用先は旧公開版のまま。
    const duringReview = await reader.newPage();
    try {
      await duringReview.goto(new URL("#document/"+document,portal).href);
      await duringReview.getByRole("heading",{name:title,level:1,exact:true}).waitFor();
      await questionFlow(duringReview,{question,answer:longDeadline+"。",title,
        version:revision,section:1,document});
      assert.equal(await duringReview.locator("#read-section-1").getByText(shortDeadline,{exact:false}).count(),0,
        "[pending-citation-old-version] 審査中の期限を引用先へ表示しない");
      await attachmentFlow(duringReview,{name:filename,contents,revision});
    } finally {
      await duringReview.close();
    }

    const review2 = await second.newPage();
    await review2.goto(approveRoute);
    const diff = review2.getByRole("region",{name:"公開承認の差分"});
    await diff.waitFor();
    assert.ok((await diff.innerText()).includes(longDeadline));
    assert.ok((await diff.innerText()).includes(shortDeadline));
    await review2.getByRole("cell",{name:"承認済み",exact:true}).waitFor();
    await assertMobileLayout(review2,mobileWidth,"最終承認の差分");
    if (evidence) await screenshot(review2,evidence+"-final-review",evidenceFolder);
    await respond(review2,"/api/"+resource+"/votes",review2.getByRole("button",{name:"この版を承認",exact:true}),200);
    await published(pending.draft,shortDeadline);

    await read.goto(new URL("#document/"+document,portal).href);
    await read.getByRole("heading",{name:title,level:1,exact:true}).waitFor();
    const pane = read.locator(".reader-ai");
    await pane.locator("summary").click();
    await pane.getByRole("textbox",{name:"質問を入力"}).fill(question);
    const ai = await respond(read,"/api/answers",pane.getByRole("button",{name:"質問する",exact:true}),200);
    assertStyled(ai.answer);
    assert.deepEqual(ai.citations.map(hit=>[hit.document,hit.revision,hit.section]),[[document,pending.draft,1]]);
    const shown = pane.locator(".reader-turn h3 + p");
    await shown.waitFor();
    assert.equal(await shown.innerText(),shortDeadline+"。","添付と同じ版の整形済み根拠はMarkdown記号を読み手に露出しない");
    await pane.getByRole("button",{name:"引用した版と節を開く",exact:true}).click();
    await read.waitForURL(new RegExp("revision="+pending.draft+"&section=1$"));
    const section = read.locator("#read-section-1.citation-selected");
    await section.locator("strong mark").getByText(shortDeadline,{exact:true}).waitFor();
    assert.equal(await shown.innerText(),shortDeadline+"。");
    await attachmentFlow(read,{name:filename,contents,revision:pending.draft});
    await assertMobileLayout(read,mobileWidth,"公開版の引用と添付");
    if (evidence) await screenshot(read,evidence+"-published-citation",evidenceFolder);

    const exact = resource+"?revision="+pending.draft;
    const stored = await readerApi(exact,200);
    assertStyled(stored.sections[0].text);
    const literal = '<span data-answer-probe="literal">合成の文字列</span>';
    await read.route("**/api/answers",route=>route.fulfill({status:200,json:{...ai,answer:literal}}),{times:1});
    await pane.getByRole("textbox",{name:"質問を入力"}).fill("回答をそのまま文字で表示");
    await respond(read,"/api/answers",pane.getByRole("button",{name:"質問する",exact:true}),200);
    const probe = pane.locator(".reader-turn h3 + p").last();
    await probe.getByText(literal,{exact:true}).waitFor();
    assert.equal(await probe.innerText(),literal);
    assert.equal(await read.locator("[data-answer-probe]").count(),0);
    const retained = await readerApi(exact,200);
    assert.equal(retained.id,stored.id);
    assert.deepEqual(retained.sections,stored.sections);
    assert.deepEqual(retained.attachment_details,stored.attachment_details);

    // KNOW-006 / #145: ブラウザーの再読込後も、共有URLの同じ版・節と添付を保持する。
    const citationUrl = read.url();
    const requests = [];
    const observeRevision = request => {
      const url = new URL(request.url());
      if (request.method()==="GET" && url.pathname==="/api/"+resource) {
        requests.push(url.searchParams.get("revision"));
      }
    };
    read.on("request",observeRevision);
    const touch = browserOptions.hasTouch ? await reader.newCDPSession(read) : null;
    try {
      await read.reload();
      // 再読込後も、Chromiumの実行環境によらず同じタッチ入力を再設定する。
      if (touch) await touch.send("Emulation.setTouchEmulationEnabled",{enabled:true,maxTouchPoints:1});
      await section.getByText("引用した節",{exact:true}).waitFor();
      assert.equal(read.url(),citationUrl);
      assert.ok(requests.length>0 && requests.every(id=>id===pending.draft),
        "[citation-reload-version] 版を指定しない本文取得に置き換えない");
      await section.locator("strong mark").getByText(shortDeadline,{exact:true}).waitFor();
      await attachmentFlow(read,{name:filename,contents,revision:pending.draft});
      await assertMobileLayout(read,mobileWidth,"引用URLを再読込した後の添付");
      if (mobileWidth===820) await screenshot(read,evidence+"-citation-reload",evidenceFolder);
    } finally {
      read.off("request",observeRevision);
      await touch?.detach();
    }
  } finally {
    await Promise.all([reader.close(),first.close(),second.close()]);
  }
}

module.exports = {sameDocumentRevision};
