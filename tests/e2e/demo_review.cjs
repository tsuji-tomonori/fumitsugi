const assert = require("node:assert/strict");
const {createHash} = require("node:crypto");
const {execFileSync} = require("node:child_process");
const fs = require("node:fs/promises");
const path = require("node:path");
const {chromium} = require("playwright");
const {outlinedScreenshot} = require("./comparison.cjs");
const {questionFlow, attachmentFlow} = require("./flows/reader145.cjs");
const {readerPanelFlow} = require("./flows/reader_panel.cjs");
const {openPublication} = require("./flows/publication145.cjs");

const url = "http://127.0.0.1:" + (process.env.FUMITSUGI_TEST_PORT || "8043") + "/";
const output = process.env.FUMITSUGI_DEMO_REVIEW_DIR || "build/evidence/demo-review";
const demoSha = "3adb33d2737547f32dbb112eeb3853663648312a";
const demoBlob = "b002b63e45088773afbaf3825bd4ec9b6ff97f1d";
const demoHash = "d898f8f3f3bf1bf70bf3d77c3d62358b689d9fb64f1a5a47dcd0230f1e3ebb35";
const scenes = {
  layout:[27.5,"共通ナビゲーション","UI-037"],
  intake:[2.3,"Markdown・添付の取り込み","UI-052"],
  reading:[6,"文書の閲覧","UI-037"],
  editor:[13.5,"整形編集","UI-053"],
  submission:[17.3,"公開申請の確認","PUB-046"],
  "approval-review":[23,"承認の差分","PUB-045"],
  answer:[33,"文書を開いたまま質問","UI-054"],
  citation:[37.8,"版・節を照合した引用","UI-054"],
  download:[41.5,"表示中の版の添付取得","UI-055"],
};
const viewports = {
  desktop:{width:1440, height:900},
  tablet:{width:820, height:1180},
  phone:{width:390, height:844},
};
const git = (...args) => execFileSync("git", args, {encoding:"utf8"}).trim();
const hash = value => createHash("sha256").update(value).digest("hex");
const captureViewport = (scene, device) => device === "desktop" && scene === "intake"
  ? {width:1280,height:800}
  : device === "desktop" && scene === "editor" ? {width:1280,height:960} : viewports[device];

async function imageReceipt(file, viewport, capture) {
  const png = await fs.readFile(path.join(output,file));
  return {file, viewport, capture, sha256:hash(png)};
}

const roles = {
  writer:"editor-fixture", first:"review-fixture", second:"browser-fixture", reader:"reader-fixture",
};

function xlsxFixture(n, days) {
  return execFileSync("python", ["-c", `
import sys
from zipfile import ZipFile
from io import BytesIO
n, days = map(int, sys.argv[1:])
s = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
r = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
p = "http://schemas.openxmlformats.org/package/2006"
items = {
    "[Content_Types].xml": f'<Types xmlns="{p}/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/></Types>',
    "_rels/.rels": f'<Relationships xmlns="{p}/relationships"><Relationship Id="rId1" Type="{r}/officeDocument" Target="xl/workbook.xml"/></Relationships>',
    "xl/workbook.xml": f'<workbook xmlns="{s}" xmlns:r="{r}"><sheets><sheet name="精算" sheetId="1" r:id="rId1"/></sheets></workbook>',
    "xl/_rels/workbook.xml.rels": f'<Relationships xmlns="{p}/relationships"><Relationship Id="rId1" Type="{r}/worksheet" Target="worksheets/sheet1.xml"/></Relationships>',
    "xl/worksheets/sheet1.xml": f'<worksheet xmlns="{s}"><sheetData><row r="1"><c r="A1" t="inlineStr"><is><t>検証用 {n}: {days} 営業日</t></is></c></row></sheetData></worksheet>',
}
data = BytesIO()
with ZipFile(data,"w") as archive:
    from zipfile import ZipInfo
    for name, xml in items.items():
        archive.writestr(ZipInfo(name), xml)
sys.stdout.buffer.write(data.getvalue())
`, String(n), String(days)]);
}

async function actor(browser, role, viewport) {
  const context = await browser.newContext({locale:"ja-JP", ...(viewport ? {viewport} : {})});
  await context.addInitScript(token => localStorage.setItem("access", token), roles[role]);
  return context;
}

async function send(context, role, route, status, data, method = data ? "POST" : "GET") {
  const response = await context.request.fetch(url + "api/" + route, {
    method, headers:{Authorization:"Bearer " + roles[role]}, data,
  });
  assert.equal(response.status(), status, method + " " + route);
  return response;
}

async function run(browser) {
  const captured = [];
  await fs.mkdir(output, {recursive:true});
  async function capture(scene,device,page,target) {
    const file = `${scene}-${device}.png`;
    await outlinedScreenshot(page,target,path.join(output,file));
    captured.push({scene,device,condition:scenes[scene][2],...await imageReceipt(file,page.viewportSize(),"viewport")});
  }
  const references = {};
  const demo = await browser.newPage({viewport:{width:1440,height:810}});
  await demo.setContent('<html lang="ja"><body><canvas width="1920" height="1080"></canvas></body></html>');
  // 深さ1のチェックアウトでも、提出されたデモと同一のバイト列だけを参照する。
  const source = await fs.readFile("demo/concept.js");
  assert.equal(git("hash-object","demo/concept.js"),demoBlob);
  assert.equal(hash(source),demoHash);
  await demo.addScriptTag({content:source.toString("utf8")});
  for (const [scene,[second,label]] of Object.entries(scenes)) {
    const still = await demo.evaluate(value => {
      render(value);
      return canvas.toDataURL("image/png").split(",")[1];
    }, second);
    const file = `reference-${scene}.png`;
    await fs.writeFile(path.join(output,file), Buffer.from(still,"base64"));
    references[scene] = {second,label,...await imageReceipt(file,{width:1920,height:1080},"video-frame")};
  }
  await demo.close();
  for (const [scene,folder,files] of [
    ["intake","demo-intake",{"desktop":"145-import-desktop","tablet":"145-import-tablet","phone":"145-import-mobile"}],
    ["editor","screenshots",{"desktop":"demo-rich-edit-pc","tablet":"demo-rich-edit-tablet","phone":"demo-rich-edit-mobile"}],
  ]) {
    for (const [device,old] of Object.entries(files)) {
      const file = `${scene}-${device}.png`;
      await fs.copyFile(path.join(process.env.FUMITSUGI_CAPTURE_ROOT || "build/evidence",folder,old+".png"),path.join(output,file));
      const receipt = await imageReceipt(file,captureViewport(scene,device),scene==="editor" ? "full-page" : "viewport");
      captured.push({scene,device,condition:scenes[scene][2],...receipt});
    }
  }

  const writer = await actor(browser, "writer");
  const first = await actor(browser, "first");
  const reader = await actor(browser, "reader");
  const project = await (await send(writer, "writer", "groups", 201, {
    kind:"プロジェクト", name:"操作検証用スペース", leaders:["writer"], members:["reviewer","browser-user"],
  })).json();
  for (const [n, before, after, title] of [[1,5,3,"国内出張ガイド"],[2,9,6,"現地調査の精算手順"]]) {
    const added = await (await send(writer, "writer", "documents", 201, {project:project.id, steps:[]})).json();
    const route = "documents/" + added.id;
    const fixture = days => xlsxFixture(n, days);
    const submit = (expected,days) => send(writer, "writer", route+"/revisions", 201,{
      expected, title, sections:[{heading:"精算期限", text:`帰着後${days}営業日以内`}],
      attachments:[{name:"旅費精算書.xlsx",data:fixture(days).toString("base64")}],
    });
    const old = await (await submit(added.sequence,before)).json();
    await send(writer, "writer", route+"/settings", 200,{
      project:project.id, steps:["person/reviewer","person/browser-user"], expected:old.sequence,
    },"PUT");
    let pending;
    for (const [device,viewport] of Object.entries(n===1 ? viewports : {desktop:viewports.desktop})) {
      const editor = await actor(browser,"writer",viewport);
      const page = await editor.newPage();
      await page.goto(url+"#/workspace/"+added.id);
      await page.locator("#body").fill(`## 精算期限\n帰着後${after}営業日以内`);
      await page.locator("#keep-files").selectOption([]);
      await page.locator("#files").setInputFiles({
        name:"旅費精算書.xlsx", mimeType:"application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        buffer:fixture(after),
      });
      const dialog = await openPublication(page);
      assert.equal(await dialog.getByRole("listitem").count(),2);
      if(n===1) await capture("submission",device,page,dialog.getByRole("heading",{name:"承認経路"}));
      if(device === (n===1 ? "phone" : "desktop")) {
        const saved = page.waitForResponse(res => res.url().endsWith("/revisions") && res.request().method()==="POST");
        await dialog.getByRole("button",{name:"申請する",exact:true}).click();
        const response = await saved;
        assert.equal(response.status(),201);
        pending = await response.json();
      } else {
        await dialog.getByRole("button",{name:"キャンセル",exact:true}).click();
      }
      await editor.close();
    }
    assert.ok(pending?.draft);
    const approver = await first.newPage();
    await approver.goto(url + "#/workspace/" + added.id + "?revision=" + pending.draft);
    const approvals = approver.getByRole("button",{name:"この版を承認",exact:true});
    await approvals.click();
    await approver.waitForURL("**/#/workspace");
    await approver.close();

    const v1 = await (await send(reader,"reader",route,200)).json();
    assert.equal(v1.id,old.published);
    assert.equal(v1.sections[0].text,`帰着後${before}営業日以内`);
    const query = n===1 ? "出張の精算はいつまで？" : "現地調査の精算はいつまで？";
    const oldAnswer = await (await send(reader,"reader","answers",200,{query,document:added.id})).json();
    assert.equal(oldAnswer.answer,`帰着後${before}営業日以内`);
    assert.deepEqual(oldAnswer.citations.map(hit => [hit.revision,hit.section]),[[old.published,1]]);
    const withBook = route + "/attachments/" + encodeURIComponent("旅費精算書.xlsx");
    assert.equal(hash(await (await send(reader,"reader",withBook,200)).body()),hash(fixture(before)));
    await send(reader,"reader",route+"?workspace=true",403);

    for (const [device,viewport] of Object.entries(n===1 ? viewports : {desktop:viewports.desktop})) {
      const reviewer = await actor(browser,"second",viewport);
      const page = await reviewer.newPage();
      await page.goto(url + "#/workspace/" + added.id + "?revision=" + pending.draft);
      const compare = page.getByRole("region",{name:"公開承認の差分"});
      await compare.getByText(`帰着後${before}営業日以内`,{exact:true}).waitFor();
      await compare.getByText(`帰着後${after}営業日以内`,{exact:true}).waitFor();
      await page.getByRole("cell",{name:"承認済み",exact:true}).waitFor();
      const approve = page.getByRole("button",{name:"この版を承認",exact:true});
      assert.equal(await approve.isEnabled(),true);
      if(n===1 && device==="desktop") {
        let decisions = 0;
        page.on("request", req => { if(req.url().endsWith("/votes") && req.method()==="POST") decisions++; });
        await page.getByRole("button",{name:"差し戻す",exact:true}).click();
        await page.getByText("差し戻し理由を入力してください。",{exact:true}).waitFor();
        assert.equal(decisions,0);
      }
      const overflow = await page.evaluate(() => document.documentElement.scrollWidth > innerWidth);
      assert.equal(overflow,false,device + " viewport");
      if(n===1) await capture("approval-review",device,page,compare.getByRole("heading",{name:"公開承認の差分"}));
      if(device === (n===1 ? "phone" : "desktop")) {
        const vote = page.waitForResponse(res => res.url().endsWith("/votes") && res.request().method() === "POST");
        await approve.click();
        assert.equal((await vote).status(),200);
      }
      await reviewer.close();
    }

    const v2 = await (await send(reader,"reader",route,200)).json();
    assert.equal(v2.id,pending.draft);
    assert.equal(v2.sections[0].text,`帰着後${after}営業日以内`);
    assert.equal(hash(await (await send(reader,"reader",withBook,200)).body()),hash(fixture(after)));
    await send(reader,"reader",route+"?revision="+old.published,404);
    await send(reader,"reader",withBook+"?revision="+old.published,404);
    for (const [device,viewport] of Object.entries(n===1 ? viewports : {desktop:viewports.desktop})) {
      const reading = await actor(browser,"reader",viewport);
      const page = await reading.newPage();
      await page.goto(url + "#document/" + added.id);
      const heading = page.getByRole("heading",{name:title,level:1,exact:true});
      await heading.waitFor();
      if(n===1) {
        const menu=page.locator("#nav-toggle");
        await capture("layout",device,page,(await menu.isVisible()) ? menu : page.locator("#purpose"));
        await capture("reading",device,page,heading);
      }
      await questionFlow(page,{
        question:query, answer:`帰着後${after}営業日以内`, title, version:v2.id, section:1, document:added.id,
        onStage:async scene => {
          if(n===1) await capture(scene,device,page,
            scene==="answer" ? page.locator(".reader-ai .reader-turn").last() : page.locator("#read-section-1 mark"));
        },
      });
      await attachmentFlow(page,{name:"旅費精算書.xlsx",contents:fixture(after),revision:v2.id,
        retry:n===1 && device==="desktop",
        onStage:async () => {
          if(n===1) await capture("download",device,page,page.getByRole("button",{name:"添付 · 旅費精算書.xlsx",exact:true}));
        },
      });
      await reading.close();
    }
    if(n===1) {
      const current = () => send(writer,"writer",route+"?workspace=true",200).then(response=>response.json());
      const publicId = async () => (await (await send(reader,"reader",route,200)).json()).id;
      async function checkPublishedReader(stage) {
        // 直前の引用URLで版を固定せず、通常の文書入口から現在の公開版を開く。
        const page = await reader.newPage();
        try {
          const currentView = page.waitForResponse(res =>
            res.request().method()==="GET" && res.url()===url+"api/"+route);
          await page.goto(url+"#document/"+added.id);
          const response = await currentView;
          assert.equal(response.status(),200,stage);
          assert.equal((await response.json()).id,v2.id,stage);
          await page.getByRole("heading",{name:title,level:1,exact:true}).waitFor();
          const answer = `帰着後${after}営業日以内`;
          await page.locator("#read-section-1").getByText(answer,{exact:true}).waitFor();
          await questionFlow(page,{question:query,answer,title,version:v2.id,section:1,document:added.id});
          await attachmentFlow(page,{name:"旅費精算書.xlsx",contents:fixture(after),revision:v2.id});
        } finally {
          await page.close();
        }
      }
      const unresolved = await (await submit((await current()).settings.sequence,7)).json();
      const reviewer = await first.newPage();
      await reviewer.goto(url + "#/workspace/" + added.id + "?revision=" + unresolved.draft);
      await reviewer.getByRole("complementary",{name:"承認状況"}).getByRole("textbox",{name:"差戻し理由",exact:true}).fill("期限の根拠を確認してください。");
      const reject = reviewer.waitForResponse(res => res.url().endsWith("/votes") && res.request().method()==="POST");
      await reviewer.getByRole("button",{name:"差し戻す",exact:true}).click();
      assert.equal((await reject).status(),200);
      assert.equal(await publicId(),v2.id);
      assert.equal((await current()).decision.reason,"期限の根拠を確認してください。");
      await reviewer.close();
      await checkPublishedReader("差戻し後");

      const withdrawn = await (await submit((await current()).settings.sequence,8)).json();
      const editor = await writer.newPage();
      await editor.goto(url + "#/workspace/" + added.id + "?revision=" + withdrawn.draft);
      const action = editor.waitForResponse(res => res.url().endsWith("/withdrawal") && res.request().method()==="POST");
      await editor.getByRole("button",{name:"公開申請を取り下げる",exact:true}).click();
      assert.equal((await action).status(),200);
      assert.equal(await publicId(),v2.id);
      await editor.close();
      await checkPublishedReader("取下げ後");
    }
  }
  const {captureOn,complete}=require("./guide_capture.cjs").createCapture("demo");
  await readerPanelFlow(browser,path.join(output,"reader-panel"),captureOn);
  complete();
  const head = git("rev-parse","HEAD");
  if(process.env.VERIFIED_COMMIT) assert.equal(process.env.VERIFIED_COMMIT,head);
  const evidence = {
    mode:process.env.VERIFIED_COMMIT ? "CIの合成データ" : "ローカルの合成データ",
    source:head,
    demo:{sha:demoSha,blob:demoBlob,sha256:demoHash,scenes:references},
    captured,
  };
  await fs.writeFile(path.join(output,"manifest.json"), JSON.stringify(evidence,null,2));
  const cards = Object.entries(evidence.demo.scenes).map(([key,scene]) => {
    const figures = [
      [scene.file,`デモ ${scene.second}秒`],
      ...captured.filter(row=>row.scene===key).map(row=>{
        const device = {desktop:"PC",tablet:"タブレット",phone:"スマホ"}[row.device];
        const {width,height} = row.viewport;
        return [row.file,`${device} ${width}×${height}${row.capture==="full-page" ? "（ページ全体）" : ""}`];
      }),
    ];
    return `<section><h2>${scene.label}</h2><div>${figures.map(([file,label])=>
      `<figure><figcaption>${label}</figcaption><a href="${file}"><img src="${file}" alt="${label}" loading="lazy"></a></figure>`).join("")}</div></section>`;
  });
  await fs.writeFile(path.join(output,"index.html"),`<!doctype html><html lang="ja"><meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1"><title>文継のデモと実画面</title>
    <style>body{font:1rem system-ui;margin:1rem} section>div{display:flex;flex-wrap:wrap;gap:.75rem}
    figure{margin:0;width:min(21rem,100%)} img{max-width:100%;height:auto;border:1px solid #888} section{margin-block:2rem}</style>
    <h1>文継のデモと実画面</h1><p>合成データ・Chromiumの画面幅で検証。実機の操作とは区別しています。</p>
    <p>対象コミット <code>${head}</code></p>${cards.join("")}</html>`);
  await Promise.all([writer.close(),first.close(),reader.close()]);
}

(async () => {
  const browser = await chromium.launch();
  try { await run(browser); } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
