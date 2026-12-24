const assert = require("node:assert/strict");
const fs = require("node:fs/promises");

module.exports = async function dashboardInputs(browser,portal,capture=async()=>{}) {
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:900},acceptDownloads:true});
  try {
    const api=async(path,method="GET",data,status=200)=>{
      const result=await context.request.fetch(new URL("api/"+path,portal).href,{
        method,data,headers:{Authorization:"Bearer browser-fixture"},
      });
      assert.equal(result.status(),status,path);
      return result.json();
    };
    const project=await api("groups","POST",{kind:"プロジェクト",name:"合成・期間と監査入力",leaders:["browser-user"]},201);
    const row=await api("documents","POST",{project:project.id,viewers:[project.id],steps:[]},201);
    const title="合成・期間検証用";
    const paths=["/api/usage","/api/documents/"+row.id+"/metrics","/api/documents/"+row.id+"/audit","/api/audit-export"];
    const rev=await api("documents/"+row.id+"/revisions","POST",{expected:row.sequence,title,sections:[{heading:"概要",text:"期間の確認"}]},201);
    if (!rev.published) {
      await api("documents/"+row.id+"/votes","POST",{expected:rev.sequence,revision:rev.draft,accept:true},200);
    }
    const page=await context.newPage();
    await page.addInitScript(()=>localStorage.setItem("access","browser-fixture"));
    await page.goto(new URL("#/activity",portal).href);
    await page.getByRole("heading",{name:"閲覧状況",exact:true}).waitFor();
    const start=page.locator("#period-start"),end=page.locator("#period-end"),trace=page.locator("#audit-trace");
    const details=page.locator("#usage-filters details");
    const button=name=>page.getByRole("button",{name,exact:true});
    const entry=page.locator(".entry").filter({has:page.getByText(title,{exact:true})});
    const actions=[button("文書横断で集計"),entry.getByRole("button",{name:"集計",exact:true}),
      entry.getByRole("button",{name:"閲覧明細",exact:true}),button("監査記録を出力")];
    const requests=[];
    page.on("request",r=>{if(paths.includes(new URL(r.url()).pathname))requests.push(r);});
    async function valid(index,from,to,extras={}) {
      await start.fill(from);
      await end.fill(to);
      if(index===3 && await details.getAttribute("open")===null)await details.locator("summary").click();
      const download=index===3?page.waitForEvent("download"):null;
      const [res]=await Promise.all([
        page.waitForResponse(r=>new URL(r.url()).pathname===paths[index]),actions[index].click(),
      ]);
      assert.equal(res.status(),200);
      const params=new URL(res.url()).searchParams;
      assert.equal(params.get("start"),from||null);
      assert.equal(params.get("end"),to||null);
      for(const [key,value] of Object.entries(extras)) assert.equal(params.get(key),value);
      await actions[index<3?index:0].waitFor();
      // 完了後の再描画と入力の一致を確認する。
      if(index===0)await page.getByRole("heading",{name:"文書別の利用状況",exact:true}).waitFor();
      if(index===1)await page.getByText("閲覧回数",{exact:true}).first().waitFor();
      if(index===2)await page.locator("table.audit").waitFor();
      if(index===3)await page.getByText(/監査記録を\d+件出力しました。/).waitFor();
      const result=await res.json();
      if(download){
        const file=await download;
        assert.equal(file.suggestedFilename(),"audit.json");
        assert.deepEqual(JSON.parse(await fs.readFile(await file.path(),"utf8")),result);
      }
      return result;
    }
    await valid(0,"2000-01-01","2099-12-31");
    const prior=await page.locator('table[aria-labelledby="usage-title"]').innerText();
    await start.fill("2099-12-31");await end.fill("2000-01-01");
    await details.locator("summary").click();
    const before=requests.length;
    for(const action of actions){
      await action.click();
      await page.locator("#validation-for-period-end").getByText("終了日は開始日以降にしてください。",{exact:true}).waitFor();
      assert.equal(await end.getAttribute("aria-invalid"),"true");
      assert.equal(await end.evaluate(el=>el===document.activeElement),true);
      assert.equal(await start.inputValue(),"2099-12-31");
      assert.equal(await end.inputValue(),"2000-01-01");
      assert.equal(await page.locator('table[aria-labelledby="usage-title"]').innerText(),prior);
      assert.equal(requests.length,before,"[dashboard-period-before-request]");
    }
    await capture(page,"115-dashboard-period-invalid",end);
    await start.fill("2000-01-01");await end.fill("2099-12-31");
    await trace.fill("UUIDの形式ではない値");
    await page.locator("#audit-document").fill(row.id);
    await page.locator("#audit-operation").fill("閲覧");
    await actions[3].click();
    await page.locator("#validation-for-audit-trace").getByText("要求IDはUUID形式で入力してください。",{exact:true}).waitFor();
    assert.equal(await trace.getAttribute("aria-invalid"),"true");
    assert.equal(await trace.evaluate(el=>el===document.activeElement),true);
    assert.equal(await trace.inputValue(),"UUIDの形式ではない値");
    assert.equal(await page.locator("#audit-document").inputValue(),row.id);
    assert.equal(await page.locator("#audit-operation").inputValue(),"閲覧");
    assert.equal(requests.length,before,"[dashboard-trace-before-request]");
    await capture(page,"115-dashboard-trace-invalid",trace);
    await valid(0,"2000-01-01","2099-12-31");
    await valid(1,"2000-01-01","2099-12-31");
    const audit=await valid(2,"2000-01-01","2099-12-31");
    assert.ok(Array.isArray(audit)&&audit.length>0);
    const event=audit.find(e=>e.trace);
    assert.ok(event,"実際の監査IDを得る");
    if(await details.getAttribute("open")===null)await details.locator("summary").click();
    await trace.fill(event.trace);
    await page.locator("#audit-document").fill(row.id);
    await page.locator("#audit-operation").fill(event.kind);
    // 一時応答失敗後も入力を失わず、実際に再出力できる。
    await page.route("**/api/audit-export?*",route=>route.fulfill({
      status:503,json:{detail:"監査出力の一時的な障害です。"},
    }),{times:1});
    const failed=page.waitForResponse(r=>new URL(r.url()).pathname===paths[3]);
    await actions[3].click();
    assert.equal((await failed).status(),503);
    await page.getByRole("alert").filter({hasText:"監査出力の一時的な障害です。"}).waitFor();
    assert.equal(await trace.inputValue(),event.trace);
    assert.equal(await page.locator("#audit-document").inputValue(),row.id);
    assert.equal(await page.locator("#audit-operation").inputValue(),event.kind);
    assert.equal(await start.inputValue(),"2000-01-01");
    assert.equal(await end.inputValue(),"2099-12-31");
    const exported=await valid(3,"2000-01-01","2099-12-31",{trace:event.trace,document:row.id,operation:event.kind});
    assert.ok(exported.length>0);
    assert.ok(exported.every(e=>e.trace===event.trace&&e.document===row.id&&e.kind===event.kind));
    assert.equal(requests.length,before+5,"[dashboard-corrected-requests]");
    await valid(0,"2000-01-01","");
    await valid(1,"","2099-12-31");
    await valid(2,"","");
    if(await details.getAttribute("open")===null)await details.locator("summary").click();
    await trace.fill("");
    await page.locator("#audit-document").fill("");
    await page.locator("#audit-operation").fill("");
    await valid(3,"","",{trace:null,document:null,operation:null});
    assert.equal(requests.length,before+9,"[dashboard-filters-optional]");
  } finally {await context.close();}
};
