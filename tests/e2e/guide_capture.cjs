const fs=require("node:fs");
const path=require("node:path");
const assert=require("node:assert/strict");
const screens=require("./screens.json");
const stages=require("./screen_stages.json");

function expected(stage) {
  return new Set(Object.keys(screens).filter(id=>(stages[id]||"portal")===stage));
}
async function anchorPixels(page,original,marked,box,id,offset=0) {
  const result=await page.evaluate(async ({original,marked,box,offset})=>{
    const bitmap=async encoded=>createImageBitmap(new Blob([Uint8Array.from(atob(encoded),char=>char.charCodeAt(0))],
      {type:"image/png"}));
    const before=await bitmap(original);
    let after;
    try{
      after=await bitmap(marked);
      if(before.width!==after.width||before.height!==after.height)return {red:0,reason:"dimensions"};
      const scale=devicePixelRatio,margin=(Math.abs(offset)+5)*scale;
      const x=box.x*scale,y=box.y*scale,rightEdge=(box.x+box.width)*scale,bottomEdge=(box.y+box.height)*scale;
      const left=Math.max(0,Math.floor(x-margin)),top=Math.max(0,Math.floor(y-margin));
      const right=Math.min(after.width,Math.ceil(rightEdge+margin)),bottom=Math.min(after.height,Math.ceil(bottomEdge+margin));
      const width=right-left,height=bottom-top;
      if(width<=0||height<=0)return {red:0,reason:"bounds"};
      const canvas=document.createElement("canvas");canvas.width=width;canvas.height=height;
      const context=canvas.getContext("2d",{willReadFrequently:true});
      const sample=image=>{
        context.clearRect(0,0,width,height);
        context.drawImage(image,left,top,width,height,0,0,width,height);
        return context.getImageData(0,0,width,height).data;
      };
      const a=sample(before),b=sample(after);
      const red=(bytes,i)=>bytes[i]===180&&bytes[i+1]===35&&bytes[i+2]===24&&bytes[i+3]===255;
      let changed=0;
      for(let row=0;row<height;row++)for(let col=0;col<width;col++){
        const px=left+col+0.5,py=top+row+0.5;
        // 操作対象の外周だけを照合し、本文内や遠い場所の色変化を赤枠に数えない。
        if(Math.min(Math.abs(px-x),Math.abs(px-rightEdge),Math.abs(py-y),Math.abs(py-bottomEdge))>margin)continue;
        const i=(row*width+col)*4;
        if(red(b,i)&&!red(a,i))changed++;
      }
      return {red:changed,left,top,width,height};
    }finally{before.close();after?.close();}
  },{original:original.toString("base64"),marked:marked.toString("base64"),box,offset});
  console.log("Guide anchored red pixels",id,JSON.stringify(result));
  return result;
}
async function verifyAnchorPixels(page,original,marked,box,id,offset=0) {
  const result=await anchorPixels(page,original,marked,box,id,offset);
  assert.ok(result.red>0,id+" 対象の位置に新しい赤枠画素がありません: "+JSON.stringify(result));
}
// 無効なネイティブフォーム部品のUA opacityはoutlineにも掛かる。
// 部品の読み取り専用外観を変更せず、実矩形の外周にだけ透過した注釈を描く。
function needsOpaqueAnnotation(element){
  const opacity=Number(getComputedStyle(element).opacity);
  return element.matches(":disabled")&&opacity>0&&opacity<1;
}
async function reachableAnchor(anchor){
  return await anchor.evaluate(el=>{
    const rect=el.getBoundingClientRect(),hit=document.elementFromPoint(rect.left+rect.width/2,rect.top+rect.height/2);
    return el.isConnected&&rect.width>0&&rect.height>0&&rect.left>=0&&rect.top>=0&&
      rect.right<=innerWidth&&rect.bottom<=innerHeight&&!!hit&&(el===hit||el.contains(hit));
  });
}
async function markAnchor(anchor,opaque){
  return anchor.evaluate((el,opaque)=>{
    if(!el.isConnected)return null;
    let node=el;
    if(opaque){
      const rect=el.getBoundingClientRect(),style=getComputedStyle(el);
      node=document.createElement("div");
      node.setAttribute("aria-hidden","true");
      Object.assign(node.style,{position:"absolute",left:(rect.left+scrollX)+"px",top:(rect.top+scrollY)+"px",
        width:rect.width+"px",height:rect.height+"px",boxSizing:"border-box",margin:"0",padding:"0",border:"0",
        borderRadius:style.borderRadius,outlineOffset:style.outlineOffset,background:"transparent",
        opacity:"1",pointerEvents:"none",zIndex:"2147483647"});
      document.body.appendChild(node);
      el[Symbol.for("fumitsugi-guide-annotation")]=node;
    }
    node.style.setProperty("outline","3px solid #b42318");
    const style=getComputedStyle(node);
    return {color:style.outlineColor,width:style.outlineWidth,line:style.outlineStyle,offset:parseFloat(style.outlineOffset)};
  },opaque);
}
async function annotationBound(anchor){
  return await anchor.evaluate(el=>{
    const marker=el[Symbol.for("fumitsugi-guide-annotation")];
    if(!el.isConnected||!marker?.isConnected)return false;
    const a=el.getBoundingClientRect(),b=marker.getBoundingClientRect(),style=getComputedStyle(marker);
    return ["x","y","width","height"].every(key=>a[key]===b[key])&&style.opacity==="1"&&
      style.backgroundColor==="rgba(0, 0, 0, 0)"&&style.pointerEvents==="none";
  });
}
async function restoreAnchor(anchor,initial){
  await anchor.evaluate((el,initial)=>{
    if(initial.opaque){
      const key=Symbol.for("fumitsugi-guide-annotation");
      el[key]?.remove();delete el[key];
    }else el.style.setProperty("outline",initial.value,initial.priority);
  },initial);
}
// fullPage撮影中に非同期描画でページの高さや対象の位置が変化した場合は、
// 不一致の2枚を成果物にせず、同じ画面の実描画が安定した時点で撮り直す。
async function capturePair(page,target,id,mode) {
  const geometry=anchor=>target.evaluate((element,{anchor,...labels})=>new Promise((resolve,reject)=>{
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
      last={target:element===anchor&&element.isConnected,x:x+scrollX,y:y+scrollY,width,height,scrollX,scrollY,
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
  }),{id,mode,anchor});
  const dimensions=png=>[png.readUInt32BE(16),png.readUInt32BE(20)];
  const sameGeometry=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const sameLayout=({scrollX:ax,scrollY:ay,...a},{scrollX:bx,scrollY:by,...b})=>sameGeometry(a,b);
  async function restoreScroll(before,raw,anchor){
    // Chromiumのモバイル全画面撮影は、撮影後にビューポートを復元すると
    // スクロール位置をずらす場合がある。次の画像も同じ実座標で開始する。
    if(raw.scrollX===before.scrollX&&raw.scrollY===before.scrollY)return raw;
    await target.evaluate((_,position)=>window.scrollTo({
      left:position.scrollX,top:position.scrollY,behavior:"instant"
    }),before);
    return geometry(anchor);
  }
  let observation;
  for(let attempt=1;attempt<=3;attempt++){
    await target.waitFor({state:"visible"});
    // 同じ位置に別DOMが描画されても同一対象として採用しない。変更・復元も実際に捕捉したノードだけに行う。
    const anchor=await target.elementHandle();
    const initial=await anchor.evaluate(el=>({value:el.style.getPropertyValue("outline"),
      priority:el.style.getPropertyPriority("outline")}));
    initial.opaque=await anchor.evaluate(needsOpaqueAnnotation);
    try{
      if(initial.opaque){
        // 実際に対象を見られる位置への移動だけ。元のdisabled/opacityや周囲のレイアウトには触れない。
        if(!await reachableAnchor(anchor)){
          await anchor.evaluate(el=>el.scrollIntoView({block:"center",inline:"nearest",behavior:"instant"}));
          await geometry(anchor);
        }
        assert.ok(await reachableAnchor(anchor),id+" "+mode+" 注釈対象が画面内で見えません");
      }
      const before=await geometry(anchor);
      const original=await page.screenshot({fullPage:true,animations:"disabled"});
      const rawMiddle=await geometry(anchor),middle=await restoreScroll(before,rawMiddle,anchor);
      if(!before.target||!middle.target){
        observation={id,mode,attempt,before,rawMiddle,middle,reason:"target replaced before marking"};
        console.log("guide capture target replaced",JSON.stringify(observation));
        continue;
      }
      const offset=await markAnchor(anchor,initial.opaque);
      if(!offset){
        observation={id,mode,attempt,before,rawMiddle,middle,reason:"target detached"};
        console.log("guide capture target detached",JSON.stringify(observation));
        continue;
      }
      assert.deepEqual([offset.color,offset.width,offset.line],["rgb(180, 35, 24)","3px","solid"],id+" "+mode+" 赤枠の描画設定");
      assert.ok(Number.isFinite(offset.offset),id+" "+mode+" 赤枠位置");
      // スタイルを変えた直後でなく、対象の実描画が複数フレーム安定してから撮影する。
      const ready=await geometry(anchor);
      if(initial.opaque)assert.ok(await annotationBound(anchor),id+" "+mode+" 注釈の実位置が対象と一致しません");
      const marked=await page.screenshot({fullPage:true,animations:"disabled"});
      const rawAfter=await geometry(anchor),after=await restoreScroll(before,rawAfter,anchor);
      const decoration=initial.opaque?await annotationBound(anchor):true;
      const originalSize=dimensions(original),markedSize=dimensions(marked);
      observation={id,mode,attempt,before,rawMiddle,middle,ready,rawAfter,after,originalSize,markedSize};
      if(decoration&&sameLayout(before,rawMiddle)&&sameLayout(before,rawAfter)&&
          sameGeometry(before,middle)&&sameGeometry(middle,ready)&&sameGeometry(ready,after)&&
          originalSize[0]===markedSize[0]&&originalSize[1]===markedSize[1]){
        const pixels=await anchorPixels(page,original,marked,before,id+" "+mode,offset.offset);
        if(!original.equals(marked)&&pixels.red>0)return [original,marked];
        // 同じ位置でも描画再生成やpaint遅延はあり得る。不成立の原画・赤枠は両方破棄して残りの撮影枠で再実行する。
        observation={...observation,pixels,reason:"対象の位置に新しい赤枠画素がありません"};
        console.log("guide capture anchor pixels missing",JSON.stringify(observation));
      }else{
        console.log("guide capture layout/target changed",JSON.stringify(observation));
      }
    }finally{
      try{await restoreAnchor(anchor,initial);}
      finally{await anchor.dispose();}
    }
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
    async function centeredTarget(target,id,move) {
      const state=await target.evaluate(async (element,center)=>{
        if(center)element.scrollIntoView({block:"center",inline:"nearest",behavior:"instant"});
        await new Promise(requestAnimationFrame);await new Promise(requestAnimationFrame);
        const rect=element.getBoundingClientRect(),x=rect.left+rect.width/2,y=rect.top+rect.height/2;
        const hit=document.elementFromPoint(x,y);
        return {hit:!!(hit&&(element===hit||element.contains(hit))),
          x:rect.left+scrollX,y:rect.top+scrollY,width:rect.width,height:rect.height,scroll:scrollY,
          viewportY:rect.top,cover:hit?.className||hit?.tagName||""};
      },move);
      assert.ok(state.hit,id+" 実際の対象が他要素で隠れている: "+JSON.stringify(state));
      return state;
    }
    async function stableAnchorPair(page,target,prefix,id,mode) {
      const options={fullPage:true,animations:"disabled"};
      const dimensions=png=>[png.readUInt32BE(16),png.readUInt32BE(20)];
      // Chromiumのモバイル全画面撮影は最初のcaptureの後にvisual viewportが再整列する。
      // 原画を切り抜かず、実際の同一サイズ・同一位置の撮影ペアが得られるまでだけ待つ。
      await centeredTarget(target,id,true);
      await page.screenshot(options);
      for(let attempt=1;attempt<=3;attempt++){
        const box=await centeredTarget(target,id,true);
        console.log("Guide anchored target",id,mode,JSON.stringify(box));
        const original=await page.screenshot(options);
        await centeredTarget(target,id,false);
        await target.evaluate(element=>element.style.outline="3px solid #b42318");
        let marked,offset;
        try{
          await centeredTarget(target,id,false);
          offset=await target.evaluate(element=>{
            const style=getComputedStyle(element);
            return {color:style.outlineColor,width:style.outlineWidth,line:style.outlineStyle,offset:parseFloat(style.outlineOffset)};
          });
          assert.deepEqual([offset.color,offset.width,offset.line],["rgb(180, 35, 24)","3px","solid"],id+" "+mode+" 赤枠の描画設定");
          assert.ok(Number.isFinite(offset.offset),id+" "+mode+" 赤枠位置");
          marked=await page.screenshot(options);
        }finally{await target.evaluate(element=>element.style.removeProperty("outline"));}
        const a=dimensions(original),b=dimensions(marked);
        if(a[0]!==b[0]||a[1]!==b[1]){
          console.log("Guide unstable full-page dimensions",id,mode,attempt,a,b);
          const diagnostic="build/guide-diagnostics/"+id+"-"+mode+"-"+attempt;
          fs.mkdirSync("build/guide-diagnostics",{recursive:true});
          fs.writeFileSync(diagnostic+"-original.png",original,{flag:"wx"});
          fs.writeFileSync(diagnostic+"-marked.png",marked,{flag:"wx"});
          continue;
        }
        assert.ok(!original.equals(marked),id+" 赤枠が画面に反映されません");
        await verifyAnchorPixels(page,original,marked,box,id+" "+mode,offset.offset);
        fs.writeFileSync(prefix+"-original.png",original,{flag:"wx"});
        fs.writeFileSync(prefix+"-marked.png",marked,{flag:"wx"});
        return;
      }
      throw new Error(id+" "+mode+" 原画と赤枠の全画面寸法が安定しません");
    }
    async function captureOn(page,id,target,{centerTarget=false}={}) {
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
        // 対象位置を厳密照合する案内では実製品の表示切替を使い、ラベルとテーマを揃える。
        const modeSelect=centerTarget?page.getByRole("combobox",{name:"表示モード",exact:true}):null;
        if(modeSelect){
          assert.ok(["system","light","dark"].includes(previous),id+" 元の表示モード");
          assert.equal(await modeSelect.inputValue(),previous,id);
        }
        for (const mode of ["light","dark"]) {
          if(modeSelect){
            await modeSelect.selectOption(mode);
            assert.equal(await page.locator("html").getAttribute("data-mode"),mode,id);
            assert.equal(await modeSelect.inputValue(),mode,id);
          }else await page.locator("html").evaluate((root,value) => root.setAttribute("data-mode",value),mode);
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
          if(centerTarget&&!await target.evaluate(needsOpaqueAnnotation))await stableAnchorPair(page,target,prefix,id,mode);
          else{
            if(centerTarget)await centeredTarget(target,id,true);
            const [original,marked]=await capturePair(page,target,id,mode);
            fs.writeFileSync(prefix+"-original.png",original,{flag:"wx"});
            fs.writeFileSync(prefix+"-marked.png",marked,{flag:"wx"});
          }
          await require("./guide_scene.cjs").record(page,target,id,mode,prefix);
        }
        if(modeSelect){
          await modeSelect.selectOption(previous);
          assert.equal(await page.locator("html").getAttribute("data-mode"),previous,id);
          assert.equal(await modeSelect.inputValue(),previous,id);
        }else await page.locator("html").evaluate((root,value) => value===null?root.removeAttribute("data-mode"):root.setAttribute("data-mode",value),previous);
      }
      if(centerTarget)await centeredTarget(target,id,true);
      const filename=`build/evidence/screenshots/${id}.png`;
      if(target&&await target.evaluate(needsOpaqueAnnotation)){
        const [,marked]=await capturePair(page,target,id,"screen");
        fs.writeFileSync(filename,marked);
      }else{
        if(target)await target.evaluate(element=>element.style.outline="3px solid #b42318");
        await page.screenshot({path:filename,fullPage:true});
        if(target)await target.evaluate(element=>element.style.removeProperty("outline"));
      }
      captured.add(id);
    }

  return {captureOn,captured,complete:()=>assert.deepEqual(captured,expected(stage))};
}
module.exports={createCapture,expected,capturePair,verifyAnchorPixels};
