const fs=require("node:fs");
const assert=require("node:assert/strict");
const pngSignature=Buffer.from([137,80,78,71,13,10,26,10]);
const crcTable=Array.from({length:256},(_,n)=>{
  for(let i=0;i<8;i++) n=n&1 ? (0xedb88320^(n>>>1)) : n>>>1;
  return n>>>0;
});
function pngInfo(data,id){
  assert.ok(data.subarray(0,8).equals(pngSignature),id+" PNG署名");
  let position=8,width=0,height=0,header=false,pixels=false,end=false;
  while(position+12<=data.length){
    const size=data.readUInt32BE(position),next=position+12+size;
    assert.ok(next<=data.length,id+" PNGチャンク境界");
    const kind=data.toString("ascii",position+4,position+8);
    let crc=0xffffffff;
    for(let i=position+4;i<next-4;i++) crc=crcTable[(crc^data[i])&255]^(crc>>>8);
    assert.equal((crc^0xffffffff)>>>0,data.readUInt32BE(next-4),id+" PNG CRC "+kind);
    if(!header){
      assert.equal(kind,"IHDR",id);assert.equal(size,13,id);
      width=data.readUInt32BE(position+8);height=data.readUInt32BE(position+12);
      assert.ok(width>0&&height>0,id+" PNG寸法");header=true;
    }else assert.notEqual(kind,"IHDR",id);
    if(kind==="IDAT"&&size>0) pixels=true;
    if(kind==="IEND"){
      assert.equal(size,0,id);assert.equal(next,data.length,id);
      end=true;break;
    }
    position=next;
  }
  assert.ok(header&&pixels&&end,id+" PNG画像データ欠落");
  return {width,height};
}
async function expectedGuideImage(page,guideDir,pathname){
  const id=pathname.split("/").at(-1);
  const bytes=fs.readFileSync(guideDir+"/"+id);
  const dimensions=pngInfo(bytes,id);
  const url=new URL(pathname,page.url()).href;
  const response=await page.request.get(url,{timeout:15000,maxRedirects:0});
  try{
    assert.equal(response.status(),200,id+" 配布HTTP状態");
    assert.equal(response.headers()["content-type"]?.split(";")[0],"image/png",id+" 配布媒体");
    assert.ok((await response.body()).equals(bytes),id+" 配布PNGのバイト不一致");
  }finally{await response.dispose();}
  return {url,...dimensions};
}
async function displayedGuideImage(locator,expected,id,timeout=15000){
  // Lazy画像を書き換えると現在のリクエストを中断し得るため、src/loadingは変更しない。
  // 画面の実ノードを毎回解決し、実際の読み込みとデコード後の同じノード・寸法を確認する。
  const deadline=Date.now()+timeout;
  let last,decodeErrors=0;
  while(Date.now()<deadline){
    const remaining=Math.max(1,deadline-Date.now());
    try{
      last=await locator.evaluate(async(img,{url,width,height,wait})=>{
        img.scrollIntoView({block:"center",inline:"nearest"});
        const state=()=>{
          const area=img.getBoundingClientRect();
          const resource=performance.getEntriesByName(url).slice(-1)[0];
          return {
            attached:img.isConnected,src:img.getAttribute("src"),currentSrc:img.currentSrc,
            complete:img.complete,width:img.naturalWidth,height:img.naturalHeight,
            loading:img.loading,visible:area.width>0&&area.height>0&&getComputedStyle(img).visibility==="visible",
            resource:resource?{status:resource.responseStatus,transfer:resource.transferSize,body:resource.encodedBodySize}:null
          };
        };
        const ready=s=>s.attached&&s.src!==null&&new URL(s.src,document.baseURI).href===url&&
          s.currentSrc===url&&s.complete&&s.width===width&&s.height===height&&s.visible;
        const before=state();
        if(!ready(before))return {ready:false,before};
        let timer;
        try{
          await Promise.race([img.decode(),new Promise((_,reject)=>{
            timer=setTimeout(()=>reject(new Error("デコード待機期限")),wait);
          })]);
          const after=state();
          return {ready:ready(after),before,after};
        }catch(error){return {ready:false,before,after:state(),decodeError:error.name+": "+error.message};}
        finally{clearTimeout(timer);}
      },{...expected,wait:Math.min(1000,remaining)},{timeout:remaining});
    }catch(error){
      last={ready:false,locatorError:error.message};
    }
    if(last.ready)return;
    if(last.decodeError)decodeErrors++;
    if(Date.now()<deadline)await new Promise(resolve=>setTimeout(resolve,Math.min(50,deadline-Date.now())));
  }
  throw new Error("案内の実画像が読み込めません: "+id+" "+JSON.stringify({expected,decodeErrors,last}));
}
// 分離された案内runnerのDBにはportalの操作fixtureがない。実APIで同じ役割の所属だけを作り、
// 画面の許可判定を変更せず、読者・監査担当への余分な権限を与えない。
async function seedGuideRoles(portal,request=fetch){
  const origin=new URL(portal);
  assert.equal(origin.protocol,"http:");
  assert.equal(origin.hostname,"127.0.0.1");
  assert.ok(origin.port && origin.pathname==="/" && !origin.username && !origin.password && !origin.search && !origin.hash);
  const actors=[
    ["browser-fixture","browser-user",true,true,true],
    ["editor-fixture","writer",false,false,true],
    ["review-fixture","reviewer",false,true,true],
    ["reader-fixture","reader",false,false,false],
    ["reader-fixture-auditor","usage-auditor",true,false,false]
  ];
  const call=async(token,method,path,status,body)=>{
    const response=await request(new URL(path,origin),{method,redirect:"error",
      headers:{"Authorization":"Bearer "+token,"Content-Type":"application/json","X-Test-Screen":"fixture"},
      ...(body===undefined?{}:{body:JSON.stringify(body)})});
    assert.equal(response.status,status,method+" "+path);
    return response.json();
  };
  for(const [token,subject,auditor,admin] of actors){
    const identity=await call(token,"GET","/api/me",200);
    assert.deepEqual([identity.subject,identity.auditor,identity.admin],[subject,auditor,admin]);
  }
  const admin=actors[0][0];
  assert.deepEqual(await call(admin,"GET","/api/groups",200),[],"案内の合成DBは新規でなければならない");
  const settings={kind:"プロジェクト",name:"案内検証用",leaders:["browser-user","reviewer"],members:["writer"]};
  const created=await call(admin,"POST","/api/groups",201,settings);
  assert.match(created.id,/^[0-9a-f]{32}$/);
  assert.equal(created.generation,1);
  assert.deepEqual([created.kind,created.name,created.leaders,created.members],
    [settings.kind,settings.name,settings.leaders,settings.members]);
  const before=await call(admin,"GET","/api/groups",200);
  assert.equal(before.length,1);
  assert.equal(before[0].id,created.id);
  for(const [token,_,__,___,member] of actors){
    const visible=await call(token,"GET","/api/groups",200);
    const project=visible.find(group=>group.id===created.id);
    if(member){
      assert.equal(project?.kind,"プロジェクト");
      assert.equal(project?.is_member,true);
    }else assert.equal(project,undefined,"非所属の読者・監査担当へプロジェクトを付与しない");
  }
  // 編集者は所属済みだがリーダーではない。非所属者も含め、既存組織の権限編集を拒否する。
  for(const token of ["editor-fixture","reader-fixture","reader-fixture-auditor"]){
    await call(token,"PUT","/api/groups/"+created.id,403,{...settings,expected:created.generation,members:["writer","reader"]});
  }
  assert.deepEqual(await call(admin,"GET","/api/groups",200),before,"拒否後に所属が更新されていない");
  return created.id;
}
module.exports={pngInfo,expectedGuideImage,displayedGuideImage,seedGuideRoles};
if(require.main===module) (async()=>{
  const {chromium}=require("playwright");

  const portal="http://127.0.0.1:"+(process.env.FUMITSUGI_TEST_PORT||"8042")+"/";
  if(process.env.FUMITSUGI_GUIDE_ISOLATED==="1") await seedGuideRoles(portal);
  const browser=await chromium.launch({headless:true});
  const context=await browser.newContext({locale:"ja-JP"});
  let page;
  const guideDir="build/evidence/screenshots/guide-images";
  const guideIds=Object.keys(require("./guide_followups.json"));
  try{
    async function switchActor(token, url=portal) {
      if (page) await page.close();
      page = await context.newPage();
      page.setDefaultTimeout(30000);
      page.on("pageerror", error => console.log(error.message));
      page.on("console", msg => { if (msg.type() === "error") console.log(msg.text()); });
      await page.addInitScript(value => {if(window===window.top)localStorage.setItem("access",value);}, token);
      await page.goto(url);
      await page.locator(".workspace").waitFor();
    }
    const groups = {"文書":"文書を探す","質問":"文書を探す","操作ガイド":"文書を探す",
      "メタデータ・承認設定":"組織・管理","組織":"組織・管理","閲覧状況":"組織・管理","操作履歴":"タスク",
      "編集・承認":"編集・公開","レビュー":"編集・公開","閲覧申請":"タスク","公開通知":"タスク"};
    async function go(name) {
      const section = page.getByRole("navigation",{name:"目的内メニュー"});
      const item = section.getByRole("link",{name,exact:true});
      if (!(await item.isVisible())) {
        const side = page.locator("#purpose");
        if (!(await side.isVisible())) await page.locator("#nav-toggle").click();
        await side.getByRole("link",{name:groups[name],exact:true}).click();
      }
      await item.waitFor();
      if (await item.getAttribute("aria-current") !== "page" ||
          !(await page.getByRole("heading",{level:1,name,exact:true}).isVisible())) await item.click();
      await page.getByRole("heading",{level:1,name,exact:true}).waitFor();
    }
    const docLink = name => page.locator("article").getByRole("link",{name,exact:true});
    const button = name => page.getByRole("button", {name, exact:true});
    fs.cpSync(guideDir,"packages/frontend/dist/guide-images",{recursive:true});
    const guest = await browser.newPage({locale:"ja-JP"});
    try {
      await require("./guide_pages.cjs").verify(browser,[...guideIds,...Object.keys(require("./condition_guide_map.json").public_steps)],guideDir);
      await guest.goto(portal+"#/workspace");
      await guest.getByRole("heading",{name:"文継にログイン",exact:true}).waitFor();
      await guest.locator(".login-guide summary").click();
      for(const scheme of ["light","dark"]){
        await guest.emulateMedia({colorScheme:scheme});
        const cards=guest.locator('.login-guide a[href$=".html"]:visible');
        const spots=guest.locator('.login-guide a[href$="#preview"]:visible');
        await cards.first().waitFor();
        assert.deepEqual(await spots.evaluateAll(links=>links.map(a=>a.pathname)),await cards.evaluateAll(links=>links.map(a=>a.pathname)));
        assert.deepEqual((await cards.evaluateAll(links=>links.map(link=>link.pathname))).sort(),
          Object.keys(require("./condition_guide_map.json").public_steps).map(id=>"/guide-pages/"+id+"-"+scheme+".html").sort());
      }
      for (const id of Object.keys(require("./condition_guide_map.json").public_steps)) {
        for (const mode of ["light","dark"]) {
          for (const kind of ["original","marked"]) {
            const pathname="/guide-images/"+id+"-"+mode+"-"+kind+".png";
            await guest.goto(portal+pathname.slice(1));
            const expected=await expectedGuideImage(guest,guideDir,pathname);
            await displayedGuideImage(guest.locator("img"),expected,id+" "+mode+" "+kind);
          }
        }
      }
    } finally { await guest.close(); }
    await switchActor("browser-fixture");
    await go("操作ガイド");
    const guideFollowups = require("./guide_followups.json");
    assert.deepEqual(new Set(Object.keys(guideFollowups)),new Set(guideIds));
    const guideInstructions=require("./condition_guide_map.json").manual_steps;
    assert.deepEqual(new Set(Object.keys(guideInstructions)),new Set(guideIds));
    const checkedRoutes = new Set();
    async function checkRoute(step,id,heading,route) {
      const destination = step.getByRole("link",{name:heading+"を開く",exact:true});
      assert.equal(await destination.getAttribute("href"),route,id);
      await destination.click();
      await page.waitForURL(portal+route);
      await page.getByRole("heading",{level:1,name:heading,exact:true}).waitFor();
      assert.ok(!checkedRoutes.has(id),"案内の入口試験が重複: "+id);
      checkedRoutes.add(id);
      await go("操作ガイド");
    }
    const checkedImages = new Set();
    async function checkImages(step,id) {
      for (const mode of ["light","dark"]) {
        console.log("guide image",JSON.stringify({id,mode,...page.viewportSize()}));
        await page.getByLabel("表示モード").selectOption(mode);
        const shot = step.locator(".guide-"+mode);
        const original = shot.getByRole("link");
        await shot.waitFor({state:"visible"});
        const originalPath="/guide-images/"+id+"-"+mode+"-original.png";
        assert.equal(await original.getAttribute("href"),originalPath,id);
        const originalExpected=await expectedGuideImage(page,guideDir,originalPath);
        await displayedGuideImage(original.locator("img"),originalExpected,id+" "+mode+" original");
        await original.scrollIntoViewIfNeeded();
        assert.equal(await original.getAttribute("href"),originalPath,id);
        const [image] = await Promise.all([page.waitForEvent("popup"), original.click()]).catch(error => {
          throw new Error("原画リンクを開けません: "+id+" / "+mode, {cause:error});
        });
        await image.waitForLoadState();
        assert.equal(new URL(image.url()).pathname,originalPath);
        await displayedGuideImage(image.locator("img"),originalExpected,id+" "+mode+" popup");
        await image.close();
        const details = shot.locator("details");
        if (!await details.evaluate(el => el.open)) await details.locator("summary").click();
        const marked=details.locator("img");
        const expectedMarked="/guide-images/"+id+"-"+mode+"-marked.png";
        assert.equal(await marked.getAttribute("src"),expectedMarked,id);
        const markedExpected=await expectedGuideImage(page,guideDir,expectedMarked);
        await displayedGuideImage(marked,markedExpected,id+" "+mode+" marked");
        assert.equal(await marked.getAttribute("src"),expectedMarked,id);
      }
      assert.ok(!checkedImages.has(id),"案内の画像検査が重複: "+id);
      checkedImages.add(id);
    }
    async function roleGuideLinks(role) {
      await require("./flows/articles421.cjs")(page,role);
      for (const [id,[expected,heading,route]] of Object.entries(guideFollowups)) {
        if (role !== expected) continue;
        const step=page.locator('li[data-step="'+id+'"]');
        assert.equal(await step.count(),1,role+" "+id);
        await step.evaluate(el=>el.closest("details.panel").open = true);
        assert.equal(await step.locator("xpath=ancestor::details[1]/summary").innerText(),role,id);
        assert.equal(await step.locator("p").innerText(),guideInstructions[id],id);
        await checkImages(step,id);
        await checkRoute(step,id,heading,route);
      }
    }
    await roleGuideLinks("管理者");
    await switchActor("reader-fixture");
    await go("操作ガイド");
    assert.equal(await page.locator('li[data-step="metadata"],li[data-step="group"]').count(),0);
    assert.equal(await page.locator("[data-step=org-transfer]").count(),0);
    assert.equal(await page.locator("[data-step='100-inquiry-response'],[data-step='100-audit-export']").count(),0);
    await roleGuideLinks("閲覧する人");
    await switchActor("editor-fixture");
    await go("操作ガイド");
    await roleGuideLinks("執筆する人");
    await switchActor("review-fixture");
    await go("操作ガイド");
    await roleGuideLinks("承認する人");
    await switchActor("reader-fixture-auditor");
    await go("操作ガイド");
    await roleGuideLinks("監査担当");
    assert.equal(await page.locator("[data-step=org-transfer],[data-step='100-inquiry-response']").count(),0);
    assert.deepEqual([...checkedRoutes].sort(),[...guideIds].sort(),"[guide-role-routes-all] 本人の役割で全入口を開く");
    assert.deepEqual([...checkedImages].sort(),[...guideIds].sort(),"[guide-role-images-all] 本人の役割で全原画・赤枠を確認");
    console.log("役割別案内確認",guideIds.length);
  }finally{await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1;});
