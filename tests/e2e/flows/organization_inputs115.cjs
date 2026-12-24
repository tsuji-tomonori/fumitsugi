const assert = require("node:assert/strict");

module.exports = async function organizationInputs(browser,portal,capture=async()=>{}) {
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const fixture=await browser.newContext();
  const contexts=[];
  try {
    async function api(path,method="GET",data,status=200,actor="browser-fixture"){
      const result=await fixture.request.fetch(new URL("api/"+path,portal).href,{
        method,data,headers:{Authorization:"Bearer "+actor},
      });
      assert.equal(result.status(),status,path);
      return result.json();
    }
    // 二つの別分類と、それぞれの親候補を実際に登録する。
    const suffix="org-input-contract";
    for(const k of ["category-"+suffix,"genre-"+suffix]){
      await api("metadata/"+k,"PUT",{label:"合成・"+k,visibility:"全員",expected:0});
    }
    const create=(kind,name,leaders,parent=null)=>api("groups","POST",{kind,name,leaders,parent},201);
    const owned=await create("部署","合成・管理する上位部署",["writer"]);
    const other=await create("部署","合成・管理しない上位部署",["other"]);
    const proj=await create("プロジェクト","合成・上位にできないプロジェクト",["writer"],owned.id);
    const attr=await create("category-"+suffix,"合成・分類の親",["browser-user"]);
    const unrelated=await create("genre-"+suffix,"合成・別分類の親",["browser-user"]);
    // サーバーはUIからの送信を迂回しても不適格な親を拒否する。
    await api("groups","POST",{kind:"プロジェクト",name:"無効",leaders:["writer"],parent:proj.id},422);
    await api("groups","POST",{kind:"category-"+suffix,name:"無効",leaders:["writer"],parent:unrelated.id},422);
    await api("groups","POST",{kind:"部署",name:"無効",leaders:["writer"],parent:other.id},403,"editor-fixture");
    async function open(actor){
      const context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:900}});
      contexts.push(context);
      const page=await context.newPage();
      await page.addInitScript(token=>localStorage.setItem("access",token),actor);
      await page.goto(new URL("#/organization",portal).href);
      await page.getByRole("heading",{name:"組織",exact:true}).waitFor();
      return page;
    }
    const page=await open("browser-fixture");
    const groupAction=page.getByRole("button",{name:"部署・プロジェクト・属性値を作成",exact:true});
    const kind=page.locator("#kind"),parent=page.locator("#parent"),name=page.locator("#name"),save=page.getByRole("button",{name:"保存",exact:true});
    const options=()=>parent.locator("option").evaluateAll(nodes=>nodes.map(node=>node.value));
    const writes=[];
    page.on("request",r=>{if(["POST","PUT"].includes(r.method())&&new URL(r.url()).pathname.startsWith("/api/groups"))writes.push(r.postDataJSON());});
    await groupAction.click();
    await kind.selectOption("プロジェクト");
    let offered=await options();
    assert.ok(offered.includes(owned.id)&&offered.includes(other.id));
    for(const id of [proj.id,attr.id,unrelated.id])assert.ok(!offered.includes(id),"[org-parent-candidates]");
    await parent.selectOption(owned.id);
    await kind.selectOption("category-"+suffix);
    offered=await options();
    assert.ok(offered.includes(attr.id));
    for(const id of [owned.id,other.id,proj.id,unrelated.id])assert.ok(!offered.includes(id),"[org-parent-candidates]");
    assert.equal(await parent.inputValue(),"","[org-parent-cleared]");
    await page.getByText("種別が変わったため、以前の上位組織の選択を解除しました。",{exact:true}).waitFor();
    await capture(page,"115-org-parent",parent);
    await parent.selectOption(attr.id);
    await name.fill("合成・保存した分類階層");
    const created=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/groups");
    await save.click();
    const response=await created;
    assert.equal(response.status(),201);
    const saved=await response.json();
    assert.deepEqual([saved.kind,saved.parent],["category-"+suffix,attr.id]);
    const entry=page.locator(".entry").filter({has:page.getByText(saved.name,{exact:true})});
    await entry.getByRole("button",{name:"設定",exact:true}).click();
    assert.ok(await kind.isDisabled()&&await parent.isDisabled(),"[org-parent-immutable]");
    assert.deepEqual([await kind.inputValue(),await parent.inputValue()],[saved.kind,attr.id]);
    await capture(page,"115-org-immutable",parent);
    await name.fill("合成・保存した分類階層（改名）");
    const update=page.waitForResponse(r=>r.request().method()==="PUT"&&new URL(r.url()).pathname==="/api/groups/"+saved.id);
    await save.click();
    const updated=await update;
    assert.equal(updated.status(),200);
    const current=(await api("groups")).find(g=>g.id===saved.id);
    assert.deepEqual([current.kind,current.parent,current.name],[saved.kind,attr.id,"合成・保存した分類階層（改名）"]);
    assert.equal(writes.length,2);

    const editor=await open("editor-fixture");
    await editor.getByRole("button",{name:"部署・プロジェクトを作成",exact:true}).click();
    const ekind=editor.locator("#kind"),eparent=editor.locator("#parent"),eleaders=editor.locator("#leaders");
    await ekind.selectOption("プロジェクト");
    const parents=await eparent.locator("option").evaluateAll(nodes=>nodes.map(node=>node.value));
    assert.ok(parents.includes(owned.id)&&!parents.includes(other.id)&&!parents.includes(proj.id),"[org-parent-candidates]");
    await eparent.selectOption(owned.id);
    await editor.locator("#name").fill("合成・担当者が作成する組織");
    await eleaders.fill("other");
    const editorWrites=[];
    editor.on("request",r=>{if(r.method()==="POST"&&new URL(r.url()).pathname==="/api/groups")editorWrites.push(r.postDataJSON());});
    const esave=editor.getByRole("button",{name:"保存",exact:true});
    await esave.click();
    await editor.locator("#validation-for-leaders").getByText("自分をリーダーに含めてください。",{exact:true}).waitFor();
    assert.equal(await eleaders.inputValue(),"other");
    assert.equal(await eparent.inputValue(),owned.id);
    assert.equal(await editor.locator("#name").inputValue(),"合成・担当者が作成する組織");
    assert.deepEqual(editorWrites,[],"[org-self-leader-before-request]");
    await capture(editor,"115-org-leader",eleaders);
    await eleaders.fill("writer\nother");
    const eResponse=editor.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/groups");
    await esave.click();
    const savedEditor=await eResponse;
    assert.equal(savedEditor.status(),201);
    assert.equal(editorWrites.length,1,"[org-self-leader-corrected]");
    const result=await savedEditor.json();
    const fromAPI=(await api("groups","GET",undefined,200,"editor-fixture")).find(g=>g.id===result.id);
    assert.deepEqual([fromAPI.kind,fromAPI.parent,fromAPI.leaders],["プロジェクト",owned.id,["writer","other"]]);

    // 新規の親候補では認可されない上位部署でも、現行の親は変更せずに編集できる。
    const child=await create("プロジェクト","合成・既存の親を保持する組織",["writer"],other.id);
    await editor.reload();
    const existingEntry=editor.locator(".entry").filter({has:editor.getByText(child.name,{exact:true})});
    await existingEntry.getByRole("button",{name:"設定",exact:true}).click();
    assert.ok(await ekind.isDisabled()&&await eparent.isDisabled());
    assert.equal(await eparent.inputValue(),other.id,"[org-existing-parent-retained]");
    await eleaders.fill("other");
    const updateRequests=[];
    editor.on("request",r=>{if(r.method()==="PUT"&&new URL(r.url()).pathname==="/api/groups/"+child.id)updateRequests.push(r.postDataJSON());});
    await esave.click();
    await editor.locator("#validation-for-leaders").getByText("自分をリーダーに含めてください。",{exact:true}).waitFor();
    assert.equal(await eleaders.inputValue(),"other");
    assert.equal(await eparent.inputValue(),other.id);
    assert.deepEqual(updateRequests,[],"[org-existing-self-leader-before-request]");
    await eleaders.fill("writer\nother");
    const updateResponse=editor.waitForResponse(r=>r.request().method()==="PUT"&&new URL(r.url()).pathname==="/api/groups/"+child.id);
    await esave.click();
    const actualUpdate=await updateResponse;
    assert.equal(actualUpdate.status(),200);
    assert.equal(updateRequests.length,1);
    const childAfter=(await api("groups","GET",undefined,200,"editor-fixture")).find(g=>g.id===child.id);
    assert.deepEqual([childAfter.kind,childAfter.parent,childAfter.leaders],["プロジェクト",other.id,["writer","other"]],"[org-existing-self-leader-corrected]");
    await require("./hidden_parent115.cjs")(editor,api,child,other);
  } finally {
    for(const context of contexts)await context.close();
    await fixture.close();
  }
};
