const assert=require("node:assert/strict");
const {chromium}=require("playwright");

(async()=>{
  const on="http://127.0.0.1:"+process.env.FUMITSUGI_JOINT_ON_PORT+"/";
  const off="http://127.0.0.1:"+process.env.FUMITSUGI_JOINT_OFF_PORT+"/";
  assert.notEqual(on,off);
  assert.ok(process.env.FUMITSUGI_JOINT_ON_PORT && process.env.FUMITSUGI_JOINT_OFF_PORT);
  const browser=await chromium.launch({headless:true,args:["--no-sandbox"]});
  const external=[],errors=[];
  const {capture,complete}=require("./native_guide_capture.cjs").nativeCapture("joint");
  const owner="browser-fixture",a="reader-fixture-auditor",b="editor-fixture",join="review-fixture",reader="reader-fixture";
  const context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:1000}});
  try {
    await context.route("**/*",route=>{
      if([new URL(on).origin,new URL(off).origin].includes(new URL(route.request().url()).origin)) return route.continue();
      external.push(route.request().url());return route.abort();
    });
    async function api(origin,token,path,status,method="GET",data){
      const response=await context.request.fetch(origin+"api/"+path,{method,data,headers:{Authorization:"Bearer "+token}});
      assert.equal(response.status(),status,path+" "+await response.text());
      return response.json();
    }
    const call=(token,path,status,method="GET",data)=>api(off,token,path,status,method,data);
    const enabled=await api(on,owner,"me",200),disabled=await call(owner,"me",200);
    assert.equal(enabled.native_spreadsheets,true);
    assert.equal(enabled.approval_graph_enabled,true);
    assert.ok(!disabled.native_spreadsheets && !disabled.approval_graph_enabled);
    const project=await api(on,owner,"groups",201,"POST",{
      name:"合成・両機能の停止後の保証",kind:"プロジェクト",leaders:["browser-user"],members:["usage-auditor","writer","reviewer"],
    });
    const doc=await api(on,owner,"documents",201,"POST",{project:project.id});
    const path="documents/"+doc.id,id=doc.id+"/joint";
    const table=value=>({format_version:1,document:doc.id,tables:[{id,name:"合成の明細",sheets:[{
      id:"sheet",name:"金額",rows:[{id:"r1"},{id:"r2"}],columns:[{id:"c1"},{id:"c2"}],
      cells:[{row:"r2",column:"c2",input:{kind:"number",value}}]}]}],placements:[{section:1,table:id}]});
    const common={title:"合成・表付き承認中の文書",sections:[{heading:"明細",text:"合成の本文\n<!--表計算:"+id+"-->"}]};
    const initial=await api(on,owner,path+"/revisions",201,"POST",{...common,expected:doc.sequence,spreadsheet:table(2000)});
    const old=await api(on,owner,path,200);
    const stages=[{id:"a",assignee:"person/usage-auditor"},{id:"b",assignee:"person/writer"},{id:"joint",assignee:"person/reviewer",after:["a","b"]}];
    const settings={project:project.id,expected:initial.sequence,steps:stages,access_steps:stages,request_access:true};
    const configured=await api(on,owner,path+"/settings",200,"PUT",settings);
    const drafted=await api(on,owner,path+"/revisions",201,"POST",{...common,expected:configured.sequence,spreadsheet:table(4000)});
    const proposal=await api(on,owner,path+"?workspace=true",200);
    assert.equal(proposal.id,drafted.draft);assert.equal(drafted.published,initial.published);
    const access=await api(on,reader,path+"/access-requests",201,"POST",{});
    // 同じ合成DBとオブジェクトをOFF側から読み、公開版・申請版を取り違えない。
    const publicOff=await call(owner,path,200),pendingOff=await call(owner,path+"?workspace=true",200);
    assert.equal(publicOff.id,old.id);assert.deepEqual(publicOff.spreadsheet,old.spreadsheet);
    assert.equal(pendingOff.id,proposal.id);assert.deepEqual(pendingOff.spreadsheet,proposal.spreadsheet);
    await context.addInitScript(token=>localStorage.setItem("access",token),owner);
    const page=await context.newPage();
    page.on("pageerror",error=>errors.push(error.message));
    await page.goto(off+"#/documents/"+doc.id);
    const published=page.locator(".reader-section .native-table");
    await published.waitFor({timeout:60000});
    assert.match(await published.innerText(),/2,?000/);
    assert.doesNotMatch(await published.innerText(),/4,?000/);
    await capture(page,"native-joint-off-reader",published);
    await page.goto(off+"#/workspace/"+doc.id+"?revision="+proposal.id);
    const hold=page.getByText("表計算は現在編集できません。既存の版を保持します。",{exact:true});
    await hold.waitFor({timeout:60000});
    assert.equal(await page.locator("#native-tools").count(),0);
    assert.deepEqual(JSON.parse(await page.locator("#native-book").inputValue()),proposal.spreadsheet);
    await capture(page,"native-joint-off-work",hold);
    // 新しいグラフ設定・表の暗黙削除・旧クライアントの段階省略を拒み、記録を変更しない。
    await call(owner,path+"/settings",409,"PUT",{...settings,expected:drafted.sequence,steps:configured.steps,access_steps:configured.access_steps});
    await call(a,path+"/votes",422,"POST",{revision:proposal.id,expected:drafted.sequence,accept:true});
    await call(a,"access-requests/"+access.id+"/votes",422,"POST",{expected:access.generation,accept:true});
    await call(reader,path,404);
    assert.equal((await call(owner,path+"?workspace=true",200)).id,proposal.id);
    assert.equal((await call(owner,path,200)).id,old.id);
    // 停止以前に作ったグラフは、既存の全段階だけを完了させてよい。
    let current=drafted;
    for(const [token,stage] of [[a,"a"],[b,"b"],[join,"joint"]]){
      if(stage==="joint") {
        // 先行段階の完了まで公開を切り替えない。
        assert.equal((await call(owner,path,200)).id,old.id);
      }
      current=await call(token,path+"/votes",200,"POST",{revision:proposal.id,expected:current.sequence,stage_id:doc.id+"/"+stage,accept:true});
      if(stage!=="joint") assert.equal(current.published,old.id);
    }
    assert.equal(current.published,proposal.id);
    await call(owner,path+"/revisions",409,"POST",{...common,sections:[{heading:"明細",text:"旧端末による本文のみの更新"}],expected:current.sequence});
    assert.deepEqual((await call(owner,path,200)).spreadsheet,proposal.spreadsheet);
    let grant=access;
    for(const [token,stage] of [[a,"a"],[b,"b"],[join,"joint"]]){
      grant=await call(token,"access-requests/"+access.id+"/votes",200,"POST",{expected:grant.generation,stage_id:doc.id+"/"+stage,accept:true});
      if(stage!=="joint") {assert.equal(grant.status,"承認待ち");await call(reader,path,404);}
    }
    assert.equal(grant.status,"承認済み");
    assert.equal((await call(reader,path,200)).id,proposal.id);
    // 作業画面の非同期再描画と競合しないよう、確定版を新しい閲覧タブで取得する。
    const finalReader=await context.newPage();
    finalReader.on("pageerror",error=>errors.push(error.message));
    await finalReader.goto(off+"#/documents/"+doc.id);
    const finalTable=finalReader.locator(".reader-section .native-table");
    await finalTable.waitFor({timeout:60000});
    await finalReader.waitForLoadState("networkidle",{timeout:15000});
    assert.match(await finalTable.innerText(),/4,?000/);
    assert.doesNotMatch(await finalTable.innerText(),/2,?000/);
    await capture(finalReader,"native-joint-off-final",finalTable);
    await finalReader.close();
    complete();
    assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
    console.log(JSON.stringify({jointCases:["joint-off-reads-old","joint-off-rejects-legacy","joint-off-finishes-existing-stages"],jointExternalRequests:external.length,jointPageErrors:errors.length}));
  }finally{await context.close();await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1});
