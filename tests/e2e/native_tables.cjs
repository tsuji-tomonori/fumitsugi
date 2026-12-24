const assert=require("node:assert/strict");
const { chromium }=require("playwright");

const port=process.env.FUMITSUGI_TEST_PORT || "8187";
const origin="http://127.0.0.1:"+port+"/";
const source="## 明細\n前文\n|項目|文字|数|\n|:---|---:|:---:|\n|**日本語**|001|15|\n|A\\|B|=1+2||\n\n|別表|値|\n|---|---|\n|残す|2|\n後文";
(async()=>{
  const browser=await chromium.launch({headless:true,args:["--no-sandbox"]});
  try {
    const {capture,complete}=require("./native_guide_capture.cjs").nativeCapture();
    const context=await browser.newContext({viewport:{width:1280,height:1000},locale:"ja-JP"});
    const external=[];
    const errors=[];
    await context.route("**/*",route=>{
      if (new URL(route.request().url()).origin===new URL(origin).origin) return route.continue();
      external.push(route.request().url());
      return route.abort();
    });
    const headers={Authorization:"Bearer browser-fixture"};
    async function api(path, method="GET",data) {
      const result=await context.request.fetch(origin+"api/"+path,{method,headers,data});
      assert.ok(result.ok(),path+" "+result.status()+" "+await result.text());
      return result.json();
    }
    assert.equal((await api("me")).native_spreadsheets,true,"合成環境でのみ機能を有効化");
    const group=await api("groups","POST",{kind:"プロジェクト",name:"表計算の合成テスト",leaders:["browser-user"]});
    const doc=await api("documents","POST",{project:group.id});
    const page=await context.newPage();
    page.on("pageerror",error=>{errors.push(error.message);console.error("PAGE",error)});
    page.on("console",msg=>{if(msg.type()==="error") console.error("CONSOLE",msg.text())});
    await page.addInitScript(()=>localStorage.setItem("access","browser-fixture"));
    await page.goto(origin+"#/workspace/"+doc.id);
    const button=name=>page.getByRole("button",{name,exact:true});
    const body=page.locator("#body");
    const book=()=>page.locator("#native-book").inputValue().then(JSON.parse);
    await body.fill(source,{timeout:60000});
    await page.locator("#title").fill("表計算188");
    await page.locator("#native-tools summary").click();
    await button("変換候補を更新").click();
    assert.equal(await page.locator("#native-candidate option").count(),2);
    await page.locator("#native-candidate").selectOption("0");
    await page.locator("#native-name").fill("旅費");
    await page.locator("#native-numeric").fill("3");
    await button("表計算に変換").click();
    await page.locator("#native-confirm").waitFor();
    assert.match(await page.locator("#native-confirm-preview").innerText(),/text = 001/);
    assert.match(await page.locator("#native-confirm-preview").innerText(),/text = =1\+2/);
    await capture(page,"native-convert-preview",page.locator("#native-confirm-preview"));
    await button("変換を取消").click();
    assert.equal(await body.inputValue(),source);
    assert.equal(await book(),null);
    await button("表計算に変換").click();
    await button("変換を確定").click();
    const converted=await body.inputValue();
    assert.match(converted,/<!--表計算:/);
    assert.ok(converted.includes("|別表|値|\n|---|---|\n|残す|2|"));
    assert.equal((await book()).tables.length,1);
    await button("表計算の操作を元に戻す").click();
    assert.equal(await body.inputValue(),source);
    assert.equal(await book(),null);
    await button("表計算に変換").click();
    await button("変換を確定").click();
    const native=await book(), text=await body.inputValue();
    await button("整形編集").click();
    assert.ok(await page.locator("#rich-body [data-native-marker] table").isVisible());
    assert.match(await page.locator("#rich-body [data-native-marker]").innerText(),/001/);
    await button("Markdown原文").click();
    assert.equal(await body.inputValue(),text);
    await button("Markdownを書き出す").click();
    assert.match(await page.locator("#native-export").inputValue(),/001/);
    await capture(page,"native-markdown-export",page.locator("#native-export"));
    await page.locator("#native-export-dialog").getByRole("button",{name:"閉じる"}).click();
    assert.deepEqual(await book(),native);
    const saved=page.waitForResponse(r=>r.url().endsWith("/personal-draft") && r.request().method()==="PUT");
    await button("下書きを保存").click();
    assert.equal((await saved).status(),200);
    const confirmed=(await api("documents/"+doc.id+"/personal-draft")).draft;
    assert.equal(confirmed.text,text);
    assert.equal(confirmed.spreadsheet.tables[0].id,native.tables[0].id);
    // 同じ画面から競合した書込みを試す。最新世代を自動選択してはならない。
    await api("documents/"+doc.id+"/personal-draft","PUT",{
      title:"先に保存した作業",text,expected:confirmed.expected,generation:confirmed.generation,
      spreadsheet:confirmed.spreadsheet,
    });
    // 保存後の再描画でpersonalを明示的に読み込む。
    await page.locator("#body").waitFor();
    await page.locator("#title").fill("後から保存する入力");
    const conflict=page.waitForResponse(r=>r.url().endsWith("/personal-draft") && r.request().method()==="PUT");
    await button("下書きを保存").click();
    assert.equal((await conflict).status(),409);
    assert.equal(await page.locator("#title").inputValue(),"後から保存する入力");
    assert.equal(await body.inputValue(),text);
    assert.equal((await book()).tables[0].id,native.tables[0].id);
    assert.equal((await api("documents/"+doc.id+"/personal-draft")).draft.title,"先に保存した作業");
    assert.equal(await page.getByRole("link",{name:"最新版を別タブで確認（この入力を保持）"}).getAttribute("target"),"_blank");
    await capture(page,"native-draft-conflict",page.getByRole("link",{name:"最新版を別タブで確認（この入力を保持）"}));
    // 公開側の競合も実HTTPで発生させる。
    const published = await api("documents/"+doc.id+"/revisions","POST",{
      title:"先行公開",expected:doc.sequence,sections:[{heading:"明細",text:text.split("\n").slice(1).join("\n")}],
      spreadsheet:confirmed.spreadsheet,
    });
    await button("公開へ").click();
    const publicationConflict=page.waitForResponse(r=>r.url().endsWith("/revisions") && r.request().method()==="POST");
    await button("即時公開する").click();
    assert.equal((await publicationConflict).status(),409);
    assert.equal(await page.locator("#title").inputValue(),"後から保存する入力");
    assert.equal(await body.inputValue(),text);
    assert.equal((await book()).tables[0].id,native.tables[0].id);
    const current=await api("documents/"+doc.id);
    assert.equal(current.id,published.published);
    assert.equal(current.title,"先行公開");
    const reader=await context.newPage();
    reader.on("pageerror",error=>errors.push(error.message));
    await reader.goto(origin+"#/documents/"+doc.id);
    await reader.locator(".reader-section .native-table").waitFor({timeout:60000});
    assert.match(await reader.locator(".reader-section .native-table").innerText(),/001/);
    assert.equal(await reader.locator(".reader-section .native-table").count(),1);
    assert.match(await reader.locator(".reader-section").innerText(),/残す/);
    await capture(reader,"native-reader-table",reader.locator(".reader-section .native-table"));
    const gridFlow=require("./native_grid189.cjs");
    const gridCases=[];
    for(const width of [1280,390,320])gridCases.push(await gridFlow(browser,origin,width,external,errors,capture));
    gridCases.push(...await gridFlow.permissionRestore(browser,origin,external,errors));
    for(const width of [1280,390])gridCases.push(await gridFlow.boundsSave(browser,origin,width,external,errors,capture));
    complete();
    assert.deepEqual(external,[]);
    assert.deepEqual(errors,[]);
    console.log(JSON.stringify({
      capability:"native-spreadsheet-187-189",gridCases,browser:"Chromium "+browser.version(),
      cases:["select-convert","cancel","undo","source-visual","markdown-export","personal-save",
        "personal-conflict-keeps-input","publication-conflict-keeps-input","reader-native-table"],
      http:{personalSaved:200,personalConflict:409,publicationConflict:409},
      gridObservations:{
        touchHandles:"both-ends-CDP",ime:"trusted-composition-start-and-Enter; synthetic-insertText-end",
        inlineEditor:"1280/390/320; literal/IME/cancel/pending/no-write/revoked/expand-position",revokedWrite:403,restore:"new-version-same-table-and-body"
      },externalRequests:external.length,pageErrors:errors.length
    }));
  } finally {await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1;});
