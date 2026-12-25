const assert = require("node:assert/strict");
const {mkdir} = require("node:fs/promises");
const {join} = require("node:path");

module.exports = async function activity119(browser, portal, evidence,guideCapture) {
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const fixture = await browser.newContext();
  const owner = "browser-fixture", auditor = "reader-fixture-auditor";
  const secret = "合成専用・非表示の本文119";
  const url = route => new URL("api/"+route,portal).href;
  async function call(token, route, method="GET", data, expected=200) {
    const response = await fixture.request.fetch(url(route),{method,data,headers:{Authorization:"Bearer "+token}});
    assert.equal(response.status(),expected,route);
    return response.json();
  }
  const stamp = value => new Intl.DateTimeFormat("ja-JP",{
    timeZone:"Asia/Tokyo",year:"numeric",month:"2-digit",day:"2-digit",
    hour:"2-digit",minute:"2-digit",second:"2-digit",hourCycle:"h23",
  }).format(new Date(value)).replace(",","");
  async function portalActor(token,width) {
    const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:844}});
    await context.addInitScript(token=>localStorage.setItem("access",token),token);
    const page=await context.newPage();
    await page.goto(new URL("#/activity-history",portal).href);
    await page.getByRole("heading",{name:"操作履歴",exact:true,level:1}).waitFor();
    return {context,page};
  }
  try {
    const previous=await call(owner,"activity");
    const project=await call(owner,"groups","POST",{
      kind:"プロジェクト",name:"合成監査119",leaders:["browser-user"],members:["usage-auditor"],
    },201);
    const doc=await call(owner,"documents","POST",{project:project.id},201);
    await call(owner,"documents/"+doc.id+"/revisions","POST",{
      expected:doc.sequence,title:"合成監査119の文書",sections:[{heading:"合成質問",text:secret}],
    },201);
    const mine=await call(owner,"activity");
    const old=new Set(previous.map(row=>row.trace));
    const target=mine.find(row=>row.kind==="保存"&&!old.has(row.trace));
    assert.ok(target?.trace);
    const detail=await call(owner,"activity/"+target.trace);
    assert.ok(detail.length&&detail.every(row=>row.trace===target.trace));
    const organization=await call(auditor,"activity?scope=organization");
    const orgDetail=await call(auditor,"activity/"+target.trace+"?scope=organization");
    assert.deepEqual(orgDetail,detail);
    async function assertSummary(page, rows, path, width, kind) {
      const list=rows.filter(row=>row.trace);
      const number=list.findIndex(row=>row.trace===target.trace);
      assert.ok(number>=0);
      const expected=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/activity/"+target.trace);
      await page.getByRole("button",{name:"操作の詳細",exact:true}).nth(number).click();
      const response=await expected;
      assert.equal(response.status(),200,path);
      assert.deepEqual(await response.json(),detail);
      await page.getByRole("heading",{name:"操作の詳細",exact:true}).waitFor();
      assert.equal(await page.locator("#activity-count").textContent(),"参照可能な操作履歴："+detail.length+"件");
      const times=detail.map(row=>row.time).sort();
      assert.equal(await page.locator("#activity-window").textContent(),"操作時間帯（JST）："+stamp(times[0])+"〜"+stamp(times.at(-1)));
      assert.equal(await page.getByText("要求ID："+target.trace,{exact:true}).count(),1);
      assert.equal(await page.getByText(secret,{exact:false}).count(),0);
      assert.equal(await page.getByRole("button",{name:"この要求IDで運営に問い合わせる",exact:true}).count(),1);
      if(guideCapture && width===1280){
        if(kind==="self") await guideCapture(page,"100-activity-self",page.locator("#activity-window"));
        else await guideCapture(page,"100-activity-org",page.locator("#activity-window"));
      }
      if(evidence) {
        await mkdir(evidence,{recursive:true});
        await page.getByRole("heading",{name:"操作の詳細",level:2,exact:true}).scrollIntoViewIfNeeded();
        await page.screenshot({path:join(evidence,"119-"+kind+"-"+width+".png")});
      }
    }
    for(const width of [390,1280]) {
      const own=await portalActor(owner,width);
      try {await assertSummary(own.page,mine,"self",width,"self")} finally {await own.context.close()}
      const org=await portalActor(auditor,width);
      try {
        await org.page.getByRole("link",{name:"所属組織の監査",exact:true}).click();
        await org.page.waitForURL(/scope=organization/);
        await assertSummary(org.page,organization,"organization",width,"auditor");
      } finally {await org.context.close()}
    }
    const reader=await portalActor("reader-fixture",390);
    try {
      assert.equal(await reader.page.getByRole("link",{name:"所属組織の監査",exact:true}).count(),0);
      await call("reader-fixture","activity/"+target.trace,"GET",undefined,404);
      await call("reader-fixture","activity/"+target.trace+"?scope=organization","GET",undefined,403);
      assert.equal(await reader.page.getByText("要求ID："+target.trace,{exact:true}).count(),0);
    } finally {await reader.context.close()}
    await call(owner,"groups/"+project.id,"PUT",{
      kind:"プロジェクト",name:"合成監査119",leaders:["browser-user"],members:[],expected:project.generation,
    });
    await call(auditor,"activity/"+target.trace+"?scope=organization","GET",undefined,404);
    const revoked=await portalActor(auditor,390);
    try {
      await revoked.page.getByRole("link",{name:"所属組織の監査",exact:true}).click();
      await revoked.page.waitForURL(/scope=organization/);
      assert.equal(await revoked.page.getByText("要求ID："+target.trace,{exact:true}).count(),0);
      assert.equal(await revoked.page.locator("#activity-window").count(),0);
      if(guideCapture) await guideCapture(revoked.page,"100-activity-revoked",revoked.page.getByRole("heading",{level:1,name:"操作履歴",exact:true}));
      if(evidence) {
        await mkdir(evidence,{recursive:true});
        await revoked.page.screenshot({path:join(evidence,"119-auditor-revoked-390.png")});
      }
    } finally {await revoked.context.close()}
    console.log("OPS-063: 本人・所属監査の実要求IDと時刻を照合、別権限と所属失効後を拒否（390/1280）");
  } finally {await fixture.close()}
};
