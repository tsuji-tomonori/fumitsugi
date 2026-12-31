const assert = require("node:assert/strict");
const fs = require("node:fs");
const sample = "iVBORw0KGgoAAAANSUhEUgAAAWgAAAB4CAIAAABQJv+tAAAByklEQVR42u3csQ2AIBBAUWawdzVaXMCBGYDKBawsNbHAXM6XvAnI8YsLofRjALxSHAEgHIBwAMIBCAcgHADCAQgHIByAcADCASAcgHAAwgEIByAcAMIBCAcgHIBwAMIBCAeAcADCAQgHIByAcAAIByAcgHAAwnFn2WoyRgfhEA7hAOEQDhAO4QDhEA4QDuEA4RAO4QDhEA4QDuEA4Zhxk4UDhEM4QDiEA4RDOEA4hCNEONa9kYZwCIdwIByxwxG5ZcKBcAiHcCAcwiEcCIdwCAfCIRyWo8IhHMIhHOAdh3AIBwiHcIBwCAcIh3CAcAgHCIdwCAcIh3CAcAgHCIdwgHAIBwiHcAgHCIdwgHAIBwiHcIBwxLiowgHCIRwgHMJx8WuWH7qEQziEQziEw3JUOIRDOIRDOIQD4RAOhEM4hAPhEA7hAOEQDhAO4RAO+E84PmZ0EA7hEA4QDuEA4RAOEA7hAOEQDhAO4RAOEA7hAOEQDhAO4QDhEA4QDuEQDhAO4QDhEA7IGw5AOADhABAOQDgA4QCEAxAOAOEAhAMQDkA4AOEAEA5AOADhAIQDEA4A4QCEAxAOQDgA4QCEA0A4AOEAhAMQDkA4AJ6crmRkouqF31MAAAAASUVORK5CYII=";
module.exports = async function coverReader(browser, origin, folder="build/evidence/screenshots", guideCapture) {
  origin = origin.replace(/\/$/, "");
  const actor = await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:900}});
  const headers = {Authorization:"Bearer browser-fixture", "X-Test-Screen":"documents"};
  try {
    const post = async (path, data) => {
      const response = await actor.request.post(origin+"/api/"+path,{headers,data});
      assert.ok(response.ok(), path+" "+response.status());
      return response.json();
    };
    const policyURL = origin+"/api/approval-policy";
    const policy = await (await actor.request.get(policyURL,{headers})).json();
    assert.equal((await actor.request.put(policyURL,{
      headers,data:{expected:policy.generation,steps:[],access_steps:[]},
    })).status(),200);
    const project = await post("groups",{kind:"プロジェクト",name:"カバー検証用",leaders:["browser-user"]});
    const audience = await post("groups",{kind:"部署",name:"カバー閲覧専用部署",leaders:["browser-user"],members:["reader"]});
    const doc = await post("documents",{project:project.id,viewers:[project.id,audience.id]});
    assert.deepEqual(doc.viewers,[project.id,audience.id]);
    const page = await actor.newPage();
    page.setDefaultTimeout(12000);
    await page.addInitScript(() => {
      localStorage.setItem("access","browser-fixture");
      const original=window.fetch.bind(window);
      window.fetch=(input,init)=>{
        const url=new URL(input instanceof Request ? input.url : input,location.href);
        if (url.origin !== location.origin || !url.pathname.startsWith("/api/")) return original(input,init);
        const headers=new Headers(init?.headers ?? (input instanceof Request ? input.headers : {}));
        headers.set("X-Test-Screen",location.hash.startsWith("#document/") ? "documents" : "workspace");
        return original(input,{...init,headers});
      };
    });
    const title="国内出張ガイド（表紙の検証）";
    const name="出張の表紙.png";
    const button=s=>page.getByRole("button",{name:s,exact:true});
    await page.goto(origin+"/#/workspace/"+doc.id);
    await page.locator(".workspace").waitFor({timeout:60000});
    await page.locator("#title").fill(title);
    await page.locator("#body").fill("## 精算期限\n帰着後3営業日以内に提出します。");
    await require("./flows/cover_input115.cjs")(page,name,async()=>{
      const list=await (await actor.request.get(origin+"/api/documents?workspace=true",{headers})).json();
      const row=list.find(entry=>entry.id===doc.id);
      assert.ok(row);
      const draft=await (await actor.request.get(origin+"/api/documents/"+doc.id+"/personal-draft",{headers})).json();
      return {row,draft};
    });
    await page.locator("#files").setInputFiles({name,mimeType:"image/png",buffer:Buffer.from(sample,"base64")});
    await page.getByLabel("カバー画像",{exact:true}).selectOption(name);
    const previewCover=async()=>{
      await button("プレビュー").click();
      const preview=page.locator("#draft-cover img");
      await preview.waitFor();
      assert.equal(await preview.getAttribute("src"),"data:image/png;base64,"+sample,"[draft-cover-bytes]");
      assert.equal(await page.locator(".preview-intro .landscape").isVisible(),false);
      await button("Markdown").click();
    };
    await previewCover();
    await button("下書きを保存").click();
    await page.getByText("下書きを保存しました。",{exact:true}).waitFor();
    await page.reload();
    await page.locator(".workspace").waitFor({timeout:60000});
    await button("自分の作業を読み込む").click();
    await page.waitForFunction(selected => document.getElementById("cover-attachment")?.value===selected,name);
    assert.equal(await page.getByLabel("カバー画像",{exact:true}).inputValue(),name);
    await previewCover();
    const isPublication=req=>req.method()==="POST"&&new URL(req.url()).pathname==="/api/documents/"+doc.id+"/revisions";
    const publicationWrites=[];
    const watchPublication=req=>{if(isPublication(req))publicationWrites.push(req)};
    page.on("request",watchPublication);
    await button("公開へ").click();
    const reply=page.waitForResponse(r=>isPublication(r.request()));
    await button("即時公開する").click();
    const saved=await reply;
    assert.equal(saved.status(),201,"[cover-publish-current-route]");
    const submitted=saved.request();
    assert.equal(submitted.postDataJSON().cover_attachment,name);
    const sentCover=submitted.postDataJSON().attachments.find(item=>item.name===name);
    assert.deepEqual(sentCover,{name,data:sample});
    const publishedRevision=(await saved.json()).published;
    assert.match(publishedRevision,/^[a-f0-9]{32}$/);
    await page.getByText(/公開しました/).first().waitFor();
    assert.equal(publicationWrites.length,1,"[cover-publish-once]");
    page.off("request",watchPublication);
    const revision=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/documents/"+doc.id &&
      r.request().method()==="GET" && !new URL(r.url()).searchParams.has("workspace"));
    const load=page.waitForResponse(r=>new URL(r.url()).searchParams.get("purpose")==="cover");
    await page.goto(origin+"/#document/"+doc.id);
    const image=page.locator(".reader-cover img");
    const response=await load;
    const pin=new URL(response.url()).searchParams.get("revision");
    assert.match(pin,/^[a-f0-9]{32}$/);
    const current=await revision;
    assert.equal(current.status(),200);
    assert.equal(pin,(await current.json()).id);
    assert.equal(pin,publishedRevision);
    assert.equal(response.status(),200);
    assert.equal(await response.headerValue("cache-control"),"private, no-store");
    assert.deepEqual(await response.body(),Buffer.from(sample,"base64"));
    await image.waitFor();
    await image.evaluate(img=>img.decode());
    assert.equal(await image.evaluate(img=>img.naturalWidth),360);
    assert.equal(await image.getAttribute("alt"),"");
    const edit=page.getByRole("link",{name:"編集",exact:true});
    assert.equal(await edit.getAttribute("href"),"#/workspace/"+doc.id+"?mode=rich","[public-editor-entry]");
    const keys=["145-cover-desktop","145-cover-mobile"];
    fs.mkdirSync(folder,{recursive:true});
    const capture=async key=>{
      assert.doesNotMatch(await page.locator("body").innerText(), /(?:browser|reader|review|login)-fixture|[\w.+-]+@[\w.-]+\.[a-z]{2,}|Bearer\s+\S+/i);
      await page.screenshot({path:folder+"/"+key+".png",fullPage:true,animations:"disabled"});
    };
    if(guideCapture) await guideCapture(page,"145-cover-desktop",image);
    else await capture(keys[0]);
    await page.setViewportSize({width:390,height:844});
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    const editBox=await edit.boundingBox(), menuBox=await page.locator("#nav-toggle").boundingBox();
    assert.ok(editBox.y>=0 && editBox.y+editBox.height<=menuBox.y+menuBox.height+2 &&
      editBox.x>=menuBox.x+menuBox.width,"[mobile-reader-edit-first-screen]");
    await capture(keys[1]);
    const failure=url=>url.searchParams.get("purpose")==="cover";
    await page.route(failure, route=>route.fulfill({status:404,json:{detail:"この版を参照できません。"}}));
    await page.reload();
    await page.locator(".workspace").waitFor({timeout:60000});
    await page.getByText("カバー画像を表示できません。",{exact:true}).waitFor();
    assert.equal(await image.isVisible(),false);
    await page.unroute(failure);
    const summary=(await (await actor.request.get(origin+"/api/documents",{headers})).json()).find(row=>row.id===doc.id);
    await readerCoverBoundary(browser,origin,{doc,project,audience,title,name,publishedRevision,guideCapture,folder,
      current:async()=> (await actor.request.get(origin+"/api/documents/"+doc.id,{headers})).json(),
      audit:async()=> (await actor.request.get(origin+"/api/documents/"+doc.id+"/audit",{headers})).json(),
      publish:async()=>post("documents/"+doc.id+"/revisions",{
        expected:summary.sequence,title,sections:[{heading:"精算期限",text:"帰着後4営業日以内。"}],
        attachments:[{name,data:sample}],cover_attachment:null,
      }),
    });
    await page.reload();
    await page.locator(".workspace").waitFor({timeout:60000});
    await page.getByText("帰着後4営業日以内。",{exact:true}).waitFor();
    assert.equal(await page.locator(".reader-cover").count(),0);
    await edit.click();
    await page.locator("#rich-body").waitFor();
    assert.equal(await page.locator("#rich-mode").getAttribute("aria-pressed"),"true","[public-to-rich-editor]");
    assert.equal(await page.locator("#title").inputValue(),title);
    return guideCapture?keys.slice(1):keys;
  } finally {await actor.close();}
};

// PUB-047: 執筆者と異なる閲覧専用の主体が、取得開始時点の版を実際のサーバーで照合する。
async function readerCoverBoundary(browser,origin,{doc,project,audience,title,name,publishedRevision,guideCapture,folder,current,audit,publish}){
  const readerToken="reader-fixture",outsideToken="document-recovery-reader-fixture";
  const viewer=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:900}});
  const outsider=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:900}});
  const errors=[],external=[],writes=[],coverRequests=[];
  const path="/api/documents/"+doc.id,location=origin+"/#document/"+doc.id;
  const url=(rev,purpose="cover")=>origin+path+"/attachments/"+encodeURIComponent(name)+"?revision="+rev+"&purpose="+purpose;
  const coverMatch=r=>decodeURIComponent(new URL(r.url()).pathname)===path+"/attachments/"+name&&new URL(r.url()).searchParams.get("purpose")==="cover";
  async function read(ctx,token,endpoint){
    return ctx.request.get(endpoint,{headers:{Authorization:"Bearer "+token,"X-Test-Screen":"documents"}});
  }
  async function makePage(ctx,token){
    const page=await ctx.newPage();page.setDefaultTimeout(15000);
    page.on("pageerror",e=>errors.push(e.message));
    page.on("request",r=>{
      if(/^https?:/.test(r.url())&&new URL(r.url()).origin!==origin)external.push(r.url());
      if(r.url().startsWith(origin+"/api/")&&r.method()!=="GET")writes.push(r.method()+" "+r.url());
      if(coverMatch(r))coverRequests.push([token,new URL(r.url()).searchParams.get("revision")]);
    });
    await page.addInitScript(access=>{
      localStorage.setItem("access",access);
      const original=window.fetch.bind(window);
      window.fetch=(input,init)=>{
        const url=new URL(input instanceof Request?input.url:input,location.href);
        if(url.origin!==location.origin||!url.pathname.startsWith("/api/"))return original(input,init);
        const headers=new Headers(init?.headers??(input instanceof Request?input.headers:{}));
        headers.set("X-Test-Screen","documents");return original(input,{...init,headers});
      };
    },token);
    return page;
  }
  async function capture(page,id,target){
    assert.doesNotMatch(await page.locator("body").innerText(),/(?:browser|reader|review|login|document-recovery-reader)-fixture|[\w.+-]+@[\w.-]+\.[a-z]{2,}|Bearer\s+\S+/i);
    if(guideCapture)await guideCapture(page,id,target);
    else await page.screenshot({path:folder+"/"+id+".png",fullPage:true,animations:"disabled"});
  }
  async function denied(ctx,token,endpoint,detail){
    const result=await read(ctx,token,endpoint);assert.equal(result.status(),404);
    assert.deepEqual(await result.json(),{detail});
  }
  async function coverAudit(){
    return (await audit()).filter(row=>row.kind==="カバー表示").map(row=>[row.actor,row.revision]).sort();
  }
  let release=()=>{};
  try{
    const me=await (await read(viewer,readerToken,origin+"/api/me")).json();
    assert.equal(me.subject,"reader");assert.equal(me.admin,false);
    const memberships=await (await read(viewer,readerToken,origin+"/api/groups")).json();
    assert.ok(memberships.some(g=>g.id===audience.id&&g.is_member));
    assert.ok(!memberships.some(g=>g.id===project.id&&g.is_member));
    const outsideIdentity=await (await read(outsider,outsideToken,origin+"/api/me")).json();
    assert.equal(outsideIdentity.subject,"document-recovery-outsider");assert.equal(outsideIdentity.admin,false);
    const outsideGroups=await (await read(outsider,outsideToken,origin+"/api/groups")).json();
    assert.ok(!outsideGroups.some(g=>[project.id,audience.id].includes(g.id)&&g.is_member));
    const initial=await current(),beforeAudit=await coverAudit();
    assert.equal(initial.id,publishedRevision);assert.equal(initial.cover.name,name);
    const allowed=await makePage(viewer,readerToken);
    const boot={timeout:60000};
    const document=allowed.waitForResponse(r=>new URL(r.url()).pathname===path&&r.request().method()==="GET",boot);
    const loaded=allowed.waitForResponse(r=>coverMatch(r.request()),boot);
    await allowed.goto(location);
    const {edit_project,...publicContent}=initial;
    assert.equal(edit_project,project.id);
    const view=await document;assert.equal(view.status(),200);assert.deepEqual(await view.json(),publicContent);
    const bytes=await loaded;
    assert.equal(bytes.status(),200);assert.equal(new URL(bytes.url()).searchParams.get("revision"),publishedRevision);
    assert.equal(await bytes.headerValue("cache-control"),"private, no-store");
    assert.deepEqual(await bytes.body(),Buffer.from(sample,"base64"),"[cover-reader-real-pin]");
    const image=allowed.locator(".reader-cover img");await image.waitFor();await image.evaluate(img=>img.decode());
    assert.equal(await allowed.getByRole("link",{name:"編集",exact:true}).count(),0,"[reader-edit-absent]");
    assert.equal(await image.evaluate(img=>img.naturalWidth),360);
    assert.equal(await allowed.locator(".reader-metadata > small").first().innerText(),"第"+initial.number+"版 · 現行 · 公開日 "+initial.published_on+"（日本時間）");
    await allowed.getByText("帰着後3営業日以内に提出します。",{exact:true}).waitFor();
    await capture(allowed,"100-cover-reader-pin",image);
    await allowed.close();
    assert.deepEqual(await coverAudit(),[...beforeAudit,["reader",publishedRevision]].sort());
    // 旧版本文のGETと画像取得の間で本当に公開版を更新する。応答の偽装は行わない。
    const stale=await makePage(viewer,readerToken);
    const gate=new Promise(resolve=>{release=resolve});
    await stale.route(u=>u.searchParams.get("purpose")==="cover"&&decodeURIComponent(u.pathname)===path+"/attachments/"+name,async route=>{
      await gate;await route.continue();
    });
    const started=stale.waitForRequest(coverMatch,boot);
    const failure=stale.waitForResponse(r=>coverMatch(r.request()),boot);
    await stale.goto(location,{waitUntil:"domcontentloaded"});
    const pending=await started;
    assert.equal(new URL(pending.url()).searchParams.get("revision"),publishedRevision);
    await stale.getByText("帰着後3営業日以内に提出します。",{exact:true}).waitFor();
    const beforeRefusal=await coverAudit();
    assert.deepEqual(await current(),initial);
    const changed=await publish();assert.notEqual(changed.published,publishedRevision);
    release();
    const rejected=await failure;assert.equal(rejected.status(),404);
    assert.deepEqual(await rejected.json(),{detail:"この版を参照できません。"},"[cover-reader-real-obsolete]");
    const message=stale.getByText("カバー画像を表示できません。",{exact:true});await message.waitFor();
    assert.equal(await stale.locator(".reader-cover img").isVisible(),false);
    await stale.getByText("帰着後3営業日以内に提出します。",{exact:true}).waitFor();
    await capture(stale,"100-cover-reader-obsolete",message);
    assert.deepEqual(coverRequests,[[readerToken,publishedRevision],[readerToken,publishedRevision]]);
    assert.deepEqual(await coverAudit(),beforeRefusal,"[cover-reader-refusal-no-audit]");
    const next=await current();assert.equal(next.id,changed.published);assert.equal(next.cover,null);
    assert.deepEqual(next.attachments,[name]);
    await stale.reload();
    await stale.locator(".workspace").waitFor(boot);
    await stale.getByText("帰着後4営業日以内。",{exact:true}).waitFor();
    assert.equal(await stale.locator(".reader-cover").count(),0);
    assert.equal(await stale.locator(".reader-metadata > small").first().innerText(),"第"+next.number+"版 · 現行 · 公開日 "+next.published_on+"（日本時間）");
    await stale.waitForLoadState("networkidle");
    assert.deepEqual(coverRequests,[[readerToken,publishedRevision],[readerToken,publishedRevision]]);
    await denied(viewer,readerToken,url(changed.published),"カバーが見つかりません。");
    const retained=await read(viewer,readerToken,url(changed.published,"download"));
    assert.equal(retained.status(),200);assert.deepEqual(await retained.body(),Buffer.from(sample,"base64"),"[cover-reader-cleared-attachment]");
    const outside=await makePage(outsider,outsideToken);
    const hidden=outside.waitForResponse(r=>new URL(r.url()).pathname===path&&r.request().method()==="GET",boot);
    await outside.goto(location);const deniedDoc=await hidden;
    assert.equal(deniedDoc.status(),404);assert.deepEqual(await deniedDoc.json(),{detail:"文書が見つかりません。"});
    await outside.getByText("文書が見つかりません。",{exact:true}).first().waitFor();
    assert.equal(await outside.locator(".reader-cover").count(),0);
    assert.doesNotMatch(await outside.locator("body").innerText(),/帰着後[34]営業日以内/);
    await denied(outsider,outsideToken,url(publishedRevision),"文書が見つかりません。");
    await denied(outsider,outsideToken,url(changed.published),"文書が見つかりません。");
    assert.deepEqual(coverRequests,[[readerToken,publishedRevision],[readerToken,publishedRevision]]);
    assert.deepEqual(await coverAudit(),beforeRefusal);
    assert.deepEqual(await current(),next);assert.deepEqual(writes,[],"[cover-reader-nonmutating]");assert.deepEqual(errors,[]);assert.deepEqual(external,[]);
  }finally{release();await viewer.close();await outsider.close()}
}
