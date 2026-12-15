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
        const ratio = await target.evaluate(el=>{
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
        });
        assert.ok(ratio>=4.5,"[pending-answer-contrast] "+mode+" "+name+" "+ratio);
      }
    }
  } finally {
    await apply(previous);
  }
};
