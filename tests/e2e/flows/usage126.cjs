const assert = require("node:assert/strict");
const {mkdir,readFile} = require("node:fs/promises");
const {join} = require("node:path");

const {textContrast} = require("./shared_palette116.cjs");

const reader = "reader-fixture";
const editor = "editor-fixture";
const admin = "browser-fixture";
const auditor = "reader-fixture-auditor";
const auditorSubject = "usage-auditor";
const titleA = "運搬記録の利用集計";
const titleB = "報告書の利用集計";
const summaryTitle = "文書別の利用状況";
const term = "梱包照合番号";
const longGroupName = "広域技術品質保証・運用統括部門".repeat(12);

module.exports = async function usageOverview(browser, origin, evidence, {prepare,checkpoint} = {}) {
  assert.equal(new URL(origin).hostname, "127.0.0.1");
  const fixtures = await browser.newContext();
  const contexts = [];
  const screenshots = [];
  const unpublishedTitle = "集計に出さない未公開の手順書";
  async function capture(page,id) {
    if (!evidence) return;
    const visible = await page.locator("body").innerText();
    assert.doesNotMatch(visible, /(?:editor|browser|reader)-fixture|[\w.+-]+@[\w.-]+\.[a-z]{2,}|Bearer\s+\S+/i);
    await mkdir(evidence,{recursive:true});
    await page.screenshot({path:join(evidence,id+".png"),fullPage:true,animations:"disabled"});
    screenshots.push(id);
  }
  try {
    async function api(actor, route, status, data) {
      const result = await fixtures.request.fetch(new URL("api/" + route, origin).href, {
        method:data === undefined ? "GET" : "POST", data,
        headers:{Authorization:"Bearer " + actor},
      });
      assert.equal(result.status(),status,route+(result.status()===status ? "" : ": "+await result.text()));
      return result.json();
    }
    const group = (kind,name,members,leaders=["writer"]) => api(admin,"groups",201,{kind,name,leaders,members});
    const projectA = await group("プロジェクト","集計試験・運搬",[auditorSubject]);
    const projectB = await group("プロジェクト","集計試験・報告",[]);
    const audience = await group("部署",longGroupName,["reader"],["writer",auditorSubject]);
    const overlap = await group("部署","集計試験・兼務",["reader"]);
    const narrow = await group("部署","集計試験・本人のみ",[]);
    async function publish(project, viewers, title, text) {
      const doc = await api(editor,"documents",201,{project:project.id,viewers});
      const resource = "documents/" + doc.id;
      let version = await api(editor,resource+"/revisions",201,{
        expected:doc.sequence,title,sections:[{heading:"手順",text}],
      });
      if (!version.published) {
        version = await api(admin,resource+"/votes",200,{
          expected:version.sequence,revision:version.draft,accept:true,reason:"合成文書の確認",
        });
      }
      assert.match(version.published,/^[a-f0-9]{32}$/);
      return {id:doc.id, title, resource, sequence:version.sequence};
    }
    const a = await publish(projectA,[audience.id,overlap.id],titleA,"梱包照合番号は倉庫の帳票に記載します。");
    const b = await publish(projectB,[narrow.id],titleB,"報告は月末に集約します。");
    await api(reader,a.resource+"?source="+encodeURIComponent("検索"),200);
    await api(reader,a.resource,200);
    await api(reader,b.resource,404);
    await api(editor,b.resource,200);
    const answered = await api(reader,"answers",200,{query:term});
    assert.deepEqual(answered.citations.map(c=>c.document),[a.id]);
    const rowsFor = (all, documents) => all.filter(row=>documents.some(doc=>doc.id===row.document))
      .sort((left,right)=>documents.findIndex(doc=>doc.id===left.document)-documents.findIndex(doc=>doc.id===right.document));
    const cells = row=>[row.title,row.audience,row.readers,row.views,row.arrivals,row.citations].map(String);
    const expectedA = [titleA,"3","1","2","1","1"];
    const expectedB = [titleB,"1","1","1","0","0"];
    assert.deepEqual(rowsFor(await api(reader,"usage",200),[a,b]),[]);

    async function open(actor,width) {
      const context = await browser.newContext({
        locale:"ja-JP",viewport:{width,height:900},extraHTTPHeaders:{"X-Test-Screen":"activity"},
      });
      contexts.push(context);
      const page = await context.newPage();
      await prepare?.(context,page);
      await page.addInitScript(token=>localStorage.setItem("access",token),actor);
      await page.goto(new URL("#/activity",origin).href);
      await page.getByRole("heading",{name:"閲覧状況",exact:true}).waitFor();
      await require("./navigation116.cjs").activity(page,width);
      return page;
    }
    const query = page=>page.getByRole("button",{name:"文書横断で集計",exact:true});
    const resultTable = page=>page.getByRole("table").filter({
      has:page.getByRole("columnheader",{name:"検索経由",exact:true}),
    });
    const visibleRow = (page,title)=>resultTable(page).getByRole("row").filter({
      has:page.getByRole("cell",{name:title,exact:true}),
    });
    async function collect(page, start, end, status=200, empty=false) {
      await page.locator("#period-start").fill(start);
      await page.locator("#period-end").fill(end);
      const received = page.waitForResponse(response=>{
        const url = new URL(response.url());
        return url.pathname==="/api/usage" && url.searchParams.get("start")===start &&
          url.searchParams.get("end")===end && response.request().method()==="GET";
      });
      await query(page).press("Enter");
      const response = await received;
      assert.equal(response.status(),status);
      await page.waitForFunction(()=>[...document.querySelectorAll("button")].some(button=>
        button.textContent.trim()==="文書横断で集計" && !button.disabled && button.getAttribute("aria-busy")!=="true"
      ));
      if (status!==200) return;
      await page.getByRole("heading",{name:summaryTitle,exact:true}).waitFor();
      if (empty) {
        await page.getByText("集計できる公開文書はありません。",{exact:true}).waitFor();
        assert.equal(await resultTable(page).count(),0);
      } else {
        await resultTable(page).waitFor();
      }
      return response.json();
    }
    const periodLabel = (page, start, end) => page.getByText(
      "この文書の集計・明細の取得期間（日本時間）：開始日 " + start + "、終了日 " + end, {exact:true},
    );
    const start = "2000-01-01";
    const end = "2099-12-31";
    const ownerPage = await open(editor,390);
    const ownerChoice = ownerPage.locator(".entry").filter({has:ownerPage.getByText(titleA,{exact:true})});
    await require("./paged_entry141.cjs")(ownerPage,ownerChoice);
    const first = rowsFor(await collect(ownerPage,start,end),[a,b]);
    assert.equal(first.length,2);
    for (const [doc,expected] of [[a,expectedA],[b,expectedB]]) {
      const row = visibleRow(ownerPage,doc.title);
      await row.waitFor();
      assert.deepEqual(await row.getByRole("cell").allTextContents(),expected);
      assert.deepEqual(cells(first.find(value=>value.document===doc.id)),expected);
    }
    assert.deepEqual(rowsFor(await collect(ownerPage,start,end),[a,b]),first,"再集計で実績を増やさない");
    assert.equal(await ownerPage.getByRole("button",{name:"閲覧明細",exact:true}).count(),0);
    await checkUsageReadability(ownerPage,"counts",id=>capture(ownerPage,id));

    const zero = rowsFor(await collect(ownerPage,"2100-01-01","2100-01-01"),[a,b]);
    assert.deepEqual(zero.map(cells),first.map(row=>[row.title,String(row.audience),"0","0","0","0"]));
    assert.deepEqual(await visibleRow(ownerPage,titleA).getByRole("cell").allTextContents(),[titleA,"3","0","0","0","0"]);

    await ownerPage.route("**/api/usage?*",route=>route.fulfill({
      status:503,json:{detail:"集計サービスの一時的な障害です。"},
    }),{times:1});
    await collect(ownerPage,start,end,503);
    await ownerPage.getByText("集計サービスの一時的な障害です。",{exact:true}).waitFor();
    assert.equal(await resultTable(ownerPage).count(),0,"取得失敗を0件または古い表で見せない");
    assert.equal(await ownerPage.getByText("集計できる公開文書はありません。",{exact:true}).count(),0);
    assert.equal(await ownerPage.locator("#period-start").inputValue(),start);
    assert.equal(await ownerPage.locator("#period-end").inputValue(),end);
    await checkUsageReadability(ownerPage,"retry",id=>capture(ownerPage,id));
    assert.deepEqual(rowsFor(await collect(ownerPage,start,end),[a,b]),first);
    const metricResponse = ownerPage.waitForResponse(response=>{
      const url = new URL(response.url());
      return url.pathname==="/api/"+a.resource+"/metrics" && url.searchParams.get("by_group")==="true" &&
        url.searchParams.get("start")===start && url.searchParams.get("end")===end;
    });
    await ownerChoice.getByRole("button",{name:"集計",exact:true}).press("Enter");
    assert.equal((await metricResponse).status(),200);
    const metrics = ownerPage.locator("article .panel").filter({has:ownerPage.getByRole("heading",{name:titleA,exact:true})});
    await metrics.locator("small").filter({hasText:/^閲覧回数$/}).waitFor();
    const metricsValues = await metrics.locator(".metric").allTextContents();
    assert.deepEqual(metricsValues, ["2","1","1"]);
    await periodLabel(ownerPage,start,end).waitFor();
    assert.equal(await ownerPage.getByRole("table",{name:"閲覧明細",exact:true}).count(),0);
    await checkpoint?.("owner-metrics",ownerPage);

    const auditorPage = await open(auditor,1280);
    const scoped = await collect(auditorPage,start,end);
    assert.deepEqual(scoped.map(row=>row.document),[a.id],"所属外の合成文書も集計に含めない");
    assert.deepEqual(scoped.map(cells),[expectedA]);
    assert.equal(await visibleRow(auditorPage,titleB).count(),0);
    const selector = auditorPage.locator(".entry").filter({hasText:titleA});
    await selector.getByRole("button",{name:"閲覧明細",exact:true}).waitFor();
    assert.equal(await auditorPage.getByRole("button",{name:"閲覧明細",exact:true}).count(),1);
    assert.equal(await auditorPage.locator(".entry").filter({hasText:titleB}).count(),0);
    const entries = await api(auditor,a.resource+"/audit",200);
    assert.equal(entries.filter(row=>row.kind==="閲覧").length,2);
    assert.equal(entries.filter(row=>row.source==="検索").length,1);
    assert.equal(entries.filter(row=>row.kind==="回答参照").length,1);
    assert.ok(!JSON.stringify(entries).includes(term));
    await api(auditor,b.resource+"/audit",403);
    await capture(auditorPage,"usage-scope");
    await selector.getByRole("button",{name:"集計",exact:true}).press("Enter");
    await checkLongGroup(auditorPage,id=>capture(auditorPage,id));
    const theme = auditorPage.getByLabel("表示モード");
    const viewport = auditorPage.viewportSize();
    const appearance = await theme.inputValue();
    const audit = auditorPage.getByRole("table",{name:"閲覧明細",exact:true});
    try {
      for (const width of [320,390]) {
        await auditorPage.setViewportSize({width,height:viewport.height});
        for (const mode of ["light","dark"]) {
          await theme.selectOption(mode);
          const label = "[audit-detail-keyboard] "+width+"px "+mode;
          assert.equal(await auditorPage.locator("html").getAttribute("data-mode"),mode,label);
          await selector.getByRole("button",{name:"集計",exact:true}).focus();
          await auditorPage.keyboard.press("Tab");
          assert.ok(await selector.getByRole("button",{name:"閲覧明細",exact:true})
            .evaluate(el=>el.matches(":focus-visible")),label);
          const response = auditorPage.waitForResponse(reply=>{
            const url = new URL(reply.url());
            return url.pathname==="/api/"+a.resource+"/audit" &&
              url.searchParams.get("start")===start && url.searchParams.get("end")===end;
          });
          await auditorPage.keyboard.press("Enter");
          assert.equal((await response).status(),200,label);
          await auditorPage.waitForFunction(()=>document.activeElement?.id==="audit-result-heading");
          assert.ok(await auditorPage.locator("#audit-result-heading").evaluate(el=>{
            const style = getComputedStyle(el), box = el.getBoundingClientRect();
            const pad = parseFloat(style.outlineWidth)+parseFloat(style.outlineOffset);
            return el.matches(":focus-visible") && style.outlineStyle!=="none" && pad>0 &&
              Math.min(box.left,box.top,innerWidth-box.right,innerHeight-box.bottom)>=pad;
          }),label);
          assert.deepEqual(await audit.getByRole("columnheader").allTextContents(),
            ["日時（日本時間）","利用者","操作","版"],label);
          await auditorPage.keyboard.press("Tab");
          assert.ok(await selector.getByRole("button",{name:"集計",exact:true})
            .evaluate(el=>el.matches(":focus-visible")),label);
        }
      }
    } finally {
      await auditorPage.setViewportSize(viewport);
      await theme.selectOption(appearance);
    }
    const operations = await audit.getByRole("row").locator("td:nth-child(3)").allTextContents();
    assert.equal(operations.filter(name=>name==="閲覧").length,2);
    assert.equal(operations.filter(name=>name==="回答参照").length,1);
    assert.equal(await audit.getByText(term,{exact:true}).count(),0);
    await periodLabel(auditorPage,start,end).waitFor();
    await checkpoint?.("auditor-detail",auditorPage,a.id);

    const day = "2100-01-01";
    const future = rowsFor(await collect(auditorPage,day,day),[a,b]);
    assert.deepEqual(future.map(cells),[[titleA,String(scoped[0].audience),"0","0","0","0"]]);
    async function checkDetailDisplay({invalidPeriod, failure=false, empty=false}={}) {
      const theme = auditorPage.getByLabel("表示モード");
      const viewport = auditorPage.viewportSize();
      const appearance = await theme.inputValue();
      try {
        for (const width of [390,1280]) {
          await auditorPage.setViewportSize({width,height:viewport.height});
          for (const mode of ["light","dark"]) {
            await theme.selectOption(mode);
            assert.equal(await auditorPage.locator("html").getAttribute("data-mode"),mode);
            assert.ok(await periodLabel(auditorPage,start,end).isVisible());
            if (invalidPeriod) assert.equal(await periodLabel(auditorPage,day,day).count(),0);
            if (failure) assert.ok(await auditorPage.getByText("集計サービスの一時的な障害です。",{exact:true}).isVisible());
            if (empty) assert.ok(await auditorPage.getByText("集計できる公開文書はありません。",{exact:true}).isVisible());
            assert.deepEqual(await audit.getByRole("row").locator("td:nth-child(3)").allTextContents(),operations);
          }
        }
      } finally {
        await theme.selectOption(appearance);
        await auditorPage.setViewportSize(viewport);
      }
    }
    await checkDetailDisplay({invalidPeriod:true});
    await auditorPage.route("**/api/usage?*",route=>route.fulfill({
      status:503,json:{detail:"集計サービスの一時的な障害です。"},
    }),{times:1});
    await collect(auditorPage,day,day,503);
    await auditorPage.getByText("集計サービスの一時的な障害です。",{exact:true}).waitFor();
    assert.ok(await periodLabel(auditorPage,start,end).isVisible());
    assert.equal(await periodLabel(auditorPage,day,day).count(),0);
    assert.equal(await resultTable(auditorPage).count(),0);
    await checkDetailDisplay({invalidPeriod:true,failure:true});
    assert.deepEqual(await audit.getByRole("row").locator("td:nth-child(3)").allTextContents(),operations);
    assert.deepEqual(await collect(auditorPage,start,end),scoped);
    assert.ok(await periodLabel(auditorPage,start,end).isVisible());

    const unsubmitted = await api(editor,"documents",201,{
      project:projectA.id,viewers:[audience.id],steps:["admin"],
    });
    const submitted = await api(editor,"documents/"+unsubmitted.id+"/revisions",201,{
      expected:unsubmitted.sequence,title:unpublishedTitle,sections:[{heading:"確認",text:"集計の合成試験。"}],
    });
    assert.ok(submitted.draft && !submitted.published);
    for (const page of [ownerPage,auditorPage]) {
      const limited = await collect(page,start,end);
      assert.ok(limited.every(row=>row.document!==unsubmitted.id),"[usage-no-unpublished]");
      assert.equal(await visibleRow(page,unpublishedTitle).count(),0);
    }
    const paused = await api(editor,a.resource+"/publication",200,{action:"掲載停止",expected:a.sequence});
    const stillVisible = rowsFor(await collect(ownerPage,start,end),[a,b]);
    assert.deepEqual(stillVisible.map(cells),[expectedB],"[usage-no-paused] 作成者の集計にも掲載停止中の文書を表示しない");
    assert.equal(await visibleRow(ownerPage,titleA).count(),0);
    assert.deepEqual(await collect(auditorPage,start,end,200,true),[]);
    assert.ok(await periodLabel(auditorPage,start,end).isVisible());
    assert.deepEqual(await audit.getByRole("row").locator("td:nth-child(3)").allTextContents(),operations);
    await api(editor,a.resource+"/publication",200,{action:"再公開",expected:paused.sequence});
    assert.deepEqual((await collect(auditorPage,start,end)).map(cells),[expectedA]);
    const beforeMove=await api(auditor,a.resource+"/audit",200);
    async function leave(group) {
      const response=await fixtures.request.put(new URL("api/groups/"+group.id,origin).href,{
        headers:{Authorization:"Bearer "+admin},data:{kind:group.kind,name:group.name,leaders:group.leaders,
          members:[],expected:group.generation}
      });
      assert.equal(response.status(),200,await response.text());
      assert.deepEqual((await response.json()).members,[]);
    }
    await leave(audience);
    const singleAffiliation=(await collect(auditorPage,start,end)).map(cells);
    assert.deepEqual(singleAffiliation,[expectedA],
      "[usage-single-affiliation] 兼務先に残る利用者を一人として維持する");
    await leave(overlap);
    await group("部署","集計試験・異動先",["reader"]);
    await api(reader,a.resource,404);
    const moved=[titleA,"2","0","0","0","0"];
    const afterMove=(await collect(auditorPage,start,end)).map(cells);
    assert.deepEqual(afterMove,[moved],
      "[usage-membership-move] 現在の権限外となった人の利用を集計から除く");
    assert.deepEqual(await visibleRow(auditorPage,titleA).getByRole("cell").allTextContents(),moved);
    const auditAgain=auditorPage.waitForResponse(reply=>new URL(reply.url()).pathname==="/api/"+a.resource+"/audit");
    await selector.getByRole("button",{name:"閲覧明細",exact:true}).click();
    const retained=await auditAgain;
    assert.equal(retained.status(),200);
    const retainedRows=await retained.json();
    assert.deepEqual(retainedRows,beforeMove,"[usage-membership-history] 所属異動前の監査履歴を維持する");
    await audit.waitFor();
    await audit.getByRole("row").nth(beforeMove.length).waitFor();
    const screenKinds=(await audit.getByRole("row").locator("td:nth-child(3)").allTextContents()).toSorted();
    assert.deepEqual(screenKinds,beforeMove.map(row=>row.kind).toSorted(),"[usage-membership-history-screen] 監査の表示も維持する");
    await periodLabel(auditorPage,start,end).waitFor();
    // Compare semantic records between independent fixtures; actual IDs/dates
    // remain subject to the full same-run equality assertion above.
    const stableAudit=rows=>rows.map(row=>[row.actor,row.kind,row.source??""])
      .toSorted((a,b)=>JSON.stringify(a).localeCompare(JSON.stringify(b)));
    const membershipMove={singleAffiliation,afterMove,auditBefore:stableAudit(beforeMove),
      auditAfter:stableAudit(retainedRows),screenKinds};
    await checkpoint?.("after-membership-move",auditorPage,a.id);
    return {first:first.map(cells),zero:zero.map(cells),scoped:scoped.map(cells),metrics:metricsValues,
      operations:operations.toSorted(),retry:true,screenshots,membershipMove};
  } finally {
    await Promise.all(contexts.map(context=>context.close()));
    await fixtures.close();
  }
};


// OPS-051: 集計期間から監査の独立した検索条件を設定し、同じ検索票の全行を出力する。
module.exports.auditExport=async function auditExport(page,document,guideCapture) {
  const panel=page.locator("#audit-filters");
  if(await panel.getAttribute("open")===null)await panel.locator("summary").click();
  const start=await page.locator("#period-start").inputValue(),end=await page.locator("#period-end").inputValue();
  await page.locator("#audit-start").fill(start);
  await page.locator("#audit-end").fill(end);
  await page.locator("#audit-document").fill(document);
  await page.locator("#audit-trace").fill("");
  await page.locator("#audit-operation").fill("");
  const action=panel.getByRole("button",{name:"監査記録を出力",exact:true});
  let uncheckedPosts=0,uncheckedDownloads=0;
  const observeRequest=request=>{if(new URL(request.url()).pathname==="/api/audit-export")uncheckedPosts++};
  const observeDownload=()=>uncheckedDownloads++;
  page.on("request",observeRequest);page.on("download",observeDownload);
  try {
    await action.click();
    await page.getByRole("alert").filter({hasText:"監査記録を検索し直してください。"}).waitFor();
    assert.deepEqual([uncheckedPosts,uncheckedDownloads],[0,0],"[usage-audit-search-required]");
  }finally{page.off("request",observeRequest);page.off("download",observeDownload)}
  const query=async (button,number,snapshot)=>{
    const [reply]=await Promise.all([page.waitForResponse(r=>new URL(r.url()).pathname==="/api/audit-records"&&r.request().method()==="GET"),button.click()]);
    assert.equal(reply.status(),200);
    const params=new URL(reply.url()).searchParams;
    assert.deepEqual([params.get("document"),params.get("start"),params.get("end"),params.get("page")],[document,start||null,end||null,String(number)]);
    assert.equal(params.get("snapshot"),snapshot?.snapshot??null);
    assert.equal(params.get("as_of"),snapshot?.as_of??null);
    const data=await reply.json();
    await panel.getByRole("heading",{name:"監査記録の検索結果",exact:true}).waitFor();
    await panel.getByText(`${data.total}件・${data.page}/${data.pages}ページ`,{exact:true}).waitFor();
    assert.equal(data.page,number);assert.ok(data.snapshot&&data.as_of);
    if(snapshot)assert.deepEqual([data.total,data.pages,data.snapshot,data.as_of],[snapshot.total,snapshot.pages,snapshot.snapshot,snapshot.as_of]);
    return data;
  };
  const first=await query(panel.getByRole("button",{name:"監査記録を検索",exact:true}),1);
  const expected=[...first.rows];
  assert.ok(first.total>0,"指定文書・期間に実測済みの閲覧履歴がある");
  for(let number=2;number<=first.pages;number++){
    const next=await query(panel.getByRole("button",{name:"次の監査ページ",exact:true}),number,first);
    expected.push(...next.rows);
  }
  assert.equal(new Set(expected.map(row=>row.id)).size,first.total);
  if(guideCapture){
    const viewport=page.viewportSize();
    try {
      await page.setViewportSize({width:1680,height:viewport.height});
      const table=panel.getByRole("table",{name:"監査記録",exact:true});
      const visible=await table.evaluate(node=>{
        const frame=node.parentElement.getBoundingClientRect();
        return Array.from(node.querySelectorAll("thead th")).filter(cell=>{
          const box=cell.getBoundingClientRect();
          return box.width>0&&box.height>0&&box.left>=Math.max(frame.left,0)&&box.right<=Math.min(frame.right,innerWidth);
        }).map(cell=>cell.textContent);
      });
      assert.deepEqual(visible,["日時（日本時間）","要求ID","文書ID","版ID","操作・結果","担当","判断記録"],"[usage-audit-all-columns]");
      await guideCapture(page,"100-audit-export",action);
    }finally{await page.setViewportSize(viewport)}
    assert.deepEqual(page.viewportSize(),viewport,"[usage-audit-viewport-restored]");
  }
  const [returned,file]=await Promise.all([
    page.waitForResponse(r=>new URL(r.url()).pathname==="/api/audit-export"&&r.request().method()==="POST"),
    page.waitForEvent("download"),action.click(),
  ]);
  assert.equal(returned.status(),200);
  const params=new URL(returned.url()).searchParams;
  assert.deepEqual([params.get("document"),params.get("start"),params.get("end"),params.get("as_of"),params.get("snapshot")],
    [document,start||null,end||null,first.as_of,first.snapshot],"[usage-audit-export-snapshot]");
  assert.deepEqual([await page.locator("#period-start").inputValue(),await page.locator("#period-end").inputValue(),
    await page.locator("#audit-start").inputValue(),await page.locator("#audit-end").inputValue()],[start,end,start,end]);
  const rows=await returned.json(),bytes=await readFile(await file.path());
  assert.equal(file.suggestedFilename(),"audit.json");assert.ok(bytes.length>0);
  assert.deepEqual(rows,expected,"[usage-audit-export-all-pages]");
  assert.ok(rows.every(row=>row.document===document));
  assert.deepEqual(JSON.parse(bytes.toString("utf8")),rows,"[usage-audit-export-file]");
  await page.getByText("監査記録を"+rows.length+"件出力しました。",{exact:true}).waitFor();
  return {count:rows.length,pages:first.pages,as_of:first.as_of,snapshot:first.snapshot,bytes:bytes.length};
};

// OPS-051 / UI-003: 名簿の閲覧範囲を持つ監査担当で、同じ集計画面の開閉と長い所属名を検査する。
async function checkLongGroup(page,capture) {
  const table = page.getByRole("table",{name:"所属別の閲覧状況",exact:true});
  const cell = table.getByRole("cell",{name:longGroupName,exact:true});
  await cell.waitFor();
  const viewport = page.viewportSize(), theme = page.getByLabel("表示モード");
  const previous = await theme.inputValue();
  const toggle = page.locator("summary").filter({hasText:/^所属組織の監査を出力$/});
  const exportAction = page.getByRole("button",{name:"監査記録を出力",exact:true});
  try {
    for (const width of [320,390,1280]) {
      await page.setViewportSize({width,height:844});
      for (const mode of ["light","dark"]) {
        await theme.selectOption(mode);
        assert.equal(await page.locator("html").getAttribute("data-mode"),mode);
        for (const open of [true,false]) {
          const label = "[usage-long-group] "+width+"px "+mode+" open="+open;
          await toggle.press("Enter");
          assert.equal(await exportAction.isVisible(),open,label);
          assert.ok(await toggle.evaluate(el=>el.matches(":focus-visible")),label);
          assert.equal(await table.count(),1,label);
          assert.deepEqual(await table.getByRole("columnheader").allTextContents(),
            ["所属","種別","閲覧者数","閲覧回数"],label);
          assert.ok(await cell.evaluate(el=>{
            const body = document.documentElement;
            const tableBounds = el.closest("table").getBoundingClientRect();
            const cellBounds = el.getBoundingClientRect();
            const content = new Range();
            content.selectNodeContents(el);
            const actions = [...document.querySelectorAll("article button")]
              .filter(button=>button.checkVisibility()).map(button=>button.getBoundingClientRect());
            const overlaps = (a,b)=>Math.min(a.right,b.right)>Math.max(a.left,b.left) &&
              Math.min(a.bottom,b.bottom)>Math.max(a.top,b.top);
            return body.scrollWidth<=innerWidth && tableBounds.left>=0 && tableBounds.right<=innerWidth &&
              [...content.getClientRects()].every(rect=>rect.left>=cellBounds.left && rect.right<=cellBounds.right) &&
              actions.every((rect,i)=>!overlaps(rect,tableBounds) && !actions.slice(i+1).some(other=>overlaps(rect,other)));
          }),label);
          if (width===320 && mode==="light") {
            await capture(open?"usage-group-open-narrow":"usage-group-closed-narrow");
          }
        }
      }
    }
  } finally {
    await page.setViewportSize(viewport);
    await theme.selectOption(previous);
  }
}


// UI-003 / OPS-051: 集計が成功した表と、失敗して再試行できる案内の両方を読む。
async function checkUsageReadability(page,state,capture) {
  const viewport = page.viewportSize(), theme = page.getByLabel("表示モード");
  const previous = await theme.inputValue();
  const table = page.getByRole("table",{name:summaryTitle,exact:true});
  try {
    for (const width of [390,1280]) {
      await page.setViewportSize({width,height:viewport.height});
      for (const mode of ["light","dark"]) {
        await theme.selectOption(mode);
        const label = "[usage-readability] "+state+" "+width+"px "+mode;
        assert.equal(await page.locator("html").getAttribute("data-mode"),mode,label);
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),label);
        const targets = [];
        if (state==="counts") {
          const headers = table.getByRole("columnheader");
          assert.deepEqual(await headers.allTextContents(),["文書","対象者","閲覧者","閲覧","検索経由","回答引用"],label);
          targets.push(...await headers.all());
          for (const title of [titleA,titleB]) {
            const cells = table.getByRole("row").filter({has:page.getByRole("cell",{name:title,exact:true})}).getByRole("cell");
            assert.equal(await cells.count(),6,label);
            targets.push(...await cells.all());
          }
        } else {
          const error = page.getByRole("alert").filter({hasText:"集計サービスの一時的な障害です。"});
          assert.equal(await table.count(),0,label);
          targets.push(error,page.getByRole("button",{name:"文書横断で集計",exact:true}));
        }
        for (const target of targets) {
          assert.ok(await target.isVisible(),label);
          const ratio = await target.evaluate(textContrast);
          assert.ok(ratio>=4.5,label+" "+await target.textContent()+" "+ratio);
        }
        const suffix = width===390 && mode==="light" ? "" : "-"+width+"-"+mode;
        await capture("usage-"+state+suffix);
      }
    }
  } finally {
    await page.setViewportSize(viewport);
    await theme.selectOption(previous);
  }
}
