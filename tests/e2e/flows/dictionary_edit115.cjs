const assert=require("node:assert/strict");

module.exports=async function dictionaryEdit(page){
 const origin=new URL(page.url()).origin;
 assert.equal(new URL(origin).hostname,"127.0.0.1");
 const token={Authorization:"Bearer browser-fixture"};
 async function api(path,method="GET",data,status=200){
  const result=await page.request.fetch(origin+"/api/"+path,{method,data,headers:token});
  assert.equal(result.status(),status,await result.text());return result.json();
 }
 const key="dictionary-edit-proof", title="既存辞書の境界試験";
 await api("metadata/"+key,"PUT",{label:"辞書編集の合成属性",visibility:"全員",expected:0});
 const created=await api("groups","POST",{kind:key,name:title,leaders:["browser-user"],
  aliases:["元の別名"],keywords:["元の語句"],exclusions:["元の除外"]},201);
 const original=(await api("groups")).find(row=>row.id===created.id);
 assert.ok(original);
 await page.reload();
 const entry=page.locator("article .entry").filter({has:page.getByText(title,{exact:true})});
 await entry.waitFor();
 const writes=[];
 page.on("request",observe);
 function observe(request){
  if(["POST","PUT","PATCH","DELETE"].includes(request.method())&&new URL(request.url()).origin===origin&&new URL(request.url()).pathname.startsWith("/api/"))
   writes.push({method:request.method(),path:new URL(request.url()).pathname,data:request.postDataJSON()});
 }
 const panel=page.locator("#group-settings");
 const field=name=>panel.locator("#"+name);
 const save=panel.getByRole("button",{name:"保存",exact:true});
 const summary=panel.getByText("分類候補の辞書（部署・プロジェクトを除く）",{exact:true});
 const keys=["aliases","keywords","exclusions"];
 const values=Object.fromEntries(keys.map((name,i)=>[name,["😀".repeat(200),...Array.from({length:31},(_,j)=>"辞書編集-"+i+"-"+j)]]));
 const state=async()=> (await api("groups")).find(row=>row.id===original.id);
 async function open(){
  await entry.getByRole("button",{name:"設定",exact:true}).click();
  await panel.waitFor();
  await summary.click();
 }
 try{
  await open();
  for(const name of keys){
   const before=await field(name).inputValue();
   assert.equal(before,original[name].join("\n"));
   for(const [bad,hint] of [
    [Array.from({length:33},(_,i)=>"辞書境界-"+i).join("\n"),"32語以内"],
    ["😀".repeat(201),"200文字以内"],
   ]){
    await field(name).fill(bad);
    await save.click();
    await panel.locator("#"+name+'[aria-invalid="true"]').waitFor();
    await page.locator("#validation-for-"+name).filter({hasText:hint}).waitFor();
    assert.equal(await field(name).inputValue(),bad,"[dictionary-edit-bound-retained]");
    assert.deepEqual(writes,[],"[dictionary-edit-before-request]");
   }
   await field(name).fill(values[name].join("\n"));
  }
  const cancel=panel.getByRole("link",{name:"入力を中止",exact:true});
  async function discard(accept){
   const waiting=page.waitForEvent("dialog");
   const click=cancel.click();
   const dialog=await waiting;
   assert.equal(dialog.type(),"confirm");
   if(accept)await dialog.accept();else await dialog.dismiss();
   await click;
  }
  await discard(false);
  for(const name of keys)assert.equal(await field(name).inputValue(),values[name].join("\n"));
  await discard(true);
  await panel.waitFor({state:"hidden"});
  assert.deepEqual(await state(),original,"[dictionary-edit-cancel-readback]");
  assert.deepEqual(writes,[]);
  await open();
  for(const name of keys){
   assert.equal(await field(name).inputValue(),original[name].join("\n"));
   await field(name).fill(values[name].join("\n"));
  }
  const response=page.waitForResponse(r=>r.request().method()==="PUT"&&new URL(r.url()).pathname==="/api/groups/"+original.id);
  await save.click();
  const updated=await response;
  assert.equal(updated.status(),200);
  assert.equal(writes.length,1,"[dictionary-edit-corrected-once]");
  assert.equal(writes[0].path,"/api/groups/"+original.id);
  const actual=await state();
  for(const name of keys){
   assert.deepEqual(writes[0].data[name],values[name]);
   assert.deepEqual(actual[name],values[name],"[dictionary-edit-saved-readback]");
  }
  await open();
  for(const name of keys)assert.equal(await field(name).inputValue(),values[name].join("\n"));
  await panel.getByRole("link",{name:"入力を中止",exact:true}).click();
  await panel.waitFor({state:"hidden"});
 }finally{page.off("request",observe);}
};
