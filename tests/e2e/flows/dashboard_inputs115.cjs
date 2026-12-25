const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const path = require("node:path");
const {execFileSync} = require("node:child_process");

module.exports = async function dashboardInputs(browser,portal,capture=async()=>{}) {
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:900},acceptDownloads:true});
  try {
    const api=async(resource,method="GET",data,status=200)=>{
      const result=await context.request.fetch(new URL("api/"+resource,portal).href,{
        method,data,headers:{Authorization:"Bearer browser-fixture"},
      });
      assert.equal(result.status(),status,resource);
      return result.json();
    };
    const project=await api("groups","POST",{kind:"プロジェクト",name:"合成・期間と監査入力",leaders:["browser-user"]},201);
    const row=await api("documents","POST",{project:project.id,viewers:[project.id],steps:[]},201);
    const title="合成・期間検証用";
    const paths=["/api/usage","/api/documents/"+row.id+"/metrics","/api/documents/"+row.id+"/audit","/api/audit-records","/api/audit-export"];
    const rev=await api("documents/"+row.id+"/revisions","POST",{expected:row.sequence,title,sections:[{heading:"概要",text:"期間の確認"}]},201);
    if (!rev.published) await api("documents/"+row.id+"/votes","POST",{expected:rev.sequence,revision:rev.draft,accept:true},200);
    const python=process.env.FUMITSUGI_BROWSER_PYTHON||path.resolve(process.env.VIRTUAL_ENV||".venv","bin/python");
    const receipts=()=>JSON.parse(execFileSync(python,["-c",`
import json, os, sqlite3
from pathlib import Path
assert not os.getenv('DSQL_HOST')
with sqlite3.connect(Path(os.getenv('WIKI_DB','fumitsugi.db')).resolve(strict=True).as_uri()+'?mode=ro', uri=True) as db:
 print(json.dumps([json.loads(r[0]) for r in db.execute("SELECT payload FROM entries WHERE kind='audit-export' ORDER BY id")]))
`],{encoding:"utf8"}));
    const initialReceipts=receipts();
    const page=await context.newPage();
    await page.addInitScript(()=>localStorage.setItem("access","browser-fixture"));
    await page.goto(new URL("#/activity",portal).href);
    await page.getByRole("heading",{name:"閲覧状況",exact:true}).waitFor();
    const start=page.locator("#period-start"),end=page.locator("#period-end"),trace=page.locator("#audit-trace"),
      auditStart=page.locator("#audit-start"),auditEnd=page.locator("#audit-end"),doc=page.locator("#audit-document"),operation=page.locator("#audit-operation");
    const details=page.locator("#audit-filters");
    const button=name=>page.getByRole("button",{name,exact:true});
    const entry=page.locator(".entry").filter({has:page.getByText(title,{exact:true})});
    await require("./paged_entry141.cjs")(page,entry);
    const actions=[button("文書横断で集計"),entry.getByRole("button",{name:"集計",exact:true}),
      entry.getByRole("button",{name:"閲覧明細",exact:true}),button("監査記録を検索"),button("監査記録を出力")];
    const requests=[];let downloads=0;
    page.on("request",r=>{if(paths.includes(new URL(r.url()).pathname))requests.push(r);});
    page.on("download",()=>downloads++);
    const respond=async(index,status=200)=>{
      const [res]=await Promise.all([page.waitForResponse(r=>new URL(r.url()).pathname===paths[index]),actions[index].click()]);
      assert.equal(res.status(),status);
      return res;
    };
    async function validUsage(index,from,to) {
      await start.fill(from);await end.fill(to);
      const res=await respond(index);
      const params=new URL(res.url()).searchParams;
      assert.deepEqual([params.get("start"),params.get("end")],[from||null,to||null]);
      if(index===0)await page.getByRole("heading",{name:"文書別の利用状況",exact:true}).waitFor();
      if(index===1)await page.getByText("閲覧回数",{exact:true}).first().waitFor();
      if(index===2)await page.locator("table.audit").filter({has:page.getByText("日時（日本時間）",{exact:true})}).first().waitFor();
      assert.deepEqual([await start.inputValue(),await end.inputValue()],[from,to]);
      return res.json();
    }
    const open=async()=>{if(await details.getAttribute("open")===null)await details.locator("summary").click();};
    const retainAudit=async(inputs)=>assert.deepEqual(await Promise.all([auditStart,auditEnd,trace,doc,operation].map(x=>x.inputValue())),inputs);
    const auditQuery=(res,inputs)=>{const params=new URL(res.url()).searchParams;assert.deepEqual(["start","end","trace","document","operation"].map(k=>params.get(k)),inputs.map(x=>x||null));return params;};
    const search=async(inputs,status=200)=>{
      const res=await respond(3,status);const params=auditQuery(res,inputs);
      assert.equal(params.get("snapshot"),null,"新検索には古い検索票を混ぜない");
      if(status===200){const data=await res.json();await details.getByRole("heading",{name:"監査記録の検索結果",exact:true}).waitFor();
        await details.getByText(`${data.total}件・${data.page}/${data.pages}ページ`,{exact:true}).waitFor();return data;}
      return res.json();
    };
    const exportRows=async(inputs,expected)=>{
      const pending=page.waitForEvent("download");const res=await respond(4);const q=auditQuery(res,inputs);
      assert.equal(q.get("snapshot"),expected.snapshot);assert.equal(q.get("as_of"),expected.as_of);
      const result=await res.json(),file=await pending;
      assert.equal(file.suggestedFilename(),"audit.json");
      assert.deepEqual(JSON.parse(await fs.readFile(await file.path(),"utf8")),result);
      assert.equal(result.length,expected.total);assert.deepEqual(result.slice(0,expected.rows.length),expected.rows);
      await page.getByText(`監査記録を${result.length}件出力しました。`,{exact:true}).waitFor();
      return result;
    };
    await validUsage(0,"2000-01-01","2099-12-31");
    const prior=await page.locator('table[aria-labelledby="usage-title"]').innerText();
    await start.fill("2099-12-31");await end.fill("2000-01-01");
    const before=requests.length;
    for(const action of actions.slice(0,3)){
      await action.click();
      await page.locator("#validation-for-period-end").getByText("終了日は開始日以降にしてください。",{exact:true}).waitFor();
      assert.equal(await end.getAttribute("aria-invalid"),"true");assert.equal(await end.evaluate(e=>e===document.activeElement),true);
      assert.deepEqual([await start.inputValue(),await end.inputValue()],["2099-12-31","2000-01-01"]);
      assert.equal(await page.locator('table[aria-labelledby="usage-title"]').innerText(),prior);
      assert.equal(requests.length,before,"[dashboard-period-before-request]");
    }
    await capture(page,"115-dashboard-period-invalid",end);
    await open(); await auditStart.fill("2090-01-01");await auditEnd.fill("2010-01-01");
    for(const action of actions.slice(3)){
      await action.click();await page.locator("#validation-for-audit-end").getByText("終了日は開始日以降にしてください。",{exact:true}).waitFor();
      assert.equal(await auditEnd.getAttribute("aria-invalid"),"true");assert.equal(await auditEnd.evaluate(e=>e===document.activeElement),true);
      assert.equal(requests.length,before,"[dashboard-audit-period-before-request]");
    }
    await auditStart.fill("2010-01-01");await auditEnd.fill("2090-01-01");await trace.fill("UUIDの形式ではない値");await doc.fill(row.id);await operation.fill("閲覧");
    for(const action of actions.slice(3)){
      await action.click();await page.locator("#validation-for-audit-trace").getByText("要求IDはUUID形式で入力してください。",{exact:true}).waitFor();
      assert.equal(await trace.getAttribute("aria-invalid"),"true");assert.equal(await trace.evaluate(e=>e===document.activeElement),true);
      await retainAudit(["2010-01-01","2090-01-01","UUIDの形式ではない値",row.id,"閲覧"]);
      assert.equal(requests.length,before,"[dashboard-trace-before-request]");
    }
    assert.deepEqual(receipts(),initialReceipts);assert.equal(downloads,0);
    await capture(page,"115-dashboard-trace-invalid",trace);
    await validUsage(0,"2000-01-01","2099-12-31");await validUsage(1,"2000-01-01","2099-12-31");
    const audit=await validUsage(2,"2000-01-01","2099-12-31");
    assert.ok(Array.isArray(audit)&&audit.length>0);const event=audit.find(e=>e.trace);assert.ok(event,"実監査ID");
    await open();await trace.fill(event.trace);await doc.fill(row.id);await operation.fill(event.kind);
    const inputs=["2010-01-01","2090-01-01",event.trace,row.id,event.kind];await retainAudit(inputs);
    // 利用期間が不正なままでも監査条件とは独立して検証・検索できる。
    await start.fill("2098-01-01");await end.fill("2001-01-01");
    const staleCount=requests.length;await actions[4].click();await page.getByRole("alert").filter({hasText:"監査記録を検索し直してください。"}).waitFor();
    assert.equal(requests.length,staleCount,"[dashboard-audit-snapshot-before-request]");await retainAudit(inputs);
    // 検索503：古い結果なし・両期間と条件保持・再検索可能。
    await page.route("**/api/audit-records?*",route=>route.fulfill({status:503,json:{detail:"監査検索の一時的な障害です。"}}),{times:1});
    await search(inputs,503);await page.getByRole("alert").filter({hasText:"監査検索の一時的な障害です。"}).waitFor();
    assert.equal(await details.getByRole("heading",{name:"監査記録の検索結果"}).count(),0);await retainAudit(inputs);
    assert.deepEqual([await start.inputValue(),await end.inputValue()],["2098-01-01","2001-01-01"]);assert.deepEqual(receipts(),initialReceipts);
    const first=await search(inputs);assert.ok(first.total>0);assert.ok(first.rows.every(e=>e.trace===event.trace&&e.document===row.id&&e.kind===event.kind));
    await doc.fill("unknown-document");const changed=requests.length;await actions[4].click();await page.getByRole("alert").filter({hasText:"監査記録を検索し直してください。"}).waitFor();
    assert.equal(requests.length,changed,"[dashboard-audit-snapshot-before-request]");assert.equal(await doc.inputValue(),"unknown-document");assert.equal(downloads,0);
    await doc.fill(row.id);const second=await search(inputs);
    await page.route("**/api/audit-export?*",route=>route.fulfill({status:503,json:{detail:"監査出力の一時的な障害です。"}}),{times:1});
    const failed=await respond(4,503);const params=auditQuery(failed,inputs);assert.equal(params.get("snapshot"),second.snapshot);
    await page.getByRole("alert").filter({hasText:"監査出力の一時的な障害です。"}).waitFor();await retainAudit(inputs);
    assert.equal(await details.getByRole("heading",{name:"監査記録の検索結果"}).count(),0);assert.equal(downloads,0);assert.deepEqual(receipts(),initialReceipts);
    assert.deepEqual([await start.inputValue(),await end.inputValue()],["2098-01-01","2001-01-01"]);
    const third=await search(inputs);const exported=await exportRows(inputs,third);assert.ok(exported.length>0);
    assert.equal(requests.length,before+9,"[dashboard-corrected-requests]");
    let saved=receipts().filter(r=>!initialReceipts.some(old=>old.id===r.id));
    assert.equal(saved.length,1);assert.deepEqual([saved[0].actor,saved[0].count,saved[0].snapshot,saved[0].as_of],["browser-user",exported.length,third.snapshot,third.as_of]);
    // 空欄は独立に省略。利用集計の片側・両側と監査の任意条件を実行。
    await validUsage(0,"2000-01-01","");await validUsage(1,"","2099-12-31");await validUsage(2,"","");
    await open();for(const item of [auditStart,auditEnd,trace,doc,operation])await item.fill("");
    const empty=["","","","",""];const full=await search(empty);await exportRows(empty,full);
    assert.equal(requests.length,before+14,"[dashboard-filters-optional]");
    saved=receipts().filter(r=>!initialReceipts.some(old=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);
  } finally {await context.close();}
};
