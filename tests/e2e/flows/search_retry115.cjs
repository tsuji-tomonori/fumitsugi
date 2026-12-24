const assert = require("node:assert/strict");

module.exports = async function searchRetry(page, width, scope) {
  const origin = new URL(page.url()).origin;
  assert.equal(new URL(origin).hostname, "127.0.0.1");
  const query = page.locator("#search");
  const filters = page.locator(".filters");
  const button = filters.getByRole("button", {name:"検索",exact:true});
  const entries = page.getByRole("link", {name:"文書を開く",exact:true});
  const count = page.locator("article .count");
  const tag = page.locator("#metadata-filter");
  const tagValue = await tag.inputValue();
  assert.ok(tagValue);
  const priorURL = page.url();
  const priorLinks = await entries.evaluateAll(items => items.map(item => item.getAttribute("href")));
  assert.equal(priorLinks.length,10);
  await query.fill(" 工程監査 ");
  const anchor = entries.nth(7);
  await anchor.evaluate(node => node.scrollIntoView({block:"center"}));
  const priorTop = await anchor.evaluate(node => node.getBoundingClientRect().top);
  assert.ok(await page.evaluate(() => scrollY > 200));
  const method = request => request.method()==="POST" && request.url()===origin+"/api/search";
  const seen = [];
  const observe = request => {
    if (new URL(request.url()).origin===origin &&
      new URL(request.url()).pathname.startsWith("/api/") &&
      ["POST","PUT","PATCH","DELETE"].includes(request.method())) {
      seen.push(method(request) ? request.postDataJSON() : request.method()+" "+request.url());
    }
  };
  const reject = async route => {
    assert.equal(method(route.request()),true);
    await route.fulfill({status:503,contentType:"application/json",body:JSON.stringify({detail:"一覧検索が一時的に利用できません。"})});
  };
  const route = origin+"/api/search";
  page.on("request",observe);
  await page.route(route,reject);
  try {
    const failed = page.waitForResponse(response => method(response.request()));
    await button.evaluate(node => node.click());
    assert.equal((await failed).status(),503);
    await page.locator("#operation-status").filter({hasText:"一覧検索が一時的に利用できません。"}).waitFor();
    assert.equal(page.url(),priorURL,"[list-search-503-route]");
    assert.equal(await query.inputValue()," 工程監査 ","[list-search-503-input]");
    assert.ok(await filters.evaluate(node=>node.open));
    assert.equal(await tag.inputValue(),tagValue,"[list-search-503-tag]");
    assert.match(await count.innerText(),/20件\s*2 \/ 2 ページ/);
    assert.deepEqual(await entries.evaluateAll(items => items.map(item => item.getAttribute("href"))),priorLinks,
      "[list-search-503-results]");
    assert.ok(Math.abs((await anchor.evaluate(node=>node.getBoundingClientRect().top))-priorTop)<=2,
      "[list-search-503-position] "+width+"pxで検索失敗後も閲覧中の位置を保つ");
    assert.deepEqual(seen,[{query:"工程監査"}]);
  } finally {
    await page.unroute(route,reject);
  }
  try {
    const retried=page.waitForResponse(response=>method(response.request()));
    await button.evaluate(node=>node.click());
    const result=await retried;
    assert.equal(result.status(),200);
    const hits=await result.json();
    assert.equal(hits.length,20);
    await count.filter({hasText:/20件\s*1 \/ 2 ページ/}).waitFor();
    const params=new URLSearchParams(new URL(page.url()).hash.split("?")[1]);
    assert.deepEqual([params.get("q"),params.get("space"),params.get("tag"),params.get("p")],["工程監査",scope,tagValue,null]);
    assert.equal(await query.inputValue(),"工程監査");
    assert.equal(await tag.inputValue(),tagValue);
    assert.deepEqual(seen,[{query:"工程監査"},{query:"工程監査"}],"[list-search-503-retry-once]");
    await page.getByRole("navigation",{name:"ページ送り"}).getByRole("link",{name:"2",exact:true}).press("Enter");
    await page.waitForURL(priorURL);
    await count.filter({hasText:/20件\s*2 \/ 2 ページ/}).waitFor();
  } finally {
    page.off("request",observe);
  }
};
