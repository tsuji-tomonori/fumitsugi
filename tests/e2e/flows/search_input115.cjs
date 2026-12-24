const assert = require("node:assert/strict");

module.exports = async (page, capture = async () => {}) => {
  const origin = new URL(page.url()).origin;
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const search = page.locator("#search");
  const header = page.locator("#screen-search");
  const tag = page.locator("#metadata-filter");
  const submit = page.locator(".filters").getByRole("button",{name:"検索",exact:true});
  const prior = page.url();
  const tagValue = await tag.inputValue();
  assert.ok(tagValue && await search.inputValue()==="");
  const language = "字".repeat(201);
  const writes = [];
  const isSearch = request => request.method()==="POST" && request.url()===origin+"/api/search";
  const observe = request => {
    if (new URL(request.url()).origin===origin && new URL(request.url()).pathname.startsWith("/api/") &&
      ["POST","PUT","PATCH","DELETE"].includes(request.method())) {
      writes.push(isSearch(request) ? request.postDataJSON() : request.method()+" "+new URL(request.url()).pathname);
    }
  };
  const responseFor = () => page.waitForResponse(response=>isSearch(response.request()));
  page.on("request",observe);
  try {
    for (const control of [search,header]) {
      assert.equal(await control.getAttribute("data-max-characters"),"200");
      assert.equal(await control.getAttribute("maxlength"),null,"検索欄を切り詰めない");
      assert.equal(await control.evaluate(node=>node.required),false,"空欄では検索APIを送らない");
    }
    assert.equal(await page.locator('label[for="search"] .required').count(),0);
    await search.fill(language);
    await submit.click();
    await page.locator("#validation-for-search").getByText("200文字以内で入力してください。",{exact:true}).waitFor();
    assert.equal(await search.inputValue(),language);
    assert.equal(await search.getAttribute("aria-invalid"),"true");
    assert.equal(await search.getAttribute("aria-describedby"),"validation-for-search");
    assert.equal(await search.evaluate(node=>document.activeElement===node),true);
    assert.equal(await tag.inputValue(),tagValue);
    assert.equal(page.url(),prior);
    assert.deepEqual(writes,[],"[list-search-before-request]");
    await capture("115-list-search-invalid",search);

    await search.fill(" 復旧 ");
    assert.equal(await search.getAttribute("aria-invalid"),null);
    const [corrected] = await Promise.all([responseFor(),submit.click()]);
    assert.equal(corrected.status(),200);
    assert.deepEqual(corrected.request().postDataJSON(),{query:"復旧"});
    assert.ok((await corrected.json()).length>0);
    await page.getByRole("link",{name:"文書を開く",exact:true}).first().waitFor();
    assert.equal(await tag.inputValue(),tagValue);
    assert.equal(await search.inputValue(),"復旧");
    assert.deepEqual(writes,[{query:"復旧"}],"[list-search-corrected-once]");
    await search.fill("  ");
    await submit.click();
    await page.waitForURL(prior);
    await page.locator("article .entry").first().waitFor();
    assert.equal(await search.inputValue(),"");
    assert.equal(await tag.inputValue(),tagValue);
    assert.deepEqual(writes,[{query:"復旧"}],"[list-search-empty-no-request]");

    await header.fill(language);
    await page.locator("#search-status").getByText("200文字以内で入力してください。",{exact:true}).waitFor();
    assert.equal(await header.inputValue(),language);
    assert.equal(await header.getAttribute("aria-invalid"),"true");
    assert.equal(await header.getAttribute("aria-describedby"),"search-status");
    assert.equal(await page.getByRole("option").filter({hasText:"画面　"}).count(),0);
    await header.press("Enter");
    assert.equal(page.url(),prior);
    assert.deepEqual(writes,[{query:"復旧"}],"[header-search-before-request]");
    await capture("115-header-search-invalid",header);

    // casefoldは候補照合だけに用いる。200文字の原文はAPI上限を満たしている。
    const boundary = "ß".repeat(200);
    const [validBoundary] = await Promise.all([responseFor(),header.fill(boundary)]);
    assert.equal(validBoundary.status(),200);
    assert.deepEqual(validBoundary.request().postDataJSON(),{query:boundary});
    await page.waitForFunction(()=>!document.querySelector("#search-status").textContent.includes("検索中"));
    assert.equal(await header.getAttribute("aria-invalid"),null);
    assert.equal(await header.inputValue(),boundary);
    const [valid] = await Promise.all([responseFor(),header.fill("復旧")]);
    assert.equal(valid.status(),200);
    await page.getByRole("option").filter({hasText:"文書　"}).first().waitFor();
    assert.equal(page.url(),prior);
    assert.deepEqual(writes,[{query:"復旧"},{query:boundary},{query:"復旧"}],"[header-search-corrected-once]");
    await header.fill("");
    assert.equal(await header.getAttribute("aria-expanded"),"false");
    assert.equal(await header.getAttribute("aria-invalid"),null);
    assert.deepEqual(writes,[{query:"復旧"},{query:boundary},{query:"復旧"}],"[header-search-empty-no-request]");
  } finally {
    page.off("request",observe);
  }
};
