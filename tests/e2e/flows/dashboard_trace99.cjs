const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const {execFileSync}=require("node:child_process");

module.exports=async function dashboardTrace99(browser,origin){
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const python=process.env.FUMITSUGI_BROWSER_PYTHON||path.resolve(process.env.VIRTUAL_ENV||".venv","bin/python");
  const snapshot=()=>JSON.parse(execFileSync(python,["-m","tests.e2e.trace99_snapshot","--dashboard"],{encoding:"utf8",maxBuffer:32*1024*1024}));
  const contract=JSON.parse(execFileSync(python,["-c","import json; from packages.tools.testing.dashboard_actions99 import ACTIONS,delta_for; print(json.dumps({k:{'requests':list(v.elements()),'delta':delta_for(k)} for k,v in ACTIONS.items()}))"],{encoding:"utf8"}));
  const fixture=await browser.newContext(), contexts=[];
  const title="照合334公開原本",quote="照合334の手順です。",groupName="照合334監査範囲";
  async function api(resource,method="GET",data,status=200,actor="browser-fixture"){
    const r=await fixture.request.fetch(origin+"api/"+resource,{method,data,headers:{Authorization:"Bearer "+actor,"X-Test-Screen":"fixture"}});
    assert.equal(r.status(),status,resource+" "+await r.text());return r.json();
  }
  const external=[],errors=[];
  async function actorPage(token,route="organization"){
    const context=await browser.newContext({locale:"ja-JP"});contexts.push(context);
    await context.route("**/*",request=>{
      const url=new URL(request.request().url());if(url.protocol.startsWith("http")&&url.origin!==new URL(origin).origin){external.push(url.origin);return request.abort()}
      return request.continue();
    });
    await context.addInitScript(token=>{
      localStorage.setItem("access",token);
      const original=window.fetch.bind(window);
      window.fetch=(input,init)=>{
        const url=new URL(input instanceof Request?input.url:input,location.href);
        if(url.origin!==location.origin||!url.pathname.startsWith("/api/"))return original(input,init);
        const headers=new Headers(init?.headers??(input instanceof Request?input.headers:{}));
        headers.set("X-Test-Screen",(location.hash.match(/^#\/([a-z-]+)/)||[])[1]||"initial");
        const action=sessionStorage.getItem("trace99-dashboard334");if(action)headers.set("X-Test-Action",action);
        return original(input,{...init,headers});
      };
    },token);
    const page=await context.newPage();page.on("pageerror",e=>errors.push(e.message));page.setDefaultTimeout(20000);
    await page.goto(origin+"#/"+route);await page.getByRole("heading",{level:1,name:route==="organization"?"組織":route.startsWith("activity")?"閲覧状況":"文書",exact:true}).waitFor({timeout:60000});
    return page;
  }
  const sort=rows=>rows.map(r=>JSON.stringify(r)).sort();
  const changes=(a,b)=>[...new Set([...Object.keys(a.rows),...Object.keys(b.rows)])].filter(key=>JSON.stringify(a.rows[key])!==JSON.stringify(b.rows[key])).map(key=>({key,kind:key.split("/")[0],op:a.rows[key]?b.rows[key]?"U":"D":"C",before:a.rows[key],after:b.rows[key]}));
  function wait(page,method,resource,status){return page.waitForResponse(r=>r.request().method()===method&&new URL(r.url()).pathname==="/api/"+resource&&r.status()===status);}
  const button=(page,name)=>page.getByRole("button",{name,exact:true});
  async function action(page,name,perform,verify=()=>{}){
    await page.waitForLoadState("networkidle");
    const before=snapshot(),reqs=new Map();
    const start=r=>{const u=new URL(r.url());if(u.origin===new URL(origin).origin&&u.pathname.startsWith("/api/"))reqs.set(r,null)};
    const finish=r=>{if(reqs.has(r.request()))reqs.set(r.request(),r)};
    await page.evaluate(name=>sessionStorage.setItem("trace99-dashboard334",name),name);
    page.on("request",start);page.on("response",finish);
    let actual,after,delta,result;
    try{
      result=await perform();await page.waitForLoadState("networkidle");
      actual=[...reqs].map(([req,res])=>{
        assert.ok(res,name+" 応答なし");assert.equal(req.headers()["x-test-action"],name);
        const url=new URL(req.url());
        const key=url.pathname.replace(/^\/api\/documents\/[0-9a-f]{32}(?=\/|$)/,"/api/documents/{key}");
        return [req.method(),key,res.status(),url.search.slice(1)];
      });
      assert.deepEqual(sort(actual),sort(contract[name].requests),name+" 通信区間");
      after=snapshot();delta=changes(before,after);
      assert.deepEqual(delta.map(d=>d.op+" "+d.kind).sort(),contract[name].delta,name+" 確定行");
      assert.deepEqual(after.objects,before.objects,name+" 原本不変");assert.deepEqual(after.invocations,before.invocations);
    }finally{
      page.off("request",start);page.off("response",finish);
      await page.evaluate(()=>sessionStorage.removeItem("trace99-dashboard334"));
    }
    await verify(before,after,delta,result);
    fs.appendFileSync("build/evidence/browser.jsonl",JSON.stringify({action:name,requests:actual,storage_checked:true,delta:contract[name].delta,readback:true})+"\n");
    return result;
  }
  const orgTitle="照合334子プロジェクト";
  const documentEntry=(page,name)=>page.locator("article .entry").filter({has:page.getByText(name,{exact:true})});
  const jst=stamp=>new Date(new Date(stamp).getTime()+9*60*60*1000).toISOString().slice(0,19).replaceAll("-","/").replace("T"," ");
  try{
    const groupData={kind:"プロジェクト",name:groupName,leaders:["browser-user","usage-auditor"],members:["reader","writer"]};
    let group=await api("groups","POST",groupData,201);
    const doc=await api("documents","POST",{project:group.id,viewers:[group.id]},201),resource="documents/"+doc.id;
    const pub=await api(resource+"/revisions","POST",{expected:doc.sequence,title,sections:[{heading:"手続",text:quote}]},201);
    assert.ok(pub.published);
    for(const token of ["reader-fixture","reader-fixture","editor-fixture"])assert.equal((await api(resource,"GET",undefined,200,token)).id,pub.published);
    const auditRows=Object.entries(snapshot().rows).filter(([key,[version,value]])=>key.startsWith("audit/")&&value.document===doc.id).map(([,item])=>item[1]);
    assert.deepEqual(auditRows.filter(r=>r.kind==="閲覧").map(r=>r.actor).sort(),["reader","reader","writer"]);
    const parent=await api("groups","POST",{kind:"部署",name:"照合334上位部署",leaders:["writer"]},201);
    const writer=await actorPage("editor-fixture","organization");
    await button(writer,"部署・プロジェクトを作成").press("Enter");await writer.locator("#kind").selectOption("プロジェクト");
    await writer.locator("#parent").selectOption(parent.id);await writer.locator("#name").fill(orgTitle);await writer.locator("#leaders").fill("reader");await writer.locator("#members").fill("reader");
    await action(writer,"group-invalid334",async()=>{
      await button(writer,"保存").press("Enter");await writer.locator("#validation-for-leaders").getByText("自分をリーダーに含めてください。",{exact:true}).waitFor();
      assert.equal(await writer.locator("#name").inputValue(),orgTitle);assert.equal(await writer.locator("#parent").inputValue(),parent.id);assert.equal(await writer.locator("#leaders").inputValue(),"reader");
    });
    await writer.locator("#leaders").fill("writer");
    await action(writer,"group-create334",async()=>{
      const response=wait(writer,"POST","groups",201);await button(writer,"保存").press("Enter");const received=await response;
      assert.deepEqual(received.request().postDataJSON(),{kind:"プロジェクト",name:orgTitle,parent:parent.id,leaders:["writer"],members:["reader"],viewers:[],steps:[],access_steps:[],auto_values:[],expected:0});
      const current=await received.json();await documentEntry(writer,orgTitle).getByRole("button",{name:"設定",exact:true}).waitFor();return current;
    },async(a,b,d,current)=>{
      assert.deepEqual(current,{id:current.id,generation:1,kind:"プロジェクト",name:orgTitle,parent:parent.id,leaders:["writer"],members:["reader"],viewers:[],steps:[],access_steps:[],auto_values:[],verified:[],aliases:[],keywords:[],exclusions:[]});
      assert.deepEqual(b.rows["group/"+current.id],[1,current]);const previous=a.rows["group/"+parent.id];assert.deepEqual(b.rows["group/"+parent.id],[previous[0]+1,previous[1]]);
      const independent=(await api("groups","GET",undefined,200,"editor-fixture")).find(r=>r.id===current.id);
      assert.equal(independent.is_member,true);assert.equal(independent.can_list_members,true);assert.equal(Object.hasOwn(independent,"verified"),false);for(const key of Object.keys(current).filter(k=>k!=="verified"))assert.deepEqual(independent[key],current[key]);
    });
    await writer.context().close();
    // ページ番号は実カタログから対象文書を探して決める。既存全件と並行しても対象を取り違えない。
    const auditorToken="reader-fixture-auditor";
    async function metricPage(){
      const first=await api("catalog?view=metrics&number=1","GET",undefined,200,auditorToken);
      for(let n=1;n<=Math.max(1,Math.ceil(first.total/10));n++){
        const page=n===1?first:await api("catalog?view=metrics&number="+n,"GET",undefined,200,auditorToken);
        if(page.rows.some(r=>r.id===doc.id))return "activity"+(n===1?"":"?p="+n);
      }
      throw Error("対象文書が実閲覧状況一覧にない");
    }
    const auditor=await actorPage(auditorToken,await metricPage());
    let card=documentEntry(auditor,title);await card.getByRole("button",{name:"集計",exact:true}).waitFor();
    group=await api("groups/"+group.id,"PUT",{...groupData,leaders:["browser-user"],expected:group.generation});
    await action(auditor,"metrics-denied334",async()=>{
      const response=wait(auditor,"GET",resource+"/metrics",403);await card.getByRole("button",{name:"集計",exact:true}).press("Enter");
      const received=await response;assert.equal(new URL(received.url()).search,"?by_group=true");await auditor.getByRole("alert").waitFor();assert.equal(await auditor.locator("article .metric").count(),0);
    });
    group=await api("groups/"+group.id,"PUT",{...groupData,expected:group.generation});await auditor.goto(origin+"#/"+await metricPage());await auditor.reload();
    await auditor.getByRole("heading",{level:1,name:"閲覧状況",exact:true}).waitFor({timeout:60000});card=documentEntry(auditor,title);
    await action(auditor,"metrics-view334",async()=>{
      const response=wait(auditor,"GET",resource+"/metrics",200);await card.getByRole("button",{name:"集計",exact:true}).press("Enter");
      const received=await response;assert.equal(new URL(received.url()).search,"?by_group=true");const data=await received.json();
      assert.deepEqual([data.views,data.readers,data.citations],[3,2,0]);assert.deepEqual(data.by_group.find(g=>g.name===groupName),{name:groupName,kind:"プロジェクト",readers:2,views:3});
      await auditor.getByRole("heading",{name:"所属別の閲覧状況"}).waitFor();assert.deepEqual(await auditor.locator("article .metric").allTextContents(),["3","2","0"]);
      const org=auditor.getByRole("table",{name:"所属別の閲覧状況"}).getByRole("row").filter({hasText:groupName});assert.deepEqual(await org.locator("td").allTextContents(),[groupName,"プロジェクト","2","3"]);
    });
    await action(auditor,"audit-view334",async()=>{
      const response=wait(auditor,"GET",resource+"/audit",200);await card.getByRole("button",{name:"閲覧明細",exact:true}).press("Enter");const received=await response;assert.equal(new URL(received.url()).search,"");
      const data=await received.json();assert.deepEqual(sort(data.map(r=>[r.id,r.time,r.actor,r.kind,r.document,r.revision,r.trace])),sort(auditRows.map(r=>[r.id,r.time,r.actor,r.kind,r.document,r.revision,r.trace])));
      const report=auditor.getByRole("table",{name:"閲覧明細"});await report.waitFor();const rows=await report.locator("tbody tr").evaluateAll(items=>items.map(r=>[...r.querySelectorAll("td")].map(c=>c.textContent)));
      assert.deepEqual(rows,data.map(r=>[jst(r.time),r.actor,r.kind,r.revision]));
    });
    await action(auditor,"usage-view334",async()=>{
      const response=wait(auditor,"GET","usage",200);await button(auditor,"文書横断で集計").press("Enter");const received=await response;assert.equal(new URL(received.url()).search,"");const data=await received.json();
      const matched=data.find(r=>r.document===doc.id);assert.deepEqual(matched,{document:doc.id,title,audience:4,views:3,readers:2,arrivals:0,citations:0});
      const report=auditor.getByRole("table",{name:"文書別の利用状況"});await report.waitFor();const row=report.getByRole("row").filter({hasText:title});assert.deepEqual(await row.locator("td").allTextContents(),[title,"4","2","3","0","0"]);
    });
    // 実キュー処理入口で公開版だけを合成DBに物理通知として確定。試験外の実サービスには接続しない。
    execFileSync(python,["-c","import os,sys; assert not any(os.getenv(k) for k in ('DSQL_HOST','BODY_BUCKET','QUEUE_URL','ENCODER')); from packages.backend.src.worker import consume; assert consume({'Records':[{'body':sys.argv[1],'messageId':'fixture334'}]},None)=={'batchItemFailures':[]}",pub.published],{encoding:"utf8"});
    assert.deepEqual(snapshot().rows["notice/"+pub.published],[1,{id:pub.published,document:doc.id}]);
    await action(auditor,"notice-list334",async()=>{
      const notice=wait(auditor,"GET","notices",200),feed=wait(auditor,"GET","messages",200);await auditor.goto(origin+"#/notices");
      const received=await notice;assert.equal(new URL(received.url()).search,"?after=&limit=11");const result=await received.json();await feed;
      assert.ok(result.some(r=>r.id===doc.id&&r.revision===pub.published&&r.title===title));await auditor.getByRole("heading",{level:1,name:"公開通知",exact:true}).waitFor();
      const current=snapshot();assert.ok(result.length<=11);for(const item of result){assert.equal(current.rows["doc/"+item.id][1].published,item.revision);assert.equal(current.rows["notice/"+item.revision][1].document,item.id);assert.equal(current.rows["rev/"+item.revision][1].title,item.title);assert.equal(item.requires_request,false)}
      for(const item of result.slice(0,10)){const links=auditor.locator("article .entry a").filter({hasText:item.title});assert.ok(await links.evaluateAll((nodes,id)=>nodes.some(node=>node.getAttribute("href")==="#document/"+id),item.id));}
    });
    await action(auditor,"notice-refresh334",async()=>{
      const response=wait(auditor,"GET","messages",200);
      await button(auditor,"未読と要対応を確認").press("Enter");
      const feed=await (await response).json();
      assert.ok(Number.isInteger(feed.unread)&&Number.isInteger(feed.pending));
      assert.equal(await auditor.locator("#notice-count").textContent(),"未読 "+feed.unread+"件　要対応 "+feed.pending+"件");
    });
    assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
  }finally{for(const context of contexts)await context.close().catch(()=>{});await fixture.close()}
};
