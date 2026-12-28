const assert = require("node:assert/strict");

module.exports = async (page, guideCapture) => {
  const title = "入力上限を確かめる合成の組織";
  const groupEndpoint = "/api/groups";
  const groupWrite = r => new URL(r.url()).pathname === groupEndpoint && r.method() === "POST";
  const mutations = [];
  const watch = request => { if (groupWrite(request)) mutations.push(request.postDataJSON()); };
  page.on("request",watch);
  try {
    await page.getByRole("button",{name:"部署・プロジェクト・属性値を作成",exact:true}).click();
    await page.locator("#kind").selectOption("プロジェクト");
    await page.locator("#name").fill(title);
    const leaders = page.locator("#leaders");
    const save = page.getByRole("button",{name:"保存",exact:true});
    const nameInput=page.locator("#name");
    const requiredName=await nameInput.evaluate(el=>el.required&&el.labels[0].querySelector(".required")?.textContent.trim()==="*");
    assert.equal(requiredName,true,"[group-name-required]");
    await leaders.fill("browser-user");
    await nameInput.fill("");
    await save.press("Enter");
    const nameHint=page.locator("#validation-for-name");
    await nameHint.waitFor();
    assert.equal(await nameInput.getAttribute("aria-invalid"),"true","[group-name-empty-invalid]");
    assert.equal(await leaders.inputValue(),"browser-user");
    assert.deepEqual(mutations,[],"[group-name-empty-no-write]");
    await nameInput.fill(title);
    await nameHint.waitFor({state:"hidden"});
    const ids = ["browser-user",...Array.from({length:63},(_,i)=>"synthetic-leader-"+i)];
    const invalid = ids.concat("one-extra-leader").join("\n");
    await leaders.fill(invalid);
    await save.press("Enter");
    const hint = page.locator("#validation-for-leaders");
    await hint.waitFor({timeout:2500}).catch(cause=>{
      throw new Error("[org-leaders-limit] 上限超過を送信前に入力欄で案内する。送信数: "+mutations.length,{cause});
    });
    assert.match(await hint.innerText(),/64人以内/);
    assert.equal(await leaders.getAttribute("aria-describedby"),"validation-for-leaders");
    assert.equal(await leaders.evaluate(el=>el===document.activeElement),true);
    assert.equal(await leaders.inputValue(),invalid);
    assert.equal(await page.locator("#name").inputValue(),title);
    assert.deepEqual(mutations,[]);
    await leaders.fill(ids.join("\n \n"));
    await hint.waitFor({state:"hidden"});
    const response = page.waitForResponse(r=>groupWrite(r.request()));
    await save.press("Enter");
    const saved = await response;
    assert.equal(saved.status(),201);
    assert.deepEqual(mutations.map(row=>row.leaders),[ids]);
    assert.deepEqual(mutations.map(row=>row.name),[title],"[group-name-corrected-once]");
    const result = await saved.json();
    const persisted = await page.request.get(new URL(groupEndpoint, page.url()).href,{
      headers:{Authorization:"Bearer browser-fixture"},
    });
    const before = (await persisted.json()).find(row=>row.id===result.id);
    assert.equal(before.name,title);
    assert.deepEqual(before.leaders,ids);
    await page.locator("article").getByText(title,{exact:true}).waitFor();
    const entry = page.locator("article .entry").filter({has:page.getByText(title,{exact:true})});
    const writeAttempts=[];
    const watchCancel = req => {
      const url = new URL(req.url());
      if (url.origin===new URL(page.url()).origin && url.pathname.startsWith("/api/") &&
          ["POST","PUT","PATCH","DELETE"].includes(req.method())) writeAttempts.push(req.method()+" "+url.pathname);
    };
    page.on("request",watchCancel);
    try {
      const open = () => entry.getByRole("button",{name:"設定",exact:true}).click();
      await open();
      const name = page.locator("#name");
      assert.equal(await name.inputValue(),before.name);
      const pending = before.name+"（未保存）";
      await name.fill(pending);
      const cancel = page.locator("[data-edit]").filter({has:name}).getByRole("link",{name:"入力を中止",exact:true});
      async function decideDiscard(accept) {
        const waiting = page.waitForEvent("dialog",{timeout:2500}).catch(cause=>{
          throw new Error("[group-cancel-confirms-discard] 破棄の確認が表示されない。",{cause});
        });
        const click = cancel.click();
        const confirm = await waiting;
        const type = confirm.type();
        const message = confirm.message();
        if (accept) await confirm.accept();
        else await confirm.dismiss();
        await click;
        assert.equal(type,"confirm");
        assert.match(message,/保存していない入力を破棄/);
      }
      await decideDiscard(false);
      assert.equal(await name.inputValue(),pending,"[group-cancel-keeps-draft]");
      assert.deepEqual(writeAttempts,[],"[group-cancel-avoids-writes]");
      await decideDiscard(true);
      await name.waitFor({state:"hidden"});
      await entry.waitFor();
      assert.equal(await page.getByText(pending,{exact:true}).count(),0);
      await open();
      assert.equal(await name.inputValue(),before.name,"[group-cancel-keeps-saved]");
      if(guideCapture) await guideCapture(page,"100-group-cancel",name);
      const reread = await page.request.get(new URL(groupEndpoint,page.url()).href,{
        headers:{Authorization:"Bearer browser-fixture"},
      });
      const after = (await reread.json()).find(row=>row.id===result.id);
      assert.deepEqual(after,before);
      assert.deepEqual(writeAttempts,[],"[group-cancel-avoids-writes]");
      await cancel.click();
      await entry.waitFor();
      assert.deepEqual(writeAttempts,[],"[group-cancel-avoids-writes]");
      console.log("UI-082: 組織の未保存編集を保持・破棄し、一覧と保存済み設定へ戻った。更新0件。");
    } finally {
      page.off("request",watchCancel);
    }
    await require("./dictionary_edit115.cjs")(page);

  } finally {
    page.off("request",watch);
  }
};
