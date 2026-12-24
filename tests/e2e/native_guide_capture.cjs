const fs=require("node:fs");
const path=require("node:path");
const assert=require("node:assert/strict");
const rows=require("./native_guide_map.json");
const expected=new Set(Object.values(rows).flatMap(row=>row.images));
function nativeCapture(){
  const directory=process.env.FUMITSUGI_NATIVE_GUIDE_DIR, captured=new Set();
  if(!directory) return {capture:async()=>{},complete:()=>{}};
  fs.mkdirSync(directory,{recursive:true});
  async function capture(page,id,target){
    assert.ok(expected.has(id)&&!captured.has(id),id);
    await target.waitFor({state:"visible"});
    await target.scrollIntoViewIfNeeded();
    const visible=await page.locator("body").innerText();
    const values=await page.locator("input:visible,textarea:visible").evaluateAll(fields=>fields.map(f=>f.value));
    assert.doesNotMatch([visible,...values].join(" "),/(?:browser|reader|review|login)-fixture|[\w.+-]+@[\w.-]+\.[a-z]{2,}|Bearer\s+\S+/i);
    const root=page.locator("html"), previous=await root.getAttribute("data-mode");
    const outline=await target.evaluate(el=>el.style.outline);
    try{
      for(const mode of ["light","dark"]){
        await root.evaluate((el,value)=>el.setAttribute("data-mode",value),mode);
        const base=path.join(directory,id+"-"+mode);
        await page.screenshot({path:base+"-original.png",animations:"disabled"});
        await target.evaluate(el=>el.style.outline="3px solid #b42318");
        await page.screenshot({path:base+"-marked.png",animations:"disabled"});
        assert.ok(!fs.readFileSync(base+"-original.png").equals(fs.readFileSync(base+"-marked.png")),id+" 赤枠が表示されていない");
        await target.evaluate((el,value)=>el.style.outline=value,outline);
      }
    }finally{
      await root.evaluate((el,value)=>value===null?el.removeAttribute("data-mode"):el.setAttribute("data-mode",value),previous);
      await target.evaluate((el,value)=>el.style.outline=value,outline);
    }
    captured.add(id);
  }
  return {capture,complete:()=>assert.deepEqual(captured,expected)};
}
module.exports={nativeCapture};
