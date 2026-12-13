const assert = require("node:assert/strict");

module.exports = async function headerSearchIme(page, capture = async () => {}) {
  const field = page.getByRole("combobox", {name:"画面・文書・ガイドを検索"});
  await field.fill("文書");
  await page.getByRole("option", {name:"画面　文書",exact:true}).waitFor();
  await page.waitForFunction(() => document.querySelector("#search-status").textContent.startsWith("文書 "));
  const origin = page.url();
  const queries = [];
  const observe = request => {
    if (new URL(request.url()).pathname === "/api/search") queries.push(request.postDataJSON().query);
  };
  page.on("request", observe);
  const session = await page.context().newCDPSession(page);
  try {
    await field.selectText();
    const phonetic = "そうさ";
    await session.send("Input.imeSetComposition", {
      text:phonetic, selectionStart:phonetic.length, selectionEnd:phonetic.length
    });
    assert.equal(await field.inputValue(),phonetic);
    assert.equal(await field.getAttribute("aria-expanded"),"false","変換中は候補を表示しない");
    const nativeKeys = await field.evaluate(element => [
      {key:"Enter",isComposing:true}, {key:"ArrowDown",isComposing:true}, {key:"Escape",isComposing:true}
    ].map(keys => element.dispatchEvent(new KeyboardEvent("keydown", {...keys,bubbles:true,cancelable:true}))));
    assert.deepEqual(nativeKeys,[true,true,true],"変換中のキー操作はIMEに渡す");
    assert.equal(page.url(),origin);
    const final = "操作ガイド";
    await session.send("Input.insertText",{text:final});
    await page.getByRole("option",{name:"画面　操作ガイド",exact:true}).waitFor();
    await page.waitForFunction(() => document.querySelector("#search-status").textContent.startsWith("文書 "));
    assert.deepEqual(queries,[final],"未確定の読みを送らず、確定後に一度だけ検索する");
    assert.equal(await field.inputValue(),final);
    const acceptedLegacyKey = await field.evaluate(element =>
      element.dispatchEvent(new KeyboardEvent("keydown",{key:"Enter",keyCode:229,bubbles:true,cancelable:true}))
    );
    assert.equal(acceptedLegacyKey,true,"変換終了前後に残る229のキーを候補の決定に使わない");
    assert.equal(await field.getAttribute("aria-expanded"),"true");
    await capture(field);
    await field.press("Enter");
    await page.getByRole("heading",{name:"操作ガイド",exact:true}).waitFor();
  } finally {
    page.off("request",observe);
    await session.detach();
  }
};
