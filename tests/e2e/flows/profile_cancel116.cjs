const assert = require("node:assert/strict");

module.exports = async function profileCancel(page, capture) {
  const open = page.getByRole("button",{name:"自分のプロフィールを確認",exact:true});
  const name = page.locator("#my-name");
  const display = page.locator("#my-display");
  const cancel = page.locator("[data-edit]").filter({has:name}).getByRole("link",{name:"入力を中止"});
  const focused = item=>item.evaluate(el=>el===document.activeElement && el.matches(":focus-visible"));
  const url = page.url();
  const size = page.viewportSize();
  const writes = [];
  const record = request=>{
    if (new URL(request.url()).pathname==="/api/profile" && request.method()!=="GET") writes.push(request.method());
  };
  const prompts = [];
  const decide = async dialog=>{
    prompts.push(dialog.message());
    if (prompts.length===1) await dialog.dismiss();
    else await dialog.accept();
  };
  page.on("request",record);
  page.on("dialog",decide);
  try {
    await page.setViewportSize({width:320,height:844});
    await open.press("Enter");
    await name.waitFor();
    const initialFocus = await focused(name);
    const original = await display.inputValue();
    const save = page.getByRole("button",{name:"プロフィールを保存",exact:true});
    await display.press("Tab");
    assert.ok(await focused(save),"[profile-save-order]");
    await page.keyboard.press("Tab");
    assert.ok(await focused(cancel));
    assert.ok(await cancel.evaluate(link=>{
      const a = link.getBoundingClientRect();
      const b = link.parentElement.querySelector("button.primary").getBoundingClientRect();
      const style = getComputedStyle(link);
      const ring = parseFloat(style.outlineWidth)+parseFloat(style.outlineOffset);
      return ring>0 && Math.max(a.left-b.right,b.left-a.right,a.top-b.bottom,b.top-a.bottom)>ring &&
        link.contains(document.elementFromPoint(a.left+a.width/2,a.top+a.height/2));
    }),"[profile-cancel-clearance]");
    await capture?.("before");
    await page.keyboard.press("Enter");
    await capture?.("after");
    assert.equal(await name.isVisible(),false,"[profile-empty-cancel]");
    assert.ok(initialFocus,"[profile-first-focus]");
    assert.ok(await focused(open),"[profile-return-focus]");
    assert.equal(page.url(),url);
    assert.deepEqual(prompts,[]);
    await open.press("Enter");
    await display.fill("編集をやめる例");
    await cancel.press("Enter");
    assert.equal(await display.inputValue(),"編集をやめる例");
    await cancel.press("Enter");
    assert.equal(await name.isVisible(),false,"[profile-dirty-cancel]");
    assert.ok(await focused(open));
    assert.deepEqual(prompts,Array(2).fill("保存していない入力を破棄して移動しますか？"));
    await open.press("Enter");
    assert.equal(await display.inputValue(),original);
    await cancel.press("Enter");
    assert.equal(await name.isVisible(),false);
    assert.deepEqual(writes,[],"[profile-no-update]");
  } finally {
    page.off("dialog",decide);
    page.off("request",record);
    await page.setViewportSize(size);
  }
};
