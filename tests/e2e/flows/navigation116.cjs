const assert = require("node:assert/strict");

module.exports = async (page, capture) => {
  const menu = page.getByRole("button",{name:"メニュー",exact:true});
  const side = page.getByRole("navigation",{name:"目的別ナビ"});
  const current = side.locator('[aria-current="page"]');
  const theme = page.getByLabel("表示モード");
  const previous = await theme.inputValue();
  const viewport = page.viewportSize();
  const url = page.url();
  try {
    for (const mode of ["light","dark"]) {
      await theme.selectOption(mode);
      assert.equal(await page.locator("html").getAttribute("data-mode"),mode);
      for (const width of [320,390,768]) {
        await page.setViewportSize({width,height:844});
        const label = mode+" "+width+"px";
        await menu.press("Enter");
        assert.equal(await menu.getAttribute("aria-expanded"),"true",label);
        await page.keyboard.press("Tab");
        assert.equal(await current.innerText(),"文書",label);
        assert.ok(await current.evaluate(el=>el.matches(":focus-visible")),label);
        if (width === 390) await capture("116-nav-open-"+mode);
        if (width === 768) {
          await page.setViewportSize({width:1280,height:844});
          await page.keyboard.press("Escape");
          assert.ok(await side.isVisible() && await current.evaluate(el=>el.matches(":focus")),mode);
          await page.setViewportSize({width,height:844});
          assert.ok(await side.isVisible(),label);
        }
        await page.keyboard.press("Escape");
        assert.equal(await side.isVisible(),false,"[purpose-escape-close] "+label);
        assert.equal(await menu.getAttribute("aria-expanded"),"false",label);
        assert.ok(await menu.evaluate(el=>el.matches(":focus-visible") &&
          getComputedStyle(el).outlineStyle !== "none" && el.getBoundingClientRect().top >= 0 &&
          el.getBoundingClientRect().bottom <= innerHeight),"[purpose-escape-focus] "+label);
        assert.equal(page.url(),url,label);
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth),label);
        if (width === 390) await capture("116-nav-closed-"+mode);
      }
      await menu.press("Enter");
      assert.equal(await menu.getAttribute("aria-expanded"),"true",mode);
      await menu.press("Escape");
      assert.equal(await menu.getAttribute("aria-expanded"),"false",mode);
      assert.ok(await menu.evaluate(el=>el.matches(":focus-visible")),mode);
    }
  } finally {
    await page.setViewportSize(viewport);
    await theme.selectOption(previous);
  }
};

// UI-003: 直通リンクのない画面は、目的とその中の画面をそれぞれ一つずつ示す。
module.exports.activity = async (page,width) => {
  const menu = page.getByRole("button",{name:"メニュー",exact:true});
  const url = page.url();
  if (width === 390) await menu.press("Enter");
  for (const [name,label,href] of [
    ["目的別ナビ","組織・管理","#/organization"],
    ["目的内メニュー","閲覧状況","#/activity"],
  ]) {
    const current = page.getByRole("navigation",{name,exact:true}).locator('a[aria-current="page"]');
    assert.deepEqual(await current.allTextContents(),[label],"[activity-current] "+name+" "+width);
    assert.equal(await current.getAttribute("href"),href);
  }
  if (width === 390) {
    await menu.press("Escape");
    assert.equal(await menu.getAttribute("aria-expanded"),"false");
  }
  assert.equal(page.url(),url);
};
