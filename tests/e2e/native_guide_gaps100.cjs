const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
const {execFileSync}=require("node:child_process");

// 旧版の実体を作成し、許される表配置と禁止操作を同じ隔離APIで照合する。
// 保存競合・部分保存・共同OFFはそれぞれ別の試験であり、この工程の成功に含めない。
module.exports=async function nativeGuideGaps100(browser,origin,external,errors,capture=async()=>{}){
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:1000}});
  try{
    await coverage.route(context,origin,external);
    const headers={Authorization:"Bearer browser-fixture"};
    async function api(path,status,method="GET",data){
      const response=await context.request.fetch(origin+"api/"+path,{method,data,headers});
      assert.equal(response.status(),status,path+" "+await response.text());
      return response.json();
    }
    assert.equal((await api("me",200)).native_spreadsheets,true);
    const project=await api("groups",201,"POST",{name:"合成・表配置の検証",kind:"プロジェクト",leaders:["browser-user"]});
    const doc=await api("documents",201,"POST",{project:project.id});
    const path="documents/"+doc.id,id=doc.id+"/original";
    const marker=key=>"<!--表計算:"+key+"-->";
    const table={id,name:"合成の表",sheets:[{id:"sheet",name:"金額",calculation_version:1,
      rows:[{id:"r1"},{id:"r2"}],columns:[{id:"c1"},{id:"c2"}],
      cells:[{row:"r1",column:"c1",input:{kind:"text",value:"001"}},{
        row:"r2",column:"c2",input:{kind:"blank",value:null},formula:"=1+2",result:{kind:"number",value:3},
      }]}]};
    const saved=await api(path+"/revisions",201,"POST",{title:"合成・表配置",expected:doc.sequence,
      sections:[{heading:"明細",text:"合成の前文\n"+marker(id)+"\n合成の後文"}],
      spreadsheet:{format_version:1,document:doc.id,tables:[table],placements:[{section:1,table:id}]}});
    const initial=await api(path,200);
    assert.equal(initial.id,saved.published);
    const page=await context.newPage();
    page.on("pageerror",error=>errors.push(error.message));
    await page.addInitScript(()=>localStorage.setItem("access","browser-fixture"));
    await page.goto(origin+"#/workspace/"+doc.id);
    const button=name=>page.getByRole("button",{name,exact:true});
    const body=page.locator("#body");await body.waitFor({timeout:60000});
    const book=()=>page.locator("#native-book").inputValue().then(JSON.parse);
    const original=await body.inputValue();
    const originalBook=await book();
    const existing=page.locator("#native-existing");
    const writes=[];
    page.on("request",request=>{
      if(new URL(request.url()).pathname.startsWith("/api/"+path)&&["POST","PUT","DELETE"].includes(request.method()))
        writes.push(request.method()+" "+new URL(request.url()).pathname);
    });
    await page.locator("#native-tools > summary").click();
    await existing.selectOption(id);
    await button("表を複製").click();
    const afterClone=await book();
    assert.equal(afterClone.tables.length,2);
    const clone=afterClone.tables.find(t=>t.id!==id);
    assert.ok(clone&&clone.id.startsWith(doc.id+"/"));
    assert.deepEqual({...clone,id},originalBook.tables[0]);
    assert.equal((await body.inputValue()).split(marker(id)).length,2);
    assert.equal((await body.inputValue()).split(marker(clone.id)).length,2);
    await existing.selectOption(clone.id);
    await capture(page,"native-placement-duplicate",existing);
    if(!process.env.FUMITSUGI_NATIVE_COVERAGE_OUTPUT){
      await require("./native_clone188.cjs")(page,id,clone.id);
      // Undo only the inline value change; the cloned ID and previous placement are retained.
      await button("表計算の操作を元に戻す").click();
      assert.deepEqual(await book(),afterClone);
      assert.equal((await body.inputValue()).split(marker(clone.id)).length,2);
      await existing.selectOption(clone.id);
    }
    await body.evaluate(el=>el.setSelectionRange(el.value.length,el.value.length));
    await button("カーソル位置へ移動").click();
    const moved=await body.inputValue();
    assert.ok(moved.indexOf(marker(clone.id))>moved.indexOf("合成の後文"));
    assert.ok(moved.indexOf(marker(id))<moved.indexOf("合成の後文"));
    assert.deepEqual(await book(),afterClone);
    await capture(page,"native-placement-move",body);
    await existing.selectOption(clone.id);
    await button("表を削除").click();
    const confirm=page.getByRole("dialog",{name:"表計算の削除確認",exact:true});
    await confirm.waitFor();
    await capture(page,"native-placement-delete",confirm.getByRole("button",{name:"削除を確定",exact:true}));
    await confirm.getByRole("button",{name:"削除を取消",exact:true}).click();
    assert.deepEqual(await book(),afterClone);
    assert.equal(await body.inputValue(),moved);
    await button("表を削除").click();
    await confirm.getByRole("button",{name:"削除を確定",exact:true}).click();
    const afterRemoval={...originalBook,removed_tables:[...(originalBook.removed_tables||[]),clone.id]};
    assert.deepEqual(await book(),afterRemoval);
    assert.ok(!(await body.inputValue()).includes(marker(clone.id)));
    assert.ok((await body.inputValue()).includes(marker(id)));
    assert.deepEqual(writes,[]);
    assert.equal((await api(path,200)).id,initial.id);

    // PUB-188: 実際の原文に別文書の参照を貼る。保存要求を送らず入力を保持する。
    const foreign=original.replace(marker(id),marker("f".repeat(32)+"/other"));
    await body.fill(foreign);
    await button("下書きを保存").click();
    const invalid=page.getByRole("alert").filter({hasText:"表の位置が不足・重複しています。"});
    await invalid.waitFor();
    assert.equal(await body.inputValue(),foreign);
    assert.deepEqual(await book(),afterRemoval);
    assert.deepEqual(writes,[]);
    await capture(page,"native-foreign-reference",invalid);
    assert.deepEqual((await api(path,200)).spreadsheet,initial.spreadsheet);
    await body.fill(original);

    // UI-193: 新規出版では未検証式を許さず、合成初版だけを旧形式として準備する。
    // 現行の正常な公開版を使う別の配置・中断試験と混ぜない。
    const legacyDoc=await api("documents",201,"POST",{project:project.id});
    const legacyPath="documents/"+legacyDoc.id,legacyId=legacyDoc.id+"/original";
    const legacySections=[{heading:"明細",text:"合成の旧数式\n"+marker(legacyId)}];
    const legacyTable={...table,id:legacyId};
    const legacyBook={format_version:1,document:legacyDoc.id,tables:[legacyTable],placements:[{section:1,table:legacyId}]};
    const legacySaved=await api(legacyPath+"/revisions",201,"POST",{title:"合成・旧数式100",expected:legacyDoc.sequence,sections:legacySections,spreadsheet:legacyBook});
    const python=process.env.FUMITSUGI_BROWSER_PYTHON||".venv/bin/python";
    const legacyHash=action=>execFileSync(python,["-m","tests.e2e.native_atomic_fixture100",action,legacyDoc.id,legacySaved.published],{encoding:"utf8"}).trim();
    const legacyDigest=legacyHash("prepare"),legacyInitial=await api(legacyPath,200);
    assert.equal(legacyInitial.spreadsheet.tables[0].sheets[0].calculation_version,undefined);
    const legacyPage=await context.newPage();
    legacyPage.on("pageerror",error=>errors.push(error.message));
    await legacyPage.addInitScript(()=>localStorage.setItem("access","browser-fixture"));
    await legacyPage.goto(origin+"#/workspace/"+legacyDoc.id);
    const legacyBody=legacyPage.locator("#body");await legacyBody.waitFor({timeout:60000});
    const legacyOriginal=await legacyBody.inputValue(), legacyState=()=>legacyPage.locator("#native-book").inputValue().then(JSON.parse);
    const legacyBefore=await legacyState(),legacyWrites=[];
    legacyPage.on("request",request=>{if(new URL(request.url()).pathname.startsWith("/api/"+legacyPath)&&request.method()!=="GET")legacyWrites.push(request.url())});
    const legacyButton=name=>legacyPage.getByRole("button",{name,exact:true});
    await legacyPage.locator("#native-tools > summary").click();
    await legacyPage.locator("#native-existing").selectOption(legacyId);
    await legacyButton("表計算を編集").click();
    const grid=legacyPage.locator("#native-grid-dialog");
    const value=grid.locator('[data-grid-row="1"][data-grid-column="1"]');
    await value.waitFor();assert.equal(await value.innerText(),"3");
    await grid.getByText("行の操作",{exact:true}).click();
    await legacyButton("行を挿入").click();
    const denied=legacyPage.locator("#grid-message");assert.match(await denied.innerText(),/参照/);
    assert.equal(await grid.locator('[data-grid-row="2"][data-grid-column="1"]').count(),0);
    assert.equal(await value.innerText(),"3");
    await capture(legacyPage,"native-protected-formula",denied);
    await legacyButton("本文へ反映して戻る").click();
    assert.deepEqual(await legacyState(),legacyBefore);assert.equal(await legacyBody.inputValue(),legacyOriginal);
    assert.deepEqual(legacyWrites,[]);
    assert.deepEqual((await api(legacyPath,200)).spreadsheet,legacyInitial.spreadsheet);
    const refused=await api(legacyPath+"/revisions",422,"POST",{title:"合成・旧数式の再公開",expected:legacySaved.sequence,sections:legacyInitial.sections.map(({heading,text})=>({heading,text})),spreadsheet:legacyInitial.spreadsheet});
    assert.match(refused.detail,/未検証の数式/);assert.equal(legacyHash("verify"),legacyDigest);
    assert.equal((await api(legacyPath,200)).id,legacyInitial.id);
    await legacyPage.close();
    // PUB-189: 実ファイル保存後の合成中断をバックエンドで一度起こし、旧公開と再試行を照合。
    const revisedBody=original.replace("## 明細","## 合成・表保存中断100")+"\n障害対象の版";
    await body.fill(revisedBody);
    await page.locator("#title").fill("合成・中断から再公開");
    async function submit(){
      await button("公開へ").click();
      const response=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/"+path+"/revisions");
      await page.getByRole("dialog",{name:"公開内容を確認",exact:true}).getByRole("button",{name:"即時公開する",exact:true}).click();
      return response;
    }
    const stopped=await submit();assert.equal(stopped.status(),500);
    assert.deepEqual(await stopped.json(),{detail:"処理中に障害が発生しました。"});
    const failure=page.getByRole("alert").filter({hasText:"処理中に障害が発生しました。"});
    await failure.waitFor();
    assert.equal(await body.inputValue(),revisedBody);assert.deepEqual(await book(),afterRemoval);
    const old=await api(path,200);assert.equal(old.id,initial.id);assert.deepEqual(old.spreadsheet,initial.spreadsheet);
    assert.deepEqual((await api(path+"/versions",200)).map(row=>row.id),[initial.id]);
    await capture(page,"native-atomic-failure",failure);
    const retry=await submit();assert.equal(retry.status(),201);
    const current=await retry.json();
    assert.equal(current.sequence,saved.sequence+1);
    assert.notEqual(current.published,initial.id);
    const published=await api(path,200);assert.equal(published.id,current.published);
    assert.deepEqual(published.spreadsheet,{...initial.spreadsheet,removed_tables:afterRemoval.removed_tables});
    assert.match(published.sections[0].text,/障害対象の版/);
    assert.deepEqual((await api(path+"/versions",200)).map(row=>row.id),[current.published,initial.id]);
    await api(path+"/revisions",409,"POST",stopped.request().postDataJSON());
    assert.deepEqual((await api(path+"/versions",200)).map(row=>row.id),[current.published,initial.id]);
    await page.getByText("公開しました。",{exact:true}).waitFor();
    const reading=await context.newPage();
    reading.on("pageerror",error=>errors.push(error.message));
    await reading.goto(origin+"#/documents/"+doc.id);
    const result=reading.locator(".reader-section").filter({hasText:"障害対象の版"});
    await result.waitFor();
    await capture(reading,"native-atomic-retry",result.locator(".native-table"));
    await coverage.checkpoint("guide-gaps-editor",page);
    await coverage.checkpoint("guide-gaps-reader",reading);
    await reading.close();
    await managedRemoval(context,api,origin,errors,capture);
    return ["placement-duplicate-move-delete","foreign-reference-before-save","formula-structure-protected","atomic-object-write-retry","managed-table-removal-readback"];
  }finally{await context.close();}
};

// UI-188: 既に公開済みの管理表だけを削除する。未保存の複製表を削除する試験とは別条件。
async function managedRemoval(context,api,origin,errors,capture){
  const group=await api("groups",201,"POST",{name:"合成・管理表削除100",kind:"プロジェクト",leaders:["browser-user"]});
  const doc=await api("documents",201,"POST",{project:group.id});
  const path="documents/"+doc.id,target=doc.id+"/managed",other=doc.id+"/retained",chart=doc.id+"/chart";
  const marker=id=>"<!--表計算:"+id+"-->",graph=id=>"<!--グラフ:"+id+"-->";
  const table=(id,name,value)=>({id,name,sheets:[{id:"sheet",name:"明細",calculation_version:1,
    rows:[{id:"r1"},{id:"r2"}],columns:[{id:"c1"},{id:"c2"}],cells:[
      {row:"r1",column:"c1",input:{kind:"text",value:"項目"}},
      {row:"r1",column:"c2",input:{kind:"text",value:"金額"}},
      {row:"r2",column:"c1",input:{kind:"text",value:"合成値"}},
      {row:"r2",column:"c2",input:{kind:"number",value}}
    ]}]});
  const sections=[{heading:"削除する管理表",text:"合成の前文\n"+marker(target)+"\n"+graph(chart)},
    {heading:"保持する管理表",text:"合成の保持本文\n"+marker(other)}];
  const spreadsheet={format_version:1,document:doc.id,tables:[table(target,"削除対象",100),table(other,"保持対象",200)],
    placements:[{section:1,table:target},{section:2,table:other}],
    chart_views:[{id:chart,table:target,sheet:"sheet",range:{first_row:"r1",last_row:"r2",first_column:"c1",last_column:"c2"},
      kind:"bar",category:"c1",series:[{field:"c2",name:"金額",color:"#2458b8"}],title:"削除対象グラフ",alt:"合成金額",unit:"円"}],
    chart_placements:[{chart,section:1}]};
  const published=await api(path+"/revisions",201,"POST",{title:"管理表削除100",expected:doc.sequence,sections,spreadsheet});
  const initial=await api(path,200),oldVersion=published.published;
  const page=await context.newPage();
  try{
    page.on("pageerror",error=>errors.push(error.message));
    await page.addInitScript(()=>localStorage.setItem("access","browser-fixture"));
    await page.goto(origin+"#/workspace/"+doc.id);
    const body=page.locator("#body");await body.waitFor({timeout:60000});
    const book=()=>page.locator("#native-book").inputValue().then(JSON.parse);
    const button=name=>page.getByRole("button",{name,exact:true});
    const before=await book(),text=await body.inputValue(),writes=[];
    page.on("request",r=>{if(new URL(r.url()).pathname.startsWith("/api/"+path)&&r.method()!=="GET")writes.push(r.method())});
    assert.deepEqual(before,initial.spreadsheet);
    await page.locator("#native-tools > summary").click();
    await page.locator("#native-existing").selectOption(target);
    const confirm=page.getByRole("dialog",{name:"表計算の削除確認"});
    await button("表を削除").click();
    await confirm.getByRole("button",{name:"削除を確定",exact:true}).click();
    const status=page.locator("#native-status");
    await status.filter({hasText:"この表を参照するグラフは先に削除してください。"}).waitFor({state:"attached"});
    assert.deepEqual(await book(),before);assert.equal(await body.inputValue(),text);
    await confirm.getByRole("button",{name:"削除を取消",exact:true}).click();
    assert.deepEqual(writes,[]);
    await capture(page,"native-managed-delete-blocked",status);
    await page.setViewportSize({width:390,height:844});
    await page.getByText("グラフの挿入・編集",{exact:true}).click();
    await page.locator("#native-chart-existing").selectOption(chart);
    await button("グラフを削除").click();
    const graphConfirm=page.getByRole("dialog",{name:"グラフの削除確認"});
    await capture(page,"native-managed-delete-graph",graphConfirm.getByRole("button",{name:"グラフ削除を確定",exact:true}));
    await graphConfirm.getByRole("button",{name:"グラフ削除を確定",exact:true}).click();
    assert.deepEqual((await book()).tables,before.tables);
    assert.equal((await book()).chart_views.length,0);
    assert.ok(!(await body.inputValue()).includes(graph(chart)));
    await page.locator("#native-existing").selectOption(target);
    await button("表を削除").click();
    await capture(page,"native-managed-delete-confirm",confirm.getByRole("button",{name:"削除を確定",exact:true}));
    await confirm.getByRole("button",{name:"削除を確定",exact:true}).click();
    const retained=before.tables.find(t=>t.id===other),after=await book();
    assert.deepEqual(after.tables,[retained]);assert.deepEqual(after.removed_tables,[target]);
    assert.ok(!(await body.inputValue()).includes(marker(target)));
    assert.ok((await body.inputValue()).includes(marker(other)));
    assert.deepEqual(writes,[]);assert.deepEqual((await api(path,200)).spreadsheet,initial.spreadsheet);
    await button("公開へ").click();
    const changed=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/"+path+"/revisions");
    await page.getByRole("dialog",{name:"公開内容を確認",exact:true}).getByRole("button",{name:"即時公開する",exact:true}).click();
    const response=await changed;assert.equal(response.status(),201,await response.text());
    const saved=await response.json(),current=await api(path,200),archived=await api(path+"/versions/"+oldVersion,200);
    assert.deepEqual(writes,["POST"]);assert.equal(saved.sequence,published.sequence+1);
    assert.equal(current.id,saved.published);assert.notEqual(current.id,oldVersion);
    assert.deepEqual(current.spreadsheet.tables,[retained]);assert.deepEqual(current.spreadsheet.removed_tables,[target]);
    assert.deepEqual(archived.spreadsheet,initial.spreadsheet);assert.deepEqual(archived.sections,initial.sections);
    assert.ok(current.sections[1].text.includes("合成の保持本文"));
    // A fresh reader page avoids the editor's post-publication route refresh and
    // independently observes the published result under the separate reader role.
    const reader=await context.newPage();
    try{
      reader.on("pageerror",error=>errors.push(error.message));
      await reader.addInitScript(()=>localStorage.setItem("access","reader-fixture"));
      await reader.setViewportSize({width:390,height:844});
      await reader.goto(origin+"#/documents/"+doc.id);
      const retainedView=reader.locator(".reader-section").filter({hasText:"合成の保持本文"}).locator(".native-table");
      await retainedView.waitFor({timeout:60000});assert.match(await retainedView.innerText(),/200/);
      assert.equal(await reader.locator(".native-table").count(),1);
      await capture(reader,"native-managed-delete-saved",retainedView);
      await coverage.checkpoint("guide-managed-delete-readback",reader);
    }finally{await reader.close()}

  }finally{await page.close()}
}
