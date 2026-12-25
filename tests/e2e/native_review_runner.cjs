const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
const {chromium}=require("playwright");
(async()=>{
  const origin="http://127.0.0.1:"+process.env.FUMITSUGI_TEST_PORT+"/", external=[],errors=[];
  const browser=await chromium.launch({headless:true});
  try{
    const flow=require("./native_review199.cjs"),reviewCases=[];
    const measured=Boolean(process.env.FUMITSUGI_NATIVE_COVERAGE_OUTPUT);
    const width=Number(process.env.FUMITSUGI_NATIVE_REVIEW_WIDTH);
    if(measured)assert.ok([1280,320].includes(width),"measured review requires one explicit width");
    for(const size of measured?[width]:[1280,320])reviewCases.push(await flow(browser,origin,size,external,errors));
    assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
    const result={reviewCases,reviewObservations:{review:"same-value-formula-diff; clock; error-publish422/draft-kept; rejection/second-approved; immutable-archive",storage:"reader-old404; editor-history-only; revoked403/unpublished404"},reviewBrowser:"Chromium "+browser.version(),externalRequests:external.length,pageErrors:errors.length};
    if(measured){result.browser=result.reviewBrowser;coverage.finish("review-"+width,result)}
    console.log(JSON.stringify(result));
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
