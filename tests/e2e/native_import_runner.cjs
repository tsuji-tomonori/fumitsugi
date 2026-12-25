const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
const {chromium}=require("playwright");
(async()=>{
  const origin="http://127.0.0.1:"+process.env.FUMITSUGI_TEST_PORT+"/",external=[],errors=[];
  const browser=await chromium.launch({headless:true});
  try{
    const flow=require("./native_import203.cjs"),importCases=[];
    const measured=Boolean(process.env.FUMITSUGI_NATIVE_COVERAGE_OUTPUT),width=Number(process.env.FUMITSUGI_NATIVE_IMPORT_WIDTH);
    if(measured)assert.ok([1280,320].includes(width),"measured import requires one explicit width");
    for(const size of measured?[width]:[1280,320])importCases.push(await flow(browser,origin,size,external,errors));
    assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
    const result={importCases,importObservations:{preview:"xlsx-sheet/range/typed-values/date/style/borders/merge/width/formula/cache/loss-confirm; utf8/cp932-csv/typed/literal",storage:"corrupt/cancel no-write; attachments retained; draft/pending-old/approved-reader/revoked403"},importBrowser:"Chromium "+browser.version(),externalRequests:external.length,pageErrors:errors.length};
    if(measured){result.browser=result.importBrowser;coverage.finish("import-"+width,result)}
    console.log(JSON.stringify(result));
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
