const {chromium}=require("playwright");
const fs=require("node:fs");
const assert=require("node:assert/strict");
(async()=>{
  const browser=await chromium.launch({headless:true});
  const portal="http://127.0.0.1:"+(process.env.FUMITSUGI_TEST_PORT||"8042")+"/";
  const context=await browser.newContext({locale:"ja-JP"});
  let page;
  const guideDir="build/evidence/screenshots/guide-images";
  const guideIds=Object.keys(require("./guide_followups.json"));
  try{
    async function switchActor(token, url=portal) {
      if (page) await page.close();
      page = await context.newPage();
      page.setDefaultTimeout(30000);
      page.on("pageerror", error => console.log(error.message));
      page.on("console", msg => { if (msg.type() === "error") console.log(msg.text()); });
      await page.addInitScript(value => localStorage.setItem("access",value), token);
      await page.goto(url);
      await page.locator(".workspace").waitFor();
    }
    const groups = {"文書":"文書を探す","質問":"文書を探す","操作ガイド":"文書を探す",
      "メタデータ・承認設定":"組織・管理","組織":"組織・管理","閲覧状況":"組織・管理","操作履歴":"タスク",
      "編集・承認":"編集・公開","レビュー":"編集・公開","閲覧申請":"タスク","公開通知":"タスク"};
    async function go(name) {
      const section = page.getByRole("navigation",{name:"目的内メニュー"});
      const item = section.getByRole("link",{name,exact:true});
      if (!(await item.isVisible())) {
        const side = page.locator("#purpose");
        if (!(await side.isVisible())) await page.locator("#nav-toggle").click();
        await side.getByRole("link",{name:groups[name],exact:true}).click();
      }
      await item.waitFor();
      if (await item.getAttribute("aria-current") !== "page" ||
          !(await page.getByRole("heading",{level:1,name,exact:true}).isVisible())) await item.click();
      await page.getByRole("heading",{level:1,name,exact:true}).waitFor();
    }
    const docLink = name => page.locator("article").getByRole("link",{name,exact:true});
    const button = name => page.getByRole("button", {name, exact:true});
    fs.cpSync(guideDir,"packages/frontend/dist/guide-images",{recursive:true});
    const guest = await browser.newPage({locale:"ja-JP"});
    try {
      await guest.goto(portal+"#/workspace");
      await guest.getByRole("heading",{name:"文継にログイン",exact:true}).waitFor();
      for (const id of Object.keys(require("./condition_guide_map.json").public_steps)) {
        for (const mode of ["light","dark"]) {
          for (const kind of ["original","marked"]) {
            await guest.goto(portal+"guide-images/"+id+"-"+mode+"-"+kind+".png");
            assert.ok(await guest.locator("img").evaluate(img=>img.complete&&img.naturalWidth>0));
          }
        }
      }
    } finally { await guest.close(); }
    await switchActor("browser-fixture");
    await go("操作ガイド");
    const guideFollowups = require("./guide_followups.json");
    assert.deepEqual(new Set(Object.keys(guideFollowups)),new Set(guideIds));
    const guideInstructions=require("./condition_guide_map.json").manual_steps;
    assert.deepEqual(new Set(Object.keys(guideInstructions)),new Set(guideIds));
    for (const id of guideIds) {
      const [role, heading, route] = guideFollowups[id];
      const step = page.locator('li[data-step="'+id+'"]');
      assert.equal(await step.locator("xpath=ancestor::details[1]/summary").innerText(),role,id);
      await step.evaluate(el => el.closest("details.panel").open = true);
      assert.equal(await step.locator("p").innerText(),guideInstructions[id],id);
      for (const mode of ["light","dark"]) {
        console.log("guide image",JSON.stringify({id,mode,...page.viewportSize()}));
        await page.getByLabel("表示モード").selectOption(mode);
        const shot = step.locator(".guide-"+mode);
        const original = shot.getByRole("link");
        await shot.waitFor({state:"visible"});
        assert.equal(await original.getAttribute("href"),"/guide-images/"+id+"-"+mode+"-original.png",id);
        await original.scrollIntoViewIfNeeded();
        await original.locator("img").evaluate(img=>img.decode());
        await original.scrollIntoViewIfNeeded();
        assert.equal(await original.getAttribute("href"),"/guide-images/"+id+"-"+mode+"-original.png",id);
        const [image] = await Promise.all([page.waitForEvent("popup"), original.click()]).catch(error => {
          throw new Error("原画リンクを開けません: "+id+" / "+mode, {cause:error});
        });
        await image.waitForLoadState();
        assert.equal(new URL(image.url()).pathname,"/guide-images/"+id+"-"+mode+"-original.png");
        assert.ok(await image.locator("img").evaluate(img => img.complete && img.naturalWidth > 0));
        await image.close();
        const details = shot.locator("details");
        if (!await details.evaluate(el => el.open)) await details.locator("summary").click();
        const marked=details.locator("img");
        const expectedMarked="/guide-images/"+id+"-"+mode+"-marked.png";
        assert.equal(await marked.getAttribute("src"),expectedMarked,id);
        await marked.scrollIntoViewIfNeeded();
        await marked.evaluate(async img => {
          if (img.complete && !img.naturalWidth) img.src = img.src;
          await img.decode();
        });
        assert.ok(await marked.evaluate(img=>img.complete&&img.naturalWidth>0),id);
        assert.equal(await marked.getAttribute("src"),expectedMarked,id);
      }
      const destination = step.getByRole("link",{name:heading+"を開く",exact:true});
      assert.equal(await destination.getAttribute("href"),route,id);
      await destination.click();
      await page.waitForURL(portal+route);
      await page.getByRole("heading",{level:1,name:heading,exact:true}).waitFor();
      await go("操作ガイド");
    }
    await switchActor("reader-fixture");
    await go("操作ガイド");
    assert.equal(await page.locator('li[data-step="metadata"],li[data-step="group"]').count(),0);
    assert.equal(await page.locator("[data-step=org-transfer]").count(),0);
    assert.equal(await page.locator("[data-step='100-inquiry-response'],[data-step='100-audit-export']").count(),0);
    async function roleGuideLinks(role) {
      for (const [id,[expected,heading,route]] of Object.entries(guideFollowups)) {
        if (role !== expected) continue;
        const step=page.locator('li[data-step="'+id+'"]');
        assert.equal(await step.count(),1,role+" "+id);
        await step.evaluate(el=>el.closest("details.panel").open = true);
        assert.equal(await step.locator("xpath=ancestor::details[1]/summary").innerText(),role,id);
        assert.equal(await step.locator("p").innerText(),guideInstructions[id],id);
        assert.equal(await step.getByRole("link",{name:heading+"を開く",exact:true}).getAttribute("href"),route,id);
      }
    }
    await roleGuideLinks("閲覧する人");
    const readerGuide = page.locator('li[data-step="inquiry"]');
    await readerGuide.evaluate(el => el.closest("details.panel").open = true);
    await readerGuide.getByRole("link",{name:"操作履歴を開く",exact:true}).click();
    await page.waitForURL(portal+guideFollowups.inquiry[2]);
    await page.getByRole("heading",{level:1,name:"操作履歴",exact:true}).waitFor();
    await switchActor("editor-fixture");
    await go("操作ガイド");
    await roleGuideLinks("執筆する人");
    await switchActor("review-fixture");
    await go("操作ガイド");
    await roleGuideLinks("承認する人");
    await switchActor("reader-fixture-auditor");
    await go("操作ガイド");
    await roleGuideLinks("監査担当");
    assert.equal(await page.locator("[data-step=org-transfer],[data-step='100-inquiry-response']").count(),0);
    const auditGuide=page.locator("[data-step='100-audit-export']");
    await auditGuide.evaluate(el=>el.closest("details.panel").open=true);
    await auditGuide.getByRole("link",{name:"閲覧状況を開く",exact:true}).click();
    await page.waitForURL(portal+guideFollowups["100-audit-export"][2]);
    await page.getByRole("heading",{name:"閲覧状況",level:1,exact:true}).waitFor();

    console.log("役割別案内確認",guideIds.length);
  }finally{await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1;});
