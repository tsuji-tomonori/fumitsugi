const assert = require("node:assert/strict");
const {createHash} = require("node:crypto");
const fs = require("node:fs/promises");
const {join} = require("node:path");
const {chromium} = require("playwright");

async function measure(browser, folder, origin, filename) {
  const context = await browser.newContext({locale:"ja-JP", viewport:{width:1280,height:900}});
  const page = await context.newPage();
  const errors = [];
  page.on("pageerror",error => errors.push(error.message));
  page.setDefaultTimeout(90000);
  const node = key => page.locator("#office-"+key);
  const button = name => page.getByRole("button",{name,exact:true});
  async function create(resource,data) {
    const response = await context.request.post(origin+"api/"+resource,{data,headers:{
      Authorization:"Bearer browser-fixture","X-Test-Screen":"fixture"
    }});
    assert.equal(response.status(),201);
    return response.json();
  }
  async function waitFor(action) {
    const response = await page.waitForResponse(reply => {
      const req=reply.request();
      return reply.url().endsWith("/office") && req.method()==="POST" && req.postDataJSON().action===action;
    });
    assert.equal(response.status(),200,(await response.text()).slice(0,280));
    return response.json();
  }
  try {
    await page.addInitScript(() => localStorage.setItem("access","browser-fixture"));
    await page.route("**/*", async route => {
      const url = new URL(route.request().url());
      if (url.origin!==new URL(origin).origin) return route.abort();
      const headers={...route.request().headers()};
      if(url.pathname.startsWith("/api/")) headers["x-test-screen"]="workspace";
      return route.continue({headers});
    });
    const group=await create("groups",{name:"応答時間",kind:"プロジェクト",leaders:["browser-user"],members:[]});
    const doc=await create("documents",{project:group.id});
    await page.goto(origin+"#/workspace/"+doc.id);
    await page.getByText("Excel ブック・Word 文書を編集",{exact:true}).click();
    await page.getByText(/新規作成またはファイルの取込から/).waitFor();
    const file=join(folder,filename);
    const source=createHash("sha256").update(await fs.readFile(file)).digest("hex");
    await node("file").setInputFiles(file);
    const start=performance.now();
    const [read]=await Promise.all([waitFor("inspect"),button("形式と差分を確認").click()]);
    assert.equal(read.report.fingerprint,source);
    await node("replace").check();
    const [opened]=await Promise.all([waitFor("import"),button("取り込んで編集").click()]);
    await page.waitForFunction(() => document.querySelector("#office-status").textContent.includes("第1世代"));
    const openMs=performance.now()-start;
    const xlsx=filename.endsWith("xlsx");
    if(xlsx) {
      assert.equal(opened.view.formulas,10002);
      assert.equal(opened.view.charts,1);
    } else {
      assert.equal(opened.view.pages,100);
      assert.equal(opened.view.tables,10);
    }
    await node("auto").uncheck();
    const selected=xlsx?"A1":"2";
    await node("paper").locator('[data-office-target="'+selected+'"]').click();
    const shown=await node("paper").locator("[data-office-target]").count();
    assert.equal(shown,xlsx?160:60);
    await node("value").focus();
    const samples=await page.evaluate(async excel=>{
      const field=document.querySelector("#office-value");
      const out=[];
      for(let i=0;i<32;i++) {
        const input=(excel?"":"精算の対象 ")+String(i+2);
        const start=performance.now();
        field.value=input;
        field.dispatchEvent(new InputEvent("input",{bubbles:true,data:input,inputType:"insertText"}));
        await new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(done)));
        const elapsed=performance.now()-start;
        if(field.value!==input || document.querySelector("#office-local-state").textContent!=="未送信")
          throw new Error("入力状態が反映されていません。");
        if(i>=2) out.push(Number(elapsed.toFixed(3)));
      }
      return out;
    },xlsx);
    const saveTime=performance.now();
    const [saved]=await Promise.all([waitFor("edit"),button("変更を保存").click()]);
    await page.waitForFunction(()=>document.querySelector("#office-status").textContent.includes("第2世代"));
    assert.equal(saved.generation,2);
    assert.equal(await node("value").inputValue(),xlsx?"33":"精算の対象 33");
    const saveMs=performance.now()-saveTime;
    const reloadTime=performance.now();
    const [again]=await Promise.all([waitFor("open"),button("最新の状態を読む").click()]);
    await page.waitForFunction(()=>document.querySelector("#office-panel").dataset.saving==="false");
    assert.equal(again.generation,2);
    assert.equal(again.report.bytes,saved.report.bytes);
    const reloadMs=performance.now()-reloadTime;
    await node("region").fill(xlsx?"A9999:T10000":"850:859");
    const [tail]=await Promise.all([waitFor("open"),button("範囲を表示").click()]);
    await page.waitForFunction(()=>document.querySelector("#office-panel").dataset.saving==="false");
    if(xlsx) assert.equal(tail.view.rows.at(-1).at(-1).text,"10001");
    else assert.equal(tail.view.rows.at(-1).page,100);
    const lastShown=await node("paper").locator("[data-office-target]").count();
    assert.equal(lastShown,xlsx?40:10);
    assert.deepEqual(errors,[]);
    const p95=samples.slice().sort((a,b)=>a-b)[Math.ceil(0.95*samples.length)-1];
    return {source,shown,lastShown,open_ms:Math.round(openMs),save_ms:Math.round(saveMs),
      reload_ms:Math.round(reloadMs),saved_bytes:saved.report.bytes,
      samples,p95_ms:p95,input_target_met:samples.length>=30&&p95<=100};
  } finally {
    await context.close();
  }
}
async function main() {
  const folder=process.argv[2];
  const origin=new URL("http://127.0.0.1/");
  origin.port=process.env.FUMITSUGI_TEST_PORT;
  assert.ok(origin.port);
  const browser=await chromium.launch({headless:true});
  const results={browser:browser.version(),language:"ja-JP",viewport:[1280,900],warmup:2,utc:new Date().toISOString()};
  try {
    for(const file of ["dense.xlsx","sparse.xlsx","pages.docx"]) {
      try {
        results[file]=await measure(browser,folder,origin.href,file);
        console.log(file,results[file].p95_ms,results[file].save_ms);
      } catch(error) {
        console.error(file,error);
        results[file]={failed:true};
        process.exitCode=1;
      }
      await fs.writeFile(join(folder,"browser.json"),JSON.stringify(results,null,2)+"\n");
    }
  } finally {
    await browser.close();
  }
}
main().catch(error=>{console.error(error);process.exitCode=1;});
