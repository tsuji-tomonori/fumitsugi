const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
module.exports=async function nativeBatch193(browser,origin,width,external,errors,capture=async()=>{}){
  const mobile=width!==1280;
  const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:mobile?844:1000},isMobile:mobile,hasTouch:mobile});
  try{
    await coverage.route(context,origin,external);
    const owner={Authorization:"Bearer browser-fixture"},writer={Authorization:"Bearer editor-fixture"};
    async function request(resource,method="GET",data,headers=owner){return context.request.fetch(origin+"api/"+resource,{method,headers,data})}
    async function api(resource,method="GET",data,headers=owner){const res=await request(resource,method,data,headers);assert.ok(res.ok(),resource+" "+res.status()+" "+await res.text());return res.json()}
    const groupData={kind:"プロジェクト",name:"一括193 "+width,leaders:["browser-user"],members:["writer"]};
    const group=await api("groups","POST",groupData);
    const doc=await api("documents","POST",{project:group.id,request_access:true},writer),resource="documents/"+doc.id,id=doc.id+"/batch";
    const book={format_version:1,document:doc.id,placements:[{section:1,table:id}],tables:[{id,name:"帳票",sheets:[{
      id:"sheet",name:"明細",rows:Array.from({length:9},(_,i)=>({id:"r"+(i+1)})),columns:Array.from({length:5},(_,i)=>({id:"c"+(i+1)})),cells:[]
    },{id:"other",name:"変更対象外",rows:[{id:"r1"}],columns:[{id:"c1"}],cells:[{row:"r1",column:"c1",input:{kind:"text",value:"青別シート"}}]}]}]};
    const sections=[{heading:"帳票",text:"前\n<!--表計算:"+id+"-->\n後"}];
    const first=await api(resource+"/revisions","POST",{expected:doc.sequence,title:"一括193 "+width,sections,spreadsheet:book},writer);
    const initial=await api(resource,"GET",undefined,writer);
    const page=await context.newPage();page.on("pageerror",err=>errors.push(err.message));page.on("console",msg=>{if(msg.type()==="error")console.error(width,msg.text())});
    await page.addInitScript(()=>localStorage.setItem("access","editor-fixture"));
    await page.goto(origin+"#/workspace/"+doc.id);
    const button=n=>page.getByRole("button",{name:n,exact:true}),body=page.locator("#body");await body.waitFor({timeout:60000});
    const original=await body.inputValue();await button("整形編集").click();await button("表を拡大表示").click();
    const dialog=page.locator("#native-grid-dialog"),grid=page.locator("#grid-scroll"),cell=(r,c)=>grid.locator(`[data-grid-row="${r}"][data-grid-column="${c}"]`);
    const click=async(r,c)=>mobile?cell(r,c).tap():cell(r,c).click();
    async function select(r,c,tr,tc){await click(r,c);if(mobile){await button("タッチ範囲の終点を選択").tap();await click(tr,tc)}else await cell(tr,tc).click({modifiers:["Shift"]})}
    await click(0,0);await dialog.getByText("コピー・連続入力・検索置換",{exact:true}).click();
    const input="青商品\t001\n青商品\t\n\t=1+2";
    if(!mobile){
      await context.grantPermissions(["clipboard-read","clipboard-write"],{origin:new URL(origin).origin});await page.evaluate(s=>navigator.clipboard.writeText(s),input);
      await click(0,0);await page.keyboard.press("Control+V");
      await cell(0,0).getByText("青商品",{exact:true}).count().catch(()=>0);
    }else{await page.locator("#grid-paste-text").fill(input);await button("TSVを値として貼り付け").click()}
    assert.equal(await cell(0,0).innerText(),"青商品");assert.equal(await cell(0,1).innerText(),"001");assert.equal(await cell(1,1).innerText(),"");assert.equal(await cell(2,1).innerText(),"=1+2");
    if(width===1280) await capture(page,"native-batch-tsv",cell(2,1));
    else await capture(page,"native-batch-tsv-320",cell(2,1));
    await dialog.getByText("文字・表示書式",{exact:true}).click();await click(0,0);await page.locator("#grid-format-bold").selectOption("True");await button("選択範囲に文字・表示書式を適用").click();
    await select(0,0,2,1);await button("範囲をコピー").click();
    assert.match(await page.locator("#grid-paste-text").inputValue(),/'=1\+2/);
    await click(3,0);await page.locator("#grid-paste-mode").selectOption("transpose");await button("コピーした範囲を貼り付け").click();
    assert.equal(await cell(3,0).innerText(),"青商品");assert.equal(await cell(4,2).innerText(),"=1+2");assert.equal(await cell(3,0).evaluate(el=>getComputedStyle(el).fontWeight),"700");
    await click(0,0);await button("範囲を切り取り").click();assert.equal(await cell(0,0).innerText(),"青商品");
    await click(5,0);await page.locator("#grid-paste-mode").selectOption("all");await button("コピーした範囲を貼り付け").click();
    assert.equal(await cell(0,0).innerText(),"");assert.equal(await cell(5,0).innerText(),"青商品");
    await button("行列・セルの操作を元に戻す").click();assert.equal(await cell(0,0).innerText(),"青商品");assert.equal(await cell(5,0).innerText(),"");
    await button("表計算の操作をやり直す").click();assert.equal(await cell(0,0).innerText(),"");
    await click(5,0);await button("範囲をコピー").click();await click(5,1);await page.locator("#grid-paste-mode").selectOption("formats");await button("コピーした範囲を貼り付け").click();
    assert.equal(await cell(5,1).innerText(),"");assert.equal(await cell(5,1).evaluate(el=>getComputedStyle(el).fontWeight),"700");
    await click(6,0);await button("セルを編集").click();await page.locator("#grid-value-kind").selectOption("number");await page.locator("#grid-value").fill("1");await button("セル入力を確定").click();
    await click(7,0);await button("セルを編集").click();await page.locator("#grid-value-kind").selectOption("number");await page.locator("#grid-value").fill("3");await button("セル入力を確定").click();
    // [QA-190] 拒否された連続入力は元の全セルと入力値を変えず、APIへ書き込まない。
    const edits=[];page.on("request",r=>{if(r.url().startsWith(origin+"api/")&&["POST","PUT","PATCH","DELETE"].includes(r.method()))edits.push(r.url())});
    const values=()=>grid.locator("[data-grid-row][data-grid-column]").allTextContents();
    await click(6,0);const beforeFill=await values(),count=page.locator("#grid-fill-count");
    const direction=page.locator("#grid-fill-direction"),fill=button("選択範囲から連続入力");
    await direction.selectOption("right");await page.locator("#grid-fill-series").uncheck();
    assert.equal(await dialog.locator('label[for="grid-fill-count"] .required').isVisible(),true);assert.equal(await count.getAttribute("aria-required"),"true");assert.equal(await count.getAttribute("required"),null);
    for(const [n,error] of [["",/方向とセル数/],["0",/方向とセル数/],["1001",/方向とセル数/],["1000",/範囲外/]]){
      await count.fill(n);await fill.click();assert.match(await page.locator("#grid-message").innerText(),error);
      assert.equal(await count.inputValue(),n);assert.deepEqual(await values(),beforeFill);assert.equal(edits.length,0);
      assert.equal(await count.getAttribute("aria-invalid"),"true");assert.equal(await count.evaluate(e=>document.activeElement===e),true,"[fill-count-focus]");
    }
    await count.fill("1");await fill.click();assert.equal(await cell(6,1).innerText(),"1");assert.equal(await count.getAttribute("aria-invalid"),null);
    await button("行列・セルの操作を元に戻す").click();assert.deepEqual(await values(),beforeFill);
    await direction.selectOption("down");
    await select(6,0,7,0);await page.locator("#grid-fill-series").check();
    if(!mobile){
      await cell(8,0).scrollIntoViewIfNeeded();await grid.locator("[data-fill-handle]").scrollIntoViewIfNeeded();const h=await grid.locator("[data-fill-handle]").boundingBox(),t=await cell(8,0).boundingBox();
      await page.mouse.move(h.x+h.width/2,h.y+h.height/2);await page.mouse.down();await page.mouse.move(t.x+t.width/2,t.y+t.height/2,{steps:5});await page.mouse.up();
    }else await button("選択範囲から連続入力").click();
    assert.equal(await cell(8,0).innerText(),"5",await page.locator("#grid-message").innerText());
    if(width===1280) await capture(page,"native-batch-fill",cell(8,0));
    else await capture(page,"native-batch-fill-320",cell(8,0));
    // A calendar interval must cross February's leap day without collapsing a two-day step.
    async function batchInput(r,c,kind,value){
      await click(r,c);await button("セルを編集").click();
      await page.locator("#grid-value-kind").selectOption(kind);await page.locator("#grid-value").fill(value);
      await button("セル入力を確定").click();
    }
    await batchInput(6,2,"date","2024-02-27");await batchInput(7,2,"date","2024-02-29");
    await direction.selectOption("down");await count.fill("1");await page.locator("#grid-fill-series").check();
    await select(6,2,7,2);await fill.click();
    assert.equal(await cell(8,2).innerText(),"2024-03-02","[batch-calendar-interval]");
    await click(8,2);await button("セルを編集").click();
    assert.equal(await page.locator("#grid-value-kind").inputValue(),"date");
    assert.equal(await page.locator("#grid-value").inputValue(),"2024-03-02");
    await button("セル入力を取消").click();assert.deepEqual(edits,[]);
    // A generated out-of-bounds number or a non-series source must not alter any cell.
    await batchInput(6,3,"number","1000000000000000");await click(6,3);
    const beforeOverflow=await values();await fill.click();
    assert.match(await page.locator("#grid-message").innerText(),/数値の保存範囲を超えます/);
    assert.deepEqual(await values(),beforeOverflow);assert.deepEqual(edits,[]);
    await button("行列・セルの操作を元に戻す").click();assert.equal(await cell(6,3).innerText(),"");
    await batchInput(6,3,"text","不定");await click(6,3);const beforeNonSeries=await values();await fill.click();
    assert.match(await page.locator("#grid-message").innerText(),/数値または日付の範囲/);
    assert.deepEqual(await values(),beforeNonSeries);assert.deepEqual(edits,[]);
    await button("行列・セルの操作を元に戻す").click();assert.equal(await cell(6,3).innerText(),"");
    await click(8,0);
    const query=page.locator("#grid-search-query"),whole=page.locator("#grid-search-whole"),mode=page.locator("#grid-search-mode"),results=page.locator("#grid-search-results"),replacement=page.locator("#grid-replace-text");
    const search=button("セルを検索"),replaceAll=button("検索結果を一括置換"),replaceOne=button("選択した一件を置換"),confirm=button("対象を置換する"),cancel=button("置換を取消");
    assert.equal(await dialog.locator('label[for="grid-search-query"] .required').isVisible(),true);assert.equal(await query.getAttribute("aria-required"),"true");assert.equal(await query.getAttribute("required"),null);
    const beforeSearch=await values();await query.fill("");await search.click();assert.match(await page.locator("#grid-message").innerText(),/検索語と対象/);
    assert.equal(await query.inputValue(),"");assert.equal(await query.getAttribute("aria-invalid"),"true");assert.equal(await query.evaluate(e=>document.activeElement===e),true,"[search-query-focus]");
    assert.equal(await results.locator("option").count(),0);assert.deepEqual(await values(),beforeSearch);assert.deepEqual(edits,[]);
    await query.fill("青");await search.click();assert.equal(await results.locator("option").count(),4);assert.equal(await query.getAttribute("aria-invalid"),null);
    const preReplace=await values();await replacement.fill("赤");
    await whole.uncheck();await replaceAll.click();assert.match(await page.locator("#grid-message").innerText(),/検索条件が変化/);
    assert.equal(await page.locator("#grid-replace-confirm").isVisible(),false);assert.deepEqual(await values(),preReplace);
    await click(1,0);await search.click();assert.equal(await results.locator("option").count(),1);
    assert.match(await results.locator("option").innerText(),/^A2: 青商品$/);
    await results.selectOption("0");await button("選択した結果へ移動").click();assert.equal(await cell(1,0).getAttribute("aria-selected"),"true");
    await replaceOne.click();await whole.check();await confirm.click();
    assert.match(await page.locator("#grid-message").innerText(),/検索条件が変化/);assert.deepEqual(await values(),preReplace);
    await cancel.click();await whole.uncheck();await search.click();await results.selectOption("0");
    await replaceOne.click();await confirm.click();assert.equal(await cell(1,0).innerText(),"赤商品");assert.equal(await cell(5,0).innerText(),"青商品");
    await button("行列・セルの操作を元に戻す").click();assert.deepEqual(await values(),preReplace);
    await whole.check();await mode.selectOption("formulas");await query.fill("=1+2");await search.click();assert.equal(await results.locator("option").count(),0);
    await mode.selectOption("values");await search.click();assert.equal(await results.locator("option").count(),2);
    await query.fill("青");await search.click();assert.equal(await results.locator("option").count(),4);
    await replacement.fill("あ".repeat(8001));await replaceAll.click();await confirm.click();
    assert.match(await page.locator("#grid-message").innerText(),/8,000/);assert.equal(await replacement.inputValue(),"あ".repeat(8001));
    assert.equal(await replacement.getAttribute("aria-invalid"),"true");assert.equal(await replacement.evaluate(e=>document.activeElement===e),true,"[native-replace-value-focus]");
    assert.equal(await page.locator("#grid-replace-confirm").isVisible(),true);assert.deepEqual(await values(),preReplace);assert.equal(edits.length,0);
    await cancel.click();assert.equal(await page.locator("#grid-replace-confirm").isVisible(),false);
    assert.deepEqual((await api(resource,"GET",undefined,writer)).spreadsheet,initial.spreadsheet);
    await page.locator("#grid-replace-text").fill("赤");await button("検索結果を一括置換").click();
    assert.equal(await page.evaluate(()=>document.activeElement.id),"grid-replace-cancel");assert.match(await page.locator("#grid-replace-list").innerText(),/A2: 青商品/);
    if(width===1280) await capture(page,"native-replace-confirm",page.locator("#grid-replace-list"));
    else await capture(page,"native-replace-confirm-320",page.locator("#grid-replace-list"));
    await button("置換を取消").click();
    assert.equal(await cell(1,0).innerText(),"青商品");await button("検索結果を一括置換").click();await button("対象を置換する").click();assert.equal(await cell(1,0).innerText(),"赤商品");assert.equal(await replacement.getAttribute("aria-invalid"),null);
    await click(5,0);await page.locator("#grid-clear-mode").selectOption("formats");await button("選択範囲を消去").click();assert.equal(await cell(5,0).innerText(),"赤商品");
    await page.locator("#grid-clear-mode").selectOption("values");await button("選択範囲を消去").click();assert.equal(await cell(5,0).innerText(),"");
    await button("行列・セルの操作を元に戻す").click();assert.equal(await cell(5,0).innerText(),"赤商品");
    await button("行列・セルの操作を元に戻す").click();assert.equal(await cell(5,0).evaluate(el=>getComputedStyle(el).fontWeight),"700");
    if(width===1280) await capture(page,"native-clear-undo",cell(5,0));
    else await capture(page,"native-clear-undo-320",cell(5,0));
    await click(8,4);await page.locator("#grid-paste-text").fill("A\tB");await button("TSVを値として貼り付け").click();assert.match(await page.locator("#grid-message").innerText(),/範囲外/);assert.equal(await cell(8,4).innerText(),"");
    await page.locator("#grid-paste-text").fill("あ".repeat(8001));await button("TSVを値として貼り付け").click();assert.match(await page.locator("#grid-message").innerText(),/8,000/);
    const pasted=page.locator("#grid-paste-text");assert.equal(await pasted.getAttribute("aria-invalid"),"true");assert.equal(await pasted.evaluate(e=>document.activeElement===e),true,"[native-tsv-value-focus]");
    assert.equal(await pasted.inputValue(),"あ".repeat(8001));assert.equal(await cell(8,4).innerText(),"");assert.deepEqual(edits,[]);
    assert.equal(await page.locator("#grid-cell-editor").isVisible(),false);await button("本文へ反映して戻る").click();assert.equal(await dialog.isVisible(),false,await page.locator("#grid-message").innerText());assert.equal(await body.inputValue(),original);
    const pending=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");
    await button("下書きを保存").click();assert.equal((await pending).status(),200);
    const draft=(await api(resource+"/personal-draft","GET",undefined,writer)).draft,saved=draft.spreadsheet.tables[0].sheets[0];
    assert.deepEqual(draft.spreadsheet.tables[0].sheets.find(s=>s.id==="other"),initial.spreadsheet.tables[0].sheets.find(s=>s.id==="other"));
    assert.deepEqual(saved.cells.find(c=>c.row==="r3"&&c.column==="c2").input,{kind:"text",value:"=1+2"});
    assert.deepEqual(saved.cells.find(c=>c.row==="r9"&&c.column==="c1").input,{kind:"number",value:5});
    assert.deepEqual(saved.cells.find(c=>c.row==="r9"&&c.column==="c3").input,{kind:"date",value:"2024-03-02"});
    assert.deepEqual((await api(resource,"GET",undefined,writer)).spreadsheet,initial.spreadsheet);
    await coverage.checkpoint("batch-"+width+"-edited",page);
    await page.reload();await button("自分の作業を読み込む").click();await button("整形編集").click();
    const inline=page.locator('#rich-body [data-inline-row="8"][data-inline-column="0"]');assert.equal(await inline.innerText(),"5");
    assert.equal(await page.locator('#rich-body [data-inline-row="8"][data-inline-column="2"]').innerText(),"2024-03-02");
    if(!mobile){
      await button("公開へ").click();const published=page.waitForResponse(r=>r.url().endsWith("/revisions")&&r.request().method()==="POST");
      await button("即時公開する").click();assert.equal((await published).status(),201);
      assert.deepEqual((await api(resource,"GET",undefined,writer)).spreadsheet,draft.spreadsheet);
      const reader=await context.newPage();await reader.goto(origin+"#/documents/"+doc.id);
      const publicValue=reader.locator('.native-table [data-native-row="8"][data-native-column="0"]');await publicValue.waitFor({timeout:60000});assert.equal(await publicValue.innerText(),"5");await coverage.checkpoint("batch-"+width+"-reader",reader);await reader.close();
      await coverage.checkpoint("batch-"+width+"-saved",page);await page.goto(origin+"#/workspace/"+doc.id);await page.reload();await body.waitFor({timeout:60000});await button("整形編集").click();await button("表を拡大表示").click();
      await click(0,0);if(!await page.locator("#grid-batch-controls").evaluate(el=>el.open))await dialog.getByText("コピー・連続入力・検索置換",{exact:true}).click();await page.locator("#grid-paste-text").fill("新規");await button("TSVを値として貼り付け").click();await button("本文へ反映して戻る").click();
      const unsaved=JSON.parse(await page.locator("#native-book").inputValue());await api("groups/"+group.id,"PUT",{...groupData,members:[],expected:group.generation});
      const rejected=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");await button("下書きを保存").click();assert.equal((await rejected).status(),403);
      assert.deepEqual(JSON.parse(await page.locator("#native-book").inputValue()),unsaved);
      const ownerView=await api(resource+"?workspace=true"),restored=await api(resource+"/revisions","POST",{expected:ownerView.settings.sequence,title:"初版復元 193",sections:initial.sections,spreadsheet:initial.spreadsheet});
      assert.notEqual(restored.published,first.published);assert.deepEqual((await api(resource)).spreadsheet,initial.spreadsheet);
    }
    await coverage.checkpoint("batch-"+width+"-final",page);
    return "batch-"+width;
  }finally{await context.close()}
};
