const assert=require("node:assert/strict");
const {chromium}=require("playwright");
const {join}=require("node:path");
const run=require("./native_emphasis188.cjs");
const {nativeCapture}=require("./native_guide_capture.cjs");
(async()=>{
  const origin="http://127.0.0.1:"+process.env.FUMITSUGI_TEST_PORT+"/",external=[],errors=[];
  const browser=await chromium.launch({headless:true});
  const capture=async(page,name,target)=>{
    if(!process.env.FUMITSUGI_LOCAL_EVIDENCE_DIR)return;
    await target.scrollIntoViewIfNeeded();
    await page.screenshot({path:join(process.env.FUMITSUGI_LOCAL_EVIDENCE_DIR,name+".png"),animations:"disabled"});
  };
  try{
    const cases=[];
    const widths=process.env.FUMITSUGI_EMPHASIS_WIDTH?[Number(process.env.FUMITSUGI_EMPHASIS_WIDTH)]:[1280,320];
    assert.ok(widths.every(width=>[1280,320].includes(width)));
    for(const width of widths){
      const integrated=nativeCapture("emphasis-"+width);
      cases.push(await run(browser,origin,width,external,errors,
        process.env.FUMITSUGI_NATIVE_GUIDE_DIR?integrated.capture:capture));
      integrated.complete();
    }
    assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
    console.log(JSON.stringify({
      emphasisCases:cases.map(row=>row.case),emphasisMeasurements:cases,
      emphasisObservations:{display:"explicit markdown emphasis; raw old literal/formula/numeric; format undo/copy/reset",
        storage:"draft/reopen/publish/same-revision reader",print:"actual PDF both widths with raw literal and formula"},
      emphasisBrowser:"Chromium "+browser.version(),externalRequests:0,pageErrors:0
    }));
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
