const assert = require("node:assert/strict");

module.exports = async function profileInputs(browser, origin, guideCapture) {
  assert.equal(new URL(origin).hostname, "127.0.0.1");
  const context=await browser.newContext({locale:"ja-JP",viewport:{width:390,height:844}});
  try {
    const page=await context.newPage();
    await page.addInitScript(()=>localStorage.setItem("access","editor-fixture"));
    await page.goto(new URL("#/organization",origin).href);
    const profile = () => page.waitForResponse(response=>
      new URL(response.url()).pathname==="/api/profile" && response.request().method()==="GET");
    const button = label=>page.getByRole("button",{name:label,exact:true});
    async function open() {
      const pending=profile();
      await button("自分のプロフィールを確認").click();
      const response=await pending;
      assert.ok(response.ok());
      await page.locator("#my-name").waitFor();
      return response.json();
    }
    const initial=await open();
    const name=page.locator("#my-name"), display=page.locator("#my-display");
    for(const field of [name,display]) {
      assert.ok(await field.evaluate(el=>el.required && el.dataset.maxCharacters==="200" && !el.hasAttribute("maxlength")));
    }
    async function write(field, value) {
      await field.fill("");
      await field.focus();
      await page.keyboard.insertText(value);
      assert.equal(await field.inputValue(),value,"[profile-full-unicode-input]");
    }
    const writes=[];
    const isWrite=req=>new URL(req.url()).pathname==="/api/profile" && req.method()==="PUT";
    page.on("request",req=>{if(isWrite(req))writes.push(req.postDataJSON());});
    const goodName="あ".repeat(199)+"𠮷";
    const tooLong="い".repeat(200)+"𠮷";
    await write(name,goodName);
    await write(display,tooLong);
    await button("プロフィールを保存").click();
    await page.getByText("200文字以内で入力してください。",{exact:true}).waitFor();
    await page.locator("#my-display[aria-invalid=true]:focus").waitFor();
    assert.deepEqual(writes,[],"[profile-oversize-no-update]");
    assert.equal(await display.inputValue(),tooLong);
    if(guideCapture) await guideCapture(page,"100-profile-limit",display);
    const goodDisplay="合成の表示名𠮷";
    await write(display," "+goodDisplay+" ");
    const completion=page.waitForResponse(response=>isWrite(response.request()));
    await button("プロフィールを保存").click();
    const result=await completion;
    assert.equal(result.status(),200);
    const expected={name:goodName,display_name:goodDisplay,expected:initial.generation};
    assert.deepEqual(writes,[expected]);
    const saved={id:initial.id,name:goodName,display_name:goodDisplay,generation:initial.generation+1};
    assert.deepEqual(await result.json(),saved);
    await page.reload();
    assert.deepEqual(await open(),saved);
    assert.equal(await name.inputValue(),goodName);
    assert.equal(await display.inputValue(),goodDisplay);
  } finally {
    await context.close();
  }
};
