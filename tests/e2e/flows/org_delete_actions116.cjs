const assert = require("node:assert/strict");

module.exports = async function orgDangerActions(page, confirm, cancel, action="組織の削除") {
  const theme = page.getByLabel("表示モード");
  const previousMode = await theme.inputValue(), previousSize = page.viewportSize();
  const appearance = target => target.evaluate(el => {
    const css = getComputedStyle(el);
    return {color: css.color, border: css.borderColor};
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
        const destructive = await appearance(confirm), abort = await appearance(cancel);
        assert.equal(await confirm.evaluate(el => el.matches("button.danger:not(.primary):enabled")), true, label);
        assert.equal(await cancel.evaluate(el => el.matches("button:not(.primary,.danger):enabled")), true, label);
        assert.notEqual(destructive.color, abort.color, label);
        assert.equal(destructive.border, destructive.color, label);
        await cancel.focus();
        await page.keyboard.press("Shift+Tab");
        assert.ok(await confirm.evaluate(el => el.matches(":focus-visible") &&
          parseFloat(getComputedStyle(el).outlineWidth) > 0), label);
        await page.keyboard.press("Tab");
        assert.ok(await cancel.evaluate(el => el.matches(":focus-visible") &&
          parseFloat(getComputedStyle(el).outlineWidth) > 0), label);
      }
    }
  } finally {
    await theme.selectOption(previousMode);
    await page.setViewportSize(previousSize);
  }
};
