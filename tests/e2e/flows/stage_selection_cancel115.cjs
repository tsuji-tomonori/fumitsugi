const assert=require("node:assert/strict");

module.exports=async function stageSelectionCancel(page,selection,chosen,choices,getState,votePath){
  assert.equal(new URL(page.url()).hostname,"127.0.0.1");
  const before=await getState();
  assert.ok(before && typeof before==="object","実在する承認状態を比較する");
  const sends=[];
  const observe=req=>{
    if(req.method()==="POST"&&new URL(req.url()).pathname===votePath) sends.push(req.postDataJSON());
  };
  page.on("request",observe);
  try{
    await selection.selectOption(chosen);
    assert.equal(await selection.inputValue(),chosen);
    await page.reload();
    await selection.waitFor();
    assert.deepEqual(await selection.locator("option").evaluateAll(options=>options.map(o=>o.value).filter(Boolean)),choices);
    const after=await getState();
    assert.deepEqual(after,before,"[graph-stage-selection-cancelled] 段階選択を確定せず再読込しても実際の版・段階を更新しない");
    assert.deepEqual(sends,[]);
    await selection.selectOption(chosen);
  }finally{
    page.off("request",observe);
  }
};
