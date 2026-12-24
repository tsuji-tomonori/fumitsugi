const assert = require("node:assert/strict");

module.exports = async function ruleReview({switchActor, currentPage, go, checkpoint=async()=>{}, capture=async()=>{},
  ruleTitle="復旧手順の確認", query="復旧", quote="復旧には手順書を使います。",
  documentTitle, projectName,checkThreeValues=false}) {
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
    await capture("100-rule-discard",page.getByText("入力内容を保持しました。編集を続けられます。",{exact:true}));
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
    const longCheck="観".repeat(201);
    await checksInput.fill(longCheck);
    await button("承認を依頼").press("Enter");
    await validation.getByText("1行を200文字以内にしてください。",{exact:true}).waitFor();
    assert.equal(await checksInput.inputValue(),longCheck);
    assert.equal(await titleInput.inputValue(),ruleTitle);
    assert.ok(await checksInput.evaluate(el=>el===document.activeElement));
    assert.deepEqual(writes,[],"[rule-item-length-no-mutation]");
    const duplicate="復旧\n　復旧　";
    await checksInput.fill(duplicate);
    await button("承認を依頼").press("Enter");
    await validation.getByText("同じ項目を一度ずつ指定してください。",{exact:true}).waitFor();
    assert.equal(await checksInput.inputValue(),duplicate);
    assert.equal(await titleInput.inputValue(),ruleTitle);
    assert.equal(await projectInput.inputValue(),initialProject);
    assert.ok(await checksInput.evaluate(el=>el===document.activeElement));
    assert.deepEqual(writes,[],"[rule-duplicate-no-mutation]");
    await capture("115-rule-checks-duplicate",checksInput);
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
  const quotation = page.locator("#quote-0");
  const truth = page.locator("#truth-0");
  await source.waitFor();
  const writesForFact = [];
  const observeFact = req => {
    if (req.method()==="POST" && /^\/api\/rules\/[^/]+\/reviews$/.test(new URL(req.url()).pathname))
      writesForFact.push(req.postDataJSON());
  };
  page.on("request",observeFact);
  const requiredFact = async expected => {
    for (const control of [source,quotation]) {
      assert.equal(await control.evaluate(el=>el.required && !!el.labels[0].querySelector(".required")),expected,
        "[fact-conditional-required]");
    }
  };
  await requiredFact(false);
  await truth.selectOption("yes");
  await requiredFact(true);
  await button("判定を確定").click();
  await page.locator("#validation-for-source-0").waitFor();
  await page.locator("#validation-for-quote-0").waitFor();
  assert.ok(await source.evaluate(el=>el===document.activeElement));
  assert.deepEqual(writesForFact,[],"[fact-required-before-request]");
  await capture("115-review-required",source);
  await truth.selectOption("?");
  await requiredFact(false);
  assert.equal(await page.locator("#validation").isVisible(),false);
  assert.equal(await quotation.getAttribute("aria-invalid"),null);
  assert.equal(await quotation.getAttribute("data-max-characters"),null);
  if (documentTitle) {
    const option = source.getByRole("option").filter({hasText:documentTitle+" · 第"});
    await option.waitFor({state:"attached"});
    await source.selectOption(await option.getAttribute("value"));
  } else {
    await source.selectOption("0");
  }
  const chosen=await source.inputValue();
  const tooLong="字".repeat(1501);
  await quotation.fill(tooLong);
  await truth.selectOption("no");
  await requiredFact(true);
  assert.equal(await quotation.getAttribute("data-max-characters"),"1500");
  assert.equal(await quotation.getAttribute("maxlength"),null);
  await button("判定を確定").click();
  await page.locator("#validation-for-quote-0").getByText("1500文字以内で入力してください。",{exact:true}).waitFor();
  assert.equal(await quotation.inputValue(),tooLong);
  assert.equal(await source.inputValue(),chosen);
  assert.equal(await truth.inputValue(),"no");
  assert.ok(await quotation.evaluate(el=>el===document.activeElement));
  assert.deepEqual(writesForFact,[],"[fact-over-limit-before-request]");
  await capture("115-review-quote-invalid",quotation);
  await truth.selectOption("?");
  assert.equal(await quotation.inputValue(),tooLong);
  assert.equal(await page.locator("#validation").isVisible(),false);
  const wrongQuote = "合成文書に存在しない引用（修正確認）";
  await quotation.fill(wrongQuote);
  await truth.selectOption("yes");
  const rejectFact=page.waitForResponse(res=>res.request().method()==="POST"&&
    /^\/api\/rules\/[^/]+\/reviews$/.test(new URL(res.url()).pathname));
  await button("判定を確定").click();
  assert.equal((await rejectFact).status(),422,"[fact-backend-rejected]");
  await page.getByRole("alert").filter({hasText:"引用が指定の節と一致しません。"}).waitFor();
  assert.deepEqual([await source.inputValue(),await quotation.inputValue(),await truth.inputValue()],
    [chosen,wrongQuote,"yes"],"[fact-backend-input-retained]");
  assert.equal(writesForFact.length,1);
  assert.equal(await page.getByText(/^レビューID　/).count(),0);
  await requiredFact(true);
  await capture("115-review-rejected",quotation);
  await quotation.fill(quote);
  const result = page.getByRole("heading",{name:"OK",exact:true});
  const persisted=page.waitForResponse(res=>res.request().method()==="POST" &&
    /^\/api\/rules\/[^/]+\/reviews$/.test(new URL(res.url()).pathname));
  await button("判定を確定").click();
  assert.ok((await persisted).ok());
  await result.waitFor();
  assert.equal(writesForFact.length,2,"[fact-corrected-write-once]");
  assert.equal(writesForFact[0].facts[0].quote,wrongQuote);
  assert.equal(writesForFact[1].facts.length,1);
  assert.equal(writesForFact[1].facts[0].holds,true);
  assert.equal(writesForFact[1].facts[0].quote,quote);
  assert.equal(writesForFact[1].facts[0].check,query);
  assert.ok(writesForFact[1].facts[0].document && writesForFact[1].facts[0].revision);
  assert.ok(writesForFact[1].facts[0].section>=1);
  page.off("request",observeFact);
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
  const replayField=page.locator("#review-id");
  const replayRequests=[];
  const observeReplay=req=>{
    if(req.method()==="GET"&&new URL(req.url()).pathname.startsWith("/api/reviews/"))replayRequests.push(new URL(req.url()).pathname);
  };
  page.on("request",observeReplay);
  await button("再現する").click();
  await page.locator("#validation-for-review-id").waitFor();
  assert.equal(await replayField.evaluate(el=>el===document.activeElement),true);
  assert.deepEqual(replayRequests,[],"[replay-empty-no-request]");
  const unknown="0".repeat(32);
  assert.notEqual(id,unknown);
  await replayField.fill(unknown);
  const rejectedReplay=page.waitForResponse(resp=>resp.request().method()==="GET"&&
    new URL(resp.url()).pathname==="/api/reviews/"+unknown);
  await button("再現する").click();
  assert.equal((await rejectedReplay).status(),404,"[replay-backend-rejected]");
  await page.getByRole("alert").waitFor();
  assert.equal(await replayField.inputValue(),unknown,"[replay-backend-input-retained]");
  assert.ok(await replayField.isVisible());
  assert.equal(await result.count(),0);
  await capture("115-replay-rejected",replayField);
  await replayField.fill(id);
  const correctedReplay=page.waitForResponse(resp=>resp.request().method()==="GET"&&
    new URL(resp.url()).pathname==="/api/reviews/"+id);
  await button("再現する").click();
  assert.equal((await correctedReplay).status(),200);
  assert.deepEqual(replayRequests,["/api/reviews/"+unknown,"/api/reviews/"+id],"[replay-corrected-once]");
  page.off("request",observeReplay);
  await result.waitFor();
  await proof.waitFor();
  assert.equal((await identity.textContent()).trim().split("　")[1],id);
  assert.equal(await proof.innerText(),initialProof);
  await checkpoint("replayed",page);
  const verifiedVerdict=await result.innerText();
  if(checkThreeValues){
    await capture("100-replayed-grounding",proof);
    // A fresh evaluation, not a client-side substitution: persist both other verdicts.
    for(const [holds,expected] of [["no","NG"],["?","根拠不足"]]){
      await go("文書"); await go("レビュー");
      await review.click();
      await truth.waitFor();
      await truth.selectOption(holds);
      if(holds==="no"){
        await source.selectOption(chosen); await quotation.fill(quote);
      }
      const saved=page.waitForResponse(res=>res.request().method()==="POST"&&
        /^\/api\/rules\/[^/]+\/reviews$/.test(new URL(res.url()).pathname));
      await button("判定を確定").click();
      const response=await saved;
      assert.ok(response.ok());
      const persisted=await response.json();
      assert.equal(persisted.verdict,expected);
      const outcome=page.getByRole("heading",{name:expected,exact:true});
      await outcome.waitFor();
      if(holds==="no"){
        assert.equal(response.request().postDataJSON().facts[0].holds,false);
        await page.locator("article .quote").filter({hasText:quote}).waitFor();
      }else{
        assert.deepEqual(response.request().postDataJSON().facts,[]);
        await page.getByText("確認済みの根拠がありません。",{exact:true}).waitFor();
        await capture("100-three-valued",outcome);
      }
    }
  }
  return {verdict:verifiedVerdict,proof:initialProof};
};
