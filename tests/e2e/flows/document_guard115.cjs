const assert = require("node:assert/strict");

module.exports = async function documentGuard(browser, portal, guideCapture) {
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const context=await browser.newContext({locale:"ja-JP"});
  try {
    const api=async (path,method="GET",data)=>{
      const response=await context.request.fetch(new URL("api/"+path,portal).href,{
        method,data,headers:{Authorization:"Bearer browser-fixture"},
      });
      assert.ok(response.ok(),path);
      return response.json();
    };
    const group=await api("groups","POST",{
      name:"文書入力条件の確認用プロジェクト",kind:"プロジェクト",leaders:["browser-user"],members:[],
    });
    const initial=await api("documents","POST",{project:group.id});
    const page=await context.newPage();
    await page.addInitScript(()=>localStorage.setItem("access","browser-fixture"));
    const overflow=Array(33).fill("admin").join("\n");
    const controls=page.getByText(/^文書の公開条件・閲覧範囲　/);
    const button=name=>page.getByRole("button",{name,exact:true});
    const writes=[];
    page.on("request",req=>{
      if (req.method()!=="GET" && new URL(req.url()).pathname.startsWith("/api/documents")) {
        writes.push([req.method(),new URL(req.url()).pathname,req.postDataJSON()]);
      }
    });
    async function reject(control, action) {
      await action.click();
      await control.and(page.locator("[aria-invalid=true]")).waitFor();
      assert.equal(await control.inputValue(),overflow,"[document-guard-retains-route]");
      assert.ok(await control.evaluate(el=>el===document.activeElement),"[document-guard-focus]");
      assert.deepEqual(writes,[],"[document-guard-no-write]");
      await page.locator("#validation").getByText("32段以内にしてください（1行に1段）。",{exact:true}).waitFor();
    }
    const edit=new URL("#/workspace/"+initial.id,portal).href;
    await page.goto(edit);
    await controls.click();
    const step=page.locator("#step-order");
    await step.fill(overflow);
    await reject(step,button("条件を更新"));
    await step.fill("admin");
    const update=page.waitForResponse(r=>r.request().method()==="PUT" &&
      new URL(r.url()).pathname==="/api/documents/"+initial.id+"/settings");
    await button("条件を更新").click();
    const saved=await update;
    assert.equal(saved.status(),200);
    assert.equal(writes.length,1);
    assert.deepEqual(writes[0][2].steps,["admin"]);
    assert.deepEqual((await saved.json()).steps,["admin"]);
    await page.waitForURL(new URL("#/workspace",portal).href);
    await page.goto(edit);
    await controls.click();
    assert.equal(await step.inputValue(),"admin");

    writes.length=0;
    await page.goto(new URL("#/workspace",portal).href);
    await page.locator("details.create > summary").click();
    await page.locator("#project").selectOption(group.id);
    await controls.click();
    const access=page.locator("#access-order");
    await access.fill(overflow);
    await controls.click();
    assert.equal(await access.isVisible(),false);
    await page.getByLabel("ファイルを選択",{exact:true}).setInputFiles(
      {name:"合成文書.md",mimeType:"text/markdown",buffer:Buffer.from("# 合成文書\n\n取り込み内容。\n")}
    );
    await reject(access,button("取り込んで編集"));
    assert.equal(await page.getByLabel("選択中のファイル").locator("li").count(),1);
    if(guideCapture) await guideCapture(page,"100-document-create-guard",access);
    await access.fill("admin");
    const create=page.waitForResponse(r=>r.request().method()==="POST" && new URL(r.url()).pathname==="/api/documents");
    await button("取り込んで編集").click();
    assert.equal((await create).status(),201);
    await page.locator("#body").waitFor();
    assert.match(await page.locator("#body").inputValue(),/取り込み内容/);
    assert.equal(writes.length,1);
    assert.equal(writes[0][2].project,group.id);
    assert.deepEqual(writes[0][2].access_steps,["admin"]);
  } finally {
    await context.close();
  }
};
