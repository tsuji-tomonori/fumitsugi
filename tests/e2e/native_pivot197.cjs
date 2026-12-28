const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
module.exports=async function nativePivot197(browser,origin,width,external,errors,capture=async()=>{}){
  const mobile=width!==1280;
  const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:mobile?844:1000},isMobile:mobile,hasTouch:mobile});
  try{
    await coverage.route(context,origin,external);
    const owner={Authorization:"Bearer browser-fixture"},writer={Authorization:"Bearer editor-fixture"};
    async function request(resource,method="GET",data,headers=owner){return context.request.fetch(origin+"api/"+resource,{method,headers,data})}
    async function api(resource,method="GET",data,headers=owner){const res=await request(resource,method,data,headers);assert.ok(res.ok(),resource+" "+res.status()+" "+await res.text());return res.json()}
    const groupData={kind:"プロジェクト",name:"集計197 "+width,leaders:["browser-user"],members:["writer"]};
    const group=await api("groups","POST",groupData);
    const doc=await api("documents","POST",{project:group.id,request_access:true},writer),resource="documents/"+doc.id,id=doc.id+"/data";
    const cells=["部署","商品","日付","単価","金額"].map((value,i)=>({row:"r1",column:"c"+(i+1),input:{kind:"text",value}}));
    for(const [i,dep,product,day,price] of [[2,"営業","A","2024-02-29",1000],[3,"総務","C","2024-03-01",3000],[4,"営業","B","2024-01-01",2500]]){
      for(const [col,kind,value] of [[1,"text",dep],[2,"text",product],[3,"date",day],[4,"number",price]])cells.push({row:"r"+i,column:"c"+col,input:{kind,value}});
      cells.push({row:"r"+i,column:"c5",input:{kind:"blank",value:null},formula:"=D"+i+"*1",result:{kind:"number",value:price}});
    }
    for(const [c,formula] of [[4,"=SUM(E2:E4)"],[5,"=SUBTOTAL(9,E2:E4)"],[6,"=SUBTOTAL(109,E2:E4)"]])cells.push({row:"r6",column:"c"+c,input:{kind:"blank",value:null},formula,result:{kind:"number",value:6500}});
    const book={format_version:1,document:doc.id,placements:[{section:1,table:id}],tables:[{id,name:"帳票",sheets:[{
      id:"sheet",name:"明細",rows:Array.from({length:24},(_,i)=>({id:"r"+(i+1)})),columns:Array.from({length:18},(_,i)=>({id:"c"+(i+1)})),calculation_version:1,cells,data_tables:[{id:"details",name:"部門明細",range:{first_row:"r1",last_row:"r4",first_column:"c1",last_column:"c5"},filters:[]}]
    }]}]};
    const sections=[{heading:"帳票",text:"前\n<!--表計算:"+id+"-->\n後"}];
    await api(resource+"/revisions","POST",{expected:doc.sequence,title:"集計197 "+width,sections,spreadsheet:book},writer);
    const initial=await api(resource,"GET",undefined,writer);
    const page=await context.newPage();page.on("pageerror",err=>errors.push(err.message));page.on("console",msg=>{if(msg.type()==="error")console.error(width,msg.text())});
    await page.addInitScript(()=>localStorage.setItem("access","editor-fixture"));await page.goto(origin+"#/workspace/"+doc.id);
    const button=n=>page.getByRole("button",{name:n,exact:true}),body=page.locator("#body");await body.waitFor({timeout:60000});
    const original=await body.inputValue();await button("整形編集").click();await button("表を拡大表示").click();
    const dialog=page.locator("#native-grid-dialog"),popover=dialog.getByText("ピボットテーブル",{exact:true});
    await popover.click();const p=key=>page.locator("#grid-pivot-"+key);
    const formWrites=[];page.on("request",r=>{if(r.url().startsWith(origin+"api/")&&r.method()!=="GET")formWrites.push(r.url())});
    const rawBook=await page.locator("#native-book").inputValue();
    assert.equal(await page.locator('label[for="grid-pivot-destination"] .required').isVisible(),true,"[pivot-destination-required]");
    assert.match(await dialog.getByText("集計値は1〜6件の指定が必須です。",{exact:true}).innerText(),/必須/);
    await p("named").selectOption("details");await button("集計元を指定").click();
    await p("destination").fill("A9");await p("row-0").selectOption("c1");
    for(let i=0;i<6;i++)await p("value-"+i).selectOption("");
    await button("集計を反映").click();await p("status").filter({hasText:"集計値を1件以上"}).waitFor();
    assert.equal(await p("value-0").getAttribute("aria-invalid"),"true");assert.equal(await p("value-0").evaluate(e=>document.activeElement===e),true);
    assert.deepEqual(formWrites,[]);assert.equal(await page.locator("#native-book").inputValue(),rawBook);
    for(const [i,name] of [[0,"sum"],[1,"count"],[2,"average"]]){await p("value-"+i).selectOption("c5");await p("aggregate-"+i).selectOption(name)}
    await p("named").selectOption("");await p("named").selectOption("details");
    for(const action of ["集計を更新・プレビュー","集計を反映"]){
      await button(action).click();await p("status").filter({hasText:"集計元を指定"}).waitFor();
      assert.equal(await p("named").inputValue(),"details");assert.equal(await p("named").getAttribute("aria-invalid"),"true");
      assert.equal(await p("named").evaluate(e=>document.activeElement===e),true);assert.equal(await p("preview").innerText(),"");
      assert.deepEqual(formWrites,[],"[pivot-source-reselect-no-write]");assert.equal(await page.locator("#native-book").inputValue(),rawBook);
    }
    await button("集計元を指定").click();assert.equal(await p("named").getAttribute("aria-invalid"),null);
    assert.equal(await p("row-0").inputValue(),"c1");assert.equal(await p("value-0").inputValue(),"c5");
    for(const [key,raw,message] of [["column-0","c1","集計軸の列が重複"],["row-1","c1","集計軸の列が重複"],["value-3","c5","集計値・方法・比率"]]){
      if(key==="value-3")await p("aggregate-3").selectOption("sum");
      await p(key).selectOption(raw);await button("集計を反映").click();await p("status").filter({hasText:message}).waitFor();
      assert.equal(await p(key).inputValue(),raw);assert.equal(await p(key).getAttribute("aria-invalid"),"true");
      assert.equal(await p(key).evaluate(e=>document.activeElement===e),true,"[pivot-axis-metric-focus]");assert.deepEqual(formWrites,[]);assert.equal(await page.locator("#native-book").inputValue(),rawBook);
      await p(key).selectOption("");
    }
    for(const [value,message] of [["","A1形式"],["Z99","存在しません"]]){
      await p("destination").fill(value);await button("集計を反映").click();await p("status").filter({hasText:message}).waitFor();
      assert.equal(await p("destination").inputValue(),value);assert.equal(await p("destination").getAttribute("aria-invalid"),"true");assert.equal(await p("destination").evaluate(e=>document.activeElement===e),true,"[pivot-destination-focus]");assert.deepEqual(formWrites,[]);assert.equal(await page.locator("#native-book").inputValue(),rawBook);
    }
    // 同じ公開明細で、非数値の集計と行・列総計比を独立した期待値に照合する。
    await p("destination").fill("A9");
    const metricRow=label=>p("preview").locator("tbody tr").filter({has:page.getByRole("cell",{name:label,exact:true})});
    async function metric(i,col,method,ratio="none"){
      await p("value-"+i).selectOption(col);await p("aggregate-"+i).selectOption(method);await p("ratio-"+i).selectOption(ratio);
    }
    for(const [i,col,method,ratio] of [[0,"c5","count_numbers"],[1,"c5","min"],[2,"c5","max"],[3,"c2","count_numbers"],[4,"c2","average"],[5,"c2","sum","row"]])await metric(i,col,method,ratio);
    await button("集計を更新・プレビュー").click();
    assert.deepEqual(await metricRow("営業").locator("summary").allTextContents(),["2","1000","2500","0","空欄","#DIV/0!"]);
    assert.deepEqual(await metricRow("総務").locator("summary").allTextContents(),["1","3000","3000","0","空欄","#DIV/0!"]);
    assert.deepEqual(await metricRow("総計").locator("summary").allTextContents(),["3","1000","3000","0","空欄","#DIV/0!"]);
    await metricRow("営業").locator("summary").nth(1).click();
    assert.match(await metricRow("営業").innerText(),/根拠明細 2件/);
    assert.deepEqual(formWrites,[]);assert.equal(await page.locator("#native-book").inputValue(),rawBook);
    for(let i=2;i<6;i++)await metric(i,"","sum");
    await metric(0,"c5","sum","row");await metric(1,"c5","sum","column");
    await p("column-0").selectOption("c2");
    await button("集計を更新・プレビュー").click();
    assert.deepEqual(await metricRow("営業").locator("summary").allTextContents(),["28.57%","100.00%","71.43%","100.00%","該当なし","該当なし","100.00%","53.85%"]);
    assert.deepEqual(await metricRow("総務").locator("summary").allTextContents(),["該当なし","該当なし","該当なし","該当なし","100.00%","100.00%","100.00%","46.15%"]);
    assert.deepEqual(await metricRow("総計").locator("summary").allTextContents(),["15.38%","100.00%","38.46%","100.00%","46.15%","100.00%","100.00%","100.00%"]);
    assert.deepEqual(formWrites,[]);assert.equal(await page.locator("#native-book").inputValue(),rawBook);
    await p("column-0").selectOption("");
    for(const [i,method] of [[0,"sum"],[1,"count"],[2,"average"]])await metric(i,"c5",method);
    assert.deepEqual((await api(resource,"GET",undefined,writer)).spreadsheet,initial.spreadsheet);
    await p("destination").fill("A9");await button("集計を更新・プレビュー").click();const preview=p("preview");
    assert.equal(await p("destination").getAttribute("aria-invalid"),null);assert.equal(await p("value-0").getAttribute("aria-invalid"),null);
    assert.match(await preview.innerText(),/集計 3 \/ 全 3件/);const sales=preview.locator("tbody tr").filter({has:page.getByRole("cell",{name:"営業",exact:true})});
    assert.deepEqual(await sales.locator("summary").allTextContents(),["3500","2","1750"]);
    await sales.locator("summary").first().click();assert.match(await sales.innerText(),/根拠明細 2件/);
    if(mobile)await capture(page,"native-pivot-basis-320",sales.getByText("根拠明細 2件",{exact:true}).first());else await capture(page,"native-pivot-basis",sales.getByText("根拠明細 2件",{exact:true}).first());
    await button("集計を反映").click();assert.match(await p("status").innerText(),/集計定義を反映/);
    const pivotId=await p("existing").inputValue();assert.ok(pivotId);
    const cell=(r,c)=>page.locator(`#grid-scroll [data-grid-row="${r}"][data-grid-column="${c}"]`);
    assert.equal(await cell(9,1).innerText(),"3500");assert.equal(await cell(9,1).getAttribute("aria-readonly"),"true");
    if(mobile)await capture(page,"native-pivot-readonly-320",cell(9,1));else await capture(page,"native-pivot-readonly",cell(9,1));
    await p("column-0").selectOption("c3");await p("column-group-0").selectOption("month");
    await button("集計を更新・プレビュー").click();assert.match(await preview.innerText(),/2024-01/);
    if(mobile)await capture(page,"native-pivot-month-320",preview.locator("th").filter({hasText:"2024-01"}).first());else await capture(page,"native-pivot-month",preview.locator("th").filter({hasText:"2024-01"}).first());
    await p("row-depth").selectOption("0");await button("集計を更新・プレビュー").click();assert.equal(await preview.locator("tbody tr").count(),1);
    await p("row-depth").selectOption("3");await p("column-0").selectOption("");
    await p("filter-col-0").selectOption("c3");await p("filter-mode-0").selectOption("contains");
    const beforeFilter=await preview.innerText(),beforeSaved=await p("saved").innerText();
    const invalidPivotFilter=async(key,raw,message)=>{
      const field=p(key);await field.fill(raw);await button("集計を反映").click();await p("status").filter({hasText:message}).waitFor();
      assert.equal(await field.getAttribute("aria-invalid"),"true");assert.equal(await field.evaluate(e=>document.activeElement===e),true,"[pivot-filter-value-focus]");assert.equal(await field.inputValue(),raw);
      assert.equal(await preview.innerText(),beforeFilter);assert.equal(await p("saved").innerText(),beforeSaved);assert.deepEqual(formWrites,[]);
    };
    assert.equal(await p("filter-low-0").getAttribute("aria-required"),"true");assert.equal(await p("filter-text-required-0").isVisible(),true);
    await invalidPivotFilter("filter-low-0","","部分一致の文字列");
    await p("filter-mode-0").selectOption("date");assert.equal(await p("filter-low-0").getAttribute("aria-required"),null);assert.equal(await p("filter-bounds-required-0").isVisible(),true);
    await p("filter-high-0").fill("");await invalidPivotFilter("filter-low-0","","下限または上限");
    await invalidPivotFilter("filter-low-0","2026/01/01","日付は");await p("filter-low-0").fill("2025-01-01");
    await invalidPivotFilter("filter-high-0","2024-01-01","下限を上限以下");await p("filter-high-0").fill("");
    await p("filter-mode-0").selectOption("date");await p("filter-low-0").fill("2025-01-01");
    await button("集計を更新・プレビュー").click();assert.match(await preview.innerText(),/集計 0 \/ 全 3件/);assert.match(await preview.innerText(),/該当なし/);
    if(mobile)await capture(page,"native-pivot-empty-320",preview.getByRole("status"));else await capture(page,"native-pivot-empty",preview.getByRole("status"));
    assert.equal(await p("filter-low-0").getAttribute("aria-invalid"),null);assert.equal(await p("filter-high-0").getAttribute("aria-invalid"),null);
    await p("filter-col-0").selectOption("");assert.equal(await p("filter-bounds-required-0").isVisible(),false);
    // 出力先の重複で候補のみ拒否、既存集計と明細は残る。
    await p("destination").fill("A1");await button("集計を更新・プレビュー").click();assert.match(await p("status").innerText(),/重なります/);assert.equal(await cell(0,0).innerText(),"部署");
    if(mobile)await capture(page,"native-pivot-collision-320",p("status"));else await capture(page,"native-pivot-collision",p("status"));
    await p("destination").fill("A9");await p("scope").selectOption("visible");await button("集計を反映").click();
    // 明細側の営業絞り込みが集計の表示行へ反映される。
    await dialog.getByText("明細テーブル・並べ替え・絞り込み",{exact:true}).click();
    await page.locator("#grid-table-filter-column").selectOption("c1");await page.locator("#grid-table-filter-mode").selectOption("values");
    await page.locator("#grid-table-filter-values").getByRole("checkbox",{name:/text: 営業/}).check();await button("絞り込みを適用").click();
    assert.match(await p("saved").innerText(),/集計 2 \/ 全 3件/);
    if(mobile)await capture(page,"native-pivot-visible-320",p("saved").getByRole("status"));else await capture(page,"native-pivot-visible",p("saved").getByRole("status"));
    await button("本文へ反映して戻る").click();assert.equal(await body.inputValue(),original);
    const pending=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");await button("下書きを保存").click();assert.equal((await pending).status(),200);assert.deepEqual(formWrites,[origin+"api/"+resource+"/personal-draft"]);
    const draft=(await api(resource+"/personal-draft","GET",undefined,writer)).draft;assert.equal(draft.spreadsheet.tables[0].sheets[0].pivot_views[0].id,pivotId);assert.equal(draft.spreadsheet.tables[0].sheets[0].pivot_views[0].table,"details");
    assert.deepEqual((await api(resource,"GET",undefined,writer)).spreadsheet,initial.spreadsheet);
    await coverage.checkpoint("pivot-"+width+"-edited",page);
    await page.reload();await button("自分の作業を読み込む").click();await button("整形編集").click();
    const inline=page.locator('#rich-body [data-inline-row="9"][data-inline-column="1"]');
    assert.equal(await inline.innerText(),"3500");
    if(mobile)await capture(page,"native-pivot-draft-320",inline);else await capture(page,"native-pivot-draft",inline);
    {
      await button("公開へ").click();const published=page.waitForResponse(r=>r.url().endsWith("/revisions")&&r.request().method()==="POST");await button("即時公開する").click();assert.equal((await published).status(),201);
      const publicBook=(await api(resource,"GET",undefined,writer)).spreadsheet;assert.deepEqual(publicBook,draft.spreadsheet);
      const reader=await context.newPage(),writes=[];reader.on("pageerror",e=>errors.push(e.message));reader.on("request",r=>{if(r.url().includes("/api/documents/")&&r.method()!=="GET")writes.push(r.url())});
      await reader.goto(origin+"#/documents/"+doc.id);
      const shown=reader.locator('.native-table [data-native-row="9"][data-native-column="1"]');await shown.waitFor({timeout:60000});assert.equal(await shown.innerText(),"3500");
      await reader.getByText("明細テーブル・並べ替え・絞り込み",{exact:true}).click();await reader.getByRole("button",{name:"すべての絞り込みを解除",exact:true}).click();
      assert.equal(await reader.locator('.native-table [data-native-row="11"][data-native-column="1"]').innerText(),"6500");
      const total=reader.locator('.native-table [data-native-row="11"][data-native-column="1"]');
      if(mobile)await capture(reader,"native-pivot-reader-clear-320",total);else await capture(reader,"native-pivot-reader-clear",total);
      assert.deepEqual(writes,[]);assert.deepEqual((await api(resource)).spreadsheet,publicBook);
      await coverage.checkpoint("pivot-"+width+"-reader",reader);
      await reader.reload();await shown.waitFor({timeout:60000});await reader.waitForLoadState("networkidle",{timeout:15000});assert.equal(await shown.innerText(),"3500");
      await coverage.checkpoint("pivot-"+width+"-reader-reloaded",reader);
      await reader.close();
    }
    // 別の合成原本を使い、範囲を直接指定した集計で集計元削除と復元を観測する。
    const second=await api("documents","POST",{project:group.id,request_access:true},writer),secondResource="documents/"+second.id,secondId=second.id+"/data";
    const sourceBook=structuredClone(book);sourceBook.document=second.id;sourceBook.placements[0].table=secondId;sourceBook.tables[0].id=secondId;delete sourceBook.tables[0].sheets[0].data_tables;
    const sourceSections=[{heading:"帳票",text:"前\n<!--表計算:"+secondId+"-->\n後"}];
    await api(secondResource+"/revisions","POST",{expected:second.sequence,title:"集計元の削除 "+width,sections:sourceSections,spreadsheet:sourceBook},writer);
    const sourcePage=await context.newPage();sourcePage.on("pageerror",error=>errors.push(error.message));await sourcePage.goto(origin+"#/workspace/"+second.id);
    const sourceButton=n=>sourcePage.getByRole("button",{name:n,exact:true});
    await sourcePage.locator("#body").waitFor({timeout:60000});await sourceButton("整形編集").click();await sourceButton("表を拡大表示").click();
    const sourceDialog=sourcePage.locator("#native-grid-dialog"),sourceCell=(r,c)=>sourcePage.locator(`#grid-scroll [data-grid-row="${r}"][data-grid-column="${c}"]`);
    if(mobile)await sourceCell(0,0).tap();else await sourceCell(0,0).click();
    if(mobile){await sourceButton("タッチ範囲の終点を選択").tap();await sourceCell(3,4).tap()}else await sourceCell(3,4).click({modifiers:["Shift"]});
    await sourceDialog.getByText("ピボットテーブル",{exact:true}).click();
    const sp=key=>sourcePage.locator("#grid-pivot-"+key);
    await sp("named").selectOption("");await sourceButton("集計元を指定").click();assert.match(await sp("source-label").innerText(),/A1:E4/);
    await sp("destination").fill("A9");await sp("row-0").selectOption("c1");await sp("value-0").selectOption("c5");await sp("aggregate-0").selectOption("sum");await sourceButton("集計を反映").click();
    const keptId=await sp("existing").inputValue();assert.ok(keptId);assert.match(await sp("saved").innerText(),/3500/);
    if(mobile)await sourceCell(0,4).tap();else await sourceCell(0,4).click();await sourceDialog.getByText("列の操作",{exact:true}).click();sourcePage.once("dialog",d=>d.accept());await sourceButton("列を削除").click();
    const alert=sp("saved").getByRole("alert");assert.ok((await alert.innerText()).trim());assert.equal(await sp("existing").inputValue(),keptId);
    if(mobile)await capture(sourcePage,"native-pivot-source-deleted-320",alert);else await capture(sourcePage,"native-pivot-source-deleted",alert);
    await sourceButton("行列・セルの操作を元に戻す").click();assert.equal(await sp("saved").getByRole("alert").count(),0);assert.match(await sp("saved").innerText(),/3500/);
    if(mobile)await capture(sourcePage,"native-pivot-source-restored-320",sp("saved").getByRole("status"));else await capture(sourcePage,"native-pivot-source-restored",sp("saved").getByRole("status"));
    await coverage.checkpoint("pivot-"+width+"-source-restore",sourcePage);
    await sourcePage.close();
    await coverage.checkpoint("pivot-"+width+"-final",page);
    return "pivot-"+width;
  }finally{await context.close()}
};
