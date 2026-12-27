const fs=require("node:fs");
const path=require("node:path");
const assert=require("node:assert/strict");
const rows=require("./native_guide_map.json");
function expectedCaptures(scope="native"){
  assert.ok(["native","base","advanced","formula","functions","data","pivot","chart","review","evidence","rules","sheets","import","export","perf-1280","perf-768","travel-parent","travel-independent","joint","emphasis-1280","emphasis-320"].includes(scope));
  const advanced=new Set(["UI-195","UI-196","UI-197","UI-198","UI-199","UI-200"]);
  const formula=new Set(["UI-201","UI-202","UI-203","UI-204"]);
  const functions=new Set(["UI-206","UI-207","UI-208","UI-209"]);
  const data=new Set(["UI-211","UI-212","UI-213","UI-214"]);
  const pivot=new Set(["UI-216","UI-217","UI-218","UI-220","UI-221"]);
  const chart=new Set(["UI-222","UI-223","UI-224","UI-225","UI-226","UI-227"]);
  const review=new Set(["UI-228","UI-229","UI-230"]);
  const evidence=new Set(["UI-234","UI-235"]);
  const rules=new Set(["UI-238","UI-239","UI-240"]);
  const sheets=new Set(["UI-244","UI-245","UI-247","UI-248"]);
  const imported=new Set(["UI-253","UI-254","UI-255"]);
  const exported=new Set(["UI-259","UI-260","UI-261","UI-262"]);
  const perf=new Set(["UI-266","UI-272","UI-281"]);
  const travel=new Set(["UI-278","UI-280"]);
  const included=id=>scope.startsWith("emphasis-")?["UI-187","UI-262"].includes(id):
    scope==="joint"?id==="ACCESS-048":
    scope==="formula"?formula.has(id):
    scope==="functions"?functions.has(id):
    scope==="data"?data.has(id):
    scope==="pivot"?pivot.has(id):
    scope==="chart"?chart.has(id):
    scope==="review"?review.has(id):
    scope==="evidence"?evidence.has(id):
    scope==="rules"?rules.has(id):
    scope==="sheets"?sheets.has(id):
    scope==="import"?imported.has(id):
    scope==="export"?exported.has(id):
    scope.startsWith("perf-")?perf.has(id):
    scope.startsWith("travel-")?travel.has(id):
    id!=="ACCESS-048"&&(scope==="native"||(scope==="advanced"?advanced.has(id):!advanced.has(id)&&!formula.has(id)&&!functions.has(id)&&!data.has(id)&&!pivot.has(id)&&!chart.has(id)&&!review.has(id)&&!evidence.has(id)&&!rules.has(id)&&!sheets.has(id)&&!imported.has(id)&&!exported.has(id)&&!perf.has(id)&&!travel.has(id)));
  const expected=new Set(Object.entries(rows).filter(([id])=>included(id)).flatMap(([,row])=>row.images).filter(image=>{
    if(scope.startsWith("emphasis-"))return image.startsWith("emphasis-")&&image.endsWith("-"+scope.split("-")[1]);
    if(image.startsWith("emphasis-"))return false;
    return scope==="perf-1280"?!image.endsWith("-768"):scope==="perf-768"?image.endsWith("-768"):scope.startsWith("travel-")?image.startsWith(scope+"-"):true;
  }));
  return expected;
}
function nativeCapture(scope="native"){
  const expected=expectedCaptures(scope);
  const directory=process.env.FUMITSUGI_NATIVE_GUIDE_DIR, captured=new Set();
  if(!directory) return {capture:async()=>{},complete:()=>{}};
  fs.mkdirSync(directory,{recursive:true});
  async function capture(page,id,target){
    assert.ok(expected.has(id)&&!captured.has(id),id);
    await target.waitFor({state:"visible"});
    await target.scrollIntoViewIfNeeded();
    const visible=await page.locator("body").innerText();
    const values=await page.locator("input:visible,textarea:visible").evaluateAll(fields=>fields.map(f=>f.value));
    assert.doesNotMatch([visible,...values].join(" "),/(?:browser|reader|review|login|editor|suspension(?:-peer)?)-fixture|[\w.+-]+@[\w.-]+\.[a-z]{2,}|Bearer\s+\S+|eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+/i);
    const root=page.locator("html"), previous=await root.getAttribute("data-mode");
    const outline=await target.evaluate(el=>el.style.outline);
    try{
      for(const mode of ["light","dark"]){
        await root.evaluate((el,value)=>el.setAttribute("data-mode",value),mode);
        const base=path.join(directory,id+"-"+mode);
        const original=await page.screenshot({path:base+"-original.png",animations:"disabled"});
        await target.evaluate(el=>el.style.outline="3px solid #b42318");
        const marked=await page.screenshot({path:base+"-marked.png",animations:"disabled"});
        // アニメーション等の差ではなく、指定危険色の実画素増分を確認する。
        const painted=await page.evaluate(async pair=>{
          async function count(encoded){
            const bytes=Uint8Array.from(atob(encoded),n=>n.charCodeAt(0));
            const bitmap=await createImageBitmap(new Blob([bytes],{type:"image/png"}));
            const c=document.createElement("canvas");c.width=bitmap.width;c.height=bitmap.height;
            const ctx=c.getContext("2d");ctx.drawImage(bitmap,0,0);const pixels=ctx.getImageData(0,0,c.width,c.height).data;
            let n=0;for(let i=0;i<pixels.length;i+=4)if(pixels[i]===180&&pixels[i+1]===35&&pixels[i+2]===24)n++;
            bitmap.close();return [c.width,c.height,n];
          }
          return [await count(pair[0]),await count(pair[1])];
        },[original.toString("base64"),marked.toString("base64")]);
        assert.deepEqual(painted[0].slice(0,2),painted[1].slice(0,2),id+" 原画と赤枠の寸法が不一致");
        assert.ok(!original.equals(marked)&&painted[1][2]>painted[0][2],id+" 赤枠が表示されていない");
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
module.exports={nativeCapture,expectedCaptures};
