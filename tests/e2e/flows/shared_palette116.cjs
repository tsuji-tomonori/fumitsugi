const assert = require("node:assert/strict");

// UI-003: 実際に読み込んだ共通 CSS を、非表示の幅やテーマの規則も含めて調べる。
module.exports = async function sharedPalette(page) {
  const errors = await paletteErrors(page);
  assert.deepEqual(errors,[],"[ui-shared-palette] 個別の色・重なり順を共通定義へ移してください");
  // 画面には適用せず、直接色だけを拒否し、共通色は許可することを確かめる。
  const sample = await paletteErrors(page,
    "@keyframes hint { from { color: rgb(18 104 94); } to { color: var(--brand-fill); } }");
  assert.equal(sample.length,1,"[ui-keyframe-palette]");
  assert.ok(sample[0].startsWith("@keyframes hint 0% / color:"),"[ui-keyframe-color]");
  // グリッド内のlayerだけを拡張する。通常の固定見出し・検索候補の規則は維持する。
  const layerProbe = await paletteErrors(page, `
    .native-grid-scroll th { position: sticky; z-index: var(--layer-grid-cell); }
    .native-grid-scroll td.grid-fixed { z-index: var(--layer-grid-header); }
    .grid-range-handle { z-index: 5; }
    .grid-fill-handle { z-index: var(--layer-grid-header); }
    .grid-fill-handle { z-index: var(--layer-grid-handle); }
    .ordinary-sticky { position: sticky; z-index: var(--layer-grid-header); }
    #suggestions { z-index: var(--layer-grid-cell); }
    .override-grid-layer { --layer-grid-header: 1; }
  `);
  assert.deepEqual(layerProbe.map(value=>value.split(" / ")[0]),[
    ".native-grid-scroll th", ".native-grid-scroll td.grid-fixed", ".grid-range-handle", ".grid-fill-handle",
    ".ordinary-sticky", "#suggestions", ".override-grid-layer",
  ],"[ui-grid-layers-negative-controls]");

  assert.deepEqual(await paintSyntaxErrors(page),[],"[ui-common-paint-syntax]");
  const controls = `
    .shared { border: var(--gap) solid var(--edge); outline: 2px solid var(--focus); }
    .shared-shadow { filter: drop-shadow(0 1px 2px var(--shadow)); text-shadow: 0 1px var(--ink); }
    .shared-art { stroke: currentColor; fill: var(--surface); background-image: url("/図(1).png"); }
    .shared-spacing { gap: var(--gap) var(--space); }
    .mixed-border { border: var(--gap) solid rebeccapurple; }
    .mixed-outline { outline: var(--gap) solid oklch(45% .1 35); }
    .mixed-fallback { text-shadow: 1px 2px var(--ink, red); }
    .direct-shadow { filter: drop-shadow(0 1px 2px rgb(18 104 94)); }
    .direct-stroke { stroke: hsl(20 40% 30%); }
    .direct-accent { accent-color: color-mix(in srgb, red, white); }
    .local-spacing { --action-padding: 0; }
    .local-gap { --gap-tight: 20px; gap: var(--gap-tight); }
    .direct-gap { gap: 3px; }
    .gap-fallback { column-gap: var(--gap, 3px); }
    @media (max-width: 321px) { .narrow-color { border-inline-start: var(--gap) solid #fff; } }
  `;
  assert.deepEqual(await paintSyntaxErrors(page,controls),[
    ".mixed-border", ".mixed-outline", ".mixed-fallback", ".direct-shadow", ".direct-stroke",
    ".direct-accent", ".local-spacing", ".local-gap", ".direct-gap", ".gap-fallback", ".narrow-color",
  ],"[ui-common-paint-negative-controls]");
};

async function paletteErrors(page,probe="") {
  return page.evaluate(probe => {
    const sheet = document.querySelector('link[href="/ui.css"]').sheet;
    function* styles(rules) {
      for (const rule of rules) {
        if (rule instanceof CSSStyleRule) yield rule;
        if (rule instanceof CSSKeyframeRule) {
          yield {selectorText:"@keyframes "+rule.parentRule.name+" "+rule.keyText,style:rule.style};
        }
        if (rule.cssRules) yield* styles(rule.cssRules);
      }
    }
    const rules = [...styles(sheet.cssRules)];
    if (probe) {
      const sample = new CSSStyleSheet();
      sample.replaceSync(probe);
      rules.push(...styles(sample.cssRules));
    }
    const root = rules.find(rule=>rule.selectorText===":root").style;
    const palette = new Set([...root].filter(key=>key.startsWith("--") &&
      CSS.supports("color",root.getPropertyValue(key))));
    const normalLayers = new Set(["--layer-sticky","--layer-suggestions"]);
    const gridLayers = new Set(["--layer-grid-cell","--layer-grid-handle","--layer-grid-header"]);
    const layers = new Set([...normalLayers,...gridLayers]);
    const problems = [];
    const [sticky,suggestions] = [...normalLayers].map(name=>Number(root.getPropertyValue(name)));
    const [gridCell,gridHandle,gridHeader] = [...gridLayers].map(name=>Number(root.getPropertyValue(name)));
    if (![sticky,suggestions].every(Number.isInteger) || sticky<=0 || sticky>=suggestions) problems.push("検索候補は固定見出しより手前に表示する");
    if (![gridCell,gridHandle,gridHeader].every(Number.isInteger) ||
        !(sticky<gridCell && gridCell<=gridHandle && gridHandle<gridHeader && gridHeader<suggestions))
      problems.push("グリッドの固定セルと選択ハンドルはグリッド見出しより背面に表示する");
    const gridLayer = selector => ({
      ".native-grid-scroll th":"--layer-grid-header",
      ".native-grid-scroll td.grid-fixed":"--layer-grid-cell",
      ".grid-range-handle":"--layer-grid-handle",
      ".grid-fill-handle":"--layer-grid-handle",
    })[selector];
    for (const {selectorText:selector,style} of rules) {
      for (const key of [...style,...(style.backgroundColor ? [] : ["background"])]) {
        const value = style.getPropertyValue(key).trim();
        if (!value) continue;
        const variable = /^var\(\s*(--[\w-]+)\s*\)$/.exec(value)?.[1];
        const issue = () => problems.push(selector+" / "+key+": "+value);
        if (key.startsWith("--")) {
          if (selector!==":root" && (palette.has(key) || layers.has(key) || CSS.supports("color",value))) issue();
        } else if (key==="z-index") {
          const expected = gridLayer(selector);
          if (expected ? variable!==expected :
              (!normalLayers.has(variable) || (selector.includes("#suggestions") && variable!=="--layer-suggestions") ||
               (style.position==="sticky" && variable!=="--layer-sticky"))) issue();
        } else if (key==="box-shadow") {
          const token = /var\(\s*(--[\w-]+)\s*\)$/.exec(value)?.[1];
          if (value!=="none" && (!palette.has(token) || value.includes(","))) issue();
        } else if (key==="background" || key==="color" || key.endsWith("-color")) {
          if (!["inherit","currentcolor","initial","none"].includes(value) && !palette.has(variable)) issue();
        }
      }
    }
    return problems;
  },probe);
}


// CSSOM は var() を含む短縮形の長いプロパティを空のまま返す。短縮形や描画関数も調べる。
async function paintSyntaxErrors(page,probe="") {
  return page.evaluate(probe=>{
    function* styles(rules) {
      for (const rule of rules) {
        if (rule instanceof CSSStyleRule) yield [rule.selectorText,rule.style];
        if (rule instanceof CSSKeyframeRule) yield ["@keyframes "+rule.parentRule.name+" "+rule.keyText,rule.style];
        if (rule.cssRules) yield* styles(rule.cssRules);
      }
    }
    // 関数・引用文字列を一つの構文要素として読む。コンマや空白を含む URL も色扱いしない。
    function* atoms(value) {
      const tokens = /"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|[^(),\s]+|[(),]/g;
      let depth=0,start=0;
      for (const token of value.matchAll(tokens)) {
        const word=token[0];
        if (word==="(") depth++;
        else if (word===")") depth--;
        else if (depth===0 && word!==",") start=token.index;
        if (depth===0 && word!=="(" && word!=="," && value[token.index+word.length]!=="(") {
          yield value.slice(start,token.index+word.length);
        }
      }
    }
    const colorFunction = /^(?:rgba?|hsla?|hwb|lab|lch|oklab|oklch|color|color-mix|light-dark|device-cmyk)\(/i;
    function literalColor(atom) {
      if (/^url\(/i.test(atom) || /^(?:currentcolor|inherit|initial|none)$/i.test(atom)) return false;
      if (/^var\(/i.test(atom)) {
        return [...atoms(atom.slice(4,-1))].slice(1).some(literalColor);
      }
      if (colorFunction.test(atom)) return true;
      if (atom.includes("(")) return [...atoms(atom.slice(atom.indexOf("(")+1,-1))].some(literalColor);
      return CSS.supports("color",atom);
    }
    const sheet = document.querySelector('link[href="/ui.css"]').sheet;
    const rules = [...styles(sheet.cssRules)];
    if (probe) {
      const extra = new CSSStyleSheet(); extra.replaceSync(probe);
      rules.push(...styles(extra.cssRules));
    }
    const shorthands = ["border","border-top","border-right","border-bottom","border-left",
      "border-block","border-inline","border-block-start","border-block-end","border-inline-start",
      "border-inline-end","outline","column-rule","text-decoration","background"];
    const extras = new Set(["fill","stroke","filter","backdrop-filter","text-shadow","box-shadow",
      "accent-color","caret-color","text-decoration-color","stop-color","flood-color","lighting-color"]);
    const gaps = new Set(rules.filter(([selector])=>selector===":root").flatMap(([,style])=>
      [...style].filter(key=>key==="--space" || /^--gap(?:-|$)/.test(key))));
    return rules.flatMap(([selector,style])=>{
      const keys = [...new Set([...shorthands,...[...style].filter(key=>extras.has(key))])];
      const paint = keys.some(key=>[...atoms(style.getPropertyValue(key))].some(literalColor));
      const spacing = selector!==":root" && [...gaps,"--action-padding","--action-inline-space"]
        .some(key=>style.getPropertyValue(key));
      const gap = style.getPropertyValue("gap") ||
        ["row-gap","column-gap"].map(key=>style.getPropertyValue(key)).join(" ");
      const directGap = [...atoms(gap)].some(atom=>
        !gaps.has(/^var\(\s*(--[\w-]+)\s*\)$/.exec(atom)?.[1]));
      return paint || spacing || directGap ? [selector] : [];
    });
  },probe);
}

// KNOW-006 の回答導線を補完（#116）: 応答待ちでも操作名と状態を読み取れるようにする。
module.exports.pendingAnswer = async page=>{
  const trigger = page.getByRole("button",{name:/^根拠を調べる\s*…?$/});
  const status = page.getByRole("status").and(page.locator("#operation-status"));
  assert.equal(await trigger.count(),1,"[pending-answer-name]");
  assert.ok(await trigger.isVisible() && await trigger.isDisabled());
  assert.equal(await trigger.getAttribute("aria-busy"),"true");
  assert.ok(await status.isVisible());
  assert.equal(await status.textContent(),"処理中…");
  const root = page.locator("html");
  const previous = await root.getAttribute("data-mode");
  const apply = mode=>root.evaluate((el,value)=>{
    if (value===null) el.removeAttribute("data-mode");
    else el.setAttribute("data-mode",value);
  },mode);
  try {
    for (const mode of ["light","dark"]) {
      await apply(mode);
      for (const [name,target] of [["操作",trigger],["状態",status]]) {
        const ratio = await target.evaluate(textContrast);
        assert.ok(ratio>=4.5,"[pending-answer-contrast] "+mode+" "+name+" "+ratio);
      }
    }
  } finally {
    await apply(previous);
  }
};

function textContrast(el) {
  const luminance = rgb=>{
    if (!/^rgb\(/.test(rgb)) throw Error("不透明な配色が必要です: "+rgb);
    const [r,g,b] = rgb.match(/[\d.]+/g).map(Number).map(v=>v/255)
      .map(v=>v<=0.04045?v/12.92:((v+0.055)/1.055)**2.4);
    return 0.2126*r+0.7152*g+0.0722*b;
  };
  let background;
  for (let node=el;node;node=node.parentElement) {
    const style = getComputedStyle(node);
    if (style.opacity!=="1") return 0;
    if (!background && style.backgroundColor!=="rgba(0, 0, 0, 0)") background=style.backgroundColor;
  }
  const fg=luminance(getComputedStyle(el).color),bg=luminance(background);
  return (Math.max(fg,bg)+0.05)/(Math.min(fg,bg)+0.05);
}
module.exports.textContrast = textContrast;
