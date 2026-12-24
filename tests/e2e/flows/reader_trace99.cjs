const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const {execFileSync}=require("node:child_process");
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
    await context.addInitScript(()=>{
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
    });
    const page=await context.newPage();
    await page.goto(origin+"#document/"+doc.id);
    await page.getByRole("heading",{level:1,name:"画面通信99閲覧合成",exact:true}).waitFor({timeout:60000});
    const snapshot=()=>JSON.parse(execFileSync(python,["-m","tests.e2e.operation_snapshot99",doc.id],{encoding:"utf8"}));
    async function action(name,status,perform){
      await page.waitForLoadState("networkidle");
      const before=snapshot(), requests=new Map();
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
        assert.equal(res.status(),status);
        const url=new URL(req.url());
        assert.equal(url.pathname,"/api/"+resource+"/attachments/trace99-reader.txt");
        assert.deepEqual([...url.searchParams.entries()].sort(),[["revision",approved.published],["workspace","false"]]);
        if(status===200)assert.equal(await res.text(),"abc");
        else assert.ok(!(await res.text()).includes("abc"));
        assert.equal(downloads,status===200?1:0);
        assert.deepEqual(snapshot(),before);
        const report="build/evidence/browser.jsonl";
        fs.mkdirSync(path.dirname(report),{recursive:true});
        fs.appendFileSync(report,JSON.stringify({action:name,requests:[["GET","/api/documents/{key}/attachments/{name}",status,"revision=<revision>&workspace=false"]],
          storage_checked:true,download_count:downloads,revision_matched:true})+"\n");
      }finally{
        page.off("request",started);page.off("response",completed);page.off("download",count);
        await page.evaluate(()=>sessionStorage.removeItem("trace99-reader"));
      }
    }
    await action("attachment-allowed",200,()=>attachmentFlow(page,{name:"trace99-reader.txt",contents:"abc",revision:approved.published}));
    const revoked=await post(writer,grantResource+"/revocation",{expected:grant.generation},200);
    assert.equal(revoked.status,"取消済み");
    await action("attachment-revoked",404,async()=>{
      await page.getByRole("button",{name:"添付 · trace99-reader.txt",exact:true}).click();
      await page.locator("#operation-status[role=alert]").filter({hasText:"文書一覧から開き直してください"}).waitFor();
      assert.ok(!(await page.locator("#operation-status").textContent()).includes("abc"));
    });
    return 2;
  }finally{await fixture.close();await context.close()}
};
