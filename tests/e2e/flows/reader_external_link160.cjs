const assert=require("node:assert/strict");
const fs=require("node:fs"),path=require("node:path");
const title="外部リンクの合成確認",href="https://example.test/guide?mode=read",http="http://example.test/other";
const first="外部案内は[参照先]("+href+")です。";
const invalid=["[危険](javascript:alert)","[別方式](ftp://example.test/x)","[認証情報](https://name@invalid/x)",
  "[コード](https://example.test/code)","![画像](https://example.test/p.png)"];
const text=[first,"[HTTP参照]("+http+")",...invalid.slice(0,3),"\x60"+invalid[3]+"\x60",invalid[4]].join("\n");

module.exports=async function readerExternal160(browser,origin,folder=process.env.FUMITSUGI_EXTERNAL_LINK_DIR,guideCapture=async()=>{}){
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const fixture=await browser.newContext();
  try{
    async function post(resource,data,actor="browser-fixture",status=201){
      const response=await fixture.request.post(new URL("api/"+resource,origin).href,{headers:{Authorization:"Bearer "+actor,"X-Test-Screen":"fixture"},data});
      assert.equal(response.status(),status,resource);return response.json();
    }
    const audience=await post("groups",{kind:"部署",name:"外部案内の閲覧範囲",leaders:["writer"],members:["reader"]});
    const project=await post("groups",{kind:"プロジェクト",name:"外部案内の執筆範囲",leaders:["writer"]});
    const doc=await post("documents",{project:project.id,viewers:[audience.id]},"editor-fixture");
    let record=await post("documents/"+doc.id+"/revisions",{expected:doc.sequence,title,sections:[{heading:"外部案内",text}]},"editor-fixture");
    if(record.draft)record=await post("documents/"+doc.id+"/votes",{expected:record.sequence,revision:record.draft,accept:true},"review-fixture",200);
    assert.ok(record.published);
    const observed=[];
    for(const width of [1280,390]){
      const touch=width===390;
      const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:900},isMobile:touch,hasTouch:touch});
      const external=[];
      try{
        // 実外部通信は発生させず、利用者のリンク操作だけをブラウザーの実ナビゲーションで照合する。
        await context.route(url=>url.hostname==="example.test",route=>{
          external.push(route.request().url());
          return route.fulfill({status:200,contentType:"text/html; charset=utf-8",body:"<meta charset=utf-8><title>合成の参照先</title><p>合成の参照先</p>"});
        });
        await context.addInitScript(()=>localStorage.setItem("access","reader-fixture"));
        const page=await context.newPage();page.setDefaultTimeout(30000);
        await page.goto(new URL("#document/"+doc.id,origin).href);
        await page.getByRole("heading",{name:title,level:1,exact:true}).waitFor();
        const section=page.locator("#read-section-1");
        const links=section.getByRole("link");
        assert.equal(await links.count(),2,"[external-link-safe-only]");
        for(const [label,url] of [["参照先",href],["HTTP参照",http]]){
          const link=section.getByRole("link",{name:label,exact:true});
          assert.equal(await link.getAttribute("href"),url);assert.equal(await link.getAttribute("target"),"_blank");
          assert.deepEqual((await link.getAttribute("rel")).split(/\s+/).sort(),["noopener","noreferrer"]);
        }
        for(const value of invalid)assert.ok((await section.innerText()).includes(value),value);
        assert.equal(await section.locator("img,iframe,object,embed").count(),0,"[external-link-no-embed]");
        assert.deepEqual(external,[],"[external-link-no-automatic-fetch]");
        const activate=node=>touch?node.tap():node.click();
        const raw=page.getByRole("button",{name:"原文",exact:true});const preview=page.getByRole("button",{name:"プレビュー",exact:true});
        await activate(raw);const source=page.locator("[data-source-section='0']");
        assert.equal(await source.innerText(),"## 外部案内\n"+text);
        await activate(preview);assert.equal(await links.count(),2);
        const panel=page.locator("#reader-panel-ai");
        if(touch)await activate(page.getByRole("button",{name:"AIを開く",exact:true}));
        else if(!await panel.evaluate(el=>el.open))await activate(panel.locator("summary"));
        await panel.getByRole("textbox",{name:"質問を入力",exact:true}).fill("外部案内");
        const responsePromise=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/answers"&&r.request().method()==="POST");
        await activate(panel.getByRole("button",{name:"質問する",exact:true}));
        const response=await responsePromise;assert.equal(response.status(),200);
        const result=await response.json();assert.equal(result.answer,first);
        assert.deepEqual(result.citations.map(hit=>[hit.document,hit.revision,hit.section]),[[doc.id,record.published,1]]);
        await activate(panel.locator(".reader-turn").last().getByRole("button",{name:"引用した版と節を開く",exact:true}));
        await page.waitForURL(url=>url.hash.endsWith("revision="+record.published+"&section=1"));
        await section.getByText("引用した節",{exact:true}).waitFor();
        const link=section.getByRole("link",{name:"参照先",exact:true});
        await link.waitFor();
        assert.deepEqual(await section.locator("[data-reader-quote]").allTextContents(),["外部案内は","参照先","です。"],"[external-link-citation]");
        assert.equal(await link.getAttribute("href"),href);
        assert.deepEqual(external,[]);
        const previous=page.url();
        const [popup]=await Promise.all([page.waitForEvent("popup"),activate(link)]);
        await popup.waitForURL(href);
        assert.equal(popup.url(),href);
        await popup.getByText("合成の参照先",{exact:true}).waitFor();
        assert.equal(await popup.evaluate(()=>window.opener===null),true);
        assert.equal(page.url(),previous,"[external-link-explicit-popup]");
        assert.deepEqual(external,[href]);
        await popup.close();
        if(touch){assert.ok(await link.isVisible(),"[guide-160-external-citation-mobile]");await guideCapture(page,"160-external-citation-mobile",link);} else {assert.ok(await link.isVisible(),"[guide-160-external-citation-pc]");await guideCapture(page,"160-external-citation-pc",link);}
        if(folder){
          assert.doesNotMatch(await page.locator("body").innerText(),/(?:browser|reader|review|login)-fixture|[\w.+-]+@[\w.-]+\.[a-z]{2,}|Bearer\s+\S+/i);
          fs.mkdirSync(folder,{recursive:true});await page.screenshot({path:path.join(folder,width+"-external.png"),fullPage:true,animations:"disabled"});
        }
        observed.push({width,revision:record.published,links:2,externalRequests:external.length,quoted:3});
      }finally{await context.close()}
    }
    if(folder)fs.writeFileSync(path.join(folder,"observations.json"),JSON.stringify(observed,null,2));
    return observed;
  }finally{await fixture.close()}
};
