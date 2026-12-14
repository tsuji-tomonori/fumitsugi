const assert = require("node:assert/strict");

module.exports = async (page, capture) => {
  const origin = new URL(page.url()).origin;
  assert.equal(origin, "http://127.0.0.1:8042");
  const target = origin + "/api/invitations";
  const summary = page.getByText("利用者を招待", {exact:true});
  const form = summary.locator("..");
  const send = form.getByRole("button", {name:"招待を送る", exact:true});
  const close = form.getByRole("link", {name:"入力を中止", exact:true});
  const email = form.locator("#invite-email");
  const name = form.locator("#invite-name");
  const display = form.locator("#invite-display_name");
  const validation = page.locator("#validation");
  const attempts = [];
  const paused = [];
  let observeRetry;
  const retry = new Promise(resolve => { observeRetry = resolve; });
  const info = {email:"invitation-check@example.invalid", name:"試験 利用者", display_name:"検証表示名"};
  const failed = "招待の結果を取得できません。同じ内容で再度お試しください。";
  const intercept = async route => {
    assert.equal(route.request().method(), "POST");
    attempts.push(route.request().postDataJSON());
    if (attempts.length === 1) {
      await route.fulfill({status:503, json:{detail:failed}});
      return;
    }
    paused.push(route);
    observeRetry();
  };
  await page.route(target, intercept);
  const viewport = page.viewportSize();
  try {
    await page.setViewportSize({width:390, height:844});
    await summary.click();
    assert.equal(await form.locator("[id^=invite-]:required").count(),3);
    assert.equal(await email.getAttribute("inputmode"), "email");
    assert.equal(await email.getAttribute("maxlength"), "254");
    await send.press("Enter");
    await validation.getByRole("button", {name:"メールアドレス", exact:true}).waitFor();
    assert.equal(await form.locator('[aria-invalid="true"]').count(),3);
    await close.press("Enter");
    assert.equal(await send.isVisible(),false,"[invite-empty-cancel]");
    assert.equal(await validation.isVisible(),false);
    assert.equal(await summary.evaluate(el => el === document.activeElement),true);
    assert.equal(await form.locator("[aria-invalid],[aria-describedby]").count(),0);
    assert.equal(attempts.length,0);
    await summary.press("Enter");
    await email.fill("アドレス形式エラー");
    await name.fill(info.name);
    await display.fill(info.display_name);
    await send.press("Enter");
    await validation.getByRole("button", {name:"メールアドレス", exact:true}).waitFor();
    assert.equal(await email.getAttribute("aria-invalid"), "true", "[invite-format]");
    assert.equal(await email.evaluate(el => el === document.activeElement), true);
    assert.equal(await email.getAttribute("aria-describedby"), "validation-for-invite-email");
    assert.equal(attempts.length,0);
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),true);
    await capture("115-invite-invalid", form);

    await email.fill(info.email);
    await validation.waitFor({state:"hidden"});
    assert.equal(await email.getAttribute("aria-invalid"), null);
    page.once("dialog", dialog => dialog.dismiss());
    await close.click();
    await page.getByText("入力内容を保持しました。編集を続けられます。", {exact:true}).waitFor();
    assert.equal(await email.inputValue(),info.email);
    assert.equal(await name.inputValue(),info.name);
    page.once("dialog", dialog => dialog.accept());
    await close.click();
    await send.waitFor({state:"hidden"});
    assert.equal(attempts.length,0, "[invite-no-mutation]");
    await summary.click();
    assert.deepEqual(await Promise.all([email.inputValue(),name.inputValue(),display.inputValue()]),["","",""]);
    await email.fill(info.email);
    await name.fill(info.name);
    await display.fill(info.display_name);
    await send.press("Enter");
    await page.getByRole("alert").filter({hasText:failed}).waitFor();
    assert.deepEqual(await Promise.all([email.inputValue(),name.inputValue(),display.inputValue()]),[info.email,info.name,info.display_name]);
    assert.equal(await send.isEnabled(),true);
    const retryButton = await send.elementHandle();
    await retryButton.click();
    let timeout;
    try {
      await Promise.race([retry, new Promise((_, reject) => {
        timeout = setTimeout(() => reject(new Error("招待の再送が確認できません（送信回数："+attempts.length+"）")), 7000);
      })]);
    } finally {
      clearTimeout(timeout);
    }
    assert.deepEqual(await retryButton.evaluate(el => [el.isConnected,el.disabled,el.getAttribute("aria-busy")]),[true,true,"true"]);
    await retryButton.evaluate(el => { el.click(); el.click(); });
    assert.deepEqual(attempts,[info,info], "[invite-once]");
    assert.equal(paused.length,1);
    const accepted = {id:"synthetic-invite",name:info.name,display_name:info.display_name};
    const [result] = await Promise.all([
      page.waitForResponse(res => res.url()===target && res.status()===201),
      paused.shift().fulfill({status:201, json:accepted})
    ]);
    assert.deepEqual(await result.json(),accepted);
    const success=page.getByText("利用者を招待しました。", {exact:true});
    await success.waitFor();
    await send.waitFor({state:"hidden"});
    assert.deepEqual(attempts,[info,info]);
    await capture("94-invite-accepted",success);
  } finally {
    await Promise.allSettled(paused.map(route => route.abort()));
    await page.unroute(target,intercept);
    await page.setViewportSize(viewport);
  }
};
