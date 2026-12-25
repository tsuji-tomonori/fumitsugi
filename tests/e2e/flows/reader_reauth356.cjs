const assert=require("node:assert/strict");

module.exports=async function readerReauth356(browser,origin){
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const fixture=await browser.newContext();
  try{
    async function call(actor,path,method="GET",data,status=200){
      const response=await fixture.request.fetch(new URL("api/"+path,origin).href,{method,
        headers:{Authorization:"Bearer "+actor,"X-Test-Screen":"fixture"},data});
      assert.equal(response.status(),status,path+" "+await response.text());
      return response.json();
    }
    const fixtures=[];
    for(const [key,phrase,days] of [["a","申込甲精算",4],["b","申込乙資料",7]]){
      const audienceBody={kind:"部署",name:"会話再認可"+key,leaders:["writer"],members:["reader"]};
      const audience=await call("browser-fixture","groups","POST",audienceBody,201);
      const project=await call("browser-fixture","groups","POST",{kind:"プロジェクト",name:"質問元"+key,leaders:["writer"]},201);
      const doc=await call("editor-fixture","documents","POST",{project:project.id,viewers:[audience.id],steps:[]},201);
      const text=phrase+"の期限は毎月"+days+"日です。";
      const revised=await call("editor-fixture","documents/"+doc.id+"/revisions","POST",{
        title:"質問の合成資料"+key,expected:doc.sequence,sections:[{heading:phrase,text}],
      },201);
      assert.ok(revised.published);
      fixtures.push({doc:doc.id,revision:revised.published,phrase,text,title:"質問の合成資料"+key,audience,audienceBody});
    }
    const [a,b]=fixtures;
    const external=[],errors=[];
    async function reader(legacy=false){
      const context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:850}});
      await context.addInitScript(()=>localStorage.setItem("access","reader-fixture"));
      await context.route("**/*",route=>{
        if(new URL(route.request().url()).origin===new URL(origin).origin)return route.continue();
        external.push(route.request().url());return route.abort();
      });
      if(legacy)await context.route(url=>url.pathname==="/api/me"&&url.searchParams.get("catalog")==="true",async route=>{
        const actual=await route.fetch(),body=await actual.json();
        assert.equal(body.catalog_paging,true);
        delete body.catalog_paging;delete body.catalog_views;
        await route.fulfill({response:actual,json:body});
      });
      const page=await context.newPage();page.on("pageerror",error=>errors.push(error.message));
      await page.goto(origin+"#/documents/"+a.doc);
      await page.getByRole("heading",{name:a.title,level:1,exact:true}).waitFor({timeout:60000});
      const panel=page.locator("#reader-panel-ai");
      if(!await panel.evaluate(el=>el.open))await panel.locator("summary").click();
      return {context,page,panel,field:panel.getByRole("textbox",{name:"質問を入力",exact:true}),
        scope:panel.locator("#reader-scope"),ask:panel.getByRole("button",{name:"質問する",exact:true})};
    }
    const current=await reader();
    const {context,page,panel,field,scope,ask}=current;
    const responseFor=path=>r=>new URL(r.url()).pathname===path;
    async function submit(target,mode,refs,allowed,fail=false){
      await scope.selectOption(mode);
      await field.fill(target.phrase);
      const turns=panel.locator(".reader-turn"),before=await turns.count();
      const answer=page.waitForResponse(responseFor("/api/answers"));
      const catalog=page.waitForResponse(responseFor("/api/catalog"));
      await ask.click();
      const actual=await answer;assert.equal(actual.status(),200);
      assert.deepEqual(actual.request().postDataJSON(),mode==="all"?{query:target.phrase}:{query:target.phrase,document:a.doc});
      const result=await actual.json();
      assert.equal(result.answer,target.text);
      assert.deepEqual(result.citations.map(c=>[c.document,c.revision,c.section]),[[target.doc,target.revision,1]]);
      const checked=await catalog;
      assert.equal(checked.status(),fail?503:200);
      assert.deepEqual([...new URL(checked.url()).searchParams],refs.map(doc=>["references",doc]).sort((x,y)=>x[1].localeCompare(y[1])));
      if(fail){
        await page.getByRole("alert").filter({hasText:/閲覧権限を確認できませんでした/}).waitFor();
        // 通信の通知だけでなく、会話そのものが再描画されたことを待って全旧根拠の不在を観測する。
        await panel.getByText("参照元の閲覧権限を確認できませんでした。もう一度質問してください。",{exact:true}).first().waitFor();
        assert.equal(await field.inputValue(),target.phrase);
        assert.equal(await turns.count(),before);
        assert.equal(await panel.getByRole("button",{name:"引用した版と節を開く",exact:true}).count(),0);
        return;
      }
      const data=await checked.json();
      const pairs=data.permitted.map(r=>[r.id,r.revision]).sort((x,y)=>x[0].localeCompare(y[0]));
      assert.deepEqual(pairs,allowed.map(d=>[d.doc,d.revision]).sort((x,y)=>x[0].localeCompare(y[0])));
      await page.waitForFunction(n=>document.querySelectorAll("#reader-panel-ai .reader-turn").length===n,before+1);
      assert.equal(await turns.last().getByText(target.text,{exact:true}).count(),1);
      assert.equal(await field.inputValue(),"");
    }
    try{
      await submit(a,"document",[a.doc],[a]);
      await submit(b,"all",[a.doc,b.doc],[a,b]);
      assert.equal(await panel.getByRole("button",{name:"引用した版と節を開く",exact:true}).count(),2);
      assert.equal(await panel.getByText(a.text,{exact:true}).count(),1);
      const updated=await call("browser-fixture","groups/"+b.audience.id,"PUT",{...b.audienceBody,members:[],expected:b.audience.generation});
      assert.ok(updated.generation>b.audience.generation);
      const denied=await fixture.request.get(origin+"api/documents/"+b.doc+"?revision="+b.revision,{headers:{Authorization:"Bearer reader-fixture","X-Test-Screen":"fixture"}});
      assert.equal(denied.status(),404);assert.ok(!(await denied.text()).includes(b.text));
      await submit(a,"document",[a.doc,b.doc],[a]);
      assert.equal(await panel.getByText(b.text,{exact:true}).count(),0,"[reader-reauth-revoked]");
      assert.equal(await panel.getByText("引用した版を参照できません。",{exact:true}).count(),1);
      assert.equal(await panel.getByText(a.text,{exact:true}).count(),2,"[reader-reauth-permitted]");
      assert.equal(await panel.getByRole("button",{name:"引用した版と節を開く",exact:true}).count(),2);
      // 回答自体は実API 200。認可再確認のみを一時障害とし、旧回答を再表示せず入力を残す。
      await page.route(url=>url.pathname==="/api/catalog"&&url.searchParams.has("references"),route=>route.fulfill({status:503,json:{detail:"合成再認可の一時障害"}}),{times:1});
      await submit(a,"document",[a.doc],[],true);
      assert.equal(await panel.getByText(a.text,{exact:true}).count(),0,"[reader-reauth-unconfirmed]");
      assert.equal(await panel.getByText("参照元の閲覧権限を確認できませんでした。もう一度質問してください。",{exact:true}).count(),2);
      await submit(a,"document",[a.doc],[a]);
      assert.equal(await panel.getByText(a.text,{exact:true}).count(),1,"[reader-reauth-retry]");
      assert.equal(await panel.getByRole("button",{name:"引用した版と節を開く",exact:true}).count(),1);
      // 別の版に差し替えず、残る許可済みの引用だけを実HTTPで開く。
      const reading=page.waitForResponse(responseFor("/api/documents/"+a.doc));
      await panel.getByRole("button",{name:"引用した版と節を開く",exact:true}).last().click();
      const fixed=await reading;assert.equal(fixed.status(),200);
      assert.equal(new URL(fixed.url()).searchParams.get("revision"),a.revision);
      await page.locator("#read-section-1 [data-reader-quote]").getByText(a.text,{exact:true}).waitFor();
    }finally{await context.close();}
    const legacy=await reader(true);
    try{
      const observed=[];
      const watch=r=>{if(new URL(r.url()).pathname.startsWith("/api/"))observed.push([r.method(),new URL(r.url()).pathname,new URL(r.url()).search]);};
      legacy.page.on("request",watch);
      const answer=legacy.page.waitForResponse(responseFor("/api/answers"));
      const documentList=legacy.page.waitForResponse(responseFor("/api/documents"));
      await legacy.field.fill(a.phrase);await legacy.ask.click();
      const actual=await answer;assert.equal(actual.status(),200);
      const read=await documentList;assert.equal(read.status(),200);
      assert.ok((await read.json()).some(row=>row.id===a.doc&&row.revision===a.revision));
      await legacy.panel.locator(".reader-turn").last().getByText(a.text,{exact:true}).waitFor();
      assert.deepEqual(observed,[["POST","/api/answers",""],["GET","/api/documents",""]],"[reader-reauth-legacy-capability]");
    }finally{await legacy.context.close();}
    assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
    return 6;
  }finally{await fixture.close()}
};
