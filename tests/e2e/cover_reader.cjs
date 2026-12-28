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
    const doc = await post("documents",{project:project.id,viewers:[project.id]});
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
    await button("下書きを保存").click();
    await page.getByText("下書きを保存しました。",{exact:true}).waitFor();
    await page.reload();
    await button("自分の作業を読み込む").click();
    await page.waitForFunction(selected => document.getElementById("cover-attachment")?.value===selected,name);
    assert.equal(await page.getByLabel("カバー画像",{exact:true}).inputValue(),name);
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
    await capture(keys[1]);
    const failure=url=>url.searchParams.get("purpose")==="cover";
    await page.route(failure, route=>route.fulfill({status:404,json:{detail:"この版を参照できません。"}}));
    await page.reload();
    await page.getByText("カバー画像を表示できません。",{exact:true}).waitFor();
    assert.equal(await image.isVisible(),false);
    await page.unroute(failure);
    const summary=(await (await actor.request.get(origin+"/api/documents",{headers})).json()).find(row=>row.id===doc.id);
    await post("documents/"+doc.id+"/revisions",{
      expected:summary.sequence,title,sections:[{heading:"精算期限",text:"帰着後4営業日以内。"}],
      attachments:[{name,data:sample}],cover_attachment:null,
    });
    await page.reload();
    await page.getByText("帰着後4営業日以内。",{exact:true}).waitFor();
    assert.equal(await page.locator(".reader-cover").count(),0);
    return guideCapture?keys.slice(1):keys;
  } finally {await actor.close();}
};
