const fs=require("node:fs");
const path=require("node:path");
const assert=require("node:assert/strict");
const {createHash}=require("node:crypto");
const root=path.resolve(__dirname,"../..");
const digest=bytes=>createHash("sha256").update(bytes).digest("hex");

function components(target,{mode,width,height,colors,labels}) {
  if(!target.isConnected||document.documentElement.dataset.mode!==mode||
     !target.checkVisibility({opacityProperty:true,visibilityProperty:true}))throw Error("操作例の対象・テーマが不正です");
  const rgb=raw=>{
    const hex=raw.length===4?raw.slice(1).split("").map(x=>x+x).join(""):raw.slice(1);
    return "rgb("+hex.match(/../g).map(x=>parseInt(x,16)).join(", ")+")";
  };
  const palette=colors.map(row=>rgb(row[mode==="light"?1:2]));
  const color=value=>palette.indexOf(value)+1;
  const dictionary=new Map(labels.map((text,i)=>[text,i]));
  const scale=devicePixelRatio,rows=[];
  const box=(rect,clip)=>{
    const x=Math.max(clip[0],Math.round((rect.left+scrollX)*scale));
    const y=Math.max(clip[1],Math.round((rect.top+scrollY)*scale));
    const w=Math.min(clip[2],Math.round((rect.right+scrollX)*scale))-x;
    const h=Math.min(clip[3],Math.round((rect.bottom+scrollY)*scale))-y;
    return w>0&&h>0?[x,y,w,h]:null;
  };
  function walk(node,clip) {
    const style=getComputedStyle(node);
    if(style.display==="none"||style.visibility!=="visible"||Number(style.opacity)===0||
      node.matches("script,style,template,noscript,option,svg"))return;
    const rect=node.getBoundingClientRect();
    const bounds=box(rect,clip);
    const control=node.matches("input,button,textarea,select,a,summary,[role=button]");
    const fill=color(style.backgroundColor);
    const line=parseFloat(style.borderTopWidth)>0?color(style.borderTopColor):0;
    const ink=color(style.color);
    const font=Math.min(128,Math.max(1,Math.round(parseFloat(style.fontSize)*scale)));
    const bold=Number(style.fontWeight)>=600?1:0;
    const radius=Math.min(128,Math.max(0,Math.round(parseFloat(style.borderRadius)||0)));
    if(bounds&&(node===target||control||fill||line)){
      rows.push([node===target?1:0,control?1:0,...bounds,fill,line,radius,ink,font,bold,0]);
    }
    if(node.matches("input,textarea,select"))return;
    const inner=[...clip];
    if(style.overflowX!=="visible"&&bounds){inner[0]=bounds[0];inner[2]=bounds[0]+bounds[2];}
    if(style.overflowY!=="visible"&&bounds){inner[1]=bounds[1];inner[3]=bounds[1]+bounds[3];}
    for(const child of node.childNodes){
      if(node.matches("details:not([open])")&&child!==node.querySelector(":scope > summary"))continue;
      if(child.nodeType===Node.ELEMENT_NODE)walk(child,inner);
      if(child.nodeType!==Node.TEXT_NODE||!child.data.trim())continue;
      const range=document.createRange();
      range.selectNodeContents(child);
      const rects=Array.from(range.getClientRects());
      const fixed=node.matches("button,a,label,summary,h1,h2,h3,h4,h5,h6,legend,th,strong,small,[role=button]")||
        node.closest("button,a,label,summary,h1,h2,h3,h4,h5,h6,legend,th,[role=button]");
      const label=fixed&&!node.closest("[contenteditable]")&&rects.length===1?dictionary.get(child.data.trim())||0:0;
      for(const rect of rects){
        const area=box(rect,inner);
        if(area)rows.push([0,2,...area,0,0,0,ink,font,bold,label]);
      }
    }
  }
  walk(document.body,[0,0,width,height]);
  return rows;
}

async function record(page,target,id,mode,prefix){
  assert.ok(["127.0.0.1","localhost"].includes(new URL(page.url()).hostname),"合成画面だけを撮影します");
  assert.equal(await target.count(),1,id+" 操作対象が重複しています");
  const [original,marked]=["original","marked"].map(kind=>fs.readFileSync(prefix+"-"+kind+".png"));
  const width=original.readUInt32BE(16),height=original.readUInt32BE(20);
  const vocabulary=JSON.parse(fs.readFileSync(path.join(root,"packages/frontend/dist/guide-vocabulary.json")));
  const rows=await target.evaluate(components,{mode,width,height,...vocabulary});
  assert.equal(rows.filter(row=>row[0]===1).length,1,id+" 操作対象が見えません");
  assert.ok(rows.some(row=>!row[0]&&row[1]>0),id+" 周辺部品がありません");
  const scene={id,mode,width,height,rows,sha:process.env.VERIFIED_COMMIT,run:process.env.GITHUB_RUN_ID,attempt:Number(process.env.GITHUB_RUN_ATTEMPT),
    original:digest(original),marked:digest(marked)};
  const dir=path.join(root,"build/guide-scenes");
  fs.mkdirSync(dir,{recursive:true});
  fs.writeFileSync(path.join(dir,id+"-"+mode+".json"),JSON.stringify(scene),{flag:"wx"});
}
module.exports={components,record};
