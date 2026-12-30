const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const {execFileSync}=require("node:child_process");

module.exports=async function writerJourney99(browser,origin){
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const python=process.env.FUMITSUGI_BROWSER_PYTHON||path.resolve(process.env.VIRTUAL_ENV||".venv","bin/python");
  const expected=JSON.parse(execFileSync(python,["-c","import json; from packages.tools.testing.writer_journey99 import ACTIONS; print(json.dumps({k:list(v.elements()) for k,v in ACTIONS.items()}))"],{encoding:"utf8"}));
  const fixture=await browser.newContext(), writer=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:850}}), reviewer=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:850}});
  const wr="editor-fixture", rv="review-fixture", rd="reader-fixture", adm="browser-fixture";
  try{
    async function api(resource,token,method="GET",data,status=200){
      const reply=await fixture.request.fetch(origin+"api/"+resource,{method,data,headers:{Authorization:"Bearer "+token,"X-Test-Screen":"fixture"}});
      assert.equal(reply.status(),status,resource+" "+await reply.text());return reply.json();
    }
    const audience=await api("groups",wr,"POST",{kind:"プロジェクト",name:"照合129閲覧者",leaders:["writer"],members:["reader","reviewer"]},201);
    const group=await api("groups",wr,"POST",{kind:"プロジェクト",name:"照合129執筆",leaders:["writer","reviewer"],viewers:[audience.id]},201);
    await api("metadata/qa129-tag",adm,"PUT",{label:"照合129属性",visibility:"全員",expected:0});
    const tag=await api("groups",adm,"POST",{kind:"qa129-tag",name:"照合129分類値",leaders:["browser-user"]},201);
    const doc=await api("documents",wr,"POST",{project:group.id,access_steps:["project_leader"]},201);
    const resource="documents/"+doc.id;
    const published=await api(resource+"/revisions",wr,"POST",{expected:doc.sequence,title:"照合129現行公開",sections:[{heading:"概要",text:"現行の合成本文。"}]},201);
    const old=published.published;assert.ok(old);
    const req=await api(resource+"/access-requests",rd,"POST",{},201);
    const grant=await api("access-requests/"+req.id+"/votes",rv,"POST",{expected:req.generation,accept:true});assert.equal(grant.status,"承認済み");
    const setup=await api(resource+"/settings",wr,"PUT",{expected:published.sequence,project:group.id,steps:["project_leader"],access_steps:["project_leader"]});
    const personalTitle="照合129個人下書き",personalText="## 概要\n個人下書きの合成本文。",revisionReason="分類を検証する改訂理由";
    const privateDraft=await api(resource+"/personal-draft",wr,"PUT",{expected:setup.sequence,generation:0,title:personalTitle,text:personalText,reason:revisionReason,metadata:[tag.id],attachments:[]});
    assert.equal(privateDraft.generation,1);
    const snapshot=()=>JSON.parse(execFileSync(python,["-m","tests.e2e.writer99_snapshot",doc.id],{encoding:"utf8",maxBuffer:32*1024*1024}));
    for(const [ctx,token] of [[writer,wr],[reviewer,rv]])await ctx.addInitScript(({origin,token})=>{
      if(location.origin!==origin)return;
      localStorage.setItem("access",token);const fetch=window.fetch.bind(window);
      window.fetch=(input,init)=>{
        const url=new URL(input instanceof Request?input.url:input,location.href);
        if(url.origin!==location.origin||!url.pathname.startsWith("/api/"))return fetch(input,init);
        const headers=new Headers(init?.headers??(input instanceof Request?input.headers:{}));
        headers.set("X-Test-Screen",(location.hash.match(/^#\/([a-z-]+)/)||[])[1]||"initial");
        if(sessionStorage.getItem("trace99-writer-journey"))headers.set("X-Test-Action",sessionStorage.getItem("trace99-writer-journey"));
        return fetch(input,{...init,headers});
      };
    },{origin:new URL(origin).origin,token});
    const page=await writer.newPage(), review=await reviewer.newPage();page.setDefaultTimeout(20000);review.setDefaultTimeout(20000);
    const external=[],errors=[];
    for(const target of [page,review]){
      target.on("pageerror",error=>errors.push(error.message));
      target.on("request",request=>{if(/^https?:/.test(request.url())&&new URL(request.url()).origin!==new URL(origin).origin)external.push(request.url())});
    }
    const button=(label,target=page)=>target.getByRole("button",{name:label,exact:true});
    const edit=origin+"#/workspace/"+doc.id;
    const payload=(state,kind,id)=>state.rows[kind+"/"+id]?.[1];
    const document=state=>payload(state,"doc",doc.id);
    const selected=(state,kind,id)=>state.selected[kind+"/"+id];
    const deltaOf=(a,b)=>[...new Set([...Object.keys(a.rows),...Object.keys(b.rows)])].filter(k=>JSON.stringify(a.rows[k])!==JSON.stringify(b.rows[k])).map(key=>({key,kind:key.split("/")[0],op:a.rows[key]?(b.rows[key]?"U":"D"):"C",before:a.rows[key],after:b.rows[key]}));
    const sortRows=rows=>rows.map(row=>JSON.stringify(row)).sort();
    const fence=["group/"+group.id,"group/"+audience.id,"policy/workflow"];
    function unchanged(a,b,d){assert.deepEqual(d,[]);assert.deepEqual(a.objects,b.objects);assert.deepEqual(a.selected,b.selected)}
    function business(a,b,d,{kind,actor,revision,revOp=null,decision=null,newObject=false,docUpdates={}}){
      const allowed=[...fence,"doc/"+doc.id];
      if(revOp)allowed.push("rev/"+revision);
      if(decision)allowed.push("decision/publication/"+revision);
      const audit=d.filter(r=>r.kind==="audit"),indices=d.filter(r=>r.kind==="audit-trace");
      if(audit.length!==1||indices.length!==1) console.error("writer-business-audit-mismatch",kind,JSON.stringify(audit.map(row=>({kind:row.after?.[1]?.kind,actor:row.after?.[1]?.actor,same_document:row.after?.[1]?.document===doc.id,same_revision:row.after?.[1]?.revision===revision}))),JSON.stringify(d.map(row=>row.op+" "+row.kind)));
      assert.equal(audit.length,1);assert.equal(indices.length,1);
      const event=audit[0].after[1];assert.deepEqual([event.kind,event.actor,event.document,event.revision],[kind,actor,doc.id,revision]);
      assert.deepEqual(indices[0].after[1],{id:event.trace.replaceAll("-","")+"/"+event.id.slice(2),event:event.id});
      assert.deepEqual(d.filter(r=>!['audit','audit-trace'].includes(r.kind)).map(r=>r.key).sort(),allowed.sort());
      for(const row of d.filter(r=>fence.includes(r.key))){assert.equal(row.op,"U");assert.equal(row.after[0],row.before[0]+1);assert.deepEqual(row.after[1],row.before[1])}
      const beforeDoc=document(a),afterDoc=document(b);assert.equal(afterDoc.sequence,beforeDoc.sequence+1);assert.equal(afterDoc.published,old);
      for(const [k,v] of Object.entries(docUpdates))assert.deepEqual(afterDoc[k],v);
      assert.deepEqual(selected(b,"access",grant.id),selected(a,"access",grant.id));
      const revDelta=d.find(r=>r.kind==="rev");if(revOp)assert.equal(revDelta.op,revOp);
      const newKeys=Object.keys(b.objects).filter(k=>!(k in a.objects));assert.deepEqual(newKeys,newObject?[revision]:[]);
      for(const [k,v] of Object.entries(a.objects))assert.equal(b.objects[k],v);
      if(decision){const row=selected(b,"decision","publication/"+revision);assert.equal(row.reason,decision);assert.equal(row.event,event.id);assert.equal(row.actor,actor);assert.equal(row.revision,revision);assert.equal(event.decision_key,row.id)}
    }
    async function action(name,target,perform,verify){
      await target.waitForLoadState("networkidle");const before=snapshot(),requests=new Map();
      const start=req=>{if(new URL(req.url()).origin===new URL(origin).origin&&new URL(req.url()).pathname.startsWith("/api/"))requests.set(req,null)};
      const finish=res=>{if(requests.has(res.request()))requests.set(res.request(),res)};
      await target.evaluate(name=>sessionStorage.setItem("trace99-writer-journey",name),name);target.on("request",start);target.on("response",finish);
      try{
        const outcome=await perform();await target.waitForLoadState("networkidle");
        const actual=[...requests].map(([req,res])=>{assert.ok(res,name+" 応答なし");assert.equal(req.headers()["x-test-action"],name);const url=new URL(req.url());return [req.method(),url.pathname.replace("/api/"+resource,"/api/documents/{key}"),res.status(),url.search.slice(1)]});
        assert.deepEqual(sortRows(actual),sortRows(expected[name]),name+" 通信区間");
        const after=snapshot(),delta=deltaOf(before,after);assert.deepEqual(after.invocations,before.invocations);await verify(before,after,delta,outcome);
        const objects=Object.keys(after.objects).filter(key=>!(key in before.objects)).length;
        fs.appendFileSync("build/evidence/browser.jsonl",JSON.stringify({action:name,requests:actual,storage_checked:true,delta:delta.map(r=>r.op+" "+r.kind).sort(),new_objects:objects,publication_unchanged:document(before).published===document(after).published})+"\n");
        const dir=process.env.FUMITSUGI_WRITER99_SCREENSHOTS;if(dir){fs.mkdirSync(dir,{recursive:true});await target.screenshot({path:path.join(dir,name+".png"),fullPage:true,animations:"disabled"});
          if(name==="writer-publication-stale-vote")fs.writeFileSync(path.join(dir,name+"-snapshots.json"),JSON.stringify({before,after}));
        }
        console.log(name+" "+JSON.stringify(actual)+" "+JSON.stringify(delta.map(r=>r.op+" "+r.kind)));
        return outcome;
      }finally{target.off("request",start);target.off("response",finish);await target.evaluate(()=>sessionStorage.removeItem("trace99-writer-journey"))}
    }
    const response=(target,path,method="POST")=>target.waitForResponse(r=>new URL(r.url()).pathname==="/api/"+resource+path&&r.request().method()===method);
    async function opened(target=page,revision=null){
      // 初期表示・版切替の読取監査を利用者の確定操作区間から分離する。
      const before=snapshot();
      const loaded=target.waitForResponse(r=>{
        const url=new URL(r.url());return url.pathname==="/api/"+resource&&r.request().method()==="GET"&&url.searchParams.get("workspace")==="true"&&[null,revision].includes(url.searchParams.get("revision"));
      },{timeout:60000});
      await target.goto(edit+(revision?"?revision="+revision:""));
      const reply=await loaded;assert.equal(reply.status(),200);const viewed=await reply.json();
      assert.equal(viewed.document,doc.id);assert.ok(viewed.id);if(revision)assert.equal(viewed.id,revision);
      const panel=target.getByRole("region",{name:"申請版の内容"});
      await panel.getByRole("heading",{name:viewed.title,exact:true}).waitFor({timeout:60000});
      await panel.getByText(`第${viewed.number}版 · ${viewed.created.slice(0,10)}`,{exact:true}).waitFor();
      await target.getByRole("complementary",{name:"承認状況"}).waitFor({timeout:60000});
      const after=snapshot(),delta=deltaOf(before,after),audit=delta.filter(r=>r.kind==="audit"),indices=delta.filter(r=>r.kind==="audit-trace");
      assert.equal(delta.length,2,"作業版表示以外の確定変更");assert.equal(audit.length,1);assert.equal(indices.length,1);
      assert.equal(audit[0].op,"C");assert.equal(indices[0].op,"C");
      const event=audit[0].after[1];assert.deepEqual([event.kind,event.actor,event.document,event.revision],["作業版閲覧",target===page?"writer":"reviewer",doc.id,viewed.id]);
      assert.deepEqual(indices[0].after[1],{id:event.trace.replaceAll("-","")+"/"+event.id.slice(2),event:event.id});
      assert.deepEqual(before.objects,after.objects);assert.deepEqual(before.selected,after.selected);assert.deepEqual(before.bodies,after.bodies);assert.deepEqual(before.invocations,after.invocations);
    }
    await opened();
    await action("writer-personal-restore",page,async()=>{
      await button("自分の作業を読み込む").click();
      await page.waitForFunction(title=>document.querySelector("#title")?.value===title,personalTitle);
      assert.equal(await page.locator("#title").inputValue(),personalTitle);
      assert.equal(await page.locator("#body").inputValue(),personalText);assert.equal(await page.locator("#revision-reason").inputValue(),revisionReason);
      assert.deepEqual(await page.locator("#doc-metadata").evaluate(el=>Array.from(el.selectedOptions,x=>x.value)),[tag.id]);
    },unchanged);
    const travel=execFileSync(python,["-c","import sys; from tests.office_fixtures import travel; sys.stdout.buffer.write(travel())"]);
    const office=page.getByText("Excel ブック・Word 文書を編集",{exact:true});
    await office.click();
    await page.locator("#office-file").setInputFiles({name:"旅費.xlsx",mimeType:"application/octet-stream",buffer:travel});
    await action("writer-office-inspect",page,async()=>{
      const inspected=response(page,"/office");
      await button("形式と差分を確認").click();
      const reply=await inspected;
      assert.equal(reply.status(),200);
      assert.equal(reply.request().postDataJSON().action,"inspect");
      const {report}=await reply.json();
      assert.deepEqual([report.format,report.standard,report.original],["xlsx","Transitional",true]);
      await page.waitForFunction(()=>!document.querySelector("#office-import").disabled);
      assert.match(await page.locator("#office-report").innerText(),/XLSX.*Transitional/);
    },unchanged);
    await office.click();
    const submitted=await action("writer-metadata-submit",page,async()=>{
      await button("公開申請へ").click();const got=response(page,"/revisions");await button("申請する").click();const reply=await got;assert.equal(reply.status(),201);
      const sent=reply.request().postDataJSON();assert.deepEqual([sent.title,sent.reason,sent.metadata],[personalTitle,revisionReason,[tag.id]]);assert.deepEqual(sent.sections,[{heading:"概要",text:"個人下書きの合成本文。"}]);
      await page.getByText("公開申請しました。",{exact:true}).waitFor();return reply.json();
    },(a,b,d,outcome)=>{
      business(a,b,d,{kind:"保存",actor:"writer",revision:outcome.draft,revOp:"C",newObject:true,docUpdates:{draft:outcome.draft,latest:outcome.draft}});
      const rev=selected(b,"rev",outcome.draft);assert.deepEqual([rev.title,rev.reason,rev.metadata,rev.status],[personalTitle,revisionReason,[tag.id],"承認待ち"]);
      assert.deepEqual(b.bodies[outcome.draft].sections,[{heading:"概要",text:"個人下書きの合成本文。"}]);
      const drafts=state=>Object.entries(state.selected).filter(([k])=>k.startsWith("personal-draft/"));assert.deepEqual(drafts(a),drafts(b));
    });
    await opened(page,submitted.draft);await button("公開申請を取り下げる").waitFor();
    await opened(review,submitted.draft);assert.equal(await button("公開申請を取り下げる",review).count(),0);assert.equal(await button("この版を承認",page).count(),0);
    const deniedBefore=snapshot();await api(resource+"/withdrawal",rd,"POST",{expected:submitted.sequence},403);assert.deepEqual(snapshot(),deniedBefore);
    const rejection="照合129の理由。分類値を確認してください。";
    await action("writer-publication-reject",review,async()=>{
      await review.getByRole("textbox",{name:"差戻し理由",exact:true}).fill(rejection);const got=response(review,"/votes");await button("差し戻す",review).click();const reply=await got;assert.equal(reply.status(),200);
      assert.deepEqual(reply.request().postDataJSON(),{revision:submitted.draft,accept:false,expected:submitted.sequence,reason:rejection});await review.waitForURL(/#\/workspace$/);return reply.json();
    },(a,b,d,outcome)=>{
      business(a,b,d,{kind:"差戻し",actor:"reviewer",revision:submitted.draft,revOp:"U",decision:rejection,docUpdates:{draft:null}});
      assert.equal(selected(b,"rev",submitted.draft).status,"差戻し");assert.equal(selected(b,"rev",submitted.draft).rejected_by,"reviewer");assert.equal(outcome.published,old);
    });
    await action("writer-withdraw-stale",page,async()=>{
      const got=response(page,"/withdrawal");await button("公開申請を取り下げる").click();const reply=await got;assert.equal(reply.status(),409);
      assert.deepEqual(reply.request().postDataJSON(),{expected:submitted.sequence});await page.getByText("申請状態または操作権限が変わりました。最新の承認状況を表示しました。",{exact:true}).waitFor();
    },unchanged);
    await opened(page,submitted.draft);await page.getByText("差戻し理由　"+rejection,{exact:true}).waitFor();
    const current=document(snapshot());
    const resubmitted=await api(resource+"/revisions",wr,"POST",{expected:current.sequence,title:"照合129取下げ対象",sections:[{heading:"概要",text:"未承認の次の本文。"}],metadata:[tag.id]},201);
    await opened(page,resubmitted.draft);
    await opened(review,resubmitted.draft);
    await button("この版を承認",review).waitFor();
    const reviewerIdentity=await api("me",rv);
    assert.equal(reviewerIdentity.subject,"reviewer");assert.equal(reviewerIdentity.admin,true);assert.equal(reviewerIdentity.auditor,false);
    assert.ok(payload(snapshot(),"group",group.id).leaders.includes("reviewer"));
    assert.equal(selected(snapshot(),"rev",resubmitted.draft).author,"writer");
    const withdrawn=await action("writer-publication-withdraw",page,async()=>{
      const got=response(page,"/withdrawal");await button("公開申請を取り下げる").click();const reply=await got;assert.equal(reply.status(),200);assert.deepEqual(reply.request().postDataJSON(),{expected:resubmitted.sequence});
      await page.getByText("公開申請を取り下げました。",{exact:true}).waitFor();return reply.json();
    },(a,b,d,outcome)=>{business(a,b,d,{kind:"公開取下げ",actor:"writer",revision:resubmitted.draft,revOp:"U",docUpdates:{draft:null}});assert.equal(selected(b,"rev",resubmitted.draft).status,"取下げ");assert.equal(outcome.published,old)});
    async function control(actionName,label,flag,desired){
      await opened();const before=document(snapshot());
      return action(actionName,page,async()=>{
        const dialog=page.waitForEvent("dialog").then(async q=>{assert.ok(q.message().startsWith(label+"を確定しますか？"));await q.accept()});
        const got=response(page,"/publication");await button(label).click();await dialog;const reply=await got;assert.equal(reply.status(),200);
        assert.deepEqual(reply.request().postDataJSON(),{action:label,expected:before.sequence});await page.getByText(label+"を反映しました。",{exact:true}).waitFor();return reply.json();
      },(a,b,d,result)=>{
        business(a,b,d,{kind:label,actor:"writer",revision:old,docUpdates:{[flag]:desired}});
        assert.equal(document(b).access_epoch,document(a).access_epoch);assert.equal(result.published,old);
        if(label==="再公開")assert.equal(document(b).current_release.revision,old);
      });
    }
    const closed=await control("writer-intake-close","受付停止","closed",true);assert.equal((await api(resource,rd)).id,old);
    const stopped=await api(resource+"/publication",wr,"POST",{action:"掲載停止",expected:closed.sequence});assert.equal(stopped.paused,true);await api(resource,rd,"GET",undefined,404);
    await control("writer-republish","再公開","paused",false);await api(resource,rd,"GET",undefined,404);
    await control("writer-intake-reopen","受付再開","closed",false);await api(resource,rd,"GET",undefined,404);
    assert.equal(selected(snapshot(),"access",grant.id).generation,grant.generation);
    assert.equal(withdrawn.published,old);
    const beforeApproval=document(snapshot());
    const ready=await api(resource+"/revisions",wr,"POST",{expected:beforeApproval.sequence,title:"照合129最終承認",sections:[{heading:"概要",text:"承認される合成本文。"}],metadata:[tag.id]},201);
    // 審査担当は取下げ前の画面のまま。新しい申請は別版・別sequenceで確定済み。
    await review.getByRole("region",{name:"申請版の内容"}).getByRole("heading",{name:"照合129取下げ対象",exact:true}).waitFor();
    await button("この版を承認",review).waitFor();
    assert.notEqual(resubmitted.draft,ready.draft);assert.ok(ready.sequence>resubmitted.sequence);
    const priorToStale=snapshot();
    assert.equal(document(priorToStale).published,old);assert.equal(document(priorToStale).draft,ready.draft);
    assert.equal(selected(priorToStale,"rev",resubmitted.draft).status,"取下げ");
    assert.equal(selected(priorToStale,"rev",ready.draft).status,"承認待ち");
    assert.deepEqual(selected(priorToStale,"rev",ready.draft).votes,[]);
    await action("writer-publication-stale-vote",review,async()=>{
      const got=response(review,"/votes");await button("この版を承認",review).click();const reply=await got;
      assert.equal(reply.status(),409,"[writer-stale-publication-vote-409]");
      assert.equal(reply.request().headers().authorization,"Bearer "+rv);
      assert.deepEqual(reply.request().postDataJSON(),{revision:resubmitted.draft,accept:true,expected:resubmitted.sequence,reason:null});
      assert.deepEqual(await reply.json(),{detail:"承認状態が変わりました。"});
      await review.waitForURL(/#\/workspace$/);
      await review.getByText("他の担当者が更新しました。最新の承認状況を表示しました。",{exact:true}).waitFor();
      await review.getByRole("link",{name:"照合129最終承認",exact:true}).waitFor();
      assert.equal(await button("この版を承認",review).count(),0);
    },(a,b,d)=>{
      assert.deepEqual(a,priorToStale);unchanged(a,b,d);assert.deepEqual(a.bodies,b.bodies);
      assert.deepEqual(b,a,"[writer-stale-publication-vote-no-side-effects]");
      assert.equal(document(b).draft,ready.draft);assert.equal(document(b).published,old);
      assert.deepEqual(selected(b,"rev",ready.draft).votes,[]);
    });
    const visibleBeforeApprove=await api(resource,wr);
    assert.deepEqual([visibleBeforeApprove.id,visibleBeforeApprove.sections[0].text],[old,"現行の合成本文。"]);
    await opened(review,ready.draft);await button("この版を承認",review).waitFor();
    await action("writer-publication-approve",review,async()=>{
      const got=response(review,"/votes");await button("この版を承認",review).click();const reply=await got;assert.equal(reply.status(),200);
      assert.deepEqual(reply.request().postDataJSON(),{revision:ready.draft,accept:true,expected:ready.sequence,reason:null});await review.waitForURL(/#\/workspace$/);return reply.json();
    },(a,b,d,outcome)=>{
      const keys=[...fence,"doc/"+doc.id,"rev/"+ready.draft,"outbox/"+ready.draft];
      assert.deepEqual(d.filter(r=>!["audit","audit-trace"].includes(r.kind)).map(r=>r.key).sort(),keys.sort());
      for(const row of d.filter(r=>fence.includes(r.key))){assert.equal(row.op,"U");assert.equal(row.after[0],row.before[0]+1);assert.deepEqual(row.before[1],row.after[1])}
      const audit=d.filter(r=>r.kind==="audit"),indices=d.filter(r=>r.kind==="audit-trace");assert.equal(audit.length,2);assert.equal(indices.length,2);
      assert.deepEqual(audit.map(r=>r.after[1].kind).sort(),["公開","承認"].sort());
      for(const row of audit){const event=row.after[1];assert.deepEqual([event.actor,event.document,event.revision],["reviewer",doc.id,ready.draft]);const index=indices.find(r=>r.after[1].event===event.id).after[1];assert.equal(index.id,event.trace.replaceAll("-","")+"/"+event.id.slice(2))}
      const before=document(a),after=document(b);assert.equal(after.sequence,before.sequence+1);assert.equal(before.published,old);assert.equal(after.published,ready.draft);assert.equal(after.draft,null);assert.equal(after.current_release.revision,ready.draft);assert.equal(after.access_epoch,before.access_epoch);assert.equal(outcome.published,ready.draft);
      const rev=selected(b,"rev",ready.draft);assert.equal(rev.status,"公開済み");assert.deepEqual(rev.votes,["reviewer"]);assert.deepEqual(rev.metadata,[tag.id]);
      const outbox=selected(b,"outbox",ready.draft);assert.equal(outbox.document,doc.id);assert.equal(outbox.id,ready.draft);assert.equal(d.find(r=>r.kind==="outbox").op,"C");
      assert.deepEqual(selected(b,"access",grant.id),selected(a,"access",grant.id));assert.deepEqual(a.objects,b.objects);assert.deepEqual(a.bodies,b.bodies);
    });
    await api(resource,rd,"GET",undefined,404);const visible=await api(resource,wr);assert.equal(visible.id,ready.draft);assert.equal(visible.sections[0].text,"承認される合成本文。");
    // A previously authorized writer loses project membership while the same confirmation is open.
    await opened();
    const revokedTitle="照合129所属失効後の未保存",revokedText="## 概要\n所属を失った後の送信は確定しない。";
    await page.locator("#title").fill(revokedTitle);await page.locator("#body").fill(revokedText);
    await button("公開申請へ").click();
    const confirmation=page.locator("#publication-submit");assert.equal(await confirmation.isVisible(),true);
    const beforeRevocation=snapshot(),membership=payload(beforeRevocation,"group",group.id);
    assert.ok(membership.leaders.includes("writer"));
    const revokedMembership=await api("groups/"+group.id,adm,"PUT",{
      kind:membership.kind,name:membership.name,parent:membership.parent,viewers:membership.viewers,
      steps:membership.steps,access_steps:membership.access_steps,auto_values:membership.auto_values,
      aliases:membership.aliases,keywords:membership.keywords,exclusions:membership.exclusions,
      leaders:membership.leaders.filter(subject=>subject!=="writer"),members:membership.members.filter(subject=>subject!=="writer"),
      expected:membership.generation,
    });
    assert.equal(revokedMembership.generation,membership.generation+1);
    assert.ok(!revokedMembership.leaders.includes("writer")&&!revokedMembership.members.includes("writer"));
    const afterRevocation=snapshot(),membershipDelta=deltaOf(beforeRevocation,afterRevocation);
    assert.deepEqual(membershipDelta.map(row=>[row.key,row.op]).sort(),[["group/"+group.id,"U"],["group/"+audience.id,"U"]].sort());
    assert.deepEqual(payload(afterRevocation,"group",group.id).leaders,["reviewer"]);
    assert.deepEqual(payload(afterRevocation,"group",audience.id),payload(beforeRevocation,"group",audience.id));
    assert.deepEqual(afterRevocation.selected,beforeRevocation.selected);
    assert.deepEqual(afterRevocation.objects,beforeRevocation.objects);
    assert.deepEqual(afterRevocation.bodies,beforeRevocation.bodies);
    assert.deepEqual(afterRevocation.invocations,beforeRevocation.invocations);
    assert.deepEqual(document(afterRevocation),document(beforeRevocation));
    assert.equal(document(afterRevocation).published,ready.draft);
    await action("writer-publication-revoked",page,async()=>{
      const got=response(page,"/revisions");
      await button("申請する").click();const reply=await got;
      assert.equal(reply.status(),403,"[writer-revoked-submit-403]");
      assert.equal(reply.request().postDataJSON().expected,document(afterRevocation).sequence);
      assert.deepEqual([reply.request().postDataJSON().title,reply.request().postDataJSON().sections],
        [revokedTitle,[{heading:"概要",text:"所属を失った後の送信は確定しない。"}]]);
      const denied=await reply.json();assert.deepEqual(denied,{detail:"この操作を行う権限がありません。"});
      await page.getByText(denied.detail,{exact:true}).waitFor();
      assert.equal(await confirmation.isVisible(),false);
      assert.deepEqual([await page.locator("#title").inputValue(),await page.locator("#body").inputValue()],[revokedTitle,revokedText]);
      assert.equal(await page.getByText("公開申請しました。",{exact:true}).count(),0);
      return denied;
    },(a,b,d)=>{
      assert.deepEqual(a,afterRevocation);
      unchanged(a,b,d);
      assert.deepEqual(a.bodies,b.bodies);
      assert.deepEqual(b,a,"[writer-revoked-submit-no-side-effects]");
    });
    const beforeDeniedRead=snapshot();
    const deniedRead=await api(resource+"?workspace=true",wr,"GET",undefined,403);
    assert.deepEqual(deniedRead,{detail:"この操作を行う権限がありません。"});
    assert.deepEqual(snapshot(),beforeDeniedRead,"[writer-revoked-read-no-side-effects]");
    await page.reload();
    await page.getByText("この作業版を開く権限がありません。",{exact:true}).waitFor();
    assert.equal(await page.locator("#title").count(),0);
    assert.equal(await page.getByRole("button",{name:"公開申請へ",exact:true}).count(),0);
    await page.waitForLoadState("networkidle");
    assert.deepEqual(snapshot(),beforeDeniedRead,"[writer-revoked-reopen-no-side-effects]");
    const stillVisible=await api(resource,rv);
    assert.deepEqual([stillVisible.id,stillVisible.sections],[visible.id,visible.sections],"[writer-revoked-original-public]");
    assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
    return Object.keys(expected).length;
  }finally{await fixture.close();await writer.close();await reviewer.close()}
};
