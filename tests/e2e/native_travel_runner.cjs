const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
const {chromium}=require("playwright");
const flow=require("./native_travel206.cjs");
const {nativeCapture}=require("./native_guide_capture.cjs");
(async()=>{
  const origin="http://127.0.0.1:"+process.env.FUMITSUGI_TEST_PORT+"/",external=[],errors=[],journeyMeasurements=[];
  const selected=process.env.FUMITSUGI_NATIVE_TRAVEL_CASE,measured=Boolean(process.env.FUMITSUGI_NATIVE_COVERAGE_OUTPUT),segment=process.env.FUMITSUGI_NATIVE_TRAVEL_SEGMENT||null;
  if(measured)assert.ok(selected&&["before","after"].includes(segment),"instrumented travel requires exactly one case and segment");
  else assert.equal(segment,null,"normal travel cannot restrict trace segment");
  const fixtures=selected?flow.fixtures.filter(input=>selected===input.id):flow.fixtures;
  assert.ok(fixtures.length, "指定した旅費シナリオが存在しません");
  const browser=await chromium.launch({headless:true});
  try{
    for(const input of fixtures){
      const scope="travel-"+input.id,guide=nativeCapture(scope);
      journeyMeasurements.push(await flow(browser,origin,input,external,errors,
        (name,page,selector)=>guide.capture(page,scope+"-"+name,page.locator(selector)),segment));
      guide.complete();
    }
    assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
    const result={journeyCases:journeyMeasurements.map(x=>x.case),journeyMeasurements,journeyObservations:{scope:"independent parent and disjoint values",device:"PC and Chromium emulation; no physical device",workflow:"conversion, edit, derivation, draft, reject and resubmit, approval, archive, citation, immediate, revocation",numeric:"reader amount and pivot one line; current citation exact text selection"},journeyBrowser:"Chromium "+browser.version(),externalRequests:0,pageErrors:0};
    if(measured){result.browser=result.journeyBrowser;result.journeyTraceSegment=segment;coverage.finish("travel-"+selected+"-"+segment,result);}
    console.log(JSON.stringify(result));
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
