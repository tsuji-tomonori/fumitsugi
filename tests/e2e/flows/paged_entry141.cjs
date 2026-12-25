const assert = require("node:assert/strict");

// Locate an entry by using the actual bounded page navigation, rather than bypassing the list.
module.exports = async function pagedEntry(page, entry) {
  await page.locator("article [data-section-page]").or(entry).first().waitFor();
  while (!await entry.count()) {
    const pager=page.getByRole("navigation",{name:"ページ送り",exact:true});
    const next=pager.getByRole("link",{name:"次へ",exact:true});
    assert.equal(await next.count(),1,"対象が一覧全ページに存在する");
    const current=Number(await page.locator("article [data-section-page]").getAttribute("data-section-page"));
    const href=await next.getAttribute("href");
    const res=page.waitForResponse(r=>{const url=new URL(r.url());return url.pathname==="/api/catalog"
      &&url.searchParams.has("view")&&url.searchParams.get("number")===String(current+1)});
    await next.click();assert.equal((await res).status(),200);
    await page.waitForURL(new URL(href,page.url()).href);
    await page.locator(`article [data-section-page="${current+1}"]`).waitFor();
  }
  return entry;
};
