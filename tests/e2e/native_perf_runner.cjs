const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
const {chromium}=require("playwright");
const {nativeCapture}=require("./native_guide_capture.cjs");
(async()=>{
  const origin="http://127.0.0.1:"+process.env.FUMITSUGI_TEST_PORT+"/",external=[],errors=[];
  const browser=await chromium.launch({headless:true});
  try{
    const flow=require("./native_perf205.cjs"),perfMeasurements=[];
    const measured=Boolean(process.env.FUMITSUGI_NATIVE_COVERAGE_OUTPUT),selected=process.env.FUMITSUGI_NATIVE_PERF_WIDTH;
    const phase=process.env.FUMITSUGI_NATIVE_PERF_PHASE??null;
    if(measured){assert.ok(selected,"instrumented performance requires one width");assert.ok(["input","derived","recovery"].includes(phase));}
    else assert.equal(phase,null,"normal performance requires all operations");
    assert.ok(!selected||["1280","768"].includes(selected));
    for(const width of selected?[Number(selected)]:[1280,768]){
      const guide=nativeCapture("perf-"+width);
      perfMeasurements.push(await flow(browser,origin,width,external,errors,guide.capture,phase));
      guide.complete();
    }
    assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
    const result={perfCases:perfMeasurements.map(x=>x.case),perfMeasurements,perfObservations:{capacity:"240x20/720 stored cells/normalized near 100KB; 1000x20 candidate beyond current storage",recovery:"queue abort/current-input kept; changed queued input rejected; request abort/response loss/HTTP 504 before and after commit/idempotent retry; save concurrent edit retained"},perfBrowser:"Chromium "+browser.version(),externalRequests:external.length,pageErrors:errors.length};
    if(measured){
      result.browser=result.perfBrowser;
      result.perfTraceMeasurements=result.perfMeasurements;
      delete result.perfMeasurements;
      result.perfTimingScope="instrumented-not-production-p95";
      result.perfTraceOperation=phase;
      coverage.finish("perf-"+selected+"-"+phase,result);
    }
    console.log(JSON.stringify(result));
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
