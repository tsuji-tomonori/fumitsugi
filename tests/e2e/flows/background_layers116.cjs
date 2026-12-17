const assert = require("node:assert/strict");

// UI-003: 画像を禁止せず、グラデーション内の色だけを共通定義で管理する。
module.exports = async function backgroundLayers(page) {
  assert.deepEqual(await layerErrors(page),[],"[ui-shared-background-layers]");
  const fixture = `
    :root { --shared-probe-layer: linear-gradient(#fff, rebeccapurple); }
    .shared-layer { background-image: var(--shared-probe-layer); }
    .ordinary-image { background-image: url("/例(1),large.png"); }
    .shared-stops { background-image: linear-gradient(45deg,var(--surface),var(--brand-fill) 80%); }
    .mixed-layers { background: url("/例.svg"), radial-gradient(at center,var(--surface),var(--brand-fill)); }
    .no-layer { background-image: none; }
    .direct-shorthand { background: linear-gradient(rebeccapurple, #fff) currentcolor; }
    .unresolved-shorthand { background: url("/例.svg"), linear-gradient(var(--surface), black); }
    .mixed-direct { background-image: url("/例.png"), linear-gradient(var(--surface), rebeccapurple); }
    .direct-fallback { background-image: linear-gradient(var(--surface, red),var(--brand-fill)); }
    .missing-token { background-image: linear-gradient(var(--undefined),var(--surface)); }
    @media (min-width: 2560px) {
      .direct-layer { background-image: linear-gradient(rgb(18,104,94), oklch(45% .1 35)); }
    }
    @keyframes ui-probe {
      to { background-image: linear-gradient(color-mix(in srgb, red, white), #fff); }
    }
  `;
  assert.deepEqual(await layerErrors(page,fixture),
    [".direct-shorthand",".unresolved-shorthand",".mixed-direct",".direct-fallback",".missing-token",".direct-layer",
      "@keyframes ui-probe 100%"],"[ui-background-syntax]");
};

async function layerErrors(page,probe="") {
  return page.evaluate(probe => {
    function* styles(rules) {
      for (const rule of rules) {
        if (rule instanceof CSSStyleRule) yield [rule.selectorText,rule.style];
        if (rule instanceof CSSKeyframeRule) {
          yield ["@keyframes "+rule.parentRule.name+" "+rule.keyText,rule.style];
        }
        if (rule.cssRules) yield* styles(rule.cssRules);
      }
    }

    // CSSOM が保持する関数と引用文字列を区切る。URL や入れ子のコンマは分割しない。
    function* atoms(value) {
      const tokens = /"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|[^(),\s]+|[(),]/g;
      let depth = 0, start = 0;
      for (const match of value.matchAll(tokens)) {
        const word = match[0];
        if (word==="(") depth++;
        else if (word===")") depth--;
        else if (depth===0 && word!==",") start = match.index;
        if (depth===0 && word!=="(" && word!=="," && value[match.index+word.length]!=="(") {
          yield value.slice(start,match.index+word.length);
        }
      }
    }

    const gradient = /^(?:repeating-)?(?:linear|radial|conic)-gradient\(/i;
    const sheet = document.querySelector('link[href="/ui.css"]').sheet;
    const rules = [...styles(sheet.cssRules)];
    if (probe) {
      const extra = new CSSStyleSheet();
      extra.replaceSync(probe);
      rules.push(...styles(extra.cssRules));
    }
    const colors = new Set();
    for (const [selector,style] of rules) {
      if (selector!==":root") continue;
      for (const key of style) {
        const color = style.getPropertyValue(key).trim();
        if (key.startsWith("--") && color && !/\bvar\(/i.test(color) && CSS.supports("color",color)) colors.add(key);
      }
    }

    function hasDirectColor(atom) {
      if (/^url\(/i.test(atom) || !atom.includes("(")) return false;
      const parts = [...atoms(atom.slice(atom.indexOf("(")+1,-1))];
      if (!gradient.test(atom)) return parts.some(hasDirectColor);
      return parts.some(part=>{
        if (/^var\(/i.test(part)) {
          const key = /^var\(\s*(--[\w-]+)\s*\)$/i.exec(part)?.[1];
          return !colors.has(key);
        }
        return part.toLowerCase()!=="currentcolor" && CSS.supports("color",part);
      });
    }

    return rules.flatMap(([selector,style])=>{
      // var() を含む短縮形は、CSSOM で長いプロパティの値をまだ公開しない。
      const image = style.getPropertyValue("background-image") || style.getPropertyValue("background");
      return [...atoms(image)].some(hasDirectColor) ? [selector] : [];
    });
  },probe);
}
