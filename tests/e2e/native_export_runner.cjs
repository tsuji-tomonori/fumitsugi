const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
const {chromium}=require("playwright");
(async()=>{
  const origin="http://127.0.0.1:"+process.env.FUMITSUGI_TEST_PORT+"/",external=[],errors=[];
  const browser=await chromium.launch({headless:true});
  try{
    const flow=require("./native_export204.cjs"),exportCases=[];
    const measured=Boolean(process.env.FUMITSUGI_NATIVE_COVERAGE_OUTPUT),width=Number(process.env.FUMITSUGI_NATIVE_EXPORT_WIDTH);
    if(measured)assert.ok([1280,320].includes(width),"measured export requires one explicit width");
    for(const size of measured?[width]:[1280,320])exportCases.push(await flow(browser,origin,size,external,errors));
    assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
    const result={exportCases,exportObservations:{export:"visible-range/columns; xlsx-formulas/styles/merge/values; CSV utf8/cp932/injection; pivot values/SVG",print:"actual Chromium PDF multi-page/repeated Japanese header/long text/merge/no hidden",security:"fresh same-revision no-store GET before export; stale/revoked no output; no writes"},exportBrowser:"Chromium "+browser.version(),externalRequests:external.length,pageErrors:errors.length};
    if(measured){result.browser=result.exportBrowser;coverage.finish("export-"+width,result)}
    console.log(JSON.stringify(result));
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
