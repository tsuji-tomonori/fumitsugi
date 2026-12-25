const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");

module.exports=async function catalogViews141(browser,origin,folder=process.env.FUMITSUGI_CATALOG_VIEWS_DIR,guideCapture) {
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const fixture=await browser.newContext();
  const receipts=[];
  try {
    async function api(resource,method="GET",data,token="browser-fixture",status=200) {
      const res=await fixture.request.fetch(new URL("api/"+resource,origin).href,{
        method,data,headers:{Authorization:"Bearer "+token,"X-Test-Screen":"fixture"}});
      assert.equal(res.status(),status,resource);return res.json();
    }
    const scope=await api("groups","POST",{kind:"部署",name:"合成ページ権限",leaders:["browser-user"],members:["writer","usage-auditor"]},"browser-fixture",201);
    const group=await api("groups","POST",{kind:"プロジェクト",name:"合成ページ操作",leaders:["browser-user"],members:["writer","usage-auditor"]},"browser-fixture",201);
    for(let i=0;i<22;i++){
      const doc=await api("documents","POST",{project:group.id,viewers:[scope.id]},"browser-fixture",201);
      let revision=await api("documents/"+doc.id+"/revisions","POST",
        {expected:doc.sequence,title:"合成ページ文書 "+i,sections:[{heading:"概要",text:"確認用の文書です。"}]},"browser-fixture",201);
      if(revision.draft)revision=await api("documents/"+doc.id+"/votes","POST",
        {expected:revision.sequence,revision:revision.draft,accept:true},"review-fixture",200);
      assert.ok(revision.published);
    }
    const draftDoc=await api("documents","POST",{project:group.id,viewers:[scope.id],steps:["person/browser-user"]},"editor-fixture",201);
    await api("documents/"+draftDoc.id+"/revisions","POST",
      {expected:draftDoc.sequence,title:"合成ページ承認待ち",sections:[{heading:"概要",text:"確認用。"}]},"editor-fixture",201);
    const oldWork=await api("documents?workspace=true"),pending=oldWork.filter(row=>row.progress?.can_vote);
    const ordered=[...pending,...oldWork.filter(row=>!row.progress?.can_vote)];
    const metrics=(await api("documents")).filter(row=>row.can_view_metrics);
    assert.ok(ordered.length>=23&&metrics.length>=22&&pending.some(row=>row.id===draftDoc.id));
    for(const width of [1280,390]){
      const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:900},isMobile:width===390,hasTouch:width===390});
      try{
        const page=await context.newPage();page.setDefaultTimeout(30000);
        page.on("pageerror",error=>console.error("QA141",width,error.message));
        const activate=target=>width===390?target.tap():target.click();
        await page.addInitScript(()=>localStorage.setItem("access","browser-fixture"));
        const requests=[];page.on("request",r=>{const u=new URL(r.url());if(u.pathname.startsWith("/api/"))requests.push([r.method(),u.pathname,u.search])});
        const wait=(view,n)=>page.waitForResponse(r=>{const u=new URL(r.url());return u.pathname==="/api/catalog"&&u.searchParams.get("view")===view&&u.searchParams.get("number")===String(n)});
        const viewRows=()=>page.locator("article .entry");
        const select=(view,n)=>page.locator(`article [data-section-page="${n}"]`);
        async function open(view,n,expected){
          const received=wait(view,n);
          await page.goto(new URL((view==="workspace"?"#/workspace":"#/activity")+(n>1?"?p="+n:""),origin).href);
          const body=await (await received).json();
          await select(view,n).waitFor();
          assert.equal(body.total,expected.length);assert.deepEqual(body.rows,expected.slice((n-1)*10,n*10));
          assert.equal(await viewRows().count(),body.rows.length);
          assert.deepEqual(await viewRows().locator(view==="workspace"?"a.actionlink":"strong").allTextContents(),body.rows.map(row=>row.title));
          assert.ok(requests.every(r=>!(r[1]==="/api/documents"&&r[2]!==""&&!r[2].includes("document="))&&!(r[1]==="/api/documents"&&r[2]==="")));
          return body;
        }
        for(const [view,expected] of [["workspace",ordered],["metrics",metrics]]){
          requests.length=0;
          const first=await open(view,1,expected);
          if(view==="workspace"){
            assert.equal(first.pending_total,pending.length,"[workspace-paged-pending-first]");
            const heading=page.getByRole("heading",{name:"自分が担当する公開承認（"+pending.length+"件）",exact:true});
            await heading.waitFor();
            if(guideCapture&&width===1280)await guideCapture(page,"100-workspace-pending-first",heading);
          }
          const pager=page.getByRole("navigation",{name:"ページ送り",exact:true});
          const next=wait(view,2);await activate(pager.getByRole("link",{name:"次へ",exact:true}));const moved=await next;
          assert.deepEqual((await moved.json()).rows,expected.slice(10,20));await select(view,2).waitFor();
          assert.ok(requests.every(r=>r[0]==="GET"&&r[1]!=="/api/documents"));
          if(view==="workspace"){
            const item=expected.slice(10,20).find(row=>row.revision&&row.settings?.project===group.id)??expected[10];
            const entry=viewRows().getByRole("link",{name:item.title,exact:true}).first();
            await activate(entry);await page.getByRole("link",{name:"作業版一覧へ戻る",exact:true}).waitFor();
            const returning=wait(view,2);await activate(page.getByRole("link",{name:"作業版一覧へ戻る",exact:true}));
            assert.deepEqual((await (await returning).json()).rows,expected.slice(10,20));await select(view,2).waitFor();
          }
          const last=Math.ceil(expected.length/10);requests.length=0;await open(view,last,expected);
          if(folder){fs.mkdirSync(folder,{recursive:true});await page.screenshot({path:path.join(folder,width+"-"+view+".png"),fullPage:true,animations:"disabled"})}
          receipts.push({width,view,total:expected.length,last,rows:expected.slice((last-1)*10).length});
        }
        // 直前版はcatalogの一般ページだけをサポートする。view能力がなければ既存リストへ戻る。
        await page.route(url=>url.pathname==="/api/me"&&url.searchParams.get("catalog")==="true",async route=>{
          const response=await route.fetch(),body=await response.json();assert.equal(body.catalog_views,true);
          delete body.catalog_views;await route.fulfill({response,json:body});
        });
        requests.length=0;
        await page.goto(new URL("#/workspace",origin).href);
        await page.getByRole("heading",{name:"編集・承認",exact:true}).waitFor();
        await page.waitForFunction(n=>document.querySelectorAll("article .entry").length===n,ordered.length);
        assert.equal(await viewRows().count(),ordered.length);
        assert.ok(requests.some(r=>r[1]==="/api/documents"&&r[2]==="?workspace=true"));
        assert.ok(!requests.some(r=>r[1]==="/api/catalog"&&r[2].includes("view=")));
        requests.length=0;
        await page.goto(new URL("#/activity",origin).href);
        await page.getByRole("heading",{name:"閲覧状況",exact:true}).waitFor();
        await page.waitForFunction(n=>document.querySelectorAll("article .entry").length===n,metrics.length);
        assert.ok(requests.some(r=>r[1]==="/api/documents"&&r[2]===""));
        assert.ok(!requests.some(r=>r[1]==="/api/catalog"&&r[2].includes("view=")));
      }finally{await context.close()}
    }

    // 役割別のガイドには実際の執筆者・監査担当の入口で取得した画面を使用する。
    if(guideCapture){
      for(const [actor,view] of [["editor-fixture","workspace"],["reader-fixture-auditor","metrics"]]){
        const context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:900}});
        try{
          const page=await context.newPage();page.setDefaultTimeout(30000);
          await page.addInitScript(token=>localStorage.setItem("access",token),actor);
          const sourceRows=await api(view==="workspace"?"documents?workspace=true":"documents","GET",undefined,actor);
          const votes=view==="workspace"?sourceRows.filter(row=>row.progress?.can_vote):[];
          const expected=view==="workspace"?[...votes,...sourceRows.filter(row=>!row.progress?.can_vote)]:sourceRows.filter(row=>row.can_view_metrics);
          assert.ok(expected.length>10);
          const wait=n=>page.waitForResponse(r=>{const url=new URL(r.url());return url.pathname==="/api/catalog"&&url.searchParams.get("view")===view&&url.searchParams.get("number")===String(n)});
          const listPage=view==="workspace"?"#/workspace":"#/activity";
          const first=wait(1);await page.goto(new URL(listPage,origin).href);
          assert.equal((await (await first).json()).total,expected.length);
          await page.locator('article [data-section-page="1"]').waitFor();
          const next=wait(2);const pager=page.getByRole("navigation",{name:"ページ送り",exact:true});
          await pager.getByRole("link",{name:"次へ",exact:true}).click();
          const second=await (await next).json();
          assert.deepEqual(second.rows,expected.slice(10,20),view==="workspace"?"[workspace-paged-count]":"[metrics-paged-count]");
          await page.locator('article [data-section-page="2"]').waitFor();
          if(view==="workspace"){
            await guideCapture(page,"100-workspace-page-bounded",pager);
            const doc=second.rows.find(row=>row.revision)??second.rows[0];
            await page.locator('article a[href="#/workspace/'+doc.id+'"]').click();
            const back=page.getByRole("link",{name:"作業版一覧へ戻る",exact:true});await back.waitFor();
            await guideCapture(page,"100-workspace-page-return",back);
            const returned=wait(2);await back.click();const current=await(await returned).json();
            assert.deepEqual(current.rows,expected.slice(10,20),"[workspace-paged-return]");
            await page.locator('article [data-section-page="2"]').waitFor();
          }else{
            await guideCapture(page,"100-metrics-page-bounded",pager);
          }
        }finally{await context.close()}
      }
    }
    if(folder)fs.writeFileSync(path.join(folder,"observations.json"),JSON.stringify(receipts,null,2));
    return receipts;
  }finally{await fixture.close()}
};
