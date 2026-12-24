const assert = require("node:assert/strict");

module.exports = async (browser,portal,capture=async()=>{}) => {
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:900}});
  try {
    const api=async(path,method="GET",data,status=200)=>{
      const response=await context.request.fetch(new URL("api/"+path,portal).href,{
        method,data,headers:{Authorization:"Bearer browser-fixture"},
      });
      assert.equal(response.status(),status,path);
      return response.json();
    };
    await api("metadata/collection-limit","PUT",{label:"選択件数試験",visibility:"全員"});
    const tags=[];
    for (let i=1;i<=33;i++){
      const item=await api("groups","POST",{
        kind:"collection-limit",name:"合成・選択件数"+String(i).padStart(2,"0"),leaders:["browser-user"],
      },201);
      tags.push(item.id);
    }
    const project=await api("groups","POST",{
      kind:"プロジェクト",name:"合成・選択件数の文書",leaders:["browser-user"],
    },201);
    const page=await context.newPage();
    await page.addInitScript(()=>localStorage.setItem("access","browser-fixture"));
    const button=name=>page.getByRole("button",{name,exact:true});
    const controls=page.getByText(/^文書の公開条件・閲覧範囲　/);
    const writes=[];
    page.on("request",request=>{
      const path=new URL(request.url()).pathname;
      if (path.startsWith("/api/") && ["POST","PUT","PATCH","DELETE"].includes(request.method()))
        writes.push([request.method(),path,request.postDataJSON()]);
    });
    const viewers=page.locator("#viewers");
    const auto=page.locator("#auto-values");
    const metadata=page.locator("#doc-metadata");
    const chosen=control=>control.locator("option:checked").evaluateAll(options=>options.map(option=>option.value));
    const sorted=values=>[...values].sort();
    const corrected=tags.slice(0,32);
    const same=async(control,expected)=>assert.deepEqual(sorted(await chosen(control)),sorted(expected));
    const noWrite=async(control,action,id,expected=tags)=> {
      assert.equal(await control.getAttribute("data-max-selected"),"32");
      assert.equal(await control.evaluate(el=>el.required),false);
      await action.click();
      await page.locator("#validation").getByText("32件以内で選択してください。",{exact:true}).waitFor();
      assert.equal(await control.getAttribute("aria-invalid"),"true");
      assert.equal(await control.getAttribute("aria-describedby"),"validation-for-"+await control.getAttribute("id"));
      assert.ok(await control.evaluate(el=>el===document.activeElement));
      await same(control,expected);
      assert.deepEqual(writes,[],"[selection-count-no-write]");
      if(id==="115-selection-viewers") await capture(page,"115-selection-viewers",control);
      else if(id==="115-selection-auto-values") await capture(page,"115-selection-auto-values",control);
      else if(id==="115-selection-metadata") await capture(page,"115-selection-metadata",control);
      else if(id==="115-selection-policy") await capture(page,"115-selection-policy",control);
      else if(id==="115-selection-group-viewers") await capture(page,"115-selection-group-viewers",control);
      else if(id==="115-selection-group-auto") await capture(page,"115-selection-group-auto",control);
      else assert.equal(id,undefined);
    };
    await page.goto(new URL("#/workspace",portal).href);
    await page.locator("details.create > summary").click();
    await page.locator("#project").selectOption(project.id);
    await controls.click();
    await viewers.selectOption(tags);
    await noWrite(viewers,button("執筆を始める"),"115-selection-viewers");
    await viewers.selectOption(corrected);
    await auto.selectOption(tags);
    await noWrite(auto,button("執筆を始める"),"115-selection-auto-values");
    await same(viewers,corrected);
    await auto.selectOption(corrected);
    const [created]=await Promise.all([
      page.waitForResponse(res=>res.request().method()==="POST" && new URL(res.url()).pathname==="/api/documents"),
      button("執筆を始める").click(),
    ]);
    assert.equal(created.status(),201);
    const saved=await created.json();
    assert.equal(writes.length,1,"[selection-count-create-once]");
    assert.deepEqual(sorted(writes[0][2].viewers),sorted(corrected));
    assert.deepEqual(sorted(writes[0][2].auto_values),sorted(corrected));
    assert.deepEqual(sorted(saved.viewers),sorted(corrected));
    assert.deepEqual(sorted(saved.auto_values),sorted(corrected));

    await page.locator("#title").fill("合成・選択上限");
    await page.locator("#body").fill("## 概要\n選択件数の検証。");
    await page.waitForURL(new URL("#/workspace/"+saved.id,portal).href);
    writes.length=0;
    await metadata.selectOption(tags);
    await noWrite(metadata,button("下書きを保存"),"115-selection-metadata");
    await noWrite(metadata,page.getByRole("button",{name:/^(公開申請へ|公開へ)$/}));
    assert.equal(await page.getByRole("dialog",{name:"公開内容を確認"}).isVisible(),false);
    assert.equal(await page.locator("#title").inputValue(),"合成・選択上限");
    await metadata.selectOption(corrected);
    const [draft]=await Promise.all([
      page.waitForResponse(res=>res.request().method()==="PUT" &&
        new URL(res.url()).pathname==="/api/documents/"+saved.id+"/personal-draft"),
      button("下書きを保存").click(),
    ]);
    assert.equal(draft.status(),200);
    await page.getByText("下書きを保存しました。",{exact:true}).waitFor();
    assert.equal(writes.length,1,"[selection-count-draft-once]");
    assert.deepEqual(sorted(writes[0][2].metadata),sorted(corrected));
    const readback=await api("documents/"+saved.id+"/personal-draft");
    assert.deepEqual(sorted(readback.draft.metadata),sorted(corrected));

    writes.length=0;
    await controls.click();
    await same(viewers,corrected);
    await same(auto,corrected);
    await viewers.selectOption(tags);
    await noWrite(viewers,button("条件を更新"));
    await viewers.selectOption([corrected[0]]);
    const [updated]=await Promise.all([
      page.waitForResponse(res=>res.request().method()==="PUT" &&
        new URL(res.url()).pathname==="/api/documents/"+saved.id+"/settings"),
      button("条件を更新").click(),
    ]);
    assert.equal(updated.status(),200);
    assert.equal(writes.length,1,"[selection-count-edit-once]");
    assert.deepEqual(writes[0][2].viewers,[corrected[0]]);
    await page.waitForURL(new URL("#/workspace",portal).href);
    await page.goto(new URL("#/workspace/"+saved.id,portal).href);
    await controls.click();
    await same(viewers,[corrected[0]]);
    await same(auto,corrected);
    assert.deepEqual(sorted((await api("documents/"+saved.id+"/personal-draft")).draft.metadata),sorted(corrected));

    // 同じ複数選択部品でも全体設定・組織設定の保存経路は別。実APIと再取得を照合する。
    const baselinePolicy=await api("approval-policy");
    try {
      await page.goto(new URL("#/settings",portal).href);
      const policyForm=page.locator("details").filter({has:page.getByText("全体の承認経路",{exact:true})});
      await policyForm.locator("summary").click();
      writes.length=0;
      await auto.selectOption(tags);
      await noWrite(auto,button("全体の経路を保存"),"115-selection-policy");
      await auto.selectOption(corrected);
      const response=page.waitForResponse(r=>r.request().method()==="PUT"&&new URL(r.url()).pathname==="/api/approval-policy");
      await button("全体の経路を保存").click();
      const policySaved=await response;
      assert.equal(policySaved.status(),200);
      await page.getByText("全体の承認経路を保存しました。",{exact:true}).waitFor();
      assert.equal(writes.length,1,"[selection-count-policy-once]");
      const policyAfter=await api("approval-policy");
      assert.deepEqual(sorted(policyAfter.auto_values),sorted(corrected));
      assert.deepEqual([policyAfter.steps,policyAfter.access_steps],[baselinePolicy.steps,baselinePolicy.access_steps]);
      await policyForm.locator("summary").click();
      await same(auto,corrected);
      writes.length=0;
      await auto.selectOption(tags);
      page.once("dialog",dialog=>dialog.accept());
      const cancel=policyForm.getByRole("link",{name:"入力を中止",exact:true});
      const reread=page.waitForResponse(r=>r.request().method()==="GET"&&new URL(r.url()).pathname==="/api/approval-policy");
      await cancel.click();
      assert.equal((await reread).status(),200);
      await cancel.waitFor({state:"hidden"});
      await policyForm.locator("summary").click();
      await same(auto,corrected);
      assert.deepEqual(writes,[],"[selection-count-policy-cancel]");
      assert.deepEqual(await api("approval-policy"),policyAfter);
    } finally {
      const current=await api("approval-policy");
      if(current.generation!==baselinePolicy.generation){
        const {id,generation,...beforeValues}=baselinePolicy;
        await api("approval-policy","PUT",{...beforeValues,expected:current.generation});
      }
    }
    await page.goto(new URL("#/organization",portal).href);
    const group=page.locator(".entry").filter({has:page.getByText("合成・選択件数の文書",{exact:true})});
    await group.getByRole("button",{name:"設定",exact:true}).click();
    const groupForm=page.locator("#group-settings");
    const groupConditions=groupForm.locator("details").filter({has:page.locator("#viewers")});
    await groupConditions.locator("summary").click();
    writes.length=0;
    await viewers.selectOption(tags);
    await noWrite(viewers,button("保存"),"115-selection-group-viewers");
    await viewers.selectOption(corrected);
    await auto.selectOption(tags);
    await noWrite(auto,button("保存"),"115-selection-group-auto");
    await same(viewers,corrected);
    await auto.selectOption(corrected);
    const [savedGroup]=await Promise.all([
      page.waitForResponse(r=>r.request().method()==="PUT"&&new URL(r.url()).pathname==="/api/groups/"+project.id),
      button("保存").click(),
    ]);
    assert.equal(savedGroup.status(),200);
    await page.getByText("組織の設定を保存しました。",{exact:true}).waitFor();
    assert.equal(writes.length,1,"[selection-count-group-once]");
    const groupAfter=(await api("groups")).find(g=>g.id===project.id);
    assert.deepEqual(sorted(groupAfter.viewers),sorted(corrected));
    assert.deepEqual(sorted(groupAfter.auto_values),sorted(corrected));
    await group.getByRole("button",{name:"設定",exact:true}).click();
    await groupConditions.locator("summary").click();
    await same(viewers,corrected);
    await same(auto,corrected);
    writes.length=0;
    await viewers.selectOption(tags);
    page.once("dialog",dialog=>dialog.accept());
    await groupForm.getByRole("link",{name:"入力を中止",exact:true}).click();
    await group.getByRole("button",{name:"設定",exact:true}).click();
    await groupConditions.locator("summary").click();
    await same(viewers,corrected);
    assert.deepEqual(writes,[],"[selection-count-group-cancel]");
    assert.deepEqual((await api("groups")).find(g=>g.id===project.id),groupAfter);
    // 未保存の設定はないことを確認した上で、別の文書で公開版の属性限界を実測する。
    await require("./metadata_publication115.cjs")(page,api,project.id,tags);
  } finally {
    await context.close();
  }
};
