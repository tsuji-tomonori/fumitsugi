const assert = require("node:assert/strict");
const crypto = require("node:crypto");
const cp = require("node:child_process");
const fs = require("node:fs");
const path = require("node:path");
const [wheels, output, mode="reader"] = process.argv.slice(2);
const base = "http://127.0.0.1:" + (process.env.FUMITSUGI_TEST_PORT || "8043");
const git = (...args) => cp.execFileSync("git",args);
const sha = git("rev-parse","HEAD").toString().trim();
const dist = "packages/frontend/dist";
const sourceRoot = "packages/frontend/src/web_app";
const sources = git("ls-tree","-r","--name-only",sha,"--",sourceRoot)
  .toString().trim().split("\n").filter(file => file.endsWith(".py"));
const files = sources.map(file => path.basename(file)).sort();
const index = fs.readFileSync(dist+"/index.html","utf8");
const config = JSON.parse(fs.readFileSync(dist+"/pyscript.json","utf8"));
const lock = JSON.parse(fs.readFileSync(dist+"/vendor/pyodide/pyodide-lock.json","utf8"));
const pkgs = new Map(["coverage","sqlite3","micropip","packaging"].map(key=>[lock.packages[key].file_name,lock.packages[key].sha256]));
const excluded = {
  "index.html":"HTML構造はPythonの分母外。表示はブラウザーで検証。",
  "ui.css":"CSSはPythonの分母外。表示はブラウザーで検証。",
  "editor_contract.py":"APIスキーマから生成した定数。正本はバックエンドで検証。",
  "pyscript.json":"ビルドで生成した配布設定。Pythonの実行行ではない。",
  "vendor/puepy/":"第三者のUIランタイム。文継の業務ソースではない。",
  "vendor/pyscript/":"第三者の起動資材。文継の業務ソースではない。",
  "vendor/pyodide/":"第三者のWasmランタイム。文継の業務ソースではない。",
  "計測専用コード":"送信側のテスト専用。通常配布には追加しない。",
};
const title = "国内出張ガイド（検証用）";
const quotation = "精算は帰着後3営業日以内です。";
const digest = value => crypto.createHash("sha256").update(value).digest("hex");
const replace = (text, from, to) => { assert.equal(text.split(from).length,2); return text.replace(from,to); };

function distributionPlan() {
  assert.ok(files.length > 0 && new Set(files).size === files.length);
  const rootPython = fs.readdirSync(dist).filter(name => name.endsWith(".py")).sort();
  assert.deepEqual(rootPython, [...files,"editor_contract.py"].sort(),"配布Python在庫の不一致");
  const puepy = path.join(dist,"vendor/puepy");
  const runtime = fs.readdirSync(puepy).filter(name => name.endsWith(".py")).sort();
  const filesInConfig = Object.fromEntries([
    ...files.filter(name=>name!=="app.py").map(name=>["/"+name,"./"+name]),
    ["/editor_contract.py","./editor_contract.py"],
    ...runtime.map(name=>["/vendor/puepy/"+name,"./puepy/"+name]),
  ]);
  assert.deepEqual(config.files,filesInConfig,"配布モジュールの読込設定が不一致");
  assert.equal(config.interpreter,"/vendor/pyodide/pyodide.mjs");
  for (const name of ["index.html","ui.css"]) {
    assert.equal(digest(git("show",sha+":packages/frontend/public/"+name)),digest(fs.readFileSync(dist+"/"+name)));
  }
  return Object.fromEntries(sources.map(source=>{
    const name=path.basename(source);
    const expected=digest(git("show",sha+":"+source));
    assert.equal(expected,digest(fs.readFileSync(source)),"作業木と確定SHAの不一致: "+source);
    assert.equal(expected,digest(fs.readFileSync(dist+"/"+name)),"配布モジュールのSHA不一致: "+name);
    return [name,{source,sha256:expected}];
  }));
}

function distributionFingerprint() {
  const hashes=[];
  const visit = (directory, prefix="") => {
    for (const entry of fs.readdirSync(directory,{withFileTypes:true})) {
      const name=prefix+entry.name;
      const full=path.join(directory,entry.name);
      if (entry.isDirectory()) visit(full,name+"/");
      else {
        assert.ok(entry.isFile(),"配布にリンクまたは特殊ファイルがあります: "+name);
        hashes.push(name+" "+digest(fs.readFileSync(full)));
      }
    }
  };
  visit(dist);
  return digest(hashes.sort().join("\n"));
}

const readerRequired = ["app.py","reader.py","reader_ai.py","reader_state.py","navigation.py","session.py","ui.py"];
const editorRequired = ["app.py","rich_editor.py","workspace.py","session.py","ui.py"];

function checkedReport(report, plan, required=readerRequired) {
  assert.deepEqual(report.source_hashes,Object.fromEntries(Object.entries(plan).map(([name,entry])=>[name,entry.sha256])),"ブラウザー実配布のSHA不一致");
  assert.ok(report.measured_before_touch.length>0);
  assert.equal(new Set(report.measured_before_touch).size,report.measured_before_touch.length);
  assert.ok(report.measured_before_touch.every(name=>plan[name]),"対象外のブラウザートレース");
  assert.equal(report.runtime,lock.info.python);
  assert.equal(report.platform,"emscripten");
  assert.equal(report.coverage_version,lock.packages.coverage.version);
  assert.equal(report.coverage.meta.branch_coverage,true);
  const expected = files.slice().sort();
  const actual = Object.keys(report.coverage.files).sort();
  assert.deepEqual(actual,expected,"計測在庫の欠落または重複");
  for (const data of Object.values(report.coverage.files)) {
    const s = data.summary;
    for (const [n,d] of [[s.covered_lines,s.num_statements],[s.covered_branches,s.num_branches]]) {
      assert.ok(Number.isInteger(n) && Number.isInteger(d) && n>=0 && n<=d);
    }
    assert.equal(s.covered_lines + s.missing_lines, s.num_statements);
    assert.equal(s.covered_branches + s.missing_branches, s.num_branches);
    assert.equal(s.missing_lines, data.missing_lines.length);
    assert.equal(s.missing_branches, data.missing_branches.length);
    for (const key of ["executed_lines","missing_lines","excluded_lines"]) {
      assert.ok(data[key].every(line=>Number.isInteger(line) && line>0));
    }
    for (const key of ["executed_branches","missing_branches"]) {
      assert.ok(data[key].every(pair=>pair.length===2 && pair.every(Number.isInteger)));
    }
  }
  for (const source of required) {
    assert.ok(report.measured_before_touch.includes(source),source+" runtime trace");
    assert.ok(report.coverage.files[source].summary.covered_lines>0);
    assert.ok(report.coverage.files[source].summary.covered_branches>0);
  }
}

const readerSteps = {
    "reader.py": [['t.span(doc["status"],',"公開ラベル"],['t.small(f"第{doc[',"版の表示"],
      ["preview.hidden = is_original","原文とプレビューの切替"]],
    "reader_ai.py": [['await asyncio.wait_for(request("answers",',"質問のJSON送信"],
      ["if not await visit(target, citation=True):","引用した版と節への移動"],
      ["t.mark(text[lead:last],","引用の強調表示"]],
};
const editorSteps = {
  saved:{
    "rich_editor.py":[["document.execCommand(action, False,", "太字・マーカー"],
      ["self.apply(self.history[target], rebuild=True, remember=False)", "元に戻す・やり直す"]],
    "workspace.py":[[' + "/personal-draft", "PUT", body)',"下書きの保存"]],
  },
  restored:{
    "workspace.py":[["state.update(use_personal=True, dirty=True)", "自分の作業を読み込む"]],
    "rich_editor.py":[["self.apply(markdown, rebuild=True)", "復元後の整形編集"]],
  },
};

function verifyFlowTrace(plan, report, steps) {
  return Object.fromEntries(Object.entries(steps).flatMap(([name,expressions])=>{
    const lines=git("show",sha+":"+plan[name].source).toString().split("\n");
    return expressions.map(([fragment,label])=>{
      const matches=lines.flatMap((text,index)=>text.includes(fragment)?[index+1]:[]);
      assert.equal(matches.length,1,label+" のソース位置が一意ではない");
      assert.ok(report.coverage.files[name].executed_lines.includes(matches[0]),label+" の計測がない");
      return [label,{source:plan[name].source,line:matches[0]}];
    });
  }));
}

async function isolate(context, measured, external) {
  await context.route("**/*", route=>{
    const url = new URL(route.request().url());
    if (url.origin!==base) { external.push(url.origin); return route.abort(); }
    if (measured && url.pathname==="/") {
      return route.fulfill({contentType:"text/html; charset=utf-8",body:replace(index,'src="/app.py"','src="/_coverage_boot.py"')});
    }
    if (measured && url.pathname==="/pyscript.json") {
      return route.fulfill({json:{...config,packages:["coverage"],files:{...config.files,
        "/app.py":"./app.py","/_coverage_sources.json":"./_coverage_sources.json",
      }}});
    }
    if (measured && url.pathname==="/_coverage_sources.json") return route.fulfill({json:files});
    if (measured && url.pathname==="/_coverage_boot.py") return route.fulfill({contentType:"text/plain; charset=utf-8",body:fs.readFileSync(path.join(__dirname,"frontend_coverage_boot.py"),"utf8")});
    const name=path.basename(url.pathname);
    if (measured && pkgs.has(name)) {
      const data=fs.readFileSync(path.join(wheels,name));
      assert.equal(digest(data),pkgs.get(name));
      return route.fulfill({contentType:"application/octet-stream",body:data});
    }
    return route.continue();
  });
}

async function editorFlow(browser, measured) {
  const {measureDesktop}=require("../../../tests/e2e/flows/editor_history145.cjs");
  const reports={};
  const external=[], errors=[];
  const observations=await measureDesktop(browser,base+"/",{
    prepare:async (context,page)=>{
      await isolate(context,measured,external);
      page.on("pageerror",()=>errors.push("pageerror"));
    },
    checkpoint:async (phase,page)=>{
      if (measured) {
        assert.ok(!Object.hasOwn(reports,phase),"同じ局面の重複計測");
        reports[phase]=JSON.parse(await page.evaluate(()=>window.fumiCoverageReport()));
      }
    },
  });
  assert.deepEqual(external,[],"外部のブラウザー通信を検出");
  assert.deepEqual(errors,[],"ブラウザーで実行例外を検出");
  assert.equal(observations.length,1,"計測する編集導線の件数が不一致");
  return {observations,reports};
}

function verifyEditorReports(reports, plan) {
  assert.deepEqual(Object.keys(reports),["saved","restored"],"保存・復元局面の計測が不足または重複");
  for (const [phase,report] of Object.entries(reports)) {
    checkedReport(report,plan,editorRequired);
    verifyFlowTrace(plan,report,editorSteps[phase]);
  }
}

async function flow(browser, measured) {
  const context = await browser.newContext({locale:"ja-JP", viewport:{width:1440,height:900}});
  const external = [];
  const warnings = [];
  try {
    await isolate(context,measured,external);

    const headers = {Authorization:"Bearer editor-fixture"};
    async function post(route, data) {
      const response=await context.request.post(base+"/api/"+route,{headers,data});
      assert.equal(response.status(),201,route);
      return response.json();
    }
    const project=await post("groups",{kind:"プロジェクト",name:"ブラウザー専用計測の検証用",leaders:["writer"],members:[]});
    const document=await post("documents",{project:project.id,steps:[]});
    const revision=await post("documents/"+document.id+"/revisions",{
      title, expected:document.sequence,sections:[{heading:"精算期限",text:quotation}],
    });

    await context.addInitScript(() => localStorage.setItem("access","reader-fixture"));
    const page=await context.newPage();
    page.on("pageerror", e=>warnings.push(String(e).split("\n").slice(-4).join("\n")));
    page.setDefaultTimeout(18000);
    await page.goto(base+"/#document/"+document.id);
    await page.getByRole("heading",{name:title,level:1,exact:true}).waitFor();
    console.log(measured?"instrumented":"baseline", "reader loaded");
    await page.locator(".reader-metadata").getByText("公開済み",{exact:true}).waitFor();
    await page.locator(".reader-metadata").getByText(new RegExp("^第"+revision.sequence+"版")).waitFor();
    await page.locator("#view-source").click();
    await page.locator("#reading-source").waitFor();
    await page.locator("#view-preview").click();
    await page.locator("#reading-preview").getByText(quotation,{exact:true}).waitFor();
    console.log(measured?"instrumented":"baseline", "view modes verified");

    const panel=page.locator(".reader-ai");
    await panel.locator("summary").click();
    await panel.getByRole("textbox",{name:"質問を入力"}).fill("精算");
    const pending=page.waitForResponse(result=>new URL(result.url()).pathname==="/api/answers");
    await panel.getByRole("button",{name:"質問する",exact:true}).click();
    const response=await pending;
    assert.equal(response.status(),200);
    assert.deepEqual(response.request().postDataJSON(),{query:"精算",document:document.id});
    const answer=await response.json();
    assert.equal(answer.answer,quotation);
    assert.deepEqual(answer.citations.map(hit=>[hit.document,hit.revision,hit.section]),[[document.id,revision.published,1]]);
    await panel.getByRole("button",{name:"引用した版と節を開く",exact:true}).click();
    await page.waitForURL(new RegExp("revision="+revision.published+"&section=1$"));
    await panel.getByText("参照元："+title+" · 第"+revision.sequence+"版 · §1 精算期限",{exact:true}).waitFor();
    await page.locator("#read-section-1 mark").getByText(quotation,{exact:true}).waitFor();
    assert.equal(await page.locator(":focus").getAttribute("id"),"read-section-1");
    console.log(measured?"instrumented":"baseline", "citation and focus verified");
    assert.deepEqual(external,[]);
    assert.deepEqual(warnings,[]);
    if (measured) return JSON.parse(await page.evaluate(()=>window.fumiCoverageReport()));
    return null;
  } catch(error) {
    console.error("browser errors",warnings,"blocked external count",external.length);
    throw error;
  } finally {
    await context.close();
  }
}

function checkRejectedReports(report, plan, required, source) {
  const controls=[
    ["missing-file",r=>delete r.coverage.files[source]],
    ["extra-file",r=>r.coverage.files["untracked.py"]=r.coverage.files[source]],
    ["missing-line-count",r=>delete r.coverage.files[source].summary.covered_lines],
    ["missing-branch-count",r=>delete r.coverage.files[source].summary.covered_branches],
    ["without-arcs",r=>r.coverage.meta.branch_coverage=false],
    ["different-source",r=>r.source_hashes[source]="0".repeat(64)],
    ["no-trace",r=>r.measured_before_touch=[]],
  ];
  for (const [label,corrupt] of controls) {
    const invalid=structuredClone(report);
    corrupt(invalid);
    assert.throws(()=>checkedReport(invalid,plan,required),assert.AssertionError,label);
  }
  return controls.map(([label])=>label);
}

function traceReceipt(report, plan, steps) {
  const {files,totals}=report.coverage;
  const totalsByFiles=Object.fromEntries(["num_statements","num_branches","covered_lines","covered_branches"].map(
    metric=>[metric,Object.values(files).reduce((sum,row)=>sum+row.summary[metric],0)]
  ));
  for (const [key,total] of Object.entries(totalsByFiles)) assert.equal(total,totals[key]);
  return {
    runtime:report.runtime, platform:report.platform, coverage_version:report.coverage_version, trace_core:report.trace_core,
    totals:totalsByFiles, measured:report.measured_before_touch,
    flow_trace:verifyFlowTrace(plan,report,steps),
    files:Object.fromEntries(Object.entries(files).sort().map(([name,row])=>[name,{
      covered_lines:row.summary.covered_lines, num_statements:row.summary.num_statements,
      covered_branches:row.summary.covered_branches, num_branches:row.summary.num_branches,
      executed_lines:row.executed_lines,
    }])),
  };
}

(async()=>{
  assert.ok(wheels && output,"node frontend_browser_coverage.cjs <pinned-wheel-directory> <new-receipt.json> [reader|editor-history]");
  assert.ok(["reader","editor-history"].includes(mode),"計測する導線が不明");
  assert.ok(!fs.existsSync(output),"計測結果の保存先は新規ファイルを指定してください。");
  const plan=distributionPlan();
  const distribution=distributionFingerprint();
  const {chromium}=require("playwright");
  const browser=await chromium.launch({headless:true,executablePath:process.env.CHROMIUM_PATH});
  try {
    const common={
      sha, distribution, browser:browser.version(),
      production_gate:"not evaluated", standard_build_unchanged:true, external_browser_requests:0,
      source_inventory:plan, excluded,
    };
    let evidence;
    if (mode==="editor-history") {
      const baseline=await editorFlow(browser,false);
      const measured=await editorFlow(browser,true);
      assert.deepEqual(baseline.observations,measured.observations,"通常版と測定版で実測結果が不一致");
      verifyEditorReports(measured.reports,plan);
      for (const phase of ["saved","restored"]) {
        const incomplete={...measured.reports};
        delete incomplete[phase];
        assert.throws(()=>verifyEditorReports(incomplete,plan),/保存・復元局面の計測/);
      }
      evidence={
        ...common, scope:"local synthetic / desktop editor history / save and reload",
        observations:measured.observations, aggregation:"none / separate browser lifetimes",
        phases:Object.fromEntries(Object.entries(measured.reports).map(([phase,report])=>[phase,{
          ...traceReceipt(report,plan,editorSteps[phase]),
          rejected:checkRejectedReports(report,plan,editorRequired,"rich_editor.py"),
        }])),
        rejected:["missing-saved","missing-restored"],
      };
      console.log(sha, Object.fromEntries(Object.entries(evidence.phases).map(([phase,r])=>[phase,r.totals])));
    } else {
      await flow(browser,false);
      const report=await flow(browser,true);
      checkedReport(report,plan);
      evidence={
        ...common, scope:"local synthetic / reader / public badge and current edition / source and preview / exact citation",
        ...traceReceipt(report,plan,readerSteps),
        rejected:checkRejectedReports(report,plan,readerRequired,"reader_ai.py"),
      };
      console.log(sha, report.runtime, report.coverage_version, evidence.totals);
    }
    assert.equal(distributionFingerprint(),distribution,"計測後に通常配布が変わりました。");
    fs.writeFileSync(output,JSON.stringify(evidence,null,2)+"\n",{flag:"wx"});
  } finally {
    await browser.close();
  }
})().catch(e=>{console.error(e.message); process.exitCode=1;});
