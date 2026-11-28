const { chromium } = require("playwright");
const fs = require("node:fs");
const screens = require("./screens.json");
const assert = require("node:assert/strict");

(async () => {
  const browser = await chromium.launch({ headless: true });
  try {
    const page = await browser.newPage({ locale: "ja-JP" });
    page.setDefaultTimeout(30000);
    page.on("pageerror", error => console.log(error.message));
    page.on("console", msg => { if (msg.type() === "error") console.log(msg.text()); });
    await page.addInitScript(() => sessionStorage.setItem("access", "browser-fixture"));
    await page.goto("http://127.0.0.1:8042/");
    const captured = new Set();
    fs.mkdirSync("build/evidence/screenshots", {recursive: true});
    async function capture(id) {
      assert.ok(Object.hasOwn(screens, id) && !captured.has(id), id);
      await page.screenshot({path: `build/evidence/screenshots/${id}.png`, fullPage: true});
      captured.add(id);
    }
    const button = name => page.getByRole("button", {name, exact:true});
    await button("組織").click();
    await button("部署・プロジェクトを作成").click();
    await page.locator("#kind").selectOption("プロジェクト");
    await page.locator("#name").fill("開発");
    await button("保存").click();
    await page.getByText("組織の設定を保存しました。").waitFor();
    await page.getByText("開発", {exact:true}).waitFor();
    await capture("group");
    await button("編集・承認").click();
    await page.getByText("文書を作成",{exact:true}).click();
    await button("執筆を始める").click();
    await page.locator("#title").fill("運用手順");
    await page.locator("#body").fill("## 復旧\n復旧には手順書を使います。");
    await button("新版を保存").click();
    await page.getByText("文書を保存しました。").waitFor();
    await button("文書").click();
    await button("運用手順").click();
    await page.getByRole("heading",{name:"運用手順"}).waitFor();
    await page.getByText("復旧には手順書を使います。", {exact:true}).waitFor();
    await capture("document");
    await button("質問").click();
    await page.locator("#question").fill("復旧");
    await button("根拠を調べる").click();
    await page.getByRole("heading",{name:"回答"}).waitFor();
    assert.match(await page.locator("article").innerText(), /復旧には手順書を使います。/);
    await capture("answer");
    await button("閲覧状況").click();
    await button("集計").click();
    await page.locator(".metric").first().waitFor();
    assert.deepEqual(await page.locator(".metric").allTextContents(), ["1","1","1"]);
    await capture("metrics");
    assert.deepEqual(captured, new Set(Object.keys(screens)));
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode=1; });
