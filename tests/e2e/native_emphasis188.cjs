const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
const {execFileSync}=require("node:child_process");
const {join}=require("node:path");
const fs=require("node:fs");
const {createHash}=require("node:crypto");
const format="fumitsugi:markdown-emphasis:v1";

module.exports=async function nativeEmphasis188(browser,origin,width,external,errors,capture=async()=>{}){
  const mobile=width!==1280;
  const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:mobile?844:1000},isMobile:mobile,hasTouch:mobile});
  try{
    await coverage.route(context,origin,external);
    const headers={Authorization:"Bearer browser-fixture"};
    async function api(resource,method="GET",data,status=200){const response=await context.request.fetch(origin+"api/"+resource,{method,data,headers});assert.equal(response.status(),status,resource+" "+await response.text());return response.json()}
    assert.equal((await api("me")).native_spreadsheets,true);
    const group=await api("groups","POST",{kind:"プロジェクト",name:"合成・部分強調 "+width,leaders:["browser-user"]},201);
    const doc=await api("documents","POST",{project:group.id},201),resource="documents/"+doc.id;
    const page=await context.newPage();page.on("pageerror",e=>{errors.push(e.message);console.error("PAGE",width,e.message)});
    page.on("console",msg=>{if(msg.type()==="error")console.error(width,msg.text())});
    await page.addInitScript(()=>localStorage.setItem("access","browser-fixture"));
    await page.goto(origin+"#/workspace/"+doc.id);
    const button=n=>page.getByRole("button",{name:n,exact:true}),body=page.locator("#body");
    await body.waitFor({timeout:60000});
    const raw="前**重要**後",legacy="**通常値**",ordinary="|別表|値|\n|---|---|\n|残す|001|";
    const source="## 明細\n|項目|通常|数値|式|\n|---|---|---:|---|\n|"+raw+"|\\\\**文字**|12.5|=1+2|\n|先==確認==後|**==同時==**|1|残す|\n\n"+ordinary;
    await body.fill(source);await page.locator("#title").fill("合成・部分強調 "+width);
    await page.locator("#native-tools summary").click();await button("変換候補を更新").click();
    assert.equal(await page.locator("#native-candidate option").count(),2);
    await page.locator("#native-candidate").selectOption("0");await page.locator("#native-name").fill("明細");
    await page.locator("#native-numeric").fill("3");await button("表計算に変換").click();
    assert.match(await page.locator("#native-confirm-preview").innerText(),/前\*\*重要\*\*後（Markdown強調表示・元文字列保持）/);
    if(mobile)await capture(page,"emphasis-convert-320",page.locator("#native-confirm-preview"));else await capture(page,"emphasis-convert-1280",page.locator("#native-confirm-preview"));
    await button("変換を確定").click();
    const original=await body.inputValue();assert.ok(original.includes(ordinary));
    const book=()=>page.locator("#native-book").inputValue().then(JSON.parse);
    const id=(await book()).tables[0].id;
    const value=(data,r,c)=>data.tables[0].sheets[0].cells.find(v=>v.row==="r"+(r+1)&&v.column==="c"+(c+1));
    assert.equal(value(await book(),1,0).input.value,raw);
    assert.equal(value(await book(),1,0).style.number_format,format);
    await button("整形編集").click();
    const inline=(r,c)=>page.locator(`#rich-body [data-inline-table="${id}"][data-inline-row="${r}"][data-inline-column="${c}"]`);
    assert.equal(await inline(1,0).locator("strong").innerText(),"重要");
    assert.equal(await inline(1,0).innerText(),"前重要後");
    assert.ok(await inline(1,0).locator("strong").evaluate(el=>Number(getComputedStyle(el).fontWeight)>=600));
    assert.equal(await inline(2,0).locator("mark").innerText(),"確認");
    assert.equal(await inline(2,1).locator("mark strong").innerText(),"同時");
    assert.equal(await inline(1,1).locator("strong").count(),0);
    assert.equal(await inline(1,2).innerText(),"12.5");
    if(mobile)await capture(page,"emphasis-inline-320",inline(1,0));else await capture(page,"emphasis-inline-1280",inline(1,0));
    async function change(r,c,text,kind){const cell=inline(r,c);await cell.getByRole("button").click();await cell.locator("select").selectOption(kind);await cell.locator("textarea").fill(text);await cell.getByRole("button",{name:/セル入力を確定/}).click()}
    // Newly typed literal stays literal; formula results that reference raw text also stay literal.
    await change(1,1,legacy,"text");await change(1,3,"=A2","formula");
    assert.equal(await inline(1,1).innerText(),legacy);assert.equal(await inline(1,1).locator("strong").count(),0);
    assert.equal(await inline(1,3).innerText(),raw);assert.equal(await inline(1,3).locator("strong").count(),0);
    assert.equal(value(await book(),1,3).result.value,raw);
    await inline(1,0).getByRole("button").click();
    assert.equal(await inline(1,0).locator("textarea").inputValue(),raw);
    await inline(1,0).getByRole("button",{name:/セル入力を取消/}).click();
    await button("表を拡大表示").click();
    const grid=page.locator("#grid-scroll"),cell=(r,c)=>grid.locator(`[data-grid-row="${r}"][data-grid-column="${c}"]`);
    await cell(1,0).click();assert.equal(await cell(1,0).locator("strong").innerText(),"重要");
    await page.locator("#native-grid-dialog").getByText("文字・表示書式",{exact:true}).click();
    const choose=async(code)=>{await page.locator("#grid-format-number_format").selectOption(code);await button("選択範囲に文字・表示書式を適用").click()};
    await choose("text");assert.equal(await cell(1,0).innerText(),raw);assert.equal(await cell(1,0).locator("strong").count(),0);
    await button("行列・セルの操作を元に戻す").click();assert.equal(await cell(1,0).locator("strong").innerText(),"重要");
    await button("文字・表示書式をコピー").click();await cell(1,1).click();await button("文字・表示書式を貼り付け").click();
    assert.equal(await cell(1,1).locator("strong").innerText(),"通常値");
    await button("文字・表示書式を解除").click();assert.equal(await cell(1,1).innerText(),legacy);
    await choose(format);assert.equal(await cell(1,1).locator("strong").innerText(),"通常値");
    await button("文字・表示書式を解除").click();assert.equal(await cell(1,1).innerText(),legacy);
    await cell(1,0).click();if(mobile)await capture(page,"emphasis-grid-320",cell(1,0));else await capture(page,"emphasis-grid-1280",cell(1,0));
    await button("本文へ反映して戻る").click();assert.equal(await body.inputValue(),original);
    assert.equal(await inline(1,0).locator("strong").innerText(),"重要");
    assert.equal(await inline(1,1).locator("strong").count(),0);
    const save=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");
    await button("下書きを保存").click();assert.equal((await save).status(),200);
    const draft=(await api(resource+"/personal-draft")).draft;
    assert.equal(draft.text,original);assert.equal(value(draft.spreadsheet,1,0).input.value,raw);
    assert.equal(value(draft.spreadsheet,1,0).style.number_format,format);
    assert.equal(value(draft.spreadsheet,1,1).input.value,legacy);
    assert.equal(value(draft.spreadsheet,1,3).result.value,raw);
    await page.reload();await button("自分の作業を読み込む").waitFor({timeout:60000});await button("自分の作業を読み込む").click();
    await button("整形編集").click();assert.equal(await inline(1,0).locator("strong").innerText(),"重要");
    await button("公開へ").click();const published=page.waitForResponse(r=>r.url().endsWith("/revisions")&&r.request().method()==="POST");
    await button("即時公開する").click();const release=await published;assert.equal(release.status(),201);
    const publishedRecord=await release.json(),view=await api(resource);
    assert.equal(view.id,publishedRecord.published);assert.deepEqual(view.spreadsheet,draft.spreadsheet);
    const reader=await context.newPage();reader.on("pageerror",e=>errors.push(e.message));
    await reader.addInitScript(()=>{window.printCalls=0;window.print=()=>{window.printCalls++}});
    await reader.goto(origin+"#/documents/"+doc.id);
    const read=(r,c)=>reader.locator(`.native-table[data-native-table="${id}"] [data-native-row="${r}"][data-native-column="${c}"]`);
    await read(1,0).waitFor({timeout:60000});assert.equal(await read(1,0).locator("strong").innerText(),"重要");
    assert.equal(await read(1,1).innerText(),legacy);assert.equal(await read(1,1).locator("strong").count(),0);
    assert.equal(await read(1,3).innerText(),raw);assert.equal(await read(1,3).locator("strong").count(),0);
    assert.equal(await read(2,0).locator("mark").innerText(),"確認");assert.equal(await read(2,1).locator("mark strong").innerText(),"同時");
    const rendered={
      marked:await read(1,0).innerText(),literal:await read(1,1).innerText(),
      numeric:await read(1,2).innerText(),formula:await read(1,3).innerText(),
      highlight:await read(2,0).locator("mark").innerText(),combined:await read(2,1).locator("mark strong").innerText()
    };
    if(mobile)await capture(reader,"emphasis-reader-320",read(1,0));else await capture(reader,"emphasis-reader-1280",read(1,0));
    await reader.getByText("表の出力・印刷",{exact:true}).click();
    const n=k=>reader.locator("#native-export-"+k),rb=t=>reader.getByRole("button",{name:t,exact:true});
    await n("range").fill("A1:D3");await n("formula").selectOption("value");
    const reviewed=reader.waitForResponse(r=>r.url().includes(resource+"?revision="));
    await rb("出力・印刷プレビューを作成").click();assert.equal((await reviewed).status(),200);
    await n("status").getByText("対象版と出力内容を確認しました。変換内容に同意して出力してください。",{exact:true}).waitFor();
    assert.match(await n("issues").innerText(),/Excel・CSVではMarkdown強調の表示を再現せず/);
    const printed=(r,c)=>n("preview").locator(`[data-export-row="${r}"][data-export-column="${c}"]`);
    assert.equal(await printed(2,1).locator("strong").innerText(),"重要");
    assert.equal(await printed(2,2).innerText(),legacy);assert.equal(await printed(2,4).innerText(),raw);
    assert.equal(await printed(2,4).locator("strong").count(),0);
    const printRevision=await n("preview").getAttribute("data-export-revision");
    assert.equal(printRevision,view.id);
    const printedValues={
      marked:await printed(2,1).innerText(),literal:await printed(2,2).innerText(),
      numeric:await printed(2,3).innerText(),formula:await printed(2,4).innerText(),
      highlight:await printed(3,1).locator("mark").innerText(),combined:await printed(3,2).locator("mark strong").innerText()
    };
    if(mobile)await capture(reader,"emphasis-print-preview-320",printed(2,1));else await capture(reader,"emphasis-print-preview-1280",printed(2,1));
    await n("ack").check();await rb("印刷・PDFへ").click();
    await reader.waitForFunction(()=>window.printCalls===1&&document.body.dataset.nativeExportPrint==="true");
    assert.equal(await reader.locator('#native-export-print-sheet [data-export-row="2"][data-export-column="1"] strong').innerText(),"重要");
    const bytes=await reader.pdf({printBackground:true,preferCSSPageSize:true});
    const pdf=execFileSync("pdftotext",["-","-"],{input:bytes,encoding:"utf8"});
    const compact=pdf.replace(/\s/g,"");
    for(const observed of ["前重要後","**通常値**","前**重要**後","12.5","先確認後","同時"])assert.ok(compact.includes(observed),observed);
    assert.ok(!compact.includes("秘密行")&&!compact.includes("秘密列")&&!compact.includes("==確認==")&&!compact.includes("**==同時==**"));
    const location=process.env.FUMITSUGI_EXPORT_PDF_DIR||process.env.FUMITSUGI_LOCAL_EVIDENCE_DIR;
    if(location){
      fs.mkdirSync(location,{recursive:true});
      fs.writeFileSync(join(location,"emphasis-print-"+width+".pdf"),bytes,{flag:"wx"});
      fs.writeFileSync(join(location,"emphasis-print-"+width+".txt"),pdf,{flag:"wx"});
    }
    const digest=data=>createHash("sha256").update(data).digest("hex");
    return {
      case:"emphasis-"+width,width,id,revision:view.id,printRevision,
      marked:true,literal:true,formulaRaw:true,print:true,pdf:true,save:200,publish:201,
      intent:value(draft.spreadsheet,1,0).style.number_format,sourceKept:draft.text===original,
      raw:{
        marked:value(draft.spreadsheet,1,0).input.value,literal:value(draft.spreadsheet,1,1).input.value,
        numeric:value(draft.spreadsheet,1,2).input.value,formula:value(draft.spreadsheet,1,3).result.value
      },
      rendered,printed:printedValues,pdfSha:digest(bytes),pdfTextSha:digest(Buffer.from(pdf,"utf8"))
    };
  }finally{await context.close()}
};
