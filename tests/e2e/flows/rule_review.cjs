const assert = require("node:assert/strict");

module.exports = async function ruleReview({switchActor, currentPage, go, checkpoint=async()=>{},
  ruleTitle="復旧手順の確認", query="復旧", quote="復旧には手順書を使います。",
  documentTitle, projectName}) {
  const button = name => currentPage().getByRole("button",{name,exact:true});
  await switchActor("browser-fixture");
  await go("レビュー");
  let page = currentPage();
  await page.getByText("レビュー規程を提案",{exact:true}).click();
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
