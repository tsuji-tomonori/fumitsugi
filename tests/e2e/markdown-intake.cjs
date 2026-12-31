const assert = require("node:assert/strict");
const { execFileSync } = require("node:child_process");
const { mkdirSync } = require("node:fs");
const path = require("node:path");
const {outlinedScreenshot} = require("./comparison.cjs");
const {openPublication, submitPublication} = require("./flows/publication145.cjs");

const travel = {
  groupName: "経理部（受入用）", title: "国内出張ガイド", heading: "精算期限",
  originalDeadline: "帰着後5営業日以内", revisedDeadline: "帰着後3営業日以内",
  question: "出張の精算はいつまで？", sheet: "旅費精算書.xlsx", link: "旅費精算書を添付から確認", cell: 5, revisedCell: 3,
};
const inspection = {
  groupName: "保全部（受入用）", title: "設備点検ガイド", heading: "報告期限",
  originalDeadline: "点検後7営業日以内", revisedDeadline: "点検後2営業日以内",
  question: "設備点検の報告はいつまで？", sheet: "設備点検票.xlsx", link: "設備点検票を添付から確認", cell: 7, revisedCell: 2,
};

function workbookFixture(cell) {
  const python = process.env.VIRTUAL_ENV ? path.join(process.env.VIRTUAL_ENV, "bin/python") : "python";
  return execFileSync(python, ["-c", [
    "import io, sys, zipfile",
    "out = io.BytesIO()",
    "cell = int(sys.argv[1])",
    "sheet = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'",
    "document = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'",
    "package = 'http://schemas.openxmlformats.org/package/2006/relationships'",
    "contents = 'http://schemas.openxmlformats.org/package/2006/content-types'",
    "files = {",
    "    '[Content_Types].xml': f'<Types xmlns=\"{contents}\"><Default Extension=\"rels\" ContentType=\"application/vnd.openxmlformats-package.relationships+xml\"/><Override PartName=\"/xl/workbook.xml\" ContentType=\"application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml\"/><Override PartName=\"/xl/worksheets/sheet1.xml\" ContentType=\"application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml\"/></Types>',",
    "    '_rels/.rels': f'<Relationships xmlns=\"{package}\"><Relationship Id=\"r1\" Type=\"{document}/officeDocument\" Target=\"xl/workbook.xml\"/></Relationships>',",
    "    'xl/workbook.xml': f'<workbook xmlns=\"{sheet}\" xmlns:r=\"{document}\"><sheets><sheet name=\"旅費精算\" sheetId=\"1\" r:id=\"r1\"/></sheets></workbook>',",
    "    'xl/_rels/workbook.xml.rels': f'<Relationships xmlns=\"{package}\"><Relationship Id=\"r1\" Type=\"{document}/worksheet\" Target=\"worksheets/sheet1.xml\"/></Relationships>',",
    "    'xl/worksheets/sheet1.xml': f'<worksheet xmlns=\"{sheet}\"><sheetData><row r=\"1\"><c r=\"A1\" t=\"n\"><v>{cell}</v></c></row></sheetData></worksheet>',",
    "}",
    "with zipfile.ZipFile(out, 'w') as archive:",
    "    for name, content in files.items():",
    "        archive.writestr(zipfile.ZipInfo(name), content)",
    "sys.stdout.buffer.write(out.getvalue())",
  ].join("\n"), String(cell)]);
}

async function markdownIntake(page, portal, screenshots, scenario = travel, {narrow = false, fixedViewport = false, checkpoint,guideCapture} = {}) {
  const {groupName, title, heading, originalDeadline, sheet: filename, link, cell} = scenario;
  const api = async (endpoint, method = "GET", data) => {
    const response = await page.request.fetch(new URL("api/" + endpoint, portal).href, {
      method, headers: { Authorization: "Bearer browser-fixture" }, data,
    });
    assert.ok(response.ok(), `HTTP ${response.status()}`);
    return response;
  };
  const group = await (await api("groups", "POST", {
    name: groupName, kind: "プロジェクト", leaders: ["browser-user"], members: ["reviewer", "writer"],
  })).json();
  await page.goto(new URL("#/workspace", portal).href);
  await page.locator(".workspace").waitFor();
  await page.locator("details.create > summary").click();
  const destination = page.locator("#import-destination");
  const projects = page.locator("#project");
  assert.equal(await destination.innerText(),await projects.locator("option:checked").innerText());
  await projects.selectOption(group.id);
  assert.equal(await destination.innerText(),groupName,"[intake-target] 取り込み欄に実際の保存先を表示");

  const attachment = `[${link}](./${filename})`;
  const markdown = {name: title + ".md", mimeType: "text/markdown", buffer: Buffer.from(
    `# ${title}\n\n## ${heading}\n${originalDeadline}。\n|確認|担当|\n|---|---|\n|明細|経理|\n${attachment}\n`
  )};
  const sheet = {name: filename, mimeType: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    buffer: workbookFixture(cell)};
  const missing = filename + "：リンク先の添付を追加してください。";
  const selectedAttachment = page.getByRole("checkbox", {name: new RegExp(filename.replace(".", "\\."))});
  const importButton = page.getByRole("button", { name: "取り込んで編集", exact: true });
  const chooser = page.getByLabel("ファイルを選択", { exact: true });
  const queue = page.getByLabel("選択中のファイル");
  const fails = page.locator("#import-errors");
  const writes = [];
  const documentMutations = [];
  page.on("request", request => {
    if (!new URL(request.url()).pathname.startsWith("/api/documents")) return;
    if (request.method() === "POST") writes.push(request.url());
    if (["POST","PUT","PATCH","DELETE"].includes(request.method())) documentMutations.push(request.method());
  });
  await chooser.setInputFiles(markdown);
  await importButton.click();
  const missingNotice = fails.getByText(missing,{exact:true});
  await missingNotice.waitFor();
  assert.ok(await chooser.evaluate(input => document.activeElement === input),
    "[intake-missing-picker-focus] 不足した添付を追加できるファイル選択へ戻る");
  const describesMissing = async () => {
    const description = (await chooser.getAttribute("aria-describedby") || "").split(/\s+/);
    assert.ok(description.includes(await missingNotice.getAttribute("id")),
      "[intake-missing-picker-description] 添付名とエラーをファイル選択に結び付ける");
  };
  await describesMissing();
  assert.deepEqual(writes, []);
  assert.equal(await queue.locator("li").count(), 1);
  if (guideCapture) await guideCapture(page,"100-intake-missing",chooser);
  if (screenshots) {
    mkdirSync(screenshots, {recursive:true});
    const originalViewport = page.viewportSize();
    await page.setViewportSize({width:390,height:844});
    try {
      await chooser.scrollIntoViewIfNeeded();
      const box = await missingNotice.boundingBox();
      assert.ok(box && box.y >= 0 && box.y + box.height <= 844,
        "選択欄と不足した添付の案内を同時に記録する");
      await outlinedScreenshot(page,chooser,path.join(screenshots,"145-import-missing-attachment.png"));
    } finally {
      await page.setViewportSize(originalViewport);
    }
  }
  const unrelated = {name:"担当メモ.txt",mimeType:"text/plain",buffer:Buffer.from("合成メモ")};
  await chooser.setInputFiles(unrelated);
  await missingNotice.waitFor();
  await describesMissing();
  assert.equal(await queue.locator("li").count(),2);
  assert.deepEqual(writes,[]);
  await queue.getByRole("button",{name:"担当メモ.txt（2件目）を外す",exact:true}).click();
  await chooser.setInputFiles({ ...sheet, buffer: Buffer.alloc(525001) });
  await fails.getByText(filename+"：添付1件").waitFor();
  await queue.getByRole("button", {name:filename+"（2件目）を外す",exact:true}).click();
  await page.locator("#markdown-import").evaluate((target, file) => {
    const transfer = new DataTransfer();
    transfer.items.add(new File([new Uint8Array(file.bytes)], file.name, { type: file.mimeType }));
    target.dispatchEvent(new DragEvent("drop", { dataTransfer: transfer, bubbles: true, cancelable: true }));
  }, { name: sheet.name, mimeType: sheet.mimeType, bytes: Array.from(sheet.buffer) });
  await missingNotice.waitFor({state:"hidden"});
  assert.equal(await chooser.getAttribute("aria-describedby"),null,"[intake-missing-cleared]");
  assert.equal(await queue.getByText(/読み込み済み/).count(),1,"先に読み込んだMarkdownを保持する");
  await chooser.setInputFiles(sheet);
  await fails.getByText(filename+"：名前が重複しています。",{exact:true}).waitFor();
  assert.equal(await queue.locator("li").nth(1).getByText("要確認",{exact:true}).count(),0,
    "同じ名前で先に選んだ添付は重複エラーにしない");
  assert.equal(await queue.locator("li").nth(2).getByText("要確認",{exact:true}).count(),1,
    "同じ名前で後から選んだ添付だけを示す");
  await importButton.click();
  await queue.locator("li:nth-child(3):focus").waitFor({timeout:5000});
  assert.equal(await missingNotice.count(),0,"[intake-duplicate-not-missing] 同梱済みの添付を追加するよう求めない");
  assert.equal(await chooser.getAttribute("aria-describedby"),null);
  assert.equal(await page.locator("#project").inputValue(),group.id);
  assert.equal(await queue.getByText(/読み込み済み/).count(),1);
  assert.deepEqual(documentMutations,[],"[intake-duplicate-no-write]");
  if (guideCapture) await guideCapture(page,"100-intake-duplicate",queue.locator("li").nth(2));
  await queue.getByRole("button", {name:filename+"（3件目）を外す",exact:true}).click();
  assert.equal(await queue.locator("li").count(), 2);
  assert.equal(await page.getByText(/取り込み内容を確認してください/).count(),0,
    "重複を解消した後は取り込みエラーの案内を残さない");
  if (!fixedViewport) await page.setViewportSize({ width: 390, height: 844 });
  assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  const capture = async (name) => {
    if (!screenshots) return;
    mkdirSync(screenshots, { recursive: true });
    await page.locator("#markdown-import").evaluate(el => el.scrollIntoView({block:"center"}));
    const selected = await queue.boundingBox();
    const action = await importButton.boundingBox();
    const viewport = page.viewportSize();
    assert.ok(selected && action && selected.y >= 0 && action.y + action.height <= viewport.height,
      `ファイル名と取り込み操作を同じ画面に記録する ${JSON.stringify({selected,action,viewport})}`);
    await outlinedScreenshot(page, importButton, path.join(screenshots, name + ".png"));
  };
  await capture(fixedViewport ? "145-import-tablet" : "145-import-mobile");
  if (!narrow && !fixedViewport) {
    await page.setViewportSize({ width: 820, height: 1180 });
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    await capture("145-import-tablet");
    await page.setViewportSize({ width: 1280, height: 800 });
    await capture("145-import-desktop");
  }
  await importButton.click();
  await page.locator("#title").waitFor();
  assert.equal(writes.length, 1);
  assert.equal(await page.locator("#title").inputValue(),title);
  assert.ok((await page.locator("#body").inputValue()).includes(attachment));
  await selectedAttachment.waitFor();
  const previewButton = page.getByText("保存前のプレビュー", {exact:true});
  const preview = page.locator("#preview-content");
  const previewLink = preview.locator(".attachment-link").filter({hasText:link});
  const importedPreview = async () => {
    try { await previewLink.waitFor({state:"visible",timeout:6000}); }
    catch (cause) { throw new Error("[intake-preview-attachment-missing] 保存前の表示に添付名を結び付ける", {cause}); }
    const previewAttachmentTitle=await previewLink.getAttribute("title");
    assert.equal(previewAttachmentTitle,"添付：" + filename,"[intake-preview-attachment]");
    assert.deepEqual(await preview.locator("th").allTextContents(), ["確認","担当"]);
  };
  const beforePreview = documentMutations.length;
  const beforePreviewBody=await page.locator("#body").inputValue();
  await previewButton.click();
  await importedPreview();
  if (guideCapture) await guideCapture(page,"100-intake-preview",previewLink);
  if (screenshots) {
    const prior = page.viewportSize();
    await page.setViewportSize({width:390,height:844});
    try {
      await previewLink.scrollIntoViewIfNeeded();
      await outlinedScreenshot(page,previewLink,path.join(screenshots,"145-import-before-save-preview.png"));
    } finally { await page.setViewportSize(prior); }
  }
  await selectedAttachment.uncheck();
  await previewLink.waitFor({state:"hidden",timeout:6000});
  assert.equal(await previewLink.isVisible(),false,"[intake-preview-link-unselected]");
  assert.deepEqual(await preview.locator("th").allTextContents(), ["確認","担当"],
    "[intake-preview-unselected] 選択解除しても表と本文を保つ");
  assert.equal(await page.locator("#body").inputValue(),beforePreviewBody,"[intake-preview-body-retained]");
  assert.equal(documentMutations.length,beforePreview,"[intake-preview-no-submit] プレビューでは文書を保存しない");
  await submitPublication(page);
  await page.getByText(missing,{exact:true}).waitFor();
  assert.equal(writes.length, 1);
  await selectedAttachment.check();
  await importedPreview();
  await page.getByRole("button", { name: "下書きを保存", exact: true }).click();
  await page.getByText("下書きを保存しました。", { exact: true }).waitFor();
  await checkpoint?.("saved", page);
  await page.reload();
  await page.getByRole("button", { name: "自分の作業を読み込む", exact: true }).click();
  await page.getByRole("option", { name: sheet.name, exact: true }).waitFor();
  await previewButton.click();
  await importedPreview();
  const confirm = await openPublication(page);
  assert.match(await confirm.innerText(), /承認なしで公開/);
  await confirm.getByRole("button", {name:"キャンセル",exact:true}).click();
  assert.equal(writes.length, 1);
  if (guideCapture) {
    const operations = [];
    page.on("request", request => {
      if (request.url().endsWith("/office") && request.method()==="POST") operations.push(request.postDataJSON().action);
    });
    await page.getByRole("button",{name:filename+"を編集",exact:true}).click();
    await page.locator("#office-status").filter({hasText:"新規作成またはファイルの取込"}).waitFor();
    const data = await page.locator("#office-file").evaluate(async field=>Array.from(new Uint8Array(await field.files[0].arrayBuffer())));
    assert.deepEqual(Buffer.from(data),sheet.buffer,"[intake-office-original] 保存した添付をそのまま選択");
    assert.ok(operations.includes("open") && operations.every(op=>["open","sync"].includes(op)),
      "[intake-office-confirm] 明示的な確認前にファイルを送信しない");
    await page.getByRole("button",{name:"本文の編集に戻る",exact:true}).click();
  }
  await submitPublication(page);
  await page.getByText("公開しました。", { exact: true }).waitFor();
  const listing = await (await api("documents")).json();
  const entry = listing.find(row => row.title === title);
  assert.ok(entry);
  const published = await (await api("documents/" + entry.id)).json();
  assert.deepEqual(published.attachments, [sheet.name]);
  assert.equal(published.sections[0].heading,heading);
  assert.ok(published.sections[0].text.includes(originalDeadline));
  const file = await api(`documents/${entry.id}/attachments/${encodeURIComponent(sheet.name)}`);
  assert.deepEqual(await file.body(), sheet.buffer);
  await checkpoint?.("restored", page);
  return {group:group.id,document:entry.id,title:entry.title,revision:published.id,filename:sheet.name,contents:sheet.buffer,scenario};
}

// UI-065: 取込・新規追加と公開済み添付の引継ぎ・新規追加は別々の編集経路。
async function attachmentPreviewSources100(browser,portal,guideCapture) {
  const context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:900}});
  try {
    const actor="editor-fixture",owner="browser-fixture",outsider="document-recovery-reader-fixture";
    async function request(endpoint,method="GET",data,token=actor){
      return context.request.fetch(new URL("api/"+endpoint,portal).href,{method,data,headers:{Authorization:"Bearer "+token}});
    }
    async function api(endpoint,method="GET",data,token=actor,status=200){
      const result=await request(endpoint,method,data,token);
      assert.equal(result.status(),status,endpoint+" "+await result.text());
      return result.json();
    }
    const identity=await api("me");
    assert.equal(identity.subject,"writer");assert.equal(identity.admin,false);
    const group=await api("groups","POST",{kind:"プロジェクト",name:"添付の選択と引継ぎ（受入用）",leaders:["browser-user"],members:["writer"]},owner,201);
    const page=await context.newPage(),errors=[],external=[],writes=[];
    page.on("pageerror",e=>errors.push(e.message));
    page.on("request",r=>{
      if(!r.url().startsWith(portal))external.push(r.url());
      if(r.url().startsWith(portal+"api/")&&["POST","PUT","PATCH","DELETE"].includes(r.method()))writes.push(r);
    });
    await page.addInitScript(()=>localStorage.setItem("access","editor-fixture"));
    await page.goto(new URL("#/workspace",portal).href);
    await page.locator("details.create > summary").click();await page.locator("#project").selectOption(group.id);
    await page.getByText("文書の公開条件・閲覧範囲　上位設定を継承",{exact:true}).click();
    await page.locator("#viewers").selectOption(group.id);
    const imported={name:"取り込み資料.txt",mimeType:"text/plain",buffer:Buffer.from("取込された原本")};
    const added={name:"補足資料.txt",mimeType:"text/plain",buffer:Buffer.from("追加した原本")};
    const next={name:"改訂補足.txt",mimeType:"text/plain",buffer:Buffer.from("改訂時の追加原本")};
    const title="添付選択の引継ぎ検証",text="## 確認\n|項目|担当|\n|---|---|\n|資料|執筆者|\n";
    const link=file=>"[参照 "+file.name+"](./"+file.name+")";
    const source={name:"添付選択.md",mimeType:"text/markdown",buffer:Buffer.from("# "+title+"\n"+text+link(imported)+"\n")};
    await page.getByLabel("ファイルを選択",{exact:true}).setInputFiles([source,imported]);
    const creation=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/documents");
    await page.getByRole("button",{name:"取り込んで編集",exact:true}).click();
    const created=await creation;assert.equal(created.status(),201);const doc=await created.json();
    assert.deepEqual(created.request().postDataJSON().viewers,[group.id]);
    assert.equal(doc.project,group.id);assert.equal(doc.owner,"writer");assert.deepEqual(doc.viewers,[group.id]);
    const resource="documents/"+doc.id,body=page.locator("#body"),fileInput=page.getByLabel("追加する添付",{exact:true});
    const selected=page.getByRole("checkbox",{name:/取り込み資料.txt/}),preview=page.locator("#preview-content");
    const button=name=>page.getByRole("button",{name,exact:true});
    const previewLink=file=>preview.locator(".attachment-link").filter({hasText:"参照 "+file.name});
    const names=files=>files.map(file=>file.name);
    async function show(files){
      const expected=files.map(file=>"添付："+file.name);
      await page.waitForFunction(expected=>Array.from(document.querySelectorAll("#preview-content .attachment-link")).map(x=>x.title).join("\n")===expected.join("\n"),expected);
      assert.deepEqual(await preview.locator("th").allTextContents(),["項目","担当"]);
      assert.deepEqual(await preview.locator("td").allTextContents(),["資料","執筆者"]);
    }
    async function draft(files,expectedText){
      const pending=page.waitForResponse(r=>r.request().method()==="PUT"&&new URL(r.url()).pathname==="/api/"+resource+"/personal-draft");
      await button("下書きを保存").click();const reply=await pending;assert.equal(reply.status(),200);
      await page.getByText("下書きを保存しました。",{exact:true}).waitFor();
      const stored=(await api(resource+"/personal-draft")).draft;
      assert.equal(stored.text,expectedText);
      assert.deepEqual(stored.attachments,files.map(file=>({name:file.name,data:file.buffer.toString("base64")})));
      assert.deepEqual(reply.request().postDataJSON().attachments,stored.attachments);
      return stored;
    }
    async function publish(files){
      const dialog=await openPublication(page);
      const before=writes.length;await dialog.getByRole("button",{name:"キャンセル",exact:true}).click();assert.equal(writes.length,before);
      const pending=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/"+resource+"/revisions");
      await submitPublication(page);const reply=await pending;assert.equal(reply.status(),201);
      const publishedACL=await reply.json();assert.equal(publishedACL.project,group.id);assert.deepEqual(publishedACL.viewers,[group.id]);
      await page.getByText("公開しました。",{exact:true}).waitFor();
      const view=await api(resource);
      assert.deepEqual(view.attachments,names(files));
      for(const file of files){
        const path=resource+"/attachments/"+encodeURIComponent(file.name);
        const result=await request(path+"?revision="+view.id);assert.equal(result.status(),200);
        assert.deepEqual(await result.body(),file.buffer);
        assert.equal((await request(path+"?revision="+view.id,"GET",undefined,outsider)).status(),404);
      }
      return view;
    }
    await body.waitFor();assert.equal(await page.locator("#title").inputValue(),title);
    assert.deepEqual(writes.map(r=>r.method()),["POST"]);
    const firstText=(await body.inputValue())+"\n"+link(added);
    await body.fill(firstText);await fileInput.setInputFiles(added);
    await page.getByText("保存前のプレビュー",{exact:true}).click();await show([imported,added]);
    assert.equal(await selected.isChecked(),true);
    if(guideCapture)await guideCapture(page,"100-intake-preview-imported-new",previewLink(added));
    assert.equal(await body.inputValue(),firstText);
    await selected.uncheck();await show([added]);assert.equal(await previewLink(imported).count(),0);
    await submitPublication(page);await page.getByText(imported.name+"：リンク先の添付を追加してください。",{exact:true}).waitFor();
    assert.deepEqual(writes.map(r=>r.method()),["POST"],"[intake-two-sources-import-no-write]");
    await selected.check();await fileInput.setInputFiles([]);await show([imported]);assert.equal(await previewLink(added).count(),0);
    await fileInput.setInputFiles(added);await show([imported,added]);assert.equal(await body.inputValue(),firstText);
    assert.equal((await request(resource,"GET",undefined,outsider)).status(),404);
    await draft([imported,added],firstText);assert.deepEqual(writes.map(r=>r.method()),["POST","PUT"],"[intake-two-sources-import-saved]");
    const initial=await publish([imported,added]);assert.deepEqual(writes.map(r=>r.method()),["POST","PUT","POST"]);
    await page.goto(new URL("#/workspace/"+doc.id,portal).href);await body.waitFor();
    const keep=page.locator("#keep-files");assert.deepEqual(await keep.locator("option:checked").allTextContents(),names([imported,added]));
    assert.equal(await selected.count(),0,"公開済みの文書には取込チェック欄を重複表示しない");
    const secondText=(await body.inputValue())+"\n"+link(next);
    await body.fill(secondText);await fileInput.setInputFiles(next);
    await page.getByText("保存前のプレビュー",{exact:true}).click();await show([imported,added,next]);
    if(guideCapture)await guideCapture(page,"100-intake-preview-retained-new",previewLink(next));
    await keep.selectOption([added.name]);await show([added,next]);assert.equal(await previewLink(imported).count(),0);
    const cancellation=await openPublication(page);
    await cancellation.getByRole("button",{name:"キャンセル",exact:true}).click();
    await fileInput.setInputFiles([next,{...next,name:added.name}]);
    await button("下書きを保存").click();
    await page.getByText(added.name+"：名前が重複しています。",{exact:true}).waitFor();
    assert.deepEqual(writes.map(r=>r.method()),["POST","PUT","POST"],"[intake-two-sources-retained-no-write]");
    assert.equal(await body.inputValue(),secondText);
    assert.deepEqual(await api(resource),initial);
    await keep.selectOption(names([imported,added]));await fileInput.setInputFiles([]);await show([imported,added]);assert.equal(await previewLink(next).count(),0);
    await fileInput.setInputFiles(next);await show([imported,added,next]);assert.equal(await body.inputValue(),secondText);
    const stored=await draft([imported,added,next],secondText);
    assert.deepEqual(writes.map(r=>r.method()),["POST","PUT","POST","PUT"]);
    assert.deepEqual(await api(resource),initial,"[intake-two-sources-public-unchanged]");
    assert.equal((await request(resource+"/personal-draft","GET",undefined,outsider)).status(),403);
    await page.reload();await button("自分の作業を読み込む").click();
    await page.getByText("保存前のプレビュー",{exact:true}).click();await show([imported,added,next]);
    assert.deepEqual((await api(resource+"/personal-draft")).draft,stored,"[intake-two-sources-retained-saved]");
    const revised=await publish([imported,added,next]);
    assert.notEqual(revised.id,initial.id);assert.deepEqual(writes.map(r=>r.method()),["POST","PUT","POST","PUT","POST"]);
    assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
  }finally{await context.close()}
}

module.exports = { markdownIntake, workbookFixture, travel, attachmentPreviewSources100 };
if (require.main === module) {
  const { chromium } = require("playwright");
  (async () => {
    const browser = await chromium.launch();
    try {
      const portal = `http://127.0.0.1:${process.env.FUMITSUGI_TEST_PORT || "8042"}/`;
      const {sameDocumentRevision} = require("./flows/same_document145.cjs");
      const narrow = {viewport:{width:390,height:844},isMobile:true,hasTouch:true};
      async function journey(scenario, browserOptions, screenshots, fixedViewport = false, evidenceFolder, guideCapture) {
        const page = await browser.newPage({locale:"ja-JP", ...browserOptions});
        page.on("pageerror", error => console.error(error.message));
        try {
          await page.addInitScript(() => localStorage.setItem("access", "browser-fixture"));
          const imported = await markdownIntake(page,portal,screenshots,scenario,{
            narrow:!!browserOptions.isMobile,fixedViewport,guideCapture,
          });
          await sameDocumentRevision(browser,page,portal,{...imported,revisedContents:workbookFixture(scenario.revisedCell)},
            browserOptions,evidenceFolder);
          return imported;
        } finally { await page.close(); }
      }
      async function runTablet(evidenceFolder) {
        const tablet = {viewport:{width:820,height:1180},isMobile:true,hasTouch:true};
        const scenario = {...travel,groupName:"旅費確認（820px受入用）",title:"出張の精算案内（820px受入用）",
          originalDeadline:"帰着後8営業日以内",revisedDeadline:"帰着後4営業日以内",cell:11,revisedCell:4};
        await journey(scenario,tablet,undefined,true,evidenceFolder);
        console.log("合成Chromium 820px：取り込み・承認・同じ版の引用と添付を確認");
      }
      if (process.argv.includes("--tablet")) {
        await runTablet(process.env.FUMITSUGI_VERTICAL_EVIDENCE_DIR);
        return;
      }
      const comparison = process.env.UI_COMPARISON_DIR;
      const {captureOn,complete}=require("./guide_capture.cjs").createCapture("intake");
      await attachmentPreviewSources100(browser,portal,captureOn);
      const original = await journey(travel,{},comparison,false,undefined,captureOn);
      const alternate = await journey(inspection,narrow);
      assert.notEqual(alternate.document,original.document);
      assert.notEqual(alternate.title,original.title);
      assert.notEqual(alternate.filename,original.filename);
      assert.notDeepEqual(alternate.contents,original.contents);
      await require("./flows/intake_retry145.cjs")(browser,portal,workbookFixture);
      complete();
      if (comparison) {
        const tabletFolder = path.join(comparison,"tablet-journey");
        mkdirSync(tabletFolder);
        await runTablet(tabletFolder);
      }
    } finally { await browser.close(); }
  })().catch(error => { console.error(error); process.exitCode = 1; });
}
