const assert = require("node:assert/strict");
const {createHash} = require("node:crypto");
const fs = require("node:fs/promises");
const {join} = require("node:path");
const {chromium} = require("playwright");
const {submitPublication} = require("../e2e/flows/publication145.cjs");

const [directory, phase] = process.argv.slice(2);
const origin = new URL("http://127.0.0.1/");
origin.port = process.env.FUMITSUGI_TEST_PORT;
assert.ok(origin.port && ["publish","return"].includes(phase));
const file = name => join(directory,name);

async function run(browser) {
  const errors = [];
  const result = {browser:browser.version(),utc:new Date().toISOString()};
  let context, page;
  const field = key => page.locator("#office-"+key);
  const cell = ref => field("paper").locator('[data-office-target="'+ref+'"]');
  const click = name => page.getByRole("button",{name,exact:true}).click();
  const ready = () => page.waitForFunction(() => document.querySelector("#office-panel")?.dataset.saving==="false");

  async function session(token) {
    if (context) await context.close();
    context = await browser.newContext({locale:"ja-JP",viewport:{width:1440,height:960}});
    page = await context.newPage();
    page.setDefaultTimeout(90000);
    page.on("pageerror",error => errors.push(error.message));
    page.on("console",message => {
      if(message.type()==="error" && /Traceback|PythonError/.test(message.text())) errors.push(message.text());
    });
    await page.addInitScript(key => {
      if(location.hostname==="127.0.0.1") localStorage.setItem("access",key);
    },token);
    await page.route("**/*",async route => {
      const url = new URL(route.request().url());
      if(url.origin!==origin.origin) {
        errors.push("external");
        return route.abort();
      }
      const headers = {...route.request().headers()};
      if(url.pathname.startsWith("/api/")) headers["x-test-screen"] = page.url().includes("#/workspace")?"workspace":"documents";
      return route.continue({headers});
    });
  }
  async function request(path,data,token="browser-fixture",status=201) {
    const response=await context.request.post(origin+"api/"+path,{
      headers:{Authorization:"Bearer "+token,"X-Test-Screen":"fixture"},data
    });
    assert.equal(response.status(),status,path);
    return response.json();
  }
  async function send(endpoint, submit, status=200, action) {
    const response = page.waitForResponse(r => r.url().endsWith("/"+endpoint) && r.request().method()==="POST"
      && (!action || r.request().postDataJSON().action===action));
    const [reply]=await Promise.all([response,submit()]);
    assert.equal(reply.status(),status,endpoint);
    const data=await reply.json();
    if(action) await ready();
    return data;
  }
  const act = (action,label) => send("office",()=>click(label),200,action);
  async function view(id,title) {
    await page.goto("about:blank");
    await page.goto(origin+"#/workspace/"+id);
    if(title) {
      await page.locator("#title").fill(title);
      await page.locator("#body").fill("## 公開\n申請した範囲を確認します。");
    }
    await page.getByText("Excel ブック・Word 文書を編集",{exact:true}).click();
    await page.waitForFunction(()=>/第\d+世代|新規作成またはファイルの取込から/.test(document.querySelector("#office-status")?.textContent||""));
    await ready();
  }
  async function load(fmt,stem) {
    await field("file").setInputFiles(file(stem+"."+fmt));
    const scan=await act("inspect","形式と差分を確認");
    assert.ok(scan.report.original && !scan.report.locked);
    await field("replace").check();
    const loaded=await act("import","取り込んで編集");
    const original = await download("取込原本を取得","latest."+fmt);
    assert.deepEqual(original,await fs.readFile(file(stem+"."+fmt)));
    assert.equal(createHash("sha256").update(original).digest("hex"),scan.report.fingerprint);
    return loaded;
  }
  async function inspectMenu(data) {
    const menu=field("operation");
    const names=await menu.locator("option").evaluateAll(items=>items.map(x=>x.value));
    assert.deepEqual(names.sort(),Object.keys(data.commands).sort());
    let fields=0;
    for(const name of names) {
      await menu.selectOption(name);
      for(const option of data.commands[name].options) {
        assert.equal(await field("option-"+option.key).count(),1,name+" "+option.key);
        fields++;
      }
    }
    return {commands:names.length,fields};
  }
  async function region(sheet,area) {
    await field("sheet").selectOption(sheet);
    await field("region").fill(area);
    const {view}=await act("open","範囲を表示");
    assert.equal(view.sheet,sheet);
  }
  async function values(...refs) {
    return Promise.all(refs.map(async ref=>(await cell(ref).innerText()).replaceAll(",","")));
  }
  async function editBook() {
    await region("明細","A1:E4");
    await cell("C4").click();
    assert.equal(await field("value").inputValue(),"3");
    await field("option-type").selectOption("number");
    await field("value").fill("4");
    await act("edit","変更を保存");
    assert.deepEqual(await values("E4"),["2000"]);
    await region("提出用","A1:B3");
    assert.deepEqual(await values("B1","B2","B3"),["7000","4000","3000"]);
    return "A1:B3";
  }
  async function editPolicy(before) {
    assert.deepEqual([before.pending,before.threads],[2,1]);
    await field("threads").locator('[data-office-kind="reply"]').first().click();
    await field("value").fill("5営業日への変更を確認しました。");
    await act("edit","変更を保存");
    await field("operation").selectOption("accept");
    await field("target").fill("*");
    const {view}=await act("edit","変更を保存");
    assert.deepEqual([view.pending,view.threads],[0,2]);
    return String(view.rows.find(row=>row.text.includes("5営業日")).target);
  }
  async function download(label,filename) {
    const [saved]=await Promise.all([page.waitForEvent("download"),click(label)]);
    await saved.saveAs(file(filename));
    assert.equal(await saved.failure(),null);
    return fs.readFile(file(filename));
  }
  async function publish(fmt,project) {
    const {id}=await request("documents",{project,steps:["person/reviewer"]});
    const book=fmt==="xlsx";
    await view(id,book?"旅費台帳":"出張規程");
    const data=await load(fmt,"source");
    assert.equal(data.generation,1);
    const menu=await inspectMenu(data);
    await field("operation").selectOption(book?"cell":"paragraph");
    const area=book?await editBook():await editPolicy(data.view);
    await field("publish-area").fill(area);
    const {preview}=await act("preview","配布内容を確認");
    await field("consent").check();
    const text=await field("preview").innerText();
    const expected=book?"合計\t7000\n営業\t4000\n開発\t3000":"出張の5営業日前までに申請します。";
    assert.ok(expected.split(/\s/).every(value=>text.includes(value)));
    const submitted=await send("revisions",()=>submitPublication(page),201);
    assert.ok(submitted.draft && !submitted.published);
    await page.getByText("公開申請しました。",{exact:true}).waitFor();

    await session("review-fixture");
    await page.goto(origin+"#/workspace/"+id);
    const reviewed=await page.locator(".office-excerpt").innerText();
    assert.equal(reviewed,expected);
    const approved=await send("votes",()=>click("この版を承認"));
    assert.equal(approved.published,submitted.draft);

    await session("reader-fixture");
    await page.goto(origin+"#/documents/"+id);
    const visible=await page.locator(".office-excerpt").innerText();
    assert.equal(visible,reviewed);
    const distributed=await download("公開範囲をダウンロード（."+fmt+"）","published."+fmt);
    const resource="documents/"+id+"/office", revision=approved.published;
    await request(resource,{action:"editable",revision},"reader-fixture",403);
    const result=await request(resource,{action:"distribution",revision},"reader-fixture",200);
    assert.deepEqual(distributed,Buffer.from(result.file.data,"base64"));

    await session("browser-fixture");
    await view(id);
    await download("この公開版の編集用ファイルを取得（."+fmt+"）","edited."+fmt);
    const original=await download("この公開版の原本を取得","untouched."+fmt);
    assert.deepEqual(original,await fs.readFile(file("source."+fmt)));
    return {id,...menu,reviewed,visible,selection:preview.selected};
  }
  async function reimport(fmt,id) {
    await view(id);
    const {view:after,generation}=await load(fmt,"returned");
    if(fmt==="xlsx") {
      await region("提出用","A1:B3");
      const amounts=await values("B1","B2","B3");
      await region("集計","B6:B15");
      const pivots=await values("B6","B15");
      assert.deepEqual(amounts,["6500","3500","3000"]);
      assert.deepEqual(pivots,["6500","6500"]);
      return {generation,amounts,pivots};
    }
    const body=await field("paper").innerText();
    assert.ok(body.includes("補足") && body.includes("5営業日") && !body.includes("3営業日"));
    const {pages,pending,threads}=after;
    assert.deepEqual([pages,pending,threads],[4,0,2]);
    return {generation,pages,pending,threads};
  }
  await session("browser-fixture");
  if(phase==="publish") {
    const group=await request("groups",{kind:"プロジェクト",name:"出張管理",leaders:["browser-user","reviewer"],members:["writer"]});
    for(const fmt of ["xlsx","docx"]) result[fmt]=await publish(fmt,group.id);
  } else {
    const initial=JSON.parse(await fs.readFile(file("publish.json"),"utf8"));
    for(const fmt of ["xlsx","docx"]) result[fmt]=await reimport(fmt,initial[fmt].id);
  }
  assert.deepEqual(errors,[]);
  await fs.writeFile(file(phase+".json"),JSON.stringify(result));
}

(async()=>{
  const browser=await chromium.launch();
  try {await run(browser)} finally {await browser.close()}
})().catch(error=>{console.error(error);process.exitCode=1});
