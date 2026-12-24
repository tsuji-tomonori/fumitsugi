// Short independent real-browser reproduction of two editable tabs and the conflict recovery link.
const assert=require("node:assert/strict");
const {chromium}=require("playwright");
const {join}=require("node:path");
const recover=require("./native_conflict_tab187.cjs");
(async()=>{
  const origin="http://127.0.0.1:"+process.env.FUMITSUGI_TEST_PORT+"/";
  const browser=await chromium.launch({headless:true});
  const capture=async(page,name)=>{if(process.env.FUMITSUGI_LOCAL_EVIDENCE_DIR)await page.screenshot({path:join(process.env.FUMITSUGI_LOCAL_EVIDENCE_DIR,name+".png"),animations:"disabled"})};
  const context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:1000}}),external=[],errors=[];
  try{
    await context.route("**/*",r=>{if(new URL(r.request().url()).origin===new URL(origin).origin)return r.continue();external.push(r.request().url());return r.abort()});
    const headers={Authorization:"Bearer browser-fixture"};
    async function api(path,method="GET",data,status=200){const response=await context.request.fetch(origin+"api/"+path,{method,data,headers});assert.equal(response.status(),status,path+" "+await response.text());return response.json()}
    assert.equal((await api("me")).native_spreadsheets,true);
    const project=await api("groups","POST",{kind:"プロジェクト",name:"合成・二画面復元",leaders:["browser-user"]},201);
    const doc=await api("documents","POST",{project:project.id},201),resource="documents/"+doc.id;
    const id=doc.id+"/tab187",marker="<!--表計算:"+id+"-->";
    const book={format_version:1,document:doc.id,placements:[{section:1,table:id}],tables:[{id,name:"二画面表",sheets:[{id:"sheet",name:"明細",rows:[{id:"r1"}],columns:[{id:"c1"}],cells:[{row:"r1",column:"c1",input:{kind:"text",value:"公開原本"}}]}]}]};
    const original=await api(resource+"/revisions","POST",{expected:doc.sequence,title:"公開原本",sections:[{heading:"明細",text:marker}],spreadsheet:book},201);
    const base=await api(resource,"GET"),draftText="## 明細\n"+marker;
    const saved=await api(resource+"/personal-draft","PUT",{expected:original.sequence,generation:0,title:"本人の初期作業",text:draftText,spreadsheet:base.spreadsheet});
    assert.equal(saved.generation,1);
    async function editor(){const page=await context.newPage();page.on("pageerror",e=>errors.push(e.message));await page.addInitScript(()=>localStorage.setItem("access","browser-fixture"));await page.goto(origin+"#/workspace/"+doc.id);await page.getByRole("button",{name:"自分の作業を読み込む",exact:true}).waitFor({timeout:60000});await page.getByRole("button",{name:"自分の作業を読み込む",exact:true}).click();await page.waitForFunction(()=>document.querySelector("#title")?.value==="本人の初期作業");return page}
    const stale=await editor(),first=await editor();
    async function edit(page,label){await page.locator("#title").fill(label);await page.locator("#body").fill("## 明細\n"+label+"\n"+marker);await page.getByRole("button",{name:"整形編集",exact:true}).click();const cell=page.locator('#rich-body [data-inline-row="0"][data-inline-column="0"]');await cell.getByRole("button").click();await cell.locator("textarea").fill(label);await cell.getByRole("button",{name:"A1 セル入力を確定"}).click();const current=JSON.parse(await page.locator("#native-book").inputValue());assert.equal(current.tables[0].sheets[0].cells[0].input.value,label);return current}
    const oldLocal=await edit(stale,"未保存の後行入力"),newLocal=await edit(first,"先行して保存した入力");
    async function save(page,status){const pending=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");await page.getByRole("button",{name:"下書きを保存",exact:true}).click();assert.equal((await pending).status(),status)}
    await save(first,200);await save(stale,409);
    const latest=(await api(resource+"/personal-draft")).draft;
    assert.equal(latest.generation,2);assert.equal(latest.title,"先行して保存した入力");assert.equal(latest.spreadsheet.tables[0].sheets[0].cells[0].input.value,"先行して保存した入力");
    assert.equal(newLocal.tables[0].sheets[0].cells[0].input.value,"先行して保存した入力");
    assert.deepEqual(JSON.parse(await stale.locator("#native-book").inputValue()),oldLocal);
    const outcome=await recover(stale,context,latest,errors,capture);
    assert.deepEqual((await api(resource+"/personal-draft")).draft,latest);
    assert.deepEqual((await api(resource,"GET")).spreadsheet,base.spreadsheet);
    assert.deepEqual(external,[]);assert.deepEqual(errors,[]);
    console.log(JSON.stringify({case:outcome,first:200,stale:409,generation:2,localRetained:true,publishedUnchanged:true,browser:browser.version(),externalRequests:0,pageErrors:0}));
  }finally{await context.close();await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
