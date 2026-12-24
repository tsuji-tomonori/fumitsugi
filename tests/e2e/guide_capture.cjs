const fs=require("node:fs");
const path=require("node:path");
const assert=require("node:assert/strict");
const screens=require("./screens.json");
const stages=require("./screen_stages.json");

function expected(stage) {
  return new Set(Object.keys(screens).filter(id=>(stages[id]||"portal")===stage));
}
// fullPage撮影中に非同期描画でページの高さや対象の位置が変化した場合は、
// 不一致の2枚を成果物にせず、同じ画面の実描画が安定した時点で撮り直す。
async function capturePair(page,target,id,mode) {
  const geometry=()=>target.evaluate((element,labels)=>new Promise((resolve,reject)=>{
    // 引用移動のsmooth scrollも含め、実画面の位置が3フレーム連続で同じになるまで待つ。
    // 位置の変化を無視せず、継続するスクロールやレイアウト変化は期限内に失敗させる。
    let previous,last,stable=0,frames=0,done=false;
    const finish=(complete,value)=>{
      if(done)return;
      done=true;
      clearTimeout(timer);
      complete(value);
    };
    const failure=()=>finish(reject,Error("画面位置が安定しません: "+JSON.stringify({...labels,frames,last})));
    const timer=setTimeout(failure,2500);
    function sample(){
      if(done)return;
      const {x,y,width,height}=element.getBoundingClientRect();
      const root=document.documentElement,body=document.body;
      last={x:x+scrollX,y:y+scrollY,width,height,scrollX,scrollY,
        viewport:[innerWidth,innerHeight],document:[root.scrollWidth,root.scrollHeight,body.scrollWidth,body.scrollHeight]};
      const current=JSON.stringify(last);
      stable=current===previous?stable+1:1;
      previous=current;
      frames++;
      if(stable>=3)finish(resolve,last);
      else if(frames>=120)failure();
      else requestAnimationFrame(sample);
    }
    document.fonts.ready.then(()=>requestAnimationFrame(sample),error=>finish(reject,error));
  }),{id,mode});
  const dimensions=png=>[png.readUInt32BE(16),png.readUInt32BE(20)];
  const sameGeometry=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const sameLayout=({scrollX:ax,scrollY:ay,...a},{scrollX:bx,scrollY:by,...b})=>sameGeometry(a,b);
  async function restoreScroll(before,raw){
    // Chromiumのモバイル全画面撮影は、撮影後にビューポートを復元すると
    // スクロール位置をずらす場合がある。次の画像も同じ実座標で開始する。
    if(raw.scrollX===before.scrollX&&raw.scrollY===before.scrollY)return raw;
    await target.evaluate((_,position)=>window.scrollTo({
      left:position.scrollX,top:position.scrollY,behavior:"instant"
    }),before);
    return geometry();
  }
  const initial=await target.evaluate(el=>[el.style.getPropertyValue("outline"),el.style.getPropertyPriority("outline")]);
  const restore=()=>target.evaluate((el,[value,priority])=>el.style.setProperty("outline",value,priority),initial);
  let observation;
  for(let attempt=1;attempt<=3;attempt++){
    await target.waitFor({state:"visible"});
    const before=await geometry();
    const original=await page.screenshot({fullPage:true,animations:"disabled"});
    const rawMiddle=await geometry(),middle=await restoreScroll(before,rawMiddle);
    let marked,rawAfter,after;
    try{
      await target.evaluate(el=>el.style.setProperty("outline","3px solid #b42318"));
      marked=await page.screenshot({fullPage:true,animations:"disabled"});
      rawAfter=await geometry();
      after=await restoreScroll(before,rawAfter);
    } finally { await restore(); }
    const originalSize=dimensions(original),markedSize=dimensions(marked);
    observation={id,mode,attempt,before,rawMiddle,middle,rawAfter,after,originalSize,markedSize};
    if(sameLayout(before,rawMiddle)&&sameLayout(before,rawAfter)&&
        sameGeometry(before,middle)&&sameGeometry(middle,after)&&
        originalSize[0]===markedSize[0]&&originalSize[1]===markedSize[1]){
      assert.ok(!original.equals(marked),id+" "+mode+" 赤枠が画面に反映されません");
      return [original,marked];
    }
    console.log("guide capture layout changed",JSON.stringify(observation));
  }
  assert.fail("原画と赤枠の実画面が安定しません: "+JSON.stringify(observation));
}
function createCapture(stage,captured=new Set()) {
  fs.mkdirSync("build/evidence/screenshots",{recursive:true});
  const guideIds=JSON.parse(require("node:child_process").execFileSync(
    process.env.FUMITSUGI_BROWSER_PYTHON || (process.env.VIRTUAL_ENV ? path.join(process.env.VIRTUAL_ENV,"bin/python") : "python"),
    ["-c","import json; from packages.tools.ci.guide_images import IDS; print(json.dumps(IDS))"],{encoding:"utf8"}));
  const guideDir="build/evidence/screenshots/guide-images";
  fs.mkdirSync(guideDir,{recursive:true});
    async function captureOn(page,id,target) {
      assert.ok(Object.hasOwn(screens, id) && !captured.has(id) && (stages[id]||"portal")===stage, id);
      const collisions = await page.locator("article button:visible").evaluateAll(buttons => {
        // Full-page captures include offscreen content, but no pixel outside an
        // overflow-clipped ancestor is painted. Compare the rendered portions:
        // a scrolled-away conversation button is not on top of the sticky TOC.
        const painted = element => {
          const area=element.getBoundingClientRect();
          let {left,right,top,bottom}=area;
          for(let parent=element.parentElement;parent&&parent!==document.documentElement&&parent!==document.body;parent=parent.parentElement){
            const style=getComputedStyle(parent),rect=parent.getBoundingClientRect();
            if(style.overflowX!=="visible"){
              left=Math.max(left,rect.left+parent.clientLeft);
              right=Math.min(right,rect.left+parent.clientLeft+parent.clientWidth);
            }
            if(style.overflowY!=="visible"){
              top=Math.max(top,rect.top+parent.clientTop);
              bottom=Math.min(bottom,rect.top+parent.clientTop+parent.clientHeight);
            }
          }
          return {left,right,top,bottom};
        };
        const boxes=buttons.map(button=>[button.textContent,painted(button)])
          .filter(([,box])=>box.right>box.left&&box.bottom>box.top);
        return boxes.flatMap(([a,x], i) => boxes.slice(i+1).filter(([,y]) =>
          Math.min(x.right,y.right) > Math.max(x.left,y.left) && Math.min(x.bottom,y.bottom) > Math.max(x.top,y.top)
        ).map(([b]) => [a,b]));
      });
      assert.deepEqual(collisions, [], id);
      const visible = await page.locator("body").innerText();
      const values = await page.locator("input:visible,textarea:visible").evaluateAll(fields => fields.map(f => f.value));
      assert.doesNotMatch([visible, ...values].join(" "), /(?:browser|reader|review|login)-fixture|[\w.+-]+@[\w.-]+\.[a-z]{2,}|Bearer\s+\S+/i);
      if (guideIds.includes(id)) {
        await target.waitFor({state:"visible"});
        const previous = await page.locator("html").getAttribute("data-mode");
        for (const mode of ["light","dark"]) {
          await page.locator("html").evaluate((root,value) => root.setAttribute("data-mode",value),mode);
          const issues = await page.locator("article button:visible,article input:visible,article textarea:visible,article select:visible").evaluateAll(nodes => {
            const luminance = color => {
              const rgb = color.match(/[0-9.]+/g).slice(0,3).map(v=>Number(v)/255).map(v=>v<=0.04045?v/12.92:((v+0.055)/1.055)**2.4);
              return 0.2126*rgb[0]+0.7152*rgb[1]+0.0722*rgb[2];
            };
            const errors=[];
            for (const element of nodes) {
              if(element.required && element.labels?.length && !element.labels[0].querySelector(".required")) errors.push([element.id,"必須表示"]);
              if(element.tagName!=="BUTTON" || element.disabled)continue;
              if(!element.textContent.trim() && !element.getAttribute("aria-label")) errors.push([element.id,"読上げ名"]);
              const fg=luminance(getComputedStyle(element).color);
              let parent=element;
              while(parent.parentElement && getComputedStyle(parent).backgroundColor==="rgba(0, 0, 0, 0)")parent=parent.parentElement;
              const bg=luminance(getComputedStyle(parent).backgroundColor);
              if((Math.max(fg,bg)+0.05)/(Math.min(fg,bg)+0.05)<4.5)errors.push([element.id,"コントラスト"]);
            }
            return errors;
          });
          assert.deepEqual(issues,[],id+" "+mode);
          const prefix = path.join(guideDir,id+"-"+mode);
          const [original,marked]=await capturePair(page,target,id,mode);
          fs.writeFileSync(prefix+"-original.png",original);
          fs.writeFileSync(prefix+"-marked.png",marked);
        }
        await page.locator("html").evaluate((root,value) => value===null?root.removeAttribute("data-mode"):root.setAttribute("data-mode",value),previous);
      }
      if (target) await target.evaluate(element => element.style.outline = "3px solid #b42318");
      await page.screenshot({path: `build/evidence/screenshots/${id}.png`, fullPage: true});
      if (target) await target.evaluate(element => element.style.removeProperty("outline"));
      captured.add(id);
    }

  return {captureOn,captured,complete:()=>assert.deepEqual(captured,expected(stage))};
}
module.exports={createCapture,expected,capturePair};
