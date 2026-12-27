const assert = require("node:assert/strict");

// 実際の全体設定・部署設定から継承した並列経路を文書で試行し、旧申請を別経路で確定させない。
module.exports = async function graphLayers105(browser, portal, captureOn, {widths=[1280,390]} = {}) {
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const fixture=await browser.newContext();
  const owner="browser-fixture", reviewer="review-fixture", writer="editor-fixture", reader="reader-fixture";
  async function api(path,method="GET",data,actor=owner,status=200){
    const response=await fixture.request.fetch(new URL("api/"+path,portal).href,{
      method,data,headers:{Authorization:"Bearer "+actor},
    });
    assert.equal(response.status(),status,path+" "+await response.text());
    return response.json();
  }
  async function policy(steps=[],access_steps=[],auto_values=[]){
    const current=await api("approval-policy");
    return api("approval-policy","PUT",{expected:current.generation,steps,access_steps,auto_values});
  }
  async function ownerPage(path,width){
    const ctx=await browser.newContext({locale:"ja-JP",viewport:{width,height:900}});
    const page=await ctx.newPage();
    await page.addInitScript(token=>localStorage.setItem("access",token),owner);
    await page.goto(new URL(path,portal).href);
    return {ctx,page};
  }
  const field=(scope,key,index,name)=>scope.locator("#"+key+"-graph-rows fieldset").nth(index).locator('[data-graph-field="'+name+'"]');
  const mode=(scope,key)=>scope.locator("#"+key+"-mode");
  async function graph(scope,key,actors,condition){
    await mode(scope,key).selectOption("graph");
    const rows=scope.locator("#"+key+"-graph-rows fieldset");
    while(await rows.count()<actors.length) await scope.locator("#"+key+"-add-stage").press("Enter");
    for(const [index,actor] of actors.entries()) await field(scope,key,index,"assignee").fill(actor);
    if(condition)await field(scope,key,actors.length-1,"when_any").fill(condition);
    assert.equal(await scope.locator("#"+key+"-graph-error").innerText(),"");
  }
  async function rejectUnknown(page,panel,key,save,path,read,writes){
    const before=await read();
    const count=writes.length;
    const control=field(panel,key,0,"assignee");
    const original=await control.inputValue();
    const unknown="person/unregistered-qa348";
    await control.fill(unknown);
    const rejected=page.waitForResponse(r=>r.request().method()==="PUT"&&new URL(r.url()).pathname===path);
    await save.press("Enter");
    assert.equal((await rejected).status(),422,"[graph-layer-unknown-assignee-rejected]");
    await page.locator("#operation-status").filter({hasText:"所属先に登録されている利用者を選択"}).waitFor();
    assert.equal(await control.inputValue(),unknown,"[graph-layer-unknown-assignee-kept]");
    assert.equal(writes.length,count+1);
    assert.deepEqual(await read(),before,"[graph-layer-unknown-assignee-no-commit]");
    console.log("graph-layer unknown assignee rejected",key,422,"input kept; saved route unchanged");
    await control.fill(original);
  }
  const route=(rows)=>rows.map(value=>JSON.parse(value.slice("stage:".length)));
  const decoded=(value)=>JSON.parse(value.slice("plan:".length));
  const routeIds=(steps)=>steps.map(step=>[step.id,step.after]);
  const original=await api("approval-policy");
  try {
    assert.equal((await api("me")).approval_graph_enabled,true);
    const boundGroups=[];
    for(let i=0;i<33;i++) {
      const group=await api("groups","POST",{kind:"部署",name:"合成・継承条件数の境界 "+i,leaders:["browser-user"]},owner,201);
      boundGroups.push(group.id);
    }
    for(const width of widths){
      await policy();
      const dept=await api("groups","POST",{kind:"部署",name:"合成・承認上位部署 "+width,leaders:["browser-user"],
        members:["reader","reviewer","writer"]},owner,201);
      const project=await api("groups","POST",{kind:"プロジェクト",name:"合成・承認対象 "+width,parent:dept.id,
        leaders:["browser-user"],members:["writer","reviewer"],steps:["person/reviewer"]},owner,201);
      const doc=await api("documents","POST",{project:project.id},owner,201);
      const path="documents/"+doc.id;
      const form=(expected,text)=>({title:"継承承認の合成文書 "+width,expected,sections:[{heading:"業務",text}]});
      const base=await api(path+"/revisions","POST",form(doc.sequence,"従来の公開版"),owner,201);
      const published=await api(path+"/votes","POST",{revision:base.draft,expected:base.sequence,accept:true},reviewer);
      await policy(["person/reviewer"]);
      const old=await api(path+"/revisions","POST",form(published.sequence,"旧順次申請"),owner,201);
      const oldView=await api(path+"?workspace=true");
      assert.deepEqual(oldView.steps,["person/reviewer"],"既存の順次承認経路");

      const policyPage=await ownerPage("#/settings",width);
      try{
        const page=policyPage.page;
        const summary=page.getByText("全体の承認経路",{exact:true});
        await summary.press("Enter");
        const panel=summary.locator("..");
        const writes=[];
        page.on("request",req=>{if(req.method()==="PUT"&&new URL(req.url()).pathname==="/api/approval-policy")writes.push(req.postDataJSON());});
        const serial=panel.locator("#publish-order");
        assert.equal(await serial.getAttribute("data-max-line-length"),"200");
        await serial.fill("字".repeat(201));
        await panel.getByRole("button",{name:"全体の経路を保存",exact:true}).press("Enter");
        await page.getByText("1行を200文字以内にしてください。",{exact:true}).waitFor();
        assert.equal(await serial.inputValue(),"字".repeat(201));
        assert.deepEqual(writes,[],"[graph-legacy-item-bound] 旧順次の長さ違反は保存しない");
        await serial.fill("person/reviewer");
        await graph(panel,"publish-order",["person/reviewer","person/writer"],dept.id);
        await graph(panel,"read-order",["person/reviewer","person/writer"],dept.id);
        if(width===1280) await require("./graph_input_bounds115.cjs")(page,panel,"read-order",panel.getByRole("button",{name:"全体の経路を保存",exact:true}),boundGroups);
        await require("./graph_input_bounds115.cjs")(page,panel,"publish-order",panel.getByRole("button",{name:"全体の経路を保存",exact:true}),boundGroups);
        const savePolicy=panel.getByRole("button",{name:"全体の経路を保存",exact:true});
        for(const key of ["publish-order","read-order"]){
          await rejectUnknown(page,panel,key,savePolicy,"/api/approval-policy",()=>api("approval-policy"),writes);
        }
        const saved=page.waitForResponse(r=>r.request().method()==="PUT"&&new URL(r.url()).pathname==="/api/approval-policy");
        const policyPath=url=>url.pathname==="/api/approval-policy";
        let release, seen;
        const held=new Promise(resolve=>{release=resolve;});
        const entered=new Promise(resolve=>{seen=resolve;});
        const gate=async route=>{seen();await held;await route.continue();};
        if(width===1280) await page.route(policyPath,gate,{times:1});
        let response;
        try{
          const trigger=await savePolicy.elementHandle();
          assert.ok(trigger);
          await savePolicy.press("Enter");
          if(width===1280){
            await entered;
            assert.deepEqual(await trigger.evaluate(el=>[el.disabled,el.getAttribute("aria-busy")]),[true,"true"]);
            await trigger.evaluate(el=>{el.click();el.click();});
            assert.equal(writes.length,3,"[graph-policy-single-in-flight]");
          }
          release();
          response=await saved;
          assert.equal(response.status(),200);
          await trigger.dispose();
        }finally{release();if(width===1280) await page.unroute(policyPath,gate);}
        const persisted=await response.json();
        assert.equal(writes.length,3); // 422を2回確認した後、正しい入力を1回だけ保存する。
        assert.deepEqual(route(persisted.steps).map(s=>[s.id,s.assignee,s.when_any]),[
          ["s1","person/reviewer",[]],["s2","person/writer",[dept.id]],
        ]);
        assert.deepEqual(route(persisted.access_steps).map(s=>[s.id,s.assignee,s.when_any]),[
          ["s1","person/reviewer",[]],["s2","person/writer",[dept.id]],
        ]);
        await page.getByText("全体の承認経路を保存しました。",{exact:true}).waitFor();
        await summary.press("Enter");
        assert.equal(await mode(panel,"publish-order").inputValue(),"graph");
        assert.equal(await field(panel,"read-order",1,"when_any").inputValue(),dept.id);
        const diagram=panel.locator("#publish-order-diagram");
        assert.match(await diagram.innerText(),/並列：2段階/);
        assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
        if(captureOn) await captureOn(page,"105-graph-policy-"+width,diagram);
        const beforeCancel=await api("approval-policy");
        const changed=field(panel,"read-order",1,"assignee");
        const beforeValue=await changed.inputValue();
        const canceledWrites=[];
        const watchCancel=request=>{
          if(new URL(request.url()).pathname.startsWith("/api/")&&["POST","PUT","PATCH","DELETE"].includes(request.method()))
            canceledWrites.push(request.method()+" "+request.url());
        };
        page.on("request",watchCancel);
        try{
          await changed.fill("");
          const cancel=panel.getByRole("link",{name:"入力を中止",exact:true});
          page.once("dialog",dialog=>dialog.dismiss());
          await cancel.click();
          await page.getByText("入力内容を保持しました。編集を続けられます。",{exact:true}).waitFor();
          assert.equal(await changed.inputValue(),"","[graph-policy-cancel-kept]");
          page.once("dialog",dialog=>dialog.accept());
          const reread=page.waitForResponse(r=>r.request().method()==="GET"&&new URL(r.url()).pathname==="/api/approval-policy");
          await cancel.click();
          assert.equal((await reread).status(),200);
          await cancel.waitFor({state:"hidden"});
          await summary.press("Enter");
          assert.equal(await changed.inputValue(),beforeValue,"[graph-policy-cancel-readback]");
          assert.deepEqual(await api("approval-policy"),beforeCancel);
          assert.deepEqual(canceledWrites,[],"[graph-policy-cancel-no-write]");
        }finally{page.off("request",watchCancel);}

      }finally{await policyPage.ctx.close();}

      const groupPage=await ownerPage("#/organization",width);
      try{
        const page=groupPage.page;
        const entry=page.locator(".entry").filter({has:page.getByText(dept.name,{exact:true})});
        await entry.getByRole("button",{name:"設定",exact:true}).press("Enter");
        const panel=page.locator("#group-settings");
        await panel.getByText(/^文書の公開条件・閲覧範囲/).press("Enter");
        await graph(panel,"step-order",["person/reviewer"]);
        await graph(panel,"access-order",["person/writer"]);
        // 一段の設定にも合法な先行参照のないIDを使い、追加の一時段を保存せず除去する。
        await panel.locator("#step-order-add-stage").press("Enter");
        await field(panel,"step-order",1,"assignee").fill("person/writer");
        await require("./graph_input_bounds115.cjs")(page,panel,"step-order",panel.getByRole("button",{name:"保存",exact:true}),boundGroups);
        await panel.locator("#step-order-graph-rows fieldset").last().getByRole("button",{name:"この段階を削除"}).press("Enter");
        if(width===1280){
          await panel.locator("#access-order-add-stage").press("Enter");
          await field(panel,"access-order",1,"assignee").fill("person/reviewer");
          await require("./graph_input_bounds115.cjs")(page,panel,"access-order",panel.getByRole("button",{name:"保存",exact:true}),boundGroups);
          await panel.locator("#access-order-graph-rows fieldset").last().getByRole("button",{name:"この段階を削除"}).press("Enter");
        }
        const writes=[];
        page.on("request",req=>{if(req.method()==="PUT"&&new URL(req.url()).pathname==="/api/groups/"+dept.id)writes.push(req.postDataJSON());});
        await field(panel,"step-order",0,"after").fill("s1");
        await panel.locator("#step-order-graph-error").getByText(/循環/).waitFor();
        await panel.getByRole("button",{name:"保存",exact:true}).press("Enter");
        assert.deepEqual(writes,[],"[graph-group-cycle-no-write]");
        await field(panel,"step-order",0,"after").fill("");
        const saveGroup=panel.getByRole("button",{name:"保存",exact:true});
        const readGroup=async()=> (await api("groups")).find(item=>item.id===dept.id);
        for(const key of ["step-order","access-order"]){
          await rejectUnknown(page,panel,key,saveGroup,"/api/groups/"+dept.id,readGroup,writes);
        }
        const saved=page.waitForResponse(r=>r.request().method()==="PUT"&&new URL(r.url()).pathname==="/api/groups/"+dept.id);
        await panel.getByRole("button",{name:"保存",exact:true}).press("Enter");
        const result=await saved;
        assert.equal(result.status(),200);
        const current=await result.json();
        assert.equal(writes.length,3); // 422を2回確認した後、正しい入力を1回だけ保存する。
        assert.deepEqual(route(current.steps).map(s=>[s.id,s.assignee]),[["s1","person/reviewer"]]);
        assert.deepEqual(route(current.access_steps).map(s=>[s.id,s.assignee]),[["s1","person/writer"]]);
        await page.getByText("組織の設定を保存しました。",{exact:true}).waitFor();
        await entry.getByRole("button",{name:"設定",exact:true}).press("Enter");
        await panel.getByText(/^文書の公開条件・閲覧範囲/).press("Enter");
        assert.equal(await mode(panel,"step-order").inputValue(),"graph");
        assert.equal(await field(panel,"access-order",0,"assignee").inputValue(),"person/writer");
        const diagram=panel.locator("#step-order-diagram");
        assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
        if(captureOn)await captureOn(page,"105-graph-group-"+width,diagram);
      }finally{await groupPage.ctx.close();}

      const candidatePage=await ownerPage("#/workspace/"+doc.id,width);
      let trial;
      try{
        const page=candidatePage.page;
        await page.getByText("承認経路の試行",{exact:true}).press("Enter");
        const pending=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/"+path+"/approval-preview");
        await page.getByRole("button",{name:"保存せず承認経路を試行",exact:true}).press("Enter");
        const response=await pending;
        assert.equal(response.status(),200);
        trial=await response.json();
        assert.deepEqual(routeIds(trial.candidate.publication_graph),[
          ["workflow/s1",[]],["workflow/s2",[]],[dept.id+"/s1",["workflow/s1","workflow/s2"]],[project.id+"/0",[dept.id+"/s1"]],
        ],"[graph-layer-barrier] 上位全終端の後に下位段階");
        assert.deepEqual(routeIds(trial.candidate.access_graph),[
          ["workflow/s1",[]],["workflow/s2",[]],[dept.id+"/s1",["workflow/s1","workflow/s2"]],
        ]);
        assert.deepEqual(trial.pending_publication,{steps:["person/reviewer"],status:"再申請が必要"});
        const result=page.locator("#approval-preview-result");
        await result.getByText("進行中の公開申請（再申請が必要）：reviewer",{exact:true}).waitFor();
        if(captureOn)await captureOn(page,"105-graph-layer-trial-"+width,result);
      }finally{await candidatePage.ctx.close();}

      const current=await api(path+"?workspace=true");
      assert.deepEqual(current.steps,["person/reviewer"]);
      assert.equal(current.settings.published,published.published);
      assert.equal(current.settings.draft,old.draft);
      await api(path+"/votes","POST",{revision:old.draft,expected:current.settings.sequence,accept:true},reviewer,409);
      const unchanged=await api(path+"?workspace=true");
      assert.deepEqual([unchanged.settings.published,unchanged.settings.draft,unchanged.settings.sequence],
        [published.published,old.draft,current.settings.sequence]);
      const withdrawn=await api(path+"/withdrawal","POST",{expected:current.settings.sequence});
      const first=await api(path+"/revisions","POST",form(withdrawn.sequence,"継承経路の差戻し対象"),owner,201);
      async function vote(draft,version,stage,actor,accept=true,expected=200){
        return api(path+"/votes","POST",{revision:draft,expected:version,stage_id:stage,accept,
          ...(accept?{}:{reason:"合成・再確認"})},actor,expected);
      }
      await vote(first.draft,first.sequence,dept.id+"/s1",reviewer,true,409);
      const head=await vote(first.draft,first.sequence,"workflow/s2",writer);
      const rejected=await vote(first.draft,head.sequence,"workflow/s1",reviewer,false);
      assert.equal(rejected.draft,null);
      assert.equal(rejected.published,published.published);
      const next=await api(path+"/revisions","POST",form(rejected.sequence,"継承経路で確定する新版"),owner,201);
      let pos=next.sequence;
      for(const [stage,actor] of [["workflow/s2",writer],["workflow/s1",reviewer],[dept.id+"/s1",reviewer],[project.id+"/0",reviewer]]){
        const voted=await vote(next.draft,pos,stage,actor);
        pos=voted.sequence;
        assert.equal(voted.published,stage===project.id+"/0"?next.draft:published.published);
      }
      await api(path,"GET",undefined,reader,404);
      const access=await api(path+"/access-requests","POST",{},reader,201);
      assert.deepEqual(routeIds(access.steps.map(decoded)),routeIds(trial.candidate.access_graph));
      const accessPath="access-requests/"+access.id+"/votes";
      await api(accessPath,"POST",{expected:access.generation,stage_id:dept.id+"/s1",accept:true},writer,409);
      let generation=access.generation;
      for(const [stage,actor] of [["workflow/s2",writer],["workflow/s1",reviewer],[dept.id+"/s1",writer]]){
        const voted=await api(accessPath,"POST",{expected:generation,stage_id:stage,accept:true},actor);
        generation=voted.generation;
        assert.equal(voted.status,stage===dept.id+"/s1"?"承認済み":"承認待ち");
      }
      assert.equal((await api(path,"GET",undefined,reader)).id,next.draft);
    }
  }finally{
    await policy(original.steps,original.access_steps,original.auto_values||[]);
    await fixture.close();
  }
};
