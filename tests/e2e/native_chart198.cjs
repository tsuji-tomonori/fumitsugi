const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
module.exports=async function nativeChart198(browser,origin,width,external,errors,capture=async()=>{},presentation=[]){
  const mobile=width!==1280;
  const longCategory="長い日本語の品質保証部門選択肢分類名前を確認する";
  const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:mobile?844:1000},isMobile:mobile,hasTouch:mobile});
  try{
    await coverage.route(context,origin,external);
    const owner={Authorization:"Bearer browser-fixture"},writer={Authorization:"Bearer editor-fixture"};
    async function request(resource,method="GET",data,headers=owner){return context.request.fetch(origin+"api/"+resource,{method,headers,data})}
    async function api(resource,method="GET",data,headers=owner){const res=await request(resource,method,data,headers);assert.ok(res.ok(),resource+" "+res.status()+" "+await res.text());return res.json()}
    const groupData={kind:"プロジェクト",name:"グラフ198 "+width,leaders:["browser-user"],members:["writer"]};
    const group=await api("groups","POST",groupData);
    const doc=await api("documents","POST",{project:group.id,request_access:true},writer),resource="documents/"+doc.id,id=doc.id+"/data";
    const cells=["部署","商品","日付","単価","金額"].map((value,i)=>({row:"r1",column:"c"+(i+1),input:{kind:"text",value}}));
    for(const [i,dep,product,day,price] of [[2,"営業",longCategory,"2024-02-29",1000],[3,"総務","C","2024-03-01",3000],[4,"営業","B","2024-01-01",2500]]){
      for(const [col,kind,value] of [[1,"text",dep],[2,"text",product],[3,"date",day],[4,"number",price]])cells.push({row:"r"+i,column:"c"+col,input:{kind,value}});
      cells.push({row:"r"+i,column:"c5",input:{kind:"blank",value:null},formula:"=D"+i+"*1",result:{kind:"number",value:price}});
    }
    // Distinct numeric, text and absent X values exercise scatter inclusion without treating text as zero.
    cells.push({row:"r1",column:"c6",input:{kind:"text",value:"測定値"}},
      {row:"r2",column:"c6",input:{kind:"number",value:10}},
      {row:"r3",column:"c6",input:{kind:"text",value:"未測定"}});
    for(const [c,formula] of [[4,"=SUM(E2:E4)"],[5,"=SUBTOTAL(9,E2:E4)"],[6,"=SUBTOTAL(109,E2:E4)"]])cells.push({row:"r6",column:"c"+c,input:{kind:"blank",value:null},formula,result:{kind:"number",value:6500}});
    const book={format_version:1,document:doc.id,placements:[{section:1,table:id}],tables:[{id,name:"帳票",sheets:[{
      id:"sheet",name:"明細",rows:Array.from({length:24},(_,i)=>({id:"r"+(i+1)})),columns:Array.from({length:18},(_,i)=>({id:"c"+(i+1)})),calculation_version:1,cells,data_tables:[{id:"details",name:"部門明細",range:{first_row:"r1",last_row:"r4",first_column:"c1",last_column:"c5"},filters:[]}],pivot_views:[{id:"pv",source:null,table:"details",destination:{row:"r9",column:"c1"},rows:[{column:"c1",group:"value",direction:"asc"}],columns:[],values:[{column:"c5",aggregate:"sum",ratio:"none"}],filters:[],scope:"all",row_depth:1,column_depth:0}]
    }]}]};
    const sections=[{heading:"帳票",text:"前\n<!--表計算:"+id+"-->\n後"},{heading:"次節",text:"末尾"}];
    await api(resource+"/revisions","POST",{expected:doc.sequence,title:"グラフ198 "+width,sections,spreadsheet:book},writer);
    const initial=await api(resource,"GET",undefined,writer);
    const page=await context.newPage(),formWrites=[];page.on("request",r=>{if(r.url().startsWith(origin+"api/")&&r.method()!=="GET")formWrites.push(r.url())});page.on("pageerror",err=>errors.push(err.message));page.on("console",msg=>{if(msg.type()==="error")console.error(width,msg.text())});
    await page.addInitScript(()=>localStorage.setItem("access","editor-fixture"));await page.goto(origin+"#/workspace/"+doc.id);
    const button=n=>page.getByRole("button",{name:n,exact:true}),body=page.locator("#body");await body.waitFor({timeout:60000});
    const original=await body.inputValue();await body.evaluate(el=>el.setSelectionRange(el.value.indexOf("後")+1,el.value.indexOf("後")+1));
    const c=key=>page.locator("#native-chart-"+key);
    await page.getByText("表計算の挿入・変換",{exact:true}).click();await button("表計算を編集").click();
    const selected=(r,col)=>page.locator(`#grid-scroll [data-grid-row="${r}"][data-grid-column="${col}"]`);
    if(mobile){await selected(0,0).tap();await button("タッチ範囲の終点を選択").tap();await selected(3,4).tap()}else{await selected(0,0).click();await selected(3,4).click({modifiers:["Shift"]})}
    await button("選択範囲をグラフ元に指定").click();assert.equal(await c("range").inputValue(),"A1:E4");assert.equal(await body.inputValue(),original);
    assert.equal(await c("range").getAttribute("aria-required"),"true");
    const originalChartBook=await page.locator("#native-book").inputValue();const previousWrites=[...formWrites];
    await c("range").fill("");await button("参照する項目を更新").click();await c("status").filter({hasText:"A1:B2形式"}).waitFor();
    assert.equal(await c("range").getAttribute("aria-invalid"),"true");assert.equal(await c("range").evaluate(e=>document.activeElement===e),true,"[chart-source-range-focus]");assert.equal(await c("range").inputValue(),"");assert.deepEqual(formWrites,previousWrites);assert.equal(await page.locator("#native-book").inputValue(),originalChartBook);
    await c("range").fill("A1:E4");await c("source").selectOption("pivot:pv");assert.equal(await c("range").getAttribute("aria-required"),null);assert.equal(await c("range").getAttribute("aria-invalid"),null);await button("参照する項目を更新").click();
    await c("category").selectOption("p:label");for(let i=0;i<6;i++)await c("series-"+i).selectOption("");await button("グラフを本文へ反映").click();await c("status").filter({hasText:"系列は1〜6件"}).waitFor();assert.equal(await c("series-0").evaluate(e=>document.activeElement===e),true);assert.equal(await c("series-0").getAttribute("aria-invalid"),"true");assert.deepEqual(formWrites,previousWrites);
    await c("series-0").selectOption("p:総計 / 合計 E 金額");
    await c("name-0").fill("部署の金額");await c("title").fill("部署別売上");await c("alt").fill("営業と総務の比較");
    for(const key of ["title","alt"]){
      assert.equal(await page.locator(`label[for="native-chart-${key}"] .required`).isVisible(),true,"[chart-action-required-marker]");
      assert.equal(await c(key).getAttribute("aria-required"),"true");assert.equal(await c(key).getAttribute("required"),null);
    }
    assert.match(await page.locator('label[for="native-chart-name-0"]').innerText(),/系列選択時必須/);
    assert.equal(await c("name-0").getAttribute("aria-required"),"true");assert.equal(await c("name-0-required").isVisible(),true);
    assert.equal(await c("name-5").getAttribute("aria-required"),null);assert.equal(await c("name-5-required").isVisible(),false);
    const beforeChartInputs=await page.locator("#native-book").inputValue();
    const beforeChartText=await body.inputValue();
    const beforeChartWrites=[...formWrites];
    for(const [key,bad,good,message] of [
      ["title","　","部署別売上","タイトルを入力"],["title","😀".repeat(201),"部署別売上","タイトルは200文字以内"],
      ["alt","","営業と総務の比較","代替説明を入力"],["alt","😀".repeat(501),"営業と総務の比較","代替説明は500文字以内"],
      ["name-0","","部署の金額","系列名1を入力"],["name-0","😀".repeat(201),"部署の金額","系列名1は200文字以内"],
    ]){
      await c(key).fill(bad);await button("グラフを本文へ反映").click();
      await c("status").filter({hasText:message}).waitFor();
      assert.equal(await c(key).inputValue(),bad);assert.equal(await c(key).getAttribute("aria-invalid"),"true");
      assert.equal(await c(key).evaluate(e=>document.activeElement===e),true,"[chart-action-error-focus]");
      assert.equal(await body.inputValue(),beforeChartText);assert.equal(await page.locator("#native-book").inputValue(),beforeChartInputs);
      assert.deepEqual(formWrites,beforeChartWrites,"[chart-action-no-write]");
      await c(key).fill(good);
    }
    await button("グラフをプレビュー").click();
    for(const key of ["title","alt","name-0"])assert.equal(await c(key).getAttribute("aria-invalid"),null);
    const preview=c("preview");assert.deepEqual(await preview.locator("svg rect[data-chart-mark]").allTextContents(),["部署の金額 / 営業: 3500","部署の金額 / 総務: 3000"]);
    assert.match(await preview.locator("table").innerText(),/3500/);
    const first=preview.locator("[data-chart-mark]").first();await first.focus();assert.equal(await first.evaluate(el=>document.activeElement===el),true);
    if(mobile)await capture(page,"native-chart-bar-320",preview.locator("svg"));else await capture(page,"native-chart-bar",preview.locator("svg"));
    // 全七種類のうち複数形状を実プレビューで切り替え、SVGの座標と数値を確認。
    for(const [kind,selector] of [["horizontal","rect"],["stacked","rect"],["line","line"],["pie","path"],["area","polygon"]]){
      if(kind==="stacked"){
        // 1系列では縦棒と同じ図になるため、実際に2系列を積み上げて検証する。
        await c("source").selectOption("named:details");await button("参照する項目を更新").click();
        await c("category").selectOption("c2");await c("series-0").selectOption("c4");await c("series-1").selectOption("c5");await c("name-1").fill("金額");
      }
      await c("kind").selectOption(kind);await button("グラフをプレビュー").click();assert.ok(await preview.locator("svg "+selector).count());
      if(kind==="horizontal"){if(mobile)await capture(page,"native-chart-horizontal-320",preview.locator("svg"));else await capture(page,"native-chart-horizontal",preview.locator("svg"))}
      if(kind==="stacked"){
        assert.equal(await preview.locator("svg rect[data-chart-mark]").count(),6);
        if(mobile)await capture(page,"native-chart-stacked-320",preview.locator("svg"));else await capture(page,"native-chart-stacked",preview.locator("svg"));
        await c("series-1").selectOption("");await c("source").selectOption("pivot:pv");await button("参照する項目を更新").click();await c("category").selectOption("p:label");await c("series-0").selectOption("p:総計 / 合計 E 金額");
      }
      if(kind==="line"){if(mobile)await capture(page,"native-chart-line-320",preview.locator("svg"));else await capture(page,"native-chart-line",preview.locator("svg"))}
      if(kind==="pie"){if(mobile)await capture(page,"native-chart-pie-320",preview.locator("svg"));else await capture(page,"native-chart-pie",preview.locator("svg"))}
      if(kind==="area"){if(mobile)await capture(page,"native-chart-area-320",preview.locator("svg"));else await capture(page,"native-chart-area",preview.locator("svg"))}
    }

    await c("source").selectOption("named:details");await button("参照する項目を更新").click();
    await c("category").selectOption("c2");await c("series-0").selectOption("c5");await c("kind").selectOption("horizontal");
    const beforeLayout=await page.locator("#native-book").inputValue(),layoutWrites=[...formWrites];
    await button("グラフをプレビュー").click();
    presentation.push(...await chartPresentation(page,preview,width,"editing",longCategory));
    assert.deepEqual(formWrites,layoutWrites);assert.equal(await page.locator("#native-book").inputValue(),beforeLayout);
    if(mobile)await capture(page,"native-chart-long-category-320",preview.locator("svg"));else await capture(page,"native-chart-long-category",preview.locator("svg"));
    await c("source").selectOption("named:details");await button("参照する項目を更新").click();await c("category").selectOption("c4");await c("series-0").selectOption("c5");await c("kind").selectOption("scatter");await button("グラフをプレビュー").click();assert.equal(await preview.locator("svg circle[data-chart-mark]").count(),3);
    if(mobile)await capture(page,"native-chart-scatter-320",preview.locator("svg"));else await capture(page,"native-chart-scatter",preview.locator("svg"));
    await c("x-max").fill("1");await button("グラフをプレビュー").click();assert.match(await c("status").innerText(),/X軸範囲/);assert.equal(await preview.locator("svg").count(),0);
    if(mobile)await capture(page,"native-chart-axis-error-320",c("status"));else await capture(page,"native-chart-axis-error",c("status"));
    await c("x-max").fill("");await button("グラフをプレビュー").click();assert.equal(await preview.locator("svg circle[data-chart-mark]").count(),3);
    // The preview must distinguish missing data from actual zero and reject an invalid chart
    // without changing the document or making any write request.
    const chartBoundaryBook=await page.locator("#native-book").inputValue(),chartBoundaryBody=await body.inputValue(),chartBoundaryWrites=[...formWrites];
    async function chartUnchanged(){
      assert.equal(await page.locator("#native-book").inputValue(),chartBoundaryBook);
      assert.equal(await body.inputValue(),chartBoundaryBody);assert.deepEqual(formWrites,chartBoundaryWrites);
    }
    await c("source").selectOption("range");
    for(const range of ["A1:E1","A4:E1","A1:S25"]){
      await c("range").fill(range);await button("参照する項目を更新").click();
      await c("status").filter({hasText:"明細を含む範囲"}).waitFor();
      assert.equal(await c("range").getAttribute("aria-invalid"),"true");
      assert.equal(await c("range").evaluate(e=>document.activeElement===e),true);
      assert.equal(await c("range").inputValue(),range);await chartUnchanged();
    }
    await c("range").fill("A1:F4");await button("参照する項目を更新").click();
    await c("category").selectOption("");await c("series-0").selectOption("c5");await button("グラフを本文へ反映").click();
    await c("status").filter({hasText:"項目またはX軸を指定"}).waitFor();
    assert.equal(await c("category").getAttribute("aria-invalid"),"true");
    assert.equal(await c("category").evaluate(e=>document.activeElement===e),true);await chartUnchanged();
    await c("category").selectOption("c6");await c("kind").selectOption("scatter");
    await button("グラフをプレビュー").click();
    assert.deepEqual(await preview.locator("svg circle[data-chart-mark]").allTextContents(),["部署の金額 / 10: 1000"],"[chart-scatter-nonnumeric-X-excluded]");
    assert.deepEqual(await preview.locator("tbody tr").allTextContents(),["101000"]);
    assert.equal(await preview.getByRole("status").innerText(),"散布図のX値が数値ではありません。");
    await chartUnchanged();
    await c("category").selectOption("c2");await button("グラフを本文へ反映").click();
    await c("status").filter({hasText:"表示できる数値データがありません"}).waitFor();
    await chartUnchanged();
    await c("kind").selectOption("bar");await c("series-1").selectOption("c1");await c("name-1").fill("部門");
    await button("グラフをプレビュー").click();
    assert.deepEqual(await preview.locator("tbody tr").evaluateAll(rows=>rows.map(row=>[...row.cells].map(cell=>cell.textContent))),[[longCategory,"1000","欠測"],["C","3000","欠測"],["B","2500","欠測"]],"[chart-nonnumeric-series-missing-not-zero]");
    assert.equal(await preview.locator("rect[data-chart-mark]").count(),3);
    assert.equal(await preview.getByRole("status").innerText(),"系列に文字列またはエラーがあります（欠測として表示）。");
    await chartUnchanged();
    await c("series-1").selectOption("");
    await c("source").selectOption("pivot:pv");await button("参照する項目を更新").click();await c("category").selectOption("p:label");await c("series-0").selectOption("p:総計 / 合計 E 金額");
    await c("scope").selectOption("visible");await c("kind").selectOption("bar");await button("グラフを本文へ反映").click();
    const chartId=await c("existing").inputValue();assert.ok(chartId);
    assert.match(await body.inputValue(),/<!--グラフ:/);
    await body.evaluate(el=>el.setSelectionRange(el.value.length,el.value.length));await button("グラフをカーソル位置へ移動").click();
    assert.match(await body.inputValue(),/## 次節\n末尾\n<!--グラフ:/);
    // 画面に収まらない末尾参照を撮影対象へ移す。本文自体を変えずカーソルとスクロールだけを操作する。
    await body.focus();await body.evaluate(el=>{
      const start=el.value.lastIndexOf("## 次節");el.setSelectionRange(start,el.value.length);el.scrollTop=el.scrollHeight;
    });
    if(mobile)await capture(page,"native-chart-move-320",body);else await capture(page,"native-chart-move",body);
    await button("グラフを複製").click();
    const duplicate=(await c("existing").locator("option").evaluateAll(els=>els.map(e=>e.value))).find(v=>v&&v!==chartId);assert.ok(duplicate);
    assert.equal((await body.inputValue()).match(/<!--グラフ:/g).length,2);
    await body.focus();await body.evaluate(el=>{
      const start=el.value.indexOf("<!--グラフ:");el.setSelectionRange(start,el.value.length);el.scrollTop=el.scrollHeight;
    });
    if(mobile)await capture(page,"native-chart-copy-320",body);else await capture(page,"native-chart-copy",body);
    await c("existing").selectOption(duplicate);await button("グラフを削除").click();assert.match(await c("delete-dialog").innerText(),/元の表を保持/);
    if(mobile)await capture(page,"native-chart-delete-confirm-320",c("delete-dialog"));else await capture(page,"native-chart-delete-confirm",c("delete-dialog"));
    await button("グラフ削除を確定").click();
    assert.equal((await body.inputValue()).match(/<!--グラフ:/g).length,1);
    await c("existing").selectOption(chartId);
    const preservedBook=await page.locator("#native-book").inputValue(),preservedBody=await body.inputValue();
    await c("width").fill("100");await button("グラフを本文へ反映").click();assert.match(await c("status").innerText(),/グラフの寸法/);
    assert.equal(await page.locator("#native-book").inputValue(),preservedBook);assert.equal(await body.inputValue(),preservedBody);
    if(mobile)await capture(page,"native-chart-width-error-320",c("status"));else await capture(page,"native-chart-width-error",c("status"));
    const writes=[];page.on("request",r=>{if(r.url().startsWith(origin+"api/")&&["POST","PUT","PATCH","DELETE"].includes(r.method()))writes.push(r.url())});
    const oldHeight=await c("height").inputValue();
    for(const [field,correct,values] of [[c("width"),"480",["239","1201"]],[c("height"),oldHeight,["179","901"]]]){
      for(const value of values){await field.fill(value);await button("グラフを本文へ反映").click();assert.match(await c("status").innerText(),/グラフの寸法/);assert.equal(await field.inputValue(),value);assert.equal(await field.getAttribute("aria-invalid"),"true");assert.equal(await field.evaluate(e=>document.activeElement===e),true,"[chart-dimension-focus]");assert.equal(await page.locator("#native-book").inputValue(),preservedBook);assert.equal(await body.inputValue(),preservedBody);assert.equal(writes.length,0)}
      await field.fill(correct);
    }
    async function rejectChart(key,raw,message){
      const f=c(key);await f.fill(raw);await button("グラフを本文へ反映").click();assert.match(await c("status").innerText(),message);
      assert.equal(await f.inputValue(),raw);assert.equal(await f.getAttribute("aria-invalid"),"true");
      assert.equal(await f.evaluate(e=>document.activeElement===e),true,"[chart-axis-text-focus]");assert.equal(await page.locator("#native-book").inputValue(),preservedBook);assert.equal(await body.inputValue(),preservedBody);assert.equal(writes.length,0);
    }
    for(const [key,limit] of [["x-label",200],["y-label",200],["unit",50]]){
      const old=await c(key).inputValue();await rejectChart(key,"あ".repeat(limit+1),/文字数/);await c(key).fill("あ".repeat(limit));await button("グラフをプレビュー").click();assert.equal(await c(key).getAttribute("aria-invalid"),null);await c(key).fill(old);
    }
    for(const [key,valid] of [["width","480"],["height",oldHeight]]){
      assert.equal(await c(key).getAttribute("aria-required"),"true");await rejectChart(key,"",/グラフの寸法/);await rejectChart(key,"240.5",/グラフの寸法/);await c(key).fill(valid);
    }
    const previousKind=await c("kind").inputValue();await c("kind").selectOption("bar");
    await rejectChart("x-min","1",/数値X軸/);await c("x-min").fill("");
    await rejectChart("y-min","1000000000000001",/軸範囲/);await c("y-min").fill("3");await rejectChart("y-max","2",/軸範囲/);await c("y-max").fill("4");await button("グラフをプレビュー").click();assert.equal(await c("y-max").getAttribute("aria-invalid"),null);
    await c("y-min").fill("");await c("y-max").fill("");await c("kind").selectOption(previousKind);
    const originalSeries=await c("series-0").inputValue();await c("series-5").selectOption(originalSeries);assert.equal(await c("name-5").getAttribute("aria-required"),"true");await c("name-5").fill("");await rejectChart("name-5","",/系列名6を入力/);await c("name-5").fill("同じ系列");await button("グラフを本文へ反映").click();assert.match(await c("status").innerText(),/系列の参照が重複/);assert.equal(await c("series-5").getAttribute("aria-invalid"),"true");assert.equal(await c("series-5").evaluate(e=>document.activeElement===e),true,"[chart-series-focus]");assert.equal(await page.locator("#native-book").inputValue(),preservedBook);assert.equal(writes.length,0);await c("series-5").selectOption("");assert.equal(await c("name-5").getAttribute("aria-required"),null);
    const oldCategory=await c("category").inputValue();await c("category").selectOption(originalSeries);await button("グラフを本文へ反映").click();assert.match(await c("status").innerText(),/別の参照/);assert.equal(await c("category").getAttribute("aria-invalid"),"true");assert.equal(await c("category").evaluate(e=>document.activeElement===e),true);assert.equal(writes.length,0);await c("category").selectOption(oldCategory);
    await c("width").fill("240");await c("height").fill("180");await button("グラフをプレビュー").click();assert.equal(await c("preview").locator("svg").getAttribute("width"),"240");assert.equal(await c("preview").locator("svg").getAttribute("height"),"180");
    assert.equal(await page.locator("#native-book").inputValue(),preservedBook);assert.equal(await body.inputValue(),preservedBody);
    await c("width").fill("1200");await c("height").fill("900");await button("グラフをプレビュー").click();assert.equal(await c("preview").locator("svg").getAttribute("width"),"1200");assert.equal(await c("preview").locator("svg").getAttribute("height"),"900");
    assert.equal(await page.locator("#native-book").inputValue(),preservedBook);assert.equal(writes.length,0);
    await c("height").fill(oldHeight);
    await c("width").fill("480");await button("グラフを本文へ反映").click();
    await button("整形編集").click();const rich=page.locator("#rich-body [data-chart-editor]");await rich.locator("svg").waitFor();
    assert.equal(await rich.locator("svg").getAttribute("width"),"480");
    if(mobile)await capture(page,"native-chart-resize-320",rich.locator("svg"));else await capture(page,"native-chart-resize",rich.locator("svg"));
    await button("表を拡大表示").click();const cell=(r,col)=>page.locator(`#grid-scroll [data-grid-row="${r}"][data-grid-column="${col}"]`);
    if(mobile)await cell(1,3).tap();else await cell(1,3).click();await button("セルを編集").click();await page.locator("#grid-value").fill("1500");await button("セル入力を確定").click();
    await button("本文へ反映して戻る").click();
    assert.match(await rich.locator("svg").textContent(),/4000/);assert.match(await rich.locator("table").innerText(),/4000/);
    if(mobile)await capture(page,"native-chart-updated-320",rich.locator("svg"));else await capture(page,"native-chart-updated",rich.locator("svg"));
    const markerCount=(await body.inputValue()).match(/<!--表計算:/g).length;assert.equal(markerCount,1);assert.match(await body.inputValue(),/前/);assert.match(await body.inputValue(),/後/);
    const pending=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");await button("下書きを保存").click();assert.equal((await pending).status(),200);assert.deepEqual(writes,[origin+"api/"+resource+"/personal-draft"]);
    const draft=(await api(resource+"/personal-draft","GET",undefined,writer)).draft;assert.equal(draft.spreadsheet.chart_views[0].id,chartId);assert.equal(draft.spreadsheet.chart_placements[0].section,2);assert.equal(draft.spreadsheet.chart_views[0].width,480);
    assert.ok(draft.spreadsheet.tables[0].sheets[0].cells.some(cell=>cell.input.value===longCategory));
    assert.deepEqual((await api(resource,"GET",undefined,writer)).spreadsheet,initial.spreadsheet);
    await coverage.checkpoint("chart-"+width+"-edited",page);
    await page.reload();await button("自分の作業を読み込む").click();await button("整形編集").click();await rich.locator("svg").waitFor({timeout:60000});assert.match(await rich.locator("svg").textContent(),/4000/);
    if(mobile)await capture(page,"native-chart-reopened-draft-320",rich.locator("table"));else await capture(page,"native-chart-reopened-draft",rich.locator("table"));
    {
      await button("公開へ").click();const published=page.waitForResponse(r=>r.url().endsWith("/revisions")&&r.request().method()==="POST");await button("即時公開する").click();assert.equal((await published).status(),201);
      const publicBook=(await api(resource,"GET",undefined,writer)).spreadsheet;assert.deepEqual(publicBook,draft.spreadsheet);
      const reader=await context.newPage(),writes=[];reader.on("pageerror",e=>errors.push(e.message));reader.on("request",r=>{if(r.url().includes("/api/documents/")&&r.method()!=="GET")writes.push(r.url())});
      await reader.goto(origin+"#/documents/"+doc.id);
      const graph=reader.locator("[data-chart-id]");await graph.locator("svg").waitFor({timeout:60000});
      assert.match(await graph.locator("svg").textContent(),/4000/);assert.match(await graph.locator("table").innerText(),/3000/);
      presentation.push(...await chartPresentation(reader,graph,width,"published"));
      assert.deepEqual(writes,[]);
      const visual=await graph.locator("[data-chart-mark]").evaluateAll(els=>els.map(e=>e.getAttribute("aria-label")));
      await reader.emulateMedia({media:"print"});assert.deepEqual(await graph.locator("[data-chart-mark]").evaluateAll(els=>els.map(e=>e.getAttribute("aria-label"))),visual);
      if(mobile)await capture(reader,"native-chart-print-320",graph.locator("svg"));else await capture(reader,"native-chart-print",graph.locator("svg"));
      await reader.emulateMedia({media:"screen"});await reader.getByText("明細テーブル・並べ替え・絞り込み",{exact:true}).click();
      await reader.locator('[id$="-view-filter-column"]').selectOption("c1");await reader.locator('[id$="-view-filter-mode"]').selectOption("values");
      await reader.locator('[id$="-view-filter-values"]').getByRole("checkbox",{name:/text: 営業/}).check();await reader.getByRole("button",{name:"絞り込みを適用",exact:true}).click();
      assert.equal(await graph.locator("rect[data-chart-mark]").count(),1);assert.match(await graph.locator("table").innerText(),/4000/);assert.doesNotMatch(await graph.locator("table").innerText(),/3000/);
      if(mobile)await capture(reader,"native-chart-reader-filter-320",graph.locator("svg"));else await capture(reader,"native-chart-reader-filter",graph.locator("svg"));
      assert.deepEqual(writes,[]);assert.deepEqual((await api(resource)).spreadsheet,publicBook);
      await coverage.checkpoint("chart-"+width+"-reader",reader);
      await reader.reload();await graph.locator("svg").waitFor({timeout:60000});await reader.waitForLoadState("networkidle",{timeout:15000});
      assert.match(await graph.locator("table").innerText(),/4000/);assert.match(await graph.locator("table").innerText(),/3000/);
      if(mobile)await capture(reader,"native-chart-reader-restored-320",graph.locator("table"));else await capture(reader,"native-chart-reader-restored",graph.locator("table"));
      await coverage.checkpoint("chart-"+width+"-reader-reloaded",reader);
      await reader.close();
    }
    await coverage.checkpoint("chart-"+width+"-final",page);
    return "chart-"+width;
  }finally{await context.close()}
};

// QA382: use the real theme selector and actual SVG/HTML computed styles.
async function chartPresentation(page, root, width, view, label=null){
  const rows=[],theme=page.getByRole("combobox",{name:"表示モード",exact:true});
  const previous=await theme.inputValue(), viewport=page.viewportSize();
  const chart=root.locator("svg"), details=root.locator("details").first();
  try{
    for(const size of width===1280?[1280,768]:[320,390]){
      await page.setViewportSize({...viewport,width:size});
      for(const mode of ["light","dark"]){
        await theme.selectOption(mode);
        assert.equal(await page.locator("html").getAttribute("data-mode"),mode);
        assert.equal(await theme.inputValue(),mode);
        const marks=chart.locator("[data-chart-mark]");
        assert.equal(await marks.count(),view==="editing"?3:2);
        await marks.first().focus();await page.keyboard.press("Tab");
        assert.equal(await marks.nth(1).evaluate(el=>document.activeElement===el&&el.matches(":focus-visible")),true);
        const values=await chart.evaluate((svg,full)=>{
          const ratio=(front,back)=>{
            const l=color=>{
              const c=document.createElement("canvas");c.width=c.height=1;
              const ctx=c.getContext("2d");ctx.fillStyle=color;ctx.fillRect(0,0,1,1);
              const [r,g,b,a]=ctx.getImageData(0,0,1,1).data;
              if(a!==255)throw Error("不透明な共通配色が必要です");
              const [x,y,z]=[r,g,b].map(v=>v/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4);
              return .2126*x+.7152*y+.0722*z;
            };
            const x=l(front),y=l(back);return Math.round((Math.max(x,y)+.05)/(Math.min(x,y)+.05)*100)/100;
          };
          let parent=svg;while(parent.parentElement&&getComputedStyle(parent).backgroundColor==="rgba(0, 0, 0, 0)")parent=parent.parentElement;
          const back=getComputedStyle(parent).backgroundColor,box=svg.getBoundingClientRect();
          const axes=Array.from(svg.querySelectorAll("text")).filter(e=>e.textContent.trim());
          const marks=Array.from(svg.querySelectorAll("[data-chart-mark]"));
          const mark=marks[1],style=getComputedStyle(mark);
          const named=marks.every(e=>Boolean(e.getAttribute("aria-label"))&&e.querySelector("title")?.textContent===e.getAttribute("aria-label"));
          const represented=full?axes.filter(e=>e.getAttribute("aria-label")===full):axes;
          const focus=ratio(style.outlineColor,back);
          const fit=represented.length>0&&represented.every(e=>{const b=e.getBoundingClientRect();return b.left>=box.left-1&&b.right<=box.right+1&&b.top>=box.top-1&&b.bottom<=box.bottom+1;});
          return {textContrast:Math.min(...represented.map(e=>ratio(getComputedStyle(e).fill,back))),focusContrast:focus,
            focusWidth:parseFloat(style.outlineWidth),fit,svgFits:box.width<=svg.parentElement.clientWidth+1,
            fullLabel:named&&Boolean(svg.getAttribute("aria-label"))&&(!full||represented.length===1&&represented[0].textContent.endsWith("…")&&marks.some(e=>e.getAttribute("aria-label").includes(full)))};
        },label);
        assert.ok(values.fit&&values.svgFits&&values.fullLabel,"[chart-presentation-fit] "+JSON.stringify({size,mode,values}));
        assert.ok(values.textContrast>=4.5&&values.focusContrast>=3&&values.focusWidth>=2,"[chart-presentation-contrast] "+JSON.stringify({size,mode,values}));
        const summary=details.locator("summary");
        assert.ok(await summary.innerText());
        const table=details.locator("table");
        assert.equal(await table.isVisible(),true);
        if(label)assert.match(await table.innerText(),new RegExp(label));
        await summary.press("Enter");assert.equal(await table.isVisible(),false);
        await summary.press("Enter");assert.equal(await table.isVisible(),true);
        if(label)assert.match(await table.innerText(),new RegExp(label));
        const row={width:size,mode,view,...values,fold:true};
        console.log("QA382 chart presentation",JSON.stringify(row));rows.push(row);
      }
    }
  }finally{
    await page.setViewportSize(viewport);await theme.selectOption(previous);
  }
  return rows;
}
