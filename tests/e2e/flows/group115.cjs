const assert = require("node:assert/strict");

module.exports = async (page) => {
  const title = "入力上限を確かめる合成の組織";
  const groupEndpoint = "/api/groups";
  const groupWrite = r => new URL(r.url()).pathname === groupEndpoint && r.method() === "POST";
  const mutations = [];
  const watch = request => { if (groupWrite(request)) mutations.push(request.postDataJSON()); };
  page.on("request",watch);
  try {
    await page.getByRole("button",{name:"部署・プロジェクト・属性値を作成",exact:true}).click();
    await page.locator("#kind").selectOption("プロジェクト");
    await page.locator("#name").fill(title);
    const leaders = page.locator("#leaders");
    const save = page.getByRole("button",{name:"保存",exact:true});
    const ids = ["browser-user",...Array.from({length:63},(_,i)=>"synthetic-leader-"+i)];
    const invalid = ids.concat("one-extra-leader").join("\n");
    await leaders.fill(invalid);
    await save.press("Enter");
    const hint = page.locator("#validation-for-leaders");
    await hint.waitFor({timeout:2500}).catch(cause=>{
      throw new Error("[org-leaders-limit] 上限超過を送信前に入力欄で案内する。送信数: "+mutations.length,{cause});
    });
    assert.match(await hint.innerText(),/64人以内/);
    assert.equal(await leaders.getAttribute("aria-describedby"),"validation-for-leaders");
    assert.equal(await leaders.evaluate(el=>el===document.activeElement),true);
    assert.equal(await leaders.inputValue(),invalid);
    assert.equal(await page.locator("#name").inputValue(),title);
    assert.deepEqual(mutations,[]);
    await leaders.fill(ids.join("\n \n"));
    await hint.waitFor({state:"hidden"});
    const response = page.waitForResponse(r=>groupWrite(r.request()));
    await save.press("Enter");
    const saved = await response;
    assert.equal(saved.status(),201);
    assert.deepEqual(mutations.map(row=>row.leaders),[ids]);
    const result = await saved.json();
    const persisted = await page.request.get(new URL(groupEndpoint, page.url()).href,{
      headers:{Authorization:"Bearer browser-fixture"},
    });
    const before = (await persisted.json()).find(row=>row.id===result.id);
    assert.equal(before.name,title);
    assert.deepEqual(before.leaders,ids);
    await page.locator("article").getByText(title,{exact:true}).waitFor();
  } finally {
    page.off("request",watch);
  }
};
