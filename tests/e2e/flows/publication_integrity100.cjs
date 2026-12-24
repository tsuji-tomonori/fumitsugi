const assert=require("node:assert/strict");
const {execFileSync}=require("node:child_process");
const {submitPublication}=require("./publication145.cjs");

module.exports=async function integrity(browser,portal,guideCapture,python){
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const owner="editor-fixture", reviewer="reader-fixture-auditor", second="reader-fixture", admin="browser-fixture";
  const contexts=[];
  try {
    async function actor(token){
      const context=await browser.newContext({locale:"ja-JP"});
      contexts.push(context);
      await context.addInitScript(t=>localStorage.setItem("access",t),token);
      return context;
    }
    const writer=await actor(owner), lead=await actor(reviewer), last=await actor(second), operator=await actor(admin);
    async function api(context,path,code,data,method=data?"POST":"GET"){
      const response=await context.request.fetch(portal+"api/"+path,{method,data,
        headers:{Authorization:"Bearer "+new Map([[writer,owner],[lead,reviewer],[last,second],[operator,admin]]).get(context)}});
      assert.equal(response.status(),code,path+" "+await response.text());
      return response.json();
    }
    const group=(name,leaders,members=[])=>api(writer,"groups",201,{name,kind:"プロジェクト",leaders,members});
    const team=await group("改訂整合性の班",["writer","usage-auditor","reader"]);
    const approvers=await group("第二段審査の班",["writer","reader"]);
    const resource=doc=>"documents/"+doc.id;
    const title="版整合性の手順（合成）";
    const revise=(doc,text,context=writer)=>api(context,resource(doc)+"/revisions",201,
      {expected:doc.sequence,title,sections:[{heading:"旧版",text}]});
    const vote=(doc,context)=>api(context,resource(doc)+"/votes",200,{revision:doc.draft,expected:doc.sequence,accept:true});
    const open=async(context,doc,revision)=>{
      const page=await context.newPage();
      await page.goto(portal+"#/workspace/"+doc.id+(revision?"?revision="+revision:""));
      return page;
    };
    // Actual old revision vs new submission, not a repeat vote on a published version.
    const fresh=await api(writer,"documents",201,{project:team.id,steps:[team.id,approvers.id]});
    const draft=await revise(fresh,"最初の申請版");
    const stale=await open(lead,draft,draft.draft);
    const approve=page=>page.getByRole("button",{name:"この版を承認",exact:true});
    await approve(stale).waitFor();
    const intermediate=await vote(draft,lead);
    const previous=intermediate.draft;
    const replacement=await revise(intermediate,"変更された申請版");
    assert.notEqual(previous,replacement.draft);
    const rejected=stale.waitForResponse(r=>new URL(r.url()).pathname==="/api/"+resource(draft)+"/votes");
    await approve(stale).click();
    const result=await rejected;
    assert.equal(result.status(),409);
    assert.equal(result.request().postDataJSON().revision,previous);
    const notice=stale.getByText("他の担当者が更新しました。最新の承認状況を表示しました。",{exact:true});
    await notice.waitFor();
    if(guideCapture) await guideCapture(stale,"100-revision-conflict",notice);
    const after=await api(writer,resource(draft)+"?workspace=true",200);
    assert.equal(after.id,replacement.draft);
    assert.equal(after.settings.published,null);
    assert.equal(after.settings.sequence,replacement.sequence);
    await stale.close();

    // New and legacy publication share one synthetic document; verify immutable legacy bytes.
    const base=await api(writer,"documents",201,{project:team.id});
    const published=await revise(base,"従来の本文");
    const hash=action=>execFileSync(python,["-m","tests.e2e.legacy_revision100",action,base.id,published.published],{encoding:"utf8"}).trim();
    const original=hash("prepare");
    const editor=await open(writer,base);
    const body=editor.locator("#body");
    await body.waitFor();
    assert.ok((await body.inputValue()).includes("従来の本文"));
    const pinned=await api(writer,resource(base)+"?revision="+published.published,200);
    assert.deepEqual(pinned.attachments,[]);
    assert.deepEqual(pinned.metadata,{});
    if(guideCapture) await guideCapture(editor,"100-legacy-revision",body);
    // Oversized body: a submitted revision must fail, preserve old version, then correct.
    const oversized=[1,2,3].map(n=>"## 節"+n+"\n"+"あ".repeat(8000)).join("\n\n");
    await body.fill(oversized);
    const writes=[];
    editor.on("request",request=>{
      if(request.method()==="POST"&&new URL(request.url()).pathname==="/api/"+resource(base)+"/revisions") writes.push(request);
    });
    await editor.getByRole("button",{name:/^(公開申請へ|公開へ)$/}).click();
    const invalid=editor.locator("#validation-for-body").getByText("本文は50,000バイト以内です。",{exact:true});
    await invalid.waitFor();
    assert.equal(await body.inputValue(),oversized);
    assert.deepEqual(writes,[],"公開前の上限違反は通信しない");
    assert.equal((await api(writer,resource(base),200)).id,published.published);
    if(guideCapture) await guideCapture(editor,"100-revision-body-limit",invalid);
    await body.fill("## 旧版\n新しい本文");
    const updated=editor.waitForResponse(r=>new URL(r.url()).pathname==="/api/"+resource(base)+"/revisions"&&r.request().method()==="POST");
    await submitPublication(editor);
    const saved=await updated;
    assert.equal(saved.status(),201);
    const current=await api(writer,resource(base),200);
    assert.equal(current.number,pinned.number+1);
    assert.equal(current.sections[0].text,"新しい本文");
    assert.equal(hash("verify"),original,"旧オブジェクトは変更しない");
    await editor.close();

    // Revoking a real administrator's role after an accepted first stage must block the second stage.
    const profile=await api(lead,"profile",200);
    await api(lead,"profile",200,{expected:profile.generation,name:"合成審査者",display_name:"合成審査者"},"PUT");
    async function role(action){
      const change={action,target:"usage-auditor"};
      const impact=await api(operator,"organization-changes/preview",200,change);
      await api(operator,"organization-changes",200,{change,receipt:impact.receipt});
    }
    const beforeRole=(await api(lead,"me",200)).admin;
    assert.equal(beforeRole,false);
    await role("付与");
    try {
      const first=await api(writer,"documents",201,{project:team.id,steps:["admin","project_leader"]});
      const submitted=await revise(first,"二段承認の対象");
      const voted=await vote(submitted,lead);
      assert.equal(voted.published,null);
      const pending=await open(last,voted,voted.draft);
      await approve(pending).waitFor();
      await role("剥奪");
      const denied=pending.waitForResponse(r=>new URL(r.url()).pathname==="/api/"+resource(voted)+"/votes");
      await approve(pending).click();
      const result=await denied;
      assert.equal(result.status(),409);
      assert.match((await result.json()).detail,/承認者が変更/);
      const stopped=pending.getByText("他の担当者が更新しました。最新の承認状況を表示しました。",{exact:true});
      await stopped.waitFor();
      const state=await api(writer,resource(voted)+"?workspace=true",200);
      assert.equal(state.settings.published,null);
      assert.equal(state.settings.sequence,voted.sequence);
      assert.equal(state.id,voted.draft);
      if(guideCapture) await guideCapture(pending,"100-removed-approver",stopped);
      await pending.close();
    }finally{
      if((await api(lead,"me",200)).admin) await role("剥奪");
    }
  }finally{await Promise.all(contexts.map(c=>c.close()));}
};
