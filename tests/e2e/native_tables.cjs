const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
const { chromium }=require("playwright");

const port=process.env.FUMITSUGI_TEST_PORT || "8187";
const origin="http://127.0.0.1:"+port+"/";
const pasteBounds="5000 sparse/5002 reject; 5000 dense bytes reject; 100000/100001 input bytes; atomic/readback";
const source="## 明細\n前文\n|項目|文字|数|\n|:---|---:|:---:|\n|**日本語**|001|15|\n|A\\|B|=1+2||\n\n|別表|値|\n|---|---|\n|残す|2|\n後文";
(async()=>{
  const browser=await chromium.launch({headless:true,args:["--no-sandbox"]});
  try {
    const scope=process.env.FUMITSUGI_NATIVE_STAGE||"native";
    const measuredFamily=["border","merge","format","batch"].includes(scope);
    const measured=Boolean(process.env.FUMITSUGI_NATIVE_COVERAGE_OUTPUT);
    assert.ok(["native","base","advanced","formula","functions","data","pivot","chart","review","evidence","rules","sheets","import","export"].includes(scope)||measured&&(measuredFamily||scope==="bounds"));
    const {capture,complete}=require("./native_guide_capture.cjs").nativeCapture(measuredFamily?"advanced":scope==="bounds"?"base":scope);
    const external=[],errors=[];
    if(scope==="bounds"){
      const gridFlow=require("./native_grid189.cjs"),gridCases=[];
      for(const width of [1280,390])gridCases.push(await gridFlow.boundsSave(browser,origin,width,external,errors,capture));
      complete();assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
      const result={gridCases,gridObservations:{pasteBounds},browser:"Chromium "+browser.version(),externalRequests:0,pageErrors:0};
      coverage.finish(scope,result);console.log(JSON.stringify(result));return;
    }
    if(["advanced","formula","functions","data","pivot","chart","review","evidence","rules","sheets","import","export"].includes(scope)||measuredFamily){
      const advancedResult=scope==="advanced"||measuredFamily ? await advancedCases(browser,origin,external,errors,capture,measuredFamily?scope:null) : scope==="formula" ? await formulaCases(browser,origin,external,errors,capture) : scope==="functions" ? await functionCases(browser,origin,external,errors,capture) : scope==="data" ? await dataCases(browser,origin,external,errors,capture) : scope==="pivot" ? await pivotCases(browser,origin,external,errors,capture) : scope==="chart" ? await chartCases(browser,origin,external,errors,capture) : scope==="review" ? await reviewCases(browser,origin,external,errors,capture) : scope==="evidence" ? await evidenceCases(browser,origin,external,errors,capture) : scope==="rules" ? await rulesCases(browser,origin,external,errors,capture) : scope==="sheets" ? await sheetsCases(browser,origin,external,errors,capture) : scope==="import" ? await importCases(browser,origin,external,errors,capture) : await exportCases(browser,origin,external,errors,capture);
      complete();assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
      const result={...advancedResult,browser:"Chromium "+browser.version(),externalRequests:0,pageErrors:0};
      coverage.finish(scope,result);
      console.log(JSON.stringify(result));
      return;
    }
    const context=await browser.newContext({viewport:{width:1280,height:1000},locale:"ja-JP"});
    await coverage.route(context,origin,external);
    const headers={Authorization:"Bearer browser-fixture"};
    async function api(path, method="GET",data) {
      const result=await context.request.fetch(origin+"api/"+path,{method,headers,data});
      assert.ok(result.ok(),path+" "+result.status()+" "+await result.text());
      return result.json();
    }
    assert.equal((await api("me")).native_spreadsheets,true,"合成環境でのみ機能を有効化");
    const group=await api("groups","POST",{kind:"プロジェクト",name:"表計算の合成テスト",leaders:["browser-user"]});
    const doc=await api("documents","POST",{project:group.id});
    const page=await context.newPage();
    page.on("pageerror",error=>{errors.push(error.message);console.error("PAGE",error)});
    page.on("console",msg=>{if(msg.type()==="error") console.error("CONSOLE",msg.text())});
    await page.addInitScript(()=>localStorage.setItem("access","browser-fixture"));
    await page.goto(origin+"#/workspace/"+doc.id);
    const button=name=>page.getByRole("button",{name,exact:true});
    const body=page.locator("#body");
    const book=()=>page.locator("#native-book").inputValue().then(JSON.parse);
    await body.fill(source,{timeout:60000});
    await page.locator("#title").fill("表計算188");
    await page.locator("#native-tools summary").click();
    await button("変換候補を更新").click();
    assert.equal(await page.locator("#native-candidate option").count(),2);
    await page.locator("#native-candidate").selectOption("0");
    await page.locator("#native-name").fill("旅費");
    await page.locator("#native-numeric").fill("3");
    await button("表計算に変換").click();
    await page.locator("#native-confirm").waitFor();
    assert.match(await page.locator("#native-confirm-preview").innerText(),/text = 001/);
    assert.match(await page.locator("#native-confirm-preview").innerText(),/text = =1\+2/);
    await capture(page,"native-convert-preview",page.locator("#native-confirm-preview"));
    await button("変換を取消").click();
    assert.equal(await body.inputValue(),source);
    assert.equal(await book(),null);
    await button("表計算に変換").click();
    await button("変換を確定").click();
    const converted=await body.inputValue();
    assert.match(converted,/<!--表計算:/);
    assert.ok(converted.includes("|別表|値|\n|---|---|\n|残す|2|"));
    assert.equal((await book()).tables.length,1);
    await button("表計算の操作を元に戻す").click();
    assert.equal(await body.inputValue(),source);
    assert.equal(await book(),null);
    await button("表計算に変換").click();
    await button("変換を確定").click();
    const native=await book(), text=await body.inputValue();
    await button("整形編集").click();
    assert.ok(await page.locator("#rich-body [data-native-marker] table").isVisible());
    assert.match(await page.locator("#rich-body [data-native-marker]").innerText(),/001/);
    const bold=page.locator('#rich-body [data-inline-row="1"][data-inline-column="0"] strong');
    assert.equal(await bold.innerText(),"日本語");
    assert.equal((await book()).tables[0].sheets[0].cells.find(c=>c.row==="r2"&&c.column==="c1").input.value,"**日本語**");
    await button("Markdown原文").click();
    assert.equal(await body.inputValue(),text);
    await button("Markdownを書き出す").click();
    assert.match(await page.locator("#native-export").inputValue(),/001/);
    await capture(page,"native-markdown-export",page.locator("#native-export"));
    await page.locator("#native-export-dialog").getByRole("button",{name:"閉じる"}).click();
    assert.deepEqual(await book(),native);
    const saved=page.waitForResponse(r=>r.url().endsWith("/personal-draft") && r.request().method()==="PUT");
    await button("下書きを保存").click();
    assert.equal((await saved).status(),200);
    const confirmed=(await api("documents/"+doc.id+"/personal-draft")).draft;
    assert.equal(confirmed.text,text);
    assert.equal(confirmed.spreadsheet.tables[0].id,native.tables[0].id);
    // 同じ画面から競合した書込みを試す。最新世代を自動選択してはならない。
    await api("documents/"+doc.id+"/personal-draft","PUT",{
      title:"先に保存した作業",text,expected:confirmed.expected,generation:confirmed.generation,
      spreadsheet:confirmed.spreadsheet,
    });
    // 保存後の再描画でpersonalを明示的に読み込む。
    await page.locator("#body").waitFor();
    await page.locator("#title").fill("後から保存する入力");
    const conflict=page.waitForResponse(r=>r.url().endsWith("/personal-draft") && r.request().method()==="PUT");
    await button("下書きを保存").click();
    assert.equal((await conflict).status(),409);
    assert.equal(await page.locator("#title").inputValue(),"後から保存する入力");
    assert.equal(await body.inputValue(),text);
    assert.equal((await book()).tables[0].id,native.tables[0].id);
    assert.equal((await api("documents/"+doc.id+"/personal-draft")).draft.title,"先に保存した作業");
    assert.equal(await page.getByRole("link",{name:"最新版を別タブで確認（この入力を保持）"}).getAttribute("target"),"_blank");
    await capture(page,"native-draft-conflict",page.getByRole("link",{name:"最新版を別タブで確認（この入力を保持）"}));
    // Normal acceptance verifies the real popup. Instrumented coverage retains its isolated
    // editor/reader contexts; the existing normal case cannot pass before the popup read completes.
    if(!measured)await require("./native_conflict_tab187.cjs")(page,context,(await api("documents/"+doc.id+"/personal-draft")).draft,errors);
    // 公開側の競合も実HTTPで発生させる。
    const published = await api("documents/"+doc.id+"/revisions","POST",{
      title:"先行公開",expected:doc.sequence,sections:[{heading:"明細",text:text.split("\n").slice(1).join("\n")}],
      spreadsheet:confirmed.spreadsheet,
    });
    await button("公開へ").click();
    const publicationConflict=page.waitForResponse(r=>r.url().endsWith("/revisions") && r.request().method()==="POST");
    await button("即時公開する").click();
    assert.equal((await publicationConflict).status(),409);
    assert.equal(await page.locator("#title").inputValue(),"後から保存する入力");
    assert.equal(await body.inputValue(),text);
    assert.equal((await book()).tables[0].id,native.tables[0].id);
    const current=await api("documents/"+doc.id);
    assert.equal(current.id,published.published);
    assert.equal(current.title,"先行公開");
    const reader=await context.newPage();
    reader.on("pageerror",error=>errors.push(error.message));
    await reader.goto(origin+"#/documents/"+doc.id);
    await reader.locator(".reader-section .native-table").waitFor({timeout:60000});
    assert.match(await reader.locator(".reader-section .native-table").innerText(),/001/);
    assert.equal(await reader.locator(".reader-section .native-table").count(),1);
    assert.match(await reader.locator(".reader-section").innerText(),/残す/);
    await capture(reader,"native-reader-table",reader.locator(".reader-section .native-table"));
    await coverage.checkpoint("base-editor",page);
    await coverage.checkpoint("base-reader",reader);
    const gridFlow=require("./native_grid189.cjs");
    const gridCases=[];
    for(const width of [1280,390,320])gridCases.push(await gridFlow(browser,origin,width,external,errors,capture));
    gridCases.push(...await gridFlow.permissionRestore(browser,origin,external,errors));
    if(!measured)for(const width of [1280,390])gridCases.push(await gridFlow.boundsSave(browser,origin,width,external,errors,capture));
    const guideGapCases=await require("./native_guide_gaps100.cjs")(browser,origin,external,errors,capture);
    const advancedResult=scope==="base"?{}:await advancedCases(browser,origin,external,errors,capture);
    const formulaResult=scope==="base"?{}:await formulaCases(browser,origin,external,errors,capture);
    const functionResult=scope==="base"?{}:await functionCases(browser,origin,external,errors,capture);
    const dataResult=scope==="base"?{}:await dataCases(browser,origin,external,errors,capture);
    const pivotResult=scope==="base"?{}:await pivotCases(browser,origin,external,errors,capture);
    const chartResult=scope==="base"?{}:await chartCases(browser,origin,external,errors,capture);
    const reviewResult=scope==="base"?{}:await reviewCases(browser,origin,external,errors,capture);
    const evidenceResult=scope==="base"?{}:await evidenceCases(browser,origin,external,errors,capture);
    const rulesResult=scope==="base"?{}:await rulesCases(browser,origin,external,errors,capture);
    const sheetsResult=scope==="base"?{}:await sheetsCases(browser,origin,external,errors,capture);
    const importResult=scope==="base"?{}:await importCases(browser,origin,external,errors,capture);
    const exportResult=scope==="base"?{}:await exportCases(browser,origin,external,errors,capture);
    complete();
    assert.deepEqual(external,[]);
    assert.deepEqual(errors,[]);
    const result={
      capability:"native-spreadsheet-187-206",guideGapCases,...advancedResult,...formulaResult,...functionResult,...dataResult,...pivotResult,...chartResult,...reviewResult,...evidenceResult,...rulesResult,...sheetsResult,...importResult,...exportResult,gridCases,browser:"Chromium "+browser.version(),
      cases:["select-convert","cancel","undo","source-visual","markdown-export","personal-save",
        "personal-conflict-keeps-input","publication-conflict-keeps-input","reader-native-table"],
      http:{personalSaved:200,personalConflict:409,publicationConflict:409},
      gridObservations:{
        touchHandles:"both-ends-CDP",ime:"trusted-composition-start-and-Enter; synthetic-insertText-end",
        inlineEditor:"1280/390/320; literal/IME/cancel/pending/no-write/revoked/expand-position",...(!measured?{pasteBounds}:{}),revokedWrite:403,restore:"new-version-same-table-and-body"
      },externalRequests:external.length,pageErrors:errors.length
    };
    coverage.finish(scope,result);
    console.log(JSON.stringify(result));
  } finally {await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1;});


async function advancedCases(browser,origin,external,errors,capture,selected=null){
    const result={};
    if(!selected||selected==="border"){
      const flow=require("./native_borders190.cjs"),cases=[];
      for(const width of [1280,320])cases.push(await flow(browser,origin,width,external,errors,capture));
      result.borderCases=cases;
      result.borderObservations={edges:"shared-single; neighbor-eraser/undo/redo; pen",draw:"CSS/SVG; pixel-color at 100/125-percent; print-media",storage:"body/preview/draft/reopen/publish; revoked403; old-version-new-revision"};
    }
    if(!selected||selected==="merge"){
      const flow=require("./native_merge191.cjs"),cases=[];
      for(const width of [1280,320])cases.push(await flow(browser,origin,width,external,errors,capture));
      result.mergeCases=cases;
      result.mergeObservations={selection:"rectangle/anchor/keyboard/touch; cancel/explicit-discard/undo/redo; overlap-rejected",edges:"inner-hidden/outer-edited/restored; pixel-color; print-media",storage:"inline/preview/draft/reopen/publish; revoked403; old-version-new-revision"};
    }
    if(!selected||selected==="format"){
      const flow=require("./native_format192.cjs"),cases=[];
      for(const width of [1280,320])cases.push(await flow(browser,origin,width,external,errors,capture));
      result.formatCases=cases;
      result.formatObservations={display:"percent/currency/zero/text/date/time; raw-entry; mixed/partial/copy/reset",storage:"typed-values/draft/reopen/reader/print; revoked403; old-version-new-revision"};
    }
    if(!selected||selected==="batch"){
      const flow=require("./native_batch193.cjs"),cases=[];
      for(const width of [1280,320])cases.push(await flow(browser,origin,width,external,errors,capture));
      result.batchCases=cases;
      result.batchObservations={batch:"clipboard/TSV; literal; transpose/cut/format/paste/clear; fill-handle; search/replace/undo/redo; invalid-atomic",storage:"typed-values/draft/reopen/publish; revoked403; old-version-new-revision"};
    }
    return result;
}


async function formulaCases(browser,origin,external,errors,capture){
    const formulaFlow=require("./native_formula194.cjs"),formulaCases=[];
    for(const width of [1280,320])formulaCases.push(await formulaFlow(browser,origin,width,external,errors,capture));
    return {formulaCases,formulaObservations:{calculation:"relative/absolute; DAG; range; cycle; REF; cut/axis; pending/limit",storage:"managed-cache422; error-publication422/draft-kept/corrected; draft/reopen/publish/read; revoked403; downgrade409/safe-restore"}};
}

async function functionCases(browser,origin,external,errors,capture){
    const functionFlow=require("./native_functions195.cjs"),functionCases=[];
    for(const width of [1280,320])functionCases.push(await functionFlow(browser,origin,width,external,errors,capture));
    return {functionCases,functionObservations:{catalog:"41-identifiers; Japanese-purpose/argument/example; SUMIFS3500/XLOOKUP-fallback; lazy/shape-error",storage:"recorded-UTC/JST; immutable-draft/publication/read; revoked403"}};
}

async function dataCases(browser,origin,external,errors,capture){
    const dataFlow=require("./native_data196.cjs"),dataCases=[];
    for(const width of [1280,320])dataCases.push(await dataFlow(browser,origin,width,external,errors,capture));
    return {dataCases,dataObservations:{data:"named-range; stable-typed-sort; AND-filter/count; SUM6500/SUBTOTAL3500; hidden109; append/formula/style",storage:"draft/reopen/publish; temporary-reader/filter/sort/no-write; duplicate-header-rejected",readerNumeric:"typed nowrap; explicit wrap/vertical/text retained; actual narrow scroll and text selection before/after redraw"}};
}

async function pivotCases(browser,origin,external,errors,capture){
    const pivotFlow=require("./native_pivot197.cjs"),pivotCases=[];
    for(const width of [1280,320])pivotCases.push(await pivotFlow(browser,origin,width,external,errors,capture));
    return {pivotCases,pivotObservations:{pivot:"sum3500-count2-average1750; month; collapse; zero-rows; output-collision; visible-filter; source-deleted-retained/undo",storage:"draft/reopen/PC-320-publication/reader-temporary-no-write; immutable-source"}};
}


async function chartCases(browser,origin,external,errors,capture){
    const chartFlow=require("./native_chart198.cjs"),chartCases=[],chartPresentation=[];
    for(const width of [1280,320])chartCases.push(await chartFlow(browser,origin,width,external,errors,capture,chartPresentation));
    return {chartCases,chartPresentation,chartObservations:{chart:"seven-SVG-types; keyboard-mark/title; series3500→4000; table-and-alt; move/duplicate/delete/resize; invalid-width/axis",storage:"body/draft/reopen/PC-320-publication/print/synthetic-reader-filter; originals/previous-version"}};
}

async function reviewCases(browser,origin,external,errors,capture){
    const reviewFlow=require("./native_review199.cjs"),reviewCases=[];
    for(const width of [1280,320])reviewCases.push(await reviewFlow(browser,origin,width,external,errors,capture));
    return {reviewCases,reviewBrowser:"Chromium "+browser.version(),reviewObservations:{review:"same-value-formula-diff; clock; error-publish422/draft-kept; rejection/second-approved; immutable-archive",storage:"reader-old404; editor-history-only; revoked403/unpublished404"}};
}

async function evidenceCases(browser,origin,external,errors,capture){
    const evidenceFlow=require("./native_evidence200.cjs"),evidenceCases=[];
    for(const width of [1280,320])evidenceCases.push(await evidenceFlow(browser,origin,width,external,errors,capture));
    return {evidenceCases,evidenceBrowser:"Chromium "+browser.version(),evidenceObservations:{citation:"cell/formatted; pivot/source-range; chart/series; exact-focus; chat-retained",visibility:"same-named-docs; hidden exclusion; pending old/approved new; stale404; revoked404"}};
}

async function rulesCases(browser,origin,external,errors,capture){
    const rulesFlow=require("./native_rules201.cjs"),rulesCases=[];
    for(const width of [1280,320])rulesCases.push(await rulesFlow(browser,origin,width,external,errors,capture));
    return {rulesCases,rulesBrowser:"Chromium "+browser.version(),rulesObservations:{validation:"0/1/99/100/blank; rejection keeps input; warning accepted",format:"base restored; color/icon/bar; protection atomic paste/delete/replace",storage:"explicit unlock/relock; draft/reopen; approval immutable old; new reader; revoked403"}};
}

async function sheetsCases(browser,origin,external,errors,capture){
    const flow=require("./native_sheets202.cjs"),sheetCases=[];
    for(const width of [1280,320])sheetCases.push(await flow(browser,origin,width,external,errors,capture));
    return {sheetCases,sheetObservations:{layout:"tabs/add/rename/duplicate/move/hide/show/delete-cancel/initial/selection",reference:"cross-cell/named-formula/rename/recalculation/pivot/source-delete-rejection",chart:"cross-sheet-pivot/named-range; SVG22/20; two-persisted-ids; reader-table",storage:"draft/pending-old/approval-new/reader-tabs/revoked403"},sheetBrowser:"Chromium "+browser.version()};
}

async function importCases(browser,origin,external,errors,capture){
    const flow=require("./native_import203.cjs"),importCases=[];
    for(const width of [1280,320])importCases.push(await flow(browser,origin,width,external,errors,capture));
    return {importCases,importObservations:{preview:"xlsx-sheet/range/typed-values/date/style/borders/merge/width/formula/cache/loss-confirm; utf8/cp932-csv/typed/literal",storage:"corrupt/cancel no-write; attachments retained; draft/pending-old/approved-reader/revoked403"},importBrowser:"Chromium "+browser.version()};
}

async function exportCases(browser,origin,external,errors,capture){
    const flow=require("./native_export204.cjs"),exportCases=[];
    for(const width of [1280,320])exportCases.push(await flow(browser,origin,width,external,errors,capture));
    return {exportCases,exportObservations:{export:"visible-range/columns; xlsx-formulas/styles/merge/values; CSV utf8/cp932/injection; pivot values/SVG",print:"actual Chromium PDF multi-page/repeated Japanese header/long text/merge/no hidden",security:"fresh same-revision no-store GET before export; stale/revoked no output; no writes"},exportBrowser:"Chromium "+browser.version()};
}
