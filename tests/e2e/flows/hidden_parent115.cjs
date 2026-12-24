const assert=require("node:assert/strict");

module.exports=async function hiddenParent(page,api,child,parent){
 assert.equal(new URL(page.url()).hostname,"127.0.0.1");
 const previous=(await api("metadata")).find(item=>item.id==="部署");
 assert.ok(previous);
 try{
  await api("metadata/"+encodeURIComponent("部署"),"PUT",{label:previous.label,visibility:"所属者",expected:previous.generation});
  const visible=await api("groups","GET",undefined,200,"editor-fixture");
  assert.equal(visible.some(item=>item.id===parent.id),false,"[hidden-parent-not-in-visible-groups]");
  const owned=visible.find(item=>item.id===child.id);
  assert.ok(owned);assert.equal(owned.parent,parent.id);
  await page.reload();
  await page.locator("article .entry").filter({has:page.getByText(owned.name,{exact:true})}).getByRole("button",{name:"設定",exact:true}).click();
  const select=page.locator("#parent");
  assert.ok(await select.isDisabled());
  assert.equal(await select.inputValue(),parent.id);
  assert.equal(await select.locator("option:checked").innerText(),"現在の上位組織","[hidden-parent-name-protected]");
  const title=owned.name+"（親非表示時の編集）";
  await page.locator("#name").fill(title);
  const saved=page.waitForResponse(r=>r.request().method()==="PUT"&&new URL(r.url()).pathname==="/api/groups/"+child.id);
  await page.getByRole("button",{name:"保存",exact:true}).click();
  const response=await saved;assert.equal(response.status(),200);
  assert.equal(response.request().postDataJSON().parent,parent.id,"[hidden-parent-retains-id]");
  const read=(await api("groups","GET",undefined,200,"editor-fixture")).find(item=>item.id===child.id);
  assert.deepEqual([read.name,read.parent],[title,parent.id]);
 }finally{
  const current=(await api("metadata")).find(item=>item.id==="部署");
  if(current.generation!==previous.generation)await api("metadata/"+encodeURIComponent("部署"),"PUT",{
   label:previous.label,visibility:previous.visibility,expected:current.generation,
  });
 }
};
