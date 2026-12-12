const assert = require("node:assert/strict");
const { execFileSync } = require("node:child_process");
const { mkdirSync } = require("node:fs");
const path = require("node:path");
const {openPublication, submitPublication} = require("./flows/publication145.cjs");

function workbookFixture() {
  const python = process.env.VIRTUAL_ENV ? path.join(process.env.VIRTUAL_ENV, "bin/python") : "python";
  return execFileSync(python, ["-c", [
    "import io, sys, zipfile",
    "out = io.BytesIO()",
    "sheet = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'",
    "document = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'",
    "package = 'http://schemas.openxmlformats.org/package/2006/relationships'",
    "contents = 'http://schemas.openxmlformats.org/package/2006/content-types'",
    "files = {",
    "    '[Content_Types].xml': f'<Types xmlns=\"{contents}\"><Default Extension=\"rels\" ContentType=\"application/vnd.openxmlformats-package.relationships+xml\"/><Override PartName=\"/xl/workbook.xml\" ContentType=\"application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml\"/><Override PartName=\"/xl/worksheets/sheet1.xml\" ContentType=\"application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml\"/></Types>',",
    "    '_rels/.rels': f'<Relationships xmlns=\"{package}\"><Relationship Id=\"r1\" Type=\"{document}/officeDocument\" Target=\"xl/workbook.xml\"/></Relationships>',",
    "    'xl/workbook.xml': f'<workbook xmlns=\"{sheet}\" xmlns:r=\"{document}\"><sheets><sheet name=\"旅費精算\" sheetId=\"1\" r:id=\"r1\"/></sheets></workbook>',",
    "    'xl/_rels/workbook.xml.rels': f'<Relationships xmlns=\"{package}\"><Relationship Id=\"r1\" Type=\"{document}/worksheet\" Target=\"worksheets/sheet1.xml\"/></Relationships>',",
    "    'xl/worksheets/sheet1.xml': f'<worksheet xmlns=\"{sheet}\"><sheetData><row r=\"1\"><c r=\"A1\" t=\"n\"><v>5</v></c></row></sheetData></worksheet>',",
    "}",
    "with zipfile.ZipFile(out, 'w') as archive:",
    "    for name, content in files.items():",
    "        archive.writestr(zipfile.ZipInfo(name), content)",
    "sys.stdout.buffer.write(out.getvalue())",
  ].join("\n")]);
}

async function markdownIntake(page, portal, screenshots) {
  const api = async (endpoint, method = "GET", data) => {
    const response = await page.request.fetch(new URL("api/" + endpoint, portal).href, {
      method, headers: { Authorization: "Bearer browser-fixture" }, data,
    });
    assert.ok(response.ok(), `HTTP ${response.status()}`);
    return response;
  };
  const group = await (await api("groups", "POST", {
    name: "経理部（受入用）", kind: "プロジェクト", leaders: ["browser-user"], members: ["reviewer", "writer"],
  })).json();
  await page.goto(new URL("#/workspace", portal).href);
  await page.locator(".workspace").waitFor();
  await page.locator("details.create > summary").click();
  await page.locator("#project").selectOption(group.id);

  const markdown = { name: "国内出張ガイド.md", mimeType: "text/markdown", buffer: Buffer.from(
    "# 国内出張ガイド\n\n## 精算期限\n帰着後5営業日以内。\n|確認|担当|\n|---|---|\n|明細|経理|\n[旅費精算書を添付から確認](./旅費精算書.xlsx)\n"
  ) };
  const sheet = { name: "旅費精算書.xlsx", mimeType: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    buffer: workbookFixture() };
  const importButton = page.getByRole("button", { name: "取り込んで編集", exact: true });
  const chooser = page.getByLabel("ファイルを選択", { exact: true });
  const queue = page.getByLabel("選択中のファイル");
  const fails = page.locator("#import-errors");
  const writes = [];
  page.on("request", request => {
    if (request.method() === "POST" && new URL(request.url()).pathname.includes("/api/documents")) writes.push(request.url());
  });
  await chooser.setInputFiles(markdown);
  await importButton.click();
  await fails.getByText("旅費精算書.xlsx：リンク先の添付を追加してください。").waitFor();
  assert.deepEqual(writes, []);
  assert.equal(await queue.locator("li").count(), 1);
  await chooser.setInputFiles({ ...sheet, buffer: Buffer.alloc(525001) });
  await fails.getByText(/旅費精算書.xlsx：添付1件/).waitFor();
  await queue.getByRole("button", { name: /旅費精算書.xlsx.*を外す/ }).click();
  await page.locator("#markdown-import").evaluate((target, file) => {
    const transfer = new DataTransfer();
    transfer.items.add(new File([new Uint8Array(file.bytes)], file.name, { type: file.mimeType }));
    target.dispatchEvent(new DragEvent("drop", { dataTransfer: transfer, bubbles: true, cancelable: true }));
  }, { name: sheet.name, mimeType: sheet.mimeType, bytes: Array.from(sheet.buffer) });
  await chooser.setInputFiles(sheet);
  await fails.getByText("旅費精算書.xlsx：名前が重複しています。").waitFor();
  await queue.getByRole("button", { name: /旅費精算書.xlsx（3件目）を外す/ }).click();
  assert.equal(await queue.locator("li").count(), 2);
  await page.setViewportSize({ width: 390, height: 844 });
  assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  const capture = async (name) => {
    if (!screenshots) return;
    mkdirSync(screenshots, { recursive: true });
    await page.locator("article").screenshot({ path: path.join(screenshots, name + ".png") });
  };
  await capture("145-import-mobile");
  await page.setViewportSize({ width: 820, height: 1180 });
  assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  await capture("145-import-tablet");
  await page.setViewportSize({ width: 1280, height: 800 });
  await capture("145-import-desktop");
  await importButton.click();
  await page.locator("#title").waitFor();
  assert.equal(writes.length, 1);
  assert.equal(await page.locator("#title").inputValue(), "国内出張ガイド");
  assert.match(await page.locator("#body").inputValue(), /\[旅費精算書を添付から確認\]\(\.\/旅費精算書.xlsx\)/);
  await page.getByRole("checkbox", { name: /旅費精算書.xlsx/ }).waitFor();
  await page.getByRole("checkbox", { name: /旅費精算書.xlsx/ }).uncheck();
  await submitPublication(page);
  await page.getByText("旅費精算書.xlsx：リンク先の添付を追加してください。", { exact: true }).waitFor();
  assert.equal(writes.length, 1);
  await page.getByRole("checkbox", { name: /旅費精算書.xlsx/ }).check();
  await page.getByRole("button", { name: "下書きを保存", exact: true }).click();
  await page.getByText("下書きを保存しました。", { exact: true }).waitFor();
  await page.reload();
  await page.getByRole("button", { name: "自分の作業を読み込む", exact: true }).click();
  await page.getByRole("option", { name: sheet.name, exact: true }).waitFor();
  const confirm = await openPublication(page);
  assert.match(await confirm.innerText(), /承認なしで公開/);
  await confirm.getByRole("button", {name:"キャンセル",exact:true}).click();
  assert.equal(writes.length, 1);
  await submitPublication(page);
  await page.getByText("公開しました。", { exact: true }).waitFor();
  const listing = await (await api("documents")).json();
  const entry = listing.find(row => row.title === "国内出張ガイド");
  assert.ok(entry);
  const published = await (await api("documents/" + entry.id)).json();
  assert.deepEqual(published.attachments, [sheet.name]);
  assert.equal(published.sections[0].heading, "精算期限");
  assert.match(published.sections[0].text, /帰着後5営業日以内/);
  const file = await api(`documents/${entry.id}/attachments/${encodeURIComponent(sheet.name)}`);
  assert.deepEqual(await file.body(), sheet.buffer);
  return {group:group.id,document:entry.id,title:entry.title,revision:published.id,filename:sheet.name,contents:sheet.buffer};
}

module.exports = { markdownIntake };
if (require.main === module) {
  const { chromium } = require("playwright");
  (async () => {
    const browser = await chromium.launch();
    try {
      const page = await browser.newPage({ locale: "ja-JP" });
      page.on("pageerror", error => console.error(error.message));
      await page.addInitScript(() => localStorage.setItem("access", "browser-fixture"));
      const portal = `http://127.0.0.1:${process.env.FUMITSUGI_TEST_PORT || "8042"}/`;
      const imported = await markdownIntake(page,portal,process.env.UI_COMPARISON_DIR);
      const {sameDocumentRevision} = require("./flows/same_document145.cjs");
      await sameDocumentRevision(browser,page,portal,imported);
    } finally { await browser.close(); }
  })().catch(error => { console.error(error); process.exitCode = 1; });
}
