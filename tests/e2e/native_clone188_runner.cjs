// Independent real browser: cloned table inline edit, formatted export and same-version save/readback.
const assert=require("node:assert/strict");
const {chromium}=require("playwright");
const {join}=require("node:path");
const editClone=require("./native_clone188.cjs");
(async()=>{
  const origin="http://127.0.0.1:"+process.env.FUMITSUGI_TEST_PORT+"/";
  const browser=await chromium.launch({headless:true});
  const capture=async(page,name)=>{if(process.env.FUMITSUGI_LOCAL_EVIDENCE_DIR)await page.screenshot({path:join(process.env.FUMITSUGI_LOCAL_EVIDENCE_DIR,name+".png"),animations:"disabled"})};
  const context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:1000}}),external=[],errors=[];
  try{
    await context.route("**/*",r=>{if(new URL(r.request().url()).origin===new URL(origin).origin)return r.continue();external.push(r.request().url());return r.abort()});
    const owner={Authorization:"Bearer browser-fixture"},writer={Authorization:"Bearer editor-fixture"};
    async function api(path,method="GET",data,status=200,headers=owner){const response=await context.request.fetch(origin+"api/"+path,{method,data,headers});assert.equal(response.status(),status,path+" "+await response.text());return response.json()}
    assert.equal((await api("me")).native_spreadsheets,true);
    const groupData={kind:"プロジェクト",name:"合成・複製と表示値",leaders:["browser-user"],members:["writer"]};
    const group=await api("groups","POST",groupData,201);
    const doc=await api("documents","POST",{project:group.id,request_access:true},201),resource="documents/"+doc.id;
    const id=doc.id+"/clone188",marker=key=>"<!--表計算:"+key+"-->";
    // Explicit independently specified Markdown escape and expected decoded literal.
    const literal="前\\|後\\";
    const other="|別表|値|\n|---|---|\n|前\\\\\\|後\\\\|001|";
    const cells=[
      {row:"r1",column:"c1",input:{kind:"text",value:"001"}},
      {row:"r1",column:"c2",input:{kind:"text",value:"金額"}},
      {row:"r2",column:"c1",input:{kind:"text",value:literal}},
      {row:"r2",column:"c2",input:{kind:"blank",value:null},formula:"=1234",result:{kind:"number",value:1234},style:{number_format:"currency:JPY:0"}}
    ];
    const book={format_version:1,document:doc.id,placements:[{section:1,table:id}],tables:[{id,name:"合成の明細",sheets:[{id:"sheet",name:"明細",calculation_version:1,rows:[{id:"r1"},{id:"r2"}],columns:[{id:"c1"},{id:"c2"}],cells}]}]};
    const published=await api(resource+"/revisions","POST",{expected:doc.sequence,title:"公開原本",sections:[{heading:"明細",text:"合成の前文\n"+marker(id)+"\n\n"+other+"\n後文"}],spreadsheet:book},201);
    const initial=await api(resource);
    async function editor(){
      const page=await context.newPage();
      page.on("pageerror",e=>{errors.push(e.message);console.error("PAGE",e.message)});
      page.on("console",m=>{if(m.type()==="error")console.error("CONSOLE",m.text())});
      await page.addInitScript(()=>localStorage.setItem("access","editor-fixture"));
      await page.goto(origin+"#/workspace/"+doc.id);
      try{await page.locator("#body").waitFor({timeout:60000});}
      catch(e){console.error("DOCUMENT",page.url(),(await page.locator("body").innerText()).slice(0,2500));throw e}
      return page;
    }
    const page=await editor(),body=page.locator("#body"),button=name=>page.getByRole("button",{name,exact:true}),current=()=>page.locator("#native-book").inputValue().then(JSON.parse);
    await page.locator("#native-tools summary").click();
    await page.locator("#native-existing").selectOption(id);
    await button("表を複製").click();
    const clone=(await current()).tables.find(t=>t.id!==id);assert.ok(clone);
    const result=await editClone(page,id,clone.id,capture);assert.ok(result.text.includes(other));
    await page.locator("#native-existing").selectOption(clone.id);
    await button("整形編集").click();
    const display=await page.locator(`#rich-body [data-inline-table="${clone.id}"][data-inline-row="1"][data-inline-column="1"] button`).innerText();
    assert.equal(display,"¥1,234");
    await button("Markdown原文").click();
    if(!await page.locator("#native-tools").evaluate(el=>el.open))await page.locator("#native-tools summary").click();
    await page.locator("#native-existing").selectOption(clone.id);
    await button("Markdownを書き出す").click();
    const exported=await page.locator("#native-export").inputValue();
    assert.ok(exported.includes(display)&&exported.includes("複製だけ001")&&!exported.includes("=1234"));
    assert.match(await page.locator("#native-export-dialog").innerText(),/数式・結合・罫線・集計・グラフ・他シートは失われます/);
    assert.match(await page.locator("#native-export-dialog").innerText(),/セル内の改行は空白に置き換えます/);
    await capture(page,"markdown-export");
    await page.locator("#native-export-dialog").getByRole("button",{name:"閉じる"}).click();
    assert.deepEqual(await current(),result.after);assert.equal(await body.inputValue(),result.text);
    // The same exported cells must render normally and convert back into the same columns.
    await body.fill(result.text+"\n\n"+exported);
    await button("整形編集").click();
    const normal=page.locator('#rich-body [data-rich-block="table"]');
    assert.equal(await normal.count(),2);
    const displayedRow=index=>normal.nth(index).locator("tr").nth(1).locator("td");
    assert.deepEqual(await displayedRow(0).allInnerTexts(),[literal,"001"]);
    assert.deepEqual(await displayedRow(1).allInnerTexts(),[literal,display]);
    await normal.nth(1).scrollIntoViewIfNeeded();await capture(page,"ordinary-markdown-render");
    await button("Markdown原文").click();
    if(!await page.locator("#native-tools").evaluate(el=>el.open))await page.locator("#native-tools summary").click();
    await button("変換候補を更新").click();
    assert.equal(await page.locator("#native-candidate option").count(),2);
    await page.locator("#native-candidate").selectOption("1");
    await page.locator("#native-name").fill("再取込検証");
    await button("表計算に変換").click();await capture(page,"markdown-reimport-preview");await button("変換を確定").click();
    const roundtrip=await current();assert.equal(roundtrip.tables.length,3);
    const reused=roundtrip.tables.find(t=>![id,clone.id].includes(t.id)).sheets[0].cells;
    assert.deepEqual(reused.find(c=>c.row==="r2"&&c.column==="c1").input,{kind:"text",value:literal});
    assert.deepEqual(reused.find(c=>c.row==="r2"&&c.column==="c2").input,{kind:"text",value:display});
    await button("表計算の操作を元に戻す").click();
    assert.deepEqual(await current(),result.after);
    await body.fill(result.text);
    const save=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");
    await button("下書きを保存").click();assert.equal((await save).status(),200);
    const saved=(await api(resource+"/personal-draft","GET",undefined,200,writer)).draft;
    assert.equal(saved.text,result.text);assert.equal(saved.spreadsheet.tables.length,2);
    assert.deepEqual(saved.spreadsheet.tables.find(t=>t.id===id),initial.spreadsheet.tables[0]);
    const duplicate=saved.spreadsheet.tables.find(t=>t.id===clone.id);assert.equal(duplicate.sheets[0].cells[0].input.value,"複製だけ001");
    const formula=duplicate.sheets[0].cells.find(c=>c.row==="r2"&&c.column==="c2");
    assert.equal(formula.formula,"=1234");
    assert.deepEqual(formula.result,{kind:"number",value:1234});
    const reopened=await editor();await reopened.getByRole("button",{name:"自分の作業を読み込む",exact:true}).click();
    await reopened.waitForFunction(text=>document.querySelector("#body")?.value===text,saved.text,{timeout:60000});
    assert.deepEqual(JSON.parse(await reopened.locator("#native-book").inputValue()),saved.spreadsheet);
    await reopened.getByRole("button",{name:"整形編集",exact:true}).click();
    const cell=reopened.locator(`#rich-body [data-inline-table="${clone.id}"][data-inline-row="0"][data-inline-column="0"]`);
    await cell.getByRole("button").click();await cell.locator("textarea").fill("失効時の複製入力");await cell.getByRole("button",{name:"A1 セル入力を確定"}).click();
    const retained=await reopened.locator("#native-book").inputValue();
    await api("groups/"+group.id,"PUT",{...groupData,members:[],expected:group.generation});
    const deny=reopened.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");
    await reopened.getByRole("button",{name:"下書きを保存",exact:true}).click();assert.equal((await deny).status(),403);
    assert.equal(await reopened.locator("#native-book").inputValue(),retained);
    assert.equal(await reopened.locator("#body").inputValue(),saved.text);
    await capture(reopened,"revoked-input-retained");
    const currentPublished=await api(resource);assert.equal(currentPublished.id,published.published);
    assert.deepEqual(currentPublished.spreadsheet,initial.spreadsheet);
    assert.deepEqual(currentPublished.sections,initial.sections);
    assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
    console.log(JSON.stringify({case:"cloned-inline-formatted-export",tables:2,display,save:200,revoked:403,sourceUnchanged:true,publishedUnchanged:true,reopened:true,ordinaryRenderAndReimport:true,browser:browser.version(),externalRequests:0,pageErrors:0}));
  }finally{await context.close();await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
