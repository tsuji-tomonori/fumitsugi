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
  const unexpected = [];
  let simulateCancelWrite = false;
  const assertNoCancelWrite = requests => assert.equal(requests.length,0,"[invite-no-mutation]");
  const requiredMark = form.locator('label[for="invite-email"] .required');
  const assertRequiredMark = async () =>
    assert.equal(await requiredMark.isVisible(),true,"[invite-required-marker]");
  const paused = [];
  let observeRetry;
  const retry = new Promise(resolve => { observeRetry = resolve; });
  const info = {email:"invitation-check@example.invalid", name:"試験 利用者", display_name:"検証表示名"};
  const failed = "招待の結果を取得できません。同じ内容で再度お試しください。";
  const intercept = async route => {
    assert.equal(route.request().method(), "POST");
    if (simulateCancelWrite) {
      unexpected.push(route.request().postDataJSON());
      await route.fulfill({status:409,json:{detail:"試験用の送信は保存しません"}});
      return;
    }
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
    await assertRequiredMark();
    const previousStyle = await requiredMark.getAttribute("style");
    await requiredMark.evaluate(mark => mark.style.setProperty("display","none","important"));
    try {
      await assert.rejects(assertRequiredMark,{code:"ERR_ASSERTION",message:/invite-required-marker/});
    } finally {
      await requiredMark.evaluate((mark,style) => {
        if (style===null) mark.removeAttribute("style");
        else mark.setAttribute("style",style);
      },previousStyle);
    }
    await assertRequiredMark();
    assert.equal(await email.getAttribute("inputmode"), "email");
    assert.equal(await email.getAttribute("maxlength"), null);
    assert.equal(await email.getAttribute("data-max-characters"), "254");
    for(const control of [name,display]){
      assert.equal(await control.getAttribute("maxlength"),null);
      assert.equal(await control.getAttribute("data-max-characters"),"200");
    }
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
    assertNoCancelWrite(attempts);
    await summary.click();
    assert.deepEqual(await Promise.all([email.inputValue(),name.inputValue(),display.inputValue()]),["","",""]);
    await email.fill(info.email);
    await close.evaluate((link,address) => {
      link.addEventListener("click",() => {
        void fetch("/api/invitations",{
          method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({email:address}),
        });
      },{capture:true,once:true});
    },info.email);
    simulateCancelWrite = true;
    try {
      page.once("dialog", dialog => dialog.accept());
      await Promise.all([
        page.waitForResponse(response => response.url()===target &&
          response.request().method()==="POST" && response.status()===409),
        close.click(),
      ]);
      await send.waitFor({state:"hidden"});
      assert.deepEqual(unexpected,[{email:info.email}]);
      assert.throws(() => assertNoCancelWrite(unexpected),{code:"ERR_ASSERTION",message:/invite-no-mutation/});
      assertNoCancelWrite(attempts);
    } finally {
      simulateCancelWrite = false;
    }
    await summary.click();
    // URL/配送ではなく入力契約を照合する合成値。すべての招待通信は上記interceptで止めている。
    Object.assign(info,{
      email:"a".repeat(64)+"@"+"b".repeat(63)+"."+"c".repeat(63)+"."+"d".repeat(53)+".invalid",
      name:"𠮷".repeat(200),
      display_name:"𠮷".repeat(199)+"名",
    });
    assert.equal(info.email.length,254);
    assert.equal(Array.from(info.name).length,200);
    assert.equal(Array.from(info.display_name).length,200);
    // 公開する画像はメールアドレスを含まない独立した実入力エラーから取得する。
    // 有効な254文字のアドレスを含む本来の境界・訂正・再送検査は直後に省略せず実行する。
    await email.fill("");
    await name.fill(info.name+"𠮷");
    await display.fill(info.display_name);
    await send.press("Enter");
    await page.locator("#validation-for-invite-name").getByText("200文字以内で入力してください。",{exact:true}).waitFor();
    assert.equal(await email.inputValue(),"");
    assert.equal(await name.inputValue(),info.name+"𠮷");
    assert.equal(attempts.length,0);
    await capture("115-invite-length",form);
    await email.fill(info.email);
    await name.fill(info.name);
    await display.fill(info.display_name);
    for(const [control,key,max] of [[email,"email",254],[name,"name",200],[display,"display_name",200]]){
      const invalid=info[key]+(key==="email"?"x":"𠮷");
      await control.fill("");
      await control.focus();
      await page.keyboard.insertText(invalid);
      assert.equal(await control.inputValue(),invalid);
      await send.press("Enter");
      await page.locator("#validation-for-invite-"+key).getByText(max+"文字以内で入力してください。",{exact:true}).waitFor();
      assert.equal(await control.inputValue(),invalid);
      assert.equal(await control.evaluate(el=>el===document.activeElement),true);
      assert.equal(attempts.length,0,"[invite-over-limit-before-request]");
      await control.fill(info[key]);
    }
    assert.deepEqual(await Promise.all([email.inputValue(),name.inputValue(),display.inputValue()]),[info.email,info.name,info.display_name]);
    assert.equal(await validation.isVisible(),false);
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
    assert.deepEqual(attempts,[info,info],"[invite-boundary-once]");
    await capture("94-invite-accepted",success);
  } finally {
    await Promise.allSettled(paused.map(route => route.abort()));
    await page.unroute(target,intercept);
    await page.setViewportSize(viewport);
  }
};
