const assert=require("node:assert/strict");

module.exports=async function organizationChangeRetry(page,endpoint,command,getState,phase,receipt){
 assert.equal(new URL(page.url()).hostname,"127.0.0.1");
 const confirming=phase==="confirm";
 const before=await getState();
 assert.ok(before);
 const path=endpoint+(confirming?"":"/preview");
 const button=page.getByRole("button",{name:confirming?"変更を確定":"影響範囲を確認",exact:true});
 const message=confirming?"管理変更の確定が一時的に利用できません。":"管理変更の確認が一時的に利用できません。";
 await page.route(path,route=>route.fulfill({status:503,contentType:"application/json",body:JSON.stringify({detail:message})}),{times:1});
 const result=page.waitForResponse(r=>r.url()===path&&r.request().method()==="POST");
 await button.click();
 const failure=await result;
 assert.equal(failure.status(),503);
 assert.deepEqual(failure.request().postDataJSON(),confirming?{change:command,receipt}:command);
 await page.locator("#operation-status").filter({hasText:message}).waitFor();
 assert.deepEqual(await getState(),before,"[organization-change-failure-no-state-change]");
 assert.equal(await button.isEnabled(),true);
 if(confirming){
  await page.getByText("移管先　"+command.parent,{exact:true}).waitFor();
  await page.getByText("移管の対象　"+command.target,{exact:true}).waitFor();
 }else{
  assert.equal(await page.locator("#change-target").inputValue(),command.target);
  assert.equal(await page.locator("#change-parent").inputValue(),command.parent);
  assert.equal(await page.getByRole("button",{name:"変更を確定",exact:true}).count(),0);
 }
};
