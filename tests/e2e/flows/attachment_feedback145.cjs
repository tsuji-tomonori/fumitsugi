const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const path = require("node:path");

module.exports = async function attachmentFeedback(browser, portal, widths = [390, 820, 1440], screenshotsDir, guideCapture) {
  assert.equal(new URL(portal).hostname, "127.0.0.1");
  const seed = await browser.newContext();
  const evidence = process.env.FUMITSUGI_ATTACHMENT_FEEDBACK_DIR;
  if (evidence) await fs.mkdir(evidence,{recursive:true});
  const observations = [];
  const screenshots = [];
  try {
    async function api(resource, status, method, data, actor = "browser-fixture") {
      const reply = await seed.request.fetch(new URL("api/" + resource, portal).href, {
        method, data, headers:{Authorization:"Bearer " + actor},
      });
      assert.equal(reply.status(),status,resource);
      return reply.json();
    }
    const title = "点検写真の引き渡し手順（試験用）";
    const name = "点検記録 05.txt";
    const oldBytes = Buffer.from("LOCAL-FIXTURE-ORIGINAL-REVISION");
    const newBytes = Buffer.from("LOCAL-FIXTURE-REPLACEMENT-REVISION");
    function data(bytes) {
      return [...Array.from({length:4},(_,i)=>({
        name:"点検記録 0" + (i+1) + ".txt",
        data:Buffer.from("OTHER-ATTACHMENT-"+i).toString("base64"),
      })),{name,data:bytes.toString("base64")}];
    }
    async function publish(document, expected, bytes, version) {
      return api(document+"/revisions",201,"POST",{expected,title,attachments:data(bytes),
        sections:[{heading:"保管期間",text:("手順"+version+"の設備点検記録を保全部門に提出します。\n\n").repeat(15)}],
      });
    }
    for (const width of widths) {
      const group = {kind:"プロジェクト",name:"設備台帳の合成データ "+width,leaders:["browser-user"],members:["reader"]};
      const project = await api("groups",201,"POST",group);
      const created = await api("documents",201,"POST",{project:project.id,request_access:true});
      const document = "documents/" + created.id;
      const old = await publish(document,created.sequence,oldBytes,1);
      const original = await api(document+"?revision="+old.published,200,"GET",undefined,"reader-fixture");
      assert.equal(original.id,old.published);
      const pinned = new URL("#/documents/"+created.id+"?revision="+old.published+"&section=1",portal).href;
      const touch = width < 1000;
      const context = await browser.newContext({locale:"ja-JP",hasTouch:touch,isMobile:touch,
        viewport:{width,height:touch?844:900},acceptDownloads:true});
      try {
        const page = await context.newPage();
        page.setDefaultTimeout(12000);
        await page.addInitScript(()=>localStorage.setItem("access","reader-fixture"));
        await page.goto(pinned);
        await page.getByRole("heading",{level:1,name:title,exact:true}).waitFor();
        const number = page.locator(".reader-metadata > small").first();
        assert.match(await number.textContent(),new RegExp("^第"+original.number+"版 · "));
        const list = page.locator("#reader-side [aria-label='文書の添付']");
        const target = list.getByRole("button",{name:"添付 · "+name,exact:true});
        const prior = list.getByRole("button",{name:"添付 · 点検記録 04.txt",exact:true});
        const row = list.locator(".reader-file").filter({has:page.locator("button").filter({hasText:"添付 · "+name})});
        const feedback = row.locator("[data-file-transfer]");
        const global = page.locator("#operation-status");
        const focused = () => target.evaluate(node=>document.activeElement===node);
        const viewport = locator => locator.evaluate(node=>{
          const {top,bottom,left,right} = node.getBoundingClientRect();
          return {top,bottom,left,right,visible:top>=0&&bottom<=innerHeight&&left>=0&&right<=innerWidth};
        });
        const screenshot = async stage => {
          if (evidence) await page.screenshot({path:path.join(evidence,width+"-"+stage+".png"),animations:"disabled"});
        };
        await row.getByText("text/plain · "+oldBytes.length+" バイト",{exact:true}).waitFor();
        const attachment = url => decodeURIComponent(url.pathname)==="/api/"+document+"/attachments/"+name;
        const requests = [];
        let downloads = 0;
        page.on("download",()=>downloads++);
        page.on("request",request=>{
          const url = new URL(request.url());
          if (attachment(url)) requests.push([request.method(),url.searchParams.get("revision"),
            url.searchParams.get("workspace")]);
        });
        let unblock;
        const held = new Promise(resolve=>{unblock=resolve;});
        await page.route(url=>attachment(url),async route=>{
          await held;
          await route.fulfill({status:503,json:{detail:"試験用：一時的にファイルを取得できません。"}});
        },{times:1});
        try {
          await prior.evaluate(btn=>{btn.scrollIntoView({block:"start"});btn.focus({preventScroll:true});});
          await page.keyboard.press("Tab");
          assert.ok(await focused(),width+"px: キーボードで目的の添付へ進む");
          const positionBefore = await viewport(target);
          const headerBefore = await viewport(global);
          await screenshot("00-ready");
          await page.keyboard.press("Enter");
          await global.filter({hasText:"を取得しています…"}).waitFor();
          const busy = page.locator("button[aria-busy=true][disabled]").filter({hasText:"添付 · "+name});
          await busy.waitFor();
          const headerWhile = await viewport(global);
          const loading = await feedback.isVisible()
            ? [await feedback.textContent(),(await viewport(feedback)).visible] : null;
          await screenshot("01-loading");
          await page.keyboard.press("Enter");
          const failed = page.waitForResponse(reply=>attachment(new URL(reply.url())));
          unblock();
          assert.equal((await failed).status(),503);
          await page.locator("#operation-status[role=alert]").filter({hasText:"同じ添付ファイルのボタンから再試行"}).waitFor();
          await screenshot("02-failure");
          assert.equal(downloads,0);
          assert.deepEqual(requests,[["GET",old.published,"false"]]);
          assert.ok(await focused(),width+"px: 失敗後に同じ添付のボタンへ焦点を戻していない");
          assert.deepEqual(loading,["取得中…",true],width+"px: 取得中の状態が添付のそばで見えない");
          assert.equal(await feedback.textContent({timeout:1200}),"取得できませんでした。ボタンから再試行できます。");
          assert.equal((await viewport(feedback)).visible,true,width+"px: 失敗を添付の位置で見られない");
          assert.equal((await viewport(target)).visible,true);
          if (width===390) assert.equal(headerWhile.visible,false,"狭幅の再現条件: ヘッダーの通知が見えない");
          const checked = page.waitForResponse(reply=>attachment(new URL(reply.url())));
          const transfer = page.waitForEvent("download");
          await page.keyboard.press("Enter");
          assert.equal((await checked).status(),200);
          const file = await transfer;
          assert.equal(file.suggestedFilename(),name);
          assert.deepEqual(await fs.readFile(await file.path()),oldBytes);
          await global.filter({hasText:"を取得し、ブラウザーでダウンロードを開始しました。"}).waitFor();
          assert.equal(await feedback.textContent(),"ダウンロードを開始しました。");
          assert.equal((await viewport(feedback)).visible,true,width+"px: 成功を添付の位置で見られない");
          assert.ok(await focused(),width+"px: 成功しても焦点と表示版を保つ");
          assert.equal(page.url(),pinned);
          assert.equal(downloads,1);
          assert.deepEqual(requests,[["GET",old.published,"false"],["GET",old.published,"false"]]);
          assert.equal(await prior.locator("..").locator("[data-file-transfer]:visible").count(),0);
          assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
          await screenshot("03-success");
          const positionAfter = await viewport(target);

          // 新版が公開されても、開いたままの旧版から自動で新版の添付には差し替えない。
          const newer = await publish(document,old.sequence,newBytes,2);
          assert.notEqual(old.published,newer.published);
          const current = await api(document,200,"GET",undefined,"reader-fixture");
          assert.equal(current.id,newer.published);
          const stale = page.waitForResponse(reply=>attachment(new URL(reply.url())));
          if (touch) await target.tap();
          else await page.keyboard.press("Enter");
          const denied = await stale;
          assert.equal(denied.status(),404);
          assert.ok(!(await denied.body()).includes(newBytes));
          await page.locator("#operation-status[role=alert]").filter({hasText:"文書一覧から開き直してください"}).waitFor();
          assert.equal(await feedback.getAttribute("data-file-transfer"),"unavailable",
            "[attachment-unavailable] 再試行できる一時障害と開き直しが必要な場合を区別する");
          assert.match(await feedback.textContent(),/文書一覧から開き直してください/);
          assert.equal(page.url(),pinned);
          assert.equal(downloads,1);
          assert.deepEqual(requests,Array.from({length:3},()=>["GET",old.published,"false"]));
          observations.push({width,requests:requests.length,absentDuplicate:downloads===1,
            originalLength:oldBytes.length,staleStatus:denied.status(),focus:true,headerBefore:headerBefore.visible,
            headerWhile:headerWhile.visible,before:positionBefore.top,after:positionAfter.top});
          await page.goto(new URL("#document/"+created.id,portal).href);
          await number.filter({hasText:new RegExp("^第"+current.number+"版 · ")}).waitFor();
          assert.ok(current.number>original.number);
          assert.equal(await feedback.isVisible(),false,"旧版のダウンロード結果を新版へ持ち込まない");

          // 現行版のまま所属だけを解除し、保有していた表示から添付を取得できないことを確認する。
          await api("groups/"+project.id,200,"PUT",{...group,expected:project.generation,members:[]});
          const revoked = page.waitForResponse(reply=>attachment(new URL(reply.url())));
          await target.press("Enter");
          const deniedAfterRevocation = await revoked;
          assert.equal(deniedAfterRevocation.status(),404);
          assert.ok(!(await deniedAfterRevocation.body()).includes(newBytes));
          await feedback.filter({hasText:"文書一覧から開き直してください"}).waitFor();
          assert.equal(await feedback.getAttribute("data-file-transfer"),"unavailable");
          assert.equal(downloads,1);
          assert.deepEqual(requests,[...Array.from({length:3},()=>["GET",old.published,"false"]),
            ["GET",newer.published,"false"]],"失効後は現行版の取得を一度だけ試み、別の取得を行わない");
          assert.equal((await api(document,200,"GET")).id,newer.published,"権限を失っても公開版は変更しない");
          observations.at(-1).revokedStatus = deniedAfterRevocation.status();
          observations.at(-1).requests = requests.length;
          await screenshot("04-unavailable");
          if (screenshotsDir && width===390) {
            const id = "145-attachment-unavailable";
            if(guideCapture) await guideCapture(page,"145-attachment-unavailable",feedback);
            else {
              await feedback.scrollIntoViewIfNeeded();
              await feedback.evaluate(item=>item.style.outline="3px solid #b42318");
              await page.screenshot({path:path.join(screenshotsDir,id+".png"),animations:"disabled"});
              await feedback.evaluate(item=>item.style.removeProperty("outline"));
              screenshots.push(id);
            }
          }
        } finally {
          unblock();
        }
      } finally {
        await context.close();
      }
    }
    return {observations,screenshots};
  } finally {
    await seed.close();
  }
};

if (require.main === module) {
  (async()=> {
    const browser = await require("playwright").chromium.launch();
    try {
      const widths = process.argv.slice(3).map(Number);
      console.log(JSON.stringify(await module.exports(browser,process.argv[2],widths.length?widths:undefined)));
    } finally {
      await browser.close();
    }
  })().catch(error=>{console.error(error);process.exitCode=1;});
}
