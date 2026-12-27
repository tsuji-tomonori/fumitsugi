const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const {createHash}=require("node:crypto");
const {execFileSync}=require("node:child_process");

module.exports=async function readerJourney99(browser,origin){
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const python=process.env.FUMITSUGI_BROWSER_PYTHON||path.resolve(process.env.VIRTUAL_ENV||".venv","bin/python");
  const snapshot=()=>JSON.parse(execFileSync(python,["-m","tests.e2e.reader99_snapshot"],{encoding:"utf8",maxBuffer:32*1024*1024}));
  const expected=JSON.parse(execFileSync(python,["-c","import json; from packages.tools.testing.reader_journey99 import ACTIONS; print(json.dumps({k:list(v.elements()) for k,v in ACTIONS.items()}))"],{encoding:"utf8"}));
  const fixture=await browser.newContext(), context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:850}});
  try{
    async function post(token,resource,data,status=201){
      const reply=await fixture.request.post(origin+"api/"+resource,{headers:{Authorization:"Bearer "+token,"X-Test-Screen":"fixture"},data});
      assert.equal(reply.status(),status,resource+" "+await reply.text());return reply.json();
    }
    const writer="editor-fixture", reviewer="review-fixture", phrase="観測九九精算特有";
    const oldTitle="照合99読者初版",newTitle="照合99読者新版";
    const oldText=phrase+"の期限は帰着後8営業日以内です。",newText=phrase+"の期限は帰着後2営業日以内です。";
    // Catalogue pages are ordered by document ID, not newest revision. Build
    // 11 independently scoped fixtures then choose the lexicographically largest
    // ID as the target so the stale-citation fallback cannot accidentally find it
    // on page one (random UUID order no longer makes this flow flaky).
    const entries=[];
    for(let i=0;i<11;i++){
      const name="照合99読者操作"+String(i+1);
      const group=await post(writer,"groups",{kind:"プロジェクト",name,leaders:["writer","reviewer"],members:["reader"]});
      const doc=await post(writer,"documents",{project:group.id,steps:["project_leader"]});
      entries.push({name,group,doc});
    }
    entries.sort((a,b)=>a.doc.id.localeCompare(b.doc.id));
    const {name:groupName,group,doc}=entries.pop();
    for(const [i,entry] of entries.entries()){
      assert.ok(entry.doc.id<doc.id);
      const distractor="documents/"+entry.doc.id;
      const result=await post(writer,distractor+"/revisions",{expected:entry.doc.sequence,title:"照合99別文書"+String(i+1),sections:[{heading:"別手続",text:"対象とは別の公開文書です。"}]});
      const live=await post(reviewer,distractor+"/votes",{expected:result.sequence,revision:result.draft,accept:true},200);
      assert.equal(live.published,result.draft);
    }
    const hiddenScope=await post(writer,"groups",{kind:"部署",name:"照合99閲覧不可",leaders:["writer"]});
    const hiddenDoc=await post(writer,"documents",{project:group.id,viewers:[hiddenScope.id]});
    await post(writer,"documents/"+hiddenDoc.id+"/revisions",{expected:hiddenDoc.sequence,title:"照合99非公開範囲",sections:[{heading:phrase,text:phrase+"の期限は非許可の99営業日です。"}]});
    const resource="documents/"+doc.id;
    const first=await post(writer,resource+"/revisions",{expected:doc.sequence,title:oldTitle,sections:[{heading:phrase,text:oldText}]});
    const firstPublished=await post(reviewer,resource+"/votes",{expected:first.sequence,revision:first.draft,accept:true},200);
    const old=firstPublished.published;
    const second=await post(writer,resource+"/revisions",{expected:firstPublished.sequence,title:newTitle,sections:[{heading:phrase,text:newText}]});
    const newer=second.draft;
    assert.equal(second.published,old);assert.ok(newer&&newer!==old);
    await context.addInitScript(()=>{
      localStorage.setItem("access","reader-fixture");
      const original=window.fetch.bind(window);
      window.fetch=(input,init)=>{
        const url=new URL(input instanceof Request?input.url:input,location.href);
        if(url.origin!==location.origin||!url.pathname.startsWith("/api/"))return original(input,init);
        const headers=new Headers(init?.headers??(input instanceof Request?input.headers:{}));
        headers.set("X-Test-Screen",location.hash.startsWith("#document/")?"documents":(location.hash.match(/^#\/([a-z-]+)/)||[])[1]||"initial");
        if(sessionStorage.getItem("trace99-journey"))headers.set("X-Test-Action",sessionStorage.getItem("trace99-journey"));
        return original(input,{...init,headers});
      };
    });
    const page=await context.newPage();page.setDefaultTimeout(15000);page.on("console",m=>{if(m.type()==="error")console.error(m.text())});page.on("pageerror",e=>console.error(e));
    const button=name=>page.getByRole("button",{name,exact:true});
    const report="build/evidence/browser.jsonl";
    const sortRows=rows=>rows.map(row=>JSON.stringify(row)).sort();
    const favoriteKey=createHash("sha256").update("reader\0"+doc.id).digest("hex");
    const difference=(before,after)=>[...new Set([...Object.keys(before.rows),...Object.keys(after.rows)])].filter(k=>JSON.stringify(before.rows[k])!==JSON.stringify(after.rows[k])).map(key=>({key,kind:key.split("/")[0],op:before.rows[key]?(after.rows[key]?"U":"D"):"C",before:before.rows[key],after:after.rows[key]}));
    function canonical(req,res){
      const url=new URL(req.url());let route=url.pathname;
      if(route==="/api/"+resource)route="/api/documents/{key}";
      if(route==="/api/shelf/"+doc.id)route="/api/shelf/{key}";
      let query=url.search.slice(1);
      if(url.searchParams.has("references")){assert.deepEqual(url.searchParams.getAll("references"),[doc.id]);assert.equal([...url.searchParams].length,1);query="references=<document>"}
      else if(url.searchParams.has("revision")){assert.ok([old,newer].includes(url.searchParams.get("revision")));assert.equal([...url.searchParams].length,1);query="revision=<revision>"}
      else if(url.searchParams.has("space")){
        assert.equal(url.searchParams.get("number"),"1");assert.equal(url.searchParams.get("metadata"),"");
        assert.deepEqual(url.searchParams.getAll("space"),[group.id]);assert.equal([...url.searchParams].length,3);
        query="number=1&metadata=&space=<group>";
      }
      else if(url.searchParams.has("source")){assert.equal(url.searchParams.get("source"),"検索");query="source=検索"}
      else if(url.searchParams.has("kind")){assert.equal(url.searchParams.get("kind"),"お気に入り");query="kind=お気に入り"}
      return [req.method(),route,res.status(),query];
    }
    const same=(before,after,delta)=>{assert.deepEqual(delta,[]);assert.deepEqual(after.favorites,before.favorites)};
    function audit(revision,kind,extra={},target=doc.id){return (before,after,delta)=>{
      assert.deepEqual(delta.map(r=>r.op+" "+r.kind).sort(),["C audit","C audit-trace"]);
      const record=delta.find(r=>r.kind==="audit").after[1];
      assert.deepEqual([record.actor,record.document,record.revision,record.kind],["reader",target,revision,kind]);
      for(const [key,value] of Object.entries(extra))assert.equal(record[key],value);
      const index=delta.find(r=>r.kind==="audit-trace").after[1];
      assert.deepEqual(index,{id:record.trace.replaceAll("-","")+"/"+record.id.slice(2),event:record.id});
      assert.deepEqual(after.favorites,before.favorites);
    }}
    function favorite(add){return (before,after,delta)=>{
      const keys=["doc/"+doc.id,"group/"+group.id,"policy/workflow"];
      assert.deepEqual(delta.map(r=>r.key).sort(),[...keys,"favorite/"+favoriteKey].sort());
      for(const row of delta.filter(r=>keys.includes(r.key))){assert.equal(row.op,"U");assert.equal(row.after[0],row.before[0]+1);assert.deepEqual(row.after[1],row.before[1])}
      const fav=delta.find(r=>r.kind==="favorite");assert.equal(fav.op,add?"C":"D");
      const saved=(add?after:before).favorites[favoriteKey];assert.equal(saved.owner,"reader");assert.equal(saved.document,doc.id);assert.equal(saved.id,favoriteKey);
      assert.equal(Boolean(after.favorites[favoriteKey]),add);
      for(const key of new Set([...Object.keys(before.favorites),...Object.keys(after.favorites)]))if(key!==favoriteKey)assert.deepEqual(before.favorites[key],after.favorites[key]);
    }}
    async function action(name,perform,verify=same){
      await page.waitForLoadState("networkidle");const before=snapshot(),requests=new Map();
      const start=req=>{if(new URL(req.url()).origin===new URL(origin).origin&&new URL(req.url()).pathname.startsWith("/api/"))requests.set(req,null)};
      const finish=res=>{if(requests.has(res.request()))requests.set(res.request(),res)};
      await page.evaluate(name=>sessionStorage.setItem("trace99-journey",name),name);
      page.on("request",start);page.on("response",finish);
      try{
        await perform();await page.waitForLoadState("networkidle");
        const actual=[...requests].map(([req,res])=>{assert.ok(res,name+" 応答なし");assert.equal(req.headers()["x-test-action"],name);assert.equal(req.headers()["authorization"],"Bearer reader-fixture");return canonical(req,res)});
        assert.deepEqual(sortRows(actual),sortRows(expected[name]),name+" 通信区間");
        const after=snapshot(),delta=difference(before,after);
        assert.deepEqual(after.objects,before.objects);assert.deepEqual(after.invocations,before.invocations);
        const extra=await verify(before,after,delta);
        fs.appendFileSync(report,JSON.stringify({action:name,requests:actual,storage_checked:true,objects_unchanged:true,
          delta:delta.map(row=>row.op+" "+row.kind).sort(),revision_matched:true,...extra})+"\n");
        const evidenceDir=process.env.FUMITSUGI_READER99_SCREENSHOTS;
        if(evidenceDir){fs.mkdirSync(evidenceDir,{recursive:true});await page.screenshot({path:path.join(evidenceDir,name+".png"),fullPage:true,animations:"disabled"})}
        console.log(name+" "+JSON.stringify(actual)+" "+JSON.stringify(delta.map(r=>r.op+" "+r.kind)));
      }catch(error){
        // On the synthetic fixture, keep the actual failed action observable
        // without changing its expected HTTP/SQL changes or retrying a click.
        const observed=[...requests].map(([req,res])=>({
          method:req.method(),path:new URL(req.url()).pathname,query:new URL(req.url()).search,
          status:res?.status()??null,failure:req.failure()?.errorText??null
        }));
        const screen=await page.evaluate(title=>({
          hash:location.hash,
          heading:document.querySelector("article h1")?.textContent??null,
          notice:document.querySelector("#operation-status")?.textContent??null,
          active:document.activeElement?.tagName??null,
          activeHref:document.activeElement?.getAttribute("href")??null,
          busy:[...document.querySelectorAll("[aria-busy=true]")].map(node=>node.tagName),
          matching:[...document.querySelectorAll("article a")].filter(node=>node.textContent===title)
            .map(node=>({href:node.getAttribute("href"),connected:node.isConnected,
              visible:node.getClientRects().length>0}))
        }),newTitle).catch(()=>null);
        console.error("reader99 failed action",name,JSON.stringify({observed,screen}));
        throw error;
      }finally{page.off("request",start);page.off("response",finish);await page.evaluate(()=>sessionStorage.removeItem("trace99-journey"))}
    }
    const readReply=(revision,source,status=200)=>{
      const pending=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/"+resource);
      return async()=>{
        const r=await pending,url=new URL(r.url());
        assert.equal(r.status(),status,"文書参照のHTTP状態");
        assert.equal(url.searchParams.get("revision"),revision??null,"文書参照の対象版");
        assert.equal(url.searchParams.get("source"),source??null,"文書参照の遷移元");
        return r;
      };
    };
    const heading=title=>page.getByRole("heading",{level:1,name:title,exact:true});
    await page.goto(origin+"#/documents");await page.locator("#search").waitFor({timeout:60000});
    await action("reader-search",async()=>{
      await page.locator("#search").fill(phrase);const got=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/search");
      await page.locator(".filters").getByRole("button",{name:"検索",exact:true}).click();
      const response=await got;assert.deepEqual(response.request().postDataJSON(),{query:phrase});
      const rows=await response.json();assert.deepEqual(rows.map(r=>[r.document,r.revision]),[[doc.id,old]]);
      await page.getByRole("link",{name:"文書を開く",exact:true}).waitFor();assert.equal(await page.getByRole("link",{name:"文書を開く",exact:true}).count(),1);
      assert.ok(!(await page.locator("article").textContent()).includes(newTitle));
    });
    await action("reader-search-open",async()=>{
      const got=readReply(null,"検索");await page.getByRole("link",{name:"文書を開く",exact:true}).click();
      const result=await (await got()).json();assert.equal(result.id,old);assert.equal(result.sections[0].text,oldText);await heading(oldTitle).waitFor();
    },audit(old,"閲覧",{source:"検索"}));
    await action("reader-favorite-add",async()=>{
      const reply=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/shelf/"+doc.id);await button("お気に入りに追加").click();
      const result=await reply;assert.deepEqual(result.request().postDataJSON(),{revision:old,action:"追加"});assert.deepEqual(await result.json(),{favorite:true});
      await page.getByText("お気に入りに追加しました。",{exact:true}).waitFor();
    },favorite(true));
    const panel=page.locator(".reader-ai");
    async function question(revision,text){
      if(!(await panel.evaluate(e=>e.open)))await panel.locator("summary").click();
      await panel.getByRole("textbox",{name:"質問を入力"}).fill(phrase);
      const pending=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/answers");
      const permission=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/catalog");
      await panel.getByRole("button",{name:"質問する",exact:true}).click();
      const response=await pending;assert.deepEqual(response.request().postDataJSON(),{query:phrase,document:doc.id});
      const result=await response.json();assert.equal(result.answer,text);assert.equal(result.status,"引用");
      assert.deepEqual(result.citations.map(c=>[c.document,c.revision,c.section]),[[doc.id,revision,1]]);
      const rechecked=await permission;
      assert.equal(rechecked.status(),200);
      assert.deepEqual([...new URL(rechecked.url()).searchParams],[["references",doc.id]]);
      const checked=await rechecked.json();
      assert.deepEqual(checked.permitted.map(row=>[row.id,row.revision]),[[doc.id,revision]]);
      await panel.locator(".reader-turn").last().getByText(text,{exact:true}).waitFor();
    }
    async function cite(revision,text,title){
      const ready=readReply(revision,null);await panel.getByRole("button",{name:"引用した版と節を開く",exact:true}).last().click();
      const body=await (await ready()).json();assert.equal(body.id,revision);assert.equal(body.sections[0].text,text);
      await page.waitForURL(new RegExp("revision="+revision+"&section=1$"));await heading(title).waitFor();
      await page.locator("#read-section-1 mark").getByText(text,{exact:true}).waitFor();
    }
    await action("reader-question-old",()=>question(old,oldText),audit(old,"回答参照",{section:1}));
    await action("reader-cite-old",()=>cite(old,oldText,oldTitle),audit(old,"閲覧"));
    const published=await post(reviewer,resource+"/votes",{expected:second.sequence,revision:newer,accept:true},200);assert.equal(published.published,newer);
    await action("reader-cite-stale",async()=>{
      const denied=readReply(old,null,404);
      const fallback=page.waitForResponse(r=>{
        const url=new URL(r.url());
        return url.pathname==="/api/catalog"&&url.search==="?number=1";
      });
      await panel.getByRole("button",{name:"引用した版と節を開く",exact:true}).last().click();
      const body=await (await denied()).text();assert.ok(!body.includes(oldText)&&!body.includes(newText));
      await page.getByText("引用した版を参照できません。別の版への切り替えは行いません。",{exact:true}).waitFor();
      const restored=await fallback;assert.equal(restored.status(),200);
      const firstPage=await restored.json();assert.equal(firstPage.number,1);assert.ok(firstPage.total>=11);
      assert.equal(firstPage.rows.length,10);assert.ok(firstPage.rows.every(row=>row.id!==doc.id));
      await page.waitForURL(/#\/documents$/);assert.equal(await page.getByText(oldText,{exact:true}).count(),0);
      assert.equal(await page.getByRole("link",{name:newTitle,exact:true}).count(),0);
    });
    await action("reader-open-space",async()=>{
      const space=page.locator(".space-nav").getByRole("link",{name:groupName,exact:true});
      await space.waitFor();assert.equal(await space.count(),1);
      assert.equal(await space.getAttribute("href"),"#/documents?space="+group.id);
      const pending=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/catalog");
      await space.click();
      const reply=await pending;assert.equal(reply.status(),200);
      const url=new URL(reply.url());
      assert.deepEqual(Object.fromEntries(url.searchParams),{number:"1",metadata:"",space:group.id});
      const listed=await reply.json();assert.equal(listed.number,1);assert.equal(listed.total,1);
      assert.deepEqual(listed.rows.map(row=>[row.id,row.revision,row.title]),[[doc.id,newer,newTitle]]);
      await page.waitForURL(new RegExp("#/documents\\?space="+group.id+"$"));
      await page.getByText("スペース： "+groupName,{exact:true}).waitFor();
      await page.locator("article .entry").getByRole("link",{name:newTitle,exact:true}).waitFor();
    });
    await action("reader-open-new",async()=>{
      const target=page.locator("article .entry").getByRole("link",{name:newTitle,exact:true});
      await target.waitFor();
      assert.equal(await target.count(),1);
      assert.equal(await target.getAttribute("href"),"#document/"+doc.id);
      const got=readReply(null,null);await target.click();
      const body=await (await got()).json();assert.equal(body.id,newer);assert.equal(body.sections[0].text,newText);await heading(newTitle).waitFor();
    },audit(newer,"閲覧"));
    await action("reader-question-new",()=>question(newer,newText),audit(newer,"回答参照",{section:1}));
    await action("reader-cite-new",()=>cite(newer,newText,newTitle),audit(newer,"閲覧"));
    await action("reader-favorite-list",async()=>{
      const got=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/shelf");await page.getByRole("link",{name:"お気に入り",exact:true}).first().click();
      const rows=await (await got).json();assert.deepEqual(rows.filter(r=>r.id===doc.id).map(r=>[r.id,r.revision]),[[doc.id,newer]]);
      await page.getByRole("link",{name:newTitle,exact:true}).waitFor();
    });
    await action("reader-favorite-remove",async()=>{
      const row=page.locator(".entry").filter({has:page.getByRole("link",{name:newTitle,exact:true})});
      const got=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/shelf/"+doc.id);
      await row.getByRole("button",{name:"解除",exact:true}).click();const reply=await got;
      assert.deepEqual(reply.request().postDataJSON(),{revision:newer,action:"解除"});assert.deepEqual(await reply.json(),{favorite:false});
      await page.getByText("お気に入りを解除しました。",{exact:true}).waitFor();assert.equal(await page.getByRole("link",{name:newTitle,exact:true}).count(),0);
    },favorite(false));
    // The dedicated question screen sends no document id, unlike the in-document
    // panel. Its authorization comes from the current audience, not the screen.
    const questionGroupData={kind:"プロジェクト",name:"照合99横断質問限定",leaders:["writer"],members:["reader"]};
    const questionGroup=await post(writer,"groups",questionGroupData);
    const questionDoc=await post(writer,"documents",{project:questionGroup.id,viewers:[questionGroup.id]});
    const questionPhrase="横断質問九十九専用鍵";
    const questionTitle="照合99横断質問原本",questionText=questionPhrase+"の答えは専用公開値です。";
    const questionResource="documents/"+questionDoc.id;
    const questionPublished=await post(writer,questionResource+"/revisions",{expected:questionDoc.sequence,title:questionTitle,sections:[{heading:questionPhrase,text:questionText}]});
    assert.ok(questionPublished.published);
    const subjectResponse=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/me"&&r.status()===200);
    await page.goto(origin+"#/questions");
    const actor=(await (await subjectResponse).json()).subject;
    assert.equal(actor,"reader");
    const questionInput=page.locator("#question");
    await questionInput.waitFor({timeout:60000});
    const groupKey="group/"+questionGroup.id,docKey="doc/"+questionDoc.id;
    function scopedCheck(active,outcome,verify){
      return async(before,after,delta)=>{
        for(const state of [before,after]){
          assert.equal(state.rows[groupKey][1].members.includes(actor),active);
          assert.deepEqual(state.rows[docKey][1].viewers,[questionGroup.id]);
          assert.equal(state.rows[docKey][1].published,questionPublished.published);
        }
        await verify(before,after,delta);
        return {question_scope:{actor,document:questionDoc.id,revision:questionPublished.published,membership_active:active,outcome}};
      };
    }
    await action("global-question-invalid",async()=>{
      await questionInput.fill("問".repeat(201));await button("根拠を調べる").click();
      await page.getByText("200文字以内で入力してください。",{exact:true}).waitFor();
      assert.equal(await questionInput.inputValue(),"問".repeat(201));
    },scopedCheck(true,"validation",same));
    async function globalQuestion(allowed){
      await questionInput.fill(questionPhrase);
      const pending=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/answers");
      await button("根拠を調べる").click();
      const response=await pending;
      assert.equal(response.status(),200);
      assert.deepEqual(response.request().postDataJSON(),{query:questionPhrase});
      const result=await response.json();
      if(allowed){
        assert.equal(result.status,"引用");assert.equal(result.answer,questionText);
        assert.deepEqual(result.citations.map(c=>[c.document,c.revision,c.section,c.title,c.text]),[[questionDoc.id,questionPublished.published,1,questionTitle,questionText]]);
        await page.getByRole("heading",{name:"回答",exact:true}).waitFor();
        await page.getByText(questionText,{exact:true}).first().waitFor();
        const citation=page.getByRole("link",{name:"引用した版と節を開く",exact:true});
        assert.equal(await citation.count(),1);
        assert.equal(await citation.getAttribute("href"),"#/documents/"+questionDoc.id+"?revision="+questionPublished.published+"&section=1");
      }else{
        assert.equal(result.answer,"閲覧できる公開文書から回答の根拠を確認できませんでした。");
        assert.deepEqual(result.citations,[]);
        await page.getByRole("heading",{name:"根拠不足",exact:true}).waitFor();
        assert.equal(await page.getByRole("link",{name:"引用した版と節を開く",exact:true}).count(),0);
        const visible=await page.locator("article").textContent();
        assert.ok(!visible.includes(questionText)&&!visible.includes(questionTitle));
        assert.ok(!JSON.stringify(result).includes(questionDoc.id)&&!JSON.stringify(result).includes(questionPublished.published));
      }
    }
    await action("global-question-allowed",()=>globalQuestion(true),
      scopedCheck(true,"citation",audit(questionPublished.published,"回答参照",{section:1},questionDoc.id)));
    // Membership is revoked through the real API outside the operation interval.
    const groupList=await fixture.request.get(origin+"api/groups",{headers:{Authorization:"Bearer "+writer,"X-Test-Screen":"fixture"}});
    assert.equal(groupList.status(),200);
    const liveGroup=(await groupList.json()).find(row=>row.id===questionGroup.id);
    const revoked=await fixture.request.put(origin+"api/groups/"+questionGroup.id,{headers:{Authorization:"Bearer "+writer,"X-Test-Screen":"fixture"},data:{...questionGroupData,members:[],expected:liveGroup.generation}});
    assert.equal(revoked.status(),200,await revoked.text());
    assert.deepEqual((await revoked.json()).members,[]);
    await action("global-question-revoked",()=>globalQuestion(false),scopedCheck(false,"not-found",same));
    return Object.keys(expected).length;
  }finally{await fixture.close();await context.close()}
};
