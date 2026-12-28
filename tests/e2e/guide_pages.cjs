const assert=require("node:assert/strict");
const fs=require("node:fs");
const {createHash}=require("node:crypto");
const {components}=require("./guide_scene.cjs");

function inspect({mode,sha,original,marked}){
  const main=document.querySelector("main");
  const anchors=Array.from(document.querySelectorAll(".active"));
  const passive=Array.from(document.querySelectorAll("*")).every(el=>{
    const names={
      HTML:["lang"],HEAD:[],META:["name","content","charset","http-equiv"],TITLE:[],STYLE:[],BODY:[],
      MAIN:["id","inert","data-mode","data-sha","data-source","data-marked"],DIV:["class","style"]
    }[el.tagName];
    return names&&el.getAttributeNames().every(key=>names.includes(key));
  });
  if(!passive||document.querySelectorAll("[id]").length!==1||anchors.length!==1||
     !main?.inert||main.id!=="preview"||!main.querySelector("div:not(.active)")||
     main.dataset.mode!==mode||main.dataset.sha!==sha||main.dataset.source!==original||main.dataset.marked!==marked||
     document.querySelector('meta[http-equiv="Content-Security-Policy"]')?.content!==
     "default-src 'none'; base-uri 'none'; form-action 'none'; style-src 'unsafe-inline'"||
     /url\s*\(|@import|[\\]/i.test(document.querySelector("style")?.textContent+main.outerHTML))return false;
  const target=anchors[0],rect=target.getBoundingClientRect(),box=main.getBoundingClientRect();
  const style=getComputedStyle(target),border=getComputedStyle(main,"::after");
  target.focus();
  return style.outline==="rgb(180, 35, 24) solid 3px"&&style.pointerEvents==="none"&&
    border.borderColor==="rgb(180, 35, 24)"&&getComputedStyle(main).colorScheme===mode&&
    target.checkVisibility({opacityProperty:true,visibilityProperty:true})&&
    rect.width>0&&rect.height>0&&rect.left>=box.left&&rect.top>=box.top&&rect.right<=box.right&&rect.bottom<=box.bottom&&
    document.activeElement===document.body;
}

async function previewPosition(page,content,stem){
  const source="data:text/html;base64,"+Buffer.from(content).toString("base64")+"#preview";
  const widths=[256,1216];
  await page.setContent(widths.map(width=>
    `<iframe width="${width}" height="256" sandbox inert tabindex="-1" src="${source}"></iframe>`
  ).join(""));
  const frames=page.mainFrame().childFrames();
  assert.equal(frames.length,widths.length);
  for(const [index,frame] of frames.entries()){
    const ok=await frame.evaluate(width=>{
      const rect=document.querySelector(".active").getBoundingClientRect();
      return innerWidth===width&&document.querySelector("main").matches(":target")&&
        rect.width>0&&rect.height>0&&rect.left>=0&&rect.right<=innerWidth&&rect.top>=0&&rect.bottom<=innerHeight&&
        Math.abs(rect.left+rect.right-innerWidth)<1&&Math.abs(rect.top+rect.bottom-innerHeight)<1;
    },widths[index]);
    assert.ok(ok,stem+" 赤枠をプレビューの中央に収める "+widths[index]);
  }
}

async function verify(browser,ids,dir){
  const context=await browser.newContext({serviceWorkers:"block",offline:true});
  const denied=[];
  await context.route("**/*",async route=>{denied.push(route.request().resourceType());await route.abort();});
  const page=await context.newPage(),previews=await context.newPage();
  try{
    const vocabulary=JSON.parse(fs.readFileSync("packages/frontend/dist/guide-vocabulary.json"));
    await page.setContent('<html data-mode="light"><body><button id="item" onclick="void 0" data-value="sensitive">検索</button><input type="password" value="sensitive"><details><summary>検索</summary><button>公開</button></details><div contenteditable><strong>検索</strong></div></body></html>');
    const item=page.locator("#item");
    const config={mode:"light",width:1280,height:720,...vocabulary};
    const rows=await item.evaluate(components,config);
    assert.ok(rows.flat().every(Number.isInteger));
    assert.equal(rows.filter(row=>row[0]).length,1);
    assert.equal(rows.filter(row=>row[1]===1).length,3,"閉じた手順の部品を含めない");
    await page.locator("summary").click();
    assert.equal((await item.evaluate(components,config)).filter(row=>row[1]===1).length,4);
    assert.ok(!JSON.stringify(rows).includes("sensitive"));
    const editable=await page.locator("strong").evaluate(components,config);
    assert.equal(editable.filter(row=>row[0]).length,1);
    assert.equal(editable.at(-1)[12],0,"入力中の語は定型文と一致しても隠す");
    await item.evaluate(el=>el.hidden=true);
    await assert.rejects(()=>item.evaluate(components,config),/操作例の対象/);
    let count=0;
    for(const id of ids)for(const mode of ["light","dark"]){
      const stem=id+"-"+mode;
      const content=fs.readFileSync("packages/frontend/dist/guide-pages/"+stem+".html","utf8");
      const hash=kind=>createHash("sha256").update(fs.readFileSync(dir+"/"+stem+"-"+kind+".png")).digest("hex");
      const match={sha:process.env.VERIFIED_COMMIT,mode,original:hash("original"),marked:hash("marked")};
      await page.setContent(content);
      assert.ok(await page.evaluate(inspect,match),stem+" 実画面の操作例・明暗・閲覧制限");
      assert.equal(await page.locator("main > div").count()>1,true);
      if(count<2){
        await page.keyboard.press("Tab");
        await page.keyboard.type("変更");
        await page.mouse.click(64,64);
        assert.ok(await page.evaluate(inspect,match));
        assert.equal(await page.evaluate(inspect,{...match,sha:"old"}),false);
        assert.equal(await page.evaluate(inspect,{...match,mode:mode==="light"?"dark":"light"}),false);
        for(const attack of ["onclick","src","style"]){
          await page.locator("main").evaluate((el,name)=>el.setAttribute(name,"url(https://example.invalid/)"),attack);
          assert.equal(await page.evaluate(inspect,match),false);
          await page.locator("main").evaluate((el,name)=>el.removeAttribute(name),attack);
        }
      }
      await previewPosition(previews,content,stem);
      count++;
    }
    assert.deepEqual(denied,[],"操作例からの通信は禁止");
    assert.equal(count,ids.length*2);
    console.log("閲覧専用の操作例を全件照合",count);
  }finally{await context.close();}
}
module.exports={verify,inspect};
