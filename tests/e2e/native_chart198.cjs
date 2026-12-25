const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
module.exports=async function nativeChart198(browser,origin,width,external,errors,capture=async()=>{}){
  const mobile=width!==1280;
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
    for(const [i,dep,product,day,price] of [[2,"営業","A","2024-02-29",1000],[3,"総務","C","2024-03-01",3000],[4,"営業","B","2024-01-01",2500]]){
      for(const [col,kind,value] of [[1,"text",dep],[2,"text",product],[3,"date",day],[4,"number",price]])cells.push({row:"r"+i,column:"c"+col,input:{kind,value}});
      cells.push({row:"r"+i,column:"c5",input:{kind:"blank",value:null},formula:"=D"+i+"*1",result:{kind:"number",value:price}});
    }
    for(const [c,formula] of [[4,"=SUM(E2:E4)"],[5,"=SUBTOTAL(9,E2:E4)"],[6,"=SUBTOTAL(109,E2:E4)"]])cells.push({row:"r6",column:"c"+c,input:{kind:"blank",value:null},formula,result:{kind:"number",value:6500}});
    const book={format_version:1,document:doc.id,placements:[{section:1,table:id}],tables:[{id,name:"帳票",sheets:[{
      id:"sheet",name:"明細",rows:Array.from({length:24},(_,i)=>({id:"r"+(i+1)})),columns:Array.from({length:18},(_,i)=>({id:"c"+(i+1)})),calculation_version:1,cells,data_tables:[{id:"details",name:"部門明細",range:{first_row:"r1",last_row:"r4",first_column:"c1",last_column:"c5"},filters:[]}],pivot_views:[{id:"pv",source:null,table:"details",destination:{row:"r9",column:"c1"},rows:[{column:"c1",group:"value",direction:"asc"}],columns:[],values:[{column:"c5",aggregate:"sum",ratio:"none"}],filters:[],scope:"all",row_depth:1,column_depth:0}]
    }]}]};
    const sections=[{heading:"帳票",text:"前\n<!--表計算:"+id+"-->\n後"},{heading:"次節",text:"末尾"}];
    await api(resource+"/revisions","POST",{expected:doc.sequence,title:"グラフ198 "+width,sections,spreadsheet:book},writer);
    const initial=await api(resource,"GET",undefined,writer);
    const page=await context.newPage();page.on("pageerror",err=>errors.push(err.message));page.on("console",msg=>{if(msg.type()==="error")console.error(width,msg.text())});
    await page.addInitScript(()=>localStorage.setItem("access","editor-fixture"));await page.goto(origin+"#/workspace/"+doc.id);
    const button=n=>page.getByRole("button",{name:n,exact:true}),body=page.locator("#body");await body.waitFor({timeout:60000});
    const original=await body.inputValue();await body.evaluate(el=>el.setSelectionRange(el.value.indexOf("後")+1,el.value.indexOf("後")+1));
    const c=key=>page.locator("#native-chart-"+key);
    await page.getByText("表計算の挿入・変換",{exact:true}).click();await button("表計算を編集").click();
    const selected=(r,col)=>page.locator(`#grid-scroll [data-grid-row="${r}"][data-grid-column="${col}"]`);
    if(mobile){await selected(0,0).tap();await button("タッチ範囲の終点を選択").tap();await selected(3,4).tap()}else{await selected(0,0).click();await selected(3,4).click({modifiers:["Shift"]})}
    await button("選択範囲をグラフ元に指定").click();assert.equal(await c("range").inputValue(),"A1:E4");assert.equal(await body.inputValue(),original);
    await c("source").selectOption("pivot:pv");await button("参照する項目を更新").click();
    await c("category").selectOption("p:label");await c("series-0").selectOption("p:総計 / 合計 E 金額");
    await c("name-0").fill("部署の金額");await c("title").fill("部署別売上");await c("alt").fill("営業と総務の比較");
    await button("グラフをプレビュー").click();
    const preview=c("preview");assert.deepEqual(await preview.locator("svg rect[data-chart-mark]").allTextContents(),["部署の金額 / text:営業: 3500","部署の金額 / text:総務: 3000"]);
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
    await c("source").selectOption("named:details");await button("参照する項目を更新").click();await c("category").selectOption("c4");await c("series-0").selectOption("c5");await c("kind").selectOption("scatter");await button("グラフをプレビュー").click();assert.equal(await preview.locator("svg circle[data-chart-mark]").count(),3);
    if(mobile)await capture(page,"native-chart-scatter-320",preview.locator("svg"));else await capture(page,"native-chart-scatter",preview.locator("svg"));
    await c("x-max").fill("1");await button("グラフをプレビュー").click();assert.match(await c("status").innerText(),/X軸範囲/);assert.equal(await preview.locator("svg").count(),0);
    if(mobile)await capture(page,"native-chart-axis-error-320",c("status"));else await capture(page,"native-chart-axis-error",c("status"));
    await c("x-max").fill("");await button("グラフをプレビュー").click();assert.equal(await preview.locator("svg circle[data-chart-mark]").count(),3);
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
      for(const value of values){await field.fill(value);await button("グラフを本文へ反映").click();assert.match(await c("status").innerText(),/グラフの寸法/);assert.equal(await field.inputValue(),value);assert.equal(await page.locator("#native-book").inputValue(),preservedBook);assert.equal(await body.inputValue(),preservedBody);assert.equal(writes.length,0)}
      await field.fill(correct);
    }
    await c("width").fill("240");await c("height").fill("180");await button("グラフをプレビュー").click();assert.equal(await c("preview").locator("svg").getAttribute("width"),"240");assert.equal(await c("preview").locator("svg").getAttribute("height"),"180");
    assert.equal(await page.locator("#native-book").inputValue(),preservedBook);assert.equal(await body.inputValue(),preservedBody);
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
    const pending=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");await button("下書きを保存").click();assert.equal((await pending).status(),200);
    const draft=(await api(resource+"/personal-draft","GET",undefined,writer)).draft;assert.equal(draft.spreadsheet.chart_views[0].id,chartId);assert.equal(draft.spreadsheet.chart_placements[0].section,2);assert.equal(draft.spreadsheet.chart_views[0].width,480);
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
