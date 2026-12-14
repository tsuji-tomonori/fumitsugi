const assert = require("node:assert/strict");

// UI-003: 実際に読み込んだ共通 CSS を、非表示の幅やテーマの規則も含めて調べる。
module.exports = async function sharedPalette(page) {
  const errors = await page.evaluate(() => {
    const sheet = document.querySelector('link[href="/ui.css"]').sheet;
    function* styles(rules) {
      for (const rule of rules) {
        if (rule instanceof CSSStyleRule) yield rule;
        if (rule.cssRules) yield* styles(rule.cssRules);
      }
    }
    const rules = [...styles(sheet.cssRules)];
    const root = rules.find(rule=>rule.selectorText===":root").style;
    const palette = new Set([...root].filter(key=>key.startsWith("--") &&
      CSS.supports("color",root.getPropertyValue(key))));
    const layers = new Set(["--layer-sticky","--layer-suggestions"]);
    const problems = [];
    const [sticky,suggestions] = [...layers].map(name=>Number(root.getPropertyValue(name)));
    if (![sticky,suggestions].every(Number.isInteger) || sticky<=0 || sticky>=suggestions) problems.push("検索候補は固定見出しより手前に表示する");
    for (const {selectorText:selector,style} of rules) {
      for (const key of [...style,...(style.backgroundColor ? [] : ["background"])]) {
        const value = style.getPropertyValue(key).trim();
        if (!value) continue;
        const variable = /^var\(\s*(--[\w-]+)\s*\)$/.exec(value)?.[1];
        const issue = () => problems.push(selector+" / "+key+": "+value);
        if (key.startsWith("--")) {
          if (selector!==":root" && (palette.has(key) || layers.has(key) || CSS.supports("color",value))) issue();
        } else if (key==="z-index") {
          if (!layers.has(variable) || (selector.includes("#suggestions") && variable!=="--layer-suggestions") ||
              (style.position==="sticky" && variable!=="--layer-sticky")) issue();
        } else if (key==="box-shadow") {
          const token = /var\(\s*(--[\w-]+)\s*\)$/.exec(value)?.[1];
          if (value!=="none" && (!palette.has(token) || value.includes(","))) issue();
        } else if (key==="background" || key==="color" || key.endsWith("-color")) {
          if (!["inherit","currentcolor","initial","none"].includes(value) && !palette.has(variable)) issue();
        }
      }
    }
    return problems;
  });
  assert.deepEqual(errors,[],"[ui-shared-palette] 個別の色・重なり順を共通定義へ移してください");
};
