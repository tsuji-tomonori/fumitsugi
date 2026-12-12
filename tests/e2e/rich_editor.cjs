const assert = require("node:assert/strict");
const fs = require("node:fs");
const {submitPublication} = require("./flows/publication145.cjs");
const text = "帰着後5営業日以内に提出してください。\n|区分|種類|\n|:---|---:|\n|交通費|領収書|\n\n```settings\noptions = []\n```\n\n[精算票](<./旅費 精算書.xlsx>)";
module.exports = async function richEditor(browser, origin, folder="build/evidence/screenshots") {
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
  await page.addInitScript(()=>{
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
  await page.goto(origin+"/#/workspace/"+doc.id);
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
  await table.getByRole("textbox",{name:"表のセル 2"}).fill("請求書");
  await button("Markdown原文").click();
  assert.ok((await source.inputValue()).includes("|交通費|請求書|"));
  await mode.click();
  const capture = async name => {
   const text = await page.locator("body").innerText();
   const values = await page.locator("input:visible,textarea:visible").evaluateAll(fields => fields.map(f => f.value));
   assert.doesNotMatch([text,...values].join(" "), /(?:browser|reader|review|login)-fixture|[\w.+-]+@[\w.-]+\.[a-z]{2,}|Bearer\s+\S+/i);
   fs.mkdirSync(folder,{recursive:true});
   await page.screenshot({path:folder+"/"+name+".png",fullPage:true,animations:"disabled"});
  };
  const screenshots = ["demo-rich-edit-pc","demo-rich-edit-tablet","demo-rich-edit-mobile"];
  await capture(screenshots[0]);
  await page.setViewportSize({width:820,height:1180});
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth));
  await capture(screenshots[1]);
  await page.setViewportSize({width:390,height:844});
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth));
  await capture(screenshots[2]);
  const saving=page.waitForRequest(req=>req.method()==="POST"&&/\/revisions$/.test(new URL(req.url()).pathname));
  await submitPublication(page);
  const payload=(await saving).postDataJSON();
  assert.ok(/(\*\*==3営業日以内==\*\*|==\*\*3営業日以内\*\*==)/.test(payload.sections[0].text));
  assert.ok(payload.sections[0].text.includes("|交通費|請求書|"));
  await page.getByText(/^(公開|公開申請)しました。$/).waitFor();
  await page.goto(origin+"/#/workspace/"+doc.id);
  await source.waitFor();
  assert.equal(await source.inputValue(),"## 精算期限\n"+payload.sections[0].text);
  return screenshots;
 } finally {await actor.close();}
};
