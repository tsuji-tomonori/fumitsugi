const assert = require("node:assert/strict");

module.exports = async function orgDangerActions(page, confirm, cancel, action="組織の削除") {
  const theme = page.getByLabel("表示モード");
  const previousMode = await theme.inputValue(), previousSize = page.viewportSize();
  const appearance = target => target.evaluate(el => {
    const css = getComputedStyle(el);
    return {color: css.color, border: css.borderColor, background: css.backgroundColor};
  });
  assert.notEqual(await confirm.evaluate(el => document.activeElement === el), true,
    action + "の確認画面を開くだけで確定にフォーカスしない");
  try {
    for (const width of [390, 1280]) {
      await page.setViewportSize({width, height:780});
      for (const mode of ["light", "dark"]) {
        const label = action + " " + width + " " + mode;
        await theme.selectOption(mode);
        await page.locator("html[data-mode=" + mode + "]").waitFor();
        await page.mouse.move(0,0);
        const destructive = await appearance(confirm), abort = await appearance(cancel);
        assert.equal(await confirm.evaluate(el => el.matches("button.danger:not(.primary):enabled")), true, label);
        assert.equal(await cancel.evaluate(el => el.matches("button:not(.primary,.danger):enabled")), true, label);
        assert.notEqual(destructive.color, abort.color, label);
        assert.equal(destructive.border, destructive.color, label);
        assert.equal(destructive.background, abort.background, label);
        await cancel.focus();
        await page.keyboard.press("Shift+Tab");
        await assertClearFocus(confirm,cancel,label+" 確定");
        await page.keyboard.press("Tab");
        await assertClearFocus(cancel,confirm,label+" 中止");
      }
    }
  } finally {
    await theme.selectOption(previousMode);
    await page.setViewportSize(previousSize);
  }
};

// UI-003: 隣の操作と重ならず、表示された焦点枠を端まで確認できる。
async function assertClearFocus(control,neighbor,label) {
  const other = await neighbor.boundingBox();
  assert.ok(other,"[org-action-neighbor] "+label);
  const observed = await control.evaluate((el,other)=>{
    const box = el.getBoundingClientRect(), css = getComputedStyle(el);
    const ring = parseFloat(css.outlineWidth)+parseFloat(css.outlineOffset);
    const gap = Math.max(box.left-other.x-other.width,other.x-box.right,
      box.top-other.y-other.height,other.y-box.bottom);
    return {ring,gap,focus:el.matches(":focus-visible") && css.outlineStyle!=="none",
      clearance:Math.min(box.left,box.top,innerWidth-box.right,innerHeight-box.bottom),
      hit:el.contains(document.elementFromPoint(box.x+box.width/2,box.y+box.height/2)),
      fits:document.documentElement.scrollWidth<=innerWidth};
  },other);
  assert.ok(observed.focus && observed.ring>0 && observed.gap>observed.ring &&
    observed.clearance>=observed.ring && observed.hit && observed.fits,
    "[org-action-clearance] "+label+" "+JSON.stringify(observed));
}
