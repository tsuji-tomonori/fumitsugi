const assert=require("node:assert/strict");

// The actual recovery link opens a new live editor, leaving the conflicting editor untouched.
module.exports=async function recoverConflictTab(page, context, latest, errors, capture=async()=>{}){
  const local=async()=>({title:await page.locator("#title").inputValue(),text:await page.locator("#body").inputValue(),book:await page.locator("#native-book").inputValue()});
  const prior=await local(),link=page.getByRole("link",{name:"最新版を別タブで確認（この入力を保持）"});
  assert.equal(await link.getAttribute("target"),"_blank");
  let writes=0;
  const observe=req=>{if(["POST","PUT"].includes(req.method())&&/\/personal-draft$|\/revisions$/.test(new URL(req.url()).pathname))writes++};
  context.on("request",observe);
  let opened;
  try{
    const next=context.waitForEvent("page");await link.click();opened=await next;
    opened.on("pageerror",error=>errors.push(error.message));
    await opened.getByRole("button",{name:"自分の作業を読み込む",exact:true}).waitFor({timeout:60000});
    await opened.getByRole("button",{name:"自分の作業を読み込む",exact:true}).click();
    await opened.waitForFunction(expected=>document.querySelector("#title")?.value===expected,latest.title,{timeout:60000});
    assert.equal(await opened.locator("#body").inputValue(),latest.text);
    assert.deepEqual(JSON.parse(await opened.locator("#native-book").inputValue()),latest.spreadsheet);
    assert.deepEqual(await local(),prior,"[native-conflict-tab-input-kept] 最新作業を別タブで読み込んでも旧画面の未保存入力を保持する");
    assert.equal(writes,0,"別タブの確認だけで下書きや公開版を更新しない");
    await capture(opened,"actual-tab-latest");await capture(page,"actual-tab-input-retained");
    return "personal-conflict-actual-tab-recovery";
  }finally{
    context.off("request",observe);
    if(opened)await opened.close();
  }
};
