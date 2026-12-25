const assert=require("node:assert/strict"),fs=require("node:fs/promises");
const {workbookFixture}=require("../markdown-intake.cjs");
const {submitPublication}=require("./publication145.cjs");

module.exports=async function formattedLink196(browser,portal,capture=async()=>{}){
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const fixture=await browser.newContext(),seen=[];
  const host="https://example.test/",firstHref=host+"reference",outerHref=host+"outer",editedHref=host+"edit";
  const filename="書式付き添付.xlsx",bytes=workbookFixture(196);
  const firstLine="提出期限は[**参照先**]("+firstHref+")です。";
  const codeLine="`[コード]("+host+"code)`";
  const imageLine="![画像]("+host+"image.png)";
  const dangerous="[危険](javascript:alert)";
  const originalBody=[firstLine,"**[外側参照]("+outerHref+")**","[==**資料**==](./"+filename+")",
    "[追記先]("+editedHref+")",codeLine,imageLine,dangerous].join("\n");
  const original="## 提出期限\n"+originalBody;
  async function api(path,method="GET",data,status=200,token="browser-fixture"){
    const response=await fixture.request.fetch(new URL("api/"+path,portal).href,{
      method,data,headers:{Authorization:"Bearer "+token,"X-Test-Screen":"fixture"},
    });
    assert.equal(response.status(),status,path+" "+await response.text());return response.json();
  }
  async function publish(resource,result){
    if(result.draft)result=await api(resource+"/votes","POST",{expected:result.sequence,revision:result.draft,accept:true},200,"review-fixture");
    assert.ok(result.published);return result;
  }
  async function style(locator,strong,mark){
    await locator.waitFor();
    assert.deepEqual(await locator.evaluate(el=>["strong","mark"].map(tag=>!!(el.closest(tag)||el.querySelector(tag)))),[strong,mark]);
  }
  try{
    const writerIdentity=await api("me","GET",undefined,200,"editor-fixture");
    const readerIdentity=await api("me","GET",undefined,200,"reader-fixture");
    assert.deepEqual([writerIdentity.subject,writerIdentity.admin,readerIdentity.subject,readerIdentity.admin],["writer",false,"reader",false]);
    for(const width of [1280,390]){
      const touch=width===390,title="書式付き参照先 "+width;
      const audience=await api("groups","POST",{kind:"部署",name:"書式付き参照の閲覧範囲 "+width,leaders:["writer"],members:["reader"]},201);
      const project=await api("groups","POST",{kind:"プロジェクト",name:"書式付き参照の執筆範囲 "+width,leaders:["writer"]},201);
      const doc=await api("documents","POST",{project:project.id,viewers:[audience.id]},201,"editor-fixture");
      const resource="documents/"+doc.id;
      const attachment={name:filename,data:bytes.toString("base64")};
      const first=await publish(resource,await api(resource+"/revisions","POST",{expected:doc.sequence,title,
        sections:[{heading:"提出期限",text:originalBody}],attachments:[attachment]},201,"editor-fixture"));
      const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:touch?844:960},isMobile:touch,hasTouch:touch,acceptDownloads:true});
      const external=[],errors=[];
      let readingContext;
      const intercept=route=>{
          external.push(route.request().url());
          return route.fulfill({status:200,contentType:"text/html; charset=utf-8",body:"<meta charset=utf-8><title>合成参照先</title><p>合成参照先</p>"});
      };
      try{
        await context.route(url=>url.hostname==="example.test",intercept);
        const writer=await context.newPage();writer.on("pageerror",error=>errors.push(error.message));
        await writer.addInitScript(()=>localStorage.setItem("access","editor-fixture"));
        await writer.goto(new URL("#/workspace/"+doc.id,portal).href);
        const activate=node=>touch?node.tap():node.click();
        const button=name=>writer.getByRole("button",{name,exact:true});
        const raw=writer.locator("#body"),rich=writer.locator("#rich-body");
        await raw.waitFor();assert.equal(await raw.inputValue(),original);
        await activate(button("整形編集"));
        const editLink=href=>rich.locator("[data-rich-link]").filter({hasText:href===firstHref?"参照先":href===outerHref?"外側参照":href===editedHref?"追記先":"資料"});
        async function richState(){
          assert.equal(await rich.locator("[data-rich-link]").count(),4);
          await style(editLink(firstHref),true,false);await style(editLink(outerHref),true,false);
          await style(editLink("./"+filename),true,true);
          assert.equal(await editLink(firstHref).innerText(),"参照先");
          assert.equal(await editLink("./"+filename).getAttribute("data-rich-link"),"./"+filename);
          assert.equal(await rich.locator("code").getByText("[コード]("+host+"code)",{exact:true}).count(),1);
          assert.equal(await rich.locator("img,iframe,object,embed").count(),0);
          assert.deepEqual(external,[]);
        }
        await richState();
        const paragraph=rich.locator('p[data-rich-block="p"]').filter({hasText:/^追記先$/});
        async function select(){
          await activate(paragraph);await writer.keyboard.press("Home");await writer.keyboard.press("Shift+End");
          assert.equal(await writer.evaluate(()=>getSelection().toString()),"追記先");
        }
        await select();await activate(button("太字"));
        await select();await activate(button("マーカー"));
        const live=await editLink(editedHref).evaluate(el=>{
          const nodes=[el,...el.querySelectorAll("*")];
          for(let parent=el.parentElement;parent&&parent.closest("#rich-body");parent=parent.parentElement)nodes.push(parent);
          return {html:el.closest("p").outerHTML,
            formatted:[nodes.some(node=>Number.parseInt(getComputedStyle(node).fontWeight,10)>=600),
              nodes.some(node=>node.tagName==="MARK"||getComputedStyle(node).backgroundColor==="rgb(255, 235, 159)") ]};
        });
        const updated=await raw.inputValue();
        console.log("QA196 live formatting",width,JSON.stringify(live),JSON.stringify(updated));
        assert.deepEqual(live.formatted,[true,true]);assert.notEqual(updated,original);
        assert.ok(updated.includes(firstLine)&&updated.includes(codeLine)&&updated.includes(imageLine)&&updated.includes(dangerous));
        await activate(button("Markdown原文"));assert.equal(await raw.inputValue(),updated);
        await activate(button("整形編集"));await richState();await style(editLink(editedHref),true,true);
        await activate(writer.locator("#preview"));
        const previewLink=writer.locator("#preview-content [title='"+editedHref+"']");
        await style(previewLink,true,true);
        assert.equal(await previewLink.innerText(),"追記先");
        const saved=writer.waitForResponse(r=>r.request().method()==="PUT"&&new URL(r.url()).pathname.endsWith("/personal-draft"));
        await activate(button("下書きを保存"));const save=await saved;assert.equal(save.status(),200);
        assert.equal(save.request().postDataJSON().text,updated);
        const draft=(await api(resource+"/personal-draft","GET",undefined,200,"editor-fixture")).draft;
        assert.equal(draft.text,updated);assert.deepEqual(draft.attachments,[attachment]);
        assert.equal((await api(resource,"GET",undefined,200,"reader-fixture")).id,first.published);
        await writer.getByText("下書きを保存しました。",{exact:true}).waitFor();
        await writer.reload();await activate(button("自分の作業を読み込む"));await activate(button("整形編集"));
        assert.equal(await raw.inputValue(),updated,"[formatted-link-draft-roundtrip]");
        await richState();await style(editLink(editedHref),true,true);
        if(touch)await capture(writer,"196-formatted-link-writer-mobile",editLink(editedHref),{centerTarget:true});
        else await capture(writer,"196-formatted-link-writer-pc",editLink(editedHref),{centerTarget:true});
        const submitted=writer.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/"+resource+"/revisions");
        await submitPublication(writer);const response=await submitted;assert.equal(response.status(),201);
        const version=await publish(resource,await response.json());
        const view=await api(resource,"GET",undefined,200,"reader-fixture");
        assert.equal(view.id,version.published);assert.notEqual(view.id,first.published);
        assert.deepEqual(view.sections,[{heading:"提出期限",text:updated.split("\n").slice(1).join("\n")}],"[formatted-link-publication]");
        // Entrypoint generated by navigation.address("文書", id); use an independent reader session.
        readingContext=await browser.newContext({locale:"ja-JP",viewport:{width,height:touch?844:960},isMobile:touch,hasTouch:touch,acceptDownloads:true});
        await readingContext.route(url=>url.hostname==="example.test",intercept);
        const page=await readingContext.newPage();page.on("pageerror",error=>{errors.push(error.message);console.error("QA196 reader",error.message)});
        await page.addInitScript(()=>localStorage.setItem("access","reader-fixture"));
        const opened=page.waitForResponse(r=>r.request().method()==="GET"&&new URL(r.url()).pathname==="/api/"+resource);
        await page.goto(new URL("#document/"+doc.id,portal).href);
        const opening=await opened;assert.equal(opening.status(),200);assert.equal((await opening.json()).id,view.id);
        const section=page.locator("#read-section-1");
        const externalLink=label=>section.getByRole("link",{name:label,exact:true});
        const inline=section.getByRole("button",{name:"資料",exact:true});
        await style(externalLink("参照先"),true,false);
        await style(externalLink("外側参照"),true,false);
        await style(externalLink("追記先"),true,true);
        await style(inline,true,true);
        for(const [label,href] of [["参照先",firstHref],["外側参照",outerHref],["追記先",editedHref]]){
          const link=externalLink(label);
          assert.equal(await link.getAttribute("href"),href);
          assert.equal(await link.getAttribute("target"),"_blank");
          assert.deepEqual((await link.getAttribute("rel")).split(/\s+/).sort(),["noopener","noreferrer"]);
        }
        assert.equal(await section.getByRole("link").count(),3);
        assert.equal(await section.locator("img,iframe,object,embed").count(),0);
        assert.ok((await section.innerText()).includes(dangerous));
        assert.deepEqual(external,[],"[formatted-link-safety]");
        const panel=page.locator("#reader-panel-ai");
        if(touch)await activate(page.getByRole("button",{name:"AIを開く",exact:true}));
        else if(!await panel.evaluate(el=>el.open))await activate(panel.locator("summary"));
        await panel.getByRole("textbox",{name:"質問を入力",exact:true}).fill("提出期限");
        const answered=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/answers");
        await activate(panel.getByRole("button",{name:"質問する",exact:true}));
        const answer=await answered;assert.equal(answer.status(),200);
        const actual=await answer.json();assert.equal(actual.answer,firstLine);
        assert.deepEqual(actual.citations.map(x=>[x.document,x.revision,x.section]),[[doc.id,view.id,1]]);
        await activate(panel.getByRole("button",{name:"引用した版と節を開く",exact:true}));
        await page.waitForURL(url=>url.hash.endsWith("revision="+view.id+"&section=1"));
        await section.getByText("引用した節",{exact:true}).waitFor();
        assert.deepEqual(await section.locator("[data-reader-quote]").allTextContents(),["提出期限は","参照先","です。"],"[formatted-link-quote]");
        await style(externalLink("参照先"),true,false);
        // 引用を開いた直後、撮影のためスクロールする前から実際に操作できる位置であること。
        async function citationState(){
          const state=await externalLink("参照先").evaluate(async el=>{
            await new Promise(requestAnimationFrame);await new Promise(requestAnimationFrame);
            const rect=el.getBoundingClientRect(),hit=document.elementFromPoint(rect.left+rect.width/2,rect.top+rect.height/2);
            return {visible:Boolean(hit&&(hit===el||el.contains(hit))),mode:document.documentElement.dataset.mode,
              scroll:scrollY,y:rect.top,toolbar:document.querySelector(".view-modes").getBoundingClientRect().bottom,
              hit:hit?.tagName||""};
          });
          assert.ok(state.visible,"[formatted-link-citation-visible] "+JSON.stringify(state));
          console.log("QA196 quoted link target",width,JSON.stringify(state));
        }
        await citationState();
        const theme=page.getByRole("combobox",{name:"表示モード",exact:true});
        for(const mode of ["dark","light"]){
          await theme.selectOption(mode);
          assert.equal(await page.locator("html").getAttribute("data-mode"),mode);
          await citationState();
        }
        assert.deepEqual(external,[]);
        if(touch)await capture(page,"196-formatted-link-reader-mobile",externalLink("参照先"),{centerTarget:true});
        else await capture(page,"196-formatted-link-reader-pc",externalLink("参照先"),{centerTarget:true});
        const [popup]=await Promise.all([page.waitForEvent("popup"),activate(externalLink("参照先"))]);
        await popup.waitForURL(firstHref);await popup.getByText("合成参照先",{exact:true}).waitFor();
        assert.equal(await popup.evaluate(()=>window.opener===null),true);
        assert.deepEqual(external,[firstHref]);await popup.close();
        const pin=r=>decodeURIComponent(new URL(r.url()).pathname)==="/api/"+resource+"/attachments/"+filename;
        const loaded=page.waitForResponse(pin),download=page.waitForEvent("download");
        await activate(inline);const received=await loaded;assert.equal(received.status(),200);
        assert.equal(new URL(received.url()).searchParams.get("revision"),view.id);
        assert.deepEqual(await received.body(),bytes);
        const file=await download;assert.equal(file.suggestedFilename(),filename);
        assert.deepEqual(await fs.readFile(await file.path()),bytes,"[formatted-link-same-file]");
        // 現在の所属を外し、同じ装飾済みのボタンからは旧権限を再利用しない。
        const group=await api("groups");
        const before=group.find(value=>value.id===audience.id);assert.ok(before);
        await api("groups/"+audience.id,"PUT",{kind:before.kind,name:before.name,leaders:before.leaders,members:[],parent:before.parent,
          viewers:before.viewers,steps:before.steps,access_steps:before.access_steps,auto_values:before.auto_values,aliases:before.aliases,
          keywords:before.keywords,exclusions:before.exclusions,expected:before.generation});
        let deniedDownloads=0;page.on("download",()=>deniedDownloads++);
        const refused=page.waitForResponse(pin);await activate(inline);
        const denied=await refused;assert.equal(denied.status(),404);
        assert.equal(new URL(denied.url()).searchParams.get("revision"),view.id);
        assert.equal(deniedDownloads,0);assert.ok(!(await denied.body()).includes(bytes),"[formatted-link-revoked]");
        const alert=page.locator("#operation-status[role=alert]").filter({hasText:/^この添付を取得できません。文書一覧から開き直してください。$/});
        await alert.waitFor();
        if(touch)await capture(page,"196-formatted-link-denied-mobile",alert);
        else await capture(page,"196-formatted-link-denied-pc",alert);
        assert.deepEqual(errors,[]);
        seen.push(width);
      }finally{if(readingContext)await readingContext.close();await context.close()}
    }
    return seen;
  }finally{await fixture.close()}
};
