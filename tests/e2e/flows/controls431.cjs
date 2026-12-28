const assert = require("node:assert/strict");

module.exports = async function controls(page) {
  const before = page.viewportSize();
  const permitted = await page.locator("#purpose a").evaluateAll(links => links.map(a => a.hash));
  assert.ok(permitted.length > 0 && !permitted.includes("#/settings"));
  const colors = new Set();
  for (const width of [390,1280]) {
    await page.setViewportSize({width,height:844});
    for (const colorScheme of ["light","dark"]) {
      await page.emulateMedia({colorScheme});
      const signout = page.getByRole("button",{name:"ログアウト",exact:true});
      assert.equal(await signout.getAttribute("data-intent"),"execute");
      const menu = page.locator("#nav-toggle");
      assert.equal(await menu.isVisible(),width===390);
      if (width===390) {
        await menu.focus();
        await page.keyboard.press("Enter");
        await page.locator("#purpose.open").waitFor();
        assert.equal(await menu.getAttribute("aria-expanded"),"true");
      }
      const links = page.locator("#purpose a");
      assert.deepEqual(await links.evaluateAll(items=>items.map(item=>item.hash)),permitted);
      assert.ok(await links.evaluateAll(items=>items.every(item=>item.dataset.intent==="view" &&
        item.innerText.trim() && item.getBoundingClientRect().height>=44)));
      await links.first().focus();
      await page.keyboard.press("Tab");
      const focused=await page.evaluate(()=>{
        const target=document.activeElement,style=getComputedStyle(target);
        return [target.closest("#purpose")?.id,target.matches(":focus-visible"),
          style.outlineStyle,style.outlineColor];
      });
      assert.deepEqual(focused.slice(0,3),["purpose",true,"solid"]);
      colors.add(focused[3]);
      const image=await page.screenshot();
      assert.equal(image.readUInt32BE(16),width);
      assert.equal(image.readUInt32BE(20),844);
      if (width===390) {
        await page.keyboard.press("Escape");
        assert.equal(await menu.getAttribute("aria-expanded"),"false");
        assert.ok(await menu.evaluate(node=>document.activeElement===node));
        assert.equal(await links.first().isVisible(),false);
      }
      assert.ok(await page.locator("button:visible").evaluateAll(items=>items.every(item=>
        item.type==="button" && (item.innerText.trim() || item.getAttribute("aria-label")?.trim()) &&
        ["view","execute","danger"].includes(item.dataset.intent))));
    }
  }
  assert.equal(colors.size,2);
  await page.emulateMedia({colorScheme:"light"});
  await page.setViewportSize(before);
};
