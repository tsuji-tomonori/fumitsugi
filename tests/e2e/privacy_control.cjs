const {chromium}=require("playwright");
async function privacyControl(browser){
  const sample=await browser.newPage();
  try {
    await sample.setContent('<p style="font:48px Arial;background:white;color:black">reader@example.com</p>');
    await sample.locator("p").screenshot({path:"build/privacy-control.png"});
  } finally { await sample.close(); }
}
module.exports=privacyControl;
if(require.main===module){
  (async()=>{const browser=await chromium.launch({headless:true});try{await privacyControl(browser)}finally{await browser.close()}})().catch(error=>{console.error(error);process.exitCode=1});
}
