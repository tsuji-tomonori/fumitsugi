const assert=require("node:assert/strict");
module.exports=async function authorization(browser,portal,guideCapture){
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const actors={admin:"browser-fixture",writer:"editor-fixture",lead:"reader-fixture-auditor",reader:"reader-fixture"};
  const contexts={};
  try{
    for(const [key,token] of Object.entries(actors)){
      const context=contexts[key]=await browser.newContext({locale:"ja-JP"});
      await context.addInitScript(({origin,token})=>{if(location.origin===origin)localStorage.setItem("access",token);},{origin:new URL(portal).origin,token});
    }
    async function call(actor,path,status,data,method=data?"POST":"GET"){
      const response=await contexts[actor].request.fetch(portal+"api/"+path,{method,data,headers:{Authorization:"Bearer "+actors[actor]}});
      assert.equal(response.status(),status,path+" "+await response.text());
      return response.json();
    }
    const group=(name,kind,leaders,members=[],options={})=>call("admin","groups",201,{name,kind,leaders,members,...options});
    const field=(key,label,visibility)=>call("admin","metadata/"+key,200,{label,visibility,expected:0},"PUT");
    const setGroup=(g,updates)=>call("admin","groups/"+g.id,200,{
      kind:g.kind,name:g.name,leaders:g.leaders,members:g.members,parent:g.parent,viewers:g.viewers,
      steps:g.steps,access_steps:g.access_steps,auto_values:g.auto_values,aliases:g.aliases,keywords:g.keywords,exclusions:g.exclusions,
      expected:g.generation,...updates,
    },"PUT");
    const row=(page,name)=>page.locator("article .entry").filter({has:page.getByText(name,{exact:true})});
    const pageFor=async(actor,route,heading)=>{
      const page=await contexts[actor].newPage();
      await page.goto(portal+route);
      await page.getByRole("heading",{level:1,name:heading,exact:true}).waitFor();
      return page;
    };
    const published=async(project,title,settings={})=>{
      const doc=await call("writer","documents",201,{project:project.id,...settings});
      return call("writer","documents/"+doc.id+"/revisions",201,{title,expected:doc.sequence,
        sections:[{heading:"確認",text:"合成・閲覧範囲。"}]});
    };
    const path=doc=>"documents/"+doc.id;
    const access=(doc,actor)=>call(actor,path(doc)+"/access-requests",201,{});
    const approve=(req,actor)=>call(actor,"access-requests/"+req.id+"/votes",200,{expected:req.generation,accept:true});

    assert.deepEqual([(await call("lead","me",200)).subject,(await call("lead","me",200)).admin],["usage-auditor",false]);
    // ACCESS-007: manager can see report's project, but not an unrelated restricted field.
    await field("scope100","合成の限定分類","所属者");
    await group("所属員を持つ合成部署","部署",["usage-auditor"],["writer"]);
    const reportProject=await group("所属員の合成プロジェクト","プロジェクト",["writer"],[]);
    const restricted=await group("所属限定の合成分類","scope100",["writer"],[]);
    const supervisor=await call("lead","groups",200);
    assert.ok(supervisor.some(g=>g.id===reportProject.id));
    assert.ok(!supervisor.some(g=>g.id===restricted.id));
    assert.ok((await call("writer","groups",200)).some(g=>g.id===restricted.id));
    assert.ok(!(await call("reader","groups",200)).some(g=>g.id===reportProject.id));
    const managerPage=await pageFor("lead","#/organization","組織");
    await row(managerPage,reportProject.name).waitFor();
    assert.equal(await row(managerPage,restricted.name).count(),0);
    if(guideCapture) await guideCapture(managerPage,"100-field-visibility",row(managerPage,reportProject.name));
    await managerPage.close();

    // ACCESS-013: a public descendant attribute is visible without the underlying roster.
    await field("area100","合成地域","全員");
    const parent=await group("合成地域の親","area100",["usage-auditor"],[]);
    const child=await group("合成地域の子","area100",["writer"],["writer"],{parent:parent.id});
    assert.deepEqual((await call("lead","groups",200)).find(g=>g.id===child.id).members,["writer"]);
    const visible=(await call("reader","groups",200)).find(g=>g.id===child.id);
    assert.ok(visible && !Object.hasOwn(visible,"members"));
    const outside=await pageFor("reader","#/organization","組織");
    const childRow=row(outside,child.name);
    await childRow.waitFor();
    assert.equal(await childRow.getByRole("button",{name:"所属一覧",exact:true}).count(),0);
    assert.ok(!(await childRow.innerText()).includes("writer"));
    if(guideCapture) await guideCapture(outside,"100-descendant-visibility",childRow);
    await outside.close();

    // ACCESS-010: reassignment removes the previous reviewer from both work and access lists.
    const team=await group("担当変更の合成班","プロジェクト",["writer"],[]);
    const reviewers=await group("担当変更の合成承認者","プロジェクト",["usage-auditor"],[]);
    const title="担当変更で閉じる申請（合成）";
    const base=await published(team,title,{request_access:true,access_steps:[reviewers.id]});
    const req=await access(base,"reader");
    const configured=await call("writer",path(base)+"/settings",200,{project:team.id,expected:base.sequence,
      request_access:true,access_steps:[reviewers.id],steps:[reviewers.id]},"PUT");
    const proposal=await call("writer",path(base)+"/revisions",201,{title,expected:configured.sequence,
      sections:[{heading:"改訂",text:"合成・承認対象。"}]});
    const before=await call("lead",path(base)+"?workspace=true",200);
    assert.equal(before.id,proposal.draft);
    assert.equal(before.progress.can_vote,true);
    assert.ok((await call("lead","access-requests",200)).some(r=>r.id===req.id));
    const reviewPage=await pageFor("lead","#/requests","閲覧申請");
    await reviewPage.getByRole("heading",{name:title,exact:true}).waitFor();
    await call("writer",path(base)+"/settings",200,{project:team.id,expected:proposal.sequence,
      request_access:true,access_steps:["admin"],steps:["admin"]},"PUT");
    assert.ok(!(await call("lead","access-requests",200)).some(r=>r.id===req.id));
    assert.ok(!(await call("lead","documents?workspace=true",200)).some(r=>r.id===base.id));
    await call("lead",path(base)+"?workspace=true",403);
    await reviewPage.reload();
    await reviewPage.getByRole("heading",{name:"閲覧申請",level:1,exact:true}).waitFor();
    assert.equal(await reviewPage.getByRole("heading",{name:title,exact:true}).count(),0);
    if(guideCapture) await guideCapture(reviewPage,"100-reassigned-reviewer",reviewPage.getByRole("heading",{name:"閲覧申請",level:1,exact:true}));
    await reviewPage.close();

    // ACCESS-011: an inherited viewing rule remains binding even on a direct-view document.
    const audience=await group("上位承認の合成対象","プロジェクト",["writer"],["reader"]);
    const dept=await group("閲覧承認必須の合成部署","部署",["writer"],[],{access_steps:["project_leader"],viewers:[audience.id]});
    const project=await group("直接閲覧設定の合成班","プロジェクト",["writer"],[],{parent:dept.id});
    const inherited=await published(project,"上位の閲覧承認を継ぐ文書（合成）");
    await call("reader",path(inherited),404);
    assert.equal((await call("reader","documents",200)).find(r=>r.id===inherited.id).requires_request,true);
    const inheritedRequest=await access(inherited,"reader");
    assert.deepEqual(inheritedRequest.steps,["project_leader"]);
    const pending=await pageFor("reader","#/requests/"+inheritedRequest.id,"閲覧申請");
    const table=pending.getByRole("table",{name:"上位の閲覧承認を継ぐ文書（合成）の閲覧承認状況",exact:true});
    await table.waitFor();
    assert.ok((await table.innerText()).includes("承認待ち"));
    if(guideCapture) await guideCapture(pending,"100-inherited-approval",table.locator(".."));
    await approve(inheritedRequest,"writer");
    assert.equal((await call("reader",path(inherited),200)).id,inherited.published);
    await setGroup(audience,{members:[]});
    await call("reader",path(inherited),404);
    assert.ok(!(await call("reader","documents",200)).some(r=>r.id===inherited.id));
    await pending.close();

    // ACCESS-012: conditional automatic step cannot remove mandatory upper administrator review.
    await field("title100","合成役職","全員");
    const director=await group("合成承認省略役職","title100",["writer"],["usage-auditor"]);
    const delegate=await group("合成委任先部署","部署",["writer"],["reader"]);
    const mandatory=await group("合成管理承認の班","プロジェクト",["writer"],[],{access_steps:["admin"]});
    const conditional=await published(mandatory,"役職・部署別の承認（合成）");
    const beforeSettings=(await call("writer",path(conditional)+"?workspace=true",200)).settings;
    for(const field of ["access_steps","auto_values"]){
      if(Object.hasOwn(beforeSettings,field))assert.deepEqual(beforeSettings[field],[]);
    }
    assert.deepEqual([beforeSettings.published,beforeSettings.draft],[conditional.published,null]);
    const edit=await contexts.writer.newPage();
    await edit.goto(portal+"#/workspace/"+conditional.id);
    await edit.locator("#body").waitFor();
    await edit.locator("#document-settings > summary").click();
    const values=edit.locator("#auto-values");
    await values.waitFor();
    const order=edit.locator("#access-order");
    assert.equal(await order.inputValue(),"");
    assert.deepEqual(await values.evaluate(el=>Array.from(el.selectedOptions).map(x=>x.value)),[]);
    await order.fill("delegate/"+delegate.id);
    await values.selectOption(director.id);
    const isSettings=req=>req.method()==="PUT"&&new URL(req.url()).pathname==="/api/"+path(conditional)+"/settings";
    const writes=[];
    const watch=req=>{if(isSettings(req)) writes.push(req);};
    edit.on("request",watch);
    const settingsPending=edit.waitForResponse(r=>isSettings(r.request()));
    await edit.getByRole("button",{name:"条件を更新",exact:true}).click();
    const response=await settingsPending;
    assert.equal(response.status(),200,"[conditional-settings-put]");
    const submitted=response.request().postDataJSON();
    assert.deepEqual(submitted,{project:mandatory.id,expected:conditional.sequence,viewers:[],steps:[],
      access_steps:["delegate/"+delegate.id],auto_values:[director.id],request_access:false},"[conditional-settings-payload]");
    await edit.locator("#document-settings").waitFor({state:"hidden"});
    assert.equal(writes.length,1,"[conditional-settings-once]");
    edit.off("request",watch);
    const saved=(await call("writer",path(conditional)+"?workspace=true",200)).settings;
    assert.deepEqual([saved.access_steps,saved.auto_values,saved.published,saved.draft],
      [["delegate/"+delegate.id],[director.id],conditional.published,null],"[conditional-settings-readback]");
    await edit.goto(portal+"#/workspace/"+conditional.id);
    await edit.locator("#body").waitFor();
    await edit.locator("#document-settings > summary").click();
    await values.waitFor();
    const selectedRoleIds=await values.evaluate(el=>Array.from(el.selectedOptions).map(x=>x.value));
    assert.deepEqual(selectedRoleIds,[director.id],"[conditional-auto-values-selected]");
    assert.ok((await edit.locator("#access-order").inputValue()).includes("delegate/"+delegate.id));
    if(guideCapture) await guideCapture(edit,"100-conditional-approval",values);
    const directorReq=await access(conditional,"lead"), staffReq=await access(conditional,"reader");
    assert.deepEqual(directorReq.steps,["admin"]);
    assert.deepEqual(staffReq.steps,["admin",delegate.id]);
    const allowed=await approve(directorReq,"admin");
    assert.equal(allowed.status,"承認済み");
    await setGroup(director,{members:[]});
    assert.equal((await call("lead","access-requests",200)).find(r=>r.id===directorReq.id).status,"再申請が必要");
    await call("lead",path(conditional),404);
    await edit.close();
  }finally{await Promise.all(Object.values(contexts).map(c=>c.close()));}
};
