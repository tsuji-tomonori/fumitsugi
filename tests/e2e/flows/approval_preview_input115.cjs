const assert=require("node:assert/strict");

module.exports=async function approvalPreviewInput(page,resource,getState){
 assert.equal(new URL(page.url()).hostname,"127.0.0.1");
 const input=page.locator("#approval-preview-applicant");
 const button=page.getByRole("button",{name:"保存せず承認経路を試行",exact:true});
 const result=page.locator("#approval-preview-result");
 const original=await input.inputValue(),before=await getState();
 assert.ok(before&&original);
 const attempts=[];
 const observe=req=>{
  if(new URL(req.url()).origin===new URL(page.url()).origin&&new URL(req.url()).pathname.startsWith("/api/")&&
   ["POST","PUT","PATCH","DELETE"].includes(req.method())) attempts.push([req.method(),new URL(req.url()).pathname,req.postDataJSON()]);
 };
 page.on("request",observe);
 try{
  const tooLong="😀".repeat(201);
  await input.fill(tooLong);
  await button.click();
  await page.locator("#validation-for-approval-preview-applicant").filter({hasText:"200文字以内"}).waitFor();
  assert.equal(await input.inputValue(),tooLong,"[preview-applicant-bound-retained]");
  assert.deepEqual(attempts,[],"[preview-applicant-before-request]");
  const unknown="z".repeat(200);
  await input.fill(unknown);
  const failed=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/"+resource+"/approval-preview");
  await button.click();
  const response=await failed;
  assert.equal(response.status(),422,"[preview-applicant-boundary-domain-rejected]");
  assert.equal(response.request().postDataJSON().applicant,unknown);
  assert.equal(await input.inputValue(),unknown);
  assert.equal(await result.innerText(),"");
  await input.fill(original);
  const valid=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/"+resource+"/approval-preview");
  await button.click();
  const success=await valid;
  assert.equal(success.status(),200);
  assert.equal((await success.json()).applicant,original);
  assert.deepEqual(attempts.map(row=>[row[0],row[1],row[2].applicant]),[
   ["POST","/api/"+resource+"/approval-preview",unknown],["POST","/api/"+resource+"/approval-preview",original]
  ],"[preview-applicant-correction-only]");
  assert.deepEqual(await getState(),before);
 }finally{page.off("request",observe);}
};
