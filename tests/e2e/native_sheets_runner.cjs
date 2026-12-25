const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
const {chromium}=require("playwright");
(async()=>{
  const origin="http://127.0.0.1:"+process.env.FUMITSUGI_TEST_PORT+"/",external=[],errors=[];
  const browser=await chromium.launch({headless:true});
  try{
    const flow=require("./native_sheets202.cjs"),sheetCases=[];
    const measured=Boolean(process.env.FUMITSUGI_NATIVE_COVERAGE_OUTPUT),width=Number(process.env.FUMITSUGI_NATIVE_SHEETS_WIDTH);
    if(measured)assert.ok([1280,320].includes(width),"measured sheets require one explicit width");
    for(const size of measured?[width]:[1280,320])sheetCases.push(await flow(browser,origin,size,external,errors));
    assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
    const result={sheetCases,sheetObservations:{layout:"tabs/add/rename/duplicate/move/hide/show/delete-cancel/initial/selection",reference:"cross-cell/named-formula/rename/recalculation/pivot/source-delete-rejection",chart:"cross-sheet-pivot/named-range; SVG22/20; two-persisted-ids; reader-table",storage:"draft/pending-old/approval-new/reader-tabs/revoked403"},sheetBrowser:"Chromium "+browser.version(),externalRequests:external.length,pageErrors:errors.length};
    if(measured){result.browser=result.sheetBrowser;coverage.finish("sheets-"+width,result)}
    console.log(JSON.stringify(result));
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
