const assert = require("node:assert/strict");
const {mkdir} = require("node:fs/promises");
const {join} = require("node:path");

module.exports = async function suspension111(browser, portal, evidence,guideCapture) {
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const admin="browser-fixture", writer="editor-fixture", reader="reader-fixture";
  const targetToken="suspension-fixture", peerToken="suspension-peer-fixture", target="suspend-reviewer", peer="suspend-peer";
  const fixture=await browser.newContext(), screenshots=[];
  const contexts=[];
  const change={action:"利用停止",target};
  async function api(token,path,status,method="GET",data) {
    const reply=await fixture.request.fetch(new URL("api/"+path,portal).href,{method,data,headers:{Authorization:"Bearer "+token}});
    assert.equal(reply.status(),status,method+" "+path+" "+await reply.text());
    return reply.json();
  }
  async function capture(page,id) {
    if (!evidence) return;
    assert.doesNotMatch(await page.locator("body").innerText(),/Bearer\s+\S+|(?:suspension|browser|editor|reader)-fixture|[\w.+-]+@[\w.-]+\.[a-z]{2,}/i);
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    await mkdir(evidence,{recursive:true});
    await page.screenshot({path:join(evidence,id+".png"),animations:"disabled"});
    screenshots.push(id);
  }
  const initialPolicy=await api(admin,"approval-policy",200);
  const policyTerms={steps:initialPolicy.steps,access_steps:initialPolicy.access_steps,auto_values:initialPolicy.auto_values||[]};
  const isolate=!!guideCapture&&Object.values(policyTerms).some(items=>items.length);
  try {
    if(isolate) await api(admin,"approval-policy",200,"PUT",{steps:[],access_steps:[],auto_values:[],expected:initialPolicy.generation});
    const names={name:"合成同名",display_name:"同じ表示名"};
    for(const token of [targetToken,peerToken]) {
      const current=await api(token,"profile",200);
      await api(token,"profile",200,"PUT",{...names,expected:current.generation});
    }
    const enable={action:"付与",target};
    const enabling=await api(admin,"organization-changes/preview",200,"POST",enable);
    await api(admin,"organization-changes",200,"POST",{change:enable,receipt:enabling.receipt});
    const delegated=await api(admin,"groups",201,"POST",{
      kind:"部署",name:"合成・停止時の委任先",leaders:[target],members:["reader",peer],
    });
    const project=await api(admin,"groups",201,"POST",{
      kind:"プロジェクト",name:"合成・停止時の審査",leaders:["writer"],
    });
    async function revision(steps,accessSteps) {
      const doc=await api(writer,"documents",201,"POST",{project:project.id,steps,access_steps:accessSteps});
      const path="documents/"+doc.id;
      let revision=await api(writer,path+"/revisions",201,"POST",{
        title:"合成・停止前の版",expected:doc.sequence,sections:[{heading:"合成",text:"確認用本文"}],
      });
      if (revision.draft) {
        const work=await api(writer,path+"?workspace=true",200);
        if (work.progress.assignee==="管理者") revision=await api(admin,path+"/votes",200,"POST",{
          expected:revision.sequence,revision:revision.draft,accept:true,
        });
      }
      return {id:doc.id,path,revision};
    }
    const direct=await revision(["person/"+target,"person/"+peer],[]);
    assert.ok(direct.revision.draft);
    const accessDoc=await revision([],["delegate/"+delegated.id]);
    const approvedDoc=await revision([],["delegate/"+delegated.id]);
    async function apply(doc) {
      assert.ok(doc.revision.published);
      let grant=await api(reader,doc.path+"/access-requests",201,"POST");
      if (grant.steps[grant.votes.length]==="admin") grant=await api(admin,"access-requests/"+grant.id+"/votes",200,"POST",{
        expected:grant.generation,accept:true,
      });
      assert.equal(grant.steps[grant.votes.length],delegated.id);
      return grant;
    }
    const pending=await apply(accessDoc);
    const grant=await apply(approvedDoc);
    const approved=await api(targetToken,"access-requests/"+grant.id+"/votes",200,"POST",{expected:grant.generation,accept:true});
    assert.equal(approved.status,"承認済み");
    await api(reader,approvedDoc.path,200);
    let graphChecks=null;
    if(guideCapture){
      assert.equal((await api(admin,"me",200)).approval_graph_enabled,true);
      // ACCESS-047: shared unvoted stage remains eligible after one leader is stopped,
      // but an existing vote from the stopped actor invalidates later approval.
      const alternatives=await api(admin,"groups",201,"POST",{
        kind:"プロジェクト",name:"合成・停止後も残る審査者",leaders:[target,peer],members:[target,peer],
      });
      const remaining=[];
      for(const structured of [false,true]){
        const route=structured?[{id:"choice",assignee:alternatives.id}]:[alternatives.id];
        const publication=await revision(route,[]);
        const read=await revision([],route);
        const request=await api(reader,read.path+"/access-requests",201,"POST");
        assert.equal(request.status,"承認待ち");
        remaining.push({structured,publication,read,request});
      }
      const staleGraph=await revision([{id:"a",assignee:"person/"+target},
        {id:"b",assignee:"person/"+peer,after:["a"]}],[]);
      const graphVote=await api(targetToken,staleGraph.path+"/votes",200,"POST",{
        expected:staleGraph.revision.sequence,revision:staleGraph.revision.draft,accept:true,
        stage_id:staleGraph.id+"/a",
      });
      assert.ok(graphVote.draft&&!graphVote.published);
      const peerContext=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:900}});
      contexts.push(peerContext);
      await peerContext.addInitScript(t=>localStorage.setItem("access",t),peerToken);
      const stalePage=await peerContext.newPage();
      await stalePage.goto(portal+"#/workspace/"+staleGraph.id+"?revision="+graphVote.draft);
      await stalePage.locator("#publication-stage").selectOption(staleGraph.id+"/b");
      const staleApprove=stalePage.getByRole("button",{name:"この版を承認",exact:true});
      await staleApprove.waitFor();
      graphChecks={remaining,staleGraph,stalePage,staleApprove,peerContext,graphVote};
    }
    async function open(token,width,same) {
      const context=same||await browser.newContext({locale:"ja-JP",viewport:{width,height:900},extraHTTPHeaders:{"X-Test-Screen":"organization"}});
      if(!same) {
        contexts.push(context);
        // 合成ログインは共有ブラウザーストレージの初回だけ。再読込や別タブから失効済みトークンを復活させない。
        await context.addInitScript(t=>{
          const seeded="suspension-test-initial-login";
          if(localStorage.getItem(seeded)!=="1"){
            localStorage.setItem(seeded,"1");
            localStorage.setItem("access",t);
          }
        },token);
      }
      const page=await context.newPage();
      await page.goto(new URL("#/organization",portal).href);
      await page.getByRole("heading",{name:"組織",exact:true}).waitFor();
      return {page,context};
    }
    // 二つの既存タブを同じトークンに束縛する。
    const first=await open(targetToken,390), second=await open(targetToken,390,first.context);
    for(const {page} of [first,second]) {
      await page.getByRole("button",{name:"自分のプロフィールを確認",exact:true}).press("Enter");
      await page.locator("#my-display").waitFor();
      await page.locator("#my-display").fill("停止後に保存されない名前");
    }
    const operator=(await open(admin,1280)).page;
    await operator.getByText("組織と管理権限の変更",{exact:true}).press("Enter");
    await operator.locator("#change-action").selectOption("利用停止");
    await operator.locator("#change-target").fill(target);
    async function responseFor(page,action,path,status) {
      const received=page.waitForResponse(res=>new URL(res.url()).pathname==="/api/"+path && ["POST","PUT"].includes(res.request().method()));
      await action.press("Enter");
      const reply=await received;
      assert.equal(reply.status(),status,await reply.text());
      return reply.json();
    }
    const before=await responseFor(operator,operator.getByRole("button",{name:"影響範囲を確認",exact:true}),"organization-changes/preview",200);
    const panel=operator.getByRole("heading",{name:"管理変更の確認",exact:true}).locator("..");
    await panel.waitFor();
    assert.ok(before.documents.includes(direct.id),"[suspension-direct-impact] 所属外の直接担当");
    assert.ok(before.reviews.includes(direct.id));
    assert.ok(before.pending.includes(pending.id),"[suspension-delegated-impact] 委任担当の未処理申請");
    assert.ok(before.grants.includes(approved.id),"[suspension-grant-impact] 以前の承認済み閲覧権");
    assert.equal(before.admin_retained,"browser-user");
    await panel.getByText(new RegExp("^担当する公開審査 "+before.reviews.length+"件")).waitFor();
    await capture(operator,"111-suspension-impact");
    if(guideCapture) await guideCapture(operator,"100-suspension-impact",panel);
    // 画面を開いたまま対象者が第1段階を確定する。同じ文書IDでも状態が変わるので旧影響票を拒否する。
    const voted=await api(targetToken,direct.path+"/votes",200,"POST",{
      expected:direct.revision.sequence,revision:direct.revision.draft,accept:true,
    });
    assert.ok(voted.draft);
    const refreshed=operator.waitForResponse(res=>new URL(res.url()).pathname==="/api/organization-changes/preview"&&res.request().method()==="POST");
    await responseFor(operator,operator.getByRole("button",{name:"変更を確定",exact:true}),"organization-changes",409);
    const after=await (await refreshed).json();
    assert.notEqual(after.receipt,before.receipt);
    assert.ok(after.reviews.includes(direct.id));
    await operator.getByText("影響範囲が変わりました。最新の内容を確認してから確定してください。",{exact:true}).waitFor();
    await capture(operator,"111-suspension-stale-impact");
    const applied=await responseFor(operator,operator.getByRole("button",{name:"変更を確定",exact:true}),"organization-changes",200);
    assert.equal(applied.actor,"browser-user");assert.equal(applied.id,after.receipt);
    assert.deepEqual(applied.impact,after);
    await operator.getByText("管理変更を記録しました。",{exact:true}).waitFor();
    const again=await api(admin,"organization-changes",200,"POST",{change,receipt:after.receipt});
    assert.deepEqual(again,applied);
    assert.equal((await api(admin,"me",200)).admin,true);
    // 旧トークンを保持した1つ目のタブは実403で閉じ、別タブの旧操作も共有ストレージの失効で閉じる。
    let attempted=0;second.page.on("request",req=>{if(new URL(req.url()).pathname==="/api/profile"&&req.method()==="PUT")attempted++;});
    const denied=await responseFor(first.page,first.page.getByRole("button",{name:"プロフィールを保存",exact:true}),"profile",403);
    assert.equal(denied.detail,"このアカウントの利用は停止されています。");
    await first.page.getByRole("heading",{name:"文継にログイン",exact:true}).waitFor();
    assert.equal(await first.page.locator("#my-display").count(),0);
    await second.page.getByRole("heading",{name:"文継にログイン",exact:true}).waitFor();
    assert.equal(await second.page.getByRole("button",{name:"プロフィールを保存",exact:true}).count(),0);
    assert.equal(attempted,0);
    for(const {page} of [first,second]){
      assert.equal(await page.evaluate(()=>localStorage.getItem("access")),null,"[suspension-shared-token-removed]");
      // 再読込後も一度閉じた合成セッションを再注入しない。
      await page.reload();
      await page.getByRole("heading",{name:"文継にログイン",exact:true}).waitFor();
      assert.equal(await page.evaluate(()=>localStorage.getItem("access")),null,"[suspension-token-not-restored]");
      assert.equal(await page.locator("#my-display").count(),0);
    }
    assert.equal(attempted,0);
    await capture(first.page,"111-suspension-session");
    if(guideCapture) await guideCapture(first.page,"100-stopped-session",first.page.getByRole("heading",{name:"文継にログイン",exact:true}));
    await capture(second.page,"111-suspension-other-tab");
    const roster=await api(admin,"groups/"+delegated.id+"/members",200);
    assert.equal(roster.find(row=>row.subject===target).status,"利用停止");
    assert.equal(roster.find(row=>row.subject===peer).status,"有効");
    assert.deepEqual([roster.find(row=>row.subject===target).name,roster.find(row=>row.subject===peer).name],[names.name,names.name]);
    // 同じ氏名・表示名の停止者と有効な利用者を、実画面のIDと利用状態で区別する。
    const membership=operator.locator(".entry").filter({has:operator.getByText(delegated.name,{exact:true})});
    const membersRead=operator.waitForResponse(res=>new URL(res.url()).pathname==="/api/groups/"+delegated.id+"/members" && res.request().method()==="GET");
    await membership.getByRole("button",{name:"所属一覧",exact:true}).press("Enter");
    assert.equal((await membersRead).status(),200);
    const rosterTable=membership.getByRole("table",{name:"所属一覧",exact:true});
    await rosterTable.waitFor();
    assert.deepEqual(await rosterTable.getByRole("columnheader").allTextContents(),["所属区分","所属先","氏名","表示名","利用者ID","役割","利用状態"]);
    for(const [subject,role,status] of [[target,"リーダー","利用停止"],[peer,"メンバー","有効"]]){
      const row=rosterTable.getByRole("row").filter({has:operator.getByRole("cell",{name:subject,exact:true})});
      await row.waitFor();
      assert.deepEqual(await row.getByRole("cell").allTextContents(),["直接",delegated.name,names.name,names.display_name,subject,role,status]);
    }
    assert.equal((await api(peerToken,"profile",200)).display_name,names.display_name);
    const requests=await api(reader,"access-requests",200);
    for(const id of [pending.id,approved.id]) assert.equal(requests.find(row=>row.id===id).status,"再申請が必要");
    await api(reader,approvedDoc.path,404);
    await api(reader,accessDoc.path+"/access-requests",409,"POST");
    await api(peerToken,direct.path+"/votes",409,"POST",{expected:voted.sequence,revision:voted.draft,accept:true});
    await api(targetToken,"me",403);
    if(graphChecks){
      const {remaining,staleGraph,stalePage,staleApprove,peerContext}=graphChecks;
      // The old graph vote keeps its evidence, but cannot finish at the remaining stage.
      const staleDecision=stalePage.waitForResponse(res=>new URL(res.url()).pathname==="/api/"+staleGraph.path+"/votes");
      await staleApprove.click();
      assert.equal((await staleDecision).status(),409);
      assert.equal((await api(writer,staleGraph.path+"?workspace=true",200)).settings.published,null);
      // The group still contains another active, previously unvoted approver. Check both formats and channels.
      for(const {structured,publication,read,request} of remaining){
        const current=await api(peerToken,publication.path+"?workspace=true",200);
        const page=await peerContext.newPage();
        await page.goto(portal+"#/workspace/"+publication.id+"?revision="+current.id);
        const approve=page.getByRole("button",{name:"この版を承認",exact:true});
        await approve.waitFor();
        if(structured) await page.locator("#publication-stage").selectOption(publication.id+"/choice");
        if(structured && guideCapture) await guideCapture(page,"100-graph-remaining-approver",page.locator(".approval-graph").first());
        const proved=page.waitForResponse(res=>new URL(res.url()).pathname==="/api/"+publication.path+"/votes");
        await approve.press("Enter");
        const decision=await proved;
        assert.equal(decision.status(),200);
        assert.equal((await decision.json()).published,current.id);
        const accessPage=await peerContext.newPage();
        await accessPage.goto(portal+"#/requests/"+request.id);
        const accept=accessPage.getByRole("button",{name:"閲覧を承認",exact:true});
        await accept.waitFor();
        if(structured) await accessPage.locator("#access-stage-"+request.id).selectOption(read.id+"/choice");
        const final=accessPage.waitForResponse(res=>new URL(res.url()).pathname==="/api/access-requests/"+request.id+"/votes");
        await accept.press("Enter");
        assert.equal((await final).status(),200);
        assert.equal((await api(reader,read.path,200)).id,read.revision.published);
        await Promise.all([page.close(),accessPage.close()]);
      }
    }
    return screenshots;
  } finally {
    try{
      if(isolate){
        const policy=await api(admin,"approval-policy",200);
        await api(admin,"approval-policy",200,"PUT",{...policyTerms,expected:policy.generation});
      }
    }finally{
      await Promise.all(contexts.map(context=>context.close()));await fixture.close();
    }
  }
};

if(require.main===module) (async()=>{
  const browser=await require("playwright").chromium.launch();
  try{await module.exports(browser,"http://127.0.0.1:"+process.env.FUMITSUGI_TEST_PORT+"/",process.env.FUMITSUGI_SUSPENSION_EVIDENCE_DIR);}
  finally{await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
