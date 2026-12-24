const assert=require("node:assert/strict");

module.exports=async function returnCancel(page,reason,getState,votePath){
 assert.equal(new URL(page.url()).hostname,"127.0.0.1");
 const url=page.url(), before=await getState();
 const sends=[];
 const observe=req=>{if(req.method()==="POST"&&new URL(req.url()).pathname===votePath)sends.push(req.postDataJSON());};
 page.on("request",observe);
 const confirm=dialog=>dialog.accept();
 try{
  await reason.fill("送信せず破棄する差戻し理由");
  assert.equal(await reason.inputValue(),"送信せず破棄する差戻し理由");
  page.on("dialog",confirm);
  try{await page.reload();}finally{page.off("dialog",confirm);}
  await reason.waitFor();
  assert.equal(page.url(),url);
  assert.equal(await reason.inputValue(),"","[return-reason-cancelled] 未確定の理由のみ破棄");
  assert.deepEqual(await getState(),before,"[return-cancel-preserves-request] 旧公開版・申請版・段階を保持");
  assert.deepEqual(sends,[],"[return-cancel-no-request]");
 }finally{page.off("request",observe);}
};
