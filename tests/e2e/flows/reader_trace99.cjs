const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const {execFileSync}=require("node:child_process");
const {createHash}=require("node:crypto");
const {attachmentFlow}=require("./reader145.cjs");

module.exports=async function readerTrace99(browser,origin){
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const fixture=await browser.newContext(), context=await browser.newContext({locale:"ja-JP"});
  const python=process.env.FUMITSUGI_BROWSER_PYTHON||path.resolve(process.env.VIRTUAL_ENV||".venv","bin/python");
  try{
    async function post(token,resource,data,status=201){
      const reply=await fixture.request.post(origin+"api/"+resource,{headers:{Authorization:"Bearer "+token,"X-Test-Screen":"fixture"},data});
      assert.equal(reply.status(),status,resource);
      return reply.json();
    }
    const writer="editor-fixture", reviewer="review-fixture", reader="reader-fixture";
    const audience=await post(writer,"groups",{kind:"プロジェクト",name:"画面通信99閲覧者",leaders:["writer"],members:["reader","reviewer"]});
    const group=await post(writer,"groups",{kind:"プロジェクト",name:"画面通信99提供者",leaders:["writer","reviewer"],viewers:[audience.id]});
    const doc=await post(writer,"documents",{project:group.id,steps:["project_leader"],access_steps:["project_leader"]});
    const resource="documents/"+doc.id;
    const draft=await post(writer,resource+"/revisions",{expected:doc.sequence,title:"画面通信99閲覧合成",sections:[{heading:"手続",text:"合成閲覧本文"}],
      attachments:[{name:"trace99-reader.txt",data:"YWJj"}]});
    const approved=await post(reviewer,resource+"/votes",{expected:draft.sequence,revision:draft.draft,accept:true},200);
    assert.equal(approved.published,draft.draft);
    const access=await post(reader,resource+"/access-requests");
    const grantResource="access-requests/"+access.id;
    const grant=await post(reviewer,grantResource+"/votes",{expected:access.generation,accept:true},200);
    assert.equal(grant.status,"承認済み");
    await context.addInitScript(appOrigin=>{
      if(location.origin!==appOrigin||window!==window.top)return;
      localStorage.setItem("access","reader-fixture");
      const original=window.fetch.bind(window);
      window.fetch=(input,init)=>{
        const url=new URL(input instanceof Request?input.url:input,location.href);
        if(url.origin!==location.origin||!url.pathname.startsWith("/api/"))return original(input,init);
        const headers=new Headers(init?.headers??(input instanceof Request?input.headers:{}));
        headers.set("X-Test-Screen",location.hash.startsWith("#document/")?"documents":"initial");
        const action=sessionStorage.getItem("trace99-reader");
        if(action)headers.set("X-Test-Action",action);
        return original(input,{...init,headers});
      };
    },new URL(origin).origin);
    const page=await context.newPage();
    await page.goto(origin+"#document/"+doc.id);
    await page.getByRole("heading",{level:1,name:"画面通信99閲覧合成",exact:true}).waitFor({timeout:60000});
    const snapshot=()=>JSON.parse(execFileSync(python,["-m","tests.e2e.operation_snapshot99",doc.id],{encoding:"utf8"}));
    const physical=()=>JSON.parse(execFileSync(python,["-m","tests.e2e.trace99_snapshot"],{encoding:"utf8",maxBuffer:32*1024*1024}));
    const newDraft=await post(writer,resource+"/revisions",{
      expected:approved.sequence,title:"画面通信99閲覧合成新版",sections:[{heading:"手続",text:"合成閲覧新版"}],
      attachments:[{name:"trace99-reader.txt",data:"eHl6"}]});
    assert.equal(newDraft.published,approved.published);
    assert.notEqual(newDraft.draft,approved.published);
    const pending=snapshot();
    assert.equal(pending.doc.published,approved.published);
    assert.equal(pending.doc.draft,newDraft.draft);
    assert.equal(pending.revs.find(r=>r.record.id===approved.published).body.attachments[0].data,"YWJj");
    assert.equal(pending.revs.find(r=>r.record.id===newDraft.draft).body.attachments[0].data,"eHl6");
    const bytesHash=data=>createHash("sha256").update(Buffer.from(data,"base64")).digest("hex");
    const oldHash=bytesHash(pending.revs.find(r=>r.record.id===approved.published).body.attachments[0].data);
    const newHash=bytesHash(pending.revs.find(r=>r.record.id===newDraft.draft).body.attachments[0].data);
    assert.notEqual(oldHash,newHash);
    async function action(name,status,revision,contents,perform){
      await page.waitForLoadState("networkidle");
      const before=snapshot(), allBefore=physical(), requests=new Map();
      let downloads=0;
      const count=()=>downloads++;
      const started=req=>{if(new URL(req.url()).origin===new URL(origin).origin&&new URL(req.url()).pathname.startsWith("/api/"))requests.set(req,null)};
      const completed=res=>{if(requests.has(res.request()))requests.set(res.request(),res)};
      await page.evaluate(name=>sessionStorage.setItem("trace99-reader",name),name);
      page.on("request",started);page.on("response",completed);page.on("download",count);
      try{
        await perform();
        await page.waitForLoadState("networkidle");
        assert.equal(requests.size,1,"添付操作に余分な要求がない");
        const [[req,res]]=[...requests];
        assert.ok(res);
        assert.equal(req.method(),"GET");
        assert.equal(req.headers()["x-test-action"],name);
        assert.equal(req.headers()["authorization"],"Bearer "+reader);
        assert.equal(res.status(),status);
        const url=new URL(req.url());
        assert.equal(url.pathname,"/api/"+resource+"/attachments/trace99-reader.txt");
        assert.deepEqual([...url.searchParams.entries()].sort(),[["revision",revision],["workspace","false"]]);
        let payloadHash=null;
        if(status===200){
          assert.equal(await res.text(),contents);
          payloadHash=createHash("sha256").update(await res.body()).digest("hex");
          assert.equal(payloadHash,revision===approved.published?oldHash:newHash);
        }
        else {
          const body=await res.text();
          assert.ok(!body.includes("abc")&&!body.includes("xyz"));
        }
        assert.equal(downloads,status===200?1:0);
        assert.deepEqual(snapshot(),before);
        const after=physical();
        assert.deepEqual(after.objects,allBefore.objects);
        assert.deepEqual(after.invocations,allBefore.invocations);
        const keys=[...new Set([...Object.keys(allBefore.rows),...Object.keys(after.rows)])]
          .filter(k=>JSON.stringify(allBefore.rows[k])!==JSON.stringify(after.rows[k]));
        if(status===200){
          assert.deepEqual(keys.map(k=>k.split("/")[0]).sort(),["audit","audit-trace"]);
          assert.ok(keys.every(k=>!Object.hasOwn(allBefore.rows,k)));
          const [version,event]=after.rows[keys.find(k=>k.startsWith("audit/"))];
          assert.equal(version,1);
          assert.deepEqual([event.actor,event.document,event.revision,event.kind],["reader",doc.id,revision,"添付取得"]);
          const index=event.trace.replaceAll("-","")+"/"+event.id.slice(2);
          assert.deepEqual(after.rows["audit-trace/"+index],[1,{id:index,event:event.id}]);
        }else assert.deepEqual(keys,[]);
        const delta=status===200?["C audit","C audit-trace"]:[];
        const report="build/evidence/browser.jsonl";
        fs.mkdirSync(path.dirname(report),{recursive:true});
        fs.appendFileSync(report,JSON.stringify({action:name,requests:[["GET","/api/documents/{key}/attachments/{name}",status,"revision=<revision>&workspace=false"]],
          storage_checked:true,download_count:downloads,revision_matched:true,delta,
          revision:url.searchParams.get("revision"),published_revision:before.doc.published,attachment_sha256:payloadHash})+"\n");
      }finally{
        page.off("request",started);page.off("response",completed);page.off("download",count);
        await page.evaluate(()=>sessionStorage.removeItem("trace99-reader"));
      }
    }
    const download=(revision,contents)=>attachmentFlow(page,{name:"trace99-reader.txt",contents,revision});
    const denied=async()=>{
      await page.getByRole("button",{name:"添付 · trace99-reader.txt",exact:true}).click();
      await page.locator("#operation-status[role=alert]").filter({hasText:"文書一覧から開き直してください"}).waitFor();
      assert.ok(!/abc|xyz/.test(await page.locator("#operation-status").textContent()));
    };
    // 未承認の新版を同名添付の置換とみなさない。
    await action("attachment-allowed",200,approved.published,"abc",()=>download(approved.published,"abc"));
    const published=await post(reviewer,resource+"/votes",{expected:newDraft.sequence,revision:newDraft.draft,accept:true},200);
    assert.equal(published.published,newDraft.draft);
    assert.equal(published.draft,null);
    await page.getByRole("heading",{level:1,name:"画面通信99閲覧合成",exact:true}).waitFor();
    await action("attachment-stale-version",404,approved.published,null,denied);
    await page.reload();
    await page.getByRole("heading",{level:1,name:"画面通信99閲覧合成新版",exact:true}).waitFor({timeout:60000});
    await action("attachment-current-version",200,published.published,"xyz",()=>download(published.published,"xyz"));
    const revoked=await post(writer,grantResource+"/revocation",{expected:grant.generation},200);
    assert.equal(revoked.status,"取消済み");
    await action("attachment-revoked",404,published.published,null,denied);
    return 4;
  }finally{await fixture.close();await context.close()}
};
