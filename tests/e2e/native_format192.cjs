const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
module.exports=async function nativeFormat192(browser,origin,width,external,errors,capture=async()=>{}){
  const mobile=width!==1280;
  const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:mobile?844:1000},isMobile:mobile,hasTouch:mobile});
  try{
    await coverage.route(context,origin,external);
    const owner={Authorization:"Bearer browser-fixture"},writer={Authorization:"Bearer editor-fixture"};
    async function request(resource,method="GET",data,headers=owner){return context.request.fetch(origin+"api/"+resource,{method,headers,data})}
    async function api(resource,method="GET",data,headers=owner){const res=await request(resource,method,data,headers);assert.ok(res.ok(),resource+" "+res.status()+" "+await res.text());return res.json()}
    const groupData={kind:"プロジェクト",name:"書式192 "+width,leaders:["browser-user"],members:["writer"]};
    const group=await api("groups","POST",groupData);
    const doc=await api("documents","POST",{project:group.id,request_access:true},writer),resource="documents/"+doc.id,id=doc.id+"/format";
    const book={format_version:1,document:doc.id,placements:[{section:1,table:id}],tables:[{id,name:"帳票",sheets:[{
      id:"sheet",name:"明細",rows:Array.from({length:3},(_,i)=>({id:"r"+(i+1)})),columns:Array.from({length:4},(_,i)=>({id:"c"+(i+1)})),
      cells:[
        {row:"r1",column:"c1",input:{kind:"number",value:0.125}},{row:"r1",column:"c2",input:{kind:"text",value:"001"}},
        {row:"r1",column:"c3",input:{kind:"text",value:"12345678901234567890"}},{row:"r1",column:"c4",input:{kind:"date",value:"2024-02-29"}},
        {row:"r2",column:"c1",input:{kind:"number",value:-1234.5}},{row:"r2",column:"c2",input:{kind:"time",value:"23:59"}},{row:"r2",column:"c3",input:{kind:"number",value:0}}
      ]
    }]}]};
    const sections=[{heading:"帳票",text:"前\n<!--表計算:"+id+"-->\n後"}];
    const first=await api(resource+"/revisions","POST",{expected:doc.sequence,title:"書式192 "+width,sections,spreadsheet:book},writer);
    const initial=await api(resource,"GET",undefined,writer);
    const page=await context.newPage();page.on("pageerror",err=>errors.push(err.message));page.on("console",msg=>{if(msg.type()==="error")console.error(width,msg.text())});
    await page.addInitScript(()=>localStorage.setItem("access","editor-fixture"));
    await page.goto(origin+"#/workspace/"+doc.id);
    const button=n=>page.getByRole("button",{name:n,exact:true}),body=page.locator("#body");await body.waitFor({timeout:60000});
    const original=await body.inputValue();await button("整形編集").click();await button("表を拡大表示").click();
    const dialog=page.locator("#native-grid-dialog"),grid=page.locator("#grid-scroll"),cell=(r,c)=>grid.locator(`[data-grid-row="${r}"][data-grid-column="${c}"]`);
    const click=async(r,c)=>mobile?cell(r,c).tap():cell(r,c).click();
    async function select(r,c,tr,tc){await click(r,c);if(mobile){await button("タッチ範囲の終点を選択").tap();await click(tr,tc)}else await cell(tr,tc).click({modifiers:["Shift"]})}
    await click(0,0);await dialog.getByText("文字・表示書式",{exact:true}).click();
    const choice=async(k,v)=>page.locator("#grid-format-"+k).selectOption(String(v));
    const apply=()=>button("選択範囲に文字・表示書式を適用").click();
    await choice("number_format","percent:1");assert.match(await page.locator("#grid-format-example").innerText(),/12.5%/);
    if(width===1280) await capture(page,"native-format-example",page.locator("#grid-format-example"));
    else await capture(page,"native-format-example-320",page.locator("#grid-format-example"));
    const styleWrites=[],styleBook=await page.locator("#native-book").inputValue(),beforeStyle=await cell(0,0).getAttribute("style");
    page.on("request",r=>{if(r.url().startsWith(origin+"api/")&&r.method()!=="GET")styleWrites.push(r.url())});
    for(const key of ["foreground","background"]){
      const field=page.locator("#grid-format-"+key);
      for(const raw of ["#12345","red","#zzzzzz"]){
        await field.fill(raw);await apply();assert.match(await page.locator("#grid-message").innerText(),/書式の値/);
        assert.equal(await field.inputValue(),raw);assert.equal(await field.getAttribute("aria-invalid"),"true");
        assert.equal(await field.evaluate(e=>document.activeElement===e),true,"[format-color-focus]");
        assert.equal(await cell(0,0).getAttribute("style"),beforeStyle);assert.equal(await page.locator("#native-book").inputValue(),styleBook);assert.deepEqual(styleWrites,[]);
      }
      await field.fill("");
    }
    await choice("font","serif");await choice("font_size",18);await choice("bold","True");await choice("italic","True");await choice("alignment","center");await page.locator("#grid-format-foreground").fill("#223366");await apply();
    assert.equal(await cell(0,0).innerText(),"12.5%");assert.equal(await cell(0,0).evaluate(el=>getComputedStyle(el).fontSize),"18px");assert.equal(await page.locator("#grid-format-foreground").getAttribute("aria-invalid"),null);assert.equal(await page.locator("#grid-format-background").getAttribute("aria-invalid"),null);
    await button("セルを編集").click();assert.equal(await page.locator("#grid-value").inputValue(),"0.125");
    if(width===1280) await capture(page,"native-format-raw-value",page.locator("#grid-value"));
    else await capture(page,"native-format-raw-value-320",page.locator("#grid-value"));
    await button("セル入力を取消").click();
    await click(1,0);await choice("number_format","currency:JPY:1");await choice("negative","parentheses");await apply();assert.equal(await cell(1,0).innerText(),"(¥1,234.5)");
    await click(1,2);await choice("zero","dash");await apply();assert.equal(await cell(1,2).innerText(),"—");
    await click(0,0);await button("文字・表示書式をコピー").click();await click(0,1);await button("文字・表示書式を貼り付け").click();assert.equal(await cell(0,1).innerText(),"001");
    await select(0,0,1,2);assert.match(await page.locator("#grid-format-mixed").innerText(),/表示形式/);
    await choice("underline","True");await choice("strikethrough","True");await choice("vertical","middle");await choice("wrap","True");await page.locator("#grid-format-background").fill("#e6edf6");await apply();
    assert.equal(await cell(0,0).innerText(),"12.5%");assert.equal(await cell(0,1).innerText(),"001");
    assert.equal(await cell(1,0).innerText(),"(¥1,234.5)");assert.equal(await cell(0,0).evaluate(el=>getComputedStyle(el).backgroundColor),"rgb(230, 237, 246)");
    await click(0,1);await button("文字・表示書式を解除").click();assert.equal(await cell(0,1).innerText(),"001");await button("行列・セルの操作を元に戻す").click();
    assert.equal(await cell(0,1).evaluate(el=>getComputedStyle(el).fontSize),"18px");
    await click(2,0);await button("セルを編集").click();await page.locator("#grid-value-kind").selectOption("time");await page.locator("#grid-value").fill("24:00");await button("セル入力を確定").click();
    assert.equal(await page.locator("#grid-cell-editor").isVisible(),true);await page.locator("#grid-value").fill("08:30");await button("セル入力を確定").click();assert.equal(await cell(2,0).innerText(),"08:30");
    await button("本文へ反映して戻る").click();assert.equal(await body.inputValue(),original);
    const inline=page.locator('#rich-body [data-inline-row="0"][data-inline-column="0"]');assert.equal(await inline.innerText(),"12.5%");
    await inline.getByRole("button").click();assert.equal(await inline.locator("textarea").inputValue(),"0.125");await inline.getByRole("button",{name:/取消/}).click();
    await page.locator("#preview").click();const preview=page.locator('#preview-content [data-inline-row="0"][data-inline-column="0"]');
    await preview.waitFor();assert.equal(await preview.innerText(),"12.5%");
    const pending=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");
    await button("下書きを保存").click();assert.equal((await pending).status(),200);assert.deepEqual(styleWrites,[origin+"api/"+resource+"/personal-draft"]);
    const draft=(await api(resource+"/personal-draft","GET",undefined,writer)).draft,saved=draft.spreadsheet.tables[0].sheets[0];
    assert.equal(saved.cells.find(c=>c.row==="r1"&&c.column==="c1").input.value*8,1);
    assert.equal(saved.cells.find(c=>c.row==="r1"&&c.column==="c2").input.value,"001");
    assert.equal(saved.cells.find(c=>c.row==="r1"&&c.column==="c3").input.value,"12345678901234567890");
    assert.deepEqual(saved.cells.find(c=>c.row==="r3"&&c.column==="c1").input,{kind:"time",value:"08:30"});
    assert.deepEqual((await api(resource,"GET",undefined,writer)).spreadsheet,initial.spreadsheet);
    await coverage.checkpoint("format-"+width+"-edited",page);
    await page.reload();await button("自分の作業を読み込む").click();await button("整形編集").click();assert.equal(await inline.innerText(),"12.5%");
    if(!mobile){
      await button("公開へ").click();const published=page.waitForResponse(r=>r.url().endsWith("/revisions")&&r.request().method()==="POST");
      await button("即時公開する").click();assert.equal((await published).status(),201);
      assert.deepEqual((await api(resource,"GET",undefined,writer)).spreadsheet,draft.spreadsheet);
      const reader=await context.newPage();await reader.goto(origin+"#/documents/"+doc.id);
      const rendered=reader.locator('.native-table [data-native-row="0"][data-native-column="0"]');
      await rendered.waitFor({timeout:60000});assert.equal(await rendered.innerText(),"12.5%");assert.equal(await rendered.evaluate(el=>getComputedStyle(el).fontSize),"18px");
      await reader.emulateMedia({media:"print"});assert.equal(await rendered.innerText(),"12.5%");await coverage.checkpoint("format-"+width+"-reader",reader);await reader.close();
      await page.goto(origin+"#/workspace/"+doc.id);await body.waitFor();await button("整形編集").click();await button("表を拡大表示").click();
      await click(0,0);await dialog.getByText("文字・表示書式",{exact:true}).click();await button("文字・表示書式を解除").click();await button("本文へ反映して戻る").click();
      const unsaved=JSON.parse(await page.locator("#native-book").inputValue());await api("groups/"+group.id,"PUT",{...groupData,members:[],expected:group.generation});
      const rejected=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");await button("下書きを保存").click();assert.equal((await rejected).status(),403);
      assert.deepEqual(JSON.parse(await page.locator("#native-book").inputValue()),unsaved);
      const ownerView=await api(resource+"?workspace=true"),restored=await api(resource+"/revisions","POST",{expected:ownerView.settings.sequence,title:"初版復元 192",sections:initial.sections,spreadsheet:initial.spreadsheet});
      assert.notEqual(restored.published,first.published);assert.deepEqual((await api(resource)).spreadsheet,initial.spreadsheet);
    }
    await coverage.checkpoint("format-"+width+"-final",page);
    return "format-"+width;
  }finally{await context.close()}
};
