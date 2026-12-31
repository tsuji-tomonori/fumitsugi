const assert = require("node:assert/strict");
const fs = require("node:fs");
const {submitPublication} = require("./flows/publication145.cjs");
const text = "帰着後5営業日以内に提出してください。\n|区分|種類|\n|:---|---:|\n|交通費|領収書|\n\n```settings\noptions = []\n```\n\n[精算票](<./旅費 精算書.xlsx>)";
function signIn(page) {
 return page.addInitScript(()=>{
   localStorage.setItem("access","browser-fixture");
   const original = window.fetch.bind(window);
   window.fetch = (input, init) => {
    const url = new URL(input instanceof Request ? input.url : input, location.href);
    if (url.origin !== location.origin || !url.pathname.startsWith("/api/")) return original(input, init);
    const headers = new Headers(init?.headers ?? (input instanceof Request ? input.headers : {}));
    headers.set("X-Test-Screen", "workspace");
    return original(input,{...init,headers});
   };
  });
}

async function capture(page, folder, name) {
 const text = await page.locator("body").innerText();
 const values = await page.locator("input:visible,textarea:visible").evaluateAll(fields => fields.map(f => f.value));
 assert.doesNotMatch([text,...values].join(" "), /(?:browser|reader|review|login)-fixture|[\w.+-]+@[\w.-]+\.[a-z]{2,}|Bearer\s+\S+/i);
 fs.mkdirSync(folder,{recursive:true});
 await page.screenshot({path:folder+"/"+name+".png",fullPage:true,animations:"disabled"});
}

function waitForVisibleEditorSelection(page) {
 return page.waitForFunction(()=>{
  const selection=getSelection();
  if(!selection.rangeCount) return false;
  const rect=selection.getRangeAt(0).getBoundingClientRect();
  const viewport=window.visualViewport;
  const point=document.elementFromPoint(rect.left+rect.width/2,rect.top+rect.height/2);
  return rect.height>0 && point && document.activeElement.contains(point) &&
    rect.top>=viewport.offsetTop && rect.bottom<=viewport.offsetTop+viewport.height;
 },null,{timeout:3000});
}

async function mobileEditor(browser, origin, id, folder, screen) {
 const actor=await browser.newContext({locale:"ja-JP", isMobile:true, hasTouch:true, viewport:{width:390,height:844}});
 try {
  const page=await actor.newPage();
  await signIn(page);
  const touches=[];
  await page.exposeFunction("observeEditorTouch", value=>{touches.push(value);});
  await page.addInitScript(()=>{
   document.addEventListener("pointerdown", event=>{
    const control=event.target.closest("button,[contenteditable]");
    if(control && event.isTrusted && event.pointerType==="touch") {
     void window.observeEditorTouch(control.textContent.trim());
    }
   },{capture:true});
  });
  await page.goto(origin+"/#/workspace/"+id);
  assert.ok(await page.evaluate(()=>navigator.maxTouchPoints>0 && matchMedia("(pointer: coarse)").matches));
  const button=name=>page.getByRole("button",{name,exact:true});
  const para=page.locator("#rich-body p[data-rich-block=p]").first();
  const source=page.locator("#body");
  await button("整形編集").tap();
  await para.tap({position:{x:18,y:12}});
  assert.ok(await para.evaluate(el=>document.activeElement===el));
  await page.keyboard.press("Home");
  for (let i=0;i<3;i++) await page.keyboard.press("Shift+ArrowRight");
  const selection=()=>page.evaluate(()=>getSelection().toString());
  assert.equal(await selection(),"帰着後");
  const original="## 精算期限\n"+text;
  assert.equal(await source.inputValue(), original);

  await page.setViewportSize({width:390,height:328});
  assert.ok(await page.evaluate(()=>visualViewport.height<=328 && document.documentElement.scrollWidth<=innerWidth));
  assert.equal(await selection(),"帰着後");
  assert.ok(await para.evaluate(el=>document.activeElement===el));
  assert.equal(await source.inputValue(), original);
  await waitForVisibleEditorSelection(page);
  assert.equal(await selection(),"帰着後");

  const writes=[];
  const watchWrites=req=>{
   if(req.method()!=="GET" && new URL(req.url()).pathname.startsWith("/api/")) writes.push(req.method());
  };
  page.on("request",watchWrites);
  await page.evaluate(()=>{
   window.observedComposition=[];
   document.addEventListener("compositionupdate",event=>{
    if(event.isTrusted && event.target.closest("#rich-body")) window.observedComposition.push(event.data);
   },{capture:true});
  });
  const composition=await actor.newCDPSession(page);
  const reading="きしゃご";
  const converted="帰社後";
  const convertedSource=original.replace("帰着後",converted);
  await composition.send("Input.imeSetComposition",{text:reading,selectionStart:reading.length,selectionEnd:reading.length});
  assert.equal(await source.inputValue(),original,"変換中のかなを原文に反映しない");
  assert.ok((await para.innerText()).startsWith(reading));
  await page.setViewportSize({width:390,height:306});
  await composition.send("Input.imeSetComposition",{text:converted,selectionStart:converted.length,selectionEnd:converted.length});
  assert.equal(await source.inputValue(),original,"変換候補を確定前に原文に反映しない");
  assert.ok((await para.innerText()).startsWith(converted));
  assert.ok(await page.evaluate(()=>visualViewport.height<=306 && document.documentElement.scrollWidth<=innerWidth));
  await waitForVisibleEditorSelection(page);
  await composition.send("Input.insertText",{text:converted});
  await page.waitForFunction(value=>document.querySelector("#body").value===value, convertedSource);
  const observations=await page.evaluate(()=>window.observedComposition);
  assert.ok(observations.includes(reading) && observations.includes(converted));
  await waitForVisibleEditorSelection(page);
  await button("元に戻す").tap();
  assert.equal(await source.inputValue(),original);
  await waitForVisibleEditorSelection(page);
  await button("やり直す").tap();
  assert.equal(await source.inputValue(),convertedSource);
  await waitForVisibleEditorSelection(page);
  assert.equal(await page.locator('#rich-body pre[aria-label="原文の記法を保持"]').innerText(),"```settings\noptions = []\n```");
  await button("元に戻す").tap();
  assert.equal(await source.inputValue(),original);
  assert.ok(await para.evaluate(el=>document.activeElement===el));
  assert.deepEqual(writes,[]);
  page.off("request",watchWrites);
  await page.keyboard.press("Home");
  for(let i=0;i<3;i++) await page.keyboard.press("Shift+ArrowRight");
  assert.equal(await selection(),"帰着後");
  await page.setViewportSize({width:390,height:328});
  await button("太字").tap();
  const changed=original.replace("帰着後","**帰着後**");
  await page.waitForFunction(value=>document.querySelector("#body").value===value, changed);
  assert.equal(await selection(),"帰着後");
  assert.ok(await para.evaluate(el=>document.activeElement===el && !!el.querySelector("b,strong")));
  await page.keyboard.press("Control+z");
  assert.equal(await source.inputValue(), original);
  await page.keyboard.press("Control+Shift+z");
  assert.equal(await source.inputValue(), changed);

  await button("Markdown原文").tap();
  assert.ok(await source.evaluate(el=>document.activeElement===el));
  assert.equal(await source.inputValue(), changed);
  await button("整形編集").tap();
  assert.equal((await para.innerText()).trim(),text.split("\n")[0]);
  await page.setViewportSize({width:390,height:844});
  await capture(page,folder,screen);
  await page.setViewportSize({width:390,height:328});
  await page.getByRole("button",{name:/^(公開へ|公開申請へ)$/}).tap();
  const dialog=page.getByRole("dialog",{name:"公開内容を確認"});
  const confirm=dialog.getByRole("button",{name:/^(即時公開する|申請する)$/});
  await dialog.waitFor();
  const action=(await confirm.innerText()).trim();
  const cancel=dialog.getByRole("button",{name:"キャンセル",exact:true});
  assert.ok(await cancel.evaluate(el=>document.activeElement===el));
  await page.keyboard.press("Tab");
  assert.ok(await confirm.evaluate(el=>{
   const rect=el.getBoundingClientRect();
   const middle=document.elementFromPoint((rect.left+rect.right)/2,(rect.top+rect.bottom)/2);
   return document.activeElement===el && middle && el.contains(middle);
  }));
  const saved=page.waitForRequest(req=>req.method()==="POST" && /\/revisions$/.test(new URL(req.url()).pathname));
  await confirm.tap();
  assert.equal((await saved).postDataJSON().sections[0].text,changed.split("\n").slice(1).join("\n"));
  const message=action==="申請する"?"公開申請しました。":"公開しました。";
  await page.getByText(message,{exact:true}).waitFor();
  await page.goto(origin+"/#/workspace/"+id);
  await source.waitFor();
  assert.equal(await source.inputValue(),changed);
  assert.ok(["元に戻す","やり直す","太字",action].every(name=>touches.includes(name)));
  // UI-053: Chromium の合成変換。実機の IME や物理 Enter の試験ではない。
  await page.setViewportSize({width:390,height:844});
  await button("整形編集").tap();
  await para.tap();
  await page.keyboard.press("Home");
  for(const _ of "帰着後5営業日以内に") await page.keyboard.press("ArrowRight");
  for(const _ of "提出") await page.keyboard.press("Shift+ArrowRight");
  assert.equal(await selection(),"提出");
  page.on("request",watchWrites);
  for(const candidate of ["しんせい","申請"]){
   await composition.send("Input.imeSetComposition",{text:candidate,selectionStart:candidate.length,selectionEnd:candidate.length});
   assert.ok((await para.innerText()).includes(candidate+"してください。"));
   assert.equal(await source.inputValue(),changed);
   assert.deepEqual(writes,[]);
  }
  await composition.send("Input.insertText",{text:"申請"});
  const draft=changed.replace("提出","申請");
  assert.equal(await source.inputValue(),draft);
  assert.deepEqual(writes,[]);
  const saving=page.waitForResponse(r=>r.request().method()==="PUT" &&
    new URL(r.url()).pathname==="/api/documents/"+id+"/personal-draft");
  await button("下書きを保存").tap();
  const response=await saving;
  assert.equal(response.status(),200);
  assert.equal(response.request().postDataJSON().text,draft);
  await page.getByText("下書きを保存しました。",{exact:true}).waitFor();
  await page.reload();
  await button("自分の作業を読み込む").tap();
  await button("整形編集").tap();
  assert.equal(await source.inputValue(),draft,"[ime-draft-roundtrip] 確定した文字と前後の記法を保つ");
  assert.equal(await para.innerText(),"帰着後5営業日以内に申請してください。");
  assert.equal(await para.locator("strong").innerText(),"帰着後");
  assert.equal(await page.locator("#rich-body table th").first().innerText(),"区分");
  assert.deepEqual(writes,["PUT"]);
  page.off("request",watchWrites);
 } finally {await actor.close();}
}

async function blankDraft(browser, origin, project, folder, screen) {
 const actor=await browser.newContext({locale:"ja-JP", viewport:{width:1280,height:960}});
 try {
  const page=await actor.newPage();
  await signIn(page);
  await page.goto(origin+"/#/workspace");
  const button=name=>page.getByRole("button",{name,exact:true});
  await page.getByText("文書を作成",{exact:true}).click();
  await page.locator("#project").selectOption(project.id);
  await button("執筆を始める").click();
  await page.waitForURL(/#\/workspace\/[0-9a-f]{32}$/);
  const details=page.url();
  const title=page.locator("#title");
  await title.fill("初めての下書き");
  await button("整形編集").click();
  const body=page.locator("#rich-body");
  const heading=body.locator("h2[contenteditable=true]");
  const para=body.locator("p[contenteditable=true]").first();
  const source=page.locator("#body");
  assert.equal(await heading.innerText(),"概要");
  assert.ok(await heading.evaluate(el=>document.activeElement===el));
  await page.keyboard.press("Home");
  await page.keyboard.press("Shift+End");
  await page.keyboard.insertText("精算の方針");
  await page.keyboard.press("Tab");
  await para.waitFor({timeout:3000});
  assert.ok(await para.evaluate(el=>document.activeElement===el));
  assert.equal(await para.innerText(),"");
  await page.keyboard.insertText("試し書き");
  await page.keyboard.press("Home");
  await page.keyboard.press("Shift+End");
  await page.keyboard.press("Backspace");
  assert.equal(await source.inputValue(),"## 精算の方針\n");
  await page.keyboard.insertText("下書きの本文を入力しました。");
  await page.keyboard.press("Home");
  for(let i=0;i<3;i++) await page.keyboard.press("Shift+ArrowRight");
  assert.equal(await page.evaluate(()=>getSelection().toString()),"下書き");
  await button("太字").click();
  const expected="## 精算の方針\n**下書き**の本文を入力しました。";
  assert.equal(await source.inputValue(),expected);
  assert.equal(await source.isVisible(),false);

  const writes=[];
  page.on("request",req=>{
   const path=new URL(req.url()).pathname;
   if(path.startsWith("/api/") && req.method()!=="GET") writes.push([req.method(),path]);
  });
  const saved=page.waitForResponse(res=>res.request().method()==="PUT"&&/\/personal-draft$/.test(res.url()));
  await button("下書きを保存").click();
  const response=await saved;
  assert.ok(response.ok());
  assert.equal(response.request().postDataJSON().text,expected);
  await page.getByText("下書きを保存しました。",{exact:true}).waitFor();
  assert.equal(writes.length,1);
  assert.match(writes[0][1],/\/personal-draft$/);

  await page.reload();
  assert.equal(page.url(),details);
  await button("自分の作業を読み込む").click();
  await button("整形編集").click();
  assert.equal(await title.inputValue(),"初めての下書き");
  assert.equal(await heading.innerText(),"精算の方針");
  assert.equal(await para.locator("strong").innerText(),"下書き");
  assert.equal(await para.innerText(),"下書きの本文を入力しました。");
  assert.equal(await source.inputValue(),expected);
  assert.equal(await source.isVisible(),false);
  await capture(page,folder,screen);
 } finally {await actor.close();}
}

module.exports = async function richEditor(browser, origin, folder="build/evidence/screenshots", guideCapture) {
 origin = origin.replace(/\/$/, "");
 const actor = await browser.newContext({locale:"ja-JP", viewport:{width:1280,height:960}});
 try {
  const headers={Authorization:"Bearer browser-fixture"};
  const call=async(url,data)=>{
   const response=await actor.request.post(origin+"/api/"+url,{data,headers});
   assert.ok(response.ok(), url+" "+response.status());
   return response.json();
  };
  const project=await call("groups",{kind:"プロジェクト",name:"国内出張",leaders:["browser-user"]});
  const doc=await call("documents",{project:project.id});
  await call("documents/"+doc.id+"/revisions",{expected:doc.sequence,title:"国内出張ガイド",sections:[{heading:"精算期限",text}]});
  const page=await actor.newPage();
  page.setDefaultTimeout(12000);
  await signIn(page);
  await page.goto(origin+"/#/workspace/"+doc.id);
  await page.locator(".workspace").waitFor({timeout:60000});
  const button=name=>page.getByRole("button",{name,exact:true});
  const mode=button("整形編集");
  await mode.click();
  const body=page.locator('#rich-body');
  await body.locator('h2').waitFor();
  assert.equal(await body.locator('pre').innerText(),"```settings\noptions = []\n```");
  assert.equal(await body.locator('table th').first().innerText(),"区分");
  assert.equal(await body.locator('[data-rich-link]').first().getAttribute("data-rich-link"),"./旅費 精算書.xlsx");
  const source=page.locator("#body");
  await button("Markdown原文").click();
  const original = "## 精算期限\n"+text;
  assert.equal(await source.inputValue(), original);
  await mode.click();
  const para=body.locator('p[data-rich-block="p"]').first();
  async function select(prefix,length){
   await para.evaluate((el,[prefix,length])=>{
    el.focus();
    const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT), range=document.createRange();
    let cursor=0, p, did=false;
    while(p=w.nextNode()){
     const end=cursor+p.length;
     if(!did && end>prefix){range.setStart(p,prefix-cursor);did=true;}
     if(did && end>=prefix+length){range.setEnd(p,prefix+length-cursor);break;}
     cursor=end;
    }
    getSelection().removeAllRanges();
    getSelection().addRange(range);
    el.dispatchEvent(new PointerEvent("pointerup",{bubbles:true}));
   },[prefix,length]);
  }
  await require("./flows/link_input115.cjs")(page);
  await select(3,1);
  const session=await actor.newCDPSession(page);
  await session.send("Input.imeSetComposition",{text:"3",selectionStart:1,selectionEnd:1});
  assert.equal(await source.inputValue(), original, "変換中は原文を更新しない");
  await session.send("Input.insertText",{text:"3"});
  await page.waitForFunction(()=>document.querySelector("#body").value.includes("3営業日以内"));
  await select(3,6);
  await button("太字").click();
  await page.waitForFunction(()=>document.querySelector("#body").value.includes("**3営業日以内**"));
  await select(3,6);
  await button("マーカー").click();
  await page.waitForFunction(()=>/(\*\*==3営業日以内==\*\*|==\*\*3営業日以内\*\*==)/.test(document.querySelector("#body").value));
  assert.equal(await body.locator('pre[aria-label="原文の記法を保持"]').count(),1);
  await button("元に戻す").click();
  assert.ok((await source.inputValue()).includes("**3営業日以内**"));
  assert.ok(!(await source.inputValue()).includes("==3営業日以内=="));
  await button("やり直す").click();
  await button("Markdown原文").click();
  const formatted = await source.inputValue();
  assert.ok(formatted.includes("```settings\noptions = []\n```"));
  assert.ok(formatted.includes("|:---|---:|"));
  await mode.click();
  const table=body.locator("table");
  if(guideCapture) await guideCapture(page,"100-rich-table-change",table.getByRole("textbox",{name:"表のセル 2"}));
  await table.getByRole("textbox",{name:"表のセル 2"}).fill("請求書");
  await button("Markdown原文").click();
  assert.ok((await source.inputValue()).includes("|交通費|請求書|"));
  await mode.click();
  await select(0,3);
  await button("斜体").click();
  await select(0,3);
  await button("下線").click();
  const styled=await source.inputValue();
  await button("プレビュー").click();
  const decorated=root=>root.locator("em u, u em").filter({hasText:"帰着後"});
  assert.equal(await decorated(page.locator("#preview-content")).innerText(),"帰着後","[editor-multiple-styles]");
  await button("プレビュー").click();
  await button("Markdown原文").click();
  assert.equal(await source.inputValue(),styled,"[editor-preview-source]");
  await mode.click();
  assert.equal(await decorated(para).innerText(),"帰着後","[editor-styles-reopen]");
  const size=()=>para.evaluate(el=>parseFloat(getComputedStyle(el).fontSize));
  const baseline=await size();
  await page.locator(".zoom summary").click();
  await button("125%").click();
  assert.ok(await size()>baseline,"[editor-font-zoom]");
  await page.locator(".zoom summary").click();
  await button("100%").click();
  assert.equal(await size(),baseline);
  const screenshots = ["demo-rich-edit-pc","demo-rich-edit-tablet","demo-rich-edit-mobile","demo-rich-edit-empty-draft"];
  if(guideCapture) await guideCapture(page,"demo-rich-edit-pc",body);
  else await capture(page, folder, screenshots[0]);
  await page.setViewportSize({width:820,height:1180});
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth));
  await capture(page, folder, screenshots[1]);
  const saving=page.waitForRequest(req=>req.method()==="POST"&&/\/revisions$/.test(new URL(req.url()).pathname));
  await submitPublication(page);
  const payload=(await saving).postDataJSON();
  assert.ok(/(\*\*==3営業日以内==\*\*|==\*\*3営業日以内\*\*==)/.test(payload.sections[0].text));
  assert.ok(payload.sections[0].text.includes("|交通費|請求書|"));
  await page.getByText(/^(公開|公開申請)しました。$/).waitFor();
  await page.goto(origin+"/#/workspace/"+doc.id);
  await source.waitFor();
  assert.equal(await source.inputValue(),"## 精算期限\n"+payload.sections[0].text);
  await mode.click();
  assert.equal(await decorated(para).innerText(),"帰着後","[editor-styles-saved]");
  const mobileDoc=await call("documents",{project:project.id});
  await call("documents/"+mobileDoc.id+"/revisions",{
   expected:mobileDoc.sequence,title:"出張ガイドの携帯操作",sections:[{heading:"精算期限",text}],
  });
  await mobileEditor(browser, origin, mobileDoc.id, folder, screenshots[2]);
  await blankDraft(browser, origin, project, folder, screenshots[3]);
  await require("./flows/editor_history145.cjs")(browser,origin);
  const structures=await require("./flows/editor_structure145.cjs")(browser,origin+"/",undefined,guideCapture);
  assert.deepEqual(structures.map(row=>row.width),[1280,390]);
  assert.ok(structures.every(row=>row.source_sha256===row.restored_sha256&&row.original_published&&row.save_status===200&&row.publication_status===201&&row.sections===1));
  console.log("QA-133: 常設書式・表構造・IME取消・原文の再保存 "+JSON.stringify(structures));
  return guideCapture?screenshots.slice(1):screenshots;
 } finally {await actor.close();}
};
