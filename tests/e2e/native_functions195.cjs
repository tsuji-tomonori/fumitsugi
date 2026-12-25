const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
module.exports=async function nativeFunctions195(browser,origin,width,external,errors,capture=async()=>{}){
  const mobile=width!==1280;
  const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:mobile?844:1000},isMobile:mobile,hasTouch:mobile});
  try{
    await coverage.route(context,origin,external);
    const owner={Authorization:"Bearer browser-fixture"},writer={Authorization:"Bearer editor-fixture"};
    async function request(resource,method="GET",data,headers=owner){return context.request.fetch(origin+"api/"+resource,{method,headers,data})}
    async function api(resource,method="GET",data,headers=owner){const res=await request(resource,method,data,headers);assert.ok(res.ok(),resource+" "+res.status()+" "+await res.text());return res.json()}
    const groupData={kind:"プロジェクト",name:"関数195 "+width,leaders:["browser-user"],members:["writer"]};
    const group=await api("groups","POST",groupData);
    const doc=await api("documents","POST",{project:group.id,request_access:true},writer),resource="documents/"+doc.id,id=doc.id+"/functions";
    const book={format_version:1,document:doc.id,placements:[{section:1,table:id}],tables:[{id,name:"帳票",sheets:[{
      id:"sheet",name:"明細",rows:Array.from({length:5},(_,i)=>({id:"r"+(i+1)})),columns:Array.from({length:6},(_,i)=>({id:"c"+(i+1)})),
      cells:[
        ...["営業","営業","総務"].map((v,i)=>({row:"r"+(i+2),column:"c1",input:{kind:"text",value:v}})),
        ...[1000,2500,700].map((v,i)=>({row:"r"+(i+2),column:"c5",input:{kind:"number",value:v}}))
      ]
    }]}]};
    const sections=[{heading:"帳票",text:"前\n<!--表計算:"+id+"-->\n後"}];
    const first=await api(resource+"/revisions","POST",{expected:doc.sequence,title:"関数195 "+width,sections,spreadsheet:book},writer);
    const initial=await api(resource,"GET",undefined,writer);
    const page=await context.newPage();page.on("pageerror",err=>errors.push(err.message));page.on("console",msg=>{if(msg.type()==="error")console.error(width,msg.text())});
    await page.addInitScript(()=>localStorage.setItem("access","editor-fixture"));await page.goto(origin+"#/workspace/"+doc.id);
    const button=n=>page.getByRole("button",{name:n,exact:true}),body=page.locator("#body");await body.waitFor({timeout:60000});
    const original=await body.inputValue();await button("整形編集").click();await button("表を拡大表示").click();
    const dialog=page.locator("#native-grid-dialog"),grid=page.locator("#grid-scroll"),cell=(r,c)=>grid.locator(`[data-grid-row="${r}"][data-grid-column="${c}"]`);
    const click=async(r,c)=>mobile?cell(r,c).tap():cell(r,c).click();
    await click(0,1);await dialog.getByText("数式バー",{exact:true}).click();
    const query=page.locator("#grid-function-query"),choice=page.locator("#grid-function-choice"),help=page.locator("#grid-function-help"),bar=page.locator("#grid-formula-text");
    assert.equal(await choice.locator("option").count(),41);
    await query.fill("条件集計");assert.equal(await choice.locator("option").count(),6);
    await choice.selectOption("SUMIFS");assert.match(await help.innerText(),/合計範囲/);assert.match(await help.innerText(),/複数条件/);
    if(mobile)await capture(page,"native-functions-catalog-320",help);else await capture(page,"native-functions-catalog",help);
    await button("関数の入力例を挿入").click();assert.equal(await bar.inputValue(),'=SUMIFS(E2:E4,A2:A4,"営業")');await button("数式を確定").click();
    assert.equal(await cell(0,1).innerText(),"3500");
    if(mobile)await capture(page,"native-functions-sumifs-320",cell(0,1));else await capture(page,"native-functions-sumifs",cell(0,1));
    await click(0,2);await query.fill("検索");await choice.selectOption("XLOOKUP");assert.match(await help.innerText(),/完全一致0/);assert.match(await help.innerText(),/不一致値/);
    await button("関数の入力例を挿入").click();await button("数式を確定").click();assert.equal(await cell(0,2).innerText(),"なし");
    if(mobile)await capture(page,"native-functions-lookup-320",cell(0,2));else await capture(page,"native-functions-lookup",cell(0,2));
    await click(0,3);await query.fill("日本日付");await choice.selectOption("TODAY");await button("関数の入力例を挿入").click();await button("数式を確定").click();
    await click(0,4);await query.fill("日本日時");await choice.selectOption("NOW");await button("関数の入力例を挿入").click();await button("数式を確定").click();
    assert.match(await page.locator("#grid-formula-clock").innerText(),/計算時点（UTC）.*Asia\/Tokyo/);
    if(mobile)await capture(page,"native-functions-clock-320",page.locator("#grid-formula-clock"));else await capture(page,"native-functions-clock",page.locator("#grid-formula-clock"));
    await click(1,3);await bar.fill("=IF(FALSE,1/0,7)");await button("数式を確定").click();assert.equal(await cell(1,3).innerText(),"7");
    await click(2,3);await bar.fill('=SUMIFS(E2:E3,A2:A4,"営業")');await button("数式を確定").click();assert.equal(await cell(2,3).innerText(),"#VALUE!");
    assert.match(await page.locator("#grid-formula-status").innerText(),/行列数/);
    if(mobile)await capture(page,"native-functions-shape-error-320",page.locator("#grid-formula-status"));else await capture(page,"native-functions-shape-error",page.locator("#grid-formula-status"));
    await bar.fill('=SUMIFS(E2:E4,A2:A4,"営業")');await button("数式を確定").click();assert.equal(await cell(2,3).innerText(),"3500");
    await query.fill("不存在");assert.equal(await choice.locator("option").count(),0);assert.match(await help.innerText(),/ありません/);
    if(mobile)await capture(page,"native-functions-no-result-320",help);else await capture(page,"native-functions-no-result",help);
    await button("本文へ反映して戻る").click();assert.equal(await body.inputValue(),original);
    const pending=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");await button("下書きを保存").click();assert.equal((await pending).status(),200);
    const draft=(await api(resource+"/personal-draft","GET",undefined,writer)).draft,saved=draft.spreadsheet.tables[0].sheets[0];
    assert.equal(saved.calculation_zone,"Asia/Tokyo");assert.match(saved.calculation_at,/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$/);
    const jst=new Date(Date.parse(saved.calculation_at)+9*3600_000).toISOString().slice(0,19);
    const today=saved.cells.find(c=>c.formula==="=TODAY()").result,now=saved.cells.find(c=>c.formula==="=NOW()").result;
    assert.deepEqual(today,{kind:"date",value:jst.slice(0,10)});assert.deepEqual(now,{kind:"datetime",value:jst});
    assert.deepEqual((await api(resource,"GET",undefined,writer)).spreadsheet,initial.spreadsheet);
    await coverage.checkpoint("functions-"+width+"-edited",page);
    await page.reload();await button("自分の作業を読み込む").click();await button("整形編集").click();
    const clock=page.locator('#rich-body [data-formula-clock="true"]');assert.match(await clock.innerText(),new RegExp(saved.calculation_at));
    const inline=page.locator('#rich-body [data-inline-row="0"][data-inline-column="4"]');assert.equal(await inline.innerText(),jst);
    if(mobile)await capture(page,"native-functions-reopened-clock-320",clock);else await capture(page,"native-functions-reopened-clock",clock);
    if(!mobile){
      await button("公開へ").click();const published=page.waitForResponse(r=>r.url().endsWith("/revisions")&&r.request().method()==="POST");
      await button("即時公開する").click();assert.equal((await published).status(),201);
      const actual=await api(resource,"GET",undefined,writer);assert.deepEqual(actual.spreadsheet,draft.spreadsheet);
      const reader=await context.newPage();await reader.goto(origin+"#/documents/"+doc.id);const shown=reader.locator('.native-table [data-native-row="0"][data-native-column="4"]');
      await shown.waitFor({timeout:60000});assert.equal(await shown.innerText(),jst);assert.match(await reader.locator('[data-formula-clock="true"]').innerText(),new RegExp(saved.calculation_at));
    await capture(reader,"native-functions-reader-clock",reader.locator('[data-formula-clock="true"]'));
      await coverage.checkpoint("functions-"+width+"-reader",reader);await reader.reload();await shown.waitFor({timeout:60000});assert.equal(await shown.innerText(),jst);await coverage.checkpoint("functions-"+width+"-reader-reloaded",reader);await reader.close();
      await coverage.checkpoint("functions-"+width+"-saved",page);await page.goto(origin+"#/workspace/"+doc.id);await page.reload();await body.waitFor({timeout:60000});await button("整形編集").click();await button("表を拡大表示").click();
      await click(0,1);if(!await bar.isVisible())await dialog.getByText("数式バー",{exact:true}).click();await bar.fill("=ROUND(1.25,1)");await button("数式を確定").click();assert.equal(await cell(0,1).innerText(),"1.3");await button("本文へ反映して戻る").click();
      const unsaved=JSON.parse(await page.locator("#native-book").inputValue());await api("groups/"+group.id,"PUT",{...groupData,members:[],expected:group.generation});
      const rejected=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");await button("下書きを保存").click();assert.equal((await rejected).status(),403);
      assert.deepEqual(JSON.parse(await page.locator("#native-book").inputValue()),unsaved);
      assert.deepEqual((await api(resource)).spreadsheet,actual.spreadsheet);
    }
    await coverage.checkpoint("functions-"+width+"-final",page);
    return "functions-"+width;
  }finally{await context.close()}
};
