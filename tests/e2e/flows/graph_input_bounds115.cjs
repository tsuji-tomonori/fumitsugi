const assert = require("node:assert/strict");

module.exports = async function graphInputBounds(page, panel, key, commitButton, groupIds, stageCount=false) {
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
  const assertNoWrites=label=>assert.deepEqual(writes,[],label+" 送信しない");
  async function assertRequired(){
    for(const name of fields){
      const required=name==="id"||name==="assignee";
      const observed=await controls[name].evaluate(el=>({required:el.required,aria:el.getAttribute("aria-required"),
        marks:[...el.labels].flatMap(label=>[...label.querySelectorAll(".required[title='必須']")]).filter(mark=>getComputedStyle(mark).visibility!=="hidden"&&getComputedStyle(mark).display!=="none").length}));
      assert.deepEqual(observed,{required,aria:String(required),marks:required?1:0},"[graph-required-markers] "+name);
    }
  }
  async function invalid(name, value, message, label){
    await controls[name].fill(value);
    await error.filter({hasText:message}).waitFor();
    await commitButton.press("Enter");
    const summary=page.locator("#validation");
    await summary.waitFor({state:"visible"});
    const id=await controls[name].getAttribute("id");
    assert.equal(await controls[name].evaluate(el=>el===document.activeElement),true,"[graph-invalid-field-focus] "+label);
    assert.equal(await controls[name].getAttribute("aria-invalid"),"true");
    assert.equal(await summary.locator('button[data-field="'+id+'"]').count(),1);
    assert.equal(await controls[name].inputValue(),value,label+" 入力を切り詰めない");
    assertNoWrites(label);
  }
  try {
    await assertRequired();
    // 必須印の欠落を実DOMで混ぜて、同じ照合が失敗することを確認してから戻す。
    const label=panel.locator('label[for="'+await controls.id.getAttribute("id")+'"]');
    const mark=label.locator(".required");
    await mark.evaluate(node=>node.classList.remove("required"));
    try { await assert.rejects(assertRequired,/graph-required-markers/,"[graph-marker-negative-control]"); }
    finally { await label.locator('[title="必須"]').evaluate(node=>node.classList.add("required")); }
    await assertRequired();
    // 観測器へ不要な同一origin書込を注入すると拒否し、実通信は発生させない。
    observe({url:()=>new URL("/api/approval-policy",page.url()).href,method:()=>"PUT"});
    assert.throws(()=>assertNoWrites("[graph-write-negative-control]"),/graph-write-negative-control/);
    writes.pop();
    assertNoWrites("[graph-write-negative-control]");
    await invalid("id","","24文字以内","[graph-id-required]");
    await controls.id.fill(original.id);
    await invalid("assignee","","不明な承認担当","[graph-assignee-required]");
    await controls.assignee.fill(original.assignee);
    await invalid("id","a".repeat(25),"24文字以内","[graph-id-bound]");
    await controls.id.fill("a".repeat(24));
    assert.equal(await error.innerText(),"","[graph-id-bound] 24文字の有効な段階ID");
    await controls.id.fill(original.id);

    await invalid("assignee","person/"+"a".repeat(194),"200文字以内","[graph-assignee-bound]");
    await controls.assignee.fill("person/"+"a".repeat(193));
    assert.equal(await error.innerText(),"","[graph-assignee-bound] 200文字の形式上限（実在確認はAPI）");
    await controls.assignee.fill(original.assignee);

    const firstId=await rows.first().locator('[data-graph-field="id"]').inputValue();
    await invalid("id",firstId,"段階IDが重複","[graph-id-duplicate]");
    await controls.id.fill(original.id);
    await invalid("after",firstId+" "+firstId,"同じ先行段階","[graph-predecessor-duplicate]");
    await controls.after.fill(original.after);
    await invalid("after","unregistered-stage","存在しない先行段階","[graph-predecessor-unknown]");
    await controls.after.fill(original.after);
    await invalid("after",original.id,"循環","[graph-self-cycle]");
    await controls.after.fill(original.after);
    await controls.assignee.fill("");
    const mode=panel.locator("#"+key+"-mode");
    await mode.selectOption("serial");
    assert.equal(await controls.assignee.isDisabled(),true,"[graph-hidden-mode-input]");
    assert.equal(await error.innerText(),"");
    assertNoWrites("[graph-hidden-mode-input]");
    await mode.selectOption("graph");
    assert.equal(await controls.assignee.isDisabled(),false);
    assert.equal(await controls.assignee.inputValue(),"","[graph-hidden-mode-input] 非破壊の方式変更");
    await controls.assignee.fill(original.assignee);
    await assertRequired();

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
    if(stageCount){
      const before=await rows.count();
      const add=panel.locator("#"+key+"-add-stage");
      for(let n=before;n<32;n++){
        await add.press("Enter");
        assert.equal(await rows.count(),n+1);
      }
      assert.equal(await error.innerText(),"");
      await add.press("Enter");
      assert.equal(await rows.count(),32,"[graph-stage-count-bound] 33段階目は追加しない");
      assert.equal(await error.innerText(),"32段階以内にしてください。");
      assert.deepEqual(writes,[],"[graph-stage-count-no-write]");
      for(let n=32;n>before;n--){
        await rows.last().getByRole("button",{name:"この段階を削除"}).press("Enter");
      }
      assert.equal(await error.innerText(),"");
      assert.equal(await rows.count(),before);
      for(const name of fields) assert.equal(await controls[name].inputValue(),original[name]);
      assert.deepEqual(writes,[],"[graph-stage-count-restored]");
    }
  }finally{
    page.off("request",observe);
  }
};

// UIは実保存済み経路を無効化時にも保持する。バックエンドの機能停止・書込拒否は
// test_joint_graph_native_off_transition が実APIで検査する。
module.exports.readOnly = async function readOnly(panel,key,stored) {
  const hidden=panel.locator("#"+key);
  assert.equal(await hidden.isDisabled(),true);
  assert.equal(await hidden.isHidden(),true);
  assert.equal(await hidden.inputValue(),stored.join("\n"),"[graph-disabled-retains-stored]");
  assert.equal(await panel.locator("#"+key+"-mode").count(),0);
  assert.equal(await panel.locator("#"+key+"-add-stage").count(),0);
  for(const token of stored){
    const id=JSON.parse(token.slice("stage:".length)).id;
    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();
  }
};
