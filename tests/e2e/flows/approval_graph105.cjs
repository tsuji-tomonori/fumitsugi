const assert = require("node:assert/strict");

module.exports = async function approvalGraph(browser, portal, captureOn, {widths=[1280,390]} = {}) {
  assert.equal(new URL(portal).hostname, "127.0.0.1");
  const context = await browser.newContext();
  const owner = "browser-fixture", reviewer = "review-fixture", writer = "editor-fixture", reader = "reader-fixture";
  async function api(path, method="GET", data, actor=owner, expected) {
    const res = await context.request.fetch(new URL("api/"+path,portal).href,
      {method,data,headers:{Authorization:"Bearer "+actor}});
    assert.equal(expected ? res.status() : res.ok(), expected || true, path+" "+res.status());
    return res.json();
  }
  async function actorPage(token, href, width) {
    const ctx = await browser.newContext({locale:"ja-JP",viewport:{width,height:900}});
    const page = await ctx.newPage();
    await page.addInitScript(value=>localStorage.setItem("access",value),token);
    await page.goto(new URL(href,portal).href);
    return {ctx,page};
  }
  const policy=await api("approval-policy");
  try {
    assert.equal((await api("me")).approval_graph_enabled,true,"合成試験サーバーの明示的機能有効化");
    await api("approval-policy","PUT",{expected:policy.generation,steps:[],access_steps:[],auto_values:[]});
    const project=await api("groups","POST",{kind:"プロジェクト",name:"合成・並列承認",leaders:["browser-user"],members:["reviewer","writer"]});
    const exclusion=await api("groups","POST",{kind:"部署",name:"合成・条件外",leaders:["reader"]});
    const boundGroups=[];
    for(let i=0;i<33;i++) {
      const group=await api("groups","POST",{kind:"部署",name:"合成・条件数の境界 "+i,leaders:["browser-user"]});
      boundGroups.push(group.id);
    }
    for (const width of widths) {
      const doc=await api("documents","POST",{project:project.id});
      const path="documents/"+doc.id;
      const content=(text)=>({title:"並列判断の合成文書 "+width,sections:[{heading:"手順",text}]});
      const base=await api(path+"/revisions","POST",{expected:doc.sequence,...content("旧版の説明")});
      const order = "step-order";
      const {ctx,page}=await actorPage(owner,"#/workspace/"+doc.id,width);
      let configured;
      try {
        const settings=page.locator("#document-settings");
        await settings.locator("summary").press("Enter");
        const legacy=settings.locator("#"+order);
        await legacy.fill("person/reviewer");
        await settings.locator("#"+order+"-mode").selectOption("graph");
        const rows=settings.locator("#"+order+"-graph-rows fieldset");
        await rows.first().locator('[data-graph-field="assignee"]').waitFor();
        assert.equal(await rows.first().locator('[data-graph-field="assignee"]').inputValue(),"person/reviewer");
        const add=settings.locator("#"+order+"-add-stage");
        await add.press("Enter");
        await add.press("Enter");
        assert.equal(await rows.count(),3);
        const field=(n,name)=>rows.nth(n).locator('[data-graph-field="'+name+'"]');
        await field(1,"assignee").fill("person/writer");
        await field(1,"when_any").fill(project.id);
        await field(1,"unless_any").fill(exclusion.id);
        await field(2,"assignee").fill("person/reviewer");
        await field(2,"after").fill("s1 s2");
        const diagram=settings.locator("#"+order+"-diagram");
        await diagram.locator('[data-stage-id="s2"]').press("Enter");
        assert.equal(await field(1,"id").evaluate(el=>el===document.activeElement),true,"図からキーボードで段階を編集");
        assert.equal(await diagram.locator(".approval-graph-lane").first().locator("button").count(),2);
        await field(0,"after").fill("s3");
        await settings.locator("#"+order+"-graph-error").getByText(/循環/).waitFor();
        const writes=[];
        page.on("request",req=>{if(req.method()==="PUT"&&new URL(req.url()).pathname==="/api/"+path+"/settings")writes.push(req.postDataJSON());});
        await settings.getByRole("button",{name:"条件を更新"}).press("Enter");
        assert.deepEqual(writes,[],"不正な循環は保存要求を送らない");
        await field(0,"after").fill("");
        await field(1,"assignee").fill("unknown-group");
        await settings.locator("#"+order+"-graph-error").getByText(/不明な承認担当/).waitFor();
        await field(1,"assignee").fill("person/unregistered-user");
        const denied=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/"+path+"/approval-preview");
        await settings.getByRole("button",{name:"条件を更新"}).press("Enter");
        assert.equal((await denied).status(),422);
        await page.locator("#operation-status").getByText(/所属先に登録されている/).waitFor();
        assert.equal(await field(1,"assignee").inputValue(),"person/unregistered-user");
        assert.deepEqual(writes,[],"不明な個人は保存前の試行で拒否される");
        await field(1,"assignee").fill("person/writer");
        await field(1,"unless_any").fill(project.id);
        await settings.locator("#"+order+"-graph-error").getByText(/適用条件が成立しません/).waitFor();
        await field(1,"unless_any").fill(exclusion.id);
        assert.equal(await settings.locator("#"+order+"-graph-error").innerText(),"");
        await require("./graph_input_bounds115.cjs")(page,settings,order,settings.getByRole("button",{name:"条件を更新"}),boundGroups);
        const access="access-order";
        await settings.locator("#"+access+"-mode").selectOption("graph");
        await settings.locator("#"+access+"-add-stage").press("Enter");
        await settings.locator("#"+access+"-add-stage").press("Enter");
        const accessRows=settings.locator("#"+access+"-graph-rows fieldset");
        await accessRows.nth(0).locator('[data-graph-field="assignee"]').fill("person/reviewer");
        await accessRows.nth(1).locator('[data-graph-field="assignee"]').fill("person/writer");
        if(width===1280) await require("./graph_input_bounds115.cjs")(page,settings,access,settings.getByRole("button",{name:"条件を更新"}),boundGroups,true);
        const trial=page.getByText("承認経路の試行",{exact:true});
        await trial.press("Enter");
        const result=page.locator("#approval-preview-result");
        const preview=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/"+path+"/approval-preview");
        await page.getByRole("button",{name:"保存せず承認経路を試行",exact:true}).press("Enter");
        const observed=await preview;
        assert.equal(observed.status(),200);
        const applied=await observed.json();
        assert.deepEqual(applied.candidate.publication_graph.map(s=>[s.id.split("/").at(-1),s.after.map(i=>i.split("/").at(-1))]),[["s1",[]],["s2",[]],["s3",["s1","s2"]]]);
        await result.getByText("次回申請（未保存の条件）・公開：",{exact:true}).waitFor();
        assert.deepEqual(writes,[]);
        assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
        if(captureOn) { if(width===1280) await captureOn(page,"105-graph-edit-1280",diagram); else await captureOn(page,"105-graph-edit-390",diagram); }
        const preflight=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/"+path+"/approval-preview");
        const saved=page.waitForResponse(r=>r.request().method()==="PUT"&&new URL(r.url()).pathname==="/api/"+path+"/settings");
        await settings.getByRole("button",{name:"条件を更新"}).press("Enter");
        const savedResponse=await saved;
        const checked=await preflight;
        assert.equal(checked.status(),200);
        assert.deepEqual(checked.request().postDataJSON().settings,savedResponse.request().postDataJSON(),"[approval-preflight-settings]");
        assert.equal(savedResponse.status(),200);
        configured=await savedResponse.json();
        assert.equal(writes.length,1);
        assert.equal(configured.steps.length,3);
        assert.equal(configured.access_steps.length,2);
        const readback=await api(path+"?workspace=true");
        assert.deepEqual(readback.settings.steps,configured.steps);
        if(width===1280){
          // 実APIの保存結果は変更せず、無効化されたクライアント表示を独立に確認する。
          const identities=new Map();
          await page.route(url=>url.pathname==="/api/me",async route=>{
            const query=new URL(route.request().url()).search;
            const actual=await route.fetch();
            assert.equal(actual.status(),200);
            const data=await actual.json();
            assert.equal(data.approval_graph_enabled,true);
            assert.equal(data.subject,"browser-user");
            if(query==="?catalog=true") assert.equal(data.catalog_paging,true);
            delete data.approval_graph_enabled;
            identities.set(query,data);
            await route.fulfill({response:actual,json:data});
          });
          // 起動時と一覧の能力照会の両方を通過し、後者が本人情報を再設定した後の画面を検査する。
          const catalogIdentity=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/me"&&new URL(r.url()).search==="?catalog=true");
          await page.reload();
          const effective=await catalogIdentity;
          assert.equal(effective.status(),200);
          assert.deepEqual(await effective.json(),identities.get("?catalog=true"));
          assert.ok(identities.has("")&&identities.has("?catalog=true"));
          assert.equal(identities.get("").approval_graph_enabled,undefined);
          assert.equal(identities.get("?catalog=true").approval_graph_enabled,undefined);
          await settings.locator("summary").press("Enter");
          const notice=settings.getByText("並列承認は現在設定できません。保存済みの経路は変更しません。",{exact:true});
          await notice.nth(1).waitFor();
          assert.equal(await notice.count(),2);
          const readOnly=require("./graph_input_bounds115.cjs").readOnly;
          await readOnly(settings,order,configured.steps);
          await readOnly(settings,access,configured.access_steps);
          const after=await api(path+"?workspace=true");
          assert.deepEqual(after.settings,readback.settings,"[graph-disabled-no-write]");
          assert.equal(writes.length,1);
        }
      } finally { await ctx.close(); }

      const proposal=await api(path+"/revisions","POST",{expected:configured.sequence,...content("新版の説明")});
      assert.equal(proposal.published,base.published);
      for (const [token,stage,index] of [[writer,"s2",0],[reviewer,"s1",1],[reviewer,"s3",2]]) {
        const {ctx,page}=await actorPage(token,"#/workspace/"+doc.id+"?revision="+proposal.draft,width);
        try {
          const selection=page.locator("#publication-stage");
          await selection.waitFor();
          const choices=await selection.locator("option").evaluateAll(options=>options.map(o=>o.value).filter(Boolean));
          assert.deepEqual(choices,[doc.id+"/"+stage],"担当・先行段階が一致する候補だけ");
          await selection.selectOption(doc.id+"/"+stage);
          if(index===0) await require("./stage_selection_cancel115.cjs")(
            page,selection,doc.id+"/"+stage,choices,()=>api(path+"?workspace=true"),"/api/"+path+"/votes");
          if(index===0 && captureOn) { if(width===1280) await captureOn(page,"105-graph-progress-1280",page.locator(".approval-graph").first()); else await captureOn(page,"105-graph-progress-390",page.locator(".approval-graph").first()); }
          const response=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/"+path+"/votes");
          await page.getByRole("button",{name:"この版を承認",exact:true}).press("Enter");
          const verified=await response;
          assert.equal(verified.status(),200);
          assert.equal(verified.request().postDataJSON().stage_id,doc.id+"/"+stage);
          assert.equal((await verified.json()).published,index===2?proposal.draft:base.published);
        } finally { await ctx.close(); }
      }
      const request=await api(path+"/access-requests","POST",{},reader);
      for(const [token,stage] of [[writer,"s2"],[reviewer,"s1"]]) {
        const {ctx,page}=await actorPage(token,"#/requests/"+request.id,width);
        try {
          const selection=page.locator("#access-stage-"+request.id);
          await selection.selectOption(doc.id+"/"+stage);
          if(stage==="s2") await require("./stage_selection_cancel115.cjs")(
            page,selection,doc.id+"/"+stage,[doc.id+"/"+stage],
            async()=> (await api("access-requests","GET",undefined,token)).find(item=>item.id===request.id),
            "/api/access-requests/"+request.id+"/votes");
          if(stage==="s2" && captureOn) { if(width===1280) await captureOn(page,"105-graph-access-1280",page.locator(".approval-graph").first()); else await captureOn(page,"105-graph-access-390",page.locator(".approval-graph").first()); }
          const response=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/access-requests/"+request.id+"/votes");
          await page.getByRole("button",{name:"閲覧を承認",exact:true}).press("Enter");
          const verified=await response;
          assert.equal(verified.status(),200);
          assert.equal(verified.request().postDataJSON().stage_id,doc.id+"/"+stage);
          assert.equal((await verified.json()).status,stage==="s1"?"承認済み":"承認待ち");
        } finally { await ctx.close(); }
      }
      assert.equal((await api(path,"GET",undefined,reader)).id,proposal.draft);
    }
  } finally {
    const current=await api("approval-policy");
    await api("approval-policy","PUT",{
      expected:current.generation,steps:policy.steps,access_steps:policy.access_steps,auto_values:policy.auto_values||[],
    });
    await context.close();
  }
};
