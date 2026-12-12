async function openPublication(page) {
  await page.getByRole("button", {name:/^(公開申請へ|公開へ)$/}).click();
  const dialog = page.getByRole("dialog", {name:"公開内容を確認"});
  await dialog.waitFor();
  return dialog;
}

async function submitPublication(page) {
  const dialog = await openPublication(page);
  await dialog.getByRole("button", {name:/^(申請する|即時公開する)$/}).click();
}

module.exports = {openPublication, submitPublication};
