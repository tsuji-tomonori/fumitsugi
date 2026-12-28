const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const {execFileSync}=require("node:child_process");

module.exports=async function inquiryTrace99(browser,origin,guideCapture){
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const python=process.env.FUMITSUGI_BROWSER_PYTHON||path.resolve(process.env.VIRTUAL_ENV||".venv","bin/python");
  const snapshot=()=>JSON.parse(execFileSync(python,["-m","tests.e2e.trace99_snapshot","--inquiry"],{encoding:"utf8",maxBuffer:32*1024*1024}));
  const contract=JSON.parse(execFileSync(python,["-c","import json; from packages.tools.testing.inquiry_actions99 import ACTIONS,delta_for; print(json.dumps({k:{'requests':list(v.elements()),'delta':delta_for(k)} for k,v in ACTIONS.items()}))"],{encoding:"utf8"}));
  const fixture=await browser.newContext(), contexts=[];
  const title="照合332公開原本",quote="照合332の手順です。",reply="照合332では公開原本を確認しました。";
  async function api(resource,method="GET",data,status=200,actor="browser-fixture"){
    const r=await fixture.request.fetch(origin+"api/"+resource,{method,data,headers:{Authorization:"Bearer "+actor,"X-Test-Screen":"fixture"}});
    assert.equal(r.status(),status,resource+" "+await r.text());return r.json();
  }
  const external=[],errors=[];
  async function actorPage(token,route="activity-history"){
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
        const action=sessionStorage.getItem("trace99-inquiry332");if(action)headers.set("X-Test-Action",action);
        return original(input,{...init,headers});
      };
    },token);
    const page=await context.newPage();page.on("pageerror",e=>errors.push(e.message));page.setDefaultTimeout(20000);
    await page.goto(origin+"#/"+route);await page.getByRole("heading",{level:1,name:route==="activity-history"?"操作履歴":"文書",exact:true}).waitFor({timeout:60000});
    return page;
  }
  const sort=rows=>rows.map(r=>JSON.stringify(r)).sort();
  const changes=(a,b)=>[...new Set([...Object.keys(a.rows),...Object.keys(b.rows)])].filter(key=>JSON.stringify(a.rows[key])!==JSON.stringify(b.rows[key])).map(key=>({key,kind:key.split("/")[0],op:a.rows[key]?b.rows[key]?"U":"D":"C",before:a.rows[key],after:b.rows[key]}));
  function wait(page,method,resource,status){return page.waitForResponse(r=>r.request().method()===method&&new URL(r.url()).pathname==="/api/"+resource&&r.status()===status);}
  const button=(page,name)=>page.getByRole("button",{name,exact:true});
  async function action(page,name,perform,verify=()=>{}){
    await page.waitForLoadState("networkidle");
    const before=snapshot(),reqs=new Map();
    const start=r=>{const u=new URL(r.url());if(u.origin===new URL(origin).origin&&u.pathname.startsWith("/api/"))reqs.set(r,null)};
    const finish=r=>{if(reqs.has(r.request()))reqs.set(r.request(),r)};
    await page.evaluate(name=>sessionStorage.setItem("trace99-inquiry332",name),name);
    page.on("request",start);page.on("response",finish);
    let actual,after,delta,result;
    try{
      result=await perform();await page.waitForLoadState("networkidle");
      actual=[...reqs].map(([req,res])=>{
        assert.ok(res,name+" 応答なし");assert.equal(req.headers()["x-test-action"],name);
        const url=new URL(req.url());
        const key=url.pathname.replace(/^\/api\/activity\/[0-9a-f-]{36}(?=\/|$)/,"/api/activity/{trace}").replace(/^\/api\/inquiry-threads\/[a-f0-9]{64}$/,"/api/inquiry-threads/{key}");
        return [req.method(),key,res.status(),url.search.slice(1)];
      });
      assert.deepEqual(sort(actual),sort(contract[name].requests),name+" 通信区間");
      after=snapshot();delta=changes(before,after);
      assert.deepEqual(delta.map(d=>d.op+" "+d.kind).sort(),contract[name].delta,name+" 確定行");
      assert.deepEqual(after.objects,before.objects,name+" 原本不変");assert.deepEqual(after.invocations,before.invocations);
    }finally{
      page.off("request",start);page.off("response",finish);
      await page.evaluate(()=>sessionStorage.removeItem("trace99-inquiry332"));
    }
    await verify(before,after,delta,result);
    fs.appendFileSync("build/evidence/browser.jsonl",JSON.stringify({action:name,requests:actual,storage_checked:true,delta:contract[name].delta,readback:true})+"\n");
    return result;
  }
  const board=origin+"#/activity-history?board="+encodeURIComponent("問い合わせ");
  const row=(page,key)=>page.locator('[data-ticket="'+key+'"]');
  const projected=event=>({time:event.time,kind:event.kind,trace:event.trace});
  try{
    const group=await api("groups","POST",{kind:"プロジェクト",name:"照合332文書提供者",leaders:["browser-user"],members:["writer","reader"]},201);
    const doc=await api("documents","POST",{project:group.id},201),resource="documents/"+doc.id;
    const published=await api(resource+"/revisions","POST",{expected:doc.sequence,title,sections:[{heading:"手続",text:quote}]},201);
    assert.ok(published.published);
    assert.equal((await api(resource,"GET",undefined,200,"reader-fixture")).id,published.published);
    const events=Object.entries(snapshot().rows).filter(([key,[version,r]])=>key.startsWith("audit/")&&r.actor==="reader"&&r.document===doc.id&&r.revision===published.published&&r.kind==="閲覧");
    assert.equal(events.length,1);const event=events[0][1][1],trace=event.trace;assert.match(trace,/^[0-9a-f-]{36}$/);
    const reporter=await actorPage("reader-fixture","documents");
    const history=await action(reporter,"history-list332",async()=>{
      const response=wait(reporter,"GET","activity",200);await reporter.goto(origin+"#/activity-history");
      const received=await response;assert.equal(new URL(received.url()).search,"?scope=self");
      await reporter.getByRole("heading",{level:1,name:"操作履歴",exact:true}).waitFor();
      const list=await received.json();assert.ok(list.some(r=>r.trace===trace));
      const expected=Object.entries(snapshot().rows).filter(([key,[version,r]])=>key.startsWith("audit/")&&r.actor==="reader").map(([,item])=>JSON.stringify(projected(item[1]))).sort();
      assert.deepEqual(list.map(r=>JSON.stringify(projected(r))).sort(),expected);return list;
    });
    const index=history.findIndex(item=>item.trace===trace);assert.ok(index>=0);
    await action(reporter,"history-detail332",async()=>{
      const response=wait(reporter,"GET","activity/"+trace,200);const card=reporter.locator("article .entry").nth(index);
      assert.equal(await card.locator("strong").textContent(),event.kind);await card.getByRole("button",{name:"操作の詳細",exact:true}).press("Enter");
      const received=await response;assert.equal(new URL(received.url()).search,"?scope=self");assert.deepEqual(await received.json(),[projected(event)]);
      await reporter.getByText("要求ID："+trace,{exact:true}).waitFor();assert.equal(await reporter.locator("#activity-count").innerText(),"参照可能な操作履歴：1件");
    });
    const ticket=await action(reporter,"inquiry-create332",async()=>{
      const response=wait(reporter,"POST","activity/"+trace+"/inquiries",200);await button(reporter,"この要求IDで運営に問い合わせる").press("Enter");
      const received=await response;assert.equal(new URL(received.url()).search,"?scope=self");assert.equal(received.request().postData(),null);
      const created=await received.json();assert.deepEqual(Object.keys(created).sort(),["id","reporter","status","time","trace"]);assert.equal(created.reporter,"reader");assert.equal(created.trace,trace);assert.equal(created.status,"受付");
      await reporter.getByText("要求IDで問い合わせを受け付けました。",{exact:true}).waitFor();return created;
    },async(a,b,d,created)=>{
      assert.deepEqual(b.rows["inquiry/"+created.id],[1,created]);assert.deepEqual(b.rows["inquiry-audit/"+created.id],[1,{id:created.id,actor:"reader",trace,time:created.time,operation:"受付"}]);
      const current=(await api("inquiry-threads","GET",undefined,200,"reader-fixture")).find(r=>r.id===created.id);assert.equal(current.generation,0);assert.equal(current.reporter,"reader");assert.deepEqual(current.actions,[]);
    });
    await action(reporter,"inquiry-repeat332",async()=>{
      const response=wait(reporter,"POST","activity/"+trace+"/inquiries",200);await button(reporter,"この要求IDで運営に問い合わせる").press("Enter");assert.deepEqual(await (await response).json(),ticket);
      await reporter.getByText("要求IDで問い合わせを受け付けました。",{exact:true}).waitFor();
    });
    const admin=await actorPage("browser-fixture");
    await action(admin,"inquiry-board332",async()=>{
      const response=wait(admin,"GET","inquiry-threads",200);await admin.goto(board);
      const current=(await (await response).json()).find(r=>r.id===ticket.id);assert.equal(current.generation,0);assert.equal(current.trace,trace);assert.deepEqual(current.actions,["引受"]);
      await row(admin,ticket.id).getByRole("button",{name:"担当する",exact:true}).waitFor();assert.match(await row(admin,ticket.id).innerText(),new RegExp(trace));
    });
    const target="inquiry-threads/"+ticket.id;
    // 別管理者が先に同じ受付を引き受ける。旧画面は実HTTPで409になる。
    const taken=await api(target,"POST",{action:"引受",expected:0},200,"review-fixture");assert.equal(taken.generation,1);assert.equal(taken.assignee,"reviewer");
    await action(admin,"inquiry-stale332",async()=>{
      const response=wait(admin,"POST",target,409);await row(admin,ticket.id).getByRole("button",{name:"担当する",exact:true}).press("Enter");
      const received=await response;assert.deepEqual(received.request().postDataJSON(),{action:"引受",expected:0});
      await admin.getByRole("alert").filter({hasText:"別の操作が確定しました。"}).waitFor();await row(admin,ticket.id).getByRole("button",{name:"担当を引き継ぐ",exact:true}).waitFor();assert.equal(await row(admin,ticket.id).locator("#reply-"+ticket.id).count(),0);
    });
    async function transition(page,name,label,command,status,actor){
      return action(page,name,async()=>{
        const response=wait(page,"POST",target,200), refreshed=wait(page,"GET","inquiry-threads",200);await row(page,ticket.id).getByRole("button",{name:label,exact:true}).press("Enter");
        const received=await response;assert.deepEqual(received.request().postDataJSON(),command);const current=await received.json();assert.equal(current.status,status);assert.equal(current.generation,command.expected+1);
        assert.deepEqual((await (await refreshed).json()).find(r=>r.id===ticket.id),current);
        if(command.action==="引継")await row(page,ticket.id).getByRole("button",{name:"回答を送る",exact:true}).waitFor();
        await row(page,ticket.id).getByRole("heading",{name:"問い合わせ ・ "+status,exact:true}).waitFor();
        if(command.action==="回答"||command.action==="確認")assert.equal(await row(page,ticket.id).getByText(reply,{exact:true}).count(),1);
        return current;
      },async(a,b,d,current)=>{
        const {actions,...saved}=current,previous=a.rows["inquiry/"+ticket.id],generation=command.expected+1;
        const actual=b.rows["inquiry/"+ticket.id],physical={...saved};if(physical.answer===null)delete physical.answer;
        assert.deepEqual(actual,[previous[0]+1,physical]);assert.equal(saved.reporter,ticket.reporter);assert.equal(saved.trace,trace);
        const last=saved.history.at(-1);assert.equal(last.actor,actor);assert.equal(last.operation,command.action);assert.deepEqual(saved.history.slice(0,-1),previous[1].history);
        const auditKey=ticket.id+"/"+generation;assert.deepEqual(b.rows["inquiry-audit/"+auditKey],[1,{id:auditKey,trace,...last}]);
        if(command.action==="回答"){
          assert.equal(saved.answer,reply);const [version,notice]=b.rows["inquiry-notice/"+ticket.id];assert.equal(version,1);assert.equal(notice.id,ticket.id);assert.equal(notice.recipient,"reader");assert.ok(notice.time);
        }
        const reported=(await api("inquiry-threads","GET",undefined,200,actor==="reader"?"reader-fixture":"browser-fixture")).find(r=>r.id===ticket.id);assert.deepEqual(reported,current);
      });
    }
    const handoff=await transition(admin,"inquiry-handoff332","担当を引き継ぐ",{action:"引継",expected:1},"対応中","browser-user");assert.equal(handoff.assignee,"browser-user");
    const beforeAnswerFeed=await api("messages","GET",undefined,200,"reader-fixture");
    await row(admin,ticket.id).locator("#reply-"+ticket.id).fill(reply);
    await transition(admin,"inquiry-answer332","回答を送る",{action:"回答",expected:2,answer:reply},"回答済み","browser-user");
    // OPS-045: 同じ実受付の回答通知を本人だけが読み、既読と完了を区別する。
    const beforeNotice=snapshot();
    const noticeList=wait(reporter,"GET","messages",200);await reporter.goto(origin+"#/notices");
    const feed=await (await noticeList).json();
    await reporter.getByRole("heading",{level:1,name:"公開通知",exact:true}).waitFor();
    const newItems=feed.items.filter(item=>!beforeAnswerFeed.items.some(old=>old.id===item.id));
    assert.equal(newItems.length,1);const notice=newItems[0];
    assert.deepEqual(notice,{id:notice.id,kind:"問い合わせ回答",title:"回答を確認してください",target:null,action:true,read:false});
    assert.equal(feed.unread,beforeAnswerFeed.unread+1);assert.equal(feed.pending,beforeAnswerFeed.pending+1);
    const order=items=>items.map(item=>item.kind+"　"+item.title);
    const entries=page=>page.locator(".entry").filter({has:page.locator("strong")});
    const showFeed=async(page,actual)=>{
      await page.locator("#notice-count").getByText("未読 "+actual.unread+"件　要対応 "+actual.pending+"件",{exact:true}).waitFor();
      assert.deepEqual(await entries(page).locator("strong").allTextContents(),order(actual.items));
    };
    await showFeed(reporter,feed);assert.deepEqual(snapshot(),beforeNotice,"[inquiry-notice-readonly]");
    const outsider=await actorPage("editor-fixture","documents");
    const otherIdentity=await api("me","GET",undefined,200,"editor-fixture");assert.equal(otherIdentity.subject,"writer");assert.equal(otherIdentity.admin,false);
    const otherNoticeList=wait(outsider,"GET","messages",200);await outsider.goto(origin+"#/notices");
    const otherFeed=await (await otherNoticeList).json();assert.ok(!otherFeed.items.some(item=>item.id===notice.id));
    await showFeed(outsider,otherFeed);
    assert.deepEqual(await api("messages/"+notice.id+"/read","PUT",undefined,404,"editor-fixture"),{detail:"対象の通知がありません。"});assert.deepEqual(snapshot(),beforeNotice,"[inquiry-notice-other-actor-denied]");
    const notification=actual=>entries(reporter).nth(actual.items.findIndex(item=>item.id===notice.id));
    const marked=wait(reporter,"PUT","messages/"+notice.id+"/read",200);
    await notification(feed).getByRole("button",{name:"既読にする",exact:true}).click();
    const markResponse=await marked;assert.equal(markResponse.request().postData(),null);
    const readFeed=await markResponse.json();assert.equal(readFeed.unread,feed.unread-1);assert.equal(readFeed.pending,feed.pending);
    const byId=items=>items.map(item=>JSON.stringify(item)).sort();
    assert.deepEqual(byId(readFeed.items),byId(feed.items.map(item=>item.id===notice.id?{...item,read:true}:item)));
    await showFeed(reporter,readFeed);await notification(readFeed).getByText("既読",{exact:true}).waitFor();
    const afterRead=snapshot();assert.deepEqual(changes(beforeNotice,afterRead).map(r=>[r.op,r.kind,r.key]),[["C","read-receipt","read-receipt/"+notice.id]]);
    assert.deepEqual(afterRead.rows["read-receipt/"+notice.id],[1,{id:notice.id,owner:"reader"}]);
    assert.deepEqual(afterRead.objects,beforeNotice.objects);assert.deepEqual(afterRead.invocations,beforeNotice.invocations);
    assert.equal(await notification(readFeed).getByRole("link",{name:"対応する",exact:true}).count(),1,"[inquiry-notice-read-still-pending]");
    if(guideCapture)await guideCapture(reporter,"100-inquiry-reader-notice",notification(readFeed).getByRole("link",{name:"対応する",exact:true}));
    assert.deepEqual(snapshot(),afterRead);
    await action(reporter,"inquiry-reader-board332",async()=>{
      const response=wait(reporter,"GET","inquiry-threads",200);await notification(readFeed).getByRole("link",{name:"対応する",exact:true}).click();
      const current=(await (await response).json()).find(r=>r.id===ticket.id);assert.equal(current.generation,3);assert.equal(current.answer,reply);assert.deepEqual(current.actions,["確認"]);
      await row(reporter,ticket.id).getByText(reply,{exact:true}).waitFor();await row(reporter,ticket.id).getByRole("button",{name:"回答を確認して完了",exact:true}).waitFor();
    });
    if(guideCapture)await guideCapture(reporter,"100-inquiry-reader-complete",row(reporter,ticket.id).getByRole("button",{name:"回答を確認して完了",exact:true}));
    const done=await transition(reporter,"inquiry-confirm332","回答を確認して完了",{action:"確認",expected:3},"完了","reader");assert.deepEqual(done.actions,[]);
    const afterComplete=snapshot();const finalNoticeList=wait(reporter,"GET","messages",200);await reporter.goto(origin+"#/notices");
    const completedFeed=await (await finalNoticeList).json();assert.deepEqual(completedFeed.items,readFeed.items.filter(item=>item.id!==notice.id));
    assert.equal(completedFeed.unread,readFeed.unread);assert.equal(completedFeed.pending,readFeed.pending-1);
    await showFeed(reporter,completedFeed);assert.deepEqual(snapshot(),afterComplete,"[inquiry-notice-complete-removes-task]");
    assert.deepEqual(afterComplete.rows["inquiry-notice/"+ticket.id],afterRead.rows["inquiry-notice/"+ticket.id]);
    assert.deepEqual(afterComplete.rows["read-receipt/"+notice.id],afterRead.rows["read-receipt/"+notice.id]);
    if(process.env.FUMITSUGI_INQUIRY100_EVIDENCE){
      const dir=process.env.FUMITSUGI_INQUIRY100_EVIDENCE;fs.mkdirSync(dir,{recursive:true});
      fs.writeFileSync(path.join(dir,"inquiry-notice100.json"),JSON.stringify({ticket,notice,feed,otherFeed,readFeed,completedFeed,beforeNotice,afterRead,afterComplete}));
    }
    assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
  }finally{for(const context of contexts)await context.close().catch(()=>{});await fixture.close()}
};
