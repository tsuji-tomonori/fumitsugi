const { chromium } = require("playwright");
const fs = require("node:fs");
const comparison = require("./comparison.cjs")(process.env.UI_COMPARISON_DIR);
const path = require("node:path");
const screens = require("./screens.json");
const assert = require("node:assert/strict");
const {openPublication, submitPublication} = require("./flows/publication145.cjs");

(async () => {
  if(process.argv[2]==="--native-travel"){
    assert.equal(process.env.FUMITSUGI_NATIVE_SPREADSHEETS,"1");
    assert.ok(process.env.FUMITSUGI_NATIVE_TRAVEL_CASE);
    return require("./native_travel_runner.cjs");
  }
  const browser = await chromium.launch({ headless: true });
  try {
    if(process.argv[2]==="--native-lifecycle"){
      assert.equal(process.env.FUMITSUGI_NATIVE_SPREADSHEETS,"1");
      const origin="http://127.0.0.1:"+process.env.FUMITSUGI_TEST_PORT;
      const result=await require("./lifecycle.cjs").localLifecycle(browser,origin,{native:true});
      assert.equal(result.revoked,"取消済み");
      console.log(JSON.stringify({browser:"Chromium "+browser.version(),nativeLifecycle:"verified"}));
      return;
    }
    const {captureOn,captured,complete}=require("./guide_capture.cjs").createCapture("portal");
    const part=process.env.FUMITSUGI_PORTAL_PART;
    const selected=part?.split(",");
    const measured=[];
    async function scenario(name,run) {
      if(selected&&!selected.includes(name)) return;
      const before=new Set(captured),started=Date.now();
      console.log("Portal scenario",name,"start");
      await run();
      measured.push({name,images:[...captured].filter(id=>!before.has(id)),elapsed_ms:Date.now()-started});
      console.log("Portal scenario",name,"complete",measured.at(-1).elapsed_ms);
    }
    const operationPython = process.env.FUMITSUGI_BROWSER_PYTHON
      || path.resolve(process.env.VIRTUAL_ENV || ".venv", "bin/python");
    await scenario("journey", async()=>{
    await require("./privacy_control.cjs")(browser);
    const loginContext = await browser.newContext();
    const loginPage = await loginContext.newPage();
    await loginPage.goto("http://127.0.0.1:8042/#/questions");
    await loginPage.getByRole("button",{name:"社内アカウントでログイン"}).waitFor();
    await require("./flows/shared_palette116.cjs")(loginPage);
    await require("./flows/background_layers116.cjs")(loginPage);
    await comparison.take(loginPage,35,loginPage.locator(".login"));
    await captureOn(loginPage,"100-login",loginPage.getByRole("button",{name:"社内アカウントでログイン"}));
    await loginPage.getByRole("button", {name:"社内アカウントでログイン"}).click();
    await loginPage.getByRole("heading", {name:"質問",exact:true}).waitFor();
    await require("./flows/controls431.cjs")(loginPage);
    const signedCookie = (await loginContext.cookies()).find(c => c.name === "__Host-fumitsugi-session");
    assert.ok(signedCookie && signedCookie.httpOnly && signedCookie.secure);
    const secondTab = await loginContext.newPage();
    await secondTab.goto("http://127.0.0.1:8042/");
    await secondTab.getByRole("heading",{name:"文書",exact:true}).waitFor();
    await loginPage.getByRole("button",{name:"ログアウト"}).click();
    await secondTab.getByRole("heading",{name:"文継にログイン"}).waitFor();
    assert.equal((await loginContext.cookies()).some(c => c.name === "__Host-fumitsugi-session"),false);
    await loginContext.addCookies([{name:"fixture_second_account",value:"1",url:"http://127.0.0.1:8042"}]);
    await loginPage.getByRole("button",{name:"社内アカウントでログイン"}).click();
    await secondTab.locator(".workspace").waitFor();
    const who = await secondTab.evaluate(async () => {
      const response = await fetch("/api/me", {headers:{Authorization:"Bearer " + localStorage.getItem("access")}});
      return (await response.json()).subject;
    });
    assert.equal(who,"second-reader");
    await secondTab.locator(".account-name").filter({hasText:"second-reader"}).waitFor();
    await captureOn(secondTab,"100-account-switch",secondTab.locator(".account-name"));
    const separate = await browser.newPage({viewport:{width:390,height:844}});
    await separate.goto("http://127.0.0.1:8042/#/workspace");
    await separate.getByRole("heading",{name:"文継にログイン"}).waitFor();
    assert.equal((await separate.request.get("http://127.0.0.1:8042/api/documents")).status(),401);
    assert.equal(await separate.locator(".workspace").count(),0);
    await captureOn(separate,"100-login-required",separate.locator(".login"));
    await separate.close();
    await secondTab.route(url => url.pathname === "/api/me", route => route.fulfill({status:401,contentType:"application/json",body:"{}"}));
    await secondTab.reload();
    await secondTab.getByText("ログインの有効期限が切れました。再度ログインしてください。",{exact:true}).waitFor();
    await loginPage.getByRole("heading",{name:"文継にログイン"}).waitFor();
    assert.equal(await loginPage.evaluate(() => localStorage.getItem("access")),null);
    await loginContext.close();
    const expired = await browser.newPage();
    await expired.addInitScript(() => {
      localStorage.setItem("access","browser-fixture");
      const text = Response.prototype.text;
      Response.prototype.text = async function() {
        const body = await text.call(this);
        if(this.ok && this.url === location.origin + "/api/me") {
          window.receivedIdentity = JSON.parse(body).subject;
          localStorage.removeItem("access");
        }
        return body;
      };
    });
    await expired.goto("http://127.0.0.1:8042/");
    await expired.getByText("ログイン状態が変わりました。画面を開き直してください。",{exact:true}).waitFor();
    assert.equal(await expired.evaluate(() => window.receivedIdentity),"browser-user");
    assert.equal(await expired.locator(".workspace").count(),0);
    assert.equal(await expired.evaluate(() => localStorage.getItem("access")),null);
    await expired.close();
    });
    const context = await browser.newContext({locale:"ja-JP"});
    const portal = "http://127.0.0.1:"+(process.env.FUMITSUGI_TEST_PORT||"8042")+"/";
    await context.addInitScript(() => {
      const original = window.fetch.bind(window);
      // 実APIへの保存を一時停止し、応答待ちの間の再操作を確認する。
      const policySave = {armed:false,calls:0,wait:null,release:null};
      window.__policySave = policySave;
      window.fetch = (input, init) => {
        const url = new URL(input instanceof Request ? input.url : input, location.href);
        if (url.origin !== location.origin || !url.pathname.startsWith("/api/")) return original(input, init);
        const hash = location.hash;
        const screen = hash.startsWith("#document/") ? "documents" : (hash.match(/^#\/([a-z-]+)/)||[])[1] || "initial";
        const headers = new Headers(init?.headers ?? (input instanceof Request ? input.headers : {}));
        headers.set("X-Test-Screen", screen);
        const method = init?.method ?? (input instanceof Request ? input.method : "GET");
        if (policySave.armed && location.origin === "http://127.0.0.1:8042" &&
            url.pathname === "/api/approval-policy" && method.toUpperCase() === "PUT") {
          policySave.calls++;
          policySave.wait ??= new Promise(resolve => { policySave.release=resolve; });
          return policySave.wait.then(() => original(input,{...init,headers}));
        }
        return original(input, {...init,headers});
      };
    });
    let page;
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
    async function capture(id,target) { return captureOn(page,id,target); }
    const take = (id, selector) => comparison.take(page,id,page.locator(selector).first());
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
    await scenario("publication", async()=>{
    await switchActor("browser-fixture");
    await page.getByRole("heading", {name:"文書",exact:true}).waitFor();
    await capture("search", page.locator("#search"));
    await page.setViewportSize({width:1280,height:720});
    await take(16,"article");
    const theme = page.getByLabel("表示モード");
    for (const width of [320,390,768,1280,320]) {
      await page.setViewportSize({width,height:780});
      for (const mode of ["dark","light"]) {
        await theme.selectOption(mode);
        assert.equal(await page.locator("html").getAttribute("data-mode"),mode);
        assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), String(width));
      }
      assert.equal(await page.locator("#purpose").isVisible(), width > 780);
    }
    await theme.selectOption("dark");
    await page.reload();
    await page.getByRole("heading",{name:"文書",exact:true}).waitFor();
    assert.equal(await theme.inputValue(),"dark");
    await page.setViewportSize({width:1280,height:720});
    await take(17,".work-area");
    await theme.selectOption("light");
    await page.setViewportSize({width:390,height:844});
    await require("./flows/navigation116.cjs")(page,capture);
    await page.locator("#nav-toggle").focus();
    await page.keyboard.press("Enter");
    assert.equal(await page.locator("#nav-toggle").getAttribute("aria-expanded"),"true");
    await take(6,"#purpose");
    await capture("100-nav-current",page.locator("#purpose"));
    await page.keyboard.press("Tab");
    assert.equal(await page.locator(":focus").innerText(),"文書");

    await page.keyboard.press("Enter");
    await page.locator("#purpose").waitFor({state:"hidden"});
    await take(9,".guide-link");
    await page.getByRole("combobox",{name:"画面・文書・ガイドを検索"}).fill("ガイド");
    await page.getByRole("option",{name:"画面　操作ガイド"}).waitFor();
    await take(11,"#suggestions");
    await page.locator("#screen-search").press("Escape");
    assert.equal(await page.locator("#suggestions").isVisible(),false);
    const searchField = page.locator("#screen-search");
    const initialSearch = page.waitForResponse(response => new URL(response.url()).pathname === "/api/search" &&
      response.request().method() === "POST" && response.request().postDataJSON().query === "文書");
    await searchField.fill("文書");
    await page.getByRole("option",{name:"画面　文書",exact:true}).waitFor();
    await page.getByRole("option",{name:/ガイド.*文書/}).first().waitFor();
    await searchField.press("ArrowDown");
    assert.notEqual(await searchField.getAttribute("aria-activedescendant"),"candidate-0");
    await searchField.press("ArrowUp");
    assert.equal(await searchField.getAttribute("aria-activedescendant"),"candidate-0");
    assert.equal((await initialSearch).status(),200);
    const searchRetries = [];
    const captureSearchRetry = request => {
      if (new URL(request.url()).pathname === "/api/search" && request.method() === "POST") {
        searchRetries.push(request.postDataJSON().query);
      }
    };
    page.on("request", captureSearchRetry);
    try {
      await page.route("**/api/search", route => route.fulfill({status:503,body:"{}"}),{times:1});
      const rawSearch = "  一時エラー  ";
      await searchField.fill(rawSearch);
      await page.getByText("文書を取得できませんでした。入力し直してください。").waitFor();
      assert.equal(await searchField.inputValue(),rawSearch,"[header-search-503-keeps-input]");
      assert.equal(await searchField.evaluate(el => document.activeElement===el),true);
      assert.deepEqual(searchRetries,["一時エラー"]);
      const corrected = page.waitForResponse(response => new URL(response.url()).pathname === "/api/search" &&
        response.request().method() === "POST" && response.request().postDataJSON().query === "文書");
      await searchField.press("ControlOrMeta+a");
      await page.keyboard.insertText("文書");
      assert.equal((await corrected).status(),200);
      await page.getByRole("option",{name:"画面　文書",exact:true}).waitFor();
      assert.equal(await searchField.inputValue(),"文書");
      assert.deepEqual(searchRetries,["一時エラー","文書"],"[header-search-corrected-once]");
    } finally {
      page.off("request", captureSearchRetry);
    }
    let releaseSlow;
    const requestGate = new Promise(resolve => {releaseSlow = resolve;});
    const started = page.waitForRequest(req => new URL(req.url()).pathname === "/api/search");
    await page.route("**/api/search", async route => {
      await requestGate;
      await route.fulfill({json:[{document:"a".repeat(32),title:"古い候補",revision:"1"}]});
    },{times:1});
    await searchField.fill("古い");
    await started;
    await searchField.fill("該当する候補なし");
    await page.getByText("候補がありません。別の語句で検索してください。").waitFor();
    const slowResponse = page.waitForResponse(response => new URL(response.url()).pathname === "/api/search");
    releaseSlow();
    await slowResponse;
    assert.equal(await page.getByRole("option",{name:/古い候補/}).count(),0);
    await require("./flows/header_search_ime145.cjs")(page,
      field => capture("145-header-search-ime", field));
    await capture("100-guide-index",page.getByRole("heading",{name:"操作ガイド",exact:true}));
    await page.getByText("閲覧する人", {exact:true}).click();
    await page.locator("[data-step=question]").getByRole("link",{name:"質問を開く",exact:true}).click();
    await page.locator("#question").waitFor();
    const sampleRequests=[];
    const observeSample=req=>{if(new URL(req.url()).pathname==="/api/answers")sampleRequests.push(req.method());};
    page.on("request",observeSample);
    await button("質問例を入力").click();
    await page.waitForFunction(()=>document.querySelector("#question")?.value==="復旧の手順を教えてください");
    assert.deepEqual(sampleRequests,[]);
    page.off("request",observeSample);
    await page.locator("#question").fill("");

    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    await page.setViewportSize({width:1280,height:720});
    await take(19,"article .primary");
    await go("メタデータ・承認設定");
    await button("メタデータ項目を追加").click();
    const metaKey=page.locator("#field-key"), metaLabel=page.locator("#field-label"), scope=page.locator("#field-scope");
    const definitions=[];
    const metadataWrite=req=>req.method()==="PUT" && new URL(req.url()).pathname.startsWith("/api/metadata/");
    const recordMetadata=req=>{
      if (metadataWrite(req)) definitions.push([new URL(req.url()).pathname,req.postDataJSON()]);
    };
    page.on("request",recordMetadata);
    assert.equal(await metaKey.getAttribute("maxlength"),null);
    assert.equal(await metaKey.getAttribute("data-max-characters"),"63");
    assert.equal(await scope.inputValue(),"所属者");
    await metaLabel.fill("業務分類");
    for (const invalid of ["Category","category!","a".repeat(64)]) {
      await metaKey.fill("");
      await metaKey.focus();
      await page.keyboard.insertText(invalid);
      assert.equal(await metaKey.inputValue(),invalid,"[metadata-key-preserves-invalid]");
      await button("項目を保存").click();
      await page.locator("#validation").getByRole("button",{name:/項目キー/}).waitFor();
      assert.equal(await metaKey.getAttribute("aria-invalid"),"true");
      assert.ok(await metaKey.evaluate(el=>el===document.activeElement));
      assert.equal(await metaKey.inputValue(),invalid,"[metadata-key-preserves-invalid]");
      assert.deepEqual(definitions,[],"[metadata-key-before-request]");
      if(invalid==="Category") await capture("100-metadata-key-limit",metaKey);
    }
    await metaKey.fill("category");
    await scope.selectOption("所属者と上長");
    assert.equal(await metaLabel.getAttribute("maxlength"),null);
    assert.equal(await metaLabel.getAttribute("data-max-characters"),"200");
    const longMetadataLabel="区".repeat(201);
    await metaLabel.fill("");
    await metaLabel.focus();
    await page.keyboard.insertText(longMetadataLabel);
    assert.equal(await metaLabel.inputValue(),longMetadataLabel);
    await button("項目を保存").click();
    await page.locator("#validation").getByRole("button",{name:/項目名/}).waitFor();
    assert.equal(await metaLabel.getAttribute("aria-invalid"),"true");
    assert.ok(await metaLabel.evaluate(el=>el===document.activeElement));
    assert.equal(await metaLabel.inputValue(),longMetadataLabel,"[metadata-label-keeps-value]");
    assert.equal(await metaKey.inputValue(),"category");
    assert.equal(await scope.inputValue(),"所属者と上長");
    assert.deepEqual(definitions,[],"[metadata-label-before-request]");
    await capture("100-metadata-label-limit",metaLabel);
    await metaLabel.fill("業務分類");
    const createdMetadata=page.waitForResponse(r=>metadataWrite(r.request()));
    await button("項目を保存").click();
    assert.equal((await createdMetadata).status(),200);
    await button("業務分類を設定").click();
    await scope.waitFor();
    assert.equal(await metaKey.count(),0);
    assert.equal(await metaLabel.inputValue(),"業務分類");
    assert.equal(await scope.inputValue(),"所属者と上長");
    await scope.selectOption("全員");
    const changedMetadata=page.waitForResponse(r=>metadataWrite(r.request()));
    await button("項目を保存").click();
    assert.equal((await changedMetadata).status(),200);
    await button("業務分類を設定").waitFor();
    page.off("request",recordMetadata);
    assert.deepEqual(definitions,[
      ["/api/metadata/category",{label:"業務分類",visibility:"所属者と上長",expected:0}],
      ["/api/metadata/category",{label:"業務分類",visibility:"全員",expected:1}],
    ]);
    await capture("metadata", button("業務分類を設定"));
    await go("組織");
    await button("部署・プロジェクト・属性値を作成").click();
    await page.locator("#kind").selectOption("category");
    await page.locator("#name").fill("運用");
    await page.getByText("分類候補の辞書（部署・プロジェクトを除く）",{exact:true}).click();
    const dictionaryFields = {aliases:"語".repeat(200),keywords:"障害対応",exclusions:"対象外"};
    const tooManyDictionaryWords = Array.from({length:33}, (_, i) => "分類候補-" + i).join("\n");
    const dictionaryCreates = [];
    const dictionaryCreate = req => req.method() === "POST" && new URL(req.url()).pathname === "/api/groups";
    const recordDictionaryCreate = req => { if (dictionaryCreate(req)) dictionaryCreates.push(req.postDataJSON()); };
    page.on("request", recordDictionaryCreate);
    for (const [key, value] of Object.entries(dictionaryFields)) {
      const field = page.locator("#" + key);
      assert.equal(await field.getAttribute("data-max-lines"), "32", "[group-dictionary-bound] " + key);
      await field.fill(tooManyDictionaryWords);
      await button("保存").click();
      await page.locator("#" + key + "[aria-invalid=true]").waitFor();
      assert.equal(await field.inputValue(), tooManyDictionaryWords);
      assert.ok(await field.evaluate(el => el === document.activeElement));
      assert.deepEqual(dictionaryCreates, []);
      assert.equal(await field.getAttribute("data-max-line-length"), "200", "[group-dictionary-item-bound] " + key);
      const tooLong = "あ".repeat(201);
      await field.fill(tooLong);
      await button("保存").click();
      await page.locator("#validation-for-" + key).getByText("1行を200文字以内にしてください。").waitFor();
      assert.equal(await field.inputValue(), tooLong);
      assert.ok(await field.evaluate(el => el === document.activeElement));
      assert.deepEqual(dictionaryCreates, []);
      await field.fill("  " + value + "  ");
    }
    const dictionaryCreated = page.waitForResponse(r => dictionaryCreate(r.request()));
    await button("保存").click();
    assert.equal((await dictionaryCreated).ok(), true);
    await page.getByText("組織の設定を保存しました。").waitFor();
    assert.equal(dictionaryCreates.length, 1);
    for (const [key, value] of Object.entries(dictionaryFields)) assert.deepEqual(dictionaryCreates[0][key], [value]);
    await button("部署・プロジェクト・属性値を作成").click();
    const kind = page.locator("#kind");
    await kind.selectOption("category");
    await page.getByText("分類候補の辞書（部署・プロジェクトを除く）",{exact:true}).click();
    await page.locator("#aliases").fill(tooManyDictionaryWords);
    await kind.selectOption("プロジェクト");
    assert.ok(await page.locator("#aliases").isDisabled());
    await kind.selectOption("category");
    assert.equal(await page.locator("#aliases").inputValue(), tooManyDictionaryWords);
    await kind.selectOption("プロジェクト");
    await page.locator("#name").fill("開発");
    await page.locator("#leaders").fill("browser-user\nreviewer");
    const groupMemberField = page.locator("#members");
    const tooManyMembers = Array.from({length:1001}, (_, i) => "sample-member-" + i).join("\n");
    const groupCreates = [];
    const groupCreate = req => req.method() === "POST" && new URL(req.url()).pathname === "/api/groups";
    const recordGroupCreate = req => { if (groupCreate(req)) groupCreates.push(req.postDataJSON()); };
    page.on("request", recordGroupCreate);
    const groupLeadersField = page.locator("#leaders");
    const tooManyLeaders = Array.from({length:65}, (_, i) => "sample-leader-" + i).join("\n");
    assert.equal(await groupLeadersField.getAttribute("data-max-lines"), "64", "[group-leaders-bound]");
    await groupLeadersField.fill(tooManyLeaders);
    await button("保存").click();
    await page.locator("#leaders[aria-invalid=true]").waitFor();
    assert.equal(await groupLeadersField.inputValue(), tooManyLeaders);
    assert.ok(await groupLeadersField.evaluate(el => el === document.activeElement));
    assert.equal(groupCreates.length, 0);
    await groupLeadersField.fill("browser-user\nreviewer");
    for (const [key, corrected] of [["members", "writer"], ["leaders", "browser-user\nreviewer"]]) {
      const field = page.locator("#" + key);
      assert.equal(await field.getAttribute("data-max-line-length"), "200", "[group-person-item-bound] " + key);
      const tooLong = "人".repeat(201);
      await field.fill(tooLong);
      await button("保存").click();
      await page.locator("#validation-for-" + key).getByText("1行を200文字以内にしてください。").waitFor();
      assert.equal(await field.inputValue(), tooLong);
      assert.ok(await field.evaluate(el => el === document.activeElement));
      assert.equal(await page.locator("#name").inputValue(), "開発");
      assert.deepEqual(groupCreates, []);
      await field.fill(corrected);
    }
    assert.equal(await groupMemberField.getAttribute("data-max-lines"), "1000", "[group-members-bound]");
    await groupMemberField.fill(tooManyMembers);
    await button("保存").click();
    await page.locator("#members[aria-invalid=true]").waitFor();
    assert.equal(await groupMemberField.inputValue(), tooManyMembers);
    assert.ok(await groupMemberField.evaluate(el => el === document.activeElement));
    assert.equal(groupCreates.length, 0);
    await groupMemberField.fill("writer");
    const groupCreated = page.waitForResponse(r => groupCreate(r.request()));
    await button("保存").click();
    assert.equal((await groupCreated).ok(), true);
    await page.getByText("組織の設定を保存しました。").waitFor();
    await page.getByText("開発", {exact:true}).waitFor();
    page.off("request", recordGroupCreate);
    assert.deepEqual(groupCreates.map(payload => payload.members), [["writer"]]);
    assert.deepEqual(groupCreates.map(payload => payload.leaders), [["browser-user", "reviewer"]]);
    page.off("request", recordDictionaryCreate);
    assert.equal(dictionaryCreates.length, 2);
    for (const key of Object.keys(dictionaryFields)) assert.equal(Object.hasOwn(dictionaryCreates[1], key), false);
    await take(20,".entry");
    await take(31,"article");
    await capture("group", page.getByText("開発", {exact:true}));
    await require("./flows/invitation115.cjs")(page, capture);
    await page.locator(".entry").filter({hasText:"開発"}).getByRole("button",{name:"所属一覧"}).click();
    const roster=page.getByRole("table",{name:"所属一覧"});
    await roster.getByRole("row").filter({hasText:"writer"}).waitFor();
    assert.deepEqual(await roster.getByRole("columnheader").allTextContents(),["所属区分","所属先","氏名","表示名","利用者ID","役割","利用状態"]);
    const direct=roster.getByRole("row").filter({hasText:"writer"});
    assert.ok((await direct.textContent()).includes("直接"));
    assert.equal(await direct.getByRole("cell",{name:"writer",exact:true}).count(),1);
    const directCells=await direct.getByRole("cell").allTextContents();
    assert.equal(directCells.length,7);
    assert.deepEqual([directCells[0],directCells[1],directCells[4],directCells[5],directCells[6]],["直接","開発","writer","メンバー","有効"]);
    assert.ok(await roster.getByRole("columnheader").evaluateAll(cells=>cells.every(cell=>cell.scope==="col")));
    // table-scroll clips the table's outer outline; mark the visible scroll frame
    // containing this exact roster instead (the seven-column/row checks above remain).
    const rosterFrame=page.locator(".table-scroll").filter({has:roster});
    assert.equal(await rosterFrame.count(),1);
    await rosterFrame.scrollIntoViewIfNeeded();
    await capture("100-roster-identity",rosterFrame);
    await button("部署・プロジェクト・属性値を作成").click();
    await page.locator("#kind").selectOption("部署");
    await page.locator("#name").fill("移管先部署（検証）");
    await page.locator("#leaders").fill("browser-user");
    await button("保存").click();
    await page.getByText("組織の設定を保存しました。").waitFor();
    const orgGroups = () => page.evaluate(async () => {
      const res = await fetch("/api/groups", {headers:{Authorization:"Bearer " + localStorage.getItem("access")}});
      if(!res.ok) throw new Error("組織の読み戻しに失敗しました。");
      return res.json();
    });
    const orgBaseline = await orgGroups();
    const project = orgBaseline.find(group => group.name==="開発").id;
    const destination = orgBaseline.find(group => group.name==="移管先部署（検証）").id;
    const observedChanges = [];
    const observeChange = req => {
      const url = new URL(req.url());
      if(req.method()==="POST" && url.pathname.startsWith("/api/organization-changes")){
        observedChanges.push([url.pathname,req.postDataJSON()]);
      }
    };
    page.on("request", observeChange);
    const changePanel = page.getByText("組織と管理権限の変更",{exact:true});
    const destinationField = page.locator("#change-parent");
    await page.setViewportSize({width:390,height:780});
    await changePanel.click();
    await page.locator("#change-target").fill(project);
    assert.equal(await destinationField.evaluate(field => field.required && !!field.labels[0].querySelector(".required")),true,"[org-transfer-required]");
    await capture("100-org-destination-required",destinationField);
    await button("影響範囲を確認").click();
    await page.locator("#validation-for-change-parent").waitFor();
    assert.deepEqual(observedChanges,[]);
    assert.equal(await destinationField.getAttribute("aria-describedby"),"validation-for-change-parent");
    assert.equal(await destinationField.evaluate(field => document.activeElement===field),true);
    await page.locator("#change-action").selectOption("削除");
    await destinationField.waitFor({state:"hidden"});
    assert.equal(await destinationField.isDisabled(),true);
    assert.equal(await destinationField.getAttribute("aria-describedby"),null);
    assert.equal(await page.locator("#validation-for-change-parent").count(),0);
    await button("影響範囲を確認").click();
    await page.getByRole("heading",{name:"管理変更の確認"}).waitFor();
    await require("./flows/org_delete_actions116.cjs")(page, button("変更を確定"), button("変更を取り消す"));
    await button("変更を取り消す").press("Enter");
    await changePanel.waitFor();
    await changePanel.click();
    await page.locator("#change-action").selectOption("利用停止");
    await page.locator("#change-target").fill("reader");
    await button("影響範囲を確認").click();
    await page.getByText("利用停止の対象　reader",{exact:true}).waitFor();
    await require("./flows/org_delete_actions116.cjs")(page, button("変更を確定"), button("変更を取り消す"), "利用停止");
    await button("変更を取り消す").press("Enter");
    await changePanel.waitFor();
    await changePanel.click();
    await page.locator("#change-target").fill(project);
    await destinationField.selectOption(destination);
    await button("影響範囲を確認").click();
    await page.getByText("移管先　"+destination,{exact:true}).waitFor();
    const transferPreview = page.getByRole("heading",{name:"管理変更の確認"});
    await transferPreview.waitFor();
    const scopePanel = transferPreview.locator("..");
    assert.equal(await button("変更を確定").evaluate(el => el.classList.contains("danger")),false);
    assert.match(await scopePanel.innerText(), /配下組織 0件/);
    assert.match(await scopePanel.innerText(), /文書 0件/);
    await capture("org-transfer",button("変更を取り消す"));
    await button("変更を取り消す").click();
    await changePanel.waitFor();
    assert.deepEqual(observedChanges,[
      ["/api/organization-changes/preview",{action:"削除",target:project}],
      ["/api/organization-changes/preview",{action:"利用停止",target:"reader"}],
      ["/api/organization-changes/preview",{action:"移管",target:project,parent:destination}],
    ],"[org-transfer-no-mutation]");
    assert.deepEqual(await orgGroups(),orgBaseline);
    page.off("request", observeChange);
    await page.setViewportSize({width:1280,height:720});
    const rolePreview = async action => {
      await page.getByText("組織と管理権限の変更",{exact:true}).click();
      await page.locator("#change-action").selectOption(action);
      await page.locator("#change-target").fill("reader");
      await button("影響範囲を確認").click();
      await page.getByRole("heading",{name:"管理変更の確認"}).waitFor();
      await button("変更を確定").click();
      await page.getByText("管理変更を記録しました。",{exact:true}).waitFor();
    };
    await rolePreview("付与");
    const roleTab = await browser.newPage();
    await roleTab.addInitScript(() => localStorage.setItem("access","reader-fixture"));
    await roleTab.goto(portal + "#/settings");
    await roleTab.getByRole("button",{name:"メタデータ項目を追加"}).waitFor();
    await rolePreview("剥奪");
    const recheck=roleTab.waitForResponse(r=>r.url()===portal+"api/me"&&r.request().method()==="GET");
    await roleTab.reload();
    const afterRevoke=await recheck;
    assert.equal(afterRevoke.status(),200);
    assert.deepEqual(await afterRevoke.json(),{
      subject:"reader",auditor:false,admin:false,
      approval_graph_enabled:true, // portal.cjs uses the explicitly enabled synthetic graph fixture.
    });
    const noSettings=roleTab.getByText("この画面を開く権限がないか、画面が見つかりません。",{exact:true});
    await noSettings.waitFor();
    assert.equal(await roleTab.getByRole("button",{name:"メタデータ項目を追加"}).count(),0);
    await captureOn(roleTab,"94-role-revoked",noSettings);
    await roleTab.close();
    await go("編集・承認");
    await page.getByText("文書を作成",{exact:true}).click();
    await page.getByText("文書の公開条件・閲覧範囲　上位設定を継承",{exact:true}).click();
    await page.locator("#read-mode").selectOption("申請制");
    await page.locator("#access-order").fill("admin\nproject_leader");
    await take(28,"#access-order-stages");
    await page.getByText("文書の公開条件・閲覧範囲　設定済み",{exact:true}).click();
    await take(23,".create");
    const createProject=page.locator("#project");
    assert.equal(await createProject.evaluate(el=>el.required),true);
    assert.deepEqual(await createProject.locator("option").evaluateAll(options=>options.map(o=>o.value).sort()),
      orgBaseline.filter(group=>group.kind==="プロジェクト" && group.is_member).map(group=>group.id).sort());
    await createProject.selectOption(project);
    const isCreate=req=>req.method()==="POST" && new URL(req.url()).pathname==="/api/documents";
    const createPayload=[];
    const watchCreate=req=>{ if(isCreate(req)) createPayload.push(req.postDataJSON()); };
    page.on("request",watchCreate);
    const documentRoutes=page.getByText("文書の公開条件・閲覧範囲　設定済み",{exact:true});
    await documentRoutes.click();
    for (const id of ["step-order","access-order"]) {
      const field=page.locator("#"+id);
      const previous=await field.inputValue();
      const overflow=Array(33).fill("admin").join("\n");
      await field.fill(overflow);
      await button("執筆を始める").click();
      await page.locator("#"+id+'[aria-invalid="true"]').waitFor({timeout:5000});
      assert.equal(await field.getAttribute("data-max-lines"),"32","[document-route-max-lines]");
      assert.equal(await field.inputValue(),overflow,"[document-route-retains-input]");
      assert.equal(await field.evaluate(el=>document.activeElement===el),true,"[document-route-focus]");
      assert.deepEqual(createPayload,[],"[document-route-no-write]");
      await field.fill(previous);
    }
    await documentRoutes.click();
    // 合成fixtureで未送信は証明できるが、製品は実際の503の確定可否を推測してはならない。
    const rejectedCreate="合成の作成停止。保存前に拒否しました。";
    const uncertainCreate="文書作成の結果を確認できませんでした。作業版一覧をご確認ください。";
    const draftsBeforeCreate=await page.evaluate(async()=>{
      const response=await fetch("/api/documents?workspace=true",{headers:{Authorization:"Bearer "+localStorage.getItem("access")}});
      if(!response.ok)throw new Error("作業版一覧を確認できません。");
      return response.json();
    });
    let interceptedCreate=0;
    await page.route("**/api/documents",async route=>{
      if (!isCreate(route.request())) return route.fallback();
      interceptedCreate++;
      await route.fulfill({status:503,json:{detail:rejectedCreate}});
    });
    try {
      await button("執筆を始める").click();
      await page.getByText(uncertainCreate,{exact:true}).waitFor();
      assert.equal(await page.getByText(rejectedCreate,{exact:true}).count(),0);
      const afterRefusal=await page.evaluate(async()=>{
        const response=await fetch("/api/documents?workspace=true",{headers:{Authorization:"Bearer "+localStorage.getItem("access")}});
        if(!response.ok)throw new Error("作業版一覧を確認できません。");
        return response.json();
      });
      assert.deepEqual(afterRefusal,draftsBeforeCreate,"[document-project-503-no-persist]");
      assert.equal(interceptedCreate,1,"[document-project-refused-before-write]");
      assert.equal(await createProject.inputValue(),project,"[document-project-keeps-input]");
      assert.equal(await page.locator("#title").count(),0);
      const retainedSettings=page.getByText("文書の公開条件・閲覧範囲　設定済み",{exact:true});
      await retainedSettings.click();
      assert.equal(await page.locator("#read-mode").inputValue(),"申請制");
      assert.equal(await page.locator("#access-order").inputValue(),"admin\nproject_leader");
      await retainedSettings.click();
      // 作成結果不明時の再実行を取り消しても、入力と確認済みの未作成状態は変えない。
      page.once("dialog",async dialog=>{
        assert.match(dialog.message(),/前回の文書作成の結果が不明です/);
        await dialog.dismiss();
      });
      await button("執筆を始める").click();
      await page.getByText("文書作成の再実行を中止しました。入力内容を保持しています。",{exact:true}).waitFor();
      assert.equal(interceptedCreate,1,"[document-project-uncertain-cancel-no-post]");
      assert.equal(createPayload.length,1);
      assert.equal(await createProject.inputValue(),project);
    } finally {
      await page.unroute("**/api/documents");
    }
    const createdDocument=page.waitForResponse(r=>isCreate(r.request()));
    page.once("dialog",async dialog=>{
      assert.match(dialog.message(),/作業版一覧で重複がないことを確認/);
      await dialog.accept();
    });
    await button("執筆を始める").click();
    const actualCreation=await createdDocument;
    assert.equal(actualCreation.status(),201);
    assert.equal((await actualCreation.json()).project,project);
    page.off("request",watchCreate);
    const expectedCreate={project,request_access:true,access_steps:["admin","project_leader"],viewers:[],
      steps:[],auto_values:[]};
    assert.deepEqual(createPayload,[expectedCreate,expectedCreate]);
    await page.locator("#doc-metadata").selectOption({label:"運用"});
    const titleRequired=await page.locator("#title").evaluate(el=>el.required);
    assert.equal(titleRequired,true,"[title-required-dom]");
    const titleField = page.locator("#title");
    // 題名だけの必須・ARIA検証では、独立した本文契約を満たす有効な節を先に入力する。
    await page.locator("#body").fill("## 運用\n運用手順");
    assert.equal(await titleField.inputValue(),"");
    await titleField.evaluate(el => {
      const guide=document.createElement("span");
      guide.id="test-title-guide"; guide.hidden=true;
      guide.textContent="既存の入力案内";
      el.after(guide); el.setAttribute("aria-describedby",guide.id);
    });
    const invalidWrites=[];
    const invalidRequest=req=>{if(req.method()!=="GET" && new URL(req.url()).pathname.startsWith("/api/"))invalidWrites.push(req.url());};
    page.on("request",invalidRequest);
    await page.getByRole("button",{name:/^(公開申請へ|公開へ)$/}).click();
    assert.equal(await page.getByRole("dialog",{name:"公開内容を確認"}).count(),0);
    assert.ok(await titleField.evaluate(el => !el.validity.valid));
    assert.equal(await titleField.getAttribute("aria-invalid"),"true",
      "[field-validation-a11y] 入力欄を読み上げたとき未入力の状態を伝える");
    assert.equal(await titleField.getAttribute("aria-describedby"),"test-title-guide validation-for-title");
    await capture("100-title-validation-description",titleField);
    assert.equal(await page.locator("#validation-for-title").textContent(),"必須項目です。入力してください。");
    await take(21,"#validation");
    assert.equal(await page.locator("#validation button").count(),1);
    await page.locator("#validation button[data-field=title]").click();
    assert.equal(await page.locator(":focus").getAttribute("id"),"title");
    await page.locator("#title").fill("　 ");
    assert.equal(await page.locator("#validation").isVisible(),true,
      "[blank-title-remains-invalid] 空白だけでは未入力の案内を消さない");
    assert.equal(await page.locator("#validation button[data-field=title]").count(),1);
    assert.equal(await titleField.getAttribute("aria-invalid"),"true");
    await page.getByRole("button",{name:/^(公開申請へ|公開へ)$/}).click();
    assert.equal(await titleField.getAttribute("aria-describedby"),"test-title-guide validation-for-title");
    assert.equal(await page.getByRole("dialog",{name:"公開内容を確認"}).count(),0);
    assert.deepEqual(invalidWrites,[]);
    page.off("request",invalidRequest);
    await titleField.fill("運用手順");
    assert.equal(await titleField.getAttribute("data-input-pattern"),"\\S");
    assert.equal(await page.locator("#validation").isVisible(),false,"[schema-pattern-normal-title]");
    assert.equal(await titleField.getAttribute("aria-invalid"),null);
    assert.equal(await titleField.getAttribute("aria-describedby"),"test-title-guide");
    await titleField.evaluate(el => {
      el.removeAttribute("aria-describedby"); document.getElementById("test-title-guide").remove();
    });
    page.once("dialog", dialog => {assert.equal(dialog.type(),"confirm"); return dialog.dismiss();});
    await page.locator("#purpose").getByRole("link",{name:"タスク",exact:true}).click();
    assert.equal(await page.locator("#title").inputValue(),"運用手順");
    const cancelWrites=[];
    const recordCancel=req=>{if(req.method()!=="GET" && new URL(req.url()).pathname.startsWith("/api/"))cancelWrites.push(req.method());};
    page.on("request",recordCancel);
    page.once("dialog", dialog=>dialog.dismiss());
    await page.locator("[data-edit]").filter({has:page.locator("#title")}).getByRole("link",{name:"入力を中止"}).click();
    assert.equal(await page.locator("#title").inputValue(),"運用手順");
    assert.deepEqual(cancelWrites,[]);
    page.off("request",recordCancel);
    await take(30,".notice");
    await capture("title", page.locator("#title"));
    await page.locator("#doc-metadata").selectOption([]);
    await button("本文から分類候補を選択").click();
    await page.getByText("選択した候補：運用",{exact:true}).waitFor();
    assert.deepEqual(await page.locator("#doc-metadata option:checked").allTextContents(), ["運用"]);
    const previewWrites = [];
    const observeWrite = req => { if(req.method() === "POST" && /\/api\//.test(req.url())) previewWrites.push(req.url()); };
    page.on("request", observeWrite);
    await page.locator("#doc-metadata").selectOption([]);
    assert.equal(await page.locator("#doc-metadata option:checked").count(), 0);
    await page.locator("#doc-metadata").selectOption({label:"運用"});
    await page.locator("#body").fill("## 復旧\n- **確認**と`実行`\n<img src=x>");
    await page.locator("#preview").click();
    await page.locator("#preview-content li strong").waitFor();
    assert.equal(await page.locator("#preview-content li strong").innerText(),"確認");
    assert.equal(await page.locator("#preview-content code").innerText(),"実行");
    assert.equal(await page.locator("#preview-content img").count(),0);
    await page.locator("#preview-content").getByText("<img src=x>",{exact:true}).waitFor();
    assert.deepEqual(previewWrites, []);
    page.off("request", observeWrite);
    const authored = "## 復旧\n復旧には手順書を使います。\n|作業|担当|\n|---|---|\n|**確認**|当番|";
    await page.setViewportSize({width:320,height:780});
    await page.locator("#body").fill(authored.replace("当番","A".repeat(300)));
    await page.locator("#preview-content table td strong").waitFor();
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    await page.setViewportSize({width:1280,height:720});
    await page.locator("#body").fill(authored);
    await page.locator("#preview-content table td strong").waitFor();
    assert.deepEqual(await page.locator("#preview-content th").allTextContents(),["作業","担当"]);
    await page.locator("#preview-content").getByText("復旧には手順書を使います。").waitFor();
    await page.getByText("「公開へ」から確定すると、承認なしですぐに公開されます。下書き保存では公開されません。",{exact:true}).waitFor();
    await take(27,"#preview-content");
    await page.locator("#files").setInputFiles({name:"手順.txt",mimeType:"text/plain",buffer:Buffer.from("復旧手順")});
    assert.equal(await page.getByRole("button",{name:"公開へ",exact:true}).count(),1);
    await capture("preview", page.locator("#preview"));
    await page.route("**/revisions", route => route.fulfill({status:409,contentType:"application/json",body:JSON.stringify({detail:"別の更新を確認してください。"})}), {times:1});
    await submitPublication(page);
    await page.getByText("別の更新を確認してください。",{exact:true}).waitFor();
    assert.equal(await page.locator("#title").inputValue(),"運用手順");
    assert.equal(await page.locator("#body").inputValue(),authored);
    assert.equal(await page.locator("#files").evaluate(el => el.files.length),1);
    const publicationWrites=[];
    const recordPublication=req=>{
      if(req.method()==="POST" && /^\/api\/documents\/[^/]+\/revisions$/.test(new URL(req.url()).pathname))
        publicationWrites.push(req.url());
    };
    page.on("request",recordPublication);
    const confirm=await openPublication(page);
    await capture("100-publish-confirm",confirm.getByRole("button",{name:"即時公開する",exact:true}));
    const saved=page.waitForResponse(response=>response.request().method()==="POST"
      && /^\/api\/documents\/[^/]+\/revisions$/.test(new URL(response.url()).pathname));
    await confirm.getByRole("button",{name:"即時公開する",exact:true}).evaluate(node=>{node.click();node.click();});
    assert.equal((await saved).status(),201);
    await page.getByText("公開しました。").waitFor();
    assert.equal(publicationWrites.length,1,"[publish-once] 確定を連打しても成功する公開は1回だけ");
    page.off("request",recordPublication);
    await take(22,".notice");
    await go("公開通知");
    await page.getByRole("heading", {name:"公開通知",exact:true}).waitFor();
    await take(8,".bell");
    await capture("notices", page.locator(".section-links [aria-current=page]"));
    await go("文書");
    await page.locator("#purpose .space-nav").getByRole("link",{name:"開発",exact:true}).click();
    await page.waitForURL(/space=/);
    await page.getByText("スペース： 開発",{exact:true}).waitFor();
    await docLink("運用手順").waitFor();
    await capture("100-space-filter",page.getByText("スペース： 開発",{exact:true}));
    await page.locator("#purpose .primary-nav").getByRole("link",{name:"文書",exact:true}).click();
    await page.waitForURL(url=>!url.hash.includes("space="));
    await page.locator("#metadata-filter").selectOption({label:"運用"});
    await button("検索").click();
    await page.waitForURL(/tag=/);
    await capture("100-metadata-filter",page.locator("#metadata-filter"));
    await require("./flows/search_input115.cjs")(page,capture);
    await take(12,".filters");
    await take(13,"article .entry");
    for (const [id,selector] of [[1,".workspace"],[2,"#purpose"],[3,".mast"],[4,".context"],[18,".work-area"]])
      await take(id,selector);
    const filteredUrl = page.url();
    await docLink("運用手順").click();
    await page.getByRole("heading",{name:"運用手順"}).waitFor();
    await page.getByText("復旧には手順書を使います。", {exact:true}).waitFor();
    const toc = page.getByRole("navigation",{name:"文書の目次"});
    await toc.getByRole("button",{name:"復旧",exact:true}).click();
    assert.equal(await page.locator(":focus").innerText(),"§1 復旧");
    const original = page.getByRole("button",{name:"原文",exact:true});
    await original.click();
    await page.locator("#reading-source").getByText("## 復旧",{exact:false}).waitFor();
    assert.equal(await original.getAttribute("aria-pressed"),"true");
    assert.equal(await page.locator("#reading-preview").isVisible(),false);
    await toc.getByRole("button",{name:"復旧",exact:true}).click();
    assert.equal(await page.locator(":focus").getAttribute("data-source-section"),"0");
    await page.getByRole("button",{name:"プレビュー",exact:true}).click();
    await page.locator("#reading-preview table").waitFor();
    await page.locator("article h1").scrollIntoViewIfNeeded();
    await capture("145-reader-desktop");
    await page.setViewportSize({width:390,height:844});
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    await page.locator(".reading-toc summary").click();
    assert.equal(await toc.isVisible(),false);
    await page.locator(".reading-toc summary").click();
    await toc.getByRole("button",{name:"復旧",exact:true}).click();
    assert.equal(await page.locator(":focus").innerText(),"§1 復旧");
    await page.locator(".reading-toc summary").click();
    assert.equal(await toc.isVisible(),false);
    await capture("145-reader-mobile");
    await page.setViewportSize({width:1280,height:720});
    assert.deepEqual(await page.locator(".reading table td").allTextContents(),["確認","当番"]);
    await page.locator(".reading .table-scroll").focus();
    assert.ok(await page.locator(".reading .table-scroll:focus").count());
    await capture("document");
    await take(5,".detail-actions");
    await take(14,"article h1");
    await take(37,".reading");
    const downloaded = page.waitForEvent("download");
    await button("添付 · 手順.txt").click();
    assert.equal((await downloaded).suggestedFilename(),"手順.txt");
    await page.context().grantPermissions(["clipboard-read","clipboard-write"]);
    await button("文書名とリンクをコピー").click();
    await page.getByText("✓ 文書名とリンクをコピーしました。").waitFor();
    await capture("100-share-link",button("文書名とリンクをコピー"));
    await take(15,".notice");
    await button("閉じる").click();
    assert.equal(await page.getByText("✓ 文書名とリンクをコピーしました。").count(),0);
    const share = await page.evaluate(() => navigator.clipboard.readText());
    const [title, sharedUrl] = share.split("\n");
    assert.equal(title,"運用手順");
    assert.equal(sharedUrl,page.url());
    assert.match(sharedUrl, /#document\/[0-9a-f]{32}$/);
    await go("質問");
    const question = page.locator("#question");
    const answerPosts = [];
    const observeAnswer = req => {
      if (req.method()==="POST" && new URL(req.url()).pathname==="/api/answers") answerPosts.push(req.postDataJSON());
    };
    page.on("request",observeAnswer);
    const tooLongQuestion = "問".repeat(201);
    await page.evaluate(value => navigator.clipboard.writeText(value), tooLongQuestion);
    await question.focus();
    await question.press("Control+V");
    assert.equal((await question.inputValue()).length,201,"[question-preserves-over-limit]");
    assert.equal(await question.getAttribute("maxlength"),null);
    assert.equal(await question.getAttribute("data-max-characters"),"200");
    await button("根拠を調べる").click();
    await page.getByText("200文字以内で入力してください。",{exact:true}).waitFor();
    assert.equal(await question.inputValue(),tooLongQuestion,"[question-preserves-over-limit]");
    assert.equal(await page.locator("#question:focus").count(),1);
    assert.deepEqual(answerPosts,[],"[question-before-request]");
    await capture("100-public-question-limit",question);
    await question.fill("復旧");
    await capture("question", question);
    await button("根拠を調べる").click();
    await page.getByRole("heading",{name:"回答"}).waitFor();
    assert.deepEqual(answerPosts,[{query:"復旧"}]);
    page.off("request",observeAnswer);
    console.log("UI-080: 質問の201文字を保持、超過時は0送信、修正後は1送信。");
    assert.match(await page.locator("article").innerText(), /復旧には手順書を使います。/);
    await capture("answer");
    await take(33,".quote");
    const grounded = await page.getByRole("link",{name:"引用した版と節を開く"}).getAttribute("href");
    assert.match(grounded,/revision=[a-f0-9]{32}&section=1/);
    await page.getByRole("link",{name:"引用した版と節を開く"}).click();
    await page.getByRole("heading",{name:"運用手順",level:1}).waitFor();
    await page.getByText("復旧には手順書を使います。",{exact:true}).waitFor();
    await go("質問");
    await page.locator("#question").fill("xxxxxxxxxx");
    await button("根拠を調べる").click();
    await page.getByRole("heading",{name:"根拠不足",exact:true}).waitFor();
    assert.equal(await page.getByRole("link",{name:"引用した版と節を開く"}).count(),0);
    const sent = page.waitForRequest(req => req.method()==="POST" && req.url().includes("/inquiries?scope=self"));
    await button("この回答について運営に問い合わせる").click();
    assert.equal((await sent).postData(),null);
    await page.getByText("要求IDで問い合わせを受け付けました。",{exact:true}).waitFor();
    let finish;
    const gate = new Promise(resolve=>{finish=resolve;});
    await page.route("**/api/answers",async route=>{await gate; await route.fulfill({status:504,contentType:"application/json",body:JSON.stringify({detail:"応答の期限を超えました。"})});},{times:1});
    await button("根拠を調べる").click();
    try {
      await page.getByText("処理中…",{exact:true}).waitFor();
      await require("./flows/shared_palette116.cjs").pendingAnswer(page);
    } finally {
      finish();
    }
    await page.getByText("応答の期限を超えました。",{exact:true}).waitFor();
    assert.equal(await button("根拠を調べる").isEnabled(),true);
    assert.equal(await button("根拠を調べる").getAttribute("aria-busy"),null);
    assert.equal(await page.getByRole("heading",{name:"根拠不足",exact:true}).count(),0);
    await go("操作履歴");
    await button("操作の詳細").first().click();
    await page.getByRole("heading",{name:"操作の詳細"}).waitFor();
    await button("この要求IDで運営に問い合わせる").click();
    await page.getByText("要求IDで問い合わせを受け付けました。",{exact:true}).waitFor();
    async function checkMetricsTable(name,columns) {
      const table = page.getByRole("table",{name,exact:true});
      assert.equal(await table.count(),1,"[metrics-table-name] "+name);
      const headers = table.getByRole("columnheader");
      assert.deepEqual(await headers.allTextContents(),columns,"[metrics-table-columns] "+name);
      assert.ok(await headers.evaluateAll(cells=>cells.every(cell=>cell.scope==="col")),name);
    }
    await go("閲覧状況");
    await page.route("**/metrics?*", route => route.fulfill({status:503,contentType:"application/json",body:"{}"}), {times:1});
    await button("集計").click();
    await page.getByText("集計情報を取得できませんでした。もう一度集計できます。").waitFor();
    await page.route("**/metrics?*", route => route.fulfill({status:200,contentType:"application/json",body:'{"views":0}'}), {times:1});
    await button("集計").click();
    await page.getByText("取得できません",{exact:true}).first().waitFor();
    assert.deepEqual(await page.locator(".metric").allTextContents(), ["0","取得できません","取得できません"]);
    await button("集計").click();
    await page.getByRole("heading",{name:"所属別の閲覧状況"}).waitFor();
    assert.deepEqual(await page.locator(".metric").allTextContents(), ["2","1","1"]);
    await checkMetricsTable("所属別の閲覧状況",["所属","種別","閲覧者数","閲覧回数"]);
    await capture("metrics");
    await take(32,"article .metric");
    await button("直近7日").click();
    assert.ok(await page.locator("#period-start").inputValue());
    await take(26,"#period-start");
    const period = {start:await page.locator("#period-start").inputValue(),end:await page.locator("#period-end").inputValue()};
    const matchPeriod = (response, endpoint) => {
      const url = new URL(response.url());
      return response.request().method() === "GET" && endpoint.test(url.pathname) &&
        url.searchParams.get("start") === period.start && url.searchParams.get("end") === period.end;
    };
    const audit = page.waitForResponse(response => matchPeriod(response,/^\/api\/documents\/[^/]+\/audit$/));
    await button("閲覧明細").click();
    assert.ok((await audit).ok(),"表示期間の閲覧明細を取得する");
    // 比較用の画像を撮らないCIでも、描画前に次の操作を送らない。
    await page.locator("table.audit").waitFor();
    await take(24,".audit");
    const usage = page.waitForResponse(response => matchPeriod(response,/^\/api\/usage$/));
    await button("文書横断で集計").click();
    assert.ok((await usage).ok(),"明細の表示後に同じ期間を横断集計する");
    await page.getByRole("heading",{name:"文書別の利用状況"}).waitFor();
    await page.getByRole("columnheader",{name:"検索経由"}).waitFor();
    await page.getByRole("columnheader",{name:"日時（日本時間）"}).waitFor();
    await checkMetricsTable("文書別の利用状況",["文書","対象者","閲覧者","閲覧","検索経由","回答引用"]);
    await checkMetricsTable("閲覧明細",["日時（日本時間）","利用者","操作","版"]);
    const policyRead = res => new URL(res.url()).pathname === "/api/approval-policy" &&
      res.request().method() === "GET" && res.ok();
    const [initialPolicy] = await Promise.all([page.waitForResponse(policyRead), go("メタデータ・承認設定")]);
    const policySummary = page.getByText("全体の承認経路",{exact:true});
    const cancelPolicy = policySummary.locator("..").getByRole("link",{name:"入力を中止",exact:true});
    const policyWrites = [];
    const observePolicy = req => {
      if (new URL(req.url()).pathname === "/api/approval-policy" && req.method() !== "GET") policyWrites.push(req.method());
    };
    page.on("request",observePolicy);
    try {
      await policySummary.click();
      await cancelPolicy.press("Enter");
      assert.equal(await cancelPolicy.isVisible(),false,"[policy-empty-cancel]");
      assert.equal(await policySummary.evaluate(el => el === document.activeElement),true);
      await policySummary.press("Enter");
      await page.locator("#read-order").fill("department");
      page.once("dialog", dialog => dialog.accept());
      const [restoredPolicy] = await Promise.all([page.waitForResponse(policyRead),cancelPolicy.click()]);
      await cancelPolicy.waitFor({state:"hidden"});
      assert.deepEqual(await restoredPolicy.json(),await initialPolicy.json(),"[policy-unchanged]");
      assert.deepEqual(policyWrites,[],"[policy-no-write]");
    } finally {
      page.off("request",observePolicy);
    }
    await policySummary.click();
    const orders = ["#publish-order","#read-order"].map(key => page.locator(key));
    const initialOrders = await Promise.all(orders.map(order => order.inputValue()));
    const tooManyStages = "\n" + Array(33).fill("admin").join("\n\n") + "\n";
    page.on("request",observePolicy);
    try {
      for (const [index,order] of orders.entries()) {
        assert.equal(await order.getAttribute("data-max-lines"),"32");
        await order.fill(tooManyStages);
        await button("全体の経路を保存").click();
        await page.locator("#validation").getByRole("button",{name:/承認順/}).waitFor();
        assert.equal(await order.getAttribute("aria-invalid"),"true");
        assert.ok(await order.evaluate(el => el === document.activeElement));
        assert.equal(await order.inputValue(),tooManyStages,"[policy-limit-keeps-order]");
        assert.equal(await orders[1-index].inputValue(),initialOrders[1-index]);
        assert.deepEqual(policyWrites,[],"[policy-limit-no-write]");
        if(index===0) await capture("100-policy-order-limit",order);
        await order.fill(initialOrders[index]);
      }
    } finally {
      page.off("request",observePolicy);
    }
    await page.locator("#publish-order-choice").selectOption("admin");
    await page.locator("#publish-order-choice + button").click();
    const orderedSteps = value => value.split("\n").map(part => part.trim()).filter(Boolean);
    const expectedSteps = orderedSteps(await orders[0].inputValue());
    const expectedAccess = orderedSteps(await orders[1].inputValue());
    const expectedAuto = await page.locator("#auto-values").evaluate(el => Array.from(el.selectedOptions, option => option.value));
    const oldPolicy = await initialPolicy.json();
    const saveButton = button("全体の経路を保存");
    const saveTrigger = await saveButton.elementHandle();
    assert.ok(saveTrigger);
    await page.evaluate(() => { window.__policySave.armed=true; });
    page.on("request",observePolicy);
    try {
      await saveButton.click();
      await page.waitForFunction(() => window.__policySave.calls===1);
      assert.deepEqual(await saveTrigger.evaluate(el => [el.isConnected,el.disabled,el.getAttribute("aria-busy")]),
        [true,true,"true"]);
      await saveTrigger.evaluate(el => { el.click(); el.click(); });
      assert.equal(await page.evaluate(() => window.__policySave.calls),1,"[policy-single-in-flight-write]");
      assert.deepEqual(policyWrites,[]);
      const [saved] = await Promise.all([
        page.waitForResponse(response => new URL(response.url()).pathname === "/api/approval-policy" &&
          response.request().method() === "PUT"),
        page.evaluate(() => { window.__policySave.release(); }),
      ]);
      assert.equal(saved.status(),200);
      assert.deepEqual(saved.request().postDataJSON(),{
        steps:expectedSteps,access_steps:expectedAccess,auto_values:expectedAuto,expected:oldPolicy.generation,
      });
      await page.getByText("全体の承認経路を保存しました。",{exact:true}).waitFor();
      assert.deepEqual(policyWrites,["PUT"],"[policy-single-write]");
      const [refreshed] = await Promise.all([page.waitForResponse(policyRead),page.reload()]);
      const actual = await refreshed.json();
      assert.deepEqual(actual.steps,expectedSteps);
      assert.deepEqual(actual.access_steps,expectedAccess);
      assert.deepEqual(actual.auto_values,expectedAuto);
      assert.equal(actual.generation,oldPolicy.generation+1);
      assert.deepEqual(policyWrites,["PUT"]);
      console.log("UI-077: 承認順の連続操作で実PUTは1件。再読込後の承認順と版を確認。");
    } finally {
      page.off("request",observePolicy);
      await saveTrigger.dispose();
      await page.evaluate(() => {
        window.__policySave.armed=false;
        window.__policySave.release?.();
      });
    }
    await go("編集・承認");
    await docLink("運用手順").click();
    await page.locator("#title").waitFor();
    assert.equal(await page.locator("#body").inputValue(),authored);
    await page.locator("#title").fill("運用手順改訂");
    await submitPublication(page);
    await page.getByText("承認待ち（1/1段階・管理者）",{exact:true}).waitFor();
    await capture("publication-list");

    await docLink("運用手順改訂").click();
    await page.getByRole("cell",{name:"承認待ち",exact:true}).waitFor();
    assert.equal(await button("この版を承認").count(),0);
    await capture("100-self-approval-blocked", page.getByRole("cell",{name:"承認待ち",exact:true}));
    await switchActor("review-fixture");
    await go("編集・承認");
    await docLink("運用手順改訂").click();
    await page.getByText(/公開承認 .* 現在の担当：管理者 .* 承認または差戻し/).waitFor();
    await capture("approval",button("この版を承認"));
    await button("公開承認の件名とリンクをコピー").click();
    await page.getByText("✓ 承認タスクの件名とリンクをコピーしました。",{exact:true}).waitFor();
    const [publicationSubject,publicationLink] = (await page.evaluate(() => navigator.clipboard.readText())).split("\n");
    assert.equal(publicationSubject, "公開承認：運用手順改訂");
    assert.match(publicationLink, /#\/workspace\/[a-f0-9]{32}\?revision=[a-f0-9]{32}$/);
    await page.goto(publicationLink);
    await page.reload();
    await button("この版を承認").waitFor();
    await page.route("**/votes", async route => {
      const competitor = await route.fetch();
      assert.equal(competitor.status(), 200);
      await route.continue();
    }, {times:1});
    await button("この版を承認").click();
    await page.getByText("他の担当者が更新しました。最新の承認状況を表示しました。",{exact:true}).waitFor();
    await button("この版を承認").waitFor({state:"hidden"});
    await switchActor("reader-fixture");
    await page.getByText("運用手順改訂",{exact:true}).waitFor();
    await button("閲覧を申請").click();
    await page.getByRole("cell",{name:"承認待ち",exact:true}).waitFor();
    await page.getByText("承認待ち（1/2段階・管理者）",{exact:true}).waitFor();
    await button("閲覧申請を取り下げる").click();
    await page.getByText("閲覧申請を取り下げました。",{exact:true}).waitFor();
    await button("再申請").waitFor();
    await capture("94-access-withdrawn", button("再申請"));
    await button("再申請").click();
    await page.getByText("承認待ち（1/2段階・管理者）",{exact:true}).waitFor();
    await require("./flows/access_stages116.cjs")(page,"運用手順改訂");
    await capture("access-pending", page.getByRole("cell",{name:"承認待ち",exact:true}));
    await button("閲覧承認の件名とリンクをコピー").click();
    await page.getByText("✓ 承認タスクの件名とリンクをコピーしました。",{exact:true}).waitFor();
    const [taskSubject,taskLink] = (await page.evaluate(() => navigator.clipboard.readText())).split("\n");
    assert.equal(taskSubject, "閲覧承認：運用手順改訂");
    assert.match(taskLink, /#\/requests\/[a-f0-9]{64}$/);
    const taskContext = await browser.newContext();
    const taskPage = await taskContext.newPage();
    await taskPage.goto(taskLink);
    await taskPage.getByRole("heading",{name:"文継にログイン"}).waitFor();
    assert.equal(await taskPage.getByRole("heading",{name:"運用手順改訂"}).count(),0);
    await taskPage.getByRole("button",{name:"社内アカウントでログイン"}).click();
    await taskPage.getByRole("heading",{name:"運用手順改訂"}).waitFor();
    assert.equal(taskPage.url(),taskLink);
    await switchActor("review-fixture");
    await go("閲覧申請");
    await take(29,"article .panel");
    await capture("access-vote", button("閲覧を承認"));
    await require("./flows/access_stages116.cjs").reviewFocus(page,"運用手順改訂");
    await button("閲覧を承認").click();
    await page.getByText("承認待ち（2/2段階・所有プロジェクトのリーダー）",{exact:true}).waitFor();
    await switchActor("reader-fixture");
    await go("閲覧申請");
    await page.getByText("承認待ち（2/2段階・所有プロジェクトのリーダー）",{exact:true}).waitFor();
    await page.getByRole("row").filter({hasText:"管理者"}).getByText("reviewer",{exact:true}).waitFor();
    await capture("access-intermediate");
    await switchActor("browser-fixture");
    await go("閲覧申請");
    await button("閲覧を承認").click();
    await page.getByText("承認済み",{exact:true}).first().waitFor();
    await page.getByRole("row").filter({hasText:"所有プロジェクトのリーダー"}).getByText("browser-user",{exact:true}).waitFor();
    assert.equal(await page.getByText(/承認待ち（/).count(),0);
    await capture("access-approved");
    const sharedContext = await browser.newContext();
    const sharedPage = await sharedContext.newPage();
    await sharedPage.goto(sharedUrl);
    await sharedPage.getByRole("button",{name:"社内アカウントでログイン"}).click();
    await sharedPage.getByRole("heading",{level:1,name:"運用手順改訂"}).waitFor();
    assert.equal(sharedPage.url(),sharedUrl);
    await sharedPage.goto(portal+grounded);
    await sharedPage.getByText("この版の引用箇所を開けません。",{exact:true}).waitFor();
    assert.equal(await sharedPage.getByText("復旧には手順書を使います。",{exact:true}).count(),0);
    await sharedPage.goto(sharedUrl);
    await sharedPage.getByRole("heading",{level:1,name:"運用手順改訂"}).waitFor();
    await switchActor("reader-fixture");
    await docLink("運用手順改訂").click();
    await page.getByText("復旧には手順書を使います。",{exact:true}).waitFor();
    await go("操作履歴");
    await button("操作の詳細").first().click();
    await page.getByRole("heading",{level:2,name:"操作の詳細",exact:true}).waitFor();
    assert.equal(await docLink("所属組織の監査").count(),0);
    await capture("inquiry", button("この要求IDで運営に問い合わせる"));
    await page.locator("#screen-search").fill("メタデータ・承認設定");
    await page.getByText("候補がありません。別の語句で検索してください。").waitFor();
    assert.equal(await page.getByRole("option",{name:/メタデータ・承認設定/}).count(),0);
    await page.locator("#screen-search").press("Escape");
    await go("組織");
    assert.equal(await page.getByText("利用者を招待",{exact:true}).count(),0);
    assert.equal(await page.getByRole("button",{name:"所属一覧"}).count(),0);
    await switchActor("browser-fixture");
    await go("閲覧申請");
    await require("./flows/access_stages116.cjs").openRevocation(page);
    assert.equal(await button("取消を確定").getAttribute("data-intent"),"danger");
    await button("取消を確定").click();
    await page.getByText("閲覧承認を取り消しました。").waitFor();
    await capture("100-access-revoked",page.getByText("閲覧承認を取り消しました。",{exact:true}));
    await taskPage.reload();
    await taskPage.getByText("この承認タスクを開けません。",{exact:true}).waitFor();
    assert.equal(await taskPage.getByRole("heading",{name:"運用手順改訂"}).count(),0);
    assert.equal(await taskPage.getByRole("cell",{name:"取消済み"}).count(),0);
    await taskContext.close();
    await sharedPage.goto(portal+grounded);
    await sharedPage.reload();
    await sharedPage.getByText("文書が見つかりません。",{exact:true}).waitFor();
    await sharedPage.locator("#screen-search").fill("復旧");
    await sharedPage.getByText("候補がありません。別の語句で検索してください。",{exact:true}).waitFor();
    assert.equal(await sharedPage.getByRole("option",{name:/運用手順/}).count(),0);
    assert.equal(await sharedPage.getByText("復旧には手順書を使います。",{exact:true}).count(),0);
    await sharedContext.close();
    const extraTab = await context.newPage();
    await extraTab.goto(portal);
    await extraTab.getByRole("heading",{name:"文書",exact:true}).waitFor();
    await extraTab.close();
    await switchActor("reader-fixture");
    await button("閲覧を申請").waitFor();
    assert.equal(await docLink("運用手順改訂").count(),0);
    await switchActor("reader-fixture", sharedUrl);
    await page.getByText("文書が見つかりません。",{exact:true}).waitFor();
    assert.equal(await page.getByText("復旧には手順書を使います。",{exact:true}).count(),0);
    await take(7,"#purpose");
    await page.locator("#purpose a").first().focus();
    await take(25,"#purpose a:focus");
    await require("./flows/rule_review.cjs")({switchActor,currentPage:()=>page,go,capture,checkThreeValues:true,
      checkpoint:async stage=>{
        if(stage==="approved") await capture("94-rule-approved",button("観点を確認"));
        if(stage==="evaluated" || stage==="replayed") {
          await capture("94-rule-"+stage,page.locator("article .quote").filter({hasText:"復旧には手順書を使います。"}));
        }
      },
    });
    await take(34,"article .panel");
    await switchActor("browser-fixture");
    await page.locator(".account summary").click();
    await take(36,".account-card");
    await page.locator(".account summary").click();
    await page.locator("#screen-search").fill("運用");
    await page.getByRole("option",{name:"文書　運用手順改訂"}).waitFor();
    await page.getByText("文書 1件",{exact:true}).waitFor();
    await page.locator("#screen-search").fill("復旧");
    await page.getByRole("option",{name:"文書　運用手順改訂"}).waitFor();
    await take(10,"#suggestions");
    await page.locator("#screen-search").press("Escape");
    await page.goto(filteredUrl);
    await page.waitForFunction(() => document.querySelector("#metadata-filter option:checked")?.textContent === "運用");
    await docLink("運用手順改訂").click();
    await page.getByRole("heading",{name:"運用手順改訂",level:1}).waitFor();
    await page.goBack();
    await page.locator("#metadata-filter").waitFor();
    assert.equal(page.url(),filteredUrl);
    assert.equal(await page.locator("#metadata-filter option:checked").innerText(),"運用");
    await page.goForward();
    await page.getByRole("heading",{name:"運用手順改訂",level:1}).waitFor();
    await page.reload();
    await page.getByRole("heading",{name:"運用手順改訂",level:1}).waitFor();
    await docLink("一覧に戻る").click();
    await page.waitForURL(filteredUrl);
    await switchActor("editor-fixture");
    await go("編集・承認");
    await docLink("運用手順改訂").click();
    await page.locator("#title").waitFor();
    assert.equal(await page.getByRole("button",{name:/^(公開申請へ|公開へ)$/}).count(),1);
    assert.equal(await button("条件を更新").count(),0);
    await switchActor("review-fixture");
    await go("操作履歴");
    await button("自分のタスクを開く").click();
    await capture("100-task-board",page.getByRole("heading",{name:"自分のタスク",exact:true}));
    const ticket=page.locator("[data-ticket]").filter({has:button("担当する")}).first();
    await ticket.waitFor();
    const ticketId=await ticket.getAttribute("data-ticket");
    const target=()=>page.locator('[data-ticket="'+ticketId+'"]');
    await ticket.getByRole("button",{name:"担当する",exact:true}).click();
    await page.locator("#reply-"+ticketId).fill("対応を確認しました");
    await capture("100-inquiry-response", target().getByRole("button",{name:"回答を送る"}));
    await target().getByRole("button",{name:"回答を送る"}).click();
    await target().getByText("対応を確認しました").waitFor();
    await switchActor("browser-fixture");
    await go("操作履歴");
    await button("自分のタスクを開く").click();
    await target().getByRole("button",{name:"回答を確認して完了"}).click();
    await target().getByRole("heading",{name:"問い合わせ ・ 完了"}).waitFor();
    await page.reload();
    await target().getByRole("heading",{name:"問い合わせ ・ 完了"}).waitFor();
    assert.equal(await target().getByRole("button",{name:"回答を確認して完了"}).count(),0);
    await go("文書");
    await docLink("運用手順改訂").click();
    await button("お気に入りに追加").click();
    await page.getByText("お気に入りに追加しました。",{exact:true}).waitFor();
    await docLink("一覧に戻る").click();
    await docLink("最近開いた文書").click();
    await button("履歴から削除").first().click();
    await page.getByText("最近開いた文書から削除しました。",{exact:true}).waitFor();
    await docLink("お気に入り").click();
    await docLink("運用手順改訂").waitFor();
    await button("解除").waitFor();
    await capture("94-favorites", button("解除"));
    await page.locator(".filters summary").click();
    await docLink("運用手順改訂").click();
    await docLink("一覧に戻る").click();
    await button("解除").waitFor();
    assert.equal(await page.locator(".filters").evaluate(node=>node.open),false);
    await button("解除").click();
    await page.getByText("該当する文書はありません。",{exact:true}).waitFor();
    await page.route("**/api/messages", route => route.fulfill({
      status:503,contentType:"application/json",body:JSON.stringify({detail:"合成の一時停止"}),
    }), {times:1});
    await go("公開通知");
    await page.getByText("通知を読み込めませんでした。未読と要対応を確認から再試行できます。",{exact:true}).waitFor();
    assert.equal(await page.locator("#notice-count").count(),0,"[notice-unavailable-count] 未取得は0件と表示しない");
    await capture("100-notice-retry",button("未読と要対応を確認"));
    await button("未読と要対応を確認").click();
    await page.getByText(/^未読 [0-9]+件　要対応 [0-9]+件$/).and(page.locator("#notice-count")).waitFor();
    await go("文書");
    await go("公開通知");
    await page.getByText(/^未読 [0-9]+件　要対応 [0-9]+件$/).and(page.locator("#notice-count")).waitFor();
    assert.equal(await page.locator("#notice-count").getAttribute("role"),"status","[notice-count-status] 件数は読上げ対象");
    await capture("notices-auto-count",page.locator("#notice-count"));
    await go("組織");
    await require("./flows/profile_cancel116.cjs")(page);
    await button("自分のプロフィールを確認").click();
    await page.locator("#my-name").fill("検証者");
    await page.locator("#my-display").fill("編集担当");
    await button("プロフィールを保存").click();
    await page.getByText("プロフィールを更新しました。",{exact:true}).waitFor();
    assert.equal(await page.locator(".account-name-text").innerText(),"編集担当","[account-display-name] 保存した表示名を反映する");
    await button("自分のプロフィールを確認").click();
    await page.locator("#my-display").waitFor();
    assert.equal(await page.locator("#my-display").inputValue(),"編集担当");
    await capture("94-profile-saved", page.locator("#my-display"));
    });
    await scenario("editor", async()=>{
    for (const scene of await require("./rich_editor.cjs")(browser, portal, undefined, captureOn)) {
      assert.ok(Object.hasOwn(screens,scene) && !captured.has(scene),scene);
      captured.add(scene);
    }
    for (const scene of await require("./cover_reader.cjs")(browser, portal, undefined, captureOn)) {
      assert.ok(Object.hasOwn(screens,scene) && !captured.has(scene),scene);
      captured.add(scene);
    }
    comparison.verify();
    await require("./flows/reader_anchor145.cjs")(browser, portal, captureOn);
    await require("./flows/reader_reauth356.cjs")(browser, portal);
    await require("./flows/question_example113.cjs")(browser, portal);
    await require("./flows/activity119.cjs")(browser, portal,undefined,captureOn);
    await require("./flows/publication_confirm145.cjs")(browser, portal);
    await require("./flows/office454.cjs")(browser, portal, captureOn);
    await require("./flows/review_diff145.cjs")(browser, portal, captureOn);
    const boardScreens = await require("./flows/task_board_return108.cjs")(browser, portal, "build/evidence/screenshots");
    for (const id of boardScreens) {
      assert.ok(Object.hasOwn(screens, id) && !captured.has(id), id);
      captured.add(id);
    }
    const inquiryScreens = await require("./flows/inquiry_reply108.cjs")(browser, portal, "build/evidence/screenshots", captureOn);
    for (const id of inquiryScreens) {
      assert.ok(Object.hasOwn(screens, id) && !captured.has(id), id);
      captured.add(id);
    }
    await require("./flows/list_return112.cjs")(browser, portal,captureOn);
    });
    await scenario("attachments", async()=>{
    const files = await require("./flows/attachment_feedback145.cjs")(browser, portal, undefined, "build/evidence/screenshots", captureOn);
    for (const scene of files.screenshots) {
      assert.ok(Object.hasOwn(screens,scene) && !captured.has(scene),scene);
      captured.add(scene);
    }
    await require("./flows/inline_attachment145.cjs")(browser, portal);
    await require("./flows/document_guard115.cjs")(browser, portal, captureOn);
    await require("./flows/markdown_bounds115.cjs")(browser, portal);
    await require("./flows/legacy_route_bounds115.cjs")(browser, portal);
    await require("./flows/draft_feedback145.cjs")(browser, portal,captureOn);
    });
    await scenario("audit", async()=>{
    const overview = await require("./flows/usage126.cjs")(browser, portal, "build/evidence/screenshots",{
      checkpoint:async (stage,auditorPage,document)=> {
        if(stage==="after-membership-move") {
          await captureOn(auditorPage,"100-usage-after-move",auditorPage.getByRole("table",{name:"文書別の利用状況",exact:true}).locator(".."));
          return;
        }
        if(stage!=="auditor-detail") return;
        await require("./flows/usage126.cjs").auditExport(auditorPage,document,captureOn);
      }
    });
    for (const scene of overview.screenshots) {
      assert.ok(Object.hasOwn(screens,scene) && !captured.has(scene),scene);
      captured.add(scene);
    }
    await require("./flows/navigation116.cjs").accountRoles(browser,portal,captureOn);
    await require("./flows/navigation116.cjs").accountWorkRoles(browser,portal,captureOn);
    const auditScreens = await require("./flows/audit114.cjs")(browser, portal, "build/evidence/screenshots",captureOn);
    for (const scene of auditScreens) {
      assert.ok(Object.hasOwn(screens,scene) && !captured.has(scene),scene);
      captured.add(scene);
    }
    const accessScreens = await require("./flows/board_expired_access108.cjs")(browser, portal, "build/evidence/screenshots");
    for (const scene of accessScreens) {
      assert.ok(Object.hasOwn(screens,scene) && !captured.has(scene),scene);
      captured.add(scene);
    }
    const noticeScreens = await require("./flows/notice_tabs109.cjs")(browser, portal, "build/evidence/screenshots", captureOn);
    for (const scene of noticeScreens) {
      assert.ok(Object.hasOwn(screens,scene) && !captured.has(scene),scene);
      captured.add(scene);
    }
    const publicationScreens = await require("./flows/publication_control110.cjs")(browser, portal, "build/evidence/screenshots", captureOn);
    for (const scene of publicationScreens) {
      assert.ok(Object.hasOwn(screens,scene) && !captured.has(scene),scene);
      captured.add(scene);
    }
    });
    await scenario("operations", async()=>{
    await require("./flows/operation_evidence94.cjs")({portal,context,switchActor,currentPage:()=>page,go,capture});
    const operationContext = {portal,context,switchActor,currentPage:()=>page,capture,python:operationPython};
    await require("./flows/operation_edges94.cjs")(operationContext);
    await require("./flows/operation_reader94.cjs")(operationContext);
    await switchActor("browser-fixture");
    await go("組織");
    await require("./flows/group115.cjs")(page, captureOn);
    await require("./flows/profile_conflict111.cjs")(browser, portal,captureOn);
    await require("./flows/access_stages116.cjs").rejectionReason(browser, portal, captureOn);
    await require("./flows/bulletin115.cjs")(browser, portal, captureOn);
    await require("./flows/profile_input115.cjs")(browser, portal, captureOn);
    });
    await scenario("trace", async()=>{
    await require("./flows/trace99_policy.cjs")(browser, portal, captureOn);
    });
    await scenario("forms", async()=>{
    await require("./flows/approval_preview105.cjs")(browser, portal, captureOn);
    await require("./flows/collection_limits115.cjs")(browser, portal, captureOn);
    await require("./flows/editor_limits115.cjs")(browser, portal, captureOn);
    await require("./flows/dashboard_inputs115.cjs")(browser, portal, captureOn);
    await require("./flows/organization_inputs115.cjs")(browser, portal, captureOn);
    await require("./flows/approval_graph105.cjs")(browser, portal, captureOn);
    await require("./flows/approval_graph_layers105.cjs")(browser, portal, captureOn);
    const suspensionScreens = await require("./flows/suspension111.cjs")(browser, portal, "build/evidence/screenshots",captureOn);
    for (const scene of suspensionScreens) {
      assert.ok(Object.hasOwn(screens,scene) && !captured.has(scene),scene);
      captured.add(scene);
    }
    await require("./flows/form_retry115.cjs")(browser, portal, captureOn);
    await require("./flows/review_authority115.cjs")(browser, portal, captureOn);
    });
    await scenario("knowledge", async()=>{
    await require("./flows/publication_integrity100.cjs")(browser,portal,captureOn,operationPython);
    await require("./flows/authorization_gap100.cjs")(browser,portal,captureOn);
    await require("./flows/knowledge_gap100.cjs")(browser,portal,captureOn);
    const views141=await require("./flows/catalog_views141.cjs")(browser,portal,undefined,captureOn);
    assert.deepEqual(views141.map(row=>[row.width,row.view]),[[1280,"workspace"],[1280,"metrics"],[390,"workspace"],[390,"metrics"]]);
    const structuredQuotes=await require("./flows/reader_structured_quote157.cjs")(browser,portal,undefined,captureOn);
    assert.equal(structuredQuotes.length,12);
    const externalLinks=await require("./flows/reader_external_link160.cjs")(browser,portal,undefined,captureOn);
    assert.equal(externalLinks.length,2);
    const writerLinks=await require("./flows/editor_external_link166.cjs")(browser,portal,captureOn);
    assert.deepEqual(writerLinks,[1280,390]);
    const formattedLinks=await require("./flows/formatted_link196.cjs")(browser,portal,captureOn);
    assert.deepEqual(formattedLinks,[1280,390]);
    await require("./flows/share_task100.cjs")(browser,portal,captureOn,operationPython);
    });
    if (!selected) complete();
    else {
      assert.deepEqual(measured.map(row=>row.name),selected);
      const {source,port}=JSON.parse(process.env.FUMITSUGI_E2E_TRACE);
      const attempt=Number(process.env.GITHUB_RUN_ATTEMPT);
      fs.writeFileSync(process.env.FUMITSUGI_PORTAL_REPORT,JSON.stringify({source,port,attempt,nodes:measured}),{flag:"wx"});
    }
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode=1; });
