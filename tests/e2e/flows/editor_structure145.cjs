const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const {createHash}=require("node:crypto");

module.exports=async function editorStructure145(browser,origin,folder=process.env.FUMITSUGI_EDITOR_STRUCTURE_DIR,guideCapture){
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const fixture=await browser.newContext();
  const paragraph="精算票を確認します。";
  const raw="```settings\n## 設定用見出し\nvalue = [1,2]\n```\n> 変更しない注記";
  const original="## 概要\n"+paragraph+"\n\n"+raw;
  const digest=value=>createHash("sha256").update(value).digest("hex");
  const observations=[];
  try{
    async function api(resource,data,token="browser-fixture",status=201){const res=await fixture.request.post(new URL("api/"+resource,origin).href,{
      headers:{Authorization:"Bearer "+token,"X-Test-Screen":"fixture"},data});assert.equal(res.status(),status,resource);return res.json()}
    const project=await api("groups",{kind:"プロジェクト",name:"構造編集の合成検査",leaders:["browser-user"]});
    for(const width of [1280,390]){
      const touch=width===390;
      const context=await browser.newContext({locale:"ja-JP",isMobile:touch,hasTouch:touch,viewport:{width,height:touch?844:960}});
      try{
        const doc=await api("documents",{project:project.id});
        let record=await api("documents/"+doc.id+"/revisions",{expected:doc.sequence,title:"構造編集確認 "+width,sections:[{heading:"概要",text:paragraph+"\n\n"+raw}]});
        if(record.draft)record=await api("documents/"+doc.id+"/votes",{expected:record.sequence,revision:record.draft,accept:true},"review-fixture",200);
        assert.ok(record.published);
        const page=await context.newPage();page.setDefaultTimeout(30000);
        page.on("pageerror",error=>console.error("QA133 browser",width,error.message));
        await page.addInitScript(()=>{localStorage.setItem("access","browser-fixture");const fetch=window.fetch.bind(window);window.fetch=(input,init)=>{const url=new URL(input instanceof Request?input.url:input,location.href);if(url.origin!==location.origin||!url.pathname.startsWith("/api/"))return fetch(input,init);const headers=new Headers(init?.headers??(input instanceof Request?input.headers:{}));headers.set("X-Test-Screen","workspace");return fetch(input,{...init,headers})}});
        await page.goto(new URL("#/workspace/"+doc.id,origin).href);
        const button=name=>page.getByRole("button",{name,exact:true});const activate=target=>touch?target.tap():target.click();
        const source=page.locator("#body"),body=page.locator("#rich-body");
        const writes=[];page.on("request",req=>{if(new URL(req.url()).pathname.startsWith("/api/")&&req.method()!=="GET")writes.push(req.method())});
        await activate(button("整形編集"));
        const target=kind=>body.locator(`[data-rich-block="${kind}"]`).filter({hasText:paragraph}).first();
        async function focus(kind){const node=target(kind);await activate(node);await page.keyboard.press("Home");assert.ok(await node.evaluate(el=>document.activeElement===el));return node}
        const truth=async(expected,message)=>{assert.equal(await source.inputValue(),expected,message);assert.ok((await source.inputValue()).endsWith(raw));assert.deepEqual(writes,[])};
        const capture=async(name)=>{if(folder){const visible=await page.locator("body").innerText();const values=await page.locator("input:visible,textarea:visible").evaluateAll(nodes=>nodes.map(node=>node.value));assert.doesNotMatch([visible,...values].join(" "),/(?:browser|reader|review|login)-fixture|[\w.+-]+@[\w.-]+\.[a-z]{2,}|Bearer\s+\S+/i);fs.mkdirSync(folder,{recursive:true});await page.screenshot({path:path.join(folder,width+"-"+name+".png"),fullPage:true,animations:"disabled"})}};
        await focus("p");
        const session=await context.newCDPSession(page);
        for(let i=0;i<3;i++)await page.keyboard.press("Shift+ArrowRight");
        assert.equal(await page.evaluate(()=>getSelection().toString()),"精算票");
        const reading="せいさんひょう";
        await page.evaluate(()=>{window.compositionEvents=[];for(const type of ["compositionstart","compositionupdate","compositionend","beforeinput","input"])document.addEventListener(type,event=>{if(event.target.closest?.("#rich-body"))window.compositionEvents.push([type,event.data??null,event.isComposing??null,event.isTrusted,event.inputType??null])},true)});
        await session.send("Input.imeSetComposition",{text:reading,selectionStart:reading.length,selectionEnd:reading.length});
        assert.ok(await body.locator('p[data-rich-block="p"]').first().innerText().then(text=>text.startsWith(reading)));await truth(original,"変換中は原文を変更しない");
        await session.send("Input.imeSetComposition",{text:"",selectionStart:0,selectionEnd:0});
        const cancelled=await body.locator('p[data-rich-block="p"]').first().innerText();
        const cancelEvents=await page.evaluate(()=>window.compositionEvents);
        assert.ok(cancelEvents.some(row=>row[0]==="compositionend"&&row[1]===""));
        console.log("QA133 IME取消観測",width,JSON.stringify(cancelEvents),JSON.stringify(cancelled));
        await truth(original,"変換を取り消して選択前の原文を保持する");
        assert.equal(cancelled,paragraph,"取消後も整形済み本文を保持する");
        assert.equal(await page.evaluate(()=>getSelection().toString()),"精算票","[rich-ime-cancel-preserves] 取消前の選択も復元する");
        if(guideCapture&&!touch)await guideCapture(page,"100-rich-ime-cancel",body.locator('p[data-rich-block="p"]').first());
        await activate(button("元に戻す"));await truth(original,"取消だけでは履歴を増やさない");
        // 確定は取り消しと別の実入力経路。Ctrl+Z、やり直し後とも原文と比較する。
        await focus("p");for(let i=0;i<3;i++)await page.keyboard.press("Shift+ArrowRight");
        await session.send("Input.imeSetComposition",{text:reading,selectionStart:reading.length,selectionEnd:reading.length});
        await truth(original,"変換中は原文に反映しない");await session.send("Input.insertText",{text:"清算票"});
        const confirmed=original.replace("精算票","清算票");await truth(confirmed,"変換確定を原文へ反映する");
        assert.ok((await page.evaluate(()=>window.compositionEvents)).some(row=>row[0]==="compositionend"&&row[1]==="清算票"));
        await activate(button("元に戻す"));await truth(original,"変換確定の取り消し");
        await activate(button("やり直す"));await truth(confirmed,"変換確定のやり直し");
        await activate(button("元に戻す"));await truth(original,"構造編集前へ復帰");
        await session.detach();
        async function applyStyle(name) {
          const options=page.locator("#rich-tools .style-list");
          await activate(options.locator("summary"));
          await activate(options.getByRole("button",{name,exact:true}));
          assert.equal(await options.evaluate(el=>el.open),false);
        }
        await focus("p");await applyStyle("小見出し");
        await truth(original.replace(paragraph,"### "+paragraph),"小見出しへ変換");assert.equal(await target("h3").innerText(),paragraph);
        await capture("heading");
        await activate(button("元に戻す"));await truth(original,"見出し取り消し");await activate(button("やり直す"));await truth(original.replace(paragraph,"### "+paragraph),"見出しやり直し");
        await focus("h3");await activate(button("箇条書き"));await truth(original.replace(paragraph,"- "+paragraph),"箇条書き");assert.equal(await target("list").getAttribute("data-marker"),"-");
        await focus("list");await applyStyle("番号付きリスト");await truth(original.replace(paragraph,"1. "+paragraph),"[rich-structure-controls] 番号付きリスト");assert.equal(await target("list").getAttribute("data-marker"),"1.");
        if(guideCapture&&!touch)await guideCapture(page,"100-rich-structure-tools",page.locator("#rich-tools"));
        await capture("numbered-list");
        for(const [marker,state] of [["[ ]","todo"],["[x]","done"],["[ ]","todo"]]){
          await focus("list");await activate(button("チェックリスト"));
          await truth(original.replace(paragraph,"- "+marker+" "+paragraph),"[rich-checklist] 完了状態を切り替える");
          assert.equal(await target("list").getAttribute("data-list-kind"),state);
        }
        await focus("list");await applyStyle("節見出し");await truth(original.replace(paragraph,"## "+paragraph),"節見出し");assert.equal(await target("h2").innerText(),paragraph);
        await focus("h2");await activate(button("標準"));await truth(original,"標準本文に戻す");
        await focus("p");await activate(button("表を挿入"));
        const table=body.locator("table");await table.waitFor();
        const inserted=original.replace(paragraph,paragraph+"\n|項目|内容|\n|---|---|\n|入力|入力|");await truth(inserted,"表を挿入");
        const first=table.getByRole("textbox",{name:"表のセル 1",exact:true}).first();await activate(first);await page.keyboard.press("Home");
        await activate(button("表の行を追加"));await table.locator("tr").nth(2).waitFor();
        await truth(inserted.replace("|入力|入力|","|入力|入力|\n|||"),"表に空行を追加");
        const row=table.locator("tr").last();await activate(row.getByRole("textbox",{name:"表のセル 1",exact:true}));await page.keyboard.insertText("交通費");
        await activate(row.getByRole("textbox",{name:"表のセル 2",exact:true}));await page.keyboard.insertText("領収書");
        const final=inserted.replace("|入力|入力|","|入力|入力|\n|交通費|領収書|");await truth(final,"追加した表の行を編集");
        const cell=row.getByRole("textbox",{name:"表のセル 1",exact:true});
        await activate(cell);await page.keyboard.press("Home");for(let i=0;i<3;i++)await page.keyboard.press("Shift+ArrowRight");
        assert.equal(await page.evaluate(()=>getSelection().toString()),"交通費");
        const cellSession=await context.newCDPSession(page);
        try{
          await cellSession.send("Input.imeSetComposition",{text:"こうつうひ",selectionStart:5,selectionEnd:5});
          assert.equal(await cell.innerText(),"こうつうひ");await truth(final,"表セルの変換中も原文を保持する");
          await cellSession.send("Input.imeSetComposition",{text:"",selectionStart:0,selectionEnd:0});
          assert.equal(await cell.innerText(),"交通費");await truth(final,"表セルの変換取消も原文を保持する");
          assert.equal(await page.evaluate(()=>getSelection().toString()),"交通費","表セルの選択も復元する");
        }finally{await cellSession.detach()}
        assert.equal(await row.getByRole("textbox",{name:"表のセル 2",exact:true}).innerText(),"領収書","[rich-table-row]");
        if(guideCapture&&!touch)await guideCapture(page,"100-rich-table-row",row);
        await activate(button("Markdown原文"));await truth(final,"原文への往復");await activate(button("整形編集"));assert.equal(await row.getByRole("textbox",{name:"表のセル 2",exact:true}).innerText(),"領収書");
        await capture("table");
        const response=page.waitForResponse(r=>r.request().method()==="PUT"&&new URL(r.url()).pathname==="/api/documents/"+doc.id+"/personal-draft");
        await activate(button("下書きを保存"));const saved=await response;assert.equal(saved.status(),200);assert.equal(saved.request().postDataJSON().text,final);
        await page.getByText("下書きを保存しました。",{exact:true}).waitFor();await page.reload();await activate(button("自分の作業を読み込む"));await activate(button("整形編集"));
        assert.equal(await source.inputValue(),final);assert.equal(await body.locator("table tr").last().innerText(),"交通費\t領収書");assert.equal(await body.locator("pre").first().innerText(),"```settings\n## 設定用見出し\nvalue = [1,2]\n```");assert.deepEqual(writes,["PUT"]);
        const pub=await fixture.request.get(new URL("api/documents/"+doc.id,origin).href,{headers:{Authorization:"Bearer browser-fixture","X-Test-Screen":"fixture"}});assert.equal(pub.status(),200);const view=await pub.json();assert.equal(view.id,record.published);assert.equal(view.sections[0].text,paragraph+"\n\n"+raw);
        assert.equal(await body.locator("pre").first().innerText(),"```settings\n## 設定用見出し\nvalue = [1,2]\n```","[rich-fence-save]");
        if(guideCapture&&!touch)await guideCapture(page,"100-rich-raw-preserved",body.locator("pre").first());
        await capture("reloaded");const restored=await source.inputValue();
        const request=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/documents/"+doc.id+"/revisions");
        await require("./publication145.cjs").submitPublication(page);const publicationResponse=await request;assert.equal(publicationResponse.status(),201);
        assert.deepEqual(publicationResponse.request().postDataJSON().sections,[{heading:"概要",text:final.split("\n").slice(1).join("\n")}],"フェンス内部の見出しを誤って節に分割しない");
        let revised=await publicationResponse.json();if(revised.draft)revised=await api("documents/"+doc.id+"/votes",{expected:revised.sequence,revision:revised.draft,accept:true},"review-fixture",200);
        const current=await fixture.request.get(new URL("api/documents/"+doc.id,origin).href,{headers:{Authorization:"Bearer browser-fixture","X-Test-Screen":"fixture"}});assert.equal(current.status(),200);const currentView=await current.json();assert.equal(currentView.id,revised.published);assert.deepEqual(currentView.sections,[{heading:"概要",text:final.split("\n").slice(1).join("\n")}]);
        assert.deepEqual(writes,["PUT","POST"]);observations.push({width,source_sha256:digest(final),restored_sha256:digest(restored),original_published:true,operations:8,save_status:saved.status(),publication_status:publicationResponse.status(),sections:currentView.sections.length});
      }finally{await context.close()}
    }
    if(folder)fs.writeFileSync(path.join(folder,"observations.json"),JSON.stringify(observations,null,2));
    return observations;
  }finally{await fixture.close()}
};
