const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const {execFileSync}=require("node:child_process");

module.exports=async function reviewTrace99(browser,origin){
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const python=process.env.FUMITSUGI_BROWSER_PYTHON||path.resolve(process.env.VIRTUAL_ENV||".venv","bin/python");
  const snapshot=()=>JSON.parse(execFileSync(python,["-m","tests.e2e.trace99_snapshot","--review"],{encoding:"utf8",maxBuffer:32*1024*1024}));
  const contract=JSON.parse(execFileSync(python,["-c","import json; from packages.tools.testing.review_actions99 import ACTIONS,delta_for; print(json.dumps({k:{'requests':list(v.elements()),'delta':delta_for(k)} for k,v in ACTIONS.items()}))"],{encoding:"utf8"}));
  const fixture=await browser.newContext(), contexts=[];
  const quote="照合318復旧の手順を確認します。",check="照合318復旧",title="照合318公開原本",ruleTitle="照合318レビュー規程";
  async function api(resource,method="GET",data,status=200,actor="browser-fixture"){
    const r=await fixture.request.fetch(origin+"api/"+resource,{method,data,headers:{Authorization:"Bearer "+actor,"X-Test-Screen":"fixture"}});
    assert.equal(r.status(),status,resource+" "+await r.text());return r.json();
  }
  const external=[],errors=[];
  async function actorPage(token,route="reviews"){
    const context=await browser.newContext({locale:"ja-JP"});contexts.push(context);
    await context.route("**/*",request=>{
      const url=new URL(request.request().url());if(url.protocol.startsWith("http")&&url.origin!==new URL(origin).origin){external.push(url.origin);return request.abort()}
      return request.continue();
    });
    await context.addInitScript(token=>{
      localStorage.setItem("access",token);
      const original=window.fetch.bind(window);
      window.fetch=(input,init)=>{
        const url=new URL(input instanceof Request?input.url:input,location.href);
        if(url.origin!==location.origin||!url.pathname.startsWith("/api/"))return original(input,init);
        const headers=new Headers(init?.headers??(input instanceof Request?input.headers:{}));
        headers.set("X-Test-Screen",(location.hash.match(/^#\/([a-z-]+)/)||[])[1]||"initial");
        const action=sessionStorage.getItem("trace99-review318");if(action)headers.set("X-Test-Action",action);
        return original(input,{...init,headers});
      };
    },token);
    const page=await context.newPage();page.on("pageerror",e=>errors.push(e.message));page.setDefaultTimeout(20000);
    await page.goto(origin+"#/"+route);await page.getByRole("heading",{level:1,name:route==="reviews"?"レビュー":"文書",exact:true}).waitFor({timeout:60000});
    return page;
  }
  const sort=rows=>rows.map(r=>JSON.stringify(r)).sort();
  const changes=(a,b)=>[...new Set([...Object.keys(a.rows),...Object.keys(b.rows)])].filter(key=>JSON.stringify(a.rows[key])!==JSON.stringify(b.rows[key])).map(key=>({key,kind:key.split("/")[0],op:a.rows[key]?b.rows[key]?"U":"D":"C",before:a.rows[key],after:b.rows[key]}));
  function wait(page,method,resource,status){return page.waitForResponse(r=>r.request().method()===method&&new URL(r.url()).pathname==="/api/"+resource&&r.status()===status);}
  const button=(page,name)=>page.getByRole("button",{name,exact:true});
  const listRow=page=>page.locator("article .entry").filter({has:page.getByText(ruleTitle,{exact:true})});
  async function action(page,name,perform,verify=()=>{}){
    await page.waitForLoadState("networkidle");
    const before=snapshot(),reqs=new Map();
    const start=r=>{const u=new URL(r.url());if(u.origin===new URL(origin).origin&&u.pathname.startsWith("/api/"))reqs.set(r,null)};
    const finish=r=>{if(reqs.has(r.request()))reqs.set(r.request(),r)};
    await page.evaluate(name=>sessionStorage.setItem("trace99-review318",name),name);
    page.on("request",start);page.on("response",finish);
    let actual,after,delta,result;
    try{
      result=await perform();await page.waitForLoadState("networkidle");
      actual=[...reqs].map(([req,res])=>{
        assert.ok(res,name+" 応答なし");assert.equal(req.headers()["x-test-action"],name);
        const url=new URL(req.url());
        const key=url.pathname.replace(/^\/api\/rules\/[0-9a-f]{32}\//,"/api/rules/{key}/").replace(/^\/api\/reviews\/[0-9a-f]{32}$/,"/api/reviews/{key}");
        return [req.method(),key,res.status(),url.search.slice(1)];
      });
      assert.deepEqual(sort(actual),sort(contract[name].requests),name+" 通信区間");
      after=snapshot();delta=changes(before,after);
      assert.deepEqual(delta.map(d=>d.op+" "+d.kind).sort(),contract[name].delta,name+" 確定行");
      assert.deepEqual(after.objects,before.objects,name+" 原本不変");assert.deepEqual(after.invocations,before.invocations);
    }finally{
      page.off("request",start);page.off("response",finish);
      await page.evaluate(()=>sessionStorage.removeItem("trace99-review318"));
    }
    await verify(before,after,delta,result);
    fs.appendFileSync("build/evidence/browser.jsonl",JSON.stringify({action:name,requests:actual,storage_checked:true,delta:contract[name].delta,readback:true})+"\n");
    return result;
  }
  function unchangedPayload(before,after,key,increment){
    assert.ok(before.rows[key]);assert.deepEqual(after.rows[key],[before.rows[key][0]+increment,before.rows[key][1]],key);
  }
  try{
    const group=await api("groups","POST",{kind:"プロジェクト",name:"照合318規程提供者",leaders:["reviewer"],members:["writer"]},201);
    await api("groups","POST",{kind:"プロジェクト",name:"照合318別規程閲覧者",leaders:["reader"]},201);
    const doc=await api("documents","POST",{project:group.id,steps:["project_leader"]},201,"editor-fixture"),resource="documents/"+doc.id;
    const draft=await api(resource+"/revisions","POST",{expected:doc.sequence,title,sections:[{heading:"手続",text:quote}]},201,"editor-fixture");
    const published=await api(resource+"/votes","POST",{expected:draft.sequence,revision:draft.draft,accept:true},200,"review-fixture");
    assert.equal(published.published,draft.draft);
    const writer=await actorPage("editor-fixture","documents");
    await action(writer,"review-list318",async()=>{
      const promise=wait(writer,"GET","rules",200);
      await writer.goto(origin+"#/reviews");
      const response=await promise;await writer.getByRole("heading",{level:1,name:"レビュー",exact:true}).waitFor();
      const list=await response.json();assert.ok(Array.isArray(list));assert.ok(list.every(row=>row.title!==ruleTitle));
    });
    await writer.getByText("レビュー規程を提案",{exact:true}).click();
    await writer.locator("#rule-title").fill(ruleTitle);await writer.locator("#rule-project").selectOption(group.id);await writer.locator("#checks").fill(check);
    const rule=await action(writer,"review-propose318",async()=>{
      const promise=wait(writer,"POST","rules",201);
      await button(writer,"承認を依頼").press("Enter");
      const response=await promise, saved=await response.json();assert.deepEqual(response.request().postDataJSON(),{title:ruleTitle,project:group.id,checks:[check]});
      await listRow(writer).waitFor();assert.equal(await listRow(writer).getByRole("button",{name:"規程を承認",exact:true}).count(),0);
      return saved;
    },async(a,b,d,saved)=>{
      assert.deepEqual(saved,{id:saved.id,project:group.id,title:ruleTitle,checks:[check],author:"writer",approved_by:null});
      assert.deepEqual(b.rows["rule/"+saved.id],[1,saved]);unchangedPayload(a,b,"group/"+group.id,1);
      assert.deepEqual((await api("rules","GET",undefined,200,"editor-fixture")).find(r=>r.id===saved.id),saved);
    });
    await writer.context().close();
    const reviewer=await actorPage("review-fixture");
    await action(reviewer,"review-approve318",async()=>{
      const promise=wait(reviewer,"POST","rules/"+rule.id+"/approve",200);
      await listRow(reviewer).getByRole("button",{name:"規程を承認",exact:true}).press("Enter");
      const response=await promise,saved=await response.json();assert.deepEqual(response.request().postDataJSON(),{});
      await listRow(reviewer).getByRole("button",{name:"観点を確認",exact:true}).waitFor();return saved;
    },async(a,b,d,saved)=>{
      assert.deepEqual(saved,{...rule,approved_by:"reviewer"});assert.deepEqual(b.rows["rule/"+rule.id],[a.rows["rule/"+rule.id][0]+1,saved]);unchangedPayload(a,b,"group/"+group.id,1);
      assert.deepEqual((await api("rules","GET",undefined,200,"review-fixture")).find(r=>r.id===rule.id),saved);
    });
    const source=reviewer.locator("#source-0"),quotation=reviewer.locator("#quote-0"),truth=reviewer.locator("#truth-0");
    await action(reviewer,"review-source318",async()=>{
      const promise=wait(reviewer,"POST","search",200);
      await listRow(reviewer).getByRole("button",{name:"観点を確認",exact:true}).press("Enter");
      const response=await promise;assert.deepEqual(response.request().postDataJSON(),{query:check});
      const hits=await response.json(),hit=hits.find(row=>row.document===doc.id);assert.ok(hit);assert.equal(hit.revision,draft.draft);assert.equal(hit.section,1);assert.match(hit.text,new RegExp(check));
      const opt=source.getByRole("option").filter({hasText:title+" · 第"});await opt.waitFor({state:"attached"});await truth.selectOption("yes");await source.selectOption(await opt.getAttribute("value"));
    });
    const invalid="照合318存在しない引用";
    await quotation.fill(invalid);
    await action(reviewer,"review-rejected318",async()=>{
      const promise=wait(reviewer,"POST","rules/"+rule.id+"/reviews",422);
      await button(reviewer,"判定を確定").press("Enter");
      const response=await promise;assert.deepEqual(response.request().postDataJSON(),{facts:[{check,holds:true,quote:invalid,document:doc.id,revision:draft.draft,section:1}]});
      await reviewer.getByRole("alert").filter({hasText:"引用が指定の節と一致しません。"}).waitFor();
      assert.equal(await quotation.inputValue(),invalid);assert.equal(await truth.inputValue(),"yes");assert.equal(await reviewer.locator("#review-result").count(),0);
    });
    await quotation.fill(quote);
    const result=await action(reviewer,"review-evaluate318",async()=>{
      const promise=wait(reviewer,"POST","rules/"+rule.id+"/reviews",201);
      await button(reviewer,"判定を確定").press("Enter");
      const response=await promise;assert.deepEqual(response.request().postDataJSON(),{facts:[{check,holds:true,quote,document:doc.id,revision:draft.draft,section:1}]});
      const saved=await response.json(),panel=reviewer.locator("#review-result");
      await panel.getByRole("heading",{name:"OK",exact:true}).waitFor();assert.match(await panel.innerText(),new RegExp(quote));assert.match(await panel.innerText(),new RegExp(draft.draft));return saved;
    },async(a,b,d,saved)=>{
      assert.equal(saved.rule,rule.id);assert.equal(saved.reviewer,"reviewer");assert.equal(saved.verdict,"OK");assert.equal(saved.project,group.id);
      assert.deepEqual(saved.trace,[{criterion_id:rule.id+"/1",check,evidence:{check,holds:true,quote,document:doc.id,revision:draft.draft,section:1,heading:"手続"}}]);
      assert.deepEqual(b.rows["review/"+saved.id],[1,saved]);unchangedPayload(a,b,"group/"+group.id,2);unchangedPayload(a,b,"doc/"+doc.id,1);unchangedPayload(a,b,"policy/workflow",1);
      assert.deepEqual(await api("reviews/"+saved.id,"GET",undefined,200,"review-fixture"),saved);
    });
    await reviewer.goto(origin+"#/documents");await reviewer.getByRole("heading",{level:1,name:"文書",exact:true}).waitFor();
    await reviewer.goto(origin+"#/reviews");await reviewer.getByRole("heading",{level:1,name:"レビュー",exact:true}).waitFor();
    await reviewer.getByText("過去の判定を再現",{exact:true}).click();const field=reviewer.locator("#review-id"),unknown="0".repeat(32);await field.fill(unknown);
    await action(reviewer,"review-replay-missing318",async()=>{
      const promise=wait(reviewer,"GET","reviews/"+unknown,404);await button(reviewer,"再現する").press("Enter");await promise;
      await reviewer.getByRole("alert").waitFor();assert.equal(await field.inputValue(),unknown);assert.equal(await reviewer.locator("#review-result").count(),0);
    });
    await field.fill(result.id);
    await action(reviewer,"review-replay318",async()=>{
      const promise=wait(reviewer,"GET","reviews/"+result.id,200);await button(reviewer,"再現する").press("Enter");assert.deepEqual(await (await promise).json(),result);
      const panel=reviewer.locator("#review-result");await panel.getByRole("heading",{name:"OK",exact:true}).waitFor();assert.match(await panel.innerText(),new RegExp(quote));assert.match(await panel.innerText(),new RegExp(draft.draft));
    });
    await reviewer.context().close();
    const outsider=await actorPage("reader-fixture");assert.equal(await listRow(outsider).count(),0);
    await outsider.getByText("過去の判定を再現",{exact:true}).click();await outsider.locator("#review-id").fill(result.id);
    await action(outsider,"review-replay-denied318",async()=>{
      const promise=wait(outsider,"GET","reviews/"+result.id,403);await button(outsider,"再現する").press("Enter");const response=await promise;assert.doesNotMatch(await response.text(),new RegExp(quote));
      await outsider.getByRole("alert").waitFor();assert.equal(await outsider.locator("#review-id").inputValue(),result.id);assert.equal(await outsider.locator("#review-result").count(),0);
    });
    assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
  }finally{for(const context of contexts)await context.close().catch(()=>{});await fixture.close()}
};
