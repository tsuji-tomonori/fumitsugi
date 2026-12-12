const assert = require("node:assert/strict");
const {createHash} = require("node:crypto");
const {execFileSync} = require("node:child_process");
const fs = require("node:fs/promises");
const path = require("node:path");
const {chromium} = require("playwright");
const {outlinedScreenshot} = require("./comparison.cjs");
const {questionFlow, attachmentFlow} = require("./flows/reader145.cjs");

const url = "http://127.0.0.1:" + (process.env.FUMITSUGI_TEST_PORT || "8043") + "/";
const output = process.env.FUMITSUGI_DEMO_REVIEW_DIR || "build/evidence/demo-review";
const demoSha = "3adb33d2737547f32dbb112eeb3853663648312a";
const demoSecond = 23;
const viewports = {
  desktop:{width:1440, height:900},
  tablet:{width:820, height:1180},
  phone:{width:390, height:844},
};
const git = (...args) => execFileSync("git", args, {encoding:"utf8"}).trim();
const hash = value => createHash("sha256").update(value).digest("hex");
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
  const demo = await browser.newPage({viewport:{width:1440,height:810}});
  await demo.setContent('<html lang="ja"><body><canvas width="1920" height="1080"></canvas></body></html>');
  await demo.addScriptTag({content:git("show", demoSha + ":demo/concept.js")});
  const still = await demo.evaluate(second => {
    render(second);
    return canvas.toDataURL("image/png").split(",")[1];
  }, demoSecond);
  await fs.writeFile(path.join(output,"demo-review.png"), Buffer.from(still,"base64"));
  await demo.close();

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
    const settings = await (await send(writer, "writer", route+"/settings", 200,{
      project:project.id, steps:["person/reviewer","person/browser-user"], expected:old.sequence,
    },"PUT")).json();
    const pending = await (await submit(settings.sequence,after)).json();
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
      if(n===1) {
        const file = `approval-review-${device}.png`;
        await outlinedScreenshot(page, compare.getByRole("heading",{name:"公開承認の差分"}), path.join(output,file));
        captured.push({scene:"approval-review",device,viewport,file,condition:"PUB-045",assertion:"版の差分・第一段階の承認・第二段階の操作"});
      }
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
    const page = await reader.newPage();
    await page.goto(url + "#document/" + added.id);
    await questionFlow(page,{
      question:query, answer:`帰着後${after}営業日以内`, title, version:v2.id, section:1, document:added.id,
    });
    await attachmentFlow(page,{name:"旅費精算書.xlsx",contents:fixture(after),revision:v2.id});
    await page.close();
  }
  const head = git("rev-parse","HEAD");
  if(process.env.VERIFIED_COMMIT) assert.equal(process.env.VERIFIED_COMMIT,head);
  assert.deepEqual(captured.map(row => row.device), Object.keys(viewports));
  await fs.writeFile(path.join(output,"manifest.json"), JSON.stringify({
    mode:process.env.VERIFIED_COMMIT ? "CIの合成データ" : "ローカルの合成データ",
    source:head,
    demo:{sha:demoSha,second:demoSecond,file:"demo-review.png"},
    captured,
  },null,2));
  await Promise.all([writer.close(),first.close(),reader.close()]);
}

(async () => {
  const browser = await chromium.launch();
  try { await run(browser); } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
