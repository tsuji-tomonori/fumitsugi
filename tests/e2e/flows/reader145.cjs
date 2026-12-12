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

async function attachmentFlow(page, { name, contents, revision, onStage = async () => {} }) {
  const button = page.getByRole("button", { name: "添付 · " + name, exact: true });
  const expected = page.waitForRequest(req => decodeURI(new URL(req.url()).pathname).endsWith("/attachments/" + name));
  const transfer = page.waitForEvent("download");
  await button.click();
  assert.equal(new URL((await expected).url()).searchParams.get("revision"), revision);
  const download = await transfer;
  assert.equal(download.suggestedFilename(), name);
  assert.deepEqual(await fs.readFile(await download.path()), Buffer.from(contents));
  await page.getByText(`「${name}」のダウンロードを開始しました。`, { exact: true }).waitFor();
  await onStage("attachment");
}

module.exports = { questionFlow, attachmentFlow };
