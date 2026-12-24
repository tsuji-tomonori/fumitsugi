const assert=require("node:assert/strict");

module.exports=async function linkInput(page){
 const origin=new URL(page.url()).origin;
 assert.equal(new URL(origin).hostname,"127.0.0.1");
 const source=page.locator("#body"), para=page.locator('#rich-body p[data-rich-block="p"]').first();
 const link=page.getByRole("button",{name:"リンク",exact:true});
 const initial=await source.inputValue(), initialHTML=await para.innerHTML();
 const selected=await para.evaluate(el=>{
  const walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);
  const text=walker.nextNode();return text.textContent.slice(0,2);
 });
 assert.ok(selected.length>0);
 async function choose(){
  await para.evaluate(el=>{
   el.focus();const walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT),text=walker.nextNode();
   const range=document.createRange();range.setStart(text,0);range.setEnd(text,2);
   getSelection().removeAllRanges();getSelection().addRange(range);
   el.dispatchEvent(new PointerEvent("pointerup",{bubbles:true}));
  });
  assert.equal(await page.evaluate(()=>getSelection().toString()),selected);
 }
 const writes=[];
 const observe=req=>{if(new URL(req.url()).origin===origin&&new URL(req.url()).pathname.startsWith("/api/")&&
  ["POST","PUT","PATCH","DELETE"].includes(req.method()))writes.push(req.url());};
 page.on("request",observe);
 try{
  await choose();
  page.once("dialog",dialog=>dialog.dismiss());
  await link.click();
  assert.equal(await source.inputValue(),initial,"[link-input-cancel-source]");
  assert.equal(await para.innerHTML(),initialHTML);
  await choose();
  page.once("dialog",dialog=>dialog.accept("urn:other"));
  await link.click();
  await page.locator("#rich-status").filter({hasText:"リンク先を確認してください。"}).waitFor();
  assert.equal(await source.inputValue(),initial,"[link-input-invalid-source]");
  assert.equal(await para.innerHTML(),initialHTML);
  await choose();
  const url="https://example.test/guide";
  page.once("dialog",dialog=>dialog.accept(url));
  await link.click();
  assert.ok((await source.inputValue()).includes("["+selected+"]("+url+")"),"[link-input-corrected]");
  assert.equal(await para.locator('[data-rich-link="'+url+'"]').innerText(),selected);
  await page.getByRole("button",{name:"元に戻す",exact:true}).click();
  assert.equal(await source.inputValue(),initial);
  assert.deepEqual(writes,[],"[link-input-no-writes]");
 }finally{page.off("request",observe);}
};
