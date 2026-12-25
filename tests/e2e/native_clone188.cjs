const assert=require("node:assert/strict");

// Edit one precise table ID in the body, not a modal or a Markdown text replacement.
module.exports=async function editClonedTable(page,originalID,cloneID,capture=async()=>{}){
  const button=name=>page.getByRole("button",{name,exact:true});
  const body=page.locator("#body"),book=()=>page.locator("#native-book").inputValue().then(JSON.parse);
  const originalBody=await body.inputValue(),before=await book();
  const first=before.tables.find(t=>t.id===originalID),clone=before.tables.find(t=>t.id===cloneID);
  assert.ok(first&&clone&&first.id!==clone.id);
  await button("整形編集").click();
  const cell=id=>page.locator(`#rich-body [data-inline-table="${id}"][data-inline-row="0"][data-inline-column="0"]`);
  const originalCell=await cell(originalID).getByRole("button").innerText(),cloned=cell(cloneID);
  assert.equal(await cloned.getByRole("button").innerText(),originalCell);
  await cloned.getByRole("button").click();
  assert.equal(await page.locator("#native-grid-dialog").evaluate(el=>el.open),false);
  await cloned.locator("textarea").fill("取消する複製");
  await cloned.getByRole("button",{name:"A1 セル入力を取消"}).click();
  assert.deepEqual(await book(),before);
  await cloned.getByRole("button").click();
  await cloned.locator("select").selectOption("text");
  await cloned.locator("textarea").fill("複製だけ001");
  await cloned.getByRole("button",{name:"A1 セル入力を確定"}).click();
  assert.equal(await cloned.getByRole("button").innerText(),"複製だけ001");
  assert.equal(await cell(originalID).getByRole("button").innerText(),originalCell);
  await capture(page,"clone-inline");
  await button("Markdown原文").click();
  const tools=page.locator("#native-tools");
  if(!await tools.evaluate(el=>el.open))await tools.locator("summary").click();
  const after=await book();
  assert.equal(await body.inputValue(),originalBody);
  assert.deepEqual(after.tables.find(t=>t.id===originalID),first);
  const changed=after.tables.find(t=>t.id===cloneID);
  assert.equal(changed.sheets[0].cells.find(c=>c.row==="r1"&&c.column==="c1").input.value,"複製だけ001");
  const other=table=>table.sheets[0].cells.filter(c=>!(c.row==="r1"&&c.column==="c1"));
  assert.deepEqual(other(changed),other(clone));
  return {before,after,text:originalBody};
};
