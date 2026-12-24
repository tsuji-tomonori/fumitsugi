const assert=require("node:assert/strict");
const {submitPublication}=require("./publication145.cjs");

module.exports=async function publicationRetry(page,doc,getState){
 const origin=new URL(page.url()).origin;
 assert.equal(new URL(origin).hostname,"127.0.0.1");
 const form=async()=>({
  title:await page.locator("#title").inputValue(),
  body:await page.locator("#body").inputValue(),
  reason:await page.locator("#revision-reason").inputValue(),
  files:await page.locator("#files").evaluate(input=>Array.from(input.files,item=>[item.name,item.size])),
  cover:await page.locator("#cover-attachment").inputValue(),
  metadata:await page.locator("#doc-metadata option:checked").evaluateAll(items=>items.map(item=>item.value)),
 });
 const input=await form(),before=await getState();
 const path=origin+"/api/documents/"+doc+"/revisions";
 await page.route(path,route=>route.fulfill({status:503,contentType:"application/json",body:JSON.stringify({detail:"公開が一時的に利用できません。"})}),{times:1});
 const failed=page.waitForResponse(response=>response.url()===path&&response.request().method()==="POST");
 await submitPublication(page);
 const response=await failed;assert.equal(response.status(),503);
 await page.locator("#operation-status").filter({hasText:"公開が一時的に利用できません。"}).waitFor();
 assert.deepEqual(await form(),input,"[publication-503-all-input-retained]");
 assert.deepEqual(await getState(),before,"[publication-503-no-business-change]");
 assert.equal(await page.getByRole("dialog",{name:"公開内容を確認"}).isVisible(),false);
 return response.request().postDataJSON();
};
