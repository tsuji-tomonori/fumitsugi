"use strict";
const {createHash}=require("node:crypto");
const clone=require("./safe_clone.cjs");
const {chromium}=require("playwright");
const assert=require("node:assert/strict");
const {readFileSync,writeFileSync}=require("node:fs");
const path=require("node:path");
const {plan,origin,tickets}=JSON.parse(readFileSync(0,"utf8"));
const root=process.argv[2];
const subjects={editor:"writer",review:"reviewer",reader:"reader"};
const viewport={width:1280,height:760};
const oldTitle="会議室の使い方", newTitle="会議室の使い方 改訂";
const original="利用後は机を元の配置に戻します。", corrected="利用後は机を戻し、照明を消します。";
const exact={exact:true};
const btn=(p,name)=>p.getByRole("button",{name,...exact});
const token=role=>role+"-fixture";
const actors={}, events=[];
let external=0, errors=0;
async function actor(browser,role) {
  const c=await browser.newContext({viewport,locale:"ja-JP",deviceScaleFactor:1,serviceWorkers:"block",
    extraHTTPHeaders:{"X-Capture":tickets[role]}});
  await c.route("**/*",route=>{
    const u=new URL(route.request().url());
    if(u.origin===origin && !u.username && !u.password)return route.continue();
    external++;return route.abort();
  });
  await c.routeWebSocket("**/*",socket=>{external++;socket.close()});
  await c.addInitScript(({origin,token})=>{
    if(location.origin===origin)localStorage.setItem("access",token);
  },{origin,token:token(role)});
  const p=await c.newPage();actors[role]=p;
  p.setDefaultTimeout(60000);
  p.on("pageerror",()=>errors++);
  return p;
}
async function api(role,resource,method="GET",data,status=200){
  const r=await actors[role].request.fetch(origin+"/api/"+resource,{method,data,maxRedirects:0,
    headers:{Authorization:"Bearer "+token(role),"X-Capture":tickets[role]}});
  assert.equal(r.status(),status);
  return r.json();
}
async function show(role,hash){
  const p=actors[role];await p.goto(origin+"/"+hash);
  assert.equal((await api(role,"me")).subject,subjects[role]);
  return p;
}
let capture,docKey;
const fingerprint=id=>createHash("sha256").update(plan.session+":"+id).digest("hex");
const values={
  [oldTitle]:"利用案内", [newTitle]:"利用案内・改訂", [original]:"手順の本文", [corrected]:"改訂した手順の本文",
  ["文書名："+oldTitle]:"文書名：利用案内", ["文書名："+newTitle]:"文書名：利用案内・改訂",
  ["## 片付け\n"+original]:"手順の本文",["## 片付け\n"+corrected]:"改訂した手順の本文",
  "消灯の手順を追加":"変更点を記載", "消灯する場所も記載してください。":"修正箇所を記載"
};
async function stage(role,hash,focus,next,act){
  const p=actors[role],i=events.length;

  assert.equal((await api(role,"me")).subject,subjects[role]);
  await focus.scrollIntoViewIfNeeded();
  await focus.evaluate(el=>{
    const r=el.getBoundingClientRect();
    if(r.bottom>innerHeight-12||r.top<12)el.scrollIntoView({block:"center",behavior:"instant"});
    if(!el.contains(document.elementFromPoint(r.left+r.width/2,el.getBoundingClientRect().top+r.height/2)))throw Error("capture-hit");
  });
  const before=await capture.frame(p,role,hash,focus,i,false);
  const time=Number(process.hrtime.bigint()/1000n);
  const result=await act();
  await next.waitFor();
  const afterHash=i<2?hash:i===5?"#document/"+docKey:"#/workspace";
  const after=await capture.frame(p,role,afterHash,focus,i,true);
  const doc=result?.id?result:null;
  events.push({role,before,after,time,step:i,kind:i?"click":"fill",document:fingerprint(docKey),
    published:doc?.published?fingerprint(doc.published):null,request:doc?.draft?fingerprint(doc.draft):null,
    sequence:doc?.sequence??null,session:plan.session,source:plan.source,checked:true});
  return result;
}
async function defenses(p,hash){
  const tests=[], options={expected:origin+"/"+hash,actor:"editor",labels:clone.allowed,values};
  const refused=async(name,why,params=options)=>{
    await assert.rejects(p.evaluate(clone.project,params),new RegExp("capture-"+why));
    tests.push(name);
  };
  const probe=await p.context().newPage();
  await probe.goto("https://forbidden.invalid/").then(()=>assert.fail("route"),()=>assert.equal(external,1));
  await probe.close();
  external=0;
  tests.push("external");
  await refused("production","identity",{...options,expected:"https://production.invalid/"+hash});
  const denied=await p.request.get(origin+"/api/me",{headers:{"X-Capture":"invalid",Authorization:"Bearer editor-fixture"}});
  assert.equal(denied.status(),403);
  await p.evaluate(()=>localStorage.setItem("access","reader-fixture"));
  await refused("session","identity");
  await p.evaluate(()=>localStorage.setItem("access","editor-fixture"));
  const mismatch=await p.request.get(origin+"/api/me",{headers:{"X-Capture":tickets.editor,Authorization:"Bearer reader-fixture"}});
  assert.equal(mismatch.status(),403);
  await refused("role","identity",{...options,actor:"review"});
  for(const [name,tag,attr,data,reason] of [
    ["unknown","p","textContent","未登録画面","screen"],["secret","p","textContent","Bearer canary-never-record","secret"],
    ["qr","canvas","id","qr","element"],["mfa","input","id","mfa","attribute"],
    ["link","a","href","https://outside.invalid/","attribute"],["value","input","value","未登録の入力","input"]
  ]){
    const handle=await p.evaluateHandle(({tag,attr,data})=>{
      const test=document.createElement(tag);test[attr]=data;
      document.getElementById("app").append(test);return test;
    },{tag,attr,data});
    try{await refused(name,reason)}finally{await handle.evaluate(el=>el.remove());await handle.dispose()}
  }
  const sample=p.locator("#office-sample-sheet");
  await sample.evaluate(el=>{el.value="2"});
  try{await refused("office-input","input")}finally{await sample.evaluate(el=>{el.value="1"})}
  const panel=p.locator("#office-panel");
  await panel.evaluate(el=>{el.dataset.pending="true"});
  try{await refused("office-pending","panel")}finally{await panel.evaluate(el=>{el.dataset.pending="false"})}
  return tests;
}

async function journey(browser){
  capture=await clone.recorder(browser,root,plan,origin,values);
  const p=await actor(browser,"editor");
  const project=await api("editor","groups","POST",{kind:"プロジェクト",name:"総務室",leaders:["writer","reviewer"],members:["reader"]},201);
  const doc=await api("editor","documents","POST",{project:project.id},201);
  docKey=doc.id;
  const resource="documents/"+doc.id, edit="#/workspace/"+doc.id, list="#/workspace";
  const title=p.locator("#title");
  const body=p.locator("#body");
  await show("editor",edit);
  await body.fill("## 片付け\n"+original);
  const checks=await defenses(p,edit);
  await stage("editor",edit,title,btn(p,"公開へ"),()=>title.fill(oldTitle));
  await stage("editor",edit,btn(p,"公開へ"),btn(p,"即時公開する"),()=>btn(p,"公開へ").click());
  async function send(p,button,endpoint,id,accept,status){
    const reply=p.waitForResponse(r=>r.url()===origin+"/api/"+resource+endpoint&&r.request().method()==="POST");
    await btn(p,button).click();
    const r=await reply;assert.equal(r.status(),status);
    const sent=r.request().postDataJSON();assert.equal(sent.expected,id.sequence);
    if(endpoint==="/votes"){
      assert.equal(sent.revision,id.draft);assert.equal(sent.accept,accept);
    }else{
      assert.equal(sent.title,id.published?newTitle:oldTitle);
      assert.deepEqual(sent.sections,[{heading:"片付け",text:id.published?corrected:original}]);
    }
    const out=await r.json();assert.equal(out.id,doc.id);
    assert.equal(out.sequence,id.sequence+1);await p.waitForURL(origin+"/"+list);
    return out;
  }
  const first=await stage("editor",edit,btn(p,"即時公開する"),p.getByText("公開しました。",exact),
    ()=>send(p,"即時公開する","/revisions",doc,null,201));
  assert.ok(first.published);assert.equal(first.draft,null);
  const update=await api("editor",resource+"/settings","PUT",{expected:first.sequence,project:project.id,steps:["project_leader"]});
  await show("editor",edit);
  await p.waitForFunction(t=>document.querySelector("#title")?.value===t,oldTitle);
  await title.fill(newTitle);
  await body.fill("## 片付け\n"+corrected);
  await p.locator("#revision-reason").fill("消灯の手順を追加");
  await btn(p,"公開申請へ").click();
  const request=await stage("editor",edit,btn(p,"申請する"),p.getByText("公開申請しました。",exact),
    ()=>send(p,"申請する","/revisions",update,null,201));
  assert.equal(request.published,first.published);assert.ok(request.draft&&request.draft!==first.published);
  const pending=edit+"?revision="+request.draft;
  await show("editor",pending);
  await btn(p,"公開申請を取り下げる").waitFor();assert.equal(await btn(p,"この版を承認").count(),0);
  const q=await actor(browser,"review");
  await show("review",pending);
  await q.getByRole("region",{name:"申請版の内容"}).getByText(corrected,exact).filter({visible:true}).first().waitFor();
  const action=plan.accept?"この版を承認":"差し戻す";
  if(!plan.accept)await q.getByRole("textbox",{name:"差戻し理由",...exact}).fill("消灯する場所も記載してください。");
  const result=await stage("review",pending,btn(q,action),q.getByText(newTitle,exact).first(),
    ()=>send(q,action,"/votes",request,plan.accept,200));
  assert.equal(result.draft,null);assert.equal(result.published,plan.accept?request.draft:first.published);
  const reader=await actor(browser,"reader");
  await show("reader","#/documents");
  const open=reader.getByRole("link",{name:plan.accept?newTitle:oldTitle,...exact});
  await stage("reader","#/documents",open,reader.getByText(plan.accept?corrected:original,exact).filter({visible:true}).first(),async()=>{
    const got=reader.waitForResponse(r=>new URL(r.url()).pathname==="/api/"+resource&&r.request().method()==="GET");
    await open.click();const r=await got;assert.equal(r.status(),200);
    const v=await r.json();assert.equal(v.id,result.published);assert.equal(v.document,doc.id);
    assert.equal(v.title,plan.accept?newTitle:oldTitle);
    await reader.waitForURL(origin+"/#document/"+doc.id);
    return {id:v.document,published:v.id,sequence:v.number};
  });
  await capture.finish();
  checks.push("offline");
  writeFileSync(path.join(root,"checks.json"),JSON.stringify(checks),{flag:"wx",mode:0o600});
  assert.equal(external,0);assert.equal(errors,0);
  writeFileSync(path.join(root,"steps.json"),JSON.stringify(events),{flag:"wx",mode:0o600});
}
(async()=>{
  assert.match(origin,/^http:\/\/127\.0\.0\.1:[1-9]\d{3,4}$/);
  const browser=await chromium.launch({args:["--disable-background-networking","--disable-quic"]});
  try{await journey(browser)}finally{await browser.close()}
})().catch(()=>{process.exitCode=1});
