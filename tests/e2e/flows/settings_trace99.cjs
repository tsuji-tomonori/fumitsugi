const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const {execFileSync}=require("node:child_process");

module.exports=async function settingsTrace99(browser,origin){
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const python=process.env.FUMITSUGI_BROWSER_PYTHON||path.resolve(process.env.VIRTUAL_ENV||".venv","bin/python");
  const snapshot=()=>JSON.parse(execFileSync(python,["-m","tests.e2e.trace99_snapshot"],{encoding:"utf8",maxBuffer:32*1024*1024}));
  const contract=JSON.parse(execFileSync(python,["-c","import json; from packages.tools.testing.settings_actions99 import ACTIONS,delta_for; print(json.dumps({k:{'requests':list(v.elements()),'delta':delta_for(k)} for k,v in ACTIONS.items() if not k.startswith('profile-')}))"],{encoding:"utf8"}));
  const fixture=await browser.newContext(), context=await browser.newContext({locale:"ja-JP"});
  const token="browser-fixture", field="trace99-config", fieldLabel="照合99項目";
  async function api(resource,method="GET",body,status=200,actor=token){
    const response=await fixture.request.fetch(origin+"api/"+resource,{method,data:body,headers:{Authorization:"Bearer "+actor,"X-Test-Screen":"fixture"}});
    assert.equal(response.status(),status,resource+" "+await response.text());
    return response.json();
  }
  let originalPolicy,adminRevoked=false;
  async function adminRole(action){
    const change={action,target:"browser-user"};
    const preview=await api("organization-changes/preview","POST",change,200,"review-fixture");
    return api("organization-changes","POST",{change,receipt:preview.receipt},200,"review-fixture");
  }
  try{
    originalPolicy=await api("approval-policy");
    const terms=policy=>({steps:policy.steps,access_steps:policy.access_steps,auto_values:policy.auto_values??[]});
    const base=await api("approval-policy","PUT",{...terms(originalPolicy),expected:originalPolicy.generation});
    async function createGroup(name,members=[]){
      return api("groups","POST",{kind:"部署",name,leaders:["browser-user"],members},201);
    }
    const rosterMembers=Array.from({length:21},(_,i)=>"trace99-roster-"+String(i+1).padStart(2,"0"));
    const rosterGroup=await createGroup("照合99名簿専用",rosterMembers);
    const deletable=await createGroup("照合99削除専用");
    const command={action:"削除",target:deletable.id};
    if(!snapshot().rows["governance/administrators"]){
      const warm=await createGroup("照合99排他準備");
      const change={action:"削除",target:warm.id};
      const impact=await api("organization-changes/preview","POST",change);
      await api("organization-changes","POST",{change,receipt:impact.receipt});
    }
    await context.addInitScript(({token,allowedOrigin})=>{
      if(location.origin!==allowedOrigin||window.top!==window)return;
      localStorage.setItem("access",token);
      const original=window.fetch.bind(window);
      window.fetch=(input,init)=>{
        const url=new URL(input instanceof Request?input.url:input,location.href);
        if(url.origin!==location.origin||!url.pathname.startsWith("/api/"))return original(input,init);
        const headers=new Headers(init?.headers??(input instanceof Request?input.headers:{}));
        headers.set("X-Test-Screen",(location.hash.match(/^#\/([a-z-]+)/)||[])[1]||"initial");
        const action=sessionStorage.getItem("trace99-settings");
        if(action)headers.set("X-Test-Action",action);
        return original(input,{...init,headers});
      };
    },{token,allowedOrigin:new URL(origin).origin});
    const page=await context.newPage();
    page.setDefaultTimeout(20000);
    const button=name=>page.getByRole("button",{name,exact:true});
    const sortRows=rows=>rows.map(r=>JSON.stringify(r)).sort();
    const records=(state,key)=>state.rows[key];
    const changes=(a,b)=>[...new Set([...Object.keys(a.rows),...Object.keys(b.rows)])]
      .filter(key=>JSON.stringify(a.rows[key])!==JSON.stringify(b.rows[key])).map(key=>({
        key,kind:key.split("/")[0],op:a.rows[key]?b.rows[key]?"U":"D":"C",before:a.rows[key],after:b.rows[key],
      }));
    async function action(name,perform,verify=()=>{}){
      await page.waitForLoadState("networkidle");
      const before=snapshot(), requests=new Map();
      const start=r=>{if(new URL(r.url()).origin===new URL(origin).origin&&new URL(r.url()).pathname.startsWith("/api/"))requests.set(r,null)};
      const finish=r=>{if(requests.has(r.request()))requests.set(r.request(),r)};
      await page.evaluate(name=>sessionStorage.setItem("trace99-settings",name),name);
      page.on("request",start);page.on("response",finish);
      let actual,after,delta,result;
      try{
        result=await perform();
        await page.waitForLoadState("networkidle");
        actual=[...requests].map(([req,res])=>{
          assert.ok(res,name+" 応答なし");assert.equal(req.headers()["x-test-action"],name);
          const url=new URL(req.url());
          return [req.method(),url.pathname.replace(rosterGroup.id,"{key}").replace(field,"{key}"),res.status(),url.search.slice(1)];
        });
        assert.deepEqual(sortRows(actual),sortRows(contract[name].requests),name+" 通信区間");
        after=snapshot();delta=changes(before,after);
        assert.deepEqual(delta.map(d=>d.op+" "+d.kind).sort(),contract[name].delta,name+" 確定行");
        assert.deepEqual(after.objects,before.objects,name+" 原本不変");
        assert.deepEqual(after.invocations,before.invocations);
      }finally{
        page.off("request",start);page.off("response",finish);
        await page.evaluate(()=>sessionStorage.removeItem("trace99-settings"));
      }
      await verify(before,after,delta,result);
      fs.appendFileSync("build/evidence/browser.jsonl",JSON.stringify({action:name,requests:actual,storage_checked:true,delta:contract[name].delta,readback:true})+"\n");
    }
    function wait(method,resource,status){
      return page.waitForResponse(r=>r.request().method()===method&&new URL(r.url()).pathname==="/api/"+resource&&r.status()===status);
    }
    const heading=name=>page.getByRole("heading",{level:1,name,exact:true});
    await page.goto(origin+"#/organization");
    await heading("組織").waitFor({timeout:60000});
    const entry=page.locator(".entry").filter({has:page.getByText(rosterGroup.name,{exact:true})});
    const roster=entry.getByRole("table",{name:"所属一覧"});
    const subjects=["browser-user",...rosterMembers].sort();
    async function rosterPage(label,offset){
      const promise=wait("GET","groups/"+rosterGroup.id+"/members",200);
      await entry.getByRole("button",{name:label,exact:true}).press("Enter");
      const reply=await promise, rows=await reply.json();
      assert.equal(new URL(reply.url()).search,"?offset="+offset+"&limit=21");
      assert.deepEqual(rows.map(r=>r.subject),subjects.slice(offset,offset+21));
      for(const row of rows) assert.deepEqual([row.group,row.source,row.membership,row.role],[rosterGroup.id,rosterGroup.name,"直接",row.subject==="browser-user"?"リーダー":"メンバー"]);
      const visible=subjects.slice(offset,offset+20);
      await roster.getByRole("cell",{name:visible[0],exact:true}).waitFor();
      assert.deepEqual(await roster.locator("tbody tr td:nth-child(5)").allTextContents(),visible);
    }
    await action("roster-first",()=>rosterPage("所属一覧",0));
    await action("roster-next",()=>rosterPage("名簿の次へ",20));
    // 別の利用者が所属一覧を直接呼んでも、合成名簿は閲覧できない。
    await api("groups/"+rosterGroup.id+"/members?offset=0&limit=21","GET",undefined,404,"reader-fixture");
    await page.goto(origin+"#/settings");
    await heading("メタデータ・承認設定").waitFor({timeout:60000});
    async function saveField(label,visibility,expected,status=200){
      await page.locator("#field-label").fill(label);
      await page.locator("#field-scope").selectOption(visibility);
      const reply=wait("PUT","metadata/"+field,status);
      await button("項目を保存").press("Enter");
      const response=await reply;
      assert.deepEqual(response.request().postDataJSON(),{label,visibility,expected});
      if(status===409){
        await page.getByRole("alert").waitFor();
        assert.equal(await page.locator("#field-label").inputValue(),label);
      }else await button(label+"を設定").waitFor();
      return response.json();
    }
    const fieldKey="field/"+field;
    async function verifyField(a,b,d,result){
      assert.equal(d[0].key,fieldKey);
      assert.deepEqual(b.rows[fieldKey],[(a.rows[fieldKey]?.[0]??0)+1,result]);
      const readback=(await api("metadata")).find(row=>row.id===field);
      assert.deepEqual(readback,result);
    }
    await button("メタデータ項目を追加").press("Enter");
    await page.locator("#field-key").fill(field);
    await action("field-create",()=>saveField(fieldLabel,"全員",0),verifyField);
    await button(fieldLabel+"を設定").press("Enter");
    const prior=records(snapshot(),fieldKey)[1];
    const winner=await api("metadata/"+field,"PUT",{label:fieldLabel+"・更新",visibility:"所属者",expected:prior.generation});
    await action("field-stale",()=>saveField(fieldLabel+"・古い更新","全員",prior.generation,409),
      async()=>assert.deepEqual((await api("metadata")).find(row=>row.id===field),winner));
    page.once("dialog",dialog=>dialog.accept());await page.reload();
    await button(winner.label+"を設定").press("Enter");
    await action("field-update",()=>saveField(fieldLabel+"・確定","所属者と上長",winner.generation),verifyField);
    await page.getByText("全体の承認経路",{exact:true}).press("Enter");
    await page.locator("#publish-order").fill("admin");
    await page.locator("#read-order").fill("project_leader");
    await action("policy-save",async()=>{
      const reply=wait("PUT","approval-policy",200);
      await button("全体の経路を保存").press("Enter");
      const response=await reply;
      assert.deepEqual(response.request().postDataJSON(),{steps:["admin"],access_steps:["project_leader"],auto_values:[],expected:base.generation});
      const saved=await response.json();
      await page.getByText("全体の承認経路を保存しました。",{exact:true}).waitFor();
      return saved;
    },async(a,b,d,saved)=>{
      assert.equal(d[0].key,"policy/workflow");
      assert.deepEqual(b.rows[d[0].key],[a.rows[d[0].key][0]+1,saved]);
      assert.deepEqual(await api("approval-policy"),saved);
    });
    await page.goto(origin+"#/organization");
    await heading("組織").waitFor();
    const groupEntry=page.locator(".entry").filter({has:page.getByText(deletable.name,{exact:true})});
    let impact;
    async function preview(target=deletable){
      await page.getByText("組織と管理権限の変更",{exact:true}).press("Enter");
      await page.locator("#change-action").selectOption("削除");
      await page.locator("#change-target").fill(target.id);
      const reply=wait("POST","organization-changes/preview",200);
      await button("影響範囲を確認").press("Enter");
      const response=await reply;
      assert.deepEqual(response.request().postDataJSON(),{action:"削除",target:target.id});
      impact=await response.json();
      assert.deepEqual([impact.groups,impact.documents,impact.references,impact.generation],[[],[],0,target.generation]);
      await page.getByRole("heading",{name:"管理変更の確認",exact:true}).waitFor();
      await page.getByText("設定・規程からの参照 0件",{exact:true}).waitFor();
    }
    // 入力の準備は区間外でも通信がない。確認操作を区間に含める。
    await action("org-preview",preview);
    await action("org-cancel",async()=>{
      await button("変更を取り消す").press("Enter");
      await groupEntry.waitFor();
      await page.getByText("組織と管理権限の変更",{exact:true}).waitFor();
    });
    await preview();
    const oldImpact=impact;
    // Make the confirmation stale through a separate real API request, outside the measured interval.
    const updated=await api("groups/"+deletable.id,"PUT",{
      kind:deletable.kind,name:deletable.name,parent:deletable.parent,leaders:deletable.leaders,
      members:["trace99-stale-member"],viewers:deletable.viewers,steps:deletable.steps,
      access_steps:deletable.access_steps,auto_values:deletable.auto_values??[],expected:deletable.generation
    });
    assert.equal(updated.generation,oldImpact.generation+1);
    await action("org-stale-confirm",async()=>{
      const refused=wait("POST","organization-changes",409),reload=wait("POST","organization-changes/preview",200);
      await button("変更を確定").press("Enter");
      const rejected=await refused;
      assert.deepEqual(rejected.request().postDataJSON(),{change:command,receipt:oldImpact.receipt});
      assert.deepEqual(await rejected.json(),{detail:"影響範囲が変わりました。再確認してください。"});
      const refreshed=await reload;assert.deepEqual(refreshed.request().postDataJSON(),command);
      impact=await refreshed.json();
      assert.notEqual(impact.receipt,oldImpact.receipt);
      assert.deepEqual([impact.generation,impact.groups,impact.documents,impact.references],[updated.generation,[],[],0]);
      await page.getByText("影響範囲が変わりました。最新の内容を確認してから確定してください。",{exact:true}).waitFor();
      await page.getByRole("heading",{name:"管理変更の確認",exact:true}).waitFor();
      assert.equal(await button("変更を確定").isEnabled(),true);
    },async(a,b)=>{
      assert.deepEqual(b,a,"[org-stale-physical-all-rows-unchanged]");
      assert.equal(b.rows["org-audit/"+oldImpact.receipt],undefined);
      assert.equal(b.rows["org-audit/"+impact.receipt],undefined);
      assert.deepEqual(b.rows["group/"+deletable.id][1],updated);
      const current=(await api("groups")).find(g=>g.id===deletable.id);
      assert.equal(current.generation,updated.generation);assert.deepEqual(current.members,updated.members);
    });
    await action("org-confirm",async()=>{
      const reply=wait("POST","organization-changes",200);
      await button("変更を確定").press("Enter");
      const response=await reply;
      assert.deepEqual(response.request().postDataJSON(),{change:command,receipt:impact.receipt});
      const saved=await response.json();
      await page.getByText("管理変更を記録しました。",{exact:true}).waitFor();
      await groupEntry.waitFor({state:"detached"});
      return saved;
    },async(a,b,d,saved)=>{
      const id=impact.receipt;
      assert.equal(b.rows["group/"+deletable.id],undefined);
      assert.deepEqual(b.rows["org-audit/"+id],[1,saved]);
      assert.deepEqual(saved.command,{...command,parent:null});
      assert.deepEqual(saved.impact,impact);
      assert.equal(saved.actor,"browser-user");
      const gov="governance/administrators";
      assert.deepEqual(b.rows[gov],[a.rows[gov][0]+1,a.rows[gov][1]]);
      assert.ok(!(await api("groups")).some(g=>g.id===deletable.id));
      assert.ok((await api("groups")).some(g=>g.id===rosterGroup.id));
    });
    // The same authorized confirmation UI is open before another administrator revokes access.
    const blocked=await createGroup("照合99権限喪失専用");
    if(!snapshot().rows["profile/browser-user"]){
      const mine=await api("profile");
      await api("profile","PUT",{name:"照合99管理者",display_name:"照合99管理者",expected:mine.generation});
    }
    await page.reload();await heading("組織").waitFor({timeout:60000});await preview(blocked);
    const deniedImpact=impact,deniedCommand={action:"削除",target:blocked.id};
    assert.equal((await api("me")).admin,true);
    await adminRole("剥奪");adminRevoked=true;
    assert.equal((await api("me")).admin,false);
    await action("org-denied-confirm",async()=>{
      const refused=wait("POST","organization-changes",403);
      await button("変更を確定").press("Enter");
      const response=await refused;
      assert.deepEqual(response.request().postDataJSON(),{change:deniedCommand,receipt:deniedImpact.receipt});
      assert.deepEqual(await response.json(),{detail:"この操作を行う権限がありません。"});
      await page.getByText("管理権限を確認してください。",{exact:true}).waitFor();
      await heading("組織").waitFor();
      assert.equal(await button("変更を確定").count(),0);
      assert.equal(await page.getByText("組織と管理権限の変更",{exact:true}).count(),0);
    },async(a,b)=>{
      assert.deepEqual(b,a,"[org-denied-physical-all-rows-unchanged]");
      assert.equal(b.rows["org-audit/"+deniedImpact.receipt],undefined);
      assert.equal(b.rows["group/"+blocked.id][1].generation,blocked.generation);
      const current=(await api("groups")).find(g=>g.id===blocked.id);
      assert.equal(current.generation,blocked.generation);
    });
    await adminRole("付与");adminRevoked=false;
    assert.equal((await api("me")).admin,true);
    console.log("QA-131 構成管理11操作区間・合成確定行照合完了");
  }finally{
    if(adminRevoked)await adminRole("付与");
    if(originalPolicy){
      const now=await api("approval-policy");
      const terms={steps:originalPolicy.steps,access_steps:originalPolicy.access_steps,auto_values:originalPolicy.auto_values??[]};
      const restored=await api("approval-policy","PUT",{...terms,expected:now.generation});
      assert.deepEqual({steps:restored.steps,access_steps:restored.access_steps,auto_values:restored.auto_values},terms);
    }
    await fixture.close();await context.close();
  }
};

if(require.main===module)(async()=>{
  const browser=await require("playwright").chromium.launch();
  try{await module.exports(browser,"http://127.0.0.1:"+process.env.FUMITSUGI_TEST_PORT+"/")}
  finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
