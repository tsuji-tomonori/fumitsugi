const assert=require("node:assert/strict");
const {execFileSync}=require("node:child_process");
const fs=require("node:fs");

module.exports=async function shareTask(browser,portal,guideCapture,python){
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const writer="editor-fixture", reviewer="review-fixture", reader="reader-fixture", outsider="document-recovery-reader-fixture";
  const fixture=await browser.newContext(), contexts=[];
  const title="共有承認の合成手順", oldText="公開版の合成原本", newText="申請中の合成原本";
  const snapshot=()=>JSON.parse(execFileSync(python,["-m","tests.e2e.trace99_snapshot"],{encoding:"utf8",maxBuffer:32*1024*1024}));
  const writes=[],external=[],errors=[];
  async function api(path,token,method="GET",data,status=200){
    const r=await fixture.request.fetch(portal+"api/"+path,{method,data,headers:{Authorization:"Bearer "+token,"X-Test-Screen":"fixture"}});
    assert.equal(r.status(),status,path+" "+await r.text());return r.json();
  }
  async function actor(token,subject){
    const context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:850}});
    contexts.push(context);
    await context.grantPermissions(["clipboard-read","clipboard-write"]);
    await context.addInitScript(({origin,token})=>{if(location.origin===origin)localStorage.setItem("access",token);},{origin:new URL(portal).origin,token});
    assert.equal((await api("me",token)).subject,subject);
    const page=await context.newPage();
    page.on("pageerror",e=>errors.push(e.message));
    page.on("request",r=>{
      const u=new URL(r.url());
      if(!/^https?:$/.test(u.protocol))return;
      if(u.origin!==new URL(portal).origin)external.push(u.origin);
      else if(u.pathname.startsWith("/api/") && !["GET","HEAD"].includes(r.method()))writes.push([subject,r.method(),u.pathname]);
    });
    return page;
  }
  const button=(page,name)=>page.getByRole("button",{name,exact:true});
  async function copy(page,name,subject,href){
    await button(page,name).click();
    await page.getByText("✓ 承認タスクの件名とリンクをコピーしました。",{exact:true}).waitFor();
    const [copied,url]= (await page.evaluate(()=>navigator.clipboard.readText())).split("\n");
    assert.deepEqual([copied,url],[subject,href]);return url;
  }
  async function denied(page,url){
    await page.goto(url);
    await page.getByText("この承認タスクを開けません。",{exact:true}).waitFor();
    assert.equal(await page.getByText(title,{exact:true}).count(),0);
    assert.equal(await button(page,"この版を承認").count(),0);
    assert.equal(await button(page,"閲覧を承認").count(),0);
    await page.waitForLoadState("networkidle");
  }
  try{
    const audience=await api("groups",writer,"POST",{kind:"プロジェクト",name:"共有手順の閲覧範囲",leaders:["writer"],members:["reader","reviewer"]},201);
    const team=await api("groups",writer,"POST",{kind:"プロジェクト",name:"共有手順の承認範囲",leaders:["writer","reviewer"],viewers:[audience.id]},201);
    await api("groups",writer,"POST",{kind:"プロジェクト",name:"共有先とは別の範囲",leaders:["writer"],members:["document-recovery-outsider"]},201);
    const doc=await api("documents",writer,"POST",{project:team.id,steps:["person/reviewer"],access_steps:["person/reviewer"],viewers:[audience.id]},201);
    const resource="documents/"+doc.id;
    const revise=(version,text)=>api(resource+"/revisions",writer,"POST",{expected:version.sequence,title,sections:[{heading:"手順",text}]},201);
    const first=await revise(doc,oldText);
    const published=await api(resource+"/votes",reviewer,"POST",{expected:first.sequence,revision:first.draft,accept:true});
    assert.ok(published.published);
    const grant=await api(resource+"/access-requests",reader,"POST",{},201);
    const draft=await revise(published,newText);
    assert.equal(draft.published,published.published);
    const before=snapshot();
    const author=await actor(writer,"writer"), approver=await actor(reviewer,"reviewer"), noAccess=await actor(outsider,"document-recovery-outsider");
    const pubUrl=portal+"#/workspace/"+doc.id+"?revision="+draft.draft;
    await author.goto(pubUrl);
    await button(author,"公開承認の件名とリンクをコピー").waitFor();
    assert.equal(await button(author,"この版を承認").count(),0);
    const link=await copy(author,"公開承認の件名とリンクをコピー","公開承認："+title,pubUrl);
    const result=approver.waitForResponse(r=>{
      const u=new URL(r.url());return u.pathname==="/api/"+resource&&u.searchParams.get("workspace")==="true"&&u.searchParams.get("revision")===draft.draft;
    });
    await approver.goto(link);
    const actual=await result;
    assert.equal(actual.status(),200);
    const payload=await actual.json();
    assert.deepEqual([payload.id,payload.document,payload.sections[0].text],[draft.draft,doc.id,newText],"[share-publication-pinned-revision]");
    await button(approver,"この版を承認").waitFor();
    await guideCapture(approver,"100-share-publication-task",button(approver,"公開承認の件名とリンクをコピー"));
    const beforeDenied=snapshot();
    await denied(noAccess,link);
    assert.deepEqual(await api(resource+"?workspace=true&revision="+draft.draft,outsider,"GET",undefined,403),{detail:"この操作を行う権限がありません。"},"[share-publication-other-actor-denied]");
    assert.deepEqual(snapshot(),beforeDenied,"[share-publication-denied-no-side-effects]");
    const accessUrl=portal+"#/requests/"+grant.id;
    const applicant=await actor(reader,"reader");
    await applicant.goto(accessUrl);
    await button(applicant,"閲覧承認の件名とリンクをコピー").waitFor();
    assert.equal(await button(applicant,"閲覧を承認").count(),0);
    const accessLink=await copy(applicant,"閲覧承認の件名とリンクをコピー","閲覧承認："+title,accessUrl);
    const list=approver.waitForResponse(r=>new URL(r.url()).pathname==="/api/access-requests"&&r.request().method()==="GET");
    await approver.goto(accessLink);
    const listResult=await list;assert.equal(listResult.status(),200);
    const tasks=await listResult.json();
    const row=tasks.find(r=>r.id===grant.id);
    assert.deepEqual([row.id,row.document,row.author,row.generation,row.status,row.can_vote],[grant.id,doc.id,"reader",grant.generation,"承認待ち",true],"[share-access-task-pinned-id]");
    await button(approver,"閲覧を承認").waitFor();
    const card=approver.locator(".panel").filter({has:approver.getByRole("heading",{name:title,exact:true})});
    assert.equal(await card.count(),1);
    await guideCapture(approver,"100-share-access-task",card.getByRole("button",{name:"閲覧承認の件名とリンクをコピー",exact:true}));
    const beforeAccessDenied=snapshot();
    await denied(noAccess,accessLink);
    assert.equal((await api("access-requests",outsider)).some(r=>r.id===grant.id),false,"[share-access-other-actor-excluded]");
    assert.deepEqual(snapshot(),beforeAccessDenied,"[share-access-denied-no-side-effects]");
    await Promise.all([author,approver,applicant,noAccess].map(p=>p.waitForLoadState("networkidle")));
    assert.deepEqual(writes,[],"[share-links-no-write]");
    const after=snapshot();
    assert.deepEqual(after.objects,before.objects,"[share-links-originals-unchanged]");
    assert.deepEqual(after.invocations,before.invocations);
    for(const [key,value] of Object.entries(before.rows))assert.deepEqual(after.rows[key],value,key);
    const added=Object.entries(after.rows).filter(([key])=>!(key in before.rows));
    const audits=added.filter(([key])=>key.startsWith("audit/"));
    assert.equal(added.length,4,"[share-links-business-rows-unchanged]");
    assert.deepEqual(audits.map(([,v])=>v[1].actor).sort(),["reviewer","writer"]);
    for(const [key,[version,event]] of audits){
      assert.equal(version,1);
      assert.deepEqual([event.document,event.revision,event.kind],[doc.id,draft.draft,"作業版閲覧"]);
      const id=event.trace.replaceAll("-","")+"/"+event.id.slice(2);
      assert.deepEqual(after.rows["audit-trace/"+id],[1,{id,event:event.id}]);
      assert.ok(added.some(([name])=>name==="audit-trace/"+id));
      assert.equal(key,"audit/"+event.id);
    }
    if(process.env.FUMITSUGI_SHARE100_EVIDENCE)fs.writeFileSync(process.env.FUMITSUGI_SHARE100_EVIDENCE,JSON.stringify({before,after,beforeDenied,beforeAccessDenied,writes,added,actors:["writer","reviewer","reader","document-recovery-outsider"]},null,2));
    assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
    console.log("ACCESS-035 公開承認・閲覧承認の共有リンクと許可・不許可・原本不変を照合");
  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}
};
