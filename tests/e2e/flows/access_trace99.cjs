const assert=require("node:assert/strict");
const {createHash}=require("node:crypto");
const fs=require("node:fs");
const path=require("node:path");
const {execFileSync}=require("node:child_process");

module.exports=async function accessTrace99(browser,origin){
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const python=process.env.FUMITSUGI_BROWSER_PYTHON||path.resolve(process.env.VIRTUAL_ENV||".venv","bin/python");
  const snapshot=()=>JSON.parse(execFileSync(python,["-m","tests.e2e.trace99_snapshot"],{encoding:"utf8",maxBuffer:32*1024*1024}));
  const expected=JSON.parse(execFileSync(python,["-c","import json; from packages.tools.testing.access_actions99 import ACTIONS; print(json.dumps({k:list(v.elements()) for k,v in ACTIONS.items()}))"],{encoding:"utf8"}));
  const fixture=await browser.newContext(), contexts=[];
  const actors={reader:"reader-fixture",reviewer:"review-fixture",writer:"editor-fixture"};
  async function api(resource,actor="writer",method="GET",data,status=200){
    const reply=await fixture.request.fetch(origin+"api/"+resource,{method,data,headers:{Authorization:"Bearer "+actors[actor],"X-Test-Screen":"fixture"}});
    assert.equal(reply.status(),status,resource+" "+await reply.text());return reply.json();
  }
  try{
    const audience=await api("groups","writer","POST",{kind:"プロジェクト",name:"照合99申請範囲",leaders:["writer"],members:["reader","reviewer"]},201);
    const group=await api("groups","writer","POST",{kind:"プロジェクト",name:"照合99申請管理",leaders:["writer","reviewer"],viewers:[audience.id]},201);
    const title="照合99閲覧承認全工程";
    const doc=await api("documents","writer","POST",{project:group.id,steps:["person/reviewer"],access_steps:["person/reviewer"],viewers:[audience.id]},201);
    const resource="documents/"+doc.id;
    const draft=await api(resource+"/revisions","writer","POST",{expected:doc.sequence,title,sections:[{heading:"手順",text:"照合用公開原本"}]},201);
    const approved=await api(resource+"/votes","reviewer","POST",{expected:draft.sequence,revision:draft.draft,accept:true});
    const grant=createHash("sha256").update(doc.id+"/reader").digest("hex");
    const key="access/"+grant, reqResource="access-requests/"+grant;
    const reason="根拠の確認が必要";
    let generation=0;
    const pages={};
    async function actorPage(actor){
      const token=actors[actor];
      const context=await browser.newContext({locale:"ja-JP"});
      contexts.push(context);
      await context.addInitScript(token=>{
        localStorage.setItem("access",token);
        const original=window.fetch.bind(window);
        window.fetch=(input,init)=>{
          const url=new URL(input instanceof Request?input.url:input,location.href);
          if(url.origin!==location.origin||!url.pathname.startsWith("/api/"))return original(input,init);
          const headers=new Headers(init?.headers??(input instanceof Request?input.headers:{}));
          const hash=location.hash, screen=(hash.match(/^#\/([a-z-]+)/)||[])[1]||"initial";
          headers.set("X-Test-Screen",screen);
          if(sessionStorage.getItem("trace99-access"))headers.set("X-Test-Action",sessionStorage.getItem("trace99-access"));
          return original(input,{...init,headers});
        };
      },token);
      pages[actor]=await context.newPage();
      pages[actor].setDefaultTimeout(20000);
      pages[actor].on("pageerror",err=>console.error(actor,err.message));
      pages[actor].on("console",message=>{if(message.type()==="error")console.error(actor,message.text())});
      return pages[actor];
    }
    const panel=page=>page.locator(".panel").filter({has:page.getByRole("heading",{name:title,exact:true})});
    const button=(page,name)=>panel(page).getByRole("button",{name,exact:true});
    async function openRequest(page,label){
      const href=origin+"#/requests"+(label==="再申請"?"":"/"+grant);
      if(page.url()===href)await page.reload();
      else await page.goto(href);
      await button(page,label).waitFor({timeout:60000});
    }
    function canonical(req,res){
      const url=new URL(req.url());
      const route=url.pathname.replace(doc.id,"{key}").replace(grant,"{key}");
      return [req.method(),route,res.status(),url.search.slice(1)];
    }
    const sorted=rows=>rows.map(r=>JSON.stringify(r)).sort();
    function changes(before,after){
      return [...new Set([...Object.keys(before.rows),...Object.keys(after.rows)])]
        .filter(k=>JSON.stringify(before.rows[k])!==JSON.stringify(after.rows[k]))
        .map(k=>({key:k,kind:k.split("/")[0],before:before.rows[k],after:after.rows[k],op:before.rows[k]?after.rows[k]?"U":"D":"C"}));
    }
    async function action(name,actor,control,status,audit,{body={},reapply=false,stale=false}={}){
      const page=pages[actor];
      await page.waitForLoadState("networkidle");
      const before=snapshot(), requests=new Map();
      const start=req=>{if(new URL(req.url()).origin===new URL(origin).origin&&new URL(req.url()).pathname.startsWith("/api/"))requests.set(req,null)};
      const finish=res=>{if(requests.has(res.request()))requests.set(res.request(),res)};
      await page.evaluate(name=>sessionStorage.setItem("trace99-access",name),name);
      page.on("request",start);page.on("response",finish);
      let actual,after,delta,result;
      try{
        const posted=page.waitForResponse(r=>r.request().method()==="POST" &&
          new URL(r.url()).pathname.startsWith("/api/"));
        await control.press("Enter");
        const res=await posted.catch(async error=>{console.error(name,await page.locator("article").innerText());throw error});
        assert.equal(res.status(),stale?409:reapply||name==="access-apply"?201:200);
        assert.deepEqual(res.request().postDataJSON(),body);
        result=await res.json();
        await page.waitForURL(origin+"#/requests");
        if(name==="access-revoke"){
          await panel(page).waitFor({state:"detached"});
          await page.getByText("閲覧承認を取り消しました。",{exact:true}).waitFor();
        }else{
          await panel(page).waitFor();
          await panel(page).getByText(status,{exact:true}).first().waitFor();
        }
        if(stale)assert.equal(await button(page,"閲覧を承認").count(),0);
        await page.waitForLoadState("networkidle");
        actual=[...requests].map(([req,res])=>{
          assert.ok(res,name+" 応答なし");assert.equal(req.headers()["x-test-action"],name);return canonical(req,res);
        });
        assert.deepEqual(sorted(actual),sorted(expected[name]),name+" 通信区間");
        after=snapshot();delta=changes(before,after);
      } finally {
        page.off("request",start);page.off("response",finish);
        await page.evaluate(()=>sessionStorage.removeItem("trace99-access"));
      }
      assert.deepEqual(after.objects,before.objects,name+" 本文不変");
      assert.deepEqual(after.invocations,before.invocations);
      const old=before.rows[key], current=after.rows[key];
      if(stale)assert.deepEqual(delta,[]);
      else{
        generation++;
        const kinds=delta.map(d=>d.op+" "+d.kind).sort();
        assert.deepEqual(kinds,[
          old?"U access":"C access","C audit","C audit-trace","U doc","U group","U group","U policy",
          ...(reapply?["C access-history"]:[]),...(name==="access-reject"?["C decision"]:[])
        ].sort(),name+" 確定物理行");
        assert.equal(current[0],(old?.[0]??0)+1);
        assert.deepEqual(current[1],result);
        assert.equal(current[1].generation,generation);
        assert.equal(current[1].status,status);
        assert.equal(current[1].id,grant);
        assert.equal(current[1].document,doc.id);
        assert.equal(current[1].author,"reader");
        assert.deepEqual(current[1].steps,["person/reviewer"]);
        assert.deepEqual(current[1].votes,name==="access-approve"||name==="access-revoke"?["reviewer"]:[]);
        if(reapply){
          const id=grant+"/"+old[1].generation;
          assert.deepEqual(after.rows["access-history/"+id],[1,{...old[1],id}]);
        }
        const [auditRow]=delta.filter(d=>d.kind==="audit");
        const event=auditRow.after[1];
        assert.equal(auditRow.after[0],1);
        assert.deepEqual([event.actor,event.document,event.revision,event.kind],[actor,doc.id,approved.published,audit]);
        const index=event.trace.replaceAll("-","")+"/"+event.id.slice(2);
        assert.deepEqual(after.rows["audit-trace/"+index],[1,{id:index,event:event.id}]);
        if(name==="access-reject"){
          const id="access/"+grant+"/"+generation;
          const decision=after.rows["decision/"+id][1];
          assert.deepEqual([decision.id,decision.author,decision.actor,decision.reason,decision.reason_recorded,decision.event,decision.document,decision.revision,decision.result],
            [id,"reader","reviewer",reason,true,event.id,doc.id,approved.published,audit]);
          assert.equal(event.decision_key,id);
        }
        for(const d of delta.filter(d=>["doc","group","policy"].includes(d.kind))){
          assert.ok(["doc/"+doc.id,"group/"+group.id,"group/"+audience.id].includes(d.key)||d.kind==="policy");
          assert.deepEqual(d.after,[d.before[0]+1,d.before[1]],d.key+" 競合防止行の業務値不変");
        }
      }
      const readback=(await api("access-requests","reader")).find(row=>row.id===grant);
      assert.deepEqual([readback.generation,readback.status,readback.document,readback.author],[generation,status,doc.id,"reader"]);
      const readable=status==="承認済み";
      const read=await api(resource,"reader","GET",undefined,readable?200:404);
      if(readable)assert.deepEqual([read.id,read.document,read.sections[0].text],[approved.published,doc.id,"照合用公開原本"]);
      else assert.ok(!JSON.stringify(read).includes("照合用公開原本"));
      fs.appendFileSync("build/evidence/browser.jsonl",JSON.stringify({action:name,requests:actual,storage_checked:true,
        delta:delta.map(d=>d.op+" "+d.kind).sort(),state:[generation,status],actor,audit,reader_status:readable?200:404})+"\n");
    }
    // 既存の合成DBの件数に依存せず、公開対象が実際に2ページを越える条件を入口から作る。
    // 不足時だけ閲覧者が所属する合成プロジェクトに独立した公開文書を登録する。
    const initialPage=await api("catalog?number=1","reader");
    for(let i=0;i<Math.max(0,11-initialPage.total);i++){
      const extra=await api("documents","writer","POST",{project:audience.id,viewers:[audience.id]},201);
      const publicExtra=await api("documents/"+extra.id+"/revisions","writer","POST",{
        expected:extra.sequence,title:"照合99ページ境界 "+i,sections:[{heading:"手順",text:"ページ境界用合成原本"}],
      },201);
      assert.ok(publicExtra.published,"ページ境界の原本は公開済み");
    }
    const first=await api("catalog?number=1","reader");
    assert.ok(first.total>10);
    const last=Math.ceil(first.total/10);
    const reader=await actorPage("reader");
    let reviewer=await actorPage("reviewer");
    await reader.goto(origin+"#/documents");
    // 一覧のページングで他の合成文書が先にある場合も、対象文書の実行のみを区間に含める。
    const entry=reader.locator(".entry").filter({has:reader.getByText(title,{exact:true})});
    await reader.getByRole("heading",{level:1,name:"文書",exact:true}).waitFor({timeout:60000});
    const pager=reader.getByRole("navigation",{name:"ページ送り"});
    const pageLink=n=>pager.getByRole("link",{name:String(n),exact:true});
    async function confirmPage(data){
      const current=pageLink(data.number);
      await current.and(pager.locator('[aria-current="page"]')).waitFor();
      assert.equal(await pager.locator('[aria-current="page"]').count(),1,"[access-catalog-current-page]");
      assert.match(await reader.locator("article .count").innerText(),new RegExp(data.total+"件.*"+data.number+" / "+last+" ページ"));
      const titles=await reader.locator("article .entry").evaluateAll(rows=>rows.map(row=>(
        row.querySelector("strong")||row.querySelector("a.actionlink")
      )?.textContent));
      assert.deepEqual(titles,data.rows.map(row=>row.title),"[access-catalog-page-rows]");
    }
    async function movePage(target){
      const data=await api("catalog?number="+target,"reader");
      assert.equal(data.number,target);
      const response=reader.waitForResponse(r=>{
        const q=new URL(r.url());
        return q.pathname==="/api/catalog"&&q.searchParams.get("number")===String(target)&&r.request().method()==="GET";
      });
      await pageLink(target).click();
      const observed=await response;
      assert.equal(observed.status(),200);
      const actual=await observed.json();
      assert.deepEqual([actual.number,actual.total,actual.rows],[data.number,data.total,data.rows],"[access-catalog-page-http]");
      await confirmPage(data);
    }
    await confirmPage(first);
    await movePage(2);await movePage(1);
    console.log("QA-124 閲覧一覧 2→1・現在ページ・実HTTP照合完了");
    let number=1;
    while(await entry.count()===0&&number<last){
      await movePage(++number);
    }
    assert.equal(await entry.count(),1,"対象が一覧の実ページに一件だけ存在");
    await action("access-apply","reader",entry.getByRole("button",{name:"閲覧を申請",exact:true}),"承認待ち","閲覧申請");
    assert.equal(await button(reader,"閲覧を承認").count(),0);
    await openRequest(reviewer,"閲覧を承認");
    await action("access-approve","reviewer",button(reviewer,"閲覧を承認"),"承認済み","閲覧承認",{body:{expected:1,accept:true,reason:null}});
    await reviewer.context().close();
    const writer=await actorPage("writer");
    await writer.goto(origin+"#/requests");
    const cancellation=panel(writer).getByText("閲覧承認の取消",{exact:true});
    await cancellation.waitFor({timeout:60000});
    await cancellation.click();
    await action("access-revoke","writer",button(writer,"取消を確定"),"取消済み","閲覧承認取消",{body:{expected:2}});
    await writer.context().close();
    await openRequest(reader,"再申請");
    await action("access-reapply-revoked","reader",button(reader,"再申請"),"承認待ち","閲覧申請",{reapply:true});
    reviewer=await actorPage("reviewer");
    await openRequest(reviewer,"閲覧を差し戻す");
    await panel(reviewer).getByRole("textbox",{name:"差戻し理由",exact:true}).fill(reason);
    await action("access-reject","reviewer",button(reviewer,"閲覧を差し戻す"),"差戻し","閲覧差戻し",{body:{expected:4,accept:false,reason}});
    await openRequest(reader,"再申請");
    await panel(reader).getByText("差戻し理由　"+reason,{exact:true}).waitFor();
    await action("access-reapply-rejected","reader",button(reader,"再申請"),"承認待ち","閲覧申請",{reapply:true});
    await openRequest(reviewer,"閲覧を承認");
    await action("access-withdraw","reader",button(reader,"閲覧申請を取り下げる"),"取下げ","閲覧申請取下げ",{body:{expected:6}});
    await action("access-stale-vote","reviewer",button(reviewer,"閲覧を承認"),"取下げ","",{body:{expected:6,accept:true,reason:null},stale:true});
    console.log("QA-124 8操作区間・合成確定行照合完了");
  }finally{await fixture.close();for(const context of contexts)await context.close()}
};

if(require.main===module) (async()=>{
  const browser=await require("playwright").chromium.launch();
  try{await module.exports(browser,"http://127.0.0.1:"+process.env.FUMITSUGI_TEST_PORT+"/")}
  finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
