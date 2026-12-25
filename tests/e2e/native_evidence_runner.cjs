const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
const {chromium}=require("playwright");
(async()=>{
  const origin="http://127.0.0.1:"+process.env.FUMITSUGI_TEST_PORT+"/", external=[],errors=[];
  const browser=await chromium.launch({headless:true});
  try{
    const flow=require("./native_evidence200.cjs"),evidenceCases=[];
    const measured=Boolean(process.env.FUMITSUGI_NATIVE_COVERAGE_OUTPUT);
    const width=Number(process.env.FUMITSUGI_NATIVE_EVIDENCE_WIDTH);
    if(measured)assert.ok([1280,320].includes(width),"measured evidence requires one explicit width");
    for(const size of measured?[width]:[1280,320])evidenceCases.push(await flow(browser,origin,size,external,errors));
    assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
    const result={evidenceCases,evidenceObservations:{citation:"cell/formatted; pivot/source-range; chart/series; exact-focus; chat-retained",visibility:"same-named-docs; hidden exclusion; pending old/approved new; stale404; revoked404"},evidenceBrowser:"Chromium "+browser.version(),externalRequests:external.length,pageErrors:errors.length};
    if(measured){result.browser=result.evidenceBrowser;coverage.finish("evidence-"+width,result)}
    console.log(JSON.stringify(result));
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
