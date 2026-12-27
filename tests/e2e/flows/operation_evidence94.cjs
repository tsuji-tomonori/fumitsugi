const assert = require("node:assert/strict");

// 他の試験が使う所属には触れない。初回の申請と、移管だけに使う別の組織を用意する。
module.exports = async function operationScreens({portal,context,switchActor,currentPage,go,capture}) {
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const author = "editor-fixture", admin = "browser-fixture";
  async function create(resource,actor,data) {
    const response = await context.request.post(new URL("api/"+resource,portal).href,{
      headers:{Authorization:"Bearer "+actor},data,
    });
    assert.equal(response.status(),201,resource);
    return response.json();
  }
  const group = await create("groups",admin,{
    kind:"プロジェクト",name:"新設の編集班（合成）",leaders:["writer","reviewer"],
  });
  const doc = await create("documents",author,{project:group.id,steps:["project_leader"]});
  const url = "documents/"+doc.id;
  const draft = await create(url+"/revisions",author,{
    title:"初回の提出（合成）",expected:doc.sequence,sections:[{heading:"対象",text:"初版の点検表です。"}],
  });
  assert.ok(draft.draft && !draft.published);
  await switchActor(author,portal+"#/workspace/"+doc.id+"?revision="+draft.draft);
  const editor = currentPage();
  const withdrawal = editor.getByRole("button",{name:"公開申請を取り下げる",exact:true});
  await withdrawal.waitFor();
  const pending = editor.waitForResponse(r=>r.url()===portal+"api/"+url+"/withdrawal" && r.request().method()==="POST");
  await withdrawal.click();
  const result = await pending;
  assert.equal(result.status(),200);
  const saved = await result.json();
  assert.deepEqual([saved.draft,saved.published,saved.sequence],[null,null,draft.sequence+1]);
  const message = editor.getByText("公開申請を取り下げました。",{exact:true});
  await message.waitFor();
  await withdrawal.waitFor({state:"hidden"});
  await capture("94-first-withdrawn",message);

  const department = await create("groups",admin,{kind:"部署",name:"受入部署（合成）",leaders:["browser-user"]});
  const project = await create("groups",admin,{kind:"プロジェクト",name:"移管用の班（合成）",leaders:["browser-user"]});
  await switchActor(admin);
  await go("組織");
  const page = currentPage();
  const command = {action:"移管",target:project.id,parent:department.id};
  await page.getByText("組織と管理権限の変更",{exact:true}).click();
  await page.locator("#change-target").fill(project.id);
  await page.locator("#change-parent").selectOption(department.id);
  const endpoint = portal+"api/organization-changes";
  const readChange = async()=> {
    const groups=await context.request.get(new URL("api/groups",portal).href,{headers:{Authorization:"Bearer "+admin}});
    assert.equal(groups.status(),200);
    return (await groups.json()).filter(item=>[project.id,department.id].includes(item.id));
  };
  const retry=require("./organization_change_retry115.cjs");
  await retry(page,endpoint,command,readChange,"preview");
  const preview = page.waitForResponse(r=>r.url()===endpoint+"/preview" && r.request().method()==="POST");
  await page.getByRole("button",{name:"影響範囲を確認",exact:true}).click();
  const {receipt} = await (await preview).json();
  assert.ok(receipt);
  await page.getByText("移管先　"+department.id,{exact:true}).waitFor();
  await retry(page,endpoint,command,readChange,"confirm",receipt);
  const commit = page.waitForResponse(r=>r.url()===endpoint && r.request().method()==="POST");
  await page.getByRole("button",{name:"変更を確定",exact:true}).click();
  const applied = await commit;
  assert.equal(applied.status(),200);
  const audit = await applied.json();
  assert.deepEqual([audit.command,audit.actor,audit.id,audit.impact.receipt],[command,"browser-user",receipt,receipt]);
  await page.getByText("管理変更を記録しました。",{exact:true}).waitFor();
  await page.locator(".entry").filter({hasText:project.name}).getByRole("button",{name:"設定",exact:true}).click();
  const parent = page.locator("#parent");
  assert.equal(await page.locator("#name").inputValue(),project.name);
  assert.equal(await parent.inputValue(),department.id);
  const readOnlyAppearance=()=>parent.evaluate(el=>({disabled:el.disabled,value:el.value,
    opacity:getComputedStyle(el).opacity,outline:el.style.outline,annotation:!!el[Symbol.for("fumitsugi-guide-annotation")]}));
  const appearance=await readOnlyAppearance();
  assert.equal(appearance.disabled,true);assert.equal(appearance.annotation,false);
  await capture("94-transfer-saved",parent);
  assert.deepEqual(await readOnlyAppearance(),appearance,"撮影は移管後の読み取り専用外観・実保存値を変更しない");
};
