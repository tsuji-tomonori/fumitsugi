const assert=require("node:assert/strict");
const {submitPublication}=require("./publication145.cjs");

module.exports=async function metadataPublication(page,api,project,tags){
 const origin=new URL(page.url()).origin;
 assert.equal(new URL(origin).hostname,"127.0.0.1");
 assert.equal(new Set(tags).size,33);
 const previous=await api("approval-policy");
 try{
  if(previous.steps.length)await api("approval-policy","PUT",{expected:previous.generation,steps:[],access_steps:previous.access_steps,auto_values:previous.auto_values});
  const created=await api("documents","POST",{project,steps:[],viewers:[]},201);
  const loaded=page.waitForResponse(r=>r.request().method()==="GET"&&new URL(r.url()).pathname==="/api/documents/"+created.id+"/personal-draft");
  await page.goto(origin+"/#/workspace/"+created.id);
  assert.equal((await loaded).status(),200);
  await page.waitForFunction(()=>document.getElementById("title")?.value==="");
  const title=page.locator("#title"),body=page.locator("#body"),metadata=page.locator("#doc-metadata");
  await title.fill("属性32件の公開境界");
  await body.fill("## 属性\n公開版の属性を確認します。");
  const attempts=[];
  const observe=req=>{
   if(new URL(req.url()).origin===origin&&new URL(req.url()).pathname.startsWith("/api/")&&
      ["POST","PUT","PATCH","DELETE"].includes(req.method()))attempts.push([req.method(),new URL(req.url()).pathname,req.postDataJSON()]);
  };
  page.on("request",observe);
  try{
   await metadata.selectOption(tags);
   assert.equal(await title.inputValue(),"属性32件の公開境界");
   assert.equal(await body.inputValue(),"## 属性\n公開版の属性を確認します。");
   assert.equal(await metadata.evaluate(node=>node.selectedOptions.length),33);
   await page.getByRole("button",{name:"公開へ",exact:true}).click();
   await page.locator("#validation").getByText("32件以内で選択してください。",{exact:true}).waitFor({timeout:5000}).catch(async cause=>{
     throw new Error(JSON.stringify({summary:await page.locator("#validation").innerText(),selected:await metadata.evaluate(node=>node.selectedOptions.length),limit:await metadata.getAttribute("data-max-selected"),open:await page.getByRole("dialog",{name:"公開内容を確認"}).isVisible()}),{cause});
   });
   assert.deepEqual(await metadata.locator("option:checked").evaluateAll(list=>list.map(o=>o.value).sort()),[...tags].sort());
   assert.deepEqual(attempts,[],"[metadata-publication-before-request]");
   const expected=tags.slice(0,32);
   await metadata.selectOption(expected);
   const saved=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/documents/"+created.id+"/revisions");
   await submitPublication(page);
   const response=await saved;assert.equal(response.status(),201);
   const revision=await response.json();
   assert.deepEqual([...attempts[0][2].metadata].sort(),[...expected].sort());
   assert.equal(attempts.length,1,"[metadata-publication-exactly-once]");
   const read=await api("documents/"+created.id);
   assert.equal(read.id,revision.published);
   assert.deepEqual(Object.keys(read.metadata).sort(),[...expected].sort(),"[metadata-publication-readback]");
  }finally{page.off("request",observe);}
 }finally{
  const current=await api("approval-policy");
  if(current.generation!==previous.generation){
   const {id,generation,...values}=previous;
   await api("approval-policy","PUT",{...values,expected:current.generation});
  }
 }
};
