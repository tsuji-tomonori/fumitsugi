const assert = require("node:assert/strict");

module.exports = async function graphInputBounds(page, panel, key, commitButton, groupIds) {
  assert.equal(new URL(page.url()).hostname,"127.0.0.1");
  assert.equal(new Set(groupIds).size,33);
  const rows=panel.locator("#"+key+"-graph-rows fieldset");
  const stage=rows.last();
  const fields=["id","assignee","after","when_any","unless_any"];
  const controls=Object.fromEntries(fields.map(name=>[name,stage.locator('[data-graph-field="'+name+'"]')]));
  const original=Object.fromEntries(await Promise.all(fields.map(async name=>[name,await controls[name].inputValue()])));
  const error=panel.locator("#"+key+"-graph-error");
  const writes=[];
  const observe=request=>{
    if(new URL(request.url()).origin===new URL(page.url()).origin &&
      new URL(request.url()).pathname.startsWith("/api/") &&
      ["POST","PUT","PATCH","DELETE"].includes(request.method())) writes.push(request.method()+" "+request.url());
  };
  page.on("request",observe);
  async function invalid(name, value, message, label){
    await controls[name].fill(value);
    await error.filter({hasText:message}).waitFor();
    await commitButton.press("Enter");
    await page.locator("#validation").waitFor({state:"visible"});
    assert.equal(await controls[name].inputValue(),value,label+" 入力を切り詰めない");
    assert.deepEqual(writes,[],label+" 送信しない");
  }
  try {
    await invalid("id","a".repeat(25),"24文字以内","[graph-id-bound]");
    await controls.id.fill("a".repeat(24));
    assert.equal(await error.innerText(),"","[graph-id-bound] 24文字の有効な段階ID");
    await controls.id.fill(original.id);

    await invalid("assignee","person/"+"a".repeat(194),"200文字以内","[graph-assignee-bound]");
    await controls.assignee.fill("person/"+"a".repeat(193));
    assert.equal(await error.innerText(),"","[graph-assignee-bound] 200文字の形式上限（実在確認はAPI）");
    await controls.assignee.fill(original.assignee);

    const firstId=await rows.first().locator('[data-graph-field="id"]').inputValue();
    await invalid("after",firstId+" "+firstId,"同じ先行段階","[graph-predecessor-duplicate]");
    await controls.after.fill(original.after);
    await invalid("after","unregistered-stage","存在しない先行段階","[graph-predecessor-unknown]");
    await controls.after.fill(original.after);

    // 33個の実在する合成組織IDを用い、未登録IDの拒否を上限制約の合格に置き換えない。
    await controls.when_any.fill("");
    await controls.unless_any.fill("");
    for(const name of ["when_any","unless_any"]){
      await invalid(name,groupIds.join(" "),"32個以内","[graph-condition-bound-"+name+"]");
      await controls[name].fill(groupIds.slice(0,32).join(" "));
      assert.equal(await error.innerText(),"","[graph-condition-bound-"+name+"] 実在する32ID");
      await controls[name].fill("");
    }
    await controls.when_any.fill(original.when_any);
    await controls.unless_any.fill(original.unless_any);
    assert.equal(await error.innerText(),"");
    for(const name of fields) assert.equal(await controls[name].inputValue(),original[name]);
    assert.deepEqual(writes,[],"[graph-corrected-input-still-unsaved]");
  }finally{
    page.off("request",observe);
  }
};
