const assert=require("node:assert/strict");

module.exports=async function editorExternal166(browser,origin,guideCapture=async()=>{}){
  const setup=await browser.newContext(),observations=[];
  const href="https://example.test/author-guide?mode=read",revisedHref="https://example.test/author-guide?mode=edit#updated",paragraph="参照先を確認します。";
  const original="## 外部案内\n"+paragraph,updated="## 外部案内\n[参照先]("+href+")を確認します。";
  const revised=updated.replace(href,revisedHref);
  const writer={Authorization:"Bearer browser-fixture","X-Test-Screen":"fixture"};
  const reader={Authorization:"Bearer reader-fixture","X-Test-Screen":"fixture"};
  async function post(path,data,headers=writer,status=201){
    const response=await setup.request.post(new URL("api/"+path,origin).href,{headers,data});
    assert.equal(response.status(),status,path);return response.json();
  }
  async function get(path,headers=reader){
    const response=await setup.request.get(new URL("api/"+path,origin).href,{headers});
    assert.equal(response.status(),200,path);return response.json();
  }
  try{
    const audience=await post("groups",{kind:"部署",name:"外部リンクの合成閲覧範囲",leaders:["browser-user"],members:["reader"]});
    const project=await post("groups",{kind:"プロジェクト",name:"外部リンクの合成執筆範囲",leaders:["browser-user"]});
    for(const width of [1280,390]){
      const title="外部リンクの執筆確認 "+width,touch=width===390;
      const doc=await post("documents",{project:project.id,viewers:[audience.id]});
      const resource="documents/"+doc.id;
      let first=await post(resource+"/revisions",{expected:doc.sequence,title,sections:[{heading:"外部案内",text:paragraph}]});
      if(first.draft)first=await post(resource+"/votes",{expected:first.sequence,revision:first.draft,accept:true},{Authorization:"Bearer review-fixture","X-Test-Screen":"fixture"},200);
      const old=await get(resource);assert.equal(old.id,first.published);
      const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:touch?844:960},isMobile:touch,hasTouch:touch});
      const external=[],errors=[],documentWrites=[];
      try{
        await context.route(url=>url.hostname==="example.test",route=>{external.push(route.request().url());return route.abort()});
        const page=await context.newPage();await page.addInitScript(()=>localStorage.setItem("access","browser-fixture"));page.on("pageerror",e=>errors.push(e.message));page.setDefaultTimeout(30000);
        await page.goto(new URL("#/workspace/"+doc.id,origin).href);
        page.on("request",request=>{
          const url=new URL(request.url());
          if(url.pathname.startsWith("/api/"+resource+"/")&&request.method()!=="GET") documentWrites.push([request.method(),url.pathname]);
        });
        const button=name=>page.getByRole("button",{name,exact:true});
        const activate=target=>touch?target.tap():target.click();
        const source=page.locator("#body"),rich=page.locator("#rich-body");
        await source.waitFor();assert.equal(await source.inputValue(),original);
        await activate(button("整形編集"));
        const line=rich.locator('[data-rich-block="p"]').filter({hasText:paragraph});
        async function selectText(){
          await activate(line);await page.keyboard.press("Home");
          for(let i=0;i<3;i++)await page.keyboard.press("Shift+ArrowRight");
          assert.equal(await page.evaluate(()=>getSelection().toString()),"参照先");
        }
        async function link(target){
          let previous;
          const accepted=page.waitForEvent("dialog").then(async dialog=>{
            assert.equal(dialog.type(),"prompt");previous=dialog.defaultValue();
            if(target===null)await dialog.dismiss();else await dialog.accept(target);
          });
          await activate(button("リンク"));await accepted;
          return previous;
        }
        await selectText();await link("javascript:alert");
        assert.equal(await source.inputValue(),original,"[writer-link-reject-preserves]");
        assert.equal(await rich.locator("[data-rich-link]").count(),0);
        await selectText();await link(href);
        const linked=rich.locator("[data-rich-link]");
        await linked.waitFor();assert.equal(await linked.getAttribute("data-rich-link"),href);
        assert.equal(await linked.innerText(),"参照先");
        assert.equal(await source.inputValue(),updated,"[writer-link-rich-raw]");
        // An existing link is one editable unit, even when only part of its label is selected.
        await activate(linked);await page.keyboard.press("Home");await page.keyboard.press("Shift+ArrowRight");
        assert.equal(await page.evaluate(()=>getSelection().toString()),"参");
        const previousAddress=await link(revisedHref);
        console.log("QA384 updated link",width,JSON.stringify({source:await source.inputValue(),nested:await rich.locator("[data-rich-link] [data-rich-link]").count(),previousAddress}));
        assert.equal(await rich.locator("[data-rich-link] [data-rich-link]").count(),0,"[writer-existing-link-single]");
        assert.equal(await source.inputValue(),revised,"[writer-existing-link-updated]");
        assert.equal(previousAddress,href);
        const assertRevised=async()=>{
          assert.equal(await linked.count(),1);assert.equal(await linked.getAttribute("data-rich-link"),revisedHref);
          assert.equal(await linked.innerText(),"参照先");assert.equal(await source.inputValue(),revised);
        };
        await assertRevised();
        await activate(button("元に戻す"));assert.equal(await source.inputValue(),updated);
        assert.equal(await linked.getAttribute("data-rich-link"),href);
        await activate(button("やり直す"));await assertRevised();
        // A cancelled or unsafe target edit cannot change the label, URL, or history.
        await selectText();assert.equal(await link(null),revisedHref);await assertRevised();
        await selectText();assert.equal(await link("javascript:alert"),revisedHref);await assertRevised();
        // Crossing the existing link into adjacent prose does not create a nested link.
        await activate(line);await page.keyboard.press("Home");
        for(let i=0;i<4;i++)await page.keyboard.press("Shift+ArrowRight");
        assert.equal(await page.evaluate(()=>getSelection().toString()),"参照先を");
        let crossDialogs=0;
        const unexpected=async dialog=>{crossDialogs++;await dialog.accept(href);};
        page.on("dialog",unexpected);
        await activate(button("リンク"));
        await page.getByText("既存のリンクと本文をまたいで変更できません。リンク内の文字を選んでください。",{exact:true}).waitFor();
        page.off("dialog",unexpected);
        assert.equal(crossDialogs,0);await assertRevised();
        assert.equal(await rich.locator("[data-rich-link] [data-rich-link]").count(),0,"[writer-existing-link-boundary]");
        await activate(button("元に戻す"));assert.equal(await source.inputValue(),updated,"[writer-existing-link-history]");
        await activate(button("やり直す"));await assertRevised();
        // A caret inside a link can change its destination; submitting the same URL adds no undo step.
        await activate(line);await page.keyboard.press("Home");await page.keyboard.press("ArrowRight");
        assert.equal(await page.evaluate(()=>getSelection().toString()),"");
        assert.equal(await link(revisedHref),revisedHref);
        await assertRevised();
        // A range spanning two distinct links is rejected without mutating either.
        await activate(line);await page.keyboard.press("Home");
        for(let i=0;i<4;i++)await page.keyboard.press("ArrowRight");
        for(let i=0;i<2;i++)await page.keyboard.press("Shift+ArrowRight");
        assert.equal(await page.evaluate(()=>getSelection().toString()),"確認");
        await link(href);
        const twoLinks=await source.inputValue();
        assert.equal(twoLinks,revised.replace("確認","[確認]("+href+")"));
        assert.equal(await linked.count(),2);
        await activate(line);await page.keyboard.press("Home");
        for(let i=0;i<6;i++)await page.keyboard.press("Shift+ArrowRight");
        assert.equal(await page.evaluate(()=>getSelection().toString()),"参照先を確認");
        page.on("dialog",unexpected);await activate(button("リンク"));
        await page.getByText("既存のリンクと本文をまたいで変更できません。リンク内の文字を選んでください。",{exact:true}).waitFor();
        page.off("dialog",unexpected);
        assert.equal(crossDialogs,0);assert.equal(await source.inputValue(),twoLinks,"[writer-existing-link-two]");
        await activate(button("元に戻す"));await assertRevised();
        await activate(button("元に戻す"));assert.equal(await source.inputValue(),updated);
        await activate(button("やり直す"));await assertRevised();
        assert.deepEqual(documentWrites,[],"[writer-existing-link-no-write]");
        assert.deepEqual(external,[]);
        await activate(button("Markdown原文"));assert.equal(await source.inputValue(),revised);
        await activate(button("整形編集"));
        assert.equal(await linked.getAttribute("data-rich-link"),revisedHref);
        const saved=page.waitForResponse(r=>r.request().method()==="PUT"&&new URL(r.url()).pathname.endsWith("/personal-draft"));
        await activate(button("下書きを保存"));
        const savedResponse=await saved;assert.equal(savedResponse.status(),200);
        assert.equal(savedResponse.request().postDataJSON().text,revised);
        assert.deepEqual(documentWrites,[["PUT","/api/"+resource+"/personal-draft"]]);
        assert.equal((await get(resource+"/personal-draft",writer)).draft.text,revised);
        assert.equal((await get(resource)).id,old.id);
        await page.getByText("下書きを保存しました。",{exact:true}).waitFor();
        await page.reload();await activate(button("自分の作業を読み込む"));await activate(button("整形編集"));
        await linked.waitFor();assert.equal(await linked.getAttribute("data-rich-link"),revisedHref);
        assert.equal(await source.inputValue(),revised,"[writer-link-reloaded]");
        if(touch){assert.ok(await linked.isVisible(),"[guide-166-writer-link-reloaded-mobile]");await guideCapture(page,"166-writer-link-reloaded-mobile",linked);}else {assert.ok(await linked.isVisible(),"[guide-166-writer-link-reloaded-pc]");await guideCapture(page,"166-writer-link-reloaded-pc",linked);}
        const publication=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname.endsWith("/revisions"));
        await require("./publication145.cjs").submitPublication(page);
        const response=await publication;assert.equal(response.status(),201);
        const expected=[{heading:"外部案内",text:revised.split("\n").slice(1).join("\n")}];
        assert.deepEqual(response.request().postDataJSON().sections,expected);
        assert.deepEqual(documentWrites,[["PUT","/api/"+resource+"/personal-draft"],["POST","/api/"+resource+"/revisions"]]);
        let current=await response.json();
        if(current.draft)current=await post(resource+"/votes",{expected:current.sequence,revision:current.draft,accept:true},{Authorization:"Bearer review-fixture","X-Test-Screen":"fixture"},200);
        const view=await get(resource);assert.equal(view.id,current.published);assert.notEqual(view.id,old.id);
        assert.deepEqual(view.sections,expected,"[writer-link-publication]");
        const reading=await context.newPage();reading.on("pageerror",e=>errors.push(e.message));
        await reading.addInitScript(()=>localStorage.setItem("access","reader-fixture"));
        await reading.goto(new URL("#document/"+doc.id,origin).href);
        const linkView=reading.locator("#read-section-1").getByRole("link",{name:"参照先",exact:true});
        await linkView.waitFor({timeout:60000});
        assert.equal(await linkView.getAttribute("href"),revisedHref);
        assert.equal(await linkView.getAttribute("target"),"_blank");
        assert.deepEqual((await linkView.getAttribute("rel")).split(/\s+/).sort(),["noopener","noreferrer"]);
        assert.deepEqual(external,[],"[writer-link-no-automatic-fetch]");
        assert.deepEqual(errors,[]);
        observations.push(width);
      }finally{await context.close()}
    }
    return observations;
  }finally{await setup.close()}
};
