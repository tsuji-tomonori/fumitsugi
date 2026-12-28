const assert=require("node:assert/strict");

module.exports=async function trace99(browser,origin,guideCapture){
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const context=await browser.newContext();
  async function policy(method="GET",data){
    const reply=await context.request.fetch(origin+"api/approval-policy",{method,data,headers:{Authorization:"Bearer browser-fixture","X-Test-Screen":"fixture"}});
    assert.equal(reply.status(),200,await reply.text());
    return reply.json();
  }
  try{
    const original=await policy();
    const terms={steps:original.steps,access_steps:original.access_steps,auto_values:original.auto_values??[]};
    const isolate=Object.values(terms).some(items=>items.length);
    if(isolate)await policy("PUT",{steps:[],access_steps:[],auto_values:[],expected:original.generation});
    try{
      await require("./operation_trace99.cjs")(browser,origin);
      await require("./reader_trace99.cjs")(browser,origin);
      await require("./reader_journey99.cjs")(browser,origin);
      await require("./writer_journey99.cjs")(browser,origin);
      await require("./draft_retry99.cjs")(browser,origin);
      await require("./admin_trace99.cjs")(browser,origin);
      await require("./access_trace99.cjs")(browser,origin);
      await require("./settings_trace99.cjs")(browser,origin);
      await require("./review_trace99.cjs")(browser,origin);
      await require("./inquiry_trace99.cjs")(browser,origin,guideCapture);
      await require("./dashboard_trace99.cjs")(browser,origin);
    }finally{
      const current=await policy();
      if(isolate){
        const restored=await policy("PUT",{...terms,expected:current.generation});
        assert.deepEqual({steps:restored.steps,access_steps:restored.access_steps,auto_values:restored.auto_values??[]},terms);
      }else{
        assert.deepEqual({steps:current.steps,access_steps:current.access_steps,auto_values:current.auto_values??[]},terms);
      }
    }
  }finally{await context.close()}
};
