const assert = require("node:assert/strict");

module.exports=async function formRetry(browser,portal,capture=async()=>{},checkpoint=async()=>{}){
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:900}});
  try {
    const api=async(path,method="GET",data,status=200)=>{
      const response=await context.request.fetch(new URL("api/"+path,portal).href,{
        method,data,headers:{Authorization:"Bearer browser-fixture"},
      });
      assert.equal(response.status(),status,path);
      return response.json();
    };
    const project=await api("groups","POST",{kind:"プロジェクト",name:"合成・入力保持",leaders:["browser-user"]},201);
    const page=await context.newPage();
    await page.addInitScript(origin=>{
      if(window.top===window && location.origin===origin) localStorage.setItem("access","browser-fixture");
    },new URL(portal).origin);
    const button=name=>page.getByRole("button",{name,exact:true});
    await page.goto(new URL("#/reviews",portal).href);
    await page.getByText("レビュー規程を提案",{exact:true}).click();
    const title=page.locator("#rule-title"),projectField=page.locator("#rule-project"),checks=page.locator("#checks");
    const validTitle="𠮷".repeat(200),invalidTitle=validTitle+"𠮷";
    const writes=[];
    page.on("request",r=>{
      if(["POST","PUT"].includes(r.method())&&new URL(r.url()).pathname.startsWith("/api/"))writes.push(r);
    });
    await projectField.selectOption(project.id);
    await checks.fill("合成・本人確認");
    await title.fill("");
    await title.focus();
    await page.keyboard.insertText(invalidTitle);
    assert.equal(await title.inputValue(),invalidTitle,"[rule-title-codepoint-retention]");
    assert.equal(await title.getAttribute("maxlength"),null);
    await button("承認を依頼").click();
    await page.locator("#validation-for-rule-title").getByText("200文字以内で入力してください。",{exact:true}).waitFor();
    assert.equal(await title.inputValue(),invalidTitle);
    assert.equal(await title.evaluate(el=>el===document.activeElement),true);
    assert.deepEqual(writes,[],"[rule-title-before-request]");
    await capture(page,"115-rule-title-invalid",title);
    await title.fill(validTitle);
    const beforeRules=await api("rules");
    await page.route("**/api/rules",route=>{
      assert.equal(route.request().method(),"POST");
      return route.fulfill({status:503,json:{detail:"規程提案の一時的な障害です。"}});
    },{times:1});
    const failure=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/rules");
    await button("承認を依頼").click();
    assert.equal((await failure).status(),503);
    await page.getByRole("alert").filter({hasText:"規程提案の一時的な障害です。"}).waitFor();
    assert.deepEqual([await title.inputValue(),await projectField.inputValue(),await checks.inputValue()],
      [validTitle,project.id,"合成・本人確認"],"[rule-proposal-keep-input]");
    assert.deepEqual(await api("rules"),beforeRules);
    const saveRule=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/rules");
    await button("承認を依頼").click();
    const ruleResponse=await saveRule;
    assert.equal(ruleResponse.status(),201);
    const rule=await ruleResponse.json();
    await page.getByText(validTitle,{exact:true}).waitFor();
    assert.equal(writes.length,2,"[rule-proposal-retry-once]");
    assert.deepEqual(writes.map(r=>r.postDataJSON()),Array(2).fill({title:validTitle,project:project.id,checks:["合成・本人確認"]}));
    assert.deepEqual((await api("rules")).find(r=>r.id===rule.id),rule);
    assert.equal(Array.from(rule.title).length,200);
    await checkpoint(page,{failed:503,accepted:ruleResponse.status(),calls:writes.length,titleLength:Array.from(rule.title).length});

    const key="input-retry-field";
    const saved=await api("metadata/"+key,"PUT",{label:"合成・属性定義",visibility:"所属者",expected:0});
    await page.goto(new URL("#/settings",portal).href);
    await button(saved.label+"を設定").click();
    const label=page.locator("#field-label"),scope=page.locator("#field-scope");
    const modifiedLabel=saved.label+"（変更予定）";
    await label.fill(modifiedLabel);
    await scope.selectOption("全員");
    writes.length=0;
    const fieldPath="/api/metadata/"+key;
    const fieldMatch=r=>r.request().method()==="PUT"&&new URL(r.url()).pathname===fieldPath;
    await page.route("**"+fieldPath,route=>route.fulfill({status:503,json:{detail:"属性更新の一時的な障害です。"}}),{times:1});
    const metadataFailure=page.waitForResponse(fieldMatch);
    await button("項目を保存").click();
    assert.equal((await metadataFailure).status(),503);
    await page.getByRole("alert").filter({hasText:"属性更新の一時的な障害です。"}).waitFor();
    assert.deepEqual([await label.inputValue(),await scope.inputValue()],[modifiedLabel,"全員"],"[metadata-error-input-retained]");
    assert.deepEqual((await api("metadata")).find(r=>r.id===key),saved);
    await capture(page,"115-metadata-retry",label);
    const cancel=page.getByRole("link",{name:"入力を中止",exact:true});
    page.once("dialog",d=>d.dismiss());
    await cancel.click();
    assert.deepEqual([await label.inputValue(),await scope.inputValue()],[modifiedLabel,"全員"],"[metadata-cancel-keep-input]");
    page.once("dialog",d=>d.accept());
    await cancel.click();
    await button(saved.label+"を設定").waitFor();
    assert.equal(writes.length,1,"[metadata-cancel-no-write]");
    assert.deepEqual((await api("metadata")).find(r=>r.id===key),saved);
    await button(saved.label+"を設定").click();
    assert.deepEqual([await label.inputValue(),await scope.inputValue()],[saved.label,saved.visibility]);
    await label.fill(modifiedLabel);
    await scope.selectOption("全員");
    const result=page.waitForResponse(fieldMatch);
    await button("項目を保存").click();
    const changed=await result;
    assert.equal(changed.status(),200);
    const updated=await changed.json();
    await button(modifiedLabel+"を設定").waitFor();
    assert.deepEqual([updated.label,updated.visibility,updated.generation],[modifiedLabel,"全員",saved.generation+1]);
    assert.equal(writes.length,2,"[metadata-corrected-once]");
    assert.deepEqual((await api("metadata")).find(r=>r.id===key),updated);
    await button(modifiedLabel+"を設定").click();
    assert.deepEqual([await label.inputValue(),await scope.inputValue()],[modifiedLabel,"全員"]);
    assert.equal(await page.locator("#field-key").count(),0);
    // 別担当が公開範囲を保存した後の409。ユーザーの未保存入力は残し、他の変更を上書きしない。
    const localName=modifiedLabel+"（未保存）";
    await label.fill(localName);
    await scope.selectOption("所属者");
    const concurrent=await api("metadata/"+key,"PUT",{
      label:"合成・別担当の変更",visibility:"所属者と上長",expected:updated.generation,
    });
    const conflictWait=page.waitForResponse(fieldMatch);
    await button("項目を保存").click();
    assert.equal((await conflictWait).status(),409,"[metadata-conflict-denied]");
    await page.getByRole("alert").filter({hasText:"設定が更新されています。"}).waitFor();
    assert.deepEqual([await label.inputValue(),await scope.inputValue()],[localName,"所属者"],"[metadata-conflict-retained]");
    assert.deepEqual((await api("metadata")).find(r=>r.id===key),concurrent);
    page.once("dialog",d=>d.accept());
    await cancel.click();
    await button(concurrent.label+"を設定").click();
    assert.deepEqual([await label.inputValue(),await scope.inputValue()],[concurrent.label,concurrent.visibility],"[metadata-conflict-current]");
    assert.equal(writes.length,3);
  } finally {await context.close();}
};
