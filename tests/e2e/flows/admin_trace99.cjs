const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const {execFileSync}=require("node:child_process");

module.exports=async function adminTrace99(browser,origin){
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const python=process.env.FUMITSUGI_BROWSER_PYTHON||path.resolve(process.env.VIRTUAL_ENV||".venv","bin/python");
  const snapshot=()=>JSON.parse(execFileSync(python,["-m","tests.e2e.trace99_snapshot"],{encoding:"utf8",maxBuffer:32*1024*1024}));
  const expected=JSON.parse(execFileSync(python,["-c","import json; from packages.tools.testing.admin_actions99 import ACTIONS; print(json.dumps({k:list(v.elements()) for k,v in ACTIONS.items()}))"],{encoding:"utf8"}));
  const fixture=await browser.newContext(), admin=await browser.newContext({locale:"ja-JP",acceptDownloads:true}), reader=await browser.newContext({locale:"ja-JP"});
  const owner="browser-fixture", ordinary="reader-fixture";
  const email="trace99-invite@example.invalid", inviteBody={email,name:"照合99招待氏名",display_name:"照合99表示名"};
  const idPattern=/^[a-f0-9]{32,64}$/;
  try{
    async function api(resource,method="GET",data,status=200,actor=owner){
      const res=await fixture.request.fetch(origin+"api/"+resource,{method,data,headers:{Authorization:"Bearer "+actor,"X-Test-Screen":"fixture"}});
      assert.equal(res.status(),status,resource+" "+await res.text());
      return res.json();
    }
    const writerGroup=await api("groups","POST",{kind:"プロジェクト",name:"照合99管理文書",leaders:["browser-user"],members:["reviewer"]},201);
    const noticeGroup=await api("groups","POST",{kind:"部署",name:"照合99周知先",leaders:["browser-user"],members:["reader"]},201);
    const orgGroup=await api("groups","POST",{kind:"部署",name:"照合99組織更新",leaders:["browser-user"],members:["writer"]},201);
    const doc=await api("documents","POST",{project:writerGroup.id},201);
    const resource="documents/"+doc.id;
    const first=await api(resource+"/revisions","POST",{expected:doc.sequence,title:"照合99初版",sections:[{heading:"概要",text:"旧版の原本"}]},201);
    assert.ok(first.published);
    const second=await api(resource+"/revisions","POST",{expected:first.sequence,title:"照合99現行版",reason:"改訂の確認",sections:[{heading:"概要",text:"新版の原本"}]},201);
    assert.ok(second.published);
    for(const [context,actor] of [[admin,owner],[reader,ordinary]]){
      await context.addInitScript(token=>{
        localStorage.setItem("access",token);
        const original=window.fetch.bind(window);
        window.fetch=(input,init)=>{
          const url=new URL(input instanceof Request?input.url:input,location.href);
          if(url.origin!==location.origin||!url.pathname.startsWith("/api/"))return original(input,init);
          const headers=new Headers(init?.headers??(input instanceof Request?input.headers:{}));
          const screen=location.hash.startsWith("#document/")?"documents":(location.hash.match(/^#\/([a-z-]+)/)||[])[1]||"initial";
          headers.set("X-Test-Screen",screen);
          if(sessionStorage.getItem("trace99-admin"))headers.set("X-Test-Action",sessionStorage.getItem("trace99-admin"));
          return original(input,{...init,headers});
        };
      },actor);
    }
    const page=await admin.newPage(), view=await reader.newPage();
    page.setDefaultTimeout(12000);view.setDefaultTimeout(12000);
    const button=(name,p=page)=>p.getByRole("button",{name,exact:true});
    let auditReceipt;
    function canonical(req,res){
      const url=new URL(req.url());
      let normalized=url.pathname;
      if(normalized.startsWith("/api/documents/"+doc.id+"/")) normalized=normalized.replace(doc.id,"{key}");
      if(normalized.startsWith("/api/documents/{key}/versions/")){assert.equal(normalized,"/api/documents/{key}/versions/"+first.published);normalized="/api/documents/{key}/versions/{revision}"}
      if(normalized==="/api/groups/"+orgGroup.id)normalized="/api/groups/{key}";
      if(/^\/api\/messages\/[a-f0-9]{64}\/read$/.test(normalized))normalized="/api/messages/{key}/read";
      let q=url.search.slice(1);
      if(normalized==="/api/audit-records"){
        assert.deepEqual([...url.searchParams.entries()].sort(),[["document",doc.id],["limit","20"],["page","1"]]);
        q="document=<document>&page=1&limit=20";
      }
      if(normalized==="/api/audit-export"){
        assert.ok(auditReceipt);
        assert.deepEqual([...url.searchParams.entries()].sort(),[["as_of",auditReceipt.as_of],["document",doc.id],["snapshot",auditReceipt.snapshot]]);
        q="document=<document>&as_of=<time>&snapshot=<snapshot>";
      }
      return [req.method(),normalized,res.status(),q];
    }
    const sortRows=rows=>rows.map(r=>JSON.stringify(r)).sort();
    const records=(state,kind)=>Object.entries(state.rows).filter(([key])=>key.startsWith(kind+"/"));
    const payload=(state,kind,key)=>state.rows[kind+"/"+key]?.[1];
    const changes=(before,after)=>{
      const all=new Set([...Object.keys(before.rows),...Object.keys(after.rows)]);
      return [...all].filter(k=>JSON.stringify(before.rows[k])!==JSON.stringify(after.rows[k])).map(key=>({
        key,op:before.rows[key]?(after.rows[key]?"U":"D"):"C",
        kind:key.split("/")[0],before:before.rows[key],after:after.rows[key],
      }));
    };
    async function action(name,perform,verify=()=>{},target=page){
      await target.waitForLoadState("networkidle");
      const before=snapshot(), requests=new Map();
      const start=req=>{if(new URL(req.url()).origin===new URL(origin).origin&&new URL(req.url()).pathname.startsWith("/api/"))requests.set(req,null)};
      const finish=res=>{if(requests.has(res.request()))requests.set(res.request(),res)};
      await target.evaluate(name=>sessionStorage.setItem("trace99-admin",name),name);
      target.on("request",start);target.on("response",finish);
      try{
        const observed=await perform();
        await target.waitForLoadState("networkidle");
        const actual=[...requests].map(([req,res])=>{assert.ok(res,name+" 応答なし");assert.equal(req.headers()["x-test-action"],name);return canonical(req,res)});
        assert.deepEqual(sortRows(actual),sortRows(expected[name]),name+" 通信区間");
        const after=snapshot(), delta=changes(before,after);
        assert.deepEqual(after.objects,before.objects,name+" 原本を変更しない");
        await verify(before,after,delta,observed);
        const receipt={action:name,requests:actual,storage_checked:true,objects_unchanged:true,
          delta:[...new Set(delta.map(row=>row.op+" "+row.kind))].sort(),invocations:after.invocations.length-before.invocations.length};
        fs.appendFileSync("build/evidence/browser.jsonl",JSON.stringify(receipt)+"\n");
      }finally{
        target.off("request",start);target.off("response",finish);
        await target.evaluate(()=>sessionStorage.removeItem("trace99-admin"));
      }
    }
    const unchanged=(a,b,delta)=>assert.deepEqual(delta,[]);
    function permitted(delta,targets,created=[]){
      for(const row of delta){
        if(row.op==="C"){assert.ok(created.includes(row.kind),JSON.stringify(row));continue}
        assert.equal(row.op,"U",row.key);
        assert.ok(targets.includes(row.key),row.key);
        if(row.kind==="policy"||row.kind==="group"&&row.key==="group/"+writerGroup.id)
          assert.deepEqual(row.before[1],row.after[1],"競合防止用の更新は値を変えない");
      }
    }
    const edit=origin+"#/workspace/"+doc.id;
    async function openEdit(){
      await page.goto(edit);
      await page.locator("#document-settings").waitFor({timeout:60000});
    }
    const waitResponse=(method,p,status,pge=page)=>pge.waitForResponse(r=>r.request().method()===method&&new URL(r.url()).pathname===p&&r.status()===status);
    await openEdit();
    await action("versions-view",async()=>{
      const reply=waitResponse("GET","/api/"+resource+"/versions",200);
      await button("公開履歴を確認").click();
      const rows=await (await reply).json();
      assert.deepEqual(rows.map(row=>[row.id,row.current]),[[second.published,true],[first.published,false]]);
      const history=page.locator("article p").filter({hasText:/^第\d+版/});
      await history.nth(1).waitFor();
      const labels=await history.allInnerTexts();
      assert.equal(labels.length,2);
      assert.match(labels[0],/現行.*照合99現行版/);
      assert.match(labels[1],/公開履歴.*照合99初版/);
    },unchanged);
    await action("archive-view",async()=>{
      const reply=waitResponse("GET","/api/"+resource+"/versions/"+first.published,200);
      await button("この公開版の内容を確認").last().click();
      const fixed=await (await reply).json();
      assert.equal(fixed.id,first.published);
      assert.equal(fixed.sections[0].text,"旧版の原本");
      const shown=page.locator('[data-archive-revision="'+first.published+'"]');
      await shown.waitFor();
      assert.match(await shown.innerText(),/旧版の原本/);
      assert.doesNotMatch(await shown.innerText(),/新版の原本/);
      return fixed.id;
    },(a,b,delta,id)=>{
      assert.deepEqual(delta.map(row=>row.op+" "+row.kind).sort(),["C audit","C audit-trace"]);
      const event=delta.find(row=>row.kind==="audit").after[1];
      assert.equal(event.revision,id);assert.equal(event.actor,"browser-user");assert.equal(event.kind,"公開履歴閲覧");
      assert.equal(event.document,doc.id);
    });
    // 承認経路試行：設定更新とは独立し、原本も既存案も変更しない。
    await page.locator("#document-settings summary").click();
    await page.locator("#step-order").fill("person/reviewer");
    await page.getByText("承認経路の試行",{exact:true}).click();
    await action("approval-preview",async()=>{
      const reply=waitResponse("POST","/api/"+resource+"/approval-preview",200);
      await button("保存せず承認経路を試行").click();
      const result=await (await reply).json();
      assert.ok(result.candidate.publication.includes("person/reviewer"));
      assert.ok(!result.saved.publication.includes("person/reviewer"));
      await page.locator("#approval-preview-result").getByText(/^次回申請（未保存の条件）・公開：/).waitFor();
    },unchanged);
    // 古い文書設定を保存しようとしても新しい設定を上書きしない。
    const saved=await api(resource+"?workspace=true");
    await api(resource+"/settings","PUT",{project:writerGroup.id,expected:saved.settings.sequence,steps:["admin"]});
    await action("document-settings-stale",async()=>{
      const reply=waitResponse("PUT","/api/"+resource+"/settings",409);
      await button("条件を更新").click();await reply;
      await page.locator("#operation-status[role=alert]").waitFor();
      assert.equal(await page.locator("#step-order").inputValue(),"person/reviewer");
    },unchanged);
    page.once("dialog",dialog=>dialog.accept());
    await page.reload();
    await page.locator("#document-settings summary").click();
    await page.locator("#step-order").fill("person/reviewer");
    await action("document-settings",async()=>{
      const reply=waitResponse("PUT","/api/"+resource+"/settings",200);
      await button("条件を更新").click();
      const result=await (await reply).json();
      assert.deepEqual(result.steps,["person/reviewer"]);
      await page.waitForURL(origin+"#/workspace");
    },(a,b,d)=>{
      const prev=payload(a,"doc",doc.id), next=payload(b,"doc",doc.id);
      assert.equal(next.sequence,prev.sequence+1);assert.equal(next.published,prev.published);
      assert.deepEqual(next,{...prev,sequence:prev.sequence+1,steps:["person/reviewer"]});
      permitted(d,["doc/"+doc.id,"group/"+writerGroup.id,...records(a,"policy").map(([key])=>key)]);
    });
    await openEdit();
    await action("publication-cancel",async()=>{
      page.once("dialog",prompt=>prompt.dismiss());await button("掲載停止").click();
      await button("掲載停止").waitFor();
    },unchanged);
    await action("publication-stop",async()=>{
      page.once("dialog",prompt=>{assert.match(prompt.message(),/個別の閲覧承認は失効/);return prompt.accept()});
      const reply=waitResponse("POST","/api/"+resource+"/publication",200);
      await button("掲載停止").click();await reply;
      await page.getByText("掲載停止を反映しました。",{exact:true}).waitFor();
    },(a,b,d)=>{
      const prev=payload(a,"doc",doc.id), next=payload(b,"doc",doc.id);
      const {current_release,...remaining}=prev;
      assert.deepEqual(next,{...remaining,sequence:prev.sequence+1,paused:true,access_epoch:(prev.access_epoch||0)+1});
      permitted(d,["doc/"+doc.id,"group/"+writerGroup.id,...records(a,"policy").map(([key])=>key)],["audit","audit-trace"]);
      const events=d.filter(row=>row.kind==="audit"&&row.after[1].document===doc.id);assert.equal(events.length,1);
      const event=events[0].after[1],index=event.trace.replaceAll("-","")+"/"+event.id.replace(/^y\//,"");
      assert.deepEqual(payload(b,"audit-trace",index),{id:index,event:event.id});
    });
    // 監査出力は同一文書の確定履歴とブラウザーの出力を別々に照合する。
    await page.goto(origin+"#/activity");
    await page.getByText("所属組織の監査を出力",{exact:true}).click();
    await page.locator("#audit-document").fill(doc.id);
    await page.locator("#audit-trace").fill("不正な要求ID");
    await action("audit-invalid",async()=>{
      await button("監査記録を出力").click();
      await page.locator("#validation-for-audit-trace").waitFor();
      assert.equal(await page.locator("#audit-trace").inputValue(),"不正な要求ID");
    },unchanged);
    await page.locator("#audit-trace").fill("");
    await action("audit-search",async()=>{
      const reply=waitResponse("GET","/api/audit-records",200);
      await button("監査記録を検索").click();auditReceipt=await (await reply).json();
      assert.ok(auditReceipt.total>0&&auditReceipt.rows.every(r=>r.document===doc.id));
      await page.getByRole("heading",{name:"監査記録の検索結果",exact:true}).waitFor();
      return auditReceipt;
    },unchanged);
    await action("audit-export",async()=>{
      const reply=waitResponse("POST","/api/audit-export",200), file=page.waitForEvent("download");
      await button("監査記録を出力").click();
      const rows=await (await reply).json(), downloaded=await file;
      await page.getByText(/監査記録を\d+件出力しました/).waitFor();
      assert.equal(downloaded.suggestedFilename(),"audit.json");
      assert.deepEqual(JSON.parse(fs.readFileSync(await downloaded.path(),"utf8")),rows);
      assert.ok(rows.length>0&&rows.every(row=>row.document===doc.id));
      assert.equal(rows.length,auditReceipt.total);assert.deepEqual(rows.slice(0,auditReceipt.rows.length),auditReceipt.rows);return rows;
    },(a,b,d,rows)=>{
      assert.deepEqual(rows.map(r=>r.id).sort(),records(a,"audit").map(([,v])=>v[1]).filter(r=>r.document===doc.id).map(r=>r.id).sort());
      permitted(d,[],["audit-export"]);assert.equal(d.length,1);assert.deepEqual([d[0].after[1].count,d[0].after[1].snapshot,d[0].after[1].as_of],[rows.length,auditReceipt.snapshot,auditReceipt.as_of]);
    });
    // 周知プレビュー・宛先変更で失敗・正しい宛先だけに確定。
    const title="照合99管理周知";
    async function bulletinForm(){
      await page.goto(origin+"#/notices");await page.getByText("部署・プロジェクトへ周知",{exact:true}).click();
      await page.locator("#audience-id").selectOption(noticeGroup.id);await page.locator("#bulletin-title").fill(title);
    }
    async function previewBulletin(){
      const reply=waitResponse("POST","/api/bulletins",200);
      await button("対象と内容を確認").click();const body=await (await reply).json();
      assert.equal(body.sent,false);await button("この対象へ送信").waitFor();return body;
    }
    await bulletinForm();
    await action("bulletin-preview",previewBulletin,unchanged);
    const groupNow=(await api("groups")).find(g=>g.id===noticeGroup.id);
    await api("groups/"+noticeGroup.id,"PUT",{kind:"部署",name:"照合99周知先（変更）",leaders:["browser-user"],members:["reader"],expected:groupNow.generation});
    await action("bulletin-stale",async()=>{
      const reply=waitResponse("POST","/api/bulletins",409);await button("この対象へ送信").click();await reply;
      await page.locator("#operation-status[role=alert]").waitFor();
      assert.equal(await page.getByText(title,{exact:true}).count(),1);
    },unchanged);
    await page.reload();await page.getByText("部署・プロジェクトへ周知",{exact:true}).click();
    await page.locator("#audience-id").selectOption(noticeGroup.id);await page.locator("#bulletin-title").fill(title);
    await previewBulletin();
    await action("bulletin-send",async()=>{
      const reply=waitResponse("POST","/api/bulletins",200);await button("この対象へ送信").click();
      assert.equal((await (await reply).json()).sent,true);
      await page.getByText("対象者へ周知しました。",{exact:true}).waitFor();
    },(a,b,d)=>{
      permitted(d,[],["bulletin"]);assert.equal(d.length,1);
      assert.deepEqual([d[0].after[1].target,d[0].after[1].title,d[0].after[1].people],[noticeGroup.id,title,["browser-user","reader"]]);
    });
    await view.goto(origin+"#/notices");
    const noticeRow=view.locator(".entry").filter({hasText:title});
    await noticeRow.getByRole("button",{name:"既読にする"}).waitFor({timeout:60000});
    assert.equal((await api("messages","GET",undefined,200,owner)).items.find(x=>x.title===title).read,false);
    await action("notice-read",async()=>{
      const pending=view.waitForResponse(r=>r.request().method()==="PUT"&&/\/api\/messages\/[a-f0-9]{64}\/read$/.test(new URL(r.url()).pathname));
      await noticeRow.getByRole("button",{name:"既読にする"}).click();
      const response=await pending;assert.equal(response.status(),200);
      const row=(await response.json()).items.find(x=>x.title===title);assert.equal(row.read,true);assert.ok(idPattern.test(row.id));
      await noticeRow.getByText("既読",{exact:true}).waitFor();return row;
    },(a,b,d,row)=>{
      permitted(d,[],["read-receipt"]);assert.equal(d.length,1);
      assert.deepEqual(d[0].after[1],{id:row.id,owner:"reader"});
    },view);
    assert.equal((await api("messages","GET",undefined,200,owner)).items.find(x=>x.title===title).read,false);
    // 組織更新の競合と正常。別組織の行を書き換えない。
    async function openOrg(name){
      await page.goto(origin+"#/organization");
      await page.locator(".entry").filter({hasText:name}).getByRole("button",{name:"設定",exact:true}).click();
      await page.locator("#group-settings #name").waitFor();
    }
    await openOrg("照合99組織更新");
    await page.locator("#name").fill("照合99UI古い入力");
    await api("groups/"+orgGroup.id,"PUT",{kind:"部署",name:"照合99別操作で更新",leaders:["browser-user"],members:["writer"],expected:orgGroup.generation});
    await action("group-settings-stale",async()=>{
      const reply=waitResponse("PUT","/api/groups/"+orgGroup.id,409);await button("保存").click();await reply;
      await page.locator("#operation-status[role=alert]").waitFor();assert.equal(await page.locator("#name").inputValue(),"照合99UI古い入力");
    },unchanged);
    page.once("dialog",dialog=>dialog.accept());await page.reload();
    await page.locator(".entry").filter({hasText:"照合99別操作で更新"}).getByRole("button",{name:"設定",exact:true}).click();
    await page.locator("#name").fill("照合99確定組織");
    await action("group-settings",async()=>{
      const reply=waitResponse("PUT","/api/groups/"+orgGroup.id,200);await button("保存").click();
      const result=await (await reply).json();assert.equal(result.name,"照合99確定組織");
      await page.getByText("組織の設定を保存しました。",{exact:true}).waitFor();
    },(a,b,d)=>{
      permitted(d,["group/"+orgGroup.id]);assert.equal(d.length,1);
      const prev=payload(a,"group",orgGroup.id),next=payload(b,"group",orgGroup.id);
      assert.deepEqual(next,{...prev,generation:prev.generation+1,name:"照合99確定組織"});
    });
    // 招待のLambda外部境界を合成応答にし、実HTTP→認可→profile確定のみを検証する。
    async function invite(values){
      await page.getByText("利用者を招待",{exact:true}).click();
      for(const [key,value] of Object.entries(values))await page.locator("#invite-"+key).fill(value);
    }
    await invite(inviteBody);
    await action("invitation",async()=>{
      const reply=waitResponse("POST","/api/invitations",201);await button("招待を送る").click();
      const body=await (await reply).json();assert.equal(body.id,"trace99-invite-subject");
      await page.getByText("利用者を招待しました。",{exact:true}).waitFor();
    },(a,b,d)=>{
      permitted(d,[],["profile"]);assert.equal(d.length,1);
      assert.deepEqual(d[0].after[1],{id:"trace99-invite-subject",name:inviteBody.name,display_name:inviteBody.display_name});
      assert.deepEqual(b.invocations.slice(a.invocations.length),[inviteBody]);
    });
    const changedInvite={...inviteBody,name:"異なる氏名"};
    await invite(changedInvite);
    await action("invitation-conflict",async()=>{
      const reply=waitResponse("POST","/api/invitations",409);await button("招待を送る").click();await reply;
      await page.locator("#operation-status[role=alert]").waitFor();
      assert.equal(await page.locator("#invite-name").inputValue(),changedInvite.name);
    },(a,b,d)=>{unchanged(a,b,d);assert.deepEqual(b.invocations.slice(a.invocations.length),[changedInvite]);});
    await view.goto(origin+"#/organization");
    await view.getByRole("heading",{name:"組織",exact:true}).waitFor();
    assert.equal(await view.getByText("利用者を招待",{exact:true}).count(),0);
    const before=snapshot(); await api("invitations","POST",inviteBody,403,ordinary);assert.deepEqual(snapshot(),before);
    return Object.keys(expected).length;
  }finally{await fixture.close();await admin.close();await reader.close()}
};
