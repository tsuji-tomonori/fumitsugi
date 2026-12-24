const assert = require("node:assert/strict");

// ACCESS-043: 同一利用者の別タブから古い入力を保存しても、先の保存は失われない。
module.exports = async function profileConflict111(browser, origin,guideCapture) {
  assert.equal(new URL(origin).hostname, "127.0.0.1");
  const actor = "reader-fixture";
  const context = await browser.newContext({
    locale:"ja-JP", viewport:{width:390,height:780}, extraHTTPHeaders:{"X-Test-Screen":"organization"},
  });
  const trace=await require("./profile_trace99.cjs")(context,origin);
  const profileUrl = new URL("/api/profile",origin).href;
  const openProfile = page=>page.getByRole("button",{name:"自分のプロフィールを確認",exact:true});
  const name = page=>page.getByRole("textbox",{name:"自分の氏名"});
  const display = page=>page.getByRole("textbox",{name:"自分の表示名"});
  const isProfile = (response,method)=>response.url()===profileUrl && response.request().method()===method;
  async function open(page) {
    const response = page.waitForResponse(result=>isProfile(result,"GET"));
    await openProfile(page).click();
    assert.equal((await response).status(),200);
    await display(page).waitFor();
    return (await response).json();
  }
  async function tab() {
    const page = await context.newPage();
    await page.addInitScript(token=>localStorage.setItem("access",token),actor);
    await page.goto(new URL("#/organization",origin).href);
    await page.getByRole("heading",{name:"組織",exact:true}).waitFor();
    return page;
  }
  async function save(page, fullname, nickname) {
    await name(page).fill(fullname);
    await display(page).fill(nickname);
    const response = page.waitForResponse(result=>isProfile(result,"PUT"));
    await page.getByRole("button",{name:"プロフィールを保存",exact:true}).press("Enter");
    return response;
  }
  try {
    const first = await tab();
    const initial = await trace(first,"profile-open-first",()=>open(first));
    const second = await tab();
    assert.deepEqual(await trace(second,"profile-open-second",()=>open(second)),initial);
    const winner = {name:"合成の更新者",display_name:"先に保存した表示名"};
    const accepted = await trace(first,"profile-update",()=>save(first,winner.name,winner.display_name));
    assert.equal(accepted.status(),200);
    const persisted = {id:initial.id,generation:initial.generation+1,...winner};
    assert.deepEqual(await accepted.json(),persisted);
    const refused = await trace(second,"profile-stale",()=>save(second,"後の合成更新者","古いタブからの表示名"));
    assert.equal(refused.request().postDataJSON().expected,initial.generation);
    assert.equal(refused.status(),409);
    const conflict = second.getByRole("alert").and(second.getByText("プロフィールが変更されました。再度確認してください。",{exact:true}));
    await conflict.waitFor();
    assert.equal(await name(second).inputValue(),"後の合成更新者");
    assert.equal(await display(second).inputValue(),"古いタブからの表示名",
      "[profile-conflict-keep-input] 競合の直後に修正する入力を失わない");
    assert.ok(await conflict.evaluate(el=>{
      const rect=el.getBoundingClientRect();
      return rect.width>0 && rect.height>0 && rect.left>=0 && rect.right<=innerWidth;
    }),"[profile-conflict-narrow] 390pxで競合案内が横に見切れない");
    await second.reload();
    await second.getByRole("heading",{name:"組織",exact:true}).waitFor();
    assert.deepEqual(await trace(second,"profile-reopen",()=>open(second)),persisted,"[profile-conflict-no-overwrite] 再取得で先の氏名と表示名だけが残る");
    assert.equal(await name(second).inputValue(),winner.name);
    assert.equal(await display(second).inputValue(),winner.display_name);
    // 本人の連絡先確認は明示した要求だけ。既存プロフィール保存と混同しない。
    const contactButton=second.getByRole("button",{name:"確認済みの連絡先を確認",exact:true});
    if(guideCapture) await guideCapture(second,"100-profile-contact-open",contactButton);
    const contactResponse=second.waitForResponse(r=>
      new URL(r.url()).pathname==="/api/profile" &&
      new URL(r.url()).searchParams.get("contact")==="true" && r.request().method()==="GET");
    await name(second).fill("未保存の修正");
    second.once("dialog",dialog=>dialog.dismiss());
    await trace(second,"profile-contact-cancel",()=>contactButton.click());
    assert.equal(await name(second).inputValue(),"未保存の修正","[profile-contact-keeps-dirty] 照合の前に未保存編集を保護");
    second.once("dialog",dialog=>dialog.accept());
    const contact=await trace(second,"profile-contact",async()=>{await contactButton.click();return contactResponse;});
    assert.equal(contact.status(),200);
    assert.equal(contact.headers()["cache-control"],"private, no-store");
    assert.deepEqual(await contact.json(),{...persisted,contact_status:"確認済み",verified_contact:"browser-contact@example.invalid"});
    await second.getByText("連絡先：browser-contact@example.invalid",{exact:true}).waitFor();
    assert.equal(await name(second).inputValue(),winner.name);
    const normal=await first.request.get(profileUrl,{headers:{Authorization:"Bearer "+actor,"X-Test-Screen":"fixture"}});
    assert.deepEqual(await normal.json(),persisted,"[profile-contact-read-only] 通常のプロフィールに連絡先を保存しない");
    // 外部照合の失敗は、以前の確認済み値を現在値として残さない。
    await second.route("**/api/profile?contact=true",r=>r.fulfill({
      status:503,contentType:"application/json",body:JSON.stringify({detail:"確認済みの連絡先を取得できません。"})
    }));
    await contactButton.click();
    await second.getByRole("alert").and(second.getByText("確認済みの連絡先を取得できません。",{exact:true})).waitFor();
    assert.equal(await second.getByText("連絡先：browser-contact@example.invalid",{exact:true}).count(),0);
    const unconfirmed=second.getByText("連絡先：未確認",{exact:true});
    await unconfirmed.waitFor();
    if(guideCapture) await guideCapture(second,"100-profile-contact-unconfirmed",unconfirmed);
  } finally {
    await context.close();
  }
};
