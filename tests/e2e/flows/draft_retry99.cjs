const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const {createHash}=require("node:crypto");
const {execFileSync}=require("node:child_process");

module.exports=async function draftRetry99(browser,origin){
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const fixture=await browser.newContext(),context=await browser.newContext({locale:"ja-JP"});
  const token="editor-fixture";
  const python=process.env.FUMITSUGI_BROWSER_PYTHON||path.resolve(process.env.VIRTUAL_ENV||".venv","bin/python");
  const hash=value=>createHash("sha256").update(value).digest("hex");
  try{
    async function api(resource,status,method="GET",data,actor=token){
      const reply=await fixture.request.fetch(origin+"api/"+resource,{
        method,data,headers:{Authorization:"Bearer "+actor,"X-Test-Screen":"fixture"},
      });
      assert.equal(reply.status(),status,resource);return reply.json();
    }
    const group=await api("groups",201,"POST",{kind:"プロジェクト",name:"照合99再試行",leaders:["writer"],members:["reviewer"]});
    const doc=await api("documents",201,"POST",{project:group.id});
    const resource="documents/"+doc.id,endpoint="/api/"+resource+"/personal-draft";
    const revision=await api(resource+"/revisions",201,"POST",{expected:doc.sequence,title:"再試行旧公開版",sections:[{heading:"概要",text:"公開原本"}]});
    assert.ok(revision.published);
    const companion=await api(resource+"/personal-draft",200,"PUT",{
      expected:revision.sequence,generation:0,title:"別執筆者",text:"別執筆者の原本",attachments:[{name:"other.txt",data:Buffer.from("other").toString("base64")}],
    },"review-fixture");
    assert.equal(companion.generation,1);
    const identity=hash("writer\0"+doc.id),slot=identity+"/0";
    const read=module=>JSON.parse(execFileSync(python,["-m",module,...(module.endsWith("operation_snapshot99")?[doc.id]:[])],{encoding:"utf8",maxBuffer:32*1024*1024}));
    const snapshot=()=>({all:read("tests.e2e.trace99_snapshot"),target:read("tests.e2e.operation_snapshot99")});
    await context.addInitScript(token=>{
      localStorage.setItem("access",token);
      const original=window.fetch.bind(window);
      window.fetch=(input,init)=>{
        const url=new URL(input instanceof Request?input.url:input,location.href);
        if(url.origin!==location.origin||!url.pathname.startsWith("/api/"))return original(input,init);
        const headers=new Headers(init?.headers??(input instanceof Request?input.headers:{}));
        headers.set("X-Test-Screen",(location.hash.match(/^#\/([a-z-]+)/)||[])[1]||"initial");
        if(sessionStorage.getItem("trace99-retry"))headers.set("X-Test-Action",sessionStorage.getItem("trace99-retry"));
        return original(input,{...init,headers});
      };
    },token);
    const page=await context.newPage();page.setDefaultTimeout(30000);
    await page.goto(origin+"#/workspace/"+doc.id);
    const body=page.locator("#body"),title=page.locator("#title"),save=page.getByRole("button",{name:"下書きを保存",exact:true});
    await body.waitFor();await page.waitForLoadState("networkidle");
    assert.equal((await page.evaluate(async()=>await (await fetch("/api/me",{headers:{Authorization:"Bearer "+localStorage.getItem("access")}})).json())).subject,"writer");
    const first="## 概要\n確定した最初の本文",later="## 概要\n保存中に変更した本文",attachment=Buffer.from("再送添付原本");
    await title.fill("再試行下書き");await body.fill(first);
    await page.locator("#files").setInputFiles({name:"retry99.txt",mimeType:"text/plain",buffer:attachment});
    const keys=["doc/"+doc.id,"group/"+group.id,"policy/workflow","personal-draft/"+identity,"personal-draft-file/"+slot].sort();
    const baseline=snapshot();
    assert.equal(baseline.target.draft,null);
    const mutations=(a,b,kind)=>{
      const before=a.all.rows,after=b.all.rows;
      const changed=[...new Set([...Object.keys(before),...Object.keys(after)])].filter(key=>JSON.stringify(before[key])!==JSON.stringify(after[key])).sort();
      assert.deepEqual(changed,kind==="replay"?[]:keys);
      for(const key of changed){
        assert.equal(after[key][0],(before[key]?.[0]??0)+1,key+" physical update");
        if(!key.startsWith("personal-draft"))assert.deepEqual(after[key][1],before[key][1]);
      }
      assert.deepEqual(a.all.objects,b.all.objects);assert.deepEqual(a.all.invocations,b.all.invocations);
      assert.deepEqual(a.target.doc,b.target.doc);assert.deepEqual(a.target.revs,b.target.revs);
      if(kind==="replay")assert.deepEqual(a,b);
      return changed.map(key=>[before[key]?"U":"C",key.split("/")[0]].join(" ")).sort();
    };
    const calls=[];
    let release,committed;
    const hold=new Promise(resolve=>release=resolve),commit=new Promise(resolve=>committed=resolve);
    let active,previous=baseline;
    const handlers=new Map();
    const start=req=>{
      const url=new URL(req.url());
      if(active&&url.origin===new URL(origin).origin&&url.pathname.startsWith("/api/"))handlers.set(req,null);
    };
    page.on("request",start);
    page.on("response",res=>{if(handlers.has(res.request()))handlers.set(res.request(),res.status())});
    page.on("requestfailed",req=>{if(handlers.has(req))handlers.set(req,"failed")});
    await page.route(url=>url.pathname===endpoint,async route=>{
      const req=route.request(),index=calls.length,kind=["first","replay","new"][index];
      assert.ok(kind);assert.equal(req.method(),"PUT");
      assert.equal(req.headers()["authorization"],"Bearer "+token);
      assert.equal(req.headers()["x-test-action"],active);
      const sent=req.postDataJSON(),raw=req.postData();
      const real=await route.fetch({maxRetries:0,maxRedirects:0});
      assert.equal(real.status(),200);
      const reply=await real.json(),after=snapshot(),delta=mutations(previous,after,kind);
      assert.equal(after.target.draft.id,identity);
      assert.equal(after.target.draft.retry_id,sent.retry_id);
      assert.equal(after.target.draft.generation,sent.generation+1);
      assert.equal(after.target.draft.expected,revision.sequence);
      assert.equal(after.target.draft.text,sent.text);
      assert.equal(reply.generation,sent.generation+1);assert.equal(reply.text,sent.text);
      assert.equal(reply.expected,revision.sequence);assert.deepEqual(reply.attachments,sent.attachments);
      assert.deepEqual(after.target.files,[{id:slot,name:"retry99.txt",data:attachment.toString("base64")}]);
      const receipt={actor:"writer",retry:sent.retry_id,request:hash(raw),response:hash(await real.body()),
        generation:sent.generation,saved:reply.generation,delta,sequence:after.target.doc.sequence};
      calls.push({receipt,sent,raw,reply,req});previous=after;
      if(index===0){committed();await hold;await route.abort("failed")}
      else await route.fulfill({response:real});
    });
    async function begin(name){
      handlers.clear();active=name;await page.evaluate(name=>sessionStorage.setItem("trace99-retry",name),name);
    }
    async function finish(name,from,count,delivery,dom){
      await page.waitForLoadState("networkidle");
      const selected=calls.slice(from);assert.equal(selected.length,count);assert.equal(handlers.size,count);
      const requests=selected.map(({req},i)=>{
        assert.equal(handlers.get(req),delivery[i]);assert.equal(req.headers()["x-test-action"],name);
        assert.equal(new URL(req.url()).pathname,endpoint);assert.equal(new URL(req.url()).search,"");
        return ["PUT","/api/documents/{key}/personal-draft",handlers.get(req),""];
      });
      assert.deepEqual(snapshot(),previous);
      fs.appendFileSync("build/evidence/browser.jsonl",JSON.stringify({action:name,requests,phases:selected.map(x=>x.receipt),dom})+"\n");
      active=null;await page.evaluate(()=>sessionStorage.removeItem("trace99-retry"));
    }
    await begin("draft-response-lost99");
    // The busy CSS ::after appends an ellipsis to the accessible name.
    // Keep the actual pre-click controls as well as the public role locators.
    const heldSave=await save.elementHandle(),heldBody=await body.elementHandle(),heldTitle=await title.elementHandle();
    assert.ok(heldSave&&heldBody&&heldTitle);
    const busySave=page.getByRole("button",{name:/^下書きを保存\s*…$/});
    async function sameControl(locator,held){
      assert.equal(await locator.count(),1);
      assert.equal(await locator.evaluate((node,original)=>node.isConnected&&node===original,held),true);
      assert.equal(await locator.isVisible(),true);
    }
    try{
      await heldSave.click();
      let timer;
      try { await Promise.race([commit,new Promise((_,reject)=>{timer=setTimeout(()=>reject(new Error("実サーバー確定の観測がありません。")),30000)})]); }
      finally { clearTimeout(timer); }
      await sameControl(busySave,heldSave);
      assert.equal(await busySave.isDisabled(),true);assert.equal(await busySave.getAttribute("aria-busy"),"true");
      assert.deepEqual(await heldSave.evaluate(node=>({
        connected:node.isConnected,disabled:node.disabled,label:node.textContent.trim(),
        indicator:getComputedStyle(node,"::after").content,
      })),{connected:true,disabled:true,label:"下書きを保存",indicator:'"…"'});
      await sameControl(body,heldBody);await sameControl(title,heldTitle);
      assert.equal(await body.inputValue(),first);assert.equal(await title.inputValue(),"再試行下書き");
      assert.equal(calls.length,1);assert.equal(handlers.size,1);assert.equal(handlers.get(calls[0].req),null);
      // Click the actual disabled control, without Playwright waiting for it to become enabled.
      await heldSave.scrollIntoViewIfNeeded();const box=await heldSave.boundingBox();
      assert.ok(box);
      assert.equal(await heldSave.evaluate(node=>{
        const r=node.getBoundingClientRect(),hit=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);
        return node.isConnected&&node.disabled&&(hit===node||node.contains(hit));
      }),true);
      await page.mouse.click(box.x+box.width/2,box.y+box.height/2);
      await page.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve))));
      assert.equal(calls.length,1);assert.equal(handlers.size,1);assert.equal(handlers.get(calls[0].req),null);
      await body.fill(later);
      await sameControl(busySave,heldSave);await sameControl(body,heldBody);await sameControl(title,heldTitle);
      assert.equal(await busySave.isDisabled(),true);assert.equal(await body.inputValue(),later);
    }finally{release()}
    await page.getByRole("alert").getByText(/下書きの保存を確認できませんでした。/).waitFor();
    await sameControl(save,heldSave);await sameControl(body,heldBody);await sameControl(title,heldTitle);
    assert.equal(await busySave.count(),0);assert.equal(await save.getAttribute("aria-busy"),null);
    assert.equal(await body.inputValue(),later);assert.equal(await title.inputValue(),"再試行下書き");
    assert.equal(await save.isEnabled(),true);
    assert.deepEqual(await page.locator("#files").evaluate(node=>Array.from(node.files,file=>file.name)),["retry99.txt"]);
    assert.equal(calls[0].sent.text,first);assert.equal(calls[0].sent.generation,0);
    await finish("draft-response-lost99",0,1,["failed"],"failure-new-input-retained");
    await begin("draft-response-replay99");
    await save.click();
    await page.getByText("下書きを保存しました。",{exact:true}).waitFor();
    assert.equal(await body.inputValue(),later);assert.equal(await title.inputValue(),"再試行下書き");
    assert.equal(await save.isEnabled(),true);assert.equal(await save.getAttribute("aria-busy"),null);
    assert.equal(await busySave.count(),0);
    assert.equal(calls.length,3);assert.equal(calls[1].raw,calls[0].raw);
    assert.deepEqual(calls[1].reply,calls[0].reply);
    assert.notEqual(calls[2].sent.retry_id,calls[0].sent.retry_id);
    assert.equal(calls[2].sent.generation,1);assert.equal(calls[2].sent.text,later);
    assert.equal(previous.target.draft.generation,2);
    await finish("draft-response-replay99",1,2,[200,200],"saved-new-input-retained");
  }finally{await context.close();await fixture.close()}
};
