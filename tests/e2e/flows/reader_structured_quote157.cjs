const assert=require("node:assert/strict");
const fs=require("node:fs"),path=require("node:path");
const name="構造化した引用の合成文書",attachment="照合票.txt",bytes=Buffer.from("構造引用の合成添付");
const cases=[
  {heading:"印刷の提出",text:"- **印刷の提出は4営業日以内。** 続き",query:"印刷の提出",answer:"- **印刷の提出は4営業日以内。",marks:["印刷の提出は4営業日以内。"],target:"li"},
  {heading:"点検証明",text:"|項目|条件|\n|---|---|\n|点検|**点検証明は7営業日以内。**|",query:"点検証明",answer:"|点検|**点検証明は7営業日以内。",marks:["点検","点検証明は7営業日以内。"],target:"tr"},
  {heading:"重複の確認",text:"重複の確認です。\n重複の確認です。",query:"重複の確認",answer:"重複の確認です。",marks:[],target:"section"},
  {heading:"コード確認値",text:"\x60\x60\x60settings\n**コードの確認値は42です。**\n\x60\x60\x60",query:"コードの確認値",answer:"**コードの確認値は42です。",marks:["**コードの確認値は42です。"],target:"pre"},
  {heading:"監査票の提出",text:"> 監査票の提出は毎月10日です。",query:"監査票の提出",answer:"> 監査票の提出は毎月10日です。",marks:["> 監査票の提出は毎月10日です。"],target:"p"},
  {heading:"添付資料",text:"添付資料は[照合票](./照合票.txt)です。",query:"添付資料",answer:"添付資料は[照合票](./照合票.txt)です。",marks:["添付資料は","照合票","です。"],target:"p"},
];

// 回答POSTの到着は、現在の閲覧権限の再確認・回答描画の完了とは異なる。
async function openCurrentQuote(page,panel,doc,test,sectionNumber,activate){
  const expectedHash="#/documents/"+doc.id+"?revision="+doc.revision+"&section="+sectionNumber;
  const expectedUrl=new URL(expectedHash,page.url()).href;
  assert.notEqual(page.url(),expectedUrl,"同じ節への既存URLを新しい引用移動とみなさない");
  await page.bringToFront();
  await page.waitForFunction(()=>document.visibilityState==="visible");
  await panel.getByRole("textbox",{name:"質問を入力",exact:true}).fill(test.query);
  const received=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/answers"&&r.request().method()==="POST");
  const checked=page.waitForResponse(r=>{
    const url=new URL(r.url());
    return r.request().method()==="GET"&&url.pathname==="/api/catalog"&&url.searchParams.getAll("references").includes(doc.id);
  });
  const [response,permission]=await Promise.all([
    received,checked,activate(panel.getByRole("button",{name:"質問する",exact:true}))
  ]);
  assert.equal(response.status(),200);
  assert.deepEqual(response.request().postDataJSON(),{query:test.query,document:doc.id},"[manual-reader-question-doc-scope]");
  const result=await response.json();assert.equal(result.status,"引用",test.query);
  assert.deepEqual(result.citations.map(hit=>[hit.document,hit.revision,hit.section,hit.text]),[[doc.id,doc.revision,sectionNumber,test.text]]);
  assert.equal(result.answer,test.answer,test.query);
  assert.equal(permission.status(),200);
  assert.deepEqual((await permission.json()).permitted.map(row=>[row.id,row.revision,!!row.requires_request]),[[doc.id,doc.revision,false]]);
  // 既存の前回答ではなく今回の質問と参照元を実DOMで確認し、performの処理完了後だけ操作する。
  const turn=panel.locator(".reader-turn").last();
  await turn.locator(".reader-question").getByText(test.query,{exact:true}).waitFor();
  const [hit]=result.citations;
  await turn.getByText("参照元："+hit.title+" · 第"+hit.number+"版 · §"+sectionNumber+" "+hit.heading,{exact:true}).waitFor();
  await panel.locator(".reader-ask:not([aria-busy='true']):enabled").waitFor();
  const citation=turn.getByRole("button",{name:"引用した版と節を開く",exact:true});
  await citation.waitFor();
  const openedRevision=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/documents/"+doc.id&&
    new URL(r.url()).searchParams.get("revision")===doc.revision&&r.request().method()==="GET");
  await activate(citation);
  const opened=await openedRevision;
  assert.equal(opened.status(),200);
  const view=await opened.json();
  assert.deepEqual([view.id,view.sections[sectionNumber-1].text],[doc.revision,test.text],"[manual-citation-version-read]");
  // アプリはpushStateによる同一文書内の移動。loadイベントではなく実URLと後続の実節表示を照合する。
  await page.waitForURL(url=>url.href===expectedUrl,{waitUntil:"commit"});
  return result;
}

module.exports=async function structuredQuotes157(browser,origin,folder=process.env.FUMITSUGI_STRUCTURED_QUOTE_DIR,guideCapture=async()=>{}){
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const fixture=await browser.newContext();
  try{
    async function post(resource,data,actor="browser-fixture",status=201){
      const response=await fixture.request.post(new URL("api/"+resource,origin).href,{headers:{Authorization:"Bearer "+actor,"X-Test-Screen":"fixture"},data});
      assert.equal(response.status(),status,resource);return response.json();
    }
    const audience=await post("groups",{kind:"部署",name:"構造引用の閲覧範囲",leaders:["writer"],members:["reader"]});
    const project=await post("groups",{kind:"プロジェクト",name:"構造引用の執筆範囲",leaders:["writer"]});
    const document=await post("documents",{project:project.id,viewers:[audience.id]},"editor-fixture");
    let revision=await post("documents/"+document.id+"/revisions",{expected:document.sequence,title:name,
      sections:cases.map(({heading,text})=>({heading,text})),attachments:[{name:attachment,data:bytes.toString("base64")}]},
    "editor-fixture");
    if(revision.draft)revision=await post("documents/"+document.id+"/votes",{expected:revision.sequence,revision:revision.draft,accept:true},"review-fixture",200);
    assert.ok(revision.published);
    const doc={id:document.id,revision:revision.published},observations=[];
    for(const width of [1280,390]){
      const touch=width===390;
      const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:900},isMobile:touch,hasTouch:touch,acceptDownloads:true});
      try{
        await context.addInitScript(({origin:allowed})=>{
          if(window.top===window&&location.origin===allowed)localStorage.setItem("access","reader-fixture");
        },{origin:new URL(origin).origin});
        const page=await context.newPage();page.setDefaultTimeout(30000);
        await page.goto(new URL("#/documents/"+doc.id,origin).href);
        await page.getByRole("heading",{name,level:1,exact:true}).waitFor();
        const panel=page.locator("#reader-panel-ai");
        const activate=target=>touch?target.tap():target.click();
        for(let i=0;i<cases.length;i++){
          const test=cases[i];
          if(touch)await activate(page.getByRole("button",{name:"AIを開く",exact:true}));
          else if(!await panel.evaluate(el=>el.open))await activate(panel.locator("summary"));
          let result;
          try{
            result=await openCurrentQuote(page,panel,doc,test,i+1,activate);
          }catch(error){
            const diagnostic=await page.evaluate(()=>({
              visible:document.visibilityState,open:document.querySelector("#reader-panel-ai")?.open,
              busy:document.querySelector(".reader-ask")?.getAttribute("aria-busy"),
              feedback:document.querySelector("[data-reader-answer-feedback]")?.textContent,
              turns:document.querySelectorAll(".reader-turn").length,
              lastQuestion:[...document.querySelectorAll(".reader-question")].at(-1)?.textContent,
              url:location.hash,
            })).catch(()=>null);
            console.error("[structured-quote-diagnostic]",JSON.stringify({width,section:i+1,query:test.query,diagnostic}));
            throw error;
          }
          const section=page.locator("#read-section-"+(i+1));
          await section.getByText("引用した節",{exact:true}).waitFor();
          await page.waitForFunction(({n,marks})=>{
            const selected=document.querySelector("#read-section-"+n);
            return selected?.classList.contains("citation-selected")&&selected.querySelectorAll("[data-reader-quote]").length===marks;
          },{n:i+1,marks:test.marks.length});
          const marked=section.locator("[data-reader-quote]");
          assert.deepEqual(await marked.allTextContents(),test.marks,"[structured-quote-exact] "+test.query);
          assert.equal(await page.locator(".reader-section:not(.citation-selected) [data-reader-quote]").count(),0);
          if(test.marks.length)assert.ok(await marked.evaluateAll((els,tag)=>els.every(el=>el.closest(tag)),test.target));
          else assert.equal(await section.locator("[data-reader-quote]").count(),0,"[structured-quote-ambiguous]");
          if(touch)assert.equal(await page.locator("#reader-drawer").isVisible(),false);
          if(test.query==="添付資料"){
            const link=section.getByRole("button",{name:"照合票",exact:true});
            const download=page.waitForEvent("download");
            const fileRequest=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/documents/"+doc.id+"/attachments/"+encodeURIComponent(attachment)&&r.request().method()==="GET");
            await activate(link);const actual=await fileRequest;
            assert.equal(actual.status(),200);assert.equal(new URL(actual.url()).searchParams.get("revision"),doc.revision);
            assert.deepEqual(await actual.body(),bytes);assert.deepEqual(fs.readFileSync(await (await download).path()),bytes,"[structured-quote-attachment]");
          }
          if(i===0){
            const target=marked.first().locator("xpath=ancestor::li[1]");
            if(touch){assert.ok(await target.isVisible(),"[guide-157-quote-list-mobile]");await guideCapture(page,"157-quote-list-mobile",target);} else {assert.ok(await target.isVisible(),"[guide-157-quote-list-pc]");await guideCapture(page,"157-quote-list-pc",target);}
          }
          if(i===1){
            const target=marked.first().locator("xpath=ancestor::tr[1]");
            if(touch){assert.ok(await target.isVisible(),"[guide-157-quote-table-mobile]");await guideCapture(page,"157-quote-table-mobile",target);} else {assert.ok(await target.isVisible(),"[guide-157-quote-table-pc]");await guideCapture(page,"157-quote-table-pc",target);}
          }
          if(i===2){
            const target=section;
            if(touch){assert.ok(await target.isVisible(),"[guide-157-quote-ambiguous-mobile]");await guideCapture(page,"157-quote-ambiguous-mobile",target);} else {assert.ok(await target.isVisible(),"[guide-157-quote-ambiguous-pc]");await guideCapture(page,"157-quote-ambiguous-pc",target);}
          }
          if(i===3){
            const target=marked.first().locator("xpath=ancestor::pre[1]");
            if(touch){assert.ok(await target.isVisible(),"[guide-157-quote-code-mobile]");await guideCapture(page,"157-quote-code-mobile",target);} else {assert.ok(await target.isVisible(),"[guide-157-quote-code-pc]");await guideCapture(page,"157-quote-code-pc",target);}
          }
          if(i===4){
            const target=marked.first().locator("xpath=ancestor::p[1]");
            if(touch){assert.ok(await target.isVisible(),"[guide-157-quote-blockquote-mobile]");await guideCapture(page,"157-quote-blockquote-mobile",target);} else {assert.ok(await target.isVisible(),"[guide-157-quote-blockquote-pc]");await guideCapture(page,"157-quote-blockquote-pc",target);}
          }
          if(i===5){
            const target=section.getByRole("button",{name:"照合票",exact:true});
            if(touch){assert.ok(await target.isVisible(),"[guide-157-quote-attachment-mobile]");await guideCapture(page,"157-quote-attachment-mobile",target);} else {assert.ok(await target.isVisible(),"[guide-157-quote-attachment-pc]");await guideCapture(page,"157-quote-attachment-pc",target);}
          }
          if(folder){
            assert.doesNotMatch(await page.locator("body").innerText(),/(?:browser|reader|review|login)-fixture|[\w.+-]+@[\w.-]+\.[a-z]{2,}|Bearer\s+\S+/i);
            fs.mkdirSync(folder,{recursive:true});await page.screenshot({path:path.join(folder,width+"-"+(i+1)+".png"),fullPage:true,animations:"disabled"});
          }
          observations.push({width,section:i+1,revision:doc.revision,marks:test.marks,answer:result.answer});
        }
      }finally{await context.close()}
    }
    if(folder)fs.writeFileSync(path.join(folder,"observations.json"),JSON.stringify(observations,null,2));
    return observations;
  }finally{await fixture.close()}
};

module.exports.openCurrentQuote=openCurrentQuote;
