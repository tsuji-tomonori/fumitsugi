const assert = require("node:assert/strict");
const fs = require("node:fs/promises");

async function questionFlow(page, { question, answer, title, version, section, document, onStage = async () => {} }) {
  const shell = page.locator(".reader-ai");
  const expectedRevision = new RegExp("revision=" + version + "&section=" + section + "$");
  if (!(await shell.evaluate(element => element.open))) await shell.locator("summary").click();
  const field = page.getByRole("textbox", { name: "質問を入力" });
  await field.fill(question);
  await shell.locator("summary").click();
  await shell.locator("summary").click();
  assert.equal(await field.inputValue(), question);
  const requested = page.waitForRequest(req => new URL(req.url()).pathname === "/api/answers");
  await shell.getByRole("button", { name: "質問する", exact: true }).click();
  assert.deepEqual((await requested).postDataJSON(), { query: question, document });
  await shell.getByText(answer, { exact: true }).waitFor();
  await onStage("answer");
  await shell.getByRole("button", { name: "引用した版と節を開く" }).last().click();
  await page.waitForURL(expectedRevision);
  await page.locator(`#read-section-${section} mark`).getByText(answer, { exact: true }).waitFor();
  await page.getByRole("heading", { name: title, level: 1, exact: true }).waitFor();
  assert.equal(await shell.getByText(answer, { exact: true }).count(), 1);
  await onStage("citation");
}

async function attachmentFlow(page, { name, contents, revision, retry = false, onStage = async () => {}, activate = button => button.click() }) {
  const button = page.getByRole("button", { name: "添付 · " + name, exact: true });
  const matches = value => decodeURI(new URL(value).pathname).endsWith("/attachments/" + name);
  if (retry) {
    let unblock;
    const held = new Promise(resolve => { unblock = resolve; });
    const intercept = url => matches(url.href);
    await page.route(intercept, async route => {
      await held;
      await route.fulfill({status:503, json:{detail:"試験用：一時的に取得できません。"}});
    }, {times:1});
    let downloads = 0;
    const count = () => downloads++;
    page.on("download", count);
    try {
      await activate(button);
      const progress = `「${name}」を取得しています…`;
      await page.locator("#operation-status[role=status]").filter({hasText:progress}).waitFor();
      const busy = page.locator("button[aria-busy=true][disabled]").filter({hasText:"添付 · " + name});
      await busy.waitFor();
      assert.ok(await busy.isDisabled());
      const first = page.waitForResponse(res => matches(res.url()));
      unblock();
      assert.equal((await first).status(),503);
      const alert = page.locator("#operation-status[role=alert]");
      await alert.waitFor();
      assert.match(await alert.textContent(), /同じ添付ファイルのボタンから再試行できます/);
      assert.equal(downloads,0);
      assert.ok(await button.isEnabled());
    } finally {
      unblock();
      page.off("download", count);
    }
  }
  const expected = page.waitForRequest(req => matches(req.url()));
  const transfer = page.waitForEvent("download");
  await activate(button);
  assert.equal(new URL((await expected).url()).searchParams.get("revision"), revision);
  const download = await transfer;
  assert.equal(download.suggestedFilename(), name);
  assert.deepEqual(await fs.readFile(await download.path()), Buffer.from(contents));
  await page.getByText(`「${name}」を取得し、ブラウザーでダウンロードを開始しました。`, { exact: true }).waitFor();
  await onStage("attachment");
}

module.exports = { questionFlow, attachmentFlow };
