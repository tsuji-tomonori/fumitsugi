const assert = require("node:assert/strict");

module.exports = async function ruleReview({switchActor, currentPage, go, checkpoint=async()=>{},
  ruleTitle="復旧手順の確認", query="復旧", quote="復旧には手順書を使います。",
  documentTitle, projectName}) {
  const button = name => currentPage().getByRole("button",{name,exact:true});
  await switchActor("browser-fixture");
  await go("レビュー");
  let page = currentPage();
  // UI-001：未入力の提案の中止時は修正案内を片づけ、送信せずに提案の見出しに戻る。
  const summary = page.getByText("レビュー規程を提案",{exact:true});
  const form = summary.locator("..");
  const validation = page.locator("#validation");
  const writes = [];
  const observe = req => {
    const path = new URL(req.url()).pathname;
    if (path.startsWith("/api/") && !["GET","HEAD","OPTIONS"].includes(req.method())) {
      writes.push([req.method(),path]);
    }
  };
  page.on("request",observe);
  try {
    await summary.click();
    for (const id of ["rule-title","rule-project","checks"]) {
      assert.ok(await form.locator("#"+id).evaluate(el=>el.required &&
        el.labels[0].querySelector(".required")?.textContent.trim()==="*"),"[rule-required] "+id);
    }
    await button("承認を依頼").press("Enter");
    await validation.locator("button[data-field=checks]").press("Enter");
    assert.ok(await page.locator("#checks").evaluate(el=>el===document.activeElement));
    assert.equal(await form.locator('[aria-invalid="true"]').count(),2);
    await form.getByRole("link",{name:"入力を中止",exact:true}).press("Enter");
    assert.ok(await summary.evaluate(el=>!el.parentElement.open && el===document.activeElement),
      "[rule-empty-cancel]");
    assert.equal(await validation.isVisible(),false);
    assert.equal(await form.locator('[aria-invalid],[aria-describedby]').count(),0);
    await summary.press("Enter");
    const titleInput=form.locator("#rule-title");
    const projectInput=form.locator("#rule-project");
    const checksInput=form.locator("#checks");
    const editedTitle="保存せず中止する規程";
    const editedChecks="作業の記録を確認";
    await titleInput.fill(editedTitle);
    const projectOptions=await projectInput.locator("option").evaluateAll(nodes=>nodes.map(n=>n.value));
    const initialProject=await projectInput.inputValue();
    const editedProject=projectOptions.find(id=>id && id!==initialProject) || initialProject;
    assert.ok(editedProject);
    await projectInput.selectOption(editedProject);
    await checksInput.fill(editedChecks);
    const cancel=form.getByRole("link",{name:"入力を中止",exact:true});
    const decision=async discard=>{
      const handle=page.waitForEvent("dialog").then(async dialog=>{
        assert.equal(dialog.type(),"confirm");
        assert.equal(dialog.message(),"保存していない入力を破棄して移動しますか？");
        if(discard) await dialog.accept();
        else await dialog.dismiss();
      });
      await Promise.all([handle,cancel.press("Enter")]);
    };
    await decision(false);
    await page.getByText("入力内容を保持しました。編集を続けられます。",{exact:true}).waitFor();
    assert.deepEqual([await titleInput.inputValue(),await projectInput.inputValue(),await checksInput.inputValue()],
      [editedTitle,editedProject,editedChecks],"[rule-cancel-keeps-input]");
    assert.deepEqual(writes,[],"[rule-cancel-no-mutation]");
    const returned=page.waitForResponse(res=>new URL(res.url()).pathname==="/api/me" && res.ok());
    await decision(true);
    await returned;
    await summary.waitFor();
    await titleInput.waitFor({state:"hidden"});
    await summary.click();
    assert.deepEqual([await titleInput.inputValue(),await projectInput.inputValue(),await checksInput.inputValue()],
      ["",initialProject,""],"[rule-discard-clears-only-draft]");
    assert.equal(await page.getByText(editedTitle,{exact:true}).count(),0);
    assert.deepEqual(writes,[],"[rule-no-mutation]");
    await titleInput.fill(ruleTitle);
    const lines=Array.from({length:25},(_,index)=>"観点 "+(index+1)).join("\n");
    await checksInput.fill(lines);
    await button("承認を依頼").press("Enter");
    await validation.getByText("24件以内にしてください（1行に1件）。",{exact:true}).waitFor();
    assert.ok(await checksInput.evaluate(el=>el===document.activeElement),"[rule-limit-focus]");
    assert.equal(await titleInput.inputValue(),ruleTitle);
    assert.equal(await checksInput.inputValue(),lines);
    assert.equal(await projectInput.inputValue(),initialProject);
    assert.deepEqual(writes,[],"[rule-limit-no-mutation]");
  } finally {
    page.off("request",observe);
  }
  await page.locator("#rule-title").fill(ruleTitle);
  if (projectName) await page.locator("#rule-project").selectOption({label:projectName});
  await page.locator("#checks").fill(query);
  await button("承認を依頼").click();
  const row = () => currentPage().locator("article .entry").filter({
    has:currentPage().getByText(ruleTitle,{exact:true}),
  });
  await row().waitFor();
  assert.equal(await row().getByRole("button",{name:"規程を承認",exact:true}).count(),0);
  await checkpoint("proposed",page);
  await switchActor("review-fixture");
  await go("レビュー");
  page = currentPage();
  await row().getByRole("button",{name:"規程を承認",exact:true}).click();
  const review = row().getByRole("button",{name:"観点を確認",exact:true});
  await review.waitFor();
  await checkpoint("approved",page);
  await review.click();
  const source = page.locator("#source-0");
  if (documentTitle) {
    const option = source.getByRole("option").filter({hasText:documentTitle+" · 第"});
    await option.waitFor({state:"attached"});
    await source.selectOption(await option.getAttribute("value"));
  } else {
    await source.selectOption("0");
  }
  await page.locator("#quote-0").fill(quote);
  await page.locator("#truth-0").selectOption("yes");
  const result = page.getByRole("heading",{name:"OK",exact:true});
  await button("判定を確定").click();
  await result.waitFor();
  const identity = page.getByText(/^レビューID　/);
  const id = (await identity.textContent()).trim().split("　")[1];
  assert.ok(id);
  const proof = page.locator("article .quote").filter({hasText:quote});
  await proof.waitFor();
  const initialProof = await proof.innerText();
  await checkpoint("evaluated",page);
  await go("文書");
  await go("レビュー");
  await result.waitFor({state:"hidden"});
  await page.getByText("過去の判定を再現",{exact:true}).click();
  await page.locator("#review-id").fill(id);
  await button("再現する").click();
  await result.waitFor();
  await proof.waitFor();
  assert.equal((await identity.textContent()).trim().split("　")[1],id);
  assert.equal(await proof.innerText(),initialProof);
  await checkpoint("replayed",page);
  return {verdict:await result.innerText(),proof:initialProof};
};
