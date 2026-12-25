const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const path = require("node:path");
const {attachmentFlow, questionFlow} = require("./reader145.cjs");
const {openPublication} = require("./publication145.cjs");
const TABLET_JOURNEY_SCENES = [
  "personal-draft","owner-reviewer","owner-writer","owner-published","final-review",
  "reader-metadata-old","reader-metadata-current","published-citation","reader-metadata-reload","citation-reload",
];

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
  const file=path.join(folder,name+".png");
  // 別時点の証跡や前回の画像を同名で上書きしない。
  try {
    await fs.lstat(file);
    throw new Error("画面証跡が既に存在します: "+name);
  } catch(error) {
    if(error.code!=="ENOENT")throw error;
  }
  await page.screenshot({path:file,fullPage:true,animations:"disabled"});
}

async function send(page, portal, token, resource, status, method="GET", data) {
  const reply = await page.request.fetch(new URL("api/"+resource,portal).href,{
    method,headers:{Authorization:"Bearer "+token},data,
  });
  assert.equal(reply.status(),status,resource);
  return reply.json();
}

async function respond(page, suffix, button, status, method="POST", activate=button=>button.click()) {
  const received = page.waitForResponse(r => r.request().method()===method && new URL(r.url()).pathname===suffix);
  await activate(button);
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
  const {group, document, title, revision, filename, contents, revisedContents, scenario} = imported;
  assert.notDeepEqual(revisedContents,contents,"改訂前後の同名XLSXは別の内容");
  const {originalDeadline: longDeadline, revisedDeadline: shortDeadline, question} = scenario;
  const formats = [`**==${shortDeadline}==**。`,`==**${shortDeadline}**==。`];
  const assertStyled = text=>assert.ok(formats.some(value=>text.includes(value)),"太字とマーカーを原文に保存");
  const mobileWidth = browserOptions.isMobile ? browserOptions.viewport.width : null;
  const evidence = mobileWidth===820 ? "same-document-tablet" : !mobileWidth ? "same-document" : null;
  const capturedTablet = new Set();
  async function captureStage(page,scene,anyWidth=false){
    const prefix=evidence||(anyWidth?"same-document-mobile":null);
    if(!evidenceFolder||!prefix)return;
    if(mobileWidth===820){
      assert.ok(TABLET_JOURNEY_SCENES.includes(scene)&&!capturedTablet.has(scene),"タブレット証跡の未登録または重複: "+scene);
    }
    await screenshot(page,prefix+"-"+scene,evidenceFolder);
    if(mobileWidth===820)capturedTablet.add(scene);
  }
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
  // 同じ名前で内容を変更した添付に差し替える。旧版を引き継がない。
  await writer.locator("#keep-files").selectOption([]);
  await writer.getByLabel("追加する添付",{exact:true}).setInputFiles({
    name:filename,mimeType:"application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",buffer:revisedContents,
  });
  await respond(writer,"/api/"+resource+"/personal-draft",button("下書きを保存"),200,"PUT");
  await writer.getByText("下書きを保存しました。",{exact:true}).waitFor();
  async function assertDraft() {
    const {draft} = await owner(resource+"/personal-draft",200);
    assert.equal(draft.text,written);
    assert.deepEqual(draft.attachments,[{name:filename,data:revisedContents.toString("base64")}],
      "[revision-draft-attachment] 個人下書きに改訂済みXLSXを保存");
  }
  await assertDraft();
  await writer.reload();
  await button("自分の作業を読み込む").click();
  await writer.waitForFunction(text=>document.querySelector("#body")?.value===text,written);
  const confirmation = await openPublication(writer);
  assert.deepEqual((await confirmation.getByRole("listitem").allTextContents()).map(s=>s.trim()),["reviewer","writer"]);
  await confirmation.getByRole("button",{name:"キャンセル",exact:true}).click();
  await assertDraft();
  await assertMobileLayout(writer,mobileWidth,"下書きの再読込");
  await captureStage(writer,"personal-draft");
  const sending = await openPublication(writer);
  const pending = await respond(writer,"/api/"+resource+"/revisions",sending.getByRole("button",{name:"申請する",exact:true}),201);
  assert.ok(pending.draft && pending.draft!==revision);

  assert.equal(pending.published,revision);
  // POSTの応答後、画面は作業一覧を再取得して通知を描画する。
  // その前に承認詳細へ移動すると、入力破棄の判定や一覧への移動と競合する。
  await writer.getByText("公開申請しました。",{exact:true}).waitFor();
  await writer.waitForURL(url=>url.hash==="#/workspace");
  const reader = await asActor(browser,"reader-fixture",browserOptions);
  const first = await asActor(browser,"review-fixture",browserOptions);
  const second = await asActor(browser,"editor-fixture",browserOptions);
  let readerTouch = null;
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
    const attachmentPath="/api/"+resource+"/attachments/"+filename;
    async function attachment(rev, status, expectedBytes) {
      const response = await read.request.get(new URL("api/"+resource+"/attachments/"+encodeURIComponent(filename)
        +"?revision="+rev,portal).href,{headers:{Authorization:"Bearer reader-fixture"}});
      assert.equal(response.status(),status);
      if (expectedBytes) assert.deepEqual(await response.body(),expectedBytes);
      else assert.deepEqual(Object.keys(await response.json()),["detail"]);
    }
    await published(revision,longDeadline);
    await attachment(revision,200,contents);
    await attachment(pending.draft,404);
    const approveRoute = new URL("#/workspace/"+document+"?revision="+pending.draft,portal).href;
    const ownerProgress = async (status, assignee, stages) => {
      const loaded=writer.waitForResponse(r=>{
        const url=new URL(r.url());
        return r.request().method()==="GET"&&url.pathname==="/api/"+resource&&
          url.searchParams.get("workspace")==="true"&&url.searchParams.get("revision")===pending.draft;
      });
      if(writer.url()===approveRoute) await writer.reload();
      else await writer.goto(approveRoute);
      const response=await loaded;
      assert.equal(response.status(),200);
      const approved=await response.json();
      assert.deepEqual([approved.id,approved.author,approved.progress.status,approved.progress.assignee,approved.progress.can_vote],
        [pending.draft,"browser-user",status,assignee,false],"[demo145-owner-progress-api]");
      assert.deepEqual(approved.progress.stages.map(row=>[row.label,row.status,row.actor]),stages);
      const panel=writer.getByRole("complementary",{name:"承認状況"});
      const caption=status==="承認待ち"?"公開承認 ／ 現在の担当："+assignee+" ／ 担当者の決定を待つ":"公開承認 ／ 処理結果を確認";
      await panel.getByText(caption,{exact:true}).waitFor();
      const rows=panel.getByRole("row");
      assert.equal(await rows.count(),stages.length+1);
      for(const [i,[label,stage,actor]] of stages.entries()){
        assert.deepEqual(await rows.nth(i+1).getByRole("cell").allTextContents(),[String(i+1),label,stage,actor||"—"],"[demo145-owner-stage-screen]");
      }
      assert.equal(await panel.getByRole("button",{name:"この版を承認",exact:true}).count(),0);
      assert.equal(await panel.getByRole("button",{name:"差し戻す",exact:true}).count(),0);
      assert.equal(await panel.getByRole("button",{name:"公開申請を取り下げる",exact:true}).count(),status==="承認待ち"?1:0);
      assert.equal(approved.settings.published,status==="公開済み"?pending.draft:revision);
      await captureStage(writer,"owner-"+(assignee||"published"),true);
    };
    const readerMetadata = async (page, expected, expectedBytes, scene) => {
      assert.equal(expected.author,"browser-user");
      assert.equal(expected.status,"公開済み");
      assert.equal(expected.title,title);
      const meta=page.locator(".reader-metadata");
      await meta.getByText("作成者："+expected.author,{exact:true}).waitFor();
      assert.equal(await meta.locator(".reader-status").innerText(),expected.status);
      assert.equal(await meta.locator("small").first().innerText(),"第"+expected.number+"版 · 現行 · 公開日 "+expected.published_on+"（日本時間）");
      const mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet";
      assert.deepEqual(expected.attachment_details,[{name:filename,media_type:mime,size:expectedBytes.length}],"[demo145-file-metadata-api]");
      const files=page.getByLabel("文書の添付",{exact:true});
      const row=files.locator(".reader-file").filter({has:page.getByRole("button",{name:"添付 · "+filename,exact:true})});
      await row.getByText(mime+" · "+expectedBytes.length.toLocaleString("en-US")+" バイト",{exact:true}).waitFor();
      assert.equal(await row.count(),1);
      await captureStage(page,"reader-metadata-"+scene,true);
    };
    await ownerProgress("承認待ち","reviewer",[["reviewer","承認待ち",null],["writer","未到達",null]]);
    const review1 = await first.newPage();
    await review1.goto(approveRoute);
    await respond(review1,"/api/"+resource+"/votes",review1.getByRole("button",{name:"この版を承認",exact:true}),200);
    await published(revision,longDeadline);
    await attachment(pending.draft,404);
    await ownerProgress("承認待ち","writer",[["reviewer","承認済み","reviewer"],["writer","承認待ち",null]]);
    // KNOW-006 / #145: 一段だけ承認した時も、実際の読者画面の引用先は旧公開版のまま。
    const duringReview = await reader.newPage();
    await duringReview.goto(new URL("#document/"+document,portal).href);
    await duringReview.getByRole("heading",{name:title,level:1,exact:true}).waitFor();
    await readerMetadata(duringReview,await readerApi(resource,200),contents,"old");
    await questionFlow(duringReview,{question,answer:longDeadline+"。",title,
      version:revision,section:1,document});
    assert.equal(await duringReview.locator("#read-section-1").getByText(shortDeadline,{exact:false}).count(),0,
      "[pending-citation-old-version] 審査中の期限を引用先へ表示しない");
    await attachmentFlow(duringReview,{name:filename,contents,revision});

    const review2 = await second.newPage();
    await review2.goto(approveRoute);
    const diff = review2.getByRole("region",{name:"公開承認の差分"});
    await diff.waitFor();
    assert.ok((await diff.innerText()).includes(longDeadline));
    assert.ok((await diff.innerText()).includes(shortDeadline));
    await review2.getByRole("cell",{name:"承認済み",exact:true}).waitFor();
    await assertMobileLayout(review2,mobileWidth,"最終承認の差分");
    await captureStage(review2,"final-review");
    await respond(review2,"/api/"+resource+"/votes",review2.getByRole("button",{name:"この版を承認",exact:true}),200);
    await published(pending.draft,shortDeadline);
    await ownerProgress("公開済み",null,[["reviewer","承認済み","reviewer"],["writer","承認済み","writer"]]);
    await attachment(pending.draft,200,revisedContents);
    await attachment(revision,404);
    // 旧版を開いていた読者が同じ添付を押しても、新版へ黙って置換しない。
    const oldUrl = duringReview.url();
    const deniedRequest = req => decodeURIComponent(new URL(req.url()).pathname)===attachmentPath;
    const oldAttempts = [];
    let staleDownloads = 0;
    duringReview.on("request",req=>{ if (deniedRequest(req)) oldAttempts.push(new URL(req.url()).searchParams.get("revision")); });
    duringReview.on("download",()=>staleDownloads++);
    const stale = duringReview.waitForResponse(res=>deniedRequest(res.request()));
    await duringReview.getByRole("button",{name:"添付 · "+filename,exact:true}).click();
    const denied = await stale;
    assert.equal(denied.status(),404);
    assert.deepEqual(Object.keys(await denied.json()),["detail"]);
    await duringReview.getByText(/この添付を取得できません。文書一覧から開き直してください。/).first().waitFor();
    assert.equal(duringReview.url(),oldUrl);
    assert.deepEqual(oldAttempts,[revision],"[stale-xlsx-pin] 新版への添付取得を再試行しない");
    assert.equal(staleDownloads,0);
    // 同じ会話の旧引用も、現在の版への置換なしに拒否する。
    const citationRequests = [];
    const citationRoute = req => req.method()==="GET" && new URL(req.url()).pathname==="/api/"+resource;
    duringReview.on("request",req=>{ if (citationRoute(req)) citationRequests.push(new URL(req.url()).searchParams.get("revision")); });
    const failedCitation = duringReview.waitForResponse(res=>citationRoute(res.request()));
    await duringReview.getByRole("button",{name:"引用した版と節を開く",exact:true}).click();
    assert.equal((await failedCitation).status(),404);
    await duringReview.getByText("引用した版を参照できません。別の版への切り替えは行いません。",{exact:true}).waitFor();
    assert.deepEqual(citationRequests,[revision],"[stale-citation-pin] 版を指定しない本文取得に置換しない");
    assert.equal(new URL(duringReview.url()).hash,"#/documents");
    assert.equal(await duringReview.locator("#read-section-1").count(),0);
    assert.equal(await duringReview.getByText(shortDeadline+"。",{exact:true}).count(),0);
    await duringReview.close();

    await read.bringToFront();
    await read.goto(new URL("#document/"+document,portal).href);
    // 新しい読者ページで他の役割のタブから戻った後、実際の操作前にエミュレートしたタッチを再指定する。
    // レイアウト判定の値を置き換えず、操作中も実際のmaxTouchPointsを検査する。
    readerTouch=browserOptions.hasTouch ? await reader.newCDPSession(read) : null;
    if(readerTouch) await readerTouch.send("Emulation.setTouchEmulationEnabled",{enabled:true,maxTouchPoints:1});
    await read.getByRole("heading",{name:title,level:1,exact:true}).waitFor();
    await assertMobileLayout(read,mobileWidth,"新しい読者画面");
    // Chromiumのタッチ設定は複数ページやダウンロードの後に失われることがある。
    // 次の実操作の前に再設定し、DOM上で信頼されたtouchイベントが生じることも検査する。
    const activateReader=async target=>{
      if(!readerTouch) return target.click();
      await readerTouch.send("Emulation.setTouchEmulationEnabled",{enabled:true,maxTouchPoints:1});
      await target.evaluate(el=>{
        window.demo145Pointer=null;
        el.addEventListener("pointerdown",e=>{
          window.demo145Pointer=[e.pointerType,e.isTrusted,navigator.maxTouchPoints];
        },{once:true,capture:true});
      });
      await target.tap();
      const pointer=await read.evaluate(()=>window.demo145Pointer);
      assert.ok(pointer&&pointer[0]==="touch"&&pointer[1]&&pointer[2]>0,"[demo145-trusted-touch] "+JSON.stringify(pointer));
    };
    async function checkPostDownloadTouch(){
      if(!readerTouch) return;
      const here=read.url();
      const raw=read.getByRole("button",{name:"原文",exact:true}),preview=read.getByRole("button",{name:"プレビュー",exact:true});
      await activateReader(raw);
      assert.equal(await raw.getAttribute("aria-pressed"),"true");
      await read.locator("[data-source-section='0']").getByText(shortDeadline,{exact:false}).waitFor();
      await activateReader(preview);
      assert.equal(await preview.getAttribute("aria-pressed"),"true");
      await read.locator("#read-section-1 strong mark").getByText(shortDeadline,{exact:true}).waitFor();
      assert.equal(read.url(),here,"[demo145-touch-after-download-version]");
    }
    const current=await readerApi(resource,200);
    assert.equal(current.id,pending.draft);
    await readerMetadata(read,current,revisedContents,"current");
    const pane = read.locator(".reader-ai");
    await activateReader(pane.locator("summary"));
    await pane.getByRole("textbox",{name:"質問を入力"}).fill(question);
    const ai = await respond(read,"/api/answers",pane.getByRole("button",{name:"質問する",exact:true}),200,"POST",activateReader);
    assertStyled(ai.answer);
    assert.deepEqual(ai.citations.map(hit=>[hit.document,hit.revision,hit.section]),[[document,pending.draft,1]]);
    const shown = pane.locator(".reader-turn h3 + p");
    await shown.waitFor();
    assert.equal(await shown.innerText(),shortDeadline+"。","添付と同じ版の整形済み根拠はMarkdown記号を読み手に露出しない");
    assert.deepEqual(ai.citations.map(hit=>[hit.title,hit.number,hit.heading]),[[title,current.number,scenario.heading]],"[demo145-citation-metadata-api]");
    await pane.getByText("参照元："+title+" · 第"+current.number+"版 · §1 "+scenario.heading,{exact:true}).waitFor();
    await activateReader(pane.getByRole("button",{name:"引用した版と節を開く",exact:true}));
    await read.waitForURL(new RegExp("revision="+pending.draft+"&section=1$"));
    const section = read.locator("#read-section-1.citation-selected");
    await section.locator("strong mark").getByText(shortDeadline,{exact:true}).waitFor();
    assert.equal(await shown.innerText(),shortDeadline+"。");
    await attachmentFlow(read,{name:filename,contents:revisedContents,revision:pending.draft,activate:activateReader});
    await checkPostDownloadTouch();
    await assertMobileLayout(read,mobileWidth,"公開版の引用と添付");
    await captureStage(read,"published-citation");

    const exact = resource+"?revision="+pending.draft;
    const stored = await readerApi(exact,200);
    assertStyled(stored.sections[0].text);
    const literal = '<span data-answer-probe="literal">合成の文字列</span>';
    const literalQuestion = "回答をそのまま文字で表示";
    // ダウンロード後も前面の読者と実タッチを使用する。非表示の回答は製品仕様で破棄される。
    await read.bringToFront();
    await read.waitForFunction(()=>document.visibilityState==="visible");
    await read.route("**/api/answers",route=>{
      assert.deepEqual(route.request().postDataJSON(),{query:literalQuestion,document});
      return route.fulfill({status:200,json:{...ai,answer:literal}});
    },{times:1});
    await pane.getByRole("textbox",{name:"質問を入力"}).fill(literalQuestion);
    // 回答HTTPの受信と、現在の公開版・閲覧権限を再確認したHTTPの両方が必要。
    const permission = read.waitForResponse(response => {
      const url = new URL(response.url());
      return response.request().method()==="GET" && url.pathname==="/api/catalog" &&
        url.searchParams.getAll("references").includes(document);
    });
    try {
      const [reply,checked] = await Promise.all([
        respond(read,"/api/answers",pane.getByRole("button",{name:"質問する",exact:true}),200,"POST",activateReader),
        permission,
      ]);
      assert.equal(reply.answer,literal);
      assert.deepEqual(reply.citations,ai.citations);
      assert.equal(checked.status(),200);
      assert.deepEqual((await checked.json()).permitted.map(row=>[row.id,row.revision,!!row.requires_request]),
        [[document,pending.draft,false]],"[demo145-literal-current-permission]");
      const turn = pane.locator(".reader-turn").last();
      await turn.locator(".reader-question").getByText(literalQuestion,{exact:true}).waitFor();
      const probe = turn.locator("h3 + p");
      await probe.getByText(literal,{exact:true}).waitFor();
      assert.equal(await probe.innerText(),literal);
      assert.equal(await read.locator("[data-answer-probe]").count(),0);
    } catch(error) {
      console.error("[demo145-literal-diagnostic]",JSON.stringify(await read.evaluate(()=>({
        visible:document.visibilityState,open:document.querySelector(".reader-ai")?.open,
        busy:document.querySelector(".reader-ask")?.getAttribute("aria-busy"),
        feedback:document.querySelector("[data-reader-answer-feedback]")?.textContent,
        turns:document.querySelectorAll(".reader-turn").length,
        url:location.hash,
      }))));
      throw error;
    }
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
    try {
      await read.reload();
      // 再読込後も、Chromiumの実行環境によらず同じタッチ入力を再設定する。
      if (readerTouch) await readerTouch.send("Emulation.setTouchEmulationEnabled",{enabled:true,maxTouchPoints:1});
      await section.getByText("引用した節",{exact:true}).waitFor();
      assert.equal(read.url(),citationUrl);
      assert.ok(requests.length>0 && requests.every(id=>id===pending.draft),
        "[citation-reload-version] 版を指定しない本文取得に置き換えない");
      await section.locator("strong mark").getByText(shortDeadline,{exact:true}).waitFor();
      await readerMetadata(read,current,revisedContents,"reload");
      await attachmentFlow(read,{name:filename,contents:revisedContents,revision:pending.draft,activate:activateReader});
      await checkPostDownloadTouch();
      await assertMobileLayout(read,mobileWidth,"引用URLを再読込した後の添付");
      if (mobileWidth===820) await captureStage(read,"citation-reload");
    } finally {
      read.off("request",observeRevision);
    }
    if(mobileWidth===820&&evidenceFolder)
      assert.deepEqual([...capturedTablet].sort(),[...TABLET_JOURNEY_SCENES].sort(),"タブレット証跡全場面を保存");
  } finally {
    await readerTouch?.detach();
    await Promise.all([reader.close(),first.close(),second.close()]);
  }
}

module.exports = {sameDocumentRevision,TABLET_JOURNEY_SCENES,screenshot};
