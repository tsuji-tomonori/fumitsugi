const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
module.exports=async function nativeFormula194(browser,origin,width,external,errors,capture=async()=>{}){
  const mobile=width!==1280;
  const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:mobile?844:1000},isMobile:mobile,hasTouch:mobile});
  try{
    await coverage.route(context,origin,external);
    const owner={Authorization:"Bearer browser-fixture"},writer={Authorization:"Bearer editor-fixture"};
    async function request(resource,method="GET",data,headers=owner){return context.request.fetch(origin+"api/"+resource,{method,headers,data})}
    async function api(resource,method="GET",data,headers=owner){const res=await request(resource,method,data,headers);assert.ok(res.ok(),resource+" "+res.status()+" "+await res.text());return res.json()}
    const groupData={kind:"プロジェクト",name:"数式194 "+width,leaders:["browser-user"],members:["writer"]};
    const group=await api("groups","POST",groupData);
    const doc=await api("documents","POST",{project:group.id,request_access:true},writer),resource="documents/"+doc.id,id=doc.id+"/formula";
    const book={format_version:1,document:doc.id,placements:[{section:1,table:id}],tables:[{id,name:"帳票",sheets:[{
      id:"sheet",name:"明細",rows:Array.from({length:6},(_,i)=>({id:"r"+(i+1)})),columns:Array.from({length:6},(_,i)=>({id:"c"+(i+1)})),
      cells:[{row:"r1",column:"c4",input:{kind:"number",value:2}},{row:"r2",column:"c1",input:{kind:"number",value:5}},{row:"r3",column:"c1",input:{kind:"number",value:7}}]
    }]}]};
    const sections=[{heading:"帳票",text:"前\n<!--表計算:"+id+"-->\n後"}];
    const first=await api(resource+"/revisions","POST",{expected:doc.sequence,title:"数式194 "+width,sections,spreadsheet:book},writer);
    const initial=await api(resource,"GET",undefined,writer);
    const page=await context.newPage();page.on("pageerror",err=>errors.push(err.message));page.on("console",msg=>{if(msg.type()==="error")console.error(width,msg.text())});
    await page.addInitScript(()=>localStorage.setItem("access","editor-fixture"));
    await page.goto(origin+"#/workspace/"+doc.id);
    const button=n=>page.getByRole("button",{name:n,exact:true}),body=page.locator("#body");await body.waitFor({timeout:60000});
    const original=await body.inputValue();await button("整形編集").click();await button("表を拡大表示").click();
    const dialog=page.locator("#native-grid-dialog"),grid=page.locator("#grid-scroll"),cell=(r,c)=>grid.locator(`[data-grid-row="${r}"][data-grid-column="${c}"]`);
    const click=async(r,c)=>mobile?cell(r,c).tap():cell(r,c).click();
    async function select(r,c,tr,tc){await click(r,c);if(mobile){await button("タッチ範囲の終点を選択").tap();await click(tr,tc)}else await cell(tr,tc).click({modifiers:["Shift"]})}
    await click(1,1);await dialog.getByText("数式バー",{exact:true}).click();
    const bar=page.locator("#grid-formula-text"),status=page.locator("#grid-formula-status");
    async function formula(r,c,expression){await click(r,c);await bar.fill(expression);await button("数式を確定").click()}
    const writes=[];page.on("request",r=>{if(r.url().startsWith(origin+"api/")&&["POST","PUT","PATCH","DELETE"].includes(r.method()))writes.push(r.url())});
    assert.equal(await dialog.locator('label[for="grid-formula-text"] .required').isVisible(),true);
    assert.equal(await bar.getAttribute("aria-required"),"true");assert.equal(await bar.getAttribute("required"),null);
    const beforeFormula=await grid.locator("[data-grid-row][data-grid-column]").allTextContents();
    for(const bad of ["","SUM(A2)"]){
      await bar.fill(bad);await button("数式を確定").click();assert.match(await page.locator("#grid-message").innerText(),/=で始め/);
      assert.equal(await bar.inputValue(),bad);assert.equal(await bar.getAttribute("aria-invalid"),"true");
      assert.equal(await bar.evaluate(e=>document.activeElement===e),true,"[formula-action-focus]");
      assert.deepEqual(await grid.locator("[data-grid-row][data-grid-column]").allTextContents(),beforeFormula);assert.deepEqual(writes,[]);
    }
    await formula(1,1,"=A2*$D$1");assert.equal(await cell(1,1).innerText(),"10");
    assert.equal(await bar.getAttribute("aria-invalid"),null);assert.deepEqual(writes,[]);
    assert.match(await status.innerText(),/A2/);assert.match(await status.innerText(),/D1/);assert.equal(await cell(0,3).getAttribute("data-formula-reference"),"source");
    if(width===1280) await capture(page,"native-formula-eval",status); else await capture(page,"native-formula-eval-320",status);
    await dialog.getByText("コピー・連続入力・検索置換",{exact:true}).click();await button("選択範囲から連続入力").click();
    assert.equal(await cell(2,1).innerText(),"14");await click(2,1);assert.equal(await bar.inputValue(),"=A3*$D$1");
    await click(0,3);assert.equal(await cell(1,1).getAttribute("data-formula-reference"),"dependent");
    await button("セルを編集").click();await page.locator("#grid-value").fill("3");await button("セル入力を確定").click();
    assert.equal(await cell(1,1).innerText(),"15");assert.equal(await cell(2,1).innerText(),"21");
    if(width===1280) await capture(page,"native-formula-dependency",cell(2,1)); else await capture(page,"native-formula-dependency-320",cell(2,1));
    await click(0,2);await bar.fill("=SUM(");await select(1,0,2,0);await button("選択セルを消去").click();assert.match(await page.locator("#grid-message").innerText(),/未確定/);assert.equal(await cell(1,0).innerText(),"5");await button("選択範囲を数式へ挿入").click();
    assert.equal(await bar.inputValue(),"=SUM(A2:A3");await bar.press("End");await bar.press("Shift+Digit0");assert.equal(await bar.inputValue(),"=SUM(A2:A3)");await button("数式を確定").click();
    assert.equal(await cell(0,2).innerText(),"12");
    await formula(3,2,"=1/0");assert.equal(await cell(3,2).innerText(),"#DIV/0!");assert.match(await status.innerText(),/ゼロ/);
    if(width===1280) await capture(page,"native-formula-divzero",status); else await capture(page,"native-formula-divzero-320",status);
    await formula(3,3,"=E4");await formula(3,4,"=D4");
    assert.equal(await cell(3,3).innerText(),"#CYCLE!");assert.match(await status.innerText(),/D4 → E4 → D4/);
    if(width===1280) await capture(page,"native-formula-cycle",status); else await capture(page,"native-formula-cycle-320",status);
    await click(3,4);await button("セルを編集").click();await page.locator("#grid-value-kind").selectOption("number");await page.locator("#grid-value").fill("7");await button("セル入力を確定").click();
    assert.equal(await cell(3,3).innerText(),"7");assert.equal(await cell(1,1).innerText(),"15");
    await click(4,0);await bar.fill("="+ "1".repeat(2000));await button("数式を確定").click();assert.match(await page.locator("#grid-message").innerText(),/2,000/);
    assert.equal(await bar.inputValue(),"="+"1".repeat(2000));assert.equal(await bar.getAttribute("aria-invalid"),"true");assert.equal(await bar.evaluate(e=>document.activeElement===e),true);assert.deepEqual(writes,[]);
    if(width===1280) await capture(page,"native-formula-limit",page.locator("#grid-message")); else await capture(page,"native-formula-limit-320",page.locator("#grid-message"));await button("数式欄を取消").click();assert.equal(await cell(4,0).innerText(),"");assert.equal(await bar.getAttribute("aria-invalid"),null);
    // Range ref partially cut is refused; formula results and source remain.
    await click(1,0);await button("範囲を切り取り").click();await click(1,2);await page.locator("#grid-paste-mode").selectOption("all");await button("コピーした範囲を貼り付け").click();assert.match(await page.locator("#grid-message").innerText(),/一部/);assert.equal(await cell(1,0).innerText(),"5");
    await formula(0,2,"=A2+A3");await click(1,0);await button("範囲を切り取り").click();await click(1,2);await button("コピーした範囲を貼り付け").click();assert.equal(await cell(1,0).innerText(),"");assert.equal(await cell(1,1).innerText(),"15");await click(1,1);assert.equal(await bar.inputValue(),"=C2*$D$1");
    await click(0,0);await dialog.getByText("行の操作",{exact:true}).click();await button("行を挿入").click();await click(2,1);assert.equal(await bar.inputValue(),"=C3*$D$2");
    await click(1,3);await dialog.getByText("列の操作",{exact:true}).click();page.once("dialog",d=>d.accept());await button("列を削除").click();assert.equal(await cell(2,1).innerText(),"#REF!");
    if(width===1280) await capture(page,"native-formula-ref",cell(2,1)); else await capture(page,"native-formula-ref-320",cell(2,1));await button("行列・セルの操作を元に戻す").click();
    assert.equal(await cell(2,1).innerText(),"15");
    await button("本文へ反映して戻る").click();assert.equal(await dialog.isVisible(),false);assert.equal(await body.inputValue(),original);
    const inline=page.locator('#rich-body [data-inline-row="2"][data-inline-column="1"]');assert.equal(await inline.innerText(),"15");await inline.getByRole("button").click();assert.equal(await inline.locator("textarea").inputValue(),"=C3*$D$2");await inline.getByRole("button",{name:"B3 セル入力を取消"}).click();
    const pending=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");
    await button("下書きを保存").click();assert.equal((await pending).status(),200);
    const draft=(await api(resource+"/personal-draft","GET",undefined,writer)).draft,saved=draft.spreadsheet.tables[0].sheets[0];
    assert.equal(saved.calculation_version,1);assert.ok(saved.cells.some(c=>c.formula==="=C3*$D$2"&&c.result.value===15));
    const forged=JSON.parse(JSON.stringify(draft.spreadsheet));forged.tables[0].sheets[0].cells.find(c=>c.formula).result={kind:"number",value:999};
    const rejectedCache=await request(resource+"/personal-draft","PUT",{title:draft.title,text:draft.text,expected:draft.expected,generation:draft.generation,spreadsheet:forged},writer);
    assert.equal(rejectedCache.status(),422);assert.deepEqual((await api(resource+"/personal-draft","GET",undefined,writer)).draft.spreadsheet,draft.spreadsheet);
    assert.deepEqual((await api(resource,"GET",undefined,writer)).spreadsheet,initial.spreadsheet);
    await coverage.checkpoint("formula-"+width+"-edited",page);
    await page.reload();await button("自分の作業を読み込む").click();await button("整形編集").click();assert.equal(await inline.innerText(),"15");
    if(width===1280) await capture(page,"native-formula-draft",inline); else await capture(page,"native-formula-draft-320",inline);
    if(!mobile){
      await button("公開へ").click();const refused=page.waitForResponse(r=>r.url().endsWith("/revisions")&&r.request().method()==="POST");
      await button("即時公開する").click();assert.equal((await refused).status(),422);
      assert.deepEqual((await api(resource,"GET",undefined,writer)).spreadsheet,initial.spreadsheet);
      assert.deepEqual((await api(resource+"/personal-draft","GET",undefined,writer)).draft.spreadsheet,draft.spreadsheet);
      assert.equal(await body.inputValue(),original);assert.deepEqual(JSON.parse(await page.locator("#native-book").inputValue()),draft.spreadsheet);
      if(!await button("表を拡大表示").isVisible())await button("整形編集").click();
      await button("表を拡大表示").click();const errorCell=grid.getByRole("gridcell",{name:/#DIV\/0!/});assert.equal(await errorCell.count(),1);await errorCell.click();
      if(!await bar.isVisible())await dialog.getByText("数式バー",{exact:true}).click();await bar.fill("=0");await button("数式を確定").click();await button("本文へ反映して戻る").click();
      const savedCorrection=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");await button("下書きを保存").click();assert.equal((await savedCorrection).status(),200);
      const corrected=(await api(resource+"/personal-draft","GET",undefined,writer)).draft;
      await button("公開へ").click();const published=page.waitForResponse(r=>r.url().endsWith("/revisions")&&r.request().method()==="POST");
      await button("即時公開する").click();assert.equal((await published).status(),201);assert.deepEqual((await api(resource,"GET",undefined,writer)).spreadsheet,corrected.spreadsheet);
      const reader=await context.newPage();await reader.goto(origin+"#/documents/"+doc.id);const val=reader.locator('.native-table [data-native-row="2"][data-native-column="1"]');
      await val.waitFor({timeout:60000});assert.equal(await val.innerText(),"15");
    await capture(reader,"native-formula-reader",val);await coverage.checkpoint("formula-"+width+"-reader",reader);await reader.close();
      await coverage.checkpoint("formula-"+width+"-saved",page);await page.goto(origin+"#/workspace/"+doc.id);await page.reload();await body.waitFor({timeout:60000});await button("整形編集").click();await button("表を拡大表示").click();
      await click(2,1);if(!await bar.isVisible())await dialog.getByText("数式バー",{exact:true}).click();await bar.fill("=1+2");await button("数式を確定").click();await button("本文へ反映して戻る").click();
      const unsaved=JSON.parse(await page.locator("#native-book").inputValue());await api("groups/"+group.id,"PUT",{...groupData,members:[],expected:group.generation});
      const rejected=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");await button("下書きを保存").click();assert.equal((await rejected).status(),403);
      assert.deepEqual(JSON.parse(await page.locator("#native-book").inputValue()),unsaved);
      const ownerView=await api(resource+"?workspace=true");
      // 旧版そのものは引き続き読めるが、同じ管理シートを未検証形式へ降格して保存しない。
      const downgrade=await request(resource+"/revisions","POST",{expected:ownerView.settings.sequence,title:"旧版復元194",sections:initial.sections,spreadsheet:initial.spreadsheet});
      assert.equal(downgrade.status(),409);
      const safeOld=JSON.parse(JSON.stringify(initial.spreadsheet));safeOld.tables[0].sheets[0].calculation_version=1;
      const restored=await api(resource+"/revisions","POST",{expected:ownerView.settings.sequence,title:"計算契約を保持して旧版内容を復元",sections:initial.sections,spreadsheet:safeOld});
      assert.notEqual(restored.published,first.published);assert.deepEqual((await api(resource)).spreadsheet,safeOld);
    }
    await coverage.checkpoint("formula-"+width+"-final",page);
    return "formula-"+width;
  }finally{await context.close()}
};
