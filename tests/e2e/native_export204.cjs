const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
const fs=require("node:fs");
const {execFileSync}=require("node:child_process");
const fixture=require("./native_export_fixture.json");
function unzipStored(buf){
  const result={};let pos=0;
  while(pos+30<=buf.length&&buf.readUInt32LE(pos)===0x04034b50){
    const size=buf.readUInt32LE(pos+18),length=buf.readUInt16LE(pos+26),extra=buf.readUInt16LE(pos+28),start=pos+30+length+extra;
    assert.equal(buf.readUInt16LE(pos+8),0);result[buf.toString("utf8",pos+30,pos+30+length)]=buf.subarray(start,start+size);pos=start+size;
  }
  return result;
}
function physicalPages(pdf,text){
  const info=execFileSync("pdfinfo",["-"],{input:pdf}).toString("utf8");
  const match=info.match(/^Pages:\s+(\d+)$/m);assert.ok(match,"実PDFのページツリーを読めない");
  const physical=Number(match[1]);assert.ok(physical>0);
  assert.equal(text.split("\f").filter(x=>x.trim()).length,physical,"空白または抽出できない物理ページ");
  return physical;
}
module.exports=async function nativeExport204(browser,origin,width,external,errors,capture=async()=>{}){
  const mobile=width!==1280,context=await browser.newContext({locale:"ja-JP",viewport:{width,height:mobile?844:1000},isMobile:mobile,hasTouch:mobile,acceptDownloads:true});
  try{
    await coverage.route(context,origin,external);
    const owner={Authorization:"Bearer browser-fixture"},writer={Authorization:"Bearer editor-fixture"},reviewer={Authorization:"Bearer review-fixture"},reader={Authorization:"Bearer reader-fixture"};
    async function request(resource,method="GET",data,headers=owner){return context.request.fetch(origin+"api/"+resource,{method,data,headers})}
    async function api(resource,method="GET",data,headers=owner){const r=await request(resource,method,data,headers);assert.ok(r.ok(),resource+" "+r.status()+" "+await r.text());return r.json()}
    const groupData={kind:"プロジェクト",name:"公開表出力204 "+width,leaders:["reviewer"],members:["writer"]};
    const group=await api("groups","POST",groupData),doc=await api("documents","POST",{project:group.id,steps:["project_leader"]},writer),resource="documents/"+doc.id;
    const book=JSON.parse(JSON.stringify(fixture).replaceAll("a".repeat(32),doc.id));
    // 既存出力範囲には含まれない独立の形式境界。原本JSON fixtureは変更しない。
    book.tables[0].sheets[0].cells.push(
      {row:"r8",column:"c4",input:{kind:"text",value:"前\u0001後"}},
      {row:"r8",column:"c5",input:{kind:"text",value:"確認😀"}},
      {row:"r8",column:"c1",input:{kind:"text",value:"長文".repeat(1800)+"極長行末尾"}}
    );
    const chartSheet=book.tables[1].sheets[0],mergeRow=14,mergeCol=15;
    const mr=chartSheet.rows[mergeRow].id,mc=chartSheet.columns[mergeCol].id;
    chartSheet.merges=[{first_row:mr,last_row:chartSheet.rows[mergeRow+1].id,first_column:mc,last_column:mc}];
    chartSheet.cells.push({row:mr,column:mc,input:{kind:"text",value:"縦結合継続"},style:{borders:{bottom:{line:"double",width:3,color:"#123456"}}}});
    // 既存A1:R20と集計元・出力を変えない、公開版末尾の型・書式の独立境界。
    const typed=(r,c,input,style)=>chartSheet.cells.push({row:chartSheet.rows[r].id,column:chartSheet.columns[c].id,input,...(style?{style}:{})});
    typed(20,0,{kind:"time",value:"12:30:00"},{number_format:"time",alignment:"right",vertical:"middle",wrap:true,indent:2});
    typed(20,1,{kind:"datetime",value:"2026-01-01T12:00:00"},{number_format:"datetime",font:"mono",font_size:14,italic:true,underline:true,strikethrough:true,borders:{diagonal_up:{line:"dotted",width:1,color:"#333333"},diagonal_down:{line:"dashed",width:4,color:"#456789"}}});
    typed(20,2,{kind:"boolean",value:true});typed(20,3,{kind:"boolean",value:false});
    const decimalStyle={number_format:"decimal:2",negative:"parentheses"};
    typed(20,4,{kind:"number",value:-12.5},decimalStyle);
    typed(20,5,{kind:"blank",value:null},{background:"#112233"});
    typed(20,6,{kind:"text",value:" ＝1+2"});
    chartSheet.cells.push({row:chartSheet.rows[20].id,column:chartSheet.columns[7].id,input:{kind:"blank",value:null},formula:'="abc"',result:{kind:"text",value:"abc"}});
    typed(21,0,{kind:"date",value:"1900-02-28"});
    typed(21,1,{kind:"number",value:0},{number_format:"group:3",zero:"dash"});
    typed(21,2,{kind:"number",value:0.125},{number_format:"percent:1"});
    typed(21,3,{kind:"number",value:12.5},{number_format:"currency:EUR:1"});
    typed(21,4,{kind:"number",value:7.25},decimalStyle);
    typed(21,5,{kind:"text",value:"001"},{number_format:"text"});
    typed(21,6,{kind:"text",value:"**強調検証**"},{number_format:"fumitsugi:markdown-emphasis:v1"});
    typed(21,7,{kind:"number",value:8},{number_format:"integer",borders:{left:{line:"solid",width:2,color:"#123456"},top:{line:"solid",width:6,color:"#123456"},right:{line:"dashed",width:2,color:"#123456"},bottom:{line:"solid",width:1,color:"#123456"}}});
    typed(22,23,{kind:"text",value:"前\u0000後"});


    const title="公開表出力204 "+width,sections=[{heading:"帳票",text:"前\n"+book.tables.map(t=>"<!--表計算:"+t.id+"-->").join("\n")+"\n<!--グラフ:"+book.chart_views[0].id+"-->\n後"}];
    const first=await api(resource+"/revisions","POST",{expected:doc.sequence,title,sections,spreadsheet:book},writer);
    let current=await api(resource+"/votes","POST",{revision:first.draft,expected:first.sequence,accept:true},reviewer);
    const old=await api(resource,"GET",undefined,reader);
    const page=await context.newPage(),downloads=[],writes=[];page.on("pageerror",e=>errors.push(e.message));page.on("console",msg=>{if(msg.type()==="error")console.error(width,msg.text())});
    page.on("download",d=>downloads.push(d));page.on("request",r=>{if(r.url().includes("/api/documents/")&&r.method()!=="GET")writes.push(r.url())});
    await page.addInitScript(()=>{localStorage.setItem("access","reader-fixture");window.exportTrace=[];window.printCalls=0;const fetch0=window.fetch.bind(window);window.fetch=(input,init)=>{const u=typeof input==="string"?input:input.url;if(String(u).includes("/api/documents/")&&String(u).includes("revision="))window.exportTrace.push({url:String(u),cache:init?.cache||input?.cache});return fetch0(input,init)};window.print=()=>{window.printCalls++}});
    await page.goto(origin+"#document/"+doc.id);const button=n=>page.getByRole("button",{name:n,exact:true}),n=k=>page.locator("#native-export-"+k);
    async function openExport(){
      const summary=page.getByText("表の出力・印刷",{exact:true});
      await summary.waitFor({timeout:60000});await summary.click();
      // detailsのtoggleはclickとは別のDOMイベント。内部の初期選択と範囲が揃うまで操作しない。
      const table=book.tables[0].id,sheet=book.tables[0].sheets[0].id;
      await page.waitForFunction(({table,sheet})=>{
        const open=document.querySelector("#native-export-tools"),t=document.querySelector("#native-export-table"),s=document.querySelector("#native-export-sheet"),range=document.querySelector("#native-export-range");
        return open?.open&&t?.options.length===2&&s?.options.length===1&&t.value===table&&s.value===sheet&&range?.value==="A1:E8";
      },{table,sheet},{timeout:5000});
      assert.equal(await n("table").locator("option").count(),2);assert.equal(await n("sheet").locator("option").count(),1);
      assert.equal(await n("table").inputValue(),table);assert.equal(await n("sheet").inputValue(),sheet);assert.equal(await n("range").inputValue(),"A1:E8");
    }
    await openExport();
    assert.equal(await page.locator('label[for="native-export-range"] .required').isVisible(),true);assert.equal(await n("range").getAttribute("aria-required"),"true");
    const invalidBefore=await page.evaluate(()=>window.exportTrace.length);
    for(const [raw,message] of [["","A1形式"],["Z99","シートの外"]]){
      await n("range").fill(raw);await button("出力・印刷プレビューを作成").click();await n("status").getByText(new RegExp(message)).waitFor();
      assert.equal(await n("range").inputValue(),raw);assert.equal(await n("range").getAttribute("aria-invalid"),"true");assert.equal(await n("range").evaluate(e=>document.activeElement===e),true,"[export-range-focus]");assert.equal(await page.evaluate(()=>window.exportTrace.length),invalidBefore);assert.deepEqual(writes,[]);assert.equal(downloads.length,0);
    }
    await n("sheet").selectOption(book.tables[0].sheets[0].id);await n("paper").selectOption("A3");await n("paper").selectOption("A4");await n("fit").uncheck();await n("fit").check();await n("repeat").uncheck();await n("repeat").check();await n("range").fill("A1:D7");await n("columns").fill("A,B,D");await n("orientation").selectOption("landscape");await n("margin").fill("12");await n("breaks").fill("4");
    assert.equal(await n("margin").getAttribute("aria-required"),"true");
    async function rejectPrint(key,raw,message,network){
      const trace=await page.evaluate(()=>window.exportTrace.length);await n(key).fill(raw);await button("出力・印刷プレビューを作成").click();await n("status").getByText(message).waitFor();
      assert.equal(await n(key).inputValue(),raw);assert.equal(await n(key).getAttribute("aria-invalid"),"true");assert.equal(await n(key).evaluate(e=>document.activeElement===e),true,"[export-print-input-focus]");
      assert.equal(await page.evaluate(()=>window.exportTrace.length),trace+network);assert.deepEqual(writes,[]);assert.equal(downloads.length,0);
    }
    for(const raw of ["","4","31","12.5"])await rejectPrint("margin",raw,/余白は5〜30mm/,0);
    await n("margin").fill("12");await rejectPrint("breaks","x",/行番号/,0);
    for(const raw of ["1","999","4,4","4,2"])await rejectPrint("breaks",raw,/改ページは出力順/,1);
    await n("breaks").fill("4");
    for(const raw of ["A,A","D,A","Z"]){
      const trace=await page.evaluate(()=>window.exportTrace.length);await n("columns").fill(raw);await button("出力・印刷プレビューを作成").click();await n("status").getByText(/出力対象列/).waitFor();assert.equal(await n("columns").inputValue(),raw);assert.equal(await n("columns").getAttribute("aria-invalid"),"true");assert.equal(await n("columns").evaluate(e=>document.activeElement===e),true,"[export-column-input-focus]");assert.equal(await page.evaluate(()=>window.exportTrace.length),trace+1);assert.deepEqual(writes,[]);assert.equal(downloads.length,0);
    }
    await n("columns").fill("A,B,D");
    async function preview(){const response=page.waitForResponse(r=>r.url().includes(resource+"?revision="));await button("出力・印刷プレビューを作成").click();assert.equal((await response).status(),200);await n("status").getByText("対象版と出力内容を確認しました。変換内容に同意して出力してください。",{exact:true}).waitFor()}
    for(const margin of ["5","30"]){await n("margin").fill(margin);await preview();assert.equal(await n("margin").getAttribute("aria-invalid"),null)}
    await n("margin").fill("12");
    await preview();assert.equal(await n("range").getAttribute("aria-invalid"),null);assert.equal(await n("margin").getAttribute("aria-invalid"),null);assert.equal(await n("breaks").getAttribute("aria-invalid"),null);
    assert.equal(await n("preview").getAttribute("data-export-revision"),old.id);
    assert.equal(await n("preview").locator(".native-export-page").count(),2);
    assert.equal(await n("preview").locator("thead").count(),2);
    const text=await n("preview").innerText(),issue=await n("issues").innerText();
    assert.match(text,/結合の原文/);assert.match(text,/最後まで印刷されます/);assert.doesNotMatch(text,/秘密行|秘密列/);assert.match(issue,/範囲外|非表示/);assert.match(issue,/別シート/);
    await n("issues").evaluate(el=>el.scrollIntoView({block:"center"}));
    if(mobile)await capture(page,"native-export-warnings-320",n("issues"));else await capture(page,"native-export-warnings",n("issues"));
    if(mobile)await capture(page,"native-export-range-320",n("columns"));else await capture(page,"native-export-range",n("columns"));
    await button("Excelを取得").click();await n("status").getByText(/同意してください/).waitFor();assert.equal(downloads.length,0);assert.equal(await n("ack").getAttribute("aria-required"),"true");assert.equal(await n("ack").getAttribute("aria-invalid"),"true");assert.equal(await n("ack").evaluate(e=>document.activeElement===e),true);
    await coverage.checkpoint("export-"+width+"-preview",page);
    if(mobile)await capture(page,"native-export-consent-required-320",n("status"));else await capture(page,"native-export-consent-required",n("status"));
    await n("ack").check();
    async function download(label){const event=page.waitForEvent("download");await button(label).click();const d=await event;return fs.readFileSync(await d.path())}
    // 実GETの応答を保留して、条件を元に戻しても古い同意・処理が復活しないことを確認する。
    const panel=n("tools"),summary=page.getByText("表の出力・印刷",{exact:true});
    async function heldExport(label,change,{nth=1,failed=false}={}){
      const before=downloads.length,prints=await page.evaluate(()=>window.printCalls);
      const matcher=url=>url.pathname.endsWith("/"+resource)&&url.searchParams.has("revision");
      let arrived,release,count=0;
      const entered=new Promise(resolve=>{arrived=resolve}),held=new Promise(resolve=>{release=resolve});
      const gate=async route=>{
        if(++count!==nth)return route.continue();
        const response=await route.fetch();arrived(response.status());await held;
        return failed?route.fulfill({status:504,json:{detail:"古い取得処理の応答期限"}}):route.fulfill({response});
      };
      await page.route(matcher,gate);
      try{
        await button(label).click();
        let timer;
        try{assert.equal(await Promise.race([entered,new Promise((_,reject)=>{timer=setTimeout(()=>reject(new Error("出力の実GETが開始されません")),20000)})]),200)}
        finally{clearTimeout(timer)}
        assert.equal(await panel.getAttribute("aria-busy"),"true");
        await change();
        assert.equal(await n("preview").locator(".native-export-page").count(),0);
        // 古い処理の待機中、同意の再操作と連打で新たな出力を起動しない。
        await n("ack").click();
        await button(label).click();
        await button(label).click();
        const refused=await n("status").innerText();
        release();
        await page.waitForFunction(()=>document.querySelector("#native-export-tools").getAttribute("aria-busy")==="false");
        assert.equal(await n("status").innerText(),refused);
        assert.match(refused,/プレビューを作成してください/);
        assert.equal(await n("ack").isChecked(),false);
        assert.equal(await n("preview").locator(".native-export-page").count(),0);
        assert.equal(count,nth);
        assert.equal(downloads.length,before);
        assert.equal(await page.evaluate(()=>window.printCalls),prints);
        assert.equal(await page.locator("#native-export-print-sheet").count(),0);
        assert.deepEqual(writes,[]);
      }finally{release();await page.unroute(matcher,gate)}
    }
    async function sameRange(){
      const selected=await n("range").inputValue();await n("range").fill("A1");await n("range").fill(selected);
    }
    async function renewed(){await preview();await n("ack").check()}
    await heldExport("Excelを取得",sameRange);await renewed();
    await heldExport("CSVを取得",async()=>{await n("ack").uncheck()});await renewed();
    await heldExport("出力・印刷プレビューを作成",sameRange);await renewed();
    assert.deepEqual((await api(resource,"GET",undefined,reader)).spreadsheet,old.spreadsheet);
    const excel=unzipStored(await download("Excelを取得")),xml=excel["xl/worksheets/sheet1.xml"].toString("utf8");
    assert.match(xml,/<f>SUM\(B2,B3\)<\/f>/);assert.match(xml,/inlineStr/);assert.match(xml,/<mergeCell ref="A5:B5"/);assert.doesNotMatch(xml,/秘密行|秘密列|別資料/);
    const styles=excel["xl/styles.xml"].toString("utf8");assert.match(styles,/double/);assert.match(styles,/FF123456/);
    if(mobile)await capture(page,"native-export-excel-320",button("Excelを取得"));else await capture(page,"native-export-excel",button("Excelを取得"));
    const csv=(await download("CSVを取得")).toString("utf8");assert.match(csv,/'=1\+2/);assert.match(csv,/"改行\nカンマ,あり"/);assert.doesNotMatch(csv,/秘密行|秘密列/);
    await n("encoding").evaluate(el=>el.scrollIntoView({block:"center"}));
    if(mobile)await capture(page,"native-export-csv-320",n("encoding"));else await capture(page,"native-export-csv",n("encoding"));
    await n("encoding").selectOption("cp932");await n("delimiter").selectOption("semicolon");
    await n("delimiter").evaluate(el=>el.scrollIntoView({block:"center"}));
    if(mobile)await capture(page,"native-export-cp932-320",n("delimiter"));else await capture(page,"native-export-cp932",n("delimiter"));await preview();await n("ack").check();
    const cp=await download("CSVを取得");assert.equal(cp.includes(Buffer.from("見出し","utf8")),false);assert.ok(cp.includes(Buffer.from(";","ascii")));
    await n("formula").selectOption("value");await preview();await n("ack").check();assert.doesNotMatch(unzipStored(await download("Excelを取得"))["xl/worksheets/sheet1.xml"].toString("utf8"),/<f>/);
    await coverage.checkpoint("export-"+width+"-formats",page);
    await n("formula").evaluate(el=>el.scrollIntoView({block:"center"}));
    if(mobile)await capture(page,"native-export-value-320",n("formula"));else await capture(page,"native-export-value",n("formula"));
    // 出力不能理由の確認後も、別形式は取得できる。失敗は新規ダウンロード・原本変更を起こさない。
    await n("range").fill("E8");await n("columns").fill("");await n("breaks").fill("");await preview();await n("ack").check();
    assert.match(await n("issues").innerText(),/CSVはこの条件では取得できません。.*UTF-8/);
    assert.doesNotMatch(await n("issues").innerText(),/Excelはこの条件では取得できません/);
    let preflightBefore=downloads.length;await button("CSVを取得").click();await n("status").getByText(/文字コードで表せない文字.*UTF-8/).waitFor();assert.equal(downloads.length,preflightBefore);
    const otherExcel=unzipStored(await download("Excelを取得"))["xl/worksheets/sheet1.xml"].toString("utf8");assert.match(otherExcel,/確認😀/);
    await n("encoding").selectOption("utf-8-sig");await preview();assert.doesNotMatch(await n("issues").innerText(),/CSVはこの条件では取得できません/);await n("ack").check();
    const correctedCsv=await download("CSVを取得");assert.equal(correctedCsv.toString("utf8"),"\ufeff確認😀\r\n");
    await n("range").fill("D8");await preview();await n("ack").check();
    assert.match(await n("issues").innerText(),/Excelはこの条件では取得できません。.*Excel XML/);
    assert.doesNotMatch(await n("issues").innerText(),/CSVはこの条件では取得できません/);
    preflightBefore=downloads.length;await button("Excelを取得").click();await n("status").getByText(/Excel XMLで表現できない制御文字/).waitFor();assert.equal(downloads.length,preflightBefore);
    assert.equal((await download("CSVを取得")).toString("utf8"),"\ufeff前\u0001後\r\n");
    await n("range").fill("E8");await preview();assert.doesNotMatch(await n("issues").innerText(),/Excelはこの条件では取得できません/);await n("ack").check();
    assert.match(unzipStored(await download("Excelを取得"))["xl/worksheets/sheet1.xml"].toString("utf8"),/確認😀/);
    assert.deepEqual(writes,[]);assert.deepEqual((await api(resource,"GET",undefined,reader)).spreadsheet,old.spreadsheet);
    await n("range").fill("A8");await preview();await n("ack").check();
    assert.match(await n("issues").innerText(),/印刷・PDFはこの条件では実行できません。.*用紙の高さ/);
    assert.equal(await n("preview").locator(".native-export-page").count(),0);
    await button("印刷・PDFへ").click();await n("status").getByText(/紙面に収まる条件へ変更/).waitFor();assert.equal(await page.evaluate(()=>window.printCalls),0);
    assert.match((await download("CSVを取得")).toString("utf8"),/極長行末尾/);
    // 非表示だけの行・列は、版が正しくても出力対象にできない。
    for(const range of ["A3:B3","C1:C2"]){
      const trace=await page.evaluate(()=>window.exportTrace.length),count=downloads.length;
      await n("range").fill(range);await button("出力・印刷プレビューを作成").click();
      await n("status").getByText(/表示されている行・列を一つ以上/).waitFor();
      assert.equal(await n("range").inputValue(),range);assert.equal(await n("ack").isChecked(),false);
      assert.equal(await n("preview").locator(".native-export-page").count(),0);
      assert.equal(await page.evaluate(()=>window.exportTrace.length),trace+1);
      assert.equal(downloads.length,count);assert.deepEqual(writes,[]);
    }
    await n("range").fill("A6");await preview();await n("ack").check();
    assert.match(await n("issues").innerText(),/結合を解除、見える起点値のみ/);
    const partial=unzipStored(await download("Excelを取得"))["xl/worksheets/sheet1.xml"].toString("utf8");
    assert.match(partial,/結合の原文/);assert.doesNotMatch(partial,/<mergeCell/);
    await n("encoding").selectOption("cp932");await n("range").fill("A1:D7");await n("columns").fill("A,B,D");await n("breaks").fill("4");await preview();await n("ack").check();
    const layout=async root=>root.locator(".native-export-page").evaluateAll(papers=>papers.map(p=>({rows:[...p.querySelectorAll("tr")].map(r=>Number(r.dataset.exportRowIndex)),charts:[...p.querySelectorAll("[data-export-chart-index]")].map(c=>Number(c.dataset.exportChartIndex))})));
    const firstPlan=await layout(n("preview"));
    // 実PDFはプレビューの同じ射影・明示改ページ・見出しから生成する。テキストを実抽出する。
    await button("印刷・PDFへ").click();await page.waitForFunction(()=>window.printCalls===1&&document.body.dataset.nativeExportPrint==="true");
    if(mobile)await capture(page,"native-export-print-320",n("preview").locator(".native-export-page").first());else await capture(page,"native-export-print",n("preview").locator(".native-export-page").first());
    assert.deepEqual(await layout(page.locator("#native-export-print-sheet")),firstPlan);
    const pdf=await page.pdf({preferCSSPageSize:true,printBackground:true});
    const pdfText=execFileSync("pdftotext",["-layout","-","-"],{input:pdf}).toString("utf8"),compact=pdfText.replace(/\s+/g,"");
    const printCounts={preview:await n("preview").locator(".native-export-page").count(),physical:physicalPages(pdf,pdfText)};
    console.error(JSON.stringify({exportLayout:width,document:"table",...printCounts}));
    assert.ok(printCounts.physical>=2);
    assert.equal(printCounts.physical,printCounts.preview);
    assert.equal(await n("preview").locator("[rowspan][colspan]").filter({hasText:"結合の原文"}).getAttribute("colspan"),"2");
    assert.ok((compact.match(/見出し/g)||[]).length>=2,compact);
    assert.match(compact,/最後まで印刷されます/);assert.match(compact,/結合の原文/);assert.doesNotMatch(compact,/秘密行|秘密列/);
    await coverage.checkpoint("export-"+width+"-print",page);
    if(process.env.FUMITSUGI_EXPORT_PDF_DIR){fs.mkdirSync(process.env.FUMITSUGI_EXPORT_PDF_DIR,{recursive:true});fs.writeFileSync(process.env.FUMITSUGI_EXPORT_PDF_DIR+"/export-"+width+".pdf",pdf);fs.writeFileSync(process.env.FUMITSUGI_EXPORT_PDF_DIR+"/export-"+width+".txt",pdfText)}
    await n("table").selectOption(book.tables[1].id);await n("range").fill("A1:R20");await n("columns").fill("");await n("breaks").fill("");await n("pivots").check();await n("charts").check();await preview();
    assert.equal(await n("preview").locator("img").count(),1);assert.match(await n("preview").innerText(),/3500/);
    if(mobile)await capture(page,"native-export-chart-320",n("preview").locator("img"));else await capture(page,"native-export-chart",n("preview").locator("img"));await n("ack").check();
    const chartPlan=await layout(n("preview"));
    assert.equal(chartPlan.flatMap(p=>p.charts).length,1);assert.deepEqual(chartPlan.flatMap((p,i)=>i?p.rows.slice(1):p.rows),Array.from({length:20},(_,i)=>i));
    assert.ok(chartPlan.some(p=>p.rows.includes(mergeRow)&&p.rows.includes(mergeRow+1)),"縦結合を途中で分割しない");
    const span=n("preview").locator("[rowspan='2']").filter({hasText:"縦結合継続"});assert.equal(await span.count(),1);
    assert.equal(await span.evaluate(el=>getComputedStyle(el).borderBottomStyle),"double");
    await heldExport("グラフ画像を取得",async()=>{
      await summary.click();await page.waitForFunction(()=>!document.querySelector("#native-export-tools").open);
      await summary.click();await page.waitForFunction(()=>document.querySelector("#native-export-tools").open);
    },{failed:true});await renewed();
    await heldExport("印刷・PDFへ",sameRange,{nth:2});await renewed();
    assert.deepEqual((await api(resource,"GET",undefined,reader)).spreadsheet,old.spreadsheet);
    const imagesBefore=downloads.length;
    const images=unzipStored(await download("グラフ画像を取得"));
    assert.equal(downloads.length,imagesBefore+1);assert.match(images["chart-1.svg"].toString("utf8"),/3500/);
    if(mobile)await capture(page,"native-export-chart-download-320",button("グラフ画像を取得"));else await capture(page,"native-export-chart-download",button("グラフ画像を取得"));
    await button("印刷・PDFへ").click();await page.waitForFunction(()=>window.printCalls===2&&[...document.querySelectorAll("#native-export-print-sheet img")].length===1&&[...document.querySelectorAll("#native-export-print-sheet img")].every(i=>i.complete&&i.naturalWidth>0));
    assert.deepEqual(await layout(page.locator("#native-export-print-sheet")),chartPlan);
    const chartPdf=await page.pdf({preferCSSPageSize:true,printBackground:true}),chartExtract=execFileSync("pdftotext",["-layout","-","-"],{input:chartPdf}).toString("utf8"),chartText=chartExtract.replace(/\s+/g,"");
    const chartCounts={preview:await n("preview").locator(".native-export-page").count(),physical:physicalPages(chartPdf,chartExtract)};
    console.error(JSON.stringify({exportLayout:width,document:"chart",...chartCounts}));
    assert.ok(chartCounts.physical>=2);assert.equal(chartCounts.physical,chartCounts.preview);
    assert.match(chartText,/縦結合継続/);
    assert.match(chartText,/3500/);assert.match(chartText,/総計/);assert.match(chartText,/売上/);
    if(process.env.FUMITSUGI_EXPORT_PDF_DIR){fs.writeFileSync(process.env.FUMITSUGI_EXPORT_PDF_DIR+"/export-chart-"+width+".pdf",chartPdf);fs.writeFileSync(process.env.FUMITSUGI_EXPORT_PDF_DIR+"/export-chart-"+width+".txt",chartText)}
    assert.deepEqual(writes,[]);assert.deepEqual((await api(resource,"GET",undefined,reader)).spreadsheet,old.spreadsheet);

    // 実ファイルをDOMParserで読む。書式IDを固定せず、独立期待値の値・型・書式に逆引きする。
    await n("range").fill("A21:H22");await n("formula").selectOption("formula");
    await n("encoding").selectOption("utf-8-sig");await n("delimiter").selectOption("tab");
    await n("paper").selectOption("Letter");await n("orientation").selectOption("portrait");
    await n("margin").fill("30");await n("fit").uncheck();
    let edgeTrace=await page.evaluate(()=>window.exportTrace.length),edgeDownloads=downloads.length;
    await button("出力・印刷プレビューを作成").click();
    await n("status").getByText(/用紙の横幅を超えます/).waitFor();
    assert.equal(await n("ack").isChecked(),false);assert.equal(downloads.length,edgeDownloads);
    assert.equal(await page.evaluate(()=>window.exportTrace.length),edgeTrace+1);
    await n("fit").check();await n("margin").fill("12");await n("repeat").uncheck();
    await n("paper").selectOption("A3");await n("orientation").selectOption("landscape");
    await preview();await n("ack").check();
    const typedWarnings=await n("issues").innerText();
    assert.match(typedWarnings,/ゼロ・負数の特別表示/);assert.match(typedWarnings,/Markdown強調/);
    assert.match(typedWarnings,/罫線幅・対角線/);assert.match(typedWarnings,/アポストロフィ/);
    assert.match(typedWarnings,/グラフ.*選択範囲外/);
    const typedFiles=unzipStored(await download("Excelを取得"));
    const typedInfo=await page.evaluate(({worksheet,styles})=>{
      const parse=text=>{const d=new DOMParser().parseFromString(text,"application/xml");if(d.querySelector("parsererror"))throw Error("invalid XLSX XML");return d};
      const w=parse(worksheet),s=parse(styles),nodes=Array.from(w.getElementsByTagName("c")),byId=Object.fromEntries(nodes.map(c=>[c.getAttribute("r"),{kind:c.getAttribute("t"),style:Number(c.getAttribute("s")||0),value:c.getElementsByTagName("v")[0]?.textContent??null,text:c.getElementsByTagName("t")[0]?.textContent??null,formula:c.getElementsByTagName("f")[0]?.textContent??null}]));
      const xfs=Array.from(s.getElementsByTagName("cellXfs")[0].children),formats=Object.fromEntries(Array.from(s.getElementsByTagName("numFmt")).map(x=>[x.getAttribute("numFmtId"),x.getAttribute("formatCode")]));
      const format=c=>formats[xfs[byId[c].style].getAttribute("numFmtId")];
      const info=c=>{const x=xfs[byId[c].style],font=s.getElementsByTagName("fonts")[0].children[Number(x.getAttribute("fontId"))],border=s.getElementsByTagName("borders")[0].children[Number(x.getAttribute("borderId"))],alignment=x.getElementsByTagName("alignment")[0];return {format:format(c),font:[...font.children].map(y=>[y.localName,y.getAttribute("val")]),diagonal:[border.getAttribute("diagonalUp"),border.getAttribute("diagonalDown")],edges:Object.fromEntries([...border.children].map(y=>[y.localName,y.getAttribute("style")])),alignment:alignment?Object.fromEntries([...alignment.attributes].map(y=>[y.name,y.value])):null};};
      return {cells:byId,styles:Object.fromEntries(["A1","B1","E1","B2","C2","D2","F2","H2"].map(c=>[c,info(c)])),dimension:w.getElementsByTagName("dimension")[0].getAttribute("ref")};
    },{worksheet:typedFiles["xl/worksheets/sheet1.xml"].toString("utf8"),styles:typedFiles["xl/styles.xml"].toString("utf8")});
    assert.equal(typedInfo.dimension,"A1:H2");const t=typedInfo.cells,sty=typedInfo.styles;
    assert.ok(Math.abs(Number(t.A1.value)-12.5/24)<1e-12);
    assert.equal(t.B1.kind,"d");assert.equal(t.B1.value,"2026-01-01T12:00:00");
    assert.deepEqual([t.C1.kind,t.C1.value,t.D1.kind,t.D1.value],["b","1","b","0"]);
    assert.equal(t.E1.value,"-12.5");assert.equal(t.F1.value,null);assert.ok(t.F1.style>0);
    assert.equal(t.G1.text," ＝1+2");assert.deepEqual([t.H1.kind,t.H1.formula,t.H1.value],["str",'"abc"',"abc"]);
    assert.deepEqual([t.A2.kind,t.A2.value],["d","1900-02-28"]);
    assert.equal(t.B2.value,"0");assert.equal(t.C2.value,"0.125");assert.equal(t.D2.value,"12.5");
    assert.equal(t.E2.style,t.E1.style);assert.equal(t.F2.text,"001");assert.equal(t.G2.text,"**強調検証**");
    assert.deepEqual(sty.A1.alignment,{horizontal:"right",vertical:"center",wrapText:"1",indent:"2"});
    assert.equal(sty.A1.format,"hh:mm:ss");assert.equal(sty.B1.format,"yyyy-mm-dd hh:mm:ss");
    for(const key of [["i",null],["u",null],["strike",null],["sz","14"],["name","Courier New"]])assert.ok(sty.B1.font.some(v=>v[0]===key[0]&&v[1]===key[1]),JSON.stringify(sty.B1));
    assert.deepEqual(sty.B1.diagonal,["1","1"]);assert.equal(sty.B1.edges.diagonal,"dotted");
    assert.deepEqual([sty.E1.format,sty.B2.format,sty.C2.format,sty.D2.format,sty.F2.format,sty.H2.format],["0.00","#,##0.000","0.0%","€#,##0.0","@","0"]);
    assert.deepEqual([sty.H2.edges.left,sty.H2.edges.top,sty.H2.edges.right,sty.H2.edges.bottom],["medium","thick","mediumDashed","thin"]);
    const typedCsv=await download("CSVを取得");
    assert.equal(typedCsv.toString("utf8"),"\ufeff12:30:00\t2026-01-01T12:00:00\tTRUE\tFALSE\t-12.5\t\t' ＝1+2\tabc\r\n1900-02-28\t0\t0.125\t12.5\t7.25\t001\t**強調検証**\t8\r\n");
    edgeDownloads=downloads.length;await button("グラフ画像を取得").click();
    await n("status").getByText(/取得できるグラフ画像がありません/).waitFor();assert.equal(downloads.length,edgeDownloads);
    assert.equal(await n("preview").locator("strong").filter({hasText:"強調検証"}).count(),1);
    await button("印刷・PDFへ").click();await page.waitForFunction(()=>window.printCalls===3&&document.body.dataset.nativeExportPrint==="true");
    const typedPdf=await page.pdf({preferCSSPageSize:true,printBackground:true}),typedExtract=execFileSync("pdftotext",["-layout","-","-"],{input:typedPdf}).toString("utf8"),typedCompact=typedExtract.replace(/\s+/g,"");
    assert.equal(physicalPages(typedPdf,typedExtract),await n("preview").locator(".native-export-page").count());
    for(const expected of ["12:30:00","2026-01-0112:00:00","True","False","1900-02-28","001","強調検証","abc"])assert.ok(typedCompact.includes(expected),typedCompact);
    assert.doesNotMatch(typedCompact,/\*\*強調検証\*\*|3500|秘密行|秘密列/);
    // NULの形式別拒否。選択を戻せば既存の値・画像出力が可能。
    await n("range").fill("X23");await preview();await n("ack").check();
    const nulIssues=await n("issues").innerText();assert.match(nulIssues,/CSVに出力できない制御文字/);assert.match(nulIssues,/Excelはこの条件では取得できません/);
    edgeDownloads=downloads.length;
    await button("Excelを取得").click();await n("status").getByText(/Excel XMLで表現できない制御文字/).waitFor();
    await button("CSVを取得").click();await n("status").getByText(/NULを含む値はCSVに安全に出力できません/).waitFor();
    assert.equal(downloads.length,edgeDownloads);
    // 同じ縦結合を手動改ページ/繰り返し見出しで切断しない。
    await n("range").fill("P15:P16");await n("breaks").fill("2");await n("repeat").check();
    await button("出力・印刷プレビューを作成").click();await n("status").getByText(/結合セルを横切る改ページ/).waitFor();
    assert.equal(await n("breaks").inputValue(),"2");assert.equal(await n("breaks").getAttribute("aria-invalid"),"true");assert.equal(await n("breaks").evaluate(e=>document.activeElement===e),true);
    await n("breaks").fill("");await button("出力・印刷プレビューを作成").click();await n("status").getByText(/見出し行をまたぐ結合/).waitFor();
    await n("repeat").uncheck();await preview();await n("ack").check();
    // 単一列縦結合の実行高も、プレビューと最終印刷で正、合成計測値の補正なし。
    const oneColumn=n("preview").locator("[rowspan='2']").filter({hasText:"縦結合継続"});
    const previewHeights=await n("preview").locator("tr").evaluateAll(rows=>rows.map(r=>r.getBoundingClientRect().height));
    assert.equal(await oneColumn.count(),1);assert.equal(previewHeights.length,2);assert.ok(previewHeights.every(h=>h>0));assert.equal(await n("preview").locator(".native-export-page").count(),1);
    assert.doesNotMatch(await n("issues").innerText(),/印刷・PDFはこの条件では実行できません/);
    const printsBefore=await page.evaluate(()=>window.printCalls),downloadsBefore=downloads.length;
    await button("印刷・PDFへ").click();await page.waitForFunction(before=>window.printCalls===before+1&&document.body.dataset.nativeExportPrint==="true",printsBefore);
    assert.equal(await page.locator("#native-export-print-sheet [rowspan='2']").filter({hasText:"縦結合継続"}).count(),1);
    // 印刷用DOMは画面媒体では非表示。実際の印刷媒体の寸法を測る。
    await page.emulateMedia({media:"print"});
    let mergePdf,printedHeights;
    try{
      printedHeights=await page.locator("#native-export-print-sheet tr").evaluateAll(rows=>rows.map(r=>r.getBoundingClientRect().height));
      assert.equal(printedHeights.length,2);assert.ok(printedHeights.every(h=>h>0));
      mergePdf=await page.pdf({preferCSSPageSize:true,printBackground:true});
    }finally{await page.emulateMedia({media:"screen"})}
    console.log("merged print real heights",JSON.stringify({width,previewHeights,printedHeights}));
    const mergeText=execFileSync("pdftotext",["-layout","-","-"],{input:mergePdf}).toString("utf8");
    assert.equal(physicalPages(mergePdf,mergeText),1);
    assert.equal((mergeText.replace(/\s+/g,"").match(/縦結合継続/g)||[]).length,1);
    assert.doesNotMatch(mergeText,/3500|秘密行|秘密列/);
    assert.equal(downloads.length,downloadsBefore);assert.deepEqual(writes,[]);
    assert.deepEqual((await api(resource,"GET",undefined,reader)).spreadsheet,old.spreadsheet);
    await n("range").fill("O15:P16");await preview();await n("ack").check();
    assert.equal(await n("preview").locator("[rowspan='2']").filter({hasText:"縦結合継続"}).count(),1);
    // 以前のチャート選択へ戻しても、新規プレビューと同意でのみ出力可能。
    await n("range").fill("A1:R20");await n("paper").selectOption("A4");await n("orientation").selectOption("landscape");
    await n("repeat").check();await n("encoding").selectOption("cp932");await n("delimiter").selectOption("semicolon");await n("formula").selectOption("value");await renewed();
    assert.deepEqual(writes,[]);assert.deepEqual((await api(resource,"GET",undefined,reader)).spreadsheet,old.spreadsheet);
    const cacheTrace=await page.evaluate(()=>window.exportTrace);assert.ok(cacheTrace.length>=8,JSON.stringify(cacheTrace));assert.ok(cacheTrace.every(r=>r.url.includes("revision="+old.id)&&r.cache==="no-store"),JSON.stringify(cacheTrace));
    await coverage.checkpoint("export-"+width+"-chart",page);
    // 同じ閲覧タブを残して公開版更新。古い版のダウンロードは新たに生成しない。
    const next=await api(resource+"/revisions","POST",{expected:current.sequence,title:title+" 新版",sections,spreadsheet:book},writer);current=await api(resource+"/votes","POST",{revision:next.draft,expected:next.sequence,accept:true},reviewer);
    let before=downloads.length;const staleResponse=page.waitForResponse(r=>r.url().includes(resource+"?revision="));
    await button("Excelを取得").click();assert.equal((await staleResponse).status(),404);await n("status").getByText(/参照|版|取得/).last().waitFor();await page.waitForFunction(()=>!document.querySelector("#native-export-ack").checked);assert.equal(downloads.length,before);
    await coverage.checkpoint("export-"+width+"-stale",page);
    if(mobile)await capture(page,"native-export-stale-320",n("status"));else await capture(page,"native-export-stale",n("status"));
    await page.reload();await openExport();await n("range").fill("A1:D2");await preview();await n("ack").check();
    const noAccess=await api("groups","POST",{kind:"部署",name:"限定 "+width,leaders:["reviewer"],members:["writer"]});
    await api(resource+"/settings","PUT",{project:group.id,steps:["project_leader"],viewers:[noAccess.id],expected:current.sequence},writer);
    before=downloads.length;const revokedResponse=page.waitForResponse(r=>r.url().includes(resource+"?revision="));
    await button("印刷・PDFへ").click();assert.equal((await revokedResponse).status(),404);await page.waitForFunction(()=>!document.querySelector("#native-export-ack").checked);assert.equal(downloads.length,before);assert.equal(await page.evaluate(()=>window.printCalls),0);
    await coverage.checkpoint("export-"+width+"-revoked",page);
    if(mobile)await capture(page,"native-export-revoked-320",n("status"));else await capture(page,"native-export-revoked",n("status"));
    await page.close();return "export-"+width;
  }finally{await context.close()}
};
