const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
const {chromium}=require("playwright");
(async()=>{
  const origin="http://127.0.0.1:"+process.env.FUMITSUGI_TEST_PORT+"/",external=[],errors=[];
  const browser=await chromium.launch({headless:true});
  try{
    const flow=require("./native_rules201.cjs"),rulesCases=[];
    const measured=Boolean(process.env.FUMITSUGI_NATIVE_COVERAGE_OUTPUT),width=Number(process.env.FUMITSUGI_NATIVE_RULES_WIDTH);
    if(measured)assert.ok([1280,320].includes(width),"measured rules require one explicit width");
    for(const size of measured?[width]:[1280,320])rulesCases.push(await flow(browser,origin,size,external,errors));
    assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
    const result={rulesCases,rulesObservations:{validation:"0/1/99/100/blank; rejection keeps input; warning accepted",format:"base restored; color/icon/bar; protection atomic paste/delete/replace",storage:"explicit unlock/relock; draft/reopen; approval immutable old; new reader; revoked403"},rulesBrowser:"Chromium "+browser.version(),externalRequests:external.length,pageErrors:errors.length};
    if(measured){result.browser=result.rulesBrowser;coverage.finish("rules-"+width,result)}
    console.log(JSON.stringify(result));
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
