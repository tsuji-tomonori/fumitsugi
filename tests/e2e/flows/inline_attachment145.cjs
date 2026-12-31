const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const path = require("node:path");
const {submitPublication} = require("./publication145.cjs");

module.exports = async function inlineAttachment(browser, portal, widths = [390, 820, 1440, 320]) {
  const base = new URL(portal);
  assert.equal(base.hostname,"127.0.0.1");
  const editor = await browser.newContext({locale:"ja-JP"});
  const evidence = process.env.FUMITSUGI_INLINE_ATTACHMENT_DIR;
  if (evidence) await fs.mkdir(evidence,{recursive:true});
  try {
    async function api(resource, status, method = "GET", data, actor = "browser-fixture") {
      const reply = await editor.request.fetch(new URL("api/" + resource,portal).href, {
        method,data,headers:{Authorization:"Bearer "+actor},
      });
      assert.equal(reply.status(),status,resource);
      return reply.json();
    }
    const group = await api("groups",201,"POST",{
      kind:"プロジェクト",name:"架空の備品棚卸",leaders:["browser-user"],members:["reader"],
    });
    const name = "棚卸 帳票.txt";
    const other = "保管メモ.txt";
    const link = "棚卸帳票を本文から取得";
    const alt = "同じ帳票";
    const relative = "./"+encodeURIComponent(name);
    const externalUrl="https://example.invalid/"+encodeURIComponent(name);
    const external = "[外部の帳票例]("+externalUrl+")";
    const unsafeExternal = "[危険な帳票例](ftp://example.invalid/"+encodeURIComponent(name)+")";
    const title = "備品点検の記録について（検証用）";
    const data = Buffer.from("LOCAL-INVENTORY-FORM-ORIGINAL\n");
    const replacement = Buffer.from("LOCAL-INVENTORY-FORM-REPLACEMENT\n");
    const note = Buffer.from("LOCAL-SECOND-ATTACHMENT\n");
    const markdown = ["# "+title,"## 背景",
      ("この節は棚卸を定期的に行う場合の作業順を説明します。\n\n").repeat(18),
      "## 帳票の取得",`[${alt}](${relative}) または [${link}](${relative}) を用います。`,
      external,unsafeExternal,("備品台帳と差分を比べてください。\n\n").repeat(9),
    ].join("\n\n");

    // ページで実際に相対リンクとファイルを取り込み、公開された同じ添付を読者として取得する。
    const input = await editor.newPage();
    await input.addInitScript(()=>localStorage.setItem("access","browser-fixture"));
    await input.goto(new URL("#/workspace",portal).href);
    await input.locator("details.create > summary").click();
    await input.locator("#project").selectOption(group.id);
    await input.getByText("文書の公開条件・閲覧範囲　上位設定を継承",{exact:true}).click();
    await input.locator("#read-mode").selectOption("申請制");
    await input.getByText("文書の公開条件・閲覧範囲　設定済み",{exact:true}).click();
    const entry = input.getByLabel("ファイルを選択",{exact:true});
    await entry.setInputFiles([
      {name:"備品点検.md",mimeType:"text/markdown",buffer:Buffer.from(markdown)},
      {name,mimeType:"text/plain",buffer:data},
      {name:other,mimeType:"text/plain",buffer:note},
    ]);
    await input.getByRole("button",{name:"取り込んで編集",exact:true}).click();
    const original = input.locator("#body");
    await original.waitFor();
    assert.ok((await original.inputValue()).includes(relative));
    assert.ok((await original.inputValue()).includes(external));
    await submitPublication(input);
    await input.getByText("公開しました。",{exact:true}).waitFor();
    const listed = await api("documents",200);
    const doc = listed.find(row=>row.title===title);
    assert.ok(doc);
    const resource = "documents/"+doc.id;
    const first = await api(resource,200,"GET",undefined,"reader-fixture");
    assert.deepEqual(first.attachments,[name,other]);
    assert.ok(first.sections[1].text.includes(relative));
    await input.close();

    const initial = new URL("#/documents/"+doc.id+"?revision="+first.id+"&section=2",portal).href;
    const fileURL = url => decodeURIComponent(url.pathname)==="/api/"+resource+"/attachments/"+name;
    const counts=[];
    for (const [index,width] of widths.entries()) {
      const touch = width<1000;
      const context = await browser.newContext({locale:"ja-JP",hasTouch:touch,isMobile:touch,
        viewport:{width,height:touch?844:900},acceptDownloads:true});
      try {
        const page = await context.newPage();
        page.setDefaultTimeout(20000);
        const unexpected=[];
        await context.route(url=>url.origin!==base.origin,async route=>{
          unexpected.push(new URL(route.request().url()).hostname);
          await route.abort();
        });
        await page.addInitScript(()=>localStorage.setItem("access","reader-fixture"));
        const requests=[];
        let downloads=0;
        page.on("download",()=>downloads++);
        page.on("request",req=>{
          const url = new URL(req.url());
          if (url.pathname.startsWith("/api/"+resource+"/attachments/")) {
            requests.push([req.method(),url.searchParams.get("workspace"),url.searchParams.get("revision"),fileURL(url)]);
          }
        });
        await page.goto(initial);
        await page.getByRole("heading",{name:title,level:1,exact:true}).waitFor();
        assert.match(await page.locator(".reader-metadata > small").first().textContent(),
          new RegExp("^第"+first.number+"版 · "));
        const section = page.locator("#read-section-2");
        const primary = section.getByRole("button",{name:link,exact:true});
        const alternate = section.getByRole("button",{name:alt,exact:true});
        const para = section.locator("p").filter({has:page.locator("button").filter({hasText:link})});
        const inlineStates = para.locator("[data-file-transfer]");
        const side = page.locator("#reader-side [aria-label='文書の添付']");
        const row = purpose => side.locator(".reader-file").filter({hasText:purpose});
        const sideButton = side.getByRole("button",{name:"添付 · "+name,exact:true});
        const sideState = row(name).locator("[data-file-transfer]");
        const otherState = row(other).locator("[data-file-transfer]");
        const global = page.locator("#operation-status");
        const focused = () => primary.evaluate(node=>window.document.activeElement===node);
        const inViewport = () => inlineStates.evaluateAll(nodes=>nodes.length===2 && nodes.every(node=>{
          const {top,bottom,left,right} = node.getBoundingClientRect();
          return bottom>top && top>=0 && bottom<=innerHeight && right>left && left>=0 && right<=innerWidth;
        }));
        async function snapshot(stage) {
          if (evidence) await page.screenshot({path:path.join(evidence,width+"-"+stage+".png"),animations:"disabled"});
        }
        async function state(phase, message) {
          assert.equal(await inlineStates.count(),2);
          assert.deepEqual(await inlineStates.allTextContents(),[message,message]);
          assert.deepEqual(await inlineStates.evaluateAll(nodes=>nodes.map(n=>n.dataset.fileTransfer)),[phase,phase]);
          assert.equal(await sideState.getAttribute("data-file-transfer"),phase);
          assert.equal(await sideState.textContent(),message);
          assert.equal(await otherState.getAttribute("data-file-transfer"),"idle");
        }
        await row(name).getByText("text/plain · "+data.length+" バイト",{exact:true}).waitFor();
        const externalLink=section.getByRole("link",{name:"外部の帳票例",exact:true});
        const confirmExternalLink=async()=>{
          await externalLink.waitFor();
          assert.equal(await externalLink.count(),1);
          assert.equal(await externalLink.getAttribute("href"),externalUrl,"[inline-external-separate-link]");
          assert.equal(await externalLink.getAttribute("target"),"_blank");
          assert.deepEqual((await externalLink.getAttribute("rel")).split(/\s+/).sort(),["noopener","noreferrer"]);
          assert.equal(await section.getByRole("button",{name:"外部の帳票例",exact:true}).count(),0);
          await section.getByText(unsafeExternal,{exact:true}).waitFor();
          assert.equal(await section.getByRole("link",{name:"危険な帳票例",exact:true}).count(),0);
          assert.equal(await section.getByRole("button",{name:"危険な帳票例",exact:true}).count(),0);
          assert.deepEqual(unexpected,[],"[inline-external-no-auto-fetch]");
        };
        await confirmExternalLink();
        const expected = ["GET","false",first.id,true];
        let release;
        const waiting = new Promise(done=>{release=done;});
        await page.route(fileURL,async route=>{
          await waiting;
          await route.fulfill({status:503,json:{detail:"検証用：一時的に取得できません。"}});
        },{times:1});
        try {
          await alternate.evaluate(node=>{node.scrollIntoView({block:"center"});node.focus({preventScroll:true});});
          await page.keyboard.press("Tab");
          assert.ok(await focused(),width+"px: Tabで本文内の添付ボタンへ到達する");
          assert.deepEqual(requests,[]);
          await snapshot("00-idle");
          await page.keyboard.press("Enter");
          await global.filter({hasText:"を取得しています…"}).waitFor();
          const busy = page.locator("button[aria-busy=true][disabled]").filter({hasText:link});
          await busy.waitFor();
          const phaseLoading = await inlineStates.evaluateAll(nodes=>nodes.map(n=>n.dataset.fileTransfer));
          const visibleWhileLoading = await inViewport();
          const busyButtons = page.locator("button[aria-busy=true][disabled]");
          const busyAliases = await busyButtons.allTextContents();
          assert.equal(await sideButton.getAttribute("aria-busy"),"true");
          assert.ok(await sideButton.isDisabled());
          assert.equal(await sideButton.locator("small").innerText(),data.length+" B");
          await snapshot("01-loading");
          await page.keyboard.press("Enter");
          const failed = page.waitForResponse(reply=>fileURL(new URL(reply.url())));
          release();
          assert.equal((await failed).status(),503);
          await page.locator("#operation-status[role=alert]").filter({hasText:"を取得できませんでした"}).waitFor();
          await snapshot("02-failure");
          assert.equal(downloads,0);
          assert.deepEqual(requests,[expected]);
          assert.ok(await focused(),width+"px: 失敗後に本文内の添付ボタンへ焦点を戻していない");
          assert.deepEqual(phaseLoading,["loading","loading"],"本文のすべての入口が同じ取得中になる");
          assert.ok(visibleWhileLoading,width+"px: 取得中を本文のリンクの位置で読める");
          assert.deepEqual(busyAliases.sort(),[link,alt,"添付 · "+name+data.length+" B"].sort());
          await state("failed","取得できませんでした。ボタンから再試行できます。");
          assert.ok(await inViewport(),width+"px: 失敗を本文のリンクの位置で読める");
          assert.ok(await sideButton.isEnabled());
          const succeeded = page.waitForResponse(reply=>fileURL(new URL(reply.url())));
          const download = page.waitForEvent("download");
          await page.keyboard.press("Enter");
          assert.equal((await succeeded).status(),200);
          const file = await download;
          assert.equal(file.suggestedFilename(),name);
          assert.deepEqual(await fs.readFile(await file.path()),data);
          await global.filter({hasText:"ブラウザーでダウンロードを開始しました。"}).waitFor();
          await state("started","ダウンロードを開始しました。");
          assert.ok(await focused());
          assert.equal(page.url(),initial);
          assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
          assert.equal(downloads,1);
          assert.ok(await inViewport(),width+"px: 開始結果を本文のリンクの位置で読める");
          await snapshot("03-started");
          if (evidence && width===390) {
            const scroll = await page.evaluate(()=>scrollY);
            await row(name).screenshot({path:path.join(evidence,"390-04-sidebar-started.png"),animations:"disabled"});
            await page.evaluate(y=>window.scrollTo(0,y),scroll);
          }
          await page.getByRole("button",{name:"原文",exact:true}).click();
          await page.locator("#reading-source").getByText(external,{exact:false}).waitFor();
          await page.locator("#reading-source").getByText(unsafeExternal,{exact:false}).waitFor();
          await page.getByRole("button",{name:"プレビュー",exact:true}).click();
          await confirmExternalLink();
          await state("started","ダウンロードを開始しました。");
          assert.deepEqual(requests,[expected,expected]);

          let membershipDenied = false;
          if (width===820) {
            const settings={kind:"プロジェクト",name:"架空の備品棚卸",leaders:["browser-user"]};
            const before=await api("groups",200);
            const current=before.find(row=>row.id===group.id);
            assert.ok(current);
            const revoked=await api("groups/"+group.id,200,"PUT",{...settings,expected:current.generation,members:[]});
            try {
              const denied=page.waitForResponse(reply=>fileURL(new URL(reply.url())));
              await primary.tap();
              const response=await denied;
              assert.equal(response.status(),404,"[tablet-inline-membership] 同じ公開版でも所属解除後の添付は取得できない");
              assert.ok(!(await response.body()).includes(data));
              await global.filter({hasText:"文書一覧から開き直してください"}).waitFor();
              await state("unavailable","この添付を取得できません。文書一覧から開き直してください。");
              assert.equal(page.url(),initial);
              assert.equal(downloads,1);
              assert.deepEqual(requests,[expected,expected,expected]);
              assert.equal((await api(resource,200)).id,first.id);
              await snapshot("05-tablet-inline-role-loss");
              membershipDenied=true;
            } finally {
              await api("groups/"+group.id,200,"PUT",{...settings,expected:revoked.generation,members:["reader"]});
            }
          }
          // 一方の状態が他方で見えても、何も取得しない。別の公開版への代替も行わない。
          if (index===widths.length-1) {
            const current = await api(resource+"?workspace=true",200);
            const updated = await api(resource+"/revisions",201,"POST",{
              expected:current.settings.sequence,title,sections:first.sections,
              attachments:[{name,data:replacement.toString("base64")},{name:other,data:note.toString("base64")}],
            });
            assert.notEqual(updated.published,first.id);
            assert.equal((await api(resource,200)).id,updated.published);
            const denied = page.waitForResponse(reply=>fileURL(new URL(reply.url())));
            if (touch) await sideButton.tap();
            else await sideButton.press("Enter");
            const refused = await denied;
            assert.equal(refused.status(),404);
            assert.ok(!(await refused.body()).includes(replacement));
            await page.locator("#operation-status[role=alert]").filter({hasText:"文書一覧から開き直してください"}).waitFor();
            await state("unavailable","この添付を取得できません。文書一覧から開き直してください。");
            assert.equal(page.url(),initial);
            assert.equal(downloads,1);
            assert.deepEqual(requests,Array(membershipDenied?4:3).fill(expected));
          }
          assert.deepEqual(unexpected,[]);
          counts.push({width,requests:requests.length,downloads,bytes:data.length,versionPinned:true,membershipDenied,externalRequests:0});
        } finally {
          release();
        }
      } finally {
        await context.close();
      }
    }
    return counts;
  } finally {
    await editor.close();
  }
};

if (require.main===module) {
  (async()=>{
    const browser = await require("playwright").chromium.launch();
    try {
      const widths=process.argv.slice(3).map(Number);
      console.log(JSON.stringify(await module.exports(browser,process.argv[2],widths.length?widths:undefined)));
    } finally {
      await browser.close();
    }
  })().catch(error=>{console.error(error);process.exitCode=1;});
}
