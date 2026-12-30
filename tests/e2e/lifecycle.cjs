const assert = require("node:assert/strict");
const fs = require("node:fs");
const {openSession} = require("./authenticated.cjs");

let stage = "配備版確認";
let responseStatus = "";
const stages=["配備版確認","本人確認","閲覧グループ作成","執筆グループ作成","文書作成","Officeの取込前検査","下書き作成","公開承認","閲覧申請","閲覧承認","閲覧画面の再読込","文書一覧への移動","文書リンクの選択","文書表示","閲覧権限の失効","失効後の表示","三人のログイン","入口確認","別タブの本人確認","別タブへのログアウト反映"];
const times = {};
let since = Date.now();
const directory = process.env.DIAGNOSTICS;
function writeResult(status) {
  if(!directory) return;
  try {
    times[stage]={status,ms:Math.max(0,Date.now()-since),http:times[stage]?.http||[]};
    const events=stages.map(key=>({stage:key,...(times[key]||{status:"未到達"})}));
    fs.writeFileSync(directory+"/browser.json",JSON.stringify({run:process.env.GITHUB_RUN_ID,sha:process.env.GITHUB_SHA,attempt:process.env.GITHUB_RUN_ATTEMPT,events}));
  } catch { console.error("検証工程の保存に失敗しました。"); }
}
function advance(next) {
  writeResult("成功");
  since=Date.now(); stage=next; writeResult("実行中");
}

async function api(page, path, status, method = "GET", body) {
  const result = await page.evaluate(async ({path, method, body, expected}) => {
    const response = await fetch("/api/" + path, {method,
      headers:{"Authorization":"Bearer " + localStorage.getItem("access"),"Content-Type":"application/json"},
      body: body ? JSON.stringify(body) : undefined});
    if (response.status !== expected) return {status:response.status};
    try { return {status:response.status, body:await response.json()}; }
    catch { return {status:response.status, invalidJson:true}; }
  }, {path, method, body, expected:status});
  if (directory && times[stage] && Number.isInteger(result.status)) {
    times[stage].http.push({expected:status,observed:result.status});
  }
  if (result.status !== status) {
    responseStatus = ` HTTP 期待値 ${status} 実測値 ${result.status}`;
    throw new Error("文書操作のHTTP応答が一致しません。");
  }
  if (result.invalidJson) {
    responseStatus = ` HTTP ${result.status} 応答がJSON形式ではありません。`;
    throw new Error("文書操作の応答がJSON形式ではありません。");
  }
  return result.body;
}

async function inspectOffice(owner, path) {
  const python=process.env.FUMITSUGI_BROWSER_PYTHON||require("node:path").resolve(process.env.VIRTUAL_ENV||".venv","bin/python");
  const source=[
    "import base64, json",
    "from packages.model.src.office_create import document, workbook",
    'books = {"xlsx": workbook({"旅費": [["数量","金額"],[3,1500]]}), "docx": document([(1,"出張規程"),(0,"3営業日前")])}',
    'print(json.dumps({k:base64.b64encode(v).decode("ascii") for k,v in books.items()}))',
  ].join("\n");
  const files=JSON.parse(require("node:child_process").execFileSync(python,["-c",source],{encoding:"utf8"}));
  for(const [format,application] of [["xlsx","Excel"],["docx","Word"]]) {
    const data=files[format];
    const result=await api(owner,path,200,"POST",{action:"inspect",source:{name:"検体."+format,data}});
    assert.equal(result.action,"inspect");
    assert.equal(result.generation,0);
    assert.equal(result.report.format,format);
    assert.equal(result.report.application,application);
    assert.equal(result.report.original,true);
    assert.equal(result.report.locked,false);
    assert.equal(result.report.fingerprint,require("node:crypto").createHash("sha256").update(data,"base64").digest("hex"));
  }
  const state=await api(owner,path,200,"POST",{action:"open"});
  assert.equal(state.generation,0);
}


function travelRevision(document, name, quantity=3) {
  const table=document+"/travel",chart=document+"/departments";
  const data=[["部署","月","数量","単価","金額"],["営業","4月",2,1000,2000],["開発","4月",1,3000,3000],["営業","5月",quantity,500,quantity*500]];
  const cells=data.flatMap((line,i)=>line.map((value,j)=>{
    const row="r"+(i+1),column="c"+(j+1);
    if(i&&j===4)return {row,column,input:{kind:"blank",value:null},formula:"=C"+(i+1)+"*D"+(i+1),result:{kind:"number",value}};
    return {row,column,input:{kind:typeof value==="number"?"number":"text",value}};
  }));
  const sheet={id:"travel",name:"旅費",calculation_version:1,cells,
    rows:Array.from({length:8},(_,i)=>({id:"r"+(i+1)})),columns:data[0].map((_,i)=>({id:"c"+(i+1)})),
    pivot_views:[{id:"total",source:{first_row:"r1",last_row:"r4",first_column:"c1",last_column:"c5"},
      destination:{row:"r5",column:"c1"},scope:"all",row_depth:1,column_depth:0,
      rows:[{column:"c1"}],columns:[],values:[{column:"c5",aggregate:"sum"}]}]};
  return {sections:[{heading:"検証",text:name+"\n<!--表計算:"+table+"-->\n<!--グラフ:"+chart+"-->"}],
    spreadsheet:{format_version:1,document,tables:[{id:table,name:"旅費",sheets:[sheet]}],placements:[{section:1,table}],
      chart_views:[{id:chart,table,sheet:sheet.id,pivot:"total",kind:"bar",category:"p:label",title:"部署別旅費",alt:"旅費の合計",unit:"円",
        series:[{field:"p:総計 / 合計 E 金額",name:"金額",color:"#2458b8",stroke:"solid",marker:"circle"}]}],
      chart_placements:[{section:1,chart}]}};
}

async function checkTravel(viewer, path, revision, updated=false) {
  const saved=await api(viewer,path,200);
  const exact=await api(viewer,path+"?revision="+revision,200);
  assert.equal(exact.id,revision);
  assert.deepEqual(exact.spreadsheet,saved.spreadsheet);
  assert.equal(saved.id,revision);
  const sheet=saved.spreadsheet.tables[0].sheets[0];
  const amounts=sheet.cells.filter(c=>c.formula).map(c=>[c.formula,c.result.value]);
  assert.deepEqual(amounts,[["=C2*D2",2000],["=C3*D3",3000],["=C4*D4",updated?2000:1500]]);
  const table=viewer.locator(".reader-section .native-table");
  const cell=(row,column)=>table.locator('[data-native-row="'+row+'"][data-native-column="'+column+'"]');
  for(const [i,total] of [2000,3000,updated?2000:1500].entries()) assert.equal(await cell(i+1,4).innerText(),String(total));
  assert.equal(await cell(7,1).innerText(),updated?"7000":"6500");
  const bars=await viewer.locator(".reader-section [data-chart-mark]").evaluateAll(els=>els.map(el=>el.getAttribute("aria-label")));
  assert.deepEqual(bars.sort(),[updated?"金額 / 営業: 4000 円":"金額 / 営業: 3500 円","金額 / 開発: 3000 円"]);
  return saved.spreadsheet;
}

async function reviseTravel(owner,approver,viewer,path,name,initial) {
  const first=initial.published;
  const saved=await checkTravel(viewer,path,first);
  const body={title:name,expected:initial.sequence};
  await api(owner,path+"/revisions",409,"POST",{...body,sections:[{heading:"検証",text:name}]});
  const next=await api(owner,path+"/revisions",201,"POST",{...body,...travelRevision(initial.id,name,4)});
  assert.notEqual(first,next.draft);
  const pending=await api(viewer,path,200);
  assert.equal(pending.id,first);
  assert.deepEqual(pending.spreadsheet,saved);
  const current=await api(approver,path+"/votes",200,"POST",{revision:next.draft,accept:true,expected:next.sequence});
  assert.equal(current.published,next.draft);
  await viewer.reload();
  await viewer.getByRole("heading",{name,exact:true,level:1}).waitFor();
  await checkTravel(viewer,path,current.published,true);
  const old=await api(owner,path+"/versions/"+first,200);
  assert.equal(old.id,first);
  assert.deepEqual(old.spreadsheet,saved);
  return current.published;
}

async function openListedDocument(article, name, id) {
  await article.getByRole("navigation",{name:"文書の表示範囲"}).waitFor();
  const link=article.getByRole("link",{name,exact:true}).and(article.locator('a[href="#document/'+id+'"]'));
  const pager=article.getByRole("navigation",{name:"ページ送り"});
  const next=pager.getByRole("link",{name:"次へ",exact:true});
  const count=article.locator("p.count").filter({hasText:/^\d+件/});
  await count.waitFor();
  while(!await link.count() && await next.count()){
    const current=await count.innerText();
    await next.click();
    await count.filter({hasNotText:current}).waitFor();
  }
  assert.equal(await link.count(),1,"承認した文書が一覧に見つかりません。");
  await link.click();
}

async function lifecycle(owner, approver, viewer, name, localProbe, checkpoint, guideCapture, native=false) {
  advance("本人確認");
  const actors = await Promise.all([owner,approver,viewer].map(p => api(p,"me",200)));
  for (const actor of actors) assert.equal(actor.native_spreadsheets,native?true:undefined);
  const [author, lead, reader] = actors.map(a => a.subject);
  assert.equal(new Set([author,lead,reader]).size,3);
  const create = (path,body) => api(owner,path,201,"POST",body);
  advance("閲覧グループ作成");
  const audience = await create("groups", {kind:"プロジェクト",name:name+"-閲覧",leaders:[author],members:[lead,reader]});
  advance("執筆グループ作成");
  const project = await create("groups", {kind:"プロジェクト",name:name+"-執筆",leaders:[author,lead],viewers:[audience.id]});
  advance("文書作成");
  const doc = await create("documents", {project:project.id,steps:["project_leader"],
    access_steps:["project_leader"],viewers:[audience.id]});
  const path = "documents/" + doc.id;
  advance("Officeの取込前検査");
  await inspectOffice(owner,path+"/office");
  advance("下書き作成");
  const draft = await create(path+"/revisions", {title:name, expected:doc.sequence,
    sections:[{heading:"検証",text:name}],...(native?travelRevision(doc.id,name):localProbe?.revisionData)});
  await api(viewer,path,404);
  if (localProbe) await localProbe.ungrounded(api,viewer,doc.id);
  advance("公開承認");
  const published = localProbe ? await localProbe.approvePublication(approver,doc.id,draft.draft)
    : await api(approver,path+"/votes",200,"POST",{revision:draft.draft,accept:true,expected:draft.sequence});
  assert.equal(published.published,draft.draft);
  await checkpoint?.("publication", approver);
  advance("閲覧申請");
  const request = localProbe ? await localProbe.requestReading(viewer,doc.id,name)
    : await api(viewer,path+"/access-requests",201,"POST");
  const access = "access-requests/" + request.id;
  await api(viewer,path,404);
  if (localProbe) await localProbe.ungrounded(api,viewer,doc.id);
  await checkpoint?.("request", viewer);
  advance("閲覧承認");
  const allowed = localProbe ? await localProbe.approveReading(approver,request.id)
    : await api(approver,access+"/votes",200,"POST",{expected:request.generation,accept:true});
  await checkpoint?.("approval", approver);
  advance("閲覧画面の再読込");
  await viewer.reload();
  const article = viewer.locator("article");
  const guide = localProbe ? viewer.locator("#purpose") : viewer.getByRole("navigation",{name:"目的内メニュー"});
  advance("文書一覧への移動");
  await guide.getByRole("link",{name:"文書",exact:true}).click();
  advance("文書リンクの選択");
  await openListedDocument(article,name,doc.id);
  advance("文書表示");
  await article.getByRole("heading",{name,exact:true,level:1}).waitFor();
  assert.equal((await api(viewer,path,200)).document,doc.id);
  await api(viewer,path+"/office",403,"POST",{action:"open"});
  const latest=native && await reviseTravel(owner,approver,viewer,path,name,published);
  const observeRevocation = localProbe && await localProbe.observeReader({
    api, owner, viewer, title:name, document:doc.id, revision:published.published, guideCapture,
  });
  advance("閲覧権限の失効");
  const revoked = localProbe ? await localProbe.revokeReading(owner,request.id)
    : await api(owner,access+"/revocation",200,"POST",{expected:allowed.generation});
  if (observeRevocation) {
    assert.equal(revoked.status,"取消済み");
    await observeRevocation();
  }
  await api(viewer,path,404);
  await api(viewer,path+"/office",404,"POST",{action:"distribution",revision:latest||published.published});
  if(native){
    assert.equal(revoked.status,"取消済み");
    for(const id of [published.published,latest])await api(viewer,path+"?revision="+id,404);
  }
  await checkpoint?.("revocation-owner", owner);
  await checkpoint?.("revocation-viewer", viewer);
  await viewer.reload();
  advance("失効後の表示");
  await viewer.locator(".workspace").waitFor();
  await article.getByRole("heading",{name,exact:true,level:1}).waitFor({state:"hidden"});
  await checkpoint?.("returned", viewer);
  const proof=native ? require("node:crypto").createHash("sha256")
    .update([name,author,lead,reader,doc.id,published.published,latest,request.id].join("/")).digest("hex") : null;
  return {approved:allowed.status, revoked:revoked.status, proof};
}
async function main(config) {
  const { chromium } = require("playwright");
  const browser = await chromium.launch();
  try {
    const portal = new URL(config.portal);
    assert.equal(portal.protocol,"https:");
    assert.match(portal.hostname,/^[a-z0-9-]+\.cloudfront\.net$/);
    const marker = await browser.newPage();
    const deployed = await (await marker.request.get(new URL("release.json?sha="+config.sha,config.portal).href)).json();
    assert.equal(deployed.sha,config.sha);
    advance("三人のログイン");
    const [owner,approver,viewer] = await Promise.all(config.accounts.map(a => openSession(browser,config.portal,a)));
    for(const page of [owner,approver,viewer]) assert.equal(new URL(page.url()).origin,portal.origin);
    advance("入口確認");
    const origin = new URL(config.origin);
    assert.equal(origin.protocol,"https:");
    assert.match(origin.hostname,/^[a-z0-9]+\.execute-api\.[a-z0-9-]+\.amazonaws\.com$/);
    const endpoint = new URL("/api/me",origin);
    const token = await viewer.evaluate(()=>localStorage.getItem("access"));
    const direct = await marker.request.get(endpoint.href,{headers:{Authorization:"Bearer "+token},maxRedirects:0});
    assert.equal(direct.status(),403);
    assert.equal(typeof config.native,"boolean");
    const result=await lifecycle(owner,approver,viewer,config.marker,null,null,null,config.native);
    advance("別タブの本人確認");
    const tab = await viewer.context().newPage();
    await tab.goto(config.portal);
    await tab.locator(".workspace").waitFor();
    assert.equal((await api(tab,"me",200)).subject,(await api(viewer,"me",200)).subject);
    advance("別タブへのログアウト反映");
    await viewer.getByRole("button",{name:"ログアウト"}).click();
    await tab.getByRole("heading",{name:"文継にログイン"}).waitFor();
    assert.ok((await api(approver,"me",200)).subject);
    const checks=["入口","公開承認","閲覧承認","実ナビ","失効","別タブ"];
    if(config.native)checks.push("表計算の公開値・集計・棒グラフ・版指定の失効");
    process.stdout.write(JSON.stringify({sha:config.sha, checks,...(config.native?{native_revisions:result.proof}:{})}));
  } finally { await browser.close(); }
}
async function localLifecycle(browser, origin, {name="FT-ローカル検証",prepare,checkpoint,guideCapture,native=false} = {}) {
  assert.match(origin,/^http:\/\/127\.0\.0\.1:[0-9]+$/);
  const contexts = [];
  try {
    const users = await Promise.all(["editor-fixture","review-fixture","reader-fixture"].map(async token => {
      const context = await browser.newContext();
      contexts.push(context);
      const page = await context.newPage();
      await prepare?.(context,page);
      await page.addInitScript(t => localStorage.setItem("access",t),token);
      await page.goto(origin+"/");
      await page.locator(".workspace").waitFor();
      return page;
    }));
    return await lifecycle(...users,name,native?null:require("./flows/revocation145.cjs"),checkpoint,guideCapture,native);
  } finally { await Promise.all(contexts.map(context=>context.close())); }
}

async function local() {
  const { chromium } = require("playwright");
  const browser = await chromium.launch();
  try {
    const {captureOn,complete}=require("./guide_capture.cjs").createCapture("lifecycle");
    await localLifecycle(browser,"http://127.0.0.1:" + (process.env.FUMITSUGI_TEST_PORT || "8042"),{guideCapture:captureOn});
    complete();
    console.log("公開・閲覧承認・同一版のAI引用と添付・閲覧権限取消を実ポータルで確認");
  } finally { await browser.close(); }
}

if (require.main === module) {
  writeResult("実行中");
  const run = process.argv[2] === "--local" ? local() : main(JSON.parse(fs.readFileSync(0,"utf8")));
  run.then(()=>writeResult("成功")).catch(error => {
  writeResult("失敗");
  if (process.argv[2] === "--local") console.error(error);
  if (stage === "三人のログイン" && /^(初期表示|初回ログイン|初回パスワード変更|認証アプリ登録|既登録ログイン|登録済み確認コード)で失敗しました。$/.test(error?.message)) {
    stage += "・" + error.message.split("で失敗")[0];
  }
  console.error(`配備後の文書ライフサイクル検証に失敗しました。工程「${stage}」${responseStatus}`); process.exitCode=1;
  });
}
module.exports = {api, writeResult, localLifecycle};
