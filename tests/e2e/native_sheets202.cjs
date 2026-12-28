const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
module.exports=async function nativeSheets202(browser,origin,width,external,errors,capture=async()=>{}){
  const mobile=width!==1280,context=await browser.newContext({locale:"ja-JP",viewport:{width,height:mobile?844:1000},isMobile:mobile,hasTouch:mobile});
  try{
    await coverage.route(context,origin,external);
    const owner={Authorization:"Bearer browser-fixture"},writer={Authorization:"Bearer editor-fixture"},reviewer={Authorization:"Bearer review-fixture"},reader={Authorization:"Bearer reader-fixture"};
    async function request(resource,method="GET",data,headers=owner){return context.request.fetch(origin+"api/"+resource,{method,data,headers})}
    async function api(resource,method="GET",data,headers=owner){const r=await request(resource,method,data,headers);assert.ok(r.ok(),resource+" "+r.status()+" "+await r.text());return r.json()}
    const groupData={kind:"プロジェクト",name:"複数シート202 "+width,leaders:["reviewer"],members:["writer"]};
    const group=await api("groups","POST",groupData),doc=await api("documents","POST",{project:group.id,steps:["project_leader"]},writer),resource="documents/"+doc.id,id=doc.id+"/sheets";
    const title="複数シート202 "+width,sections=[{heading:"帳票",text:"前\n<!--表計算:"+id+"-->\n後"}];
    const cells=[];
    for(const [r,c,value] of [[1,1,"分類"],[1,2,"金額"],[2,1,"営業"],[2,2,10],[3,1,"総務"],[3,2,20]])cells.push({row:"r"+r,column:"c"+c,input:{kind:typeof value==="number"?"number":"text",value}});
    const book={format_version:1,document:doc.id,placements:[{section:1,table:id}],tables:[{id,name:"集計帳票",sheets:[{
      id:"source",name:"明細 1",rows:Array.from({length:12},(_,i)=>({id:"r"+(i+1)})),columns:Array.from({length:6},(_,i)=>({id:"c"+(i+1)})),cells,data_tables:[{id:"details",name:"明細 範囲",range:{first_row:"r1",last_row:"r3",first_column:"c1",last_column:"c2"},filters:[]}]
    }]}]};
    const first=await api(resource+"/revisions","POST",{expected:doc.sequence,title,sections,spreadsheet:book},writer);
    const initial=await api(resource+"/votes","POST",{revision:first.draft,expected:first.sequence,accept:true},reviewer),old=await api(resource,"GET",undefined,reader);
    const page=await context.newPage();page.on("pageerror",e=>errors.push(e.message));page.on("console",msg=>{if(msg.type()==="error")console.error(width,msg.text())});
    await page.addInitScript(()=>localStorage.setItem("access","editor-fixture"));await page.goto(origin+"#/workspace/"+doc.id);
    const button=n=>page.getByRole("button",{name:n,exact:true}),body=page.locator("#body");await body.waitFor({timeout:60000});
    const original=await body.inputValue();await button("整形編集").click();await button("表を拡大表示").click();
    const dialog=page.locator("#native-grid-dialog"),tabs=page.locator("#grid-sheet-tabs"),grid=page.locator("#grid-scroll"),cell=(r,c)=>grid.locator('[data-grid-row="'+r+'"][data-grid-column="'+c+'"]'),msg=page.locator("#grid-message");
    const click=async(r,c)=>mobile?cell(r,c).tap():cell(r,c).click();
    const tab=async(n)=>mobile?tabs.getByRole("button",{name:n,exact:true}).tap():tabs.getByRole("button",{name:n,exact:true}).click();
    await dialog.getByText("シートの管理",{exact:true}).click();await click(2,1);
    const edits=[];page.on("request",r=>{if(r.url().startsWith(origin+"api/")&&["POST","PUT","PATCH","DELETE"].includes(r.method()))edits.push(r.url())});
    const sheetName=page.locator("#grid-sheet-name"),rowCount=page.locator("#grid-sheet-rows"),colCount=page.locator("#grid-sheet-columns"),addSheet=button("シートを追加");
    for(const field of [sheetName,rowCount,colCount]){
      const id=await field.getAttribute("id");assert.equal(await dialog.locator('label[for="'+id+'"] .required').isVisible(),true);
      assert.equal(await field.getAttribute("aria-required"),"true");assert.equal(await field.getAttribute("required"),null);
    }
    await rowCount.fill("8");await colCount.fill("4");const oldTabs=await tabs.getByRole("button").allTextContents();
    for(const name of ["","あ".repeat(201)," 明細 1 "]){
      await sheetName.fill(name);await addSheet.click();assert.match(await msg.innerText(),/1〜200文字/);
      assert.equal(await sheetName.inputValue(),name);assert.deepEqual(await tabs.getByRole("button").allTextContents(),oldTabs);assert.equal(edits.length,0);
      assert.equal(await sheetName.getAttribute("aria-invalid"),"true");assert.equal(await sheetName.evaluate(e=>document.activeElement===e),true,"[sheet-name-action-focus]");
    }
    await sheetName.fill("集計 2");
    for(const [field,correct,values] of [[rowCount,"8",["","0","1001"]],[colCount,"4",["","0","101"]]]){
      for(const value of values){await field.fill(value);await addSheet.click();assert.match(await msg.innerText(),/行列数/);assert.equal(await field.inputValue(),value);assert.equal(await sheetName.inputValue(),"集計 2");assert.deepEqual(await tabs.getByRole("button").allTextContents(),oldTabs);assert.equal(edits.length,0);
        assert.equal(await field.getAttribute("aria-invalid"),"true");assert.equal(await field.evaluate(e=>document.activeElement===e),true,"[sheet-axis-action-focus]")}
      await field.fill(correct);
    }
    assert.equal(await cell(2,1).getAttribute("aria-selected"),"true");
    assert.deepEqual((await api(resource,"GET",undefined,reader)).spreadsheet,old.spreadsheet);
    const maxSheetName="あ".repeat(200);await sheetName.fill(maxSheetName);await rowCount.fill("8");await colCount.fill("4");await addSheet.click();
    assert.equal(await tabs.getByRole("button",{name:maxSheetName,exact:true}).count(),1);
    for(const field of [sheetName,rowCount,colCount])assert.equal(await field.getAttribute("aria-invalid"),null);
    await sheetName.fill("明細 1");await button("シート名を変更").click();
    assert.match(await msg.innerText(),/1〜200文字/);assert.equal(await sheetName.getAttribute("aria-invalid"),"true");assert.equal(await sheetName.evaluate(e=>document.activeElement===e),true);
    assert.equal(await sheetName.inputValue(),"明細 1");assert.equal(await tabs.getByRole("button",{name:maxSheetName,exact:true}).count(),1);assert.deepEqual(edits,[]);
    await sheetName.fill("集計 2");await button("シート名を変更").click();
    assert.equal(await tabs.getByRole("button",{name:maxSheetName,exact:true}).count(),0);
    assert.equal(await tabs.getByRole("button").count(),2);await tab("明細 1");assert.equal(await cell(2,1).getAttribute("aria-selected"),"true");await tab("集計 2");
    await coverage.checkpoint("sheets-"+width+"-add",page);
    if(mobile)await capture(page,"native-sheets-add-320",tabs);else await capture(page,"native-sheets-add",tabs);
    await click(0,0);await dialog.getByText("数式バー",{exact:true}).click();
    await page.locator("#grid-cross-sheet").selectOption("source");
    const address=page.locator("#grid-cross-address"),formulaBar=page.locator("#grid-formula-text"),addressMarker=page.locator("#grid-cross-address-required");
    assert.equal(await addressMarker.isVisible(),true);assert.equal(await address.getAttribute("aria-required"),"true");assert.equal(await address.getAttribute("required"),null);
    const originalFormula=await formulaBar.inputValue();
    for(const bad of ["","Z99","A1:B2:C3"]){
      await address.fill(bad);await button("別シートの参照を挿入").click();assert.match(await msg.innerText(),/参照|範囲/);
      assert.equal(await address.inputValue(),bad);assert.equal(await address.getAttribute("aria-invalid"),"true");assert.equal(await address.evaluate(e=>document.activeElement===e),true,"[cross-address-focus]");
      assert.equal(await formulaBar.inputValue(),originalFormula);assert.equal(await cell(0,0).innerText(),"");assert.deepEqual(edits,[]);
    }
    await page.locator("#grid-cross-address").fill("B2");await button("別シートの参照を挿入").click();assert.equal(await address.getAttribute("aria-invalid"),null);
    assert.equal(await page.locator("#grid-formula-text").inputValue(),"='明細 1'!B2");
    if(mobile)await capture(page,"native-sheets-cell-reference-320",page.locator("#grid-formula-text"));else await capture(page,"native-sheets-cell-reference",page.locator("#grid-formula-text"));await button("数式を確定").click();assert.equal(await cell(0,0).innerText(),"10");
    await click(0,1);await page.locator("#grid-cross-sheet").selectOption("source");
    await address.fill("");await button("別シートの参照を挿入").click();assert.equal(await address.getAttribute("aria-invalid"),"true");
    await page.locator("#grid-cross-named").selectOption("details");assert.equal(await addressMarker.isVisible(),false);assert.equal(await address.getAttribute("aria-required"),null);assert.equal(await address.getAttribute("aria-invalid"),null);assert.equal(await address.inputValue(),"");assert.deepEqual(edits,[]);
    await page.locator("#grid-formula-text").fill("=SUM()");await page.locator("#grid-formula-text").evaluate(e=>e.setSelectionRange(5,5));
    await button("別シートの参照を挿入").click();assert.equal(await page.locator("#grid-formula-text").inputValue(),"=SUM('明細 1'!'明細 範囲')");
    if(mobile)await capture(page,"native-sheets-named-reference-320",page.locator("#grid-formula-text"));else await capture(page,"native-sheets-named-reference",page.locator("#grid-formula-text"));await button("数式を確定").click();assert.equal(await cell(0,1).innerText(),"30");
    await tab("明細 1");await page.locator("#grid-sheet-name").fill("売上 '明細");await button("シート名を変更").click();
    await tab("集計 2");assert.equal(await cell(0,1).innerText(),"30");await click(0,1);assert.equal(await page.locator("#grid-formula-text").inputValue(),"=SUM('売上 ''明細'!'明細 範囲')");
    // 名前付き明細の構造は変えず、集計シートの参照元セル変更を明細の範囲外セルから検証する。
    const structuralBook=await page.locator("#native-book").inputValue(),structuralDraft=await api(resource+"/personal-draft","GET",undefined,writer);
    const structuralWrites=edits.slice(),structuralBar=page.locator("#grid-formula-text");
    await tab("売上 '明細");await click(0,3);
    assert.equal(await cell(0,3).innerText(),"");
    await structuralBar.fill("='集計 2'!$A$1");await button("数式を確定").click();
    assert.equal(await cell(0,3).innerText(),"10");
    await tab("集計 2");await click(0,0);
    await dialog.getByText("行の操作",{exact:true}).click();await button("行を挿入").click();
    assert.equal(await cell(0,0).innerText(),"");assert.equal(await cell(1,0).innerText(),"10");
    await tab("売上 '明細");await click(0,3);
    assert.equal(await structuralBar.inputValue(),"='集計 2'!$A$2");
    assert.equal(await cell(0,3).innerText(),"10","[cross-structure-stable-cell]");
    await tab("集計 2");await click(1,0);
    const deleteCrossRow=async accept=>{
      const confirmation=page.waitForEvent("dialog"),clicked=button("行を削除").click();
      const prompt=await confirmation;assert.match(prompt.message(),/行列と値を削除/);
      if(accept)await prompt.accept();else await prompt.dismiss();await clicked;
    };
    await deleteCrossRow(false);assert.equal(await cell(1,0).innerText(),"10");
    await deleteCrossRow(true);
    await tab("売上 '明細");await click(0,3);
    assert.equal(await cell(0,3).innerText(),"#REF!","[cross-structure-deleted-reference]");
    assert.equal(await structuralBar.inputValue(),"=#REF!");
    await tab("集計 2");await button("行列・セルの操作を元に戻す").click();
    assert.equal(await cell(1,0).innerText(),"10");
    await tab("売上 '明細");await click(0,3);
    assert.equal(await structuralBar.inputValue(),"='集計 2'!$A$2");
    assert.equal(await cell(0,3).innerText(),"10","[cross-structure-undo]");
    await tab("集計 2");await button("行列・セルの操作を元に戻す").click();
    await tab("売上 '明細");await click(0,3);
    assert.equal(await structuralBar.inputValue(),"='集計 2'!$A$1");assert.equal(await cell(0,3).innerText(),"10");
    await button("行列・セルの操作を元に戻す").click();
    assert.equal(await cell(0,3).innerText(),"");
    await tab("集計 2");await click(0,0);
    assert.equal(await structuralBar.inputValue(),"='売上 ''明細'!B2");assert.equal(await cell(0,0).innerText(),"10");
    await click(0,1);assert.equal(await structuralBar.inputValue(),"=SUM('売上 ''明細'!'明細 範囲')");assert.equal(await cell(0,1).innerText(),"30");
    assert.equal(await page.locator("#native-book").inputValue(),structuralBook);
    assert.deepEqual(await api(resource+"/personal-draft","GET",undefined,writer),structuralDraft);
    assert.deepEqual((await api(resource,"GET",undefined,reader)).spreadsheet,old.spreadsheet);
    assert.deepEqual(edits,structuralWrites,"[cross-structure-no-write]");
    await coverage.checkpoint("sheets-"+width+"-reference",page);
    await page.locator("#grid-sheet-name").fill("複製");await button("シートを複製").click();await button("シートを左へ").click();
    if(mobile)await capture(page,"native-sheets-reorder-320",tabs);else await capture(page,"native-sheets-reorder",tabs);await button("シートを非表示").click();assert.equal(await tabs.getByRole("button",{name:"複製",exact:true}).count(),0);
    assert.match(await page.locator("#grid-sheet option:checked").innerText(),/複製（非表示）/);
    if(mobile)await capture(page,"native-sheets-hidden-320",page.locator("#grid-sheet"));else await capture(page,"native-sheets-hidden",page.locator("#grid-sheet"));
    await button("シートを再表示").click();await button("シートを削除").click();assert.match(await page.locator("#grid-sheet-remove-impact").innerText(),/複製/);
    if(mobile)await capture(page,"native-sheets-delete-confirm-320",page.locator("#grid-sheet-remove-impact"));else await capture(page,"native-sheets-delete-confirm",page.locator("#grid-sheet-remove-impact"));await button("シート削除を取消").click();assert.equal(await tabs.getByRole("button",{name:"複製",exact:true}).count(),1);
    await button("シートを削除").click();await button("シートの削除を確定").click();assert.equal(await tabs.getByRole("button",{name:"複製",exact:true}).count(),0);
    await tab("集計 2");await button("本文の初期シートに指定").click();
    await coverage.checkpoint("sheets-"+width+"-layout",page);
    if(mobile)await capture(page,"native-sheets-initial-320",page.locator("#grid-sheet-status"));else await capture(page,"native-sheets-initial",page.locator("#grid-sheet-status"));
    await dialog.getByText("ピボットテーブル",{exact:true}).click();const p=key=>page.locator("#grid-pivot-"+key);
    await p("source-sheet").selectOption("source");await p("named").selectOption("");assert.equal(await p("source-range").getAttribute("aria-required"),"true");await p("source-range").fill("Z99:Z100");await button("集計元を指定").click();assert.match(await p("status").innerText(),/範囲|参照/);assert.equal(await p("source-range").inputValue(),"Z99:Z100");assert.equal(await p("source-range").getAttribute("aria-invalid"),"true");assert.equal(await p("source-range").evaluate(e=>document.activeElement===e),true,"[pivot-foreign-range-focus]");
    if(mobile)await capture(page,"native-sheets-pivot-error-320",p("status"));else await capture(page,"native-sheets-pivot-error",p("status"));await p("source-range").fill("A1:B3");await button("集計元を指定").click();await p("named").selectOption("details");assert.equal(await p("source-range").getAttribute("aria-required"),null);assert.equal(await p("source-range").getAttribute("aria-invalid"),null);await button("集計元を指定").click();
    await p("destination").fill("A4");await p("row-0").selectOption("c1");await p("value-0").selectOption("c2");await p("aggregate-0").selectOption("sum");
    const pivotBookBefore=await page.locator("#native-book").inputValue(),pivotWritesBefore=edits.slice();
    const targetSource=(await p("source-sheet").locator("option").filter({hasText:"集計 2"}).getAttribute("value"));
    async function refuseSource(field){
      for(const action of ["集計を更新・プレビュー","集計を反映"]){
        await button(action).click();assert.match(await p("status").innerText(),/集計元を指定/);
        assert.equal(await p(field).getAttribute("aria-invalid"),"true");assert.equal(await p(field).evaluate(e=>document.activeElement===e),true);
        assert.equal(await p("preview").innerText(),"");assert.equal(await page.locator("#native-book").inputValue(),pivotBookBefore);
        assert.deepEqual(edits,pivotWritesBefore,"[pivot-foreign-source-reselect-no-write]");
      }
    }
    assert.ok(targetSource);await p("source-sheet").selectOption(targetSource);await p("source-sheet").selectOption("source");
    await refuseSource("source-sheet");await p("named").selectOption("");await p("source-range").fill("A1:B3");await button("集計元を指定").click();
    await p("source-range").fill("Z99:Z100");await button("集計元を指定").click();assert.match(await p("status").innerText(),/範囲|参照/);
    await refuseSource("source-range");assert.equal(await p("source-range").inputValue(),"Z99:Z100");
    await p("source-range").fill("A1:B3");await refuseSource("source-range");await button("集計元を指定").click();
    await p("named").selectOption("details");await button("集計元を指定").click();
    assert.equal(await p("row-0").inputValue(),"c1");assert.equal(await p("value-0").inputValue(),"c2");
    await button("集計を更新・プレビュー").click();assert.match(await p("preview").innerText(),/30/);
    if(mobile)await capture(page,"native-sheets-pivot-preview-320",p("preview"));else await capture(page,"native-sheets-pivot-preview",p("preview"));await button("集計を反映").click();assert.match(await p("status").innerText(),/集計定義を反映/);
    await coverage.checkpoint("sheets-"+width+"-pivot",page);
    await tab("売上 '明細");await button("シートを削除").click();assert.match(await page.locator("#grid-sheet-remove-impact").innerText(),/集計 2/);await button("シートの削除を確定").click();assert.match(await msg.innerText(),/ピボット|集計/);
    if(mobile)await capture(page,"native-sheets-source-refused-320",msg);else await capture(page,"native-sheets-source-refused",msg);await button("シート削除を取消").click();
    await click(1,1);await button("セルを編集").click();await page.locator("#grid-value-kind").selectOption("number");await page.locator("#grid-value").fill("22");await button("セル入力を確定").click();
    await tab("集計 2");assert.equal(await cell(0,0).innerText(),"22");assert.equal(await cell(0,1).innerText(),"42");assert.match(await p("saved").innerText(),/42/);
    await coverage.checkpoint("sheets-"+width+"-recalc",page);
    if(mobile)await capture(page,"native-sheets-recalculated-320",cell(0,1));else await capture(page,"native-sheets-recalculated",cell(0,1));
    await button("本文へ反映して戻る").click();assert.equal(await body.inputValue(),original);
    const inline=page.locator("#rich-body [data-inline-action='sheet']");assert.equal(await inline.count(),2);
    // 本文内でもシートの選択・未確定入力・キーボード操作は独立して保持し、集計結果を直接書き換えない。
    const inlineBook=JSON.parse(await page.locator("#native-book").inputValue()),inlineWrites=edits.slice();
    const inlineDraft=await api(resource+"/personal-draft","GET",undefined,writer);
    const sourceInline=inline.filter({hasText:"売上 '明細"}),targetInline=inline.filter({hasText:"集計 2"});
    const sourceIndex=await sourceInline.getAttribute("data-inline-index"),targetIndex=await targetInline.getAttribute("data-inline-index");
    assert.notEqual(sourceIndex,targetIndex);
    const inlinePane=index=>page.locator('#rich-body [data-inline-pane="'+index+'"]');
    const sourcePaneInline=inlinePane(sourceIndex),targetPaneInline=inlinePane(targetIndex);
    const inlineCell=(r,c)=>sourcePaneInline.locator('[data-inline-row="'+r+'"][data-inline-column="'+c+'"]');
    const activeInline=(r,c)=>inlineCell(r,c).locator('[data-inline-action="edit"]');
    const inlineStatus=page.locator("#rich-status");
    await sourceInline.click();assert.equal(await sourceInline.getAttribute("aria-pressed"),"true");
    assert.equal(await targetInline.getAttribute("aria-pressed"),"false");
    assert.equal(await sourcePaneInline.isVisible(),true);assert.equal(await targetPaneInline.isVisible(),false);
    await activeInline(1,1).press("F2");const sourceEditor=inlineCell(1,1).locator("textarea");
    assert.equal(await sourceEditor.inputValue(),"22");assert.equal(await sourceEditor.evaluate(e=>document.activeElement===e),true);
    await sourceEditor.fill("99");
    for(const action of [targetInline,button("表を拡大表示")]){
      await action.click();assert.match(await inlineStatus.innerText(),/編集中のセルを確定または取り消し/);
      assert.equal(await sourceEditor.inputValue(),"99");assert.equal(await sourcePaneInline.isVisible(),true);
      assert.equal(await page.locator("#native-grid-dialog").isVisible(),false);
      assert.equal(await targetInline.getAttribute("aria-pressed"),"false");
      assert.deepEqual(JSON.parse(await page.locator("#native-book").inputValue()),inlineBook);
      assert.deepEqual(edits,inlineWrites);
    }
    await sourceEditor.press("Escape");assert.equal(await activeInline(1,1).innerText(),"22");
    assert.match(await inlineStatus.innerText(),/セル入力を取り消しました/);
    for(const [r,c,key,nextR,nextC] of [[1,1,"ArrowRight",1,2],[1,2,"ArrowLeft",1,1],[1,1,"ArrowDown",2,1],[2,1,"ArrowUp",1,1]]){
      await activeInline(r,c).press(key);assert.equal(await inlineCell(nextR,nextC).getAttribute("aria-selected"),"true");
      assert.equal(await activeInline(nextR,nextC).evaluate(e=>document.activeElement===e),true);
    }
    for(const [key,nextC] of [["Tab",2],["Shift+Tab",0]]){
      await activeInline(1,1).press("F2");assert.equal(await sourceEditor.inputValue(),"22");
      await sourceEditor.press(key);assert.equal(await inlineCell(1,nextC).getAttribute("aria-selected"),"true");
      assert.equal(await activeInline(1,nextC).evaluate(e=>document.activeElement===e),true);
      await activeInline(1,nextC).press(nextC===2?"ArrowLeft":"ArrowRight");
    }
    // 元のシートに再切替した際にも選択を復元し、ピボット集計のF2直接編集は拒否する。
    await targetInline.click();assert.equal(await targetPaneInline.isVisible(),true);assert.equal(await sourcePaneInline.isVisible(),false);
    const pivotOutput=targetPaneInline.locator("[data-pivot-output]").first();
    assert.equal(await pivotOutput.getAttribute("aria-readonly"),"true");
    await pivotOutput.press("F2");assert.match(await inlineStatus.innerText(),/ピボットの集計結果は直接変更できません/);
    assert.equal(await pivotOutput.locator("textarea").count(),0);
    await sourceInline.click();assert.equal(await inlineCell(1,1).getAttribute("aria-selected"),"true","[inline-sheet-selection-restored]");
    assert.equal(await activeInline(1,1).innerText(),"22");
    assert.deepEqual(JSON.parse(await page.locator("#native-book").inputValue()),inlineBook,"[inline-typed-book-preserved]");
    assert.deepEqual(await api(resource+"/personal-draft","GET",undefined,writer),inlineDraft);
    assert.deepEqual((await api(resource,"GET",undefined,reader)).spreadsheet,old.spreadsheet);
    assert.equal(await body.inputValue(),original);assert.deepEqual(edits,inlineWrites,"[inline-keyboard-no-write]");
    await targetInline.click();
    await button("Markdown原文").click();await body.evaluate(el=>el.setSelectionRange(el.value.length,el.value.length));
    await page.getByText("グラフの挿入・編集",{exact:true}).click();
    const c=key=>page.locator("#native-chart-"+key),targetSheet=await c("sheet").locator("option").filter({hasText:"集計 2"}).getAttribute("value");
    assert.ok(targetSheet);
    await c("sheet").selectOption(targetSheet);
    const pivotValue=await c("source").locator('option[value^="pivot:"]').getAttribute("value");
    assert.ok(pivotValue);await c("source").selectOption(pivotValue);await button("参照する項目を更新").click();
    await c("category").selectOption("p:label");const pivotSeries=await c("series-0").locator('option[value^="p:"]').last().getAttribute("value");
    assert.ok(pivotSeries);await c("series-0").selectOption(pivotSeries);await c("name-0").fill("別シートの集計");await c("title").fill("別シートピボット");await c("alt").fill("営業22・総務20の集計");
    await button("グラフをプレビュー").click();
    assert.deepEqual(await c("preview").locator("svg rect[data-chart-mark]").allTextContents(),["別シートの集計 / 営業: 22","別シートの集計 / 総務: 20"]);
    if(mobile)await capture(page,"native-sheets-pivot-chart-320",c("preview").locator("svg"));else await capture(page,"native-sheets-pivot-chart",c("preview").locator("svg"));
    await button("グラフを本文へ反映").click();const firstChart=await c("existing").inputValue();assert.ok(firstChart,await c("status").innerText());
    await body.evaluate(el=>el.setSelectionRange(el.value.length,el.value.length));await c("existing").selectOption("");await c("sheet").selectOption("source");await c("source").selectOption("named:details");await button("参照する項目を更新").click();await c("category").selectOption("c1");await c("series-0").selectOption("c2");await c("name-0").fill("元の明細");await c("title").fill("別シート明細");await c("alt").fill("名前付き明細を読む");
    await button("グラフをプレビュー").click();assert.deepEqual(await c("preview").locator("svg rect[data-chart-mark]").allTextContents(),["元の明細 / 営業: 22","元の明細 / 総務: 20"]);
    if(mobile)await capture(page,"native-sheets-source-chart-320",c("preview").locator("svg"));else await capture(page,"native-sheets-source-chart",c("preview").locator("svg"));
    await button("グラフを本文へ反映").click();const secondChart=await c("existing").inputValue();assert.ok(secondChart,await c("status").innerText());assert.notEqual(firstChart,secondChart);
    assert.equal((await body.inputValue()).match(/<!--表計算:/g).length,1);
    assert.equal((await body.inputValue()).match(/<!--グラフ:/g).length,2);
    assert.match(await body.inputValue(),/前/);assert.match(await body.inputValue(),/後/);
    await coverage.checkpoint("sheets-"+width+"-chart",page);

    const saved=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");await button("下書きを保存").click();assert.equal((await saved).status(),200);
    const draft=(await api(resource+"/personal-draft","GET",undefined,writer)).draft,next=draft.spreadsheet.tables[0],target=next.sheets.find(s=>s.name==="集計 2");
    assert.equal(next.initial_sheet,target.id);assert.equal(next.removed_sheets.length,1);assert.equal(target.cells[1].result.value,42);assert.equal(target.pivot_views[0].source_sheet,"source");assert.equal(target.pivot_views[0].table,"details");assert.equal(edits.filter(url=>url.endsWith("/personal-draft")).length,1);
    const charts=draft.spreadsheet.chart_views;assert.equal(charts.length,2);assert.equal(charts.find(x=>x.id===firstChart).sheet,target.id);assert.equal(charts.find(x=>x.id===firstChart).pivot,target.pivot_views[0].id);assert.equal(charts.find(x=>x.id===secondChart).sheet,"source");assert.equal(charts.find(x=>x.id===secondChart).named,"details");assert.equal(next.sheets.find(x=>x.id==="source").cells.find(x=>x.row==="r2"&&x.column==="c2").input.value,22);
    assert.deepEqual((await api(resource,"GET",undefined,reader)).spreadsheet,old.spreadsheet);
    await button("公開申請へ").click();const submitted=page.waitForResponse(r=>r.url().endsWith("/revisions")&&r.request().method()==="POST");await button("申請する").click();const response=await submitted;assert.equal(response.status(),201,await response.text());const pending=await response.json();
    assert.equal((await api(resource,"GET",undefined,reader)).id,initial.published);
    const approved=await api(resource+"/votes","POST",{revision:pending.draft,expected:pending.sequence,accept:true},reviewer);
    assert.deepEqual((await api(resource,"GET",undefined,reader)).spreadsheet,draft.spreadsheet);
    await coverage.checkpoint("sheets-"+width+"-submitted",page);
    await page.close();const reading=await context.newPage();reading.on("pageerror",e=>errors.push(e.message));await reading.addInitScript(()=>localStorage.setItem("access","reader-fixture"));await reading.goto(origin+"#document/"+doc.id);
    const pane=reading.locator('[data-reader-sheet-view="'+target.id+'"]');await pane.waitFor({timeout:60000});assert.equal(await pane.locator('[data-native-row="0"][data-native-column="1"]').innerText(),"42");
    if(mobile)await capture(reading,"native-sheets-reader-initial-320",pane.locator('[data-native-row="0"][data-native-column="1"]'));else await capture(reading,"native-sheets-reader-initial",pane.locator('[data-native-row="0"][data-native-column="1"]'));
    const publicChart=reading.locator('[data-chart-id="'+firstChart+'"]');assert.match(await publicChart.locator("table").innerText(),/22/);assert.match(await reading.locator('[data-chart-id="'+secondChart+'"] table').innerText(),/20/);
    if(mobile)await capture(reading,"native-sheets-reader-chart-320",publicChart.locator("svg"));else await capture(reading,"native-sheets-reader-chart",publicChart.locator("svg"));
    const sourcePane=reading.locator('[data-reader-sheet-view="source"]');assert.equal(await sourcePane.isVisible(),false);await reading.locator('[data-reader-sheet-tab="source"]').click();assert.equal(await sourcePane.isVisible(),true);assert.equal(await pane.isVisible(),false);
    assert.equal(await sourcePane.locator('[data-native-row="1"][data-native-column="1"]').innerText(),"22");
    if(mobile)await capture(reading,"native-sheets-reader-source-320",sourcePane.locator('[data-native-row="1"][data-native-column="1"]'));else await capture(reading,"native-sheets-reader-source",sourcePane.locator('[data-native-row="1"][data-native-column="1"]'));
    const published=await api(resource,"GET",undefined,reader);const sameSections=published.sections.map(({heading,text})=>({heading,text}));
    // Independent 9→10→11-sheet boundary; the existing multi-sheet journey is not modified.
    const boundary=await api("documents","POST",{project:group.id,steps:["project_leader"]},writer);
    const path="documents/"+boundary.id,boundaryTable=boundary.id+"/limit",boundaryTitle="シート数境界 "+width;
    const boundarySheets=Array.from({length:9},(_,i)=>({id:"limit"+(i+1),name:"境界 "+(i+1),
      rows:[{id:"r1"},{id:"r2"}],columns:[{id:"c1"},{id:"c2"}],
      cells:[{row:"r1",column:"c1",input:{kind:"number",value:i+1}}]}));
    const nineBook={format_version:1,document:boundary.id,placements:[{section:1,table:boundaryTable}],
      tables:[{id:boundaryTable,name:"シート数境界",layout_version:1,initial_sheet:"limit1",sheets:boundarySheets}]};
    const nineProposal=await api(path+"/revisions","POST",{expected:boundary.sequence,title:boundaryTitle,
      sections:[{heading:"境界",text:"<!--表計算:"+boundaryTable+"-->"}],spreadsheet:nineBook},writer);
    const ninePublished=await api(path+"/votes","POST",{revision:nineProposal.draft,expected:nineProposal.sequence,accept:true},reviewer);
    const publicBefore=await api(path,"GET",undefined,reader);
    assert.equal(publicBefore.id,ninePublished.published);
    assert.equal(publicBefore.spreadsheet.tables[0].sheets.length,9);
    const draftBefore=await api(path+"/personal-draft","GET",undefined,writer);
    const notices=async(headers)=>(await api("messages","GET",undefined,headers)).items.filter(item=>item.target===boundary.id||item.title.includes(boundaryTitle));
    const noticeBefore=[await notices(reviewer),await notices(reader)];
    // A separate writer context cannot inherit the preceding reader tab's localStorage.
    const workBefore=await api(path+"?workspace=true","GET",undefined,writer);
    assert.equal(workBefore.editable,true);
    const limitContext=await browser.newContext({locale:"ja-JP",viewport:{width,height:mobile?844:1000},isMobile:mobile,hasTouch:mobile});
    try{
      await coverage.route(limitContext,origin,external,false);
      const limitPage=await limitContext.newPage();
      limitPage.on("pageerror",e=>errors.push(e.message));
      await limitPage.addInitScript(expectedOrigin=>{if(location.origin===expectedOrigin)localStorage.setItem("access","editor-fixture");},new URL(origin).origin);
      const identity=limitPage.waitForResponse(r=>new URL(r.url()).pathname==="/api/me"&&r.request().method()==="GET");
      await limitPage.goto(origin+"#/workspace/"+boundary.id);
      const me=await identity;
      assert.equal(me.status(),200);
      assert.equal((await me.json()).subject,"writer");
      const action=name=>limitPage.getByRole("button",{name,exact:true}),limitBody=limitPage.locator("#body");
      await limitBody.waitFor({timeout:60000});
      const bodyBefore=await limitBody.inputValue(),bookField=limitPage.locator("#native-book");
      const localBefore=JSON.parse(await bookField.inputValue());
      const mutations=[];
      limitPage.on("request",r=>{if(new URL(r.url()).pathname.startsWith("/api/")&&["POST","PUT","PATCH","DELETE"].includes(r.method()))mutations.push(r)});
      await action("整形編集").click();await action("表を拡大表示").click();
      const limitDialog=limitPage.locator("#native-grid-dialog"),limitTabs=limitPage.locator("#grid-sheet-tabs"),
        name=limitPage.locator("#grid-sheet-name"),limitMessage=limitPage.locator("#grid-message");
      await limitDialog.getByText("シートの管理",{exact:true}).click();
      const tabNames=()=>limitTabs.getByRole("button").allTextContents();
      const expectedNine=boundarySheets.map(sheet=>sheet.name);
      assert.deepEqual(await tabNames(),expectedNine);
      await name.fill("境界 10");await limitPage.locator("#grid-sheet-rows").fill("2");await limitPage.locator("#grid-sheet-columns").fill("2");
      await action("シートを追加").click();
      const ten=await tabNames();assert.deepEqual(ten,[...expectedNine,"境界 10"],"[sheet-cap-ten-add]");
      const active=await limitPage.locator("#grid-sheet").inputValue();
      for(const verb of ["シートを追加","シートを複製"]){
        await name.fill("境界 11");await action(verb).click();
        assert.match(await limitMessage.innerText(),/シート数は1〜10件/,"[sheet-cap-eleven-refused]");
        assert.equal(await name.inputValue(),"境界 11");
        assert.equal(await limitPage.locator("#grid-sheet").inputValue(),active);
        assert.deepEqual(await tabNames(),ten,"[sheet-cap-refusal-keeps-tabs]");
        assert.equal(mutations.length,0,"[sheet-cap-refusal-no-write]");
      }
      const afterRefusal=await api(path,"GET",undefined,reader);
      assert.deepEqual([afterRefusal.id,afterRefusal.spreadsheet],[publicBefore.id,publicBefore.spreadsheet]);
      assert.deepEqual(await api(path+"/personal-draft","GET",undefined,writer),draftBefore);
      assert.deepEqual([await notices(reviewer),await notices(reader)],noticeBefore);
      const decide=async accept=>{
        const confirmation=limitPage.waitForEvent("dialog");
        const clicked=action("表の編集を取消").click();
        const prompt=await confirmation;
        assert.equal(prompt.type(),"confirm");
        assert.match(prompt.message(),/未保存の表編集を取り消しますか/);
        if(accept)await prompt.accept();else await prompt.dismiss();
        await clicked;
      };
      await decide(false);assert.equal(await limitDialog.isVisible(),true);
      assert.deepEqual(await tabNames(),ten,"[sheet-cap-cancel-dismiss-keeps-edit]");
      await decide(true);assert.equal(await limitDialog.isVisible(),false);
      assert.deepEqual(JSON.parse(await bookField.inputValue()),localBefore,"[sheet-cap-cancel-keeps-original]");
      assert.equal(await limitBody.inputValue(),bodyBefore);
      assert.deepEqual(await api(path+"/personal-draft","GET",undefined,writer),draftBefore);
      assert.deepEqual([await notices(reviewer),await notices(reader)],noticeBefore,"[sheet-cap-no-notice]");
      assert.equal(mutations.length,0);
      await action("表を拡大表示").click();
      if(!await name.isVisible())await limitDialog.getByText("シートの管理",{exact:true}).click();
      assert.deepEqual(await tabNames(),expectedNine);
      await limitTabs.getByRole("button",{name:"境界 1",exact:true}).click();
      await name.fill("境界 10");await action("シートを複製").click();
      assert.deepEqual(await tabNames(),["境界 1","境界 10",...expectedNine.slice(1)],"[sheet-cap-ten-duplicate]");
      await action("本文へ反映して戻る").click();
      const localTen=JSON.parse(await bookField.inputValue()).tables[0].sheets;
      assert.equal(localTen.length,10);assert.equal(await limitBody.inputValue(),bodyBefore);
      assert.equal(mutations.length,0);
      const endpoint="**/api/"+path+"/personal-draft";
      let release,intercepted;
      const gate=new Promise(resolve=>{release=resolve}),entered=new Promise(resolve=>{intercepted=resolve});
      const hold=async route=>{
        if(route.request().method()!=="PUT")return route.fallback();
        intercepted();await gate;await route.fallback();
      };
      await limitPage.route(endpoint,hold);
      const save=action("下書きを保存"),saveElement=await save.elementHandle();
      const reply=limitPage.waitForResponse(r=>r.request().method()==="PUT"&&new URL(r.url()).pathname==="/api/"+path+"/personal-draft");
      try{
        await save.click();await Promise.race([entered,reply.then(()=>{throw new Error("保存を保留できませんでした。");})]);
        assert.deepEqual(await saveElement.evaluate(el=>[el.isConnected,el.disabled]),[true,true]);
        await saveElement.evaluate(el=>{el.click();el.click()});
        assert.equal(mutations.length,1,"[sheet-cap-saving-rejects-repeat]");
      }finally{release();}
      const responseAtCap=await reply;assert.equal(responseAtCap.status(),200);
      await limitPage.getByText("下書きを保存しました。",{exact:true}).waitFor();
      await limitPage.unroute(endpoint,hold);
      assert.equal(mutations.length,1,"[sheet-cap-single-draft]");
      const command=responseAtCap.request().postDataJSON();
      assert.deepEqual([command.expected,command.title,command.text],[ninePublished.sequence,boundaryTitle,bodyBefore]);
      assert.deepEqual(command.spreadsheet.tables[0].sheets.map(sheet=>[sheet.id,sheet.name]),localTen.map(sheet=>[sheet.id,sheet.name]));
      const persisted=(await api(path+"/personal-draft","GET",undefined,writer)).draft;
      assert.deepEqual([persisted.expected,persisted.title,persisted.text],[command.expected,command.title,command.text]);
      const stored=persisted.spreadsheet.tables[0].sheets;
      assert.deepEqual(stored.map(sheet=>[sheet.id,sheet.name]),localTen.map(sheet=>[sheet.id,sheet.name]),"[sheet-cap-http-readback]");
      const originalInputs=boundarySheets.map(sheet=>[sheet.id,sheet.name,sheet.cells[0].input]);
      assert.deepEqual(stored.filter(sheet=>sheet.name!=="境界 10").map(sheet=>[sheet.id,sheet.name,sheet.cells[0].input]),originalInputs);
      assert.deepEqual(stored.find(sheet=>sheet.name==="境界 10").cells[0].input,boundarySheets[0].cells[0].input);
      const publicAfter=await api(path,"GET",undefined,reader);
      assert.deepEqual([publicAfter.id,publicAfter.spreadsheet],[publicBefore.id,publicBefore.spreadsheet],"[sheet-cap-public-unchanged]");
      assert.deepEqual([await notices(reviewer),await notices(reader)],noticeBefore,"[sheet-cap-draft-no-notice]");
    }finally{await limitContext.close();}
    await api("groups/"+group.id,"PUT",{...groupData,members:[],expected:group.generation});const revoked=await request(resource+"/revisions","POST",{expected:approved.sequence,title,sections:sameSections,spreadsheet:draft.spreadsheet},writer);assert.equal(revoked.status(),403,await revoked.text());
    assert.deepEqual((await api(resource,"GET",undefined,reader)).spreadsheet,draft.spreadsheet);
    await coverage.checkpoint("sheets-"+width+"-reader",reading);
    await reading.close();return "sheets-"+width;
  }finally{await context.close()}
};
