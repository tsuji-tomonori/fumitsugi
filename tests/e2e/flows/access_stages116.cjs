const assert = require("node:assert/strict");

// ACCESS-008: 同じ画面にほかの申請があっても、文書名で対象の表を探せること。
module.exports = async function accessStages(page,title) {
  const size = page.viewportSize();
  try {
    await page.setViewportSize({width:320,height:844});
    const table = page.getByRole("table",{name:title+"の閲覧承認状況",exact:true});
    assert.equal(await table.count(),1,"[access-table-name]");
    const headers = table.getByRole("columnheader");
    assert.deepEqual(await headers.allTextContents(),["順番","承認担当","状況","処理者"]);
    assert.deepEqual(await headers.evaluateAll(cells=>cells.map(cell=>cell.scope)),["col","col","col","col"]);
    const lines = await headers.evaluateAll(cells=>cells.map(cell=>{
      const range = new Range();
      range.selectNodeContents(cell);
      return range.getClientRects().length;
    }));
    assert.deepEqual(lines,[1,1,1,1],"[access-table-wrapping]");
    assert.ok(await table.evaluate(el=>el.parentElement.scrollWidth<=el.parentElement.clientWidth),
      "[access-table-width]");
  } finally {
    await page.setViewportSize(size);
  }
};

// ACCESS-014: 展開後の確定操作が画面下端に来ても、Tab で枠まで見えること。ここでは確定しない。
module.exports.openRevocation = async page=>{
  const size = page.viewportSize();
  const summary = page.getByText("閲覧承認の取消",{exact:true});
  const confirm = page.getByRole("button",{name:"取消を確定",exact:true});
  async function checkTab() {
    const bottom = await confirm.evaluate(el=>el.getBoundingClientRect().bottom);
    await page.setViewportSize({width:768,height:Math.ceil(bottom)});
    await page.keyboard.press("Tab");
    const observed = await confirm.evaluate(el=>{
      const r = el.getBoundingClientRect();
      const style = getComputedStyle(el);
      const ring = parseFloat(style.outlineWidth)+parseFloat(style.outlineOffset);
      return {focused:el.matches(":focus-visible"),ring,
        clearance:Math.min(r.top,r.left,innerHeight-r.bottom,innerWidth-r.right),
        hit:el.contains(document.elementFromPoint(r.left+r.width/2,r.top+r.height/2))};
    });
    assert.ok(observed.focused && observed.ring>0 && observed.clearance>=observed.ring && observed.hit,
      "[access-revocation-focus] "+JSON.stringify(observed));
    await page.keyboard.press("Shift+Tab");
    assert.ok(await summary.evaluate(el=>el.matches(":focus-visible")),"[access-revocation-back]");
  }
  try {
    await page.setViewportSize({width:768,height:844});
    assert.equal(await confirm.isVisible(),false);
    await summary.press("Enter");
    await checkTab();
    // Tab 時にブラウザーが余白を補わない場合も、同じ位置で確定せず往復できる。
    await confirm.evaluate(el=>el.style.scrollMargin="0px");
    try {
      await checkTab();
    } finally {
      await confirm.evaluate(el=>el.style.removeProperty("scroll-margin"));
    }
  } finally {
    await page.setViewportSize(size);
  }
};

// ACCESS-008: 承認担当が差戻し理由から判断を選んでも、隣の判断をフォーカス枠で隠さない。
module.exports.reviewFocus = async (page,title) => {
  const size=page.viewportSize(), theme=page.getByLabel("表示モード");
  const previous=await theme.inputValue();
  const panel=page.locator(".panel").filter({has:page.getByRole("heading",{name:title,exact:true})});
  const reason=panel.locator('input[id^="reason-"]');
  const approve=panel.getByRole("button",{name:"閲覧を承認",exact:true});
  const sendBack=panel.getByRole("button",{name:"閲覧を差し戻す",exact:true});
  const observed=target=>target.evaluate(el=>{
    const r=el.getBoundingClientRect(), css=getComputedStyle(el);
    return {left:r.left,right:r.right,
      ring:parseFloat(css.outlineWidth)+parseFloat(css.outlineOffset),
      clearance:Math.min(r.top,r.left,innerHeight-r.bottom,innerWidth-r.right),
      focused:el.matches(":focus-visible"),
      hit:el.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2))};
  });
  try {
    for(const width of [320,390,1280]){
      await page.setViewportSize({width,height:width===1280?800:640});
      for(const mode of ["light","dark"]){
        const label="[access-review-focus] "+width+"px "+mode;
        await theme.selectOption(mode);
        await page.locator("html[data-mode="+mode+"]").waitFor();
        await reason.press("Tab");
        const first=await observed(approve);
        await page.keyboard.press("Tab");
        const second=await observed(sendBack);
        for(const state of [first,second]){
          assert.ok(state.focused && state.hit && state.ring>0 && state.clearance>=state.ring,label);
        }
        assert.ok(second.left-first.right>=Math.max(first.ring,second.ring),
          label+" 隣の判断までフォーカス枠が重ならない");
        await page.keyboard.press("Shift+Tab");
        assert.ok(await approve.evaluate(el=>el.matches(":focus-visible")),label);
      }
    }
  } finally {
    await theme.selectOption(previous);
    await page.setViewportSize(size);
  }
};
