const assert=require("node:assert/strict");

module.exports=async function legacyRouteBounds(browser,portal){
 assert.equal(new URL(portal).hostname,"127.0.0.1");
 const origin=new URL(portal).origin;
 const context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:900}});
 async function api(path,method="GET",data,status=200){
  const response=await context.request.fetch(new URL("api/"+path,portal).href,{method,data,headers:{Authorization:"Bearer browser-fixture"}});
  assert.equal(response.status(),status,await response.text());return response.json();
 }
 const prior=await api("approval-policy");
 try{
  await api("approval-policy","PUT",{expected:prior.generation,steps:[],access_steps:[],auto_values:[]});
  const project=await api("groups","POST",{kind:"プロジェクト",name:"順次承認入力と取消",leaders:["browser-user"],members:["reviewer"]},201);
  const alternate=await api("groups","POST",{kind:"プロジェクト",name:"作成取消の別プロジェクト",leaders:["browser-user"]},201);
  const doc=await api("documents","POST",{project:project.id},201);
  await api("documents/"+doc.id+"/revisions","POST",{expected:doc.sequence,title:"既存の設定",sections:[{heading:"手順",text:"本文"}]},201);
  await api("metadata/route-cancel-proof","PUT",{label:"取消用の属性",visibility:"全員",expected:0});
  const tag=await api("groups","POST",{kind:"route-cancel-proof",name:"取消属性",leaders:["browser-user"]},201);
  const page=await context.newPage();page.setDefaultTimeout(30000);
  await page.addInitScript(()=>localStorage.setItem("access","browser-fixture"));
  async function chooseDiscard(link,accept){
   const waiting=page.waitForEvent("dialog");
   const clicking=link.click();
   const prompt=await waiting;assert.match(prompt.message(),/保存していない入力を破棄/);
   if(accept)await prompt.accept();else await prompt.dismiss();
   await clicking;
  }
  const attempts=[];
  const observe=request=>{
   if(new URL(request.url()).origin===origin&&new URL(request.url()).pathname.startsWith("/api/")&&
      ["POST","PUT","PATCH","DELETE"].includes(request.method()))
    attempts.push([request.method(),new URL(request.url()).pathname,request.postDataJSON()]);
  };
  page.on("request",observe);
  async function boundary({open,keys,saveName,path,read,successText,afterURL}){
   let panel=await open();
   const before=await read();
   assert.ok(before);
   const initial=await Promise.all(keys.map(key=>panel.locator("#"+key).inputValue()));
   const save=()=>panel.getByRole("button",{name:saveName,exact:true});
   let observed=attempts.length;
   for(const key of keys){
    const field=panel.locator("#"+key), initialValue=await field.inputValue();
    assert.equal(await field.getAttribute("data-max-line-length"),"200");
    await field.fill("😀".repeat(201));
    await save().click();
    await page.locator("#validation-for-"+key).filter({hasText:"200文字以内"}).waitFor();
    assert.equal(await field.inputValue(),"😀".repeat(201),"[legacy-route-length-kept]");
    assert.equal(attempts.length,observed,"[legacy-route-before-request]");
    await field.fill("person/unregistered-route-user");
    const rejected=page.waitForResponse(r=>r.request().method()==="PUT"&&new URL(r.url()).pathname===path);
    await save().click();
    assert.equal((await rejected).status(),422,"[legacy-route-server-rejected]");
    await page.locator("#operation-status").filter({hasText:"所属先に登録されている利用者を選択"}).waitFor();
    assert.equal(await field.inputValue(),"person/unregistered-route-user");
    assert.deepEqual(await read(),before);
    observed++;
    assert.equal(attempts.length,observed);
    await field.fill(initialValue);
   }
   // 選択肢はその場の経路編集だけに作用し、確定前の中止では保存しない。
   for(const key of keys){
    await panel.locator("#"+key+"-choice").selectOption("admin");
    await panel.locator("#"+key+"-choice + button").click();
    assert.ok((await panel.locator("#"+key).inputValue()).trim().endsWith("admin"));
   }
   const changed=await Promise.all(keys.map(key=>panel.locator("#"+key).inputValue()));
   const cancel=panel.getByRole("link",{name:"入力を中止",exact:true});
   await chooseDiscard(cancel,false);
   assert.deepEqual(await Promise.all(keys.map(key=>panel.locator("#"+key).inputValue())),changed);
   await chooseDiscard(cancel,true);
   await cancel.waitFor({state:"hidden"});
   assert.equal(attempts.length,observed,"[legacy-route-choice-cancel-no-write]");
   assert.deepEqual(await read(),before);
   panel=await open();
   assert.deepEqual(await Promise.all(keys.map(key=>panel.locator("#"+key).inputValue())),initial);
   await panel.locator("#"+keys[0]).fill("admin");
   await panel.locator("#"+keys[1]).fill("person/reviewer");
   const accepted=page.waitForResponse(r=>r.request().method()==="PUT"&&new URL(r.url()).pathname===path);
   await save().click();
   assert.equal((await accepted).status(),200);
   assert.equal(attempts.length,observed+1,"[legacy-route-corrected-once]");
   const after=await read();
   assert.deepEqual(after.steps,["admin"]);
   assert.deepEqual(after.access_steps,["person/reviewer"],"[legacy-route-saved-readback]");
   if(successText)await page.locator("#operation-status").filter({hasText:successText}).waitFor();
   if(afterURL)await page.waitForURL(new URL(afterURL,portal).href);
  }
  const policyPanel=async()=>{
   if(!page.url().includes("#/settings"))await page.goto(new URL("#/settings",portal).href);
   const summary=page.getByText("全体の承認経路",{exact:true});
   await summary.click();
   const panel=summary.locator("..");
   await panel.locator("#publish-order").waitFor();
   return panel;
  };
  await boundary({open:policyPanel,keys:["publish-order","read-order"],saveName:"全体の経路を保存",path:"/api/approval-policy",read:()=>api("approval-policy"),successText:"全体の承認経路を保存しました。"});
  const groupPanel=async()=>{
   if(!page.url().includes("#/organization"))await page.goto(new URL("#/organization",portal).href);
   const entry=page.locator(".entry").filter({has:page.getByText(project.name,{exact:true})});
   await entry.getByRole("button",{name:"設定",exact:true}).click();
   const panel=page.locator("#group-settings");
   await panel.getByText(/^文書の公開条件・閲覧範囲/).click();
   return panel;
  };
  await boundary({open:groupPanel,keys:["step-order","access-order"],saveName:"保存",path:"/api/groups/"+project.id,read:async()=> (await api("groups")).find(item=>item.id===project.id),successText:"組織の設定を保存しました。"});
  const docPanel=async()=>{
   if(!page.url().includes("#/workspace/"+doc.id))await page.goto(new URL("#/workspace/"+doc.id,portal).href);
   const panel=page.locator("#document-settings");
   await panel.locator("summary").click();
   return panel;
  };
  await boundary({open:docPanel,keys:["step-order","access-order"],saveName:"条件を更新",path:"/api/documents/"+doc.id+"/settings",read:async()=> (await api("documents/"+doc.id+"?workspace=true")).settings,afterURL:"#/workspace"});
  await page.goto(new URL("#/workspace",portal).href);
  const beforeCreate=await api("documents?workspace=true"), count=attempts.length;
  const create=page.locator("details.create");
  await create.locator(":scope > summary").click();
  const initialProject=await create.locator("#project").inputValue();
  const different=initialProject===project.id?alternate.id:project.id;
  assert.notEqual(different,initialProject);
  await create.locator("#project").selectOption(different);
  await create.getByText(/^文書の公開条件・閲覧範囲/).click();
  await create.locator("#step-order-choice").selectOption("admin");
  await create.locator("#step-order-choice + button").click();
  await create.locator("#auto-values").selectOption(tag.id);
  const cancel=create.getByRole("link",{name:"入力を中止",exact:true});
  await chooseDiscard(cancel,false);
  assert.equal(await create.locator("#project").inputValue(),different);
  assert.equal(await create.locator("#step-order").inputValue(),"admin");
  assert.deepEqual(await create.locator("#auto-values option:checked").evaluateAll(options=>options.map(item=>item.value)),[tag.id]);
  await chooseDiscard(cancel,true);
  await cancel.waitFor({state:"hidden"});
  await create.locator(":scope > summary").click();
  assert.equal(await create.locator("#project").inputValue(),initialProject);
  await create.getByText(/^文書の公開条件・閲覧範囲/).click();
  assert.equal(await create.locator("#step-order").inputValue(),"");
  assert.equal(await create.locator("#auto-values option:checked").count(),0);
  assert.deepEqual(await api("documents?workspace=true"),beforeCreate,"[document-create-cancel-list]");
  assert.equal(attempts.length,count,"[document-create-cancel-no-write]");
  page.off("request",observe);
 }finally{
  const current=await api("approval-policy");
  if(current.generation!==prior.generation){
   const {id,generation,...values}=prior;
   await api("approval-policy","PUT",{...values,expected:current.generation});
  }
  await context.close();
 }
};
