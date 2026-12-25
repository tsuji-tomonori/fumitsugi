const assert = require("node:assert/strict");
const {mkdir,readFile} = require("node:fs/promises");
const {join} = require("node:path");

module.exports = async function audit114(browser,portal,evidence,guideCapture) {
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const fixture=await browser.newContext();
  const auditor="reader-fixture-auditor", admin="browser-fixture", writer="editor-fixture", reader="reader-fixture";
  const screenshots=[];
  async function api(token,path,status,method="GET",data) {
    const reply=await fixture.request.fetch(new URL("api/"+path,portal).href,{
      method,data,headers:{Authorization:"Bearer "+token},
    });
    assert.equal(reply.status(),status,path+" "+await reply.text());
    return reply.json();
  }
  try {
    const groupInput={kind:"プロジェクト",name:"合成・監査一覧と出力",leaders:["writer"],members:["usage-auditor"]};
    const allowed=await api(admin,"groups",201,"POST",groupInput);
    const outside=await api(admin,"groups",201,"POST",{...groupInput,name:"合成・別組織",members:[]});
    async function document(group,title) {
      const doc=await api(writer,"documents",201,"POST",{project:group.id});
      const path="documents/"+doc.id;
      let revision=await api(writer,path+"/revisions",201,"POST",{
        title,expected:doc.sequence,sections:[{heading:"合成・本文",text:"合成・出力してはいけない本文"}],
      });
      if(!revision.published) revision=await api(admin,path+"/votes",200,"POST",{
        expected:revision.sequence,revision:revision.draft,accept:true,reason:"合成・公開確認",
      });
      assert.ok(revision.published);
      return {id:doc.id,revision:revision.published,path};
    }
    const a=await document(allowed,"合成・監査対象");
    const b=await document(outside,"合成・別組織本文");
    const approvalGroup=await api(admin,"groups",201,"POST",{...groupInput,name:"合成・判断記録",leaders:["writer","browser-user"],members:["usage-auditor","reviewer"]});
    const decisionDoc=await api(writer,"documents",201,"POST",{project:approvalGroup.id,steps:["person/browser-user","person/reviewer"]});
    const decisionPath="documents/"+decisionDoc.id;
    const submitted=await api(writer,decisionPath+"/revisions",201,"POST",{
      expected:decisionDoc.sequence,title:"判断記録の合成文書",sections:[{heading:"合成・本文",text:"合成・出力してはいけない本文"}],
    });
    const firstDecision=await api(admin,decisionPath+"/votes",200,"POST",{
      expected:submitted.sequence,revision:submitted.draft,accept:true,reason:"合成・監査へ出してはいけない理由本文",
    });
    assert.equal(firstDecision.published,null);
    const finalDecision=await api("review-fixture",decisionPath+"/votes",200,"POST",{
      expected:firstDecision.sequence,revision:submitted.draft,accept:true,
    });
    assert.equal(finalDecision.published,submitted.draft);

    for(let i=0;i<23;i++) await api(writer,a.path,200);
    await api(writer,b.path,200);
    const context=await browser.newContext({locale:"ja-JP",viewport:{width:390,height:844},acceptDownloads:true,extraHTTPHeaders:{"X-Test-Screen":"activity-history"}});
    try {
      await context.addInitScript(({token,origin})=>{
        if(window.top===window && location.origin===origin) localStorage.setItem("access",token);
      },{token:auditor,origin:new URL(portal).origin});
      const page=await context.newPage();
      await page.goto(new URL("#/activity-history?scope=organization",portal).href);
      const toggle=page.getByText("所属組織の監査を出力",{exact:true});
      const panel=toggle.locator("..");
      await toggle.press("Enter");
      const search=panel.getByRole("button",{name:"監査記録を検索",exact:true});
      const download=panel.getByRole("button",{name:"監査記録を出力",exact:true});
      const table=panel.getByRole("table",{name:"監査記録",exact:true});
      const result=panel.getByRole("heading",{name:"監査記録の検索結果",exact:true});
      const request=async (action,path,status,method="GET")=>{
        const received=page.waitForResponse(res=>new URL(res.url()).pathname==="/api/"+path && res.request().method()===method);
        await action.press("Enter");
        const reply=await received;
        assert.equal(reply.status(),status,await reply.text());
        return reply.json();
      };
      async function capture(id) {
        if (!evidence) return;
        assert.doesNotMatch(await page.locator("body").innerText(),/Bearer\s+\S+|(?:reader|editor|browser)-fixture|合成・出力してはいけない本文/);
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
        await mkdir(evidence,{recursive:true});
        await result.scrollIntoViewIfNeeded();
        await page.screenshot({path:join(evidence,id+".png"),animations:"disabled"});
        screenshots.push(id);
      }
      const ids=async data=>{
        await table.waitFor();
        const cells=await table.locator("tbody tr").evaluateAll(rows=>rows.map(row=>[...row.cells].map(cell=>cell.innerText)));
        assert.equal(cells.length,data.rows.length);
        assert.deepEqual(cells.map(row=>row[1]),data.rows.map(row=>row.trace));
        assert.ok(cells.every(row=>row[2]===a.id && row[3]===a.revision && row[4]==="閲覧"));
      };
      // 実際の理由付き第一承認と理由省略の最終承認の監査表示を区別する。
      await page.locator("#audit-document").fill(decisionDoc.id);
      await page.locator("#audit-operation").fill("承認");
      const decisions=await request(search,"audit-records",200);
      assert.deepEqual([decisions.total,decisions.page,decisions.pages],[2,1,1]);
      const described=decisions.rows.find(row=>row.reason_recorded===true);
      const withoutReason=decisions.rows.find(row=>row.reason_recorded===false);
      assert.ok(described && withoutReason && !withoutReason.decision);
      assert.equal(described.revision,submitted.draft);
      assert.equal(withoutReason.revision,submitted.draft);
      const detailed=table.getByRole("row").filter({hasText:described.decision.id});
      await detailed.getByText("理由記録あり",{exact:true}).waitFor();
      await detailed.getByText(/^判断日時：/).waitFor();
      await table.getByText("理由未記入",{exact:true}).waitFor();
      assert.doesNotMatch(await table.innerText(),/監査へ出してはいけない理由本文|出力してはいけない本文/);
      const transfer=page.waitForEvent("download");
      const decisionRows=await request(download,"audit-export",200,"POST");
      assert.deepEqual(JSON.parse(await readFile(await (await transfer).path(),"utf8")),decisions.rows);
      assert.deepEqual(decisionRows,decisions.rows);
      assert.doesNotMatch(JSON.stringify(decisionRows),/監査へ出してはいけない理由本文|出力してはいけない本文/);
      if (process.env.FUMITSUGI_AUDIT_DECISIONS_DIR) {
        await mkdir(process.env.FUMITSUGI_AUDIT_DECISIONS_DIR,{recursive:true});
        await detailed.getByText("理由記録あり",{exact:true}).scrollIntoViewIfNeeded();
        await page.screenshot({path:join(process.env.FUMITSUGI_AUDIT_DECISIONS_DIR,"decision-audit-mobile.png"),animations:"disabled"});
      }
      await page.locator("#audit-document").fill(a.id);
      await page.locator("#audit-operation").fill("閲覧");
      const first=await request(search,"audit-records",200);
      assert.deepEqual([first.total,first.page,first.pages],[23,1,2]);
      await panel.getByText("23件・1/2ページ",{exact:true}).waitFor();
      await ids(first);
      await capture("114-audit-first-mobile");
      // 検索開始より後の閲覧は同じ検索結果に混入しない。
      await api(writer,a.path,200);
      const next=panel.getByRole("button",{name:"次の監査ページ",exact:true});
      const second=await request(next,"audit-records",200);
      await panel.getByText("23件・2/2ページ",{exact:true}).waitFor();
      await ids(second);
      assert.equal(second.snapshot,first.snapshot);
      assert.equal(new Set([...first.rows,...second.rows].map(row=>row.id)).size,23);
      await page.setViewportSize({width:1280,height:900});
      await capture("114-audit-second-desktop");
      if(guideCapture) await guideCapture(page,"100-audit-snapshot",result);
      const pending=page.waitForEvent("download");
      const exported=await request(download,"audit-export",200,"POST");
      const file=await pending;
      assert.equal(file.suggestedFilename(),"audit.json");
      assert.deepEqual(JSON.parse(await readFile(await file.path(),"utf8")),exported);
      assert.deepEqual(exported,[...first.rows,...second.rows]);
      assert.doesNotMatch(JSON.stringify(exported),/合成・出力してはいけない本文|Bearer/);
      // 前頁の操作でも検索時点を変えない。
      const before=await request(panel.getByRole("button",{name:"前の監査ページ",exact:true}),"audit-records",200);
      assert.deepEqual(before,first);
      await panel.getByText("23件・1/2ページ",{exact:true}).waitFor();
      // 同じ要求IDを選び、同一の文書・操作の検索結果を確認する。
      await page.locator("#audit-trace").fill(first.rows[0].trace);
      const traced=await request(search,"audit-records",200);
      assert.deepEqual(traced.rows,[first.rows[0]]);
      await panel.getByText("1件・1/1ページ",{exact:true}).waitFor();
      await ids(traced);
      await capture("114-audit-trace-desktop");
      // 所属から外した直後に、保持されていた検索結果の出力を拒否する。
      await api(admin,"groups/"+allowed.id,200,"PUT",{...groupInput,members:[],expected:allowed.generation});
      let downloads=0;page.on("download",()=>downloads++);
      const denied=await request(download,"audit-export",409,"POST");
      assert.match(denied.detail,/検索し直してください/);
      await page.getByRole("alert").filter({hasText:"検索し直してください"}).waitFor();
      assert.equal(await result.count(),0);
      assert.equal(await table.count(),0);
      assert.equal(downloads,0);
      const current=await request(search,"audit-records",200);
      assert.deepEqual(current.rows,[]);
      await panel.getByText("対象の監査記録はありません。",{exact:true}).waitFor();
      await capture("114-audit-revoked-desktop");
      await api(reader,"audit-records",403);
    } finally {await context.close();}
    return screenshots;
  } finally {await fixture.close();}
};

if(require.main===module) (async()=>{
  const browser=await require("playwright").chromium.launch();
  try {await module.exports(browser,"http://127.0.0.1:"+process.env.FUMITSUGI_TEST_PORT+"/",process.env.FUMITSUGI_AUDIT_EVIDENCE_DIR);}
  finally {await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
