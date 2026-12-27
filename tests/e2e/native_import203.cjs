const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
const fixtures=require("./native_import_fixture.json");
module.exports=async function nativeImport203(browser,origin,width,external,errors,capture=async()=>{}){
  const mobile=width!==1280,context=await browser.newContext({locale:"ja-JP",viewport:{width,height:mobile?844:1000},isMobile:mobile,hasTouch:mobile});
  try{
    await coverage.route(context,origin,external);
    const owner={Authorization:"Bearer browser-fixture"},writer={Authorization:"Bearer editor-fixture"},reviewer={Authorization:"Bearer review-fixture"},reader={Authorization:"Bearer reader-fixture"};
    async function request(resource,method="GET",data,headers=owner){return context.request.fetch(origin+"api/"+resource,{method,data,headers})}
    async function api(resource,method="GET",data,headers=owner){const r=await request(resource,method,data,headers);assert.ok(r.ok(),resource+" "+r.status()+" "+await r.text());return r.json()}
    const groupData={kind:"プロジェクト",name:"表取込203 "+width,leaders:["reviewer"],members:["writer"]};
    const group=await api("groups","POST",groupData),doc=await api("documents","POST",{project:group.id,steps:["project_leader"]},writer),resource="documents/"+doc.id;
    const title="表取込203 "+width,sections=[{heading:"帳票",text:"前\n後"}],attachments=[{name:"原本.xlsx",data:fixtures.xlsx}];
    const first=await api(resource+"/revisions","POST",{expected:doc.sequence,title,sections,attachments},writer);
    const initial=await api(resource+"/votes","POST",{revision:first.draft,expected:first.sequence,accept:true},reviewer),old=await api(resource,"GET",undefined,reader);
    const page=await context.newPage(),writes=[];page.on("pageerror",e=>errors.push(e.message));page.on("console",msg=>{if(msg.type()==="error")console.error(width,msg.text())});
    page.on("request",r=>{if(r.url().includes("/api/documents/")&&r.method()!=="GET")writes.push(r.url())});
    await page.addInitScript(()=>localStorage.setItem("access","editor-fixture"));await page.goto(origin+"#/workspace/"+doc.id);
    const button=n=>page.getByRole("button",{name:n,exact:true}),body=page.locator("#body"),n=k=>page.locator("#native-import-"+k);await body.waitFor({timeout:60000});
    const original=await body.inputValue(),book=()=>page.locator("#native-book").inputValue().then(JSON.parse);
    await page.getByText("Excel・CSVの内容を表へ取り込む",{exact:true}).click();
    for(const key of ["file","name"]){
      assert.equal(await page.locator(`label[for="native-import-${key}"] .required`).isVisible(),true,"[import-action-required-marker]");
      assert.equal(await n(key).getAttribute("aria-required"),"true");assert.equal(await n(key).getAttribute("required"),null);
    }
    await button("ファイル内容を確認").click();await n("status").filter({hasText:"一つ選択"}).waitFor();
    assert.equal(await n("file").getAttribute("aria-invalid"),"true");assert.equal(await n("file").evaluate(e=>document.activeElement===e),true);
    assert.equal(await body.inputValue(),original);assert.equal(await book(),null);assert.deepEqual(writes,[]);
    if(await page.locator("#keep-files").count())await page.locator("#keep-files").selectOption(["原本.xlsx"]);
    const readBytes=async(name,buffer,mimeType)=>{await n("file").setInputFiles({name,mimeType,buffer});await button("ファイル内容を確認").click();await page.waitForFunction(()=>{const text=document.querySelector("#native-import-status").textContent;return !document.querySelector("#native-import-read").disabled && text!=="" && !text.startsWith("選択したファイルを確認") && !text.startsWith("ファイルを解析しています")});};
    const read=(name,key,mimeType)=>readBytes(name,Buffer.from(fixtures[key],"base64"),mimeType);
    await read("破損.xlsx","broken","application/vnd.openxmlformats-officedocument.spreadsheetml.sheet");assert.match(await n("status").innerText(),/破損|暗号化|未対応/);
    if(mobile)await capture(page,"native-import-damaged-320",n("status"));else await capture(page,"native-import-damaged",n("status"));
    assert.equal(await body.inputValue(),original);assert.equal(await book(),null);
    await coverage.checkpoint("import-"+width+"-corrupt",page);
    const securityDraft=await api(resource+"/personal-draft","GET",undefined,writer),securityBook=await book(),securityExternal=external.length;
    const xlsxMime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet";
    async function unchanged(){
      assert.equal(await body.inputValue(),original);assert.deepEqual(await book(),securityBook);
      assert.deepEqual(await api(resource+"/personal-draft","GET",undefined,writer),securityDraft);
      const view=await api(resource,"GET",undefined,reader);
      assert.equal(view.id,old.id);assert.deepEqual(view.sections,old.sections);assert.deepEqual(view.spreadsheet,old.spreadsheet);
      assert.deepEqual(view.attachments,old.attachments);
      assert.deepEqual(await (await request(resource+"/attachments/"+encodeURIComponent("原本.xlsx"),"GET",undefined,reader)).body(),Buffer.from(fixtures.xlsx,"base64"));
      assert.deepEqual(writes,[],"[import-security-no-write]");assert.equal(external.length,securityExternal,"[import-security-no-external]");
    }
    async function cancelSecurity(){
      await button("ファイル取込を取消").click();
      assert.match(await n("status").innerText(),/取り込みを取り消しました/);
      assert.equal(await n("file").evaluate(el=>el.files.length),0);assert.equal(await n("preview").innerText(),"");
      assert.equal(await n("apply").isDisabled(),true);await unchanged();
    }
    // Real file chooser and parser refusal; no external endpoint is contacted.
    for(const [key,message] of [
      ["external",/文書参照が不正/],["macro",/マクロ付き/],["traversal",/安全に展開できない/],
      ["expanded",/展開容量または構成が上限/],["crc",/圧縮データが破損/]
    ]){
      const raw=Buffer.from(fixtures.security[key],"base64");
      await readBytes(key+".xlsx",raw,xlsxMime);
      assert.match(await n("status").innerText(),message,"[import-security-refused] "+key);
      assert.equal(await n("xlsx").isVisible(),false);assert.equal(await n("preview").innerText(),"");
      assert.equal(await n("apply").isDisabled(),true);assert.equal(await n("loss").isChecked(),false);
      assert.deepEqual(Buffer.from(await n("file").evaluate(async el=>Array.from(new Uint8Array(await el.files[0].arrayBuffer())))),raw);
      await unchanged();await cancelSecurity();
    }
    const unknown=Buffer.from(fixtures.security.unknown,"base64");
    await readBytes("unknown.xlsx",unknown,xlsxMime);await n("sheet").selectOption("明細 1");
    await n("range").fill("A1:B1");await button("取込プレビューを作成").click();
    assert.match(await n("status").innerText(),/確定できない項目/,"[import-unknown-blocked]");
    assert.match(await n("issues").innerText(),/A1.*確定値不明.*取込不可/);
    const unknownPreview=await n("preview").innerText();
    assert.match(unknownPreview,/r1\/c1: blank(?: |\n|$)/);
    assert.doesNotMatch(unknownPreview,/r1\/c1: number 0/);
    assert.match(unknownPreview,/r1\/c2: number 7/);
    assert.equal(await n("apply").isDisabled(),true);
    assert.equal(await n("loss").isChecked(),false);assert.equal(await n("loss").getAttribute("aria-required"),null);
    assert.deepEqual(Buffer.from(await n("file").evaluate(async el=>Array.from(new Uint8Array(await el.files[0].arrayBuffer())))),unknown);
    await unchanged();await cancelSecurity();
    await read("原本.xlsx","xlsx","application/vnd.openxmlformats-officedocument.spreadsheetml.sheet");
    assert.equal(await n("sheet").locator("option").count(),2,await n("status").innerText());await n("sheet").selectOption("別シート");assert.equal(await n("range").inputValue(),"A1");await button("取込プレビューを作成").click();assert.match(await n("preview").innerText(),/number 99/);
    if(mobile)await capture(page,"native-import-other-sheet-320",n("preview"));else await capture(page,"native-import-other-sheet",n("preview"));
    await n("sheet").selectOption("明細 1");await n("name").fill("検証表");
    assert.equal(await page.locator('label[for="native-import-range"] .required').isVisible(),true);assert.equal(await n("range").getAttribute("aria-required"),"true");
    await n("range").fill("");await button("取込プレビューを作成").click();await n("status").filter({hasText:"A1形式"}).waitFor();
    assert.equal(await n("range").getAttribute("aria-invalid"),"true");assert.equal(await n("range").evaluate(e=>document.activeElement===e),true,"[import-range-focus]");assert.equal(await n("range").inputValue(),"");assert.equal(await book(),null);assert.equal(await body.inputValue(),original);assert.deepEqual(writes,[]);
    await n("range").fill("A1:D4");await button("取込プレビューを作成").click();assert.equal(await n("range").getAttribute("aria-invalid"),null);
    assert.match(await n("preview").innerText(),/number 30 数式 =SUM\(B2:B3\)/);assert.match(await n("preview").innerText(),/text 001/);assert.match(await n("preview").innerText(),/date 2024-01-01/);assert.match(await n("preview").innerText(),/結合/);assert.match(await n("preview").innerText(),/117px/);
    if(mobile)await capture(page,"native-import-xlsx-preview-320",n("preview"));else await capture(page,"native-import-xlsx-preview",n("preview"));
    assert.match(await n("issues").innerText(),/D3.*確定済みセル値/);assert.match(await n("issues").innerText(),/グラフ/);
    await coverage.checkpoint("import-"+width+"-preview",page);
    await n("issues").evaluate(el=>el.scrollIntoView({block:"center"}));
    if(mobile)await capture(page,"native-import-loss-320",n("issues"));else await capture(page,"native-import-loss",n("issues"));
    const lossMarker=page.locator("#native-import-loss-required");
    assert.equal(await lossMarker.isVisible(),true);assert.equal(await n("loss").getAttribute("aria-required"),"true");assert.equal(await n("loss").getAttribute("required"),null);
    const rejectedPreview=await n("preview").innerText();await button("新規表として取り込む").click();assert.match(await n("status").innerText(),/同意/);
    assert.equal(await n("loss").getAttribute("aria-invalid"),"true");assert.equal(await n("loss").evaluate(e=>document.activeElement===e),true,"[import-loss-focus]");assert.equal(await n("loss").isChecked(),false);assert.equal(await n("preview").innerText(),rejectedPreview);assert.deepEqual(writes,[]);
    if(mobile)await capture(page,"native-import-refused-320",n("status"));else await capture(page,"native-import-refused",n("status"));assert.equal(await book(),null);assert.equal(await body.inputValue(),original);
    await n("loss").check();
    const beforeImport=await n("preview").innerText();
    for(const [bad,message] of [["　","表名を入力"],["😀".repeat(201),"表名は200文字以内"]]){
      await n("name").fill(bad);await button("新規表として取り込む").click();await n("status").filter({hasText:message}).waitFor();
      assert.equal(await n("name").inputValue(),bad);assert.equal(await n("name").getAttribute("aria-invalid"),"true");
      assert.equal(await n("name").evaluate(e=>document.activeElement===e),true,"[import-action-error-focus]");
      assert.equal(await n("preview").innerText(),beforeImport);assert.equal(await body.inputValue(),original);assert.equal(await book(),null);
      assert.deepEqual(writes,[],"[import-action-no-write]");
    }
    await n("name").fill("検証表");await body.evaluate(e=>e.setSelectionRange(e.value.length,e.value.length));await button("新規表として取り込む").click();assert.match(await n("status").innerText(),/元ファイルと添付は変更していません/);
    assert.equal(await n("name").getAttribute("aria-invalid"),null);assert.equal(await n("file").getAttribute("aria-invalid"),null);
    assert.equal(await lossMarker.isVisible(),false);assert.equal(await n("loss").getAttribute("aria-required"),null);assert.equal(await n("loss").getAttribute("aria-invalid"),null);
    if(mobile)await capture(page,"native-import-applied-320",n("status"));else await capture(page,"native-import-applied",n("status"));
    const xlsx=(await book()).tables[0];assert.equal(xlsx.name,"検証表");assert.equal(xlsx.sheets[0].cells.find(c=>c.row==="r4"&&c.column==="c4").result.value,154);assert.equal(xlsx.sheets[0].cells.find(c=>c.row==="r3"&&c.column==="c4").input.value,77);
    const afterXlsx=await body.inputValue();assert.ok(afterXlsx.includes("<!--表計算:"+xlsx.id+"-->"));
    await coverage.checkpoint("import-"+width+"-accepted",page);
    for(const key of ["utf8","cp932"]){
      const previousCsvBody=await body.inputValue(),previousCsvBook=await book(),previousCsvDraft=await api(resource+"/personal-draft","GET",undefined,writer);
      await read(key+".csv",key,"text/csv");
      if(key==="cp932"){
        // Incorrect initial UTF-8 decoding is attributable to the encoding field, not the selected file.
        assert.match(await n("status").innerText(),/文字コード/);
        assert.equal(await n("encoding").getAttribute("aria-invalid"),"true","[import-csv-encoding-focus]");
        assert.equal(await n("encoding").evaluate(e=>document.activeElement===e),true);
        assert.equal(await n("file").evaluate(e=>e.files[0].name),"cp932.csv");
        assert.deepEqual(Buffer.from(await n("file").evaluate(async e=>Array.from(new Uint8Array(await e.files[0].arrayBuffer())))),Buffer.from(fixtures.cp932,"base64"));
        assert.equal(await n("preview").innerText(),"");assert.equal(await n("apply").isDisabled(),true);
        assert.equal(await body.inputValue(),previousCsvBody);assert.deepEqual(await book(),previousCsvBook);
        assert.deepEqual(writes,[]);
      }
      await n("encoding").selectOption(key==="cp932"?"cp932":"utf-8-sig");
      assert.equal(await n("encoding").getAttribute("aria-invalid"),null);
      if(key==="cp932"){if(mobile)await capture(page,"native-import-cp932-320",n("encoding"));else await capture(page,"native-import-cp932",n("encoding"))}
      else {if(mobile)await capture(page,"native-import-utf8-320",n("encoding"));else await capture(page,"native-import-utf8",n("encoding"))}

      await n("header").uncheck();await n("header").check();await n("delimiter").selectOption("semicolon");await n("delimiter").selectOption("comma");await page.locator("#native-import-column-2").selectOption("number");await page.locator("#native-import-column-3").selectOption("date");
      await button("取込プレビューを作成").click();assert.match(await n("preview").innerText(),/text 001/);assert.match(await n("preview").innerText(),/text =1\+2/);assert.match(await n("preview").innerText(),/date 2024-02-29/);assert.match(await n("preview").innerText(),/カンマ,あり/);
      if(key==="utf8"){if(mobile)await capture(page,"native-import-csv-preview-320",n("preview"));else await capture(page,"native-import-csv-preview",n("preview"))}

      const conversionBefore=await n("preview").innerText(),csvBefore=await book(),bodyBefore=await body.inputValue();
      await n("loss").check();assert.equal(await n("loss").isChecked(),true);
      await page.locator("#native-import-column-2").selectOption("text");
      assert.equal(await n("preview").innerText(),"","[import-csv-type-invalidate]");
      assert.match(await n("status").innerText(),/プレビューを作り直/);
      assert.equal(await n("loss").isChecked(),false);
      assert.equal(await n("loss").getAttribute("aria-required"),null);
      assert.equal(await n("apply").isDisabled(),true);
      await page.locator("#native-import-column-2").selectOption("number");
      assert.equal(await n("preview").innerText(),"");
      assert.equal(await n("loss").isChecked(),false,"[import-csv-no-old-consent]");
      assert.equal(await n("apply").isDisabled(),true);
      assert.deepEqual(await book(),csvBefore);assert.equal(await body.inputValue(),bodyBefore);assert.deepEqual(writes,[]);
      assert.deepEqual(await api(resource+"/personal-draft","GET",undefined,writer),previousCsvDraft);
      assert.deepEqual(Buffer.from(await n("file").evaluate(async e=>Array.from(new Uint8Array(await e.files[0].arrayBuffer())))),Buffer.from(fixtures[key],"base64"));
      await button("取込プレビューを作成").click();assert.equal(await n("preview").innerText(),conversionBefore);
      assert.equal(await n("loss").getAttribute("aria-required"),"true");assert.equal(await n("loss").isChecked(),false);
      await button("新規表として取り込む").click();assert.match(await n("status").innerText(),/同意/);
      assert.deepEqual(await book(),csvBefore);assert.deepEqual(writes,[]);
      await n("loss").check();await body.evaluate(e=>e.setSelectionRange(e.value.length,e.value.length));await button("新規表として取り込む").click();assert.match(await n("status").innerText(),/新規の表/);
    }
    const local=await book();assert.equal(local.tables.length,3);assert.deepEqual(local.tables[1].sheets[0],local.tables[2].sheets[0]);
    await read("cancel.csv","utf8","text/csv");await n("encoding").selectOption("utf-8-sig");await button("取込プレビューを作成").click();
    assert.equal(await n("issues").innerText(),"未対応項目なし");assert.equal(await lossMarker.isVisible(),false);assert.equal(await n("loss").getAttribute("aria-required"),null);assert.equal(await n("loss").isChecked(),false);
    await button("ファイル取込を取消").click();assert.deepEqual(await book(),local);assert.deepEqual(writes,[]);
    await coverage.checkpoint("import-"+width+"-csv-cancel",page);
    assert.equal(await n("status").innerText(),"取り込みを取り消しました。本文と添付は変更していません。");
    if(mobile)await capture(page,"native-import-cancelled-320",n("status"));else await capture(page,"native-import-cancelled",n("status"));
    assert.deepEqual((await api(resource,"GET",undefined,reader)).attachments,old.attachments);assert.deepEqual(await (await request(resource+"/attachments/"+encodeURIComponent("原本.xlsx"),"GET",undefined,reader)).body(),Buffer.from(fixtures.xlsx,"base64"));
    const saving=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");await button("下書きを保存").click();let response=await saving;assert.equal(response.status(),200,await response.text());
    assert.equal(writes.length,1,"[import-security-explicit-draft-only]");assert.ok(writes[0].endsWith("/personal-draft"));
    const draft=(await api(resource+"/personal-draft","GET",undefined,writer)).draft;assert.equal(draft.spreadsheet.tables.length,3);
    assert.deepEqual(draft.attachments,attachments);assert.equal((await api(resource,"GET",undefined,reader)).id,initial.published);
    await button("公開申請へ").click();const submitted=page.waitForResponse(r=>r.url().endsWith("/revisions")&&r.request().method()==="POST");await button("申請する").click();response=await submitted;assert.equal(response.status(),201,await response.text());const pending=await response.json();
    assert.equal(writes.length,2,"[import-security-explicit-publication-only]");assert.ok(writes[1].endsWith("/revisions"));
    assert.equal((await api(resource,"GET",undefined,reader)).id,initial.published);
    const approved=await api(resource+"/votes","POST",{revision:pending.draft,expected:pending.sequence,accept:true},reviewer),view=await api(resource,"GET",undefined,reader);assert.deepEqual(view.spreadsheet,draft.spreadsheet);assert.deepEqual(view.attachments,old.attachments);assert.deepEqual(await (await request(resource+"/attachments/"+encodeURIComponent("原本.xlsx"),"GET",undefined,reader)).body(),Buffer.from(fixtures.xlsx,"base64"));
    await coverage.checkpoint("import-"+width+"-submitted",page);
    await page.close();const reading=await context.newPage();reading.on("pageerror",e=>errors.push(e.message));await reading.addInitScript(()=>localStorage.setItem("access","reader-fixture"));await reading.goto(origin+"#document/"+doc.id);const visible=reading.locator("[data-native-table]");await visible.first().waitFor({timeout:60000});assert.equal(await visible.count(),3);
    assert.match(await visible.first().innerText(),/154/);
    if(mobile)await capture(reading,"native-import-reader-320",visible.first());else await capture(reading,"native-import-reader",visible.first());
    await api("groups/"+group.id,"PUT",{...groupData,members:[],expected:group.generation});assert.equal((await request(resource+"/revisions","POST",{expected:approved.sequence,title,sections:view.sections.map(({heading,text})=>({heading,text})),attachments:draft.attachments,spreadsheet:draft.spreadsheet},writer)).status(),403);
    await coverage.checkpoint("import-"+width+"-reader",reading);
    await reading.close();return "import-"+width;
  }finally{await context.close()}
};
