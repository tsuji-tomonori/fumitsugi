const assert = require("node:assert/strict");
const crypto = require("node:crypto");
const cp = require("node:child_process");
const fs = require("node:fs");
const path = require("node:path");
const [wheels, output, mode="reader"] = require.main === module ? process.argv.slice(2) : [process.env.FUMITSUGI_NATIVE_COVERAGE_WHEELS];
const base = "http://127.0.0.1:" + (process.env.FUMITSUGI_TEST_PORT || "8043");
const git = (...args) => cp.execFileSync("git",args);
const sha = git("rev-parse","HEAD").toString().trim();
const dist = "packages/frontend/dist";
const sourceRoot = "packages/frontend/src/web_app";
const sources = git("ls-tree","-r","-z","--name-only",sha,"--",sourceRoot)
  .toString().split("\0").filter(file => file.endsWith(".py"));
const sharedModels = ["packages/model/src/spreadsheet_formula.py","packages/model/src/spreadsheet_functions.py","packages/model/src/spreadsheet_data_table.py","packages/model/src/spreadsheet_pivot.py","packages/model/src/spreadsheet_chart.py","packages/model/src/spreadsheet_display.py","packages/model/src/spreadsheet_rules.py","packages/model/src/spreadsheet_layout.py","packages/model/src/spreadsheet_workbook.py","packages/model/src/spreadsheet_import.py","packages/model/src/spreadsheet_export.py","packages/model/src/spreadsheet_limits.py"];
if(sources.includes(sourceRoot+"/native_formula.py")){
  for(const source of sharedModels){
    assert.equal(git("ls-tree","-r","--name-only",sha,"--",source).toString().trim(),source);
    sources.push(source);
  }
}
const sourcePath = source => sharedModels.includes(source) ? path.posix.basename(source) : path.posix.relative(sourceRoot,source);
const files = sources.map(sourcePath).sort();
const index = fs.readFileSync(dist+"/index.html","utf8");
const config = JSON.parse(fs.readFileSync(dist+"/pyscript.json","utf8"));
const lock = JSON.parse(fs.readFileSync(dist+"/vendor/pyodide/pyodide-lock.json","utf8"));
const pkgs = new Map(["coverage","sqlite3","micropip","packaging"].map(key=>[lock.packages[key].file_name,lock.packages[key].sha256]));
const excluded = {
  "index.html":"HTML構造はPythonの分母外。表示はブラウザーで検証。",
  "ui.css":"CSSはPythonの分母外。表示はブラウザーで検証。",
  "editor_contract.py":"APIスキーマから生成した定数。正本はバックエンドで検証。",
  "pyscript.json":"ビルドで生成した配布設定。Pythonの実行行ではない。",
  "manual.json":"受入条件から生成する操作案内。読込設定と配布内容を別途照合する。",
  "guide-vocabulary.json":"操作例の定型語と配色。撮影時に照合する。",
  "guide-pages/":"合成画面から生成した閲覧専用HTML。配布前後に全件照合する。",
  "guide-images/":"合成画面の原寸と赤枠の画像。配布前後に全件照合する。",
  "vendor/puepy/":"第三者のUIランタイム。文継の業務ソースではない。",
  "vendor/pyscript/":"第三者の起動資材。文継の業務ソースではない。",
  "vendor/pyodide/":"第三者のWasmランタイム。文継の業務ソースではない。",
  "計測専用コード":"送信側のテスト専用。通常配布には追加しない。",
};
const title = "国内出張ガイド（検証用）";
const quotation = "精算は帰着後3営業日以内です。";
const digest = value => crypto.createHash("sha256").update(value).digest("hex");
const replace = (text, from, to) => { assert.equal(text.split(from).length,2); return text.replace(from,to); };

function applicationFiles(folder, prefix="") {
  return fs.readdirSync(folder,{withFileTypes:true}).flatMap(entry=>{
    const name=prefix+entry.name;
    if (name==="vendor") return [];
    if (entry.isDirectory()) return applicationFiles(path.join(folder,entry.name),name+"/");
    if (entry.isFile() && name.endsWith(".py")) return [name];
    return [];
  });
}

function distributionPlan() {
  assert.ok(files.length > 0 && new Set(files).size === files.length);
  assert.deepEqual(applicationFiles(dist).sort(),[...files,"editor_contract.py"].sort(),"配布Python在庫の不一致");
  const puepy = path.join(dist,"vendor/puepy");
  const runtime = fs.readdirSync(puepy).filter(name => name.endsWith(".py")).sort();
  const filesInConfig = Object.fromEntries([
    ...files.filter(name=>name!=="app.py").map(name=>["/"+name,"./"+name]),
    ["/editor_contract.py","./editor_contract.py"],
    ["/manual.json","./manual.json"],
    ...runtime.map(name=>["/vendor/puepy/"+name,"./puepy/"+name]),
  ]);
  assert.deepEqual(config.files,filesInConfig,"配布モジュールの読込設定が不一致");
  assert.ok(fs.lstatSync(dist+"/manual.json",{throwIfNoEntry:false})?.isFile(),"配布先に操作案内がない");
  assert.equal(config.interpreter,"/vendor/pyodide/pyodide.mjs");
  for (const name of ["index.html","ui.css"]) {
    assert.equal(digest(git("show",sha+":packages/frontend/public/"+name)),digest(fs.readFileSync(dist+"/"+name)));
  }
  return Object.fromEntries(sources.map(source=>{
    const name=sourcePath(source);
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

const readerRequired = ["app.py","pages/reader.py","actions/reader_ai.py","runtime/reader_state.py","routing/navigation.py","apis/session.py","components/ui.py"];
const editorRequired = ["app.py","rich_editor.py","pages/workspace.py","apis/session.py","components/ui.py"];
const intakeRequired = {
  saved:["app.py","pages/intake_ui.py","actions/markdown_import.py","pages/workspace.py","apis/session.py","components/ui.py"],
  restored:editorRequired,
};


function checkedReport(report, plan, required=readerRequired, branchless=[]) {
  assert.ok(branchless.every(name=>required.includes(name)));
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
    const summary=report.coverage.files[source].summary;
    if(branchless.includes(source))assert.equal(summary.num_branches,0);
    else assert.ok(summary.covered_branches>0,source+" branch trace");
  }
}

const readerSteps = {
    "pages/reader.py": [['t.span(doc["status"],',"公開ラベル"],['t.small(f"第{doc[',"版の表示"],
      ["preview.hidden = is_original","原文とプレビューの切替"]],
    "actions/reader_ai.py": [['await asyncio.wait_for(request("answers",',"質問のJSON送信"],
      ["if not await visit(target, citation=True):","引用した版と節への移動"],
      ["t.mark(text[lead:last],","引用の強調表示"]],
};
const editorSteps = {
  saved:{
    "rich_editor.py":[["document.execCommand(action, False,", "太字・マーカー"],
      ["self.apply(self.history[target], rebuild=True, remember=False)", "元に戻す・やり直す"]],
    "pages/workspace.py":[[' + "/personal-draft", "PUT", body)',"下書きの保存"]],
  },
  restored:{
    "pages/workspace.py":[["state.update(use_personal=True, dirty=True)", "自分の作業を読み込む"]],
    "rich_editor.py":[["self.apply(markdown, rebuild=True)", "復元後の整形編集"]],
  },
};

const intakeSteps = {
  saved:{
    "pages/intake_ui.py":[
      ["await file.read()", "選択ファイルを読み込む"],
      ["if errors := link_failures():", "取り込み前に添付リンクを照合"],
      ['chooser.setAttribute("aria-describedby", " ".join(additions))', "不足した添付名を選択欄と関連付ける"],
      ["await start(project,", "正しい添付だけで編集を開始"],
    ],
    "actions/markdown_import.py":[
      ["if len(paths) > 1 or not matched.get(key):", "参照先がない添付を拒否"],
      ['match = TITLE.fullmatch(lines[start])', "Markdownから見出しを抽出"],
    ],
    "pages/workspace.py":editorSteps.saved["pages/workspace.py"],
  },
  restored:{
    "pages/workspace.py":editorSteps.restored["pages/workspace.py"],
  },
};

const lifecycleSteps = {
  publication:{"pages/workspace.py":[["await request(","画面から公開を承認する","async def vote(accept):"]]},
  request:{"pages/governance_ui.py":[['await request("documents/" + key + "/access-requests",',"画面から閲覧を申請する"]]},
  approval:{"pages/governance_ui.py":[["await request(","画面から閲覧を承認する","async def vote_access(row, accept):"]]},
  "revocation-owner":{"pages/governance_ui.py":[['await request("access-requests/" + row["id"] + "/revocation",',"画面から閲覧承認を取り消す"]]},
  "revocation-viewer":{"pages/workspace.py":[["raise ResourceUnavailable(UNAVAILABLE) from exc","失効した添付の再試行を促さない"]]},
  returned:{},
};

const ruleReviewSteps = {
  proposed:{"pages/review_ui.py":[["await request(","規程を提案する","async def propose():"]]},
  approved:{"pages/review_ui.py":[['await request("rules/" + key + "/approve"', "別の役割で規程を承認する"]]},
  evaluated:{"pages/review_ui.py":[
    ['await request("search", "POST", {"query": check})',"判定の根拠を検索する"],
    ['await request("rules/" + rule["id"] + "/reviews"', "文書版と節を含む事実で判定する"],
    ['t.small(f"文書 {fact', "判定で用いた文書と版を表示する"],
  ]},
  replayed:{
    "pages/review_ui.py":[['await request("reviews/" + value("review-id"))',"同じレビューIDを読み直す"]],
    "components/ui.py":[["await visit(target or address(page))","レビューから文書に移動し、レビューへ戻る"]],
  },
};

const usageSteps={
  "owner-metrics":{"app.py":[
    ['await request("usage?" + urlencode(params))',"文書横断の利用状況を読む"],
    ['if groups := data.get("by_group"):',"文書別の所属集計を表示する"],
  ]},
  "auditor-detail":{"app.py":[
    ['data = await request(path + ("/audit" if detail else "/metrics")',"文書の期間付き閲覧明細を読む"],
    ['t.p(f"閲覧明細', "承認された範囲の閲覧明細を表示する"],
  ]},
  "after-membership-move":{"app.py":[
    ['state["usage"] = await request("usage?" + urlencode(params))',"所属変更後の利用集計を再取得する"],
    ['t.td(str(row[k]))',"現在の所属で集計した実数値を表示する"],
    ['data = await request(path + ("/audit" if detail else "/metrics")',"異動前を含む閲覧明細を再取得する"],
    ['t.td(audit_time(item[key]) if key == "time" else item[key])',"保持した監査履歴の実行を表示する"],
  ]},
};

const extendedSteps = {
  "approval-graph": {
    "graph-settings":{"components/approval_ui.py":[
      ["control.setCustomValidity(str(exc))","不正な並列経路を拒否する"],
      ["control.focus()","並列図から段階へフォーカスする", "def editor(key, title, entries, roles, groups, sequential, state):"],
      ["pane.dataset.converted = \"yes\"","順次経路を並列入力に移す"],
    ]},
    ...Object.fromEntries(["publication-s2","publication-s1","publication-s3"].map(stage=>[stage,{
      "components/approval_ui.py":[['return {"stage_id": stage_id}',stage+"で担当段階を決定する"]],
      "pages/workspace.py":[['await request(',stage+"の公開判断を実送信する","async def vote(accept):"]],
    }])),
    ...Object.fromEntries(["access-s2","access-s1"].map(stage=>[stage,{
      "components/approval_ui.py":[['return {"stage_id": stage_id}',stage+"で担当段階を決定する"]],
      "pages/governance_ui.py":[['await request(',stage+"の閲覧判断を実送信する","async def vote_access(row, accept):"]],
    }])),
    "policy-graph":{"components/approval_ui.py":[['graph_cards(target, draft, roles, editable=True, group_names=groups)',"全体設定の並列図を生成する"]],"components/ui.py":[['elif maximum := exceeded_line_length(item):',"旧順次経路の行長を検査する"]]},
    "group-graph":{"components/approval_ui.py":[['control.setCustomValidity(str(exc))',"組織の循環経路を拒否する"]]},
    "layer-trial":{"pages/workspace.py":[['result = await request(',"継承する全経路を試行する","async def try_approval_route():"]]},
  },
  "input-validation":{
    "selection-limit":{"components/ui.py":[['elif maximum := exceeded_selection_limit(item):',"複数選択の件数超過を説明する"]]},
    "editor-limit":{"pages/workspace.py":[['raise ValueError("添付内容を確認してください。")',"公開／下書きの不正添付を拒否する"]]},
    "document-route":{"components/ui.py":[['if maximum := exceeded_line_limit(item):',"順次経路の段数超過を説明する"]]},
    "document-recovery-owner":{"pages/workspace.py":[
      ['except ServiceUnavailable as exc:',"作成結果不明の再実行を保留する","async def created_document(project, pending):"],
      ['raise ValueError("文書作成の再実行を中止しました。入力内容を保持しています。")',"不明時の再実行取消で入力を保持する"],
      ['raise ValueError("文書は作成済みです。元の条件で文書を開いてから設定を変更してください。")',"確定後の変更条件を拒否する"],
      ['return pending["document"]',"確定済み作成IDを再利用する"],
      ['pending.update(command=proposed, document=obj)',"新規作成が確定した文書IDを保持する"],
      ['raise ValueError("文書は作成済みです。同じ条件で文書を開き直してください。")',"取得障害を作成済みとして返す"],
    ]},
    "document-recovery-reader":{"components/ui.py":[
      ['if page not in [p for pages in sections.values() for p in pages]:',"未所属の作業版入口を認可する"],
      ['next_page.update(denied=True, page=page or "画面が見つかりません")',"未所属の作業版入口を拒否する"],
    ],"app.py":[
      ['t.p("この画面を開く権限がないか、画面が見つかりません。")',"作成操作ではなく権限拒否の案内を描画する"],
    ]},
    "document-recovery-writer":{"pages/workspace.py":[
      ['pending.update(command=proposed, document=obj)',"作成成功を確定IDで保持する"],
    ],"components/ui.py":[
      ['raise ResourceUnavailable("作成済みの文書を開けませんでした。")',"所属失効時は作成済み画面への遷移を拒否する"],
    ]},
  },
  "management-recovery":{
    "audit-snapshot":{"app.py":[
      ['state["audit_view"] = await request(',"監査結果を検索時点付きで取得する"],
      ['anchor.download = "audit.json"',"検索時点の同一記録をファイルにする"],
      ['state["audit_view"] = None',"失効した監査検索票の表示を消す","async def audit_download():"],
    ]},
    "rule-proposal-retry":{
      "pages/review_ui.py":[['await request(',"規程の提案を実送信する","async def propose():"]],
      "components/ui.py":[['if document.querySelector(".workspace") and store.getItem("access"):',"提案失敗で入力をそのまま返す"]],
    },
    "metadata-retry":{
      "pages/governance_ui.py":[['await request(',"属性の競合と再試行を確認する","async def save_field(item):"]],
      "components/ui.py":[['if document.querySelector(".workspace") and store.getItem("access"):',"処理失敗で入力をそのまま返す"]],
    },
    "bulletin-preview":{"app.py":[
      ['preview = await request("bulletins", "POST", body)',"周知前に対象者を確認する"],
      ['await request("bulletins", "POST", {**body, "receipt": preview["receipt"]})',"確認した周知だけ確定送信する"],
    ]},
  },
  "role-boundaries":Object.fromEntries(["reader-role","auditor-role","writer-role","reviewer-role"].map(role=>[role,{
    "routing/navigation.py":[['return {',role+"の権限に応じたメニューを構成する","def menu(me, projects, work, documents):"]],
  }])),
};
const workflowSteps = {
  reader:{single:readerSteps},
  "editor-history":editorSteps,
  "markdown-intake":intakeSteps,
  lifecycle:lifecycleSteps,
  "rule-review":ruleReviewSteps,
  usage:usageSteps,
  ...extendedSteps,
};

function flowTraceLocations(plan, steps) {
  const entries=Object.entries(steps).flatMap(([name,expressions])=>{
    const lines=git("show",sha+":"+plan[name].source).toString().split("\n");
    return expressions.map(([fragment,label,definition])=>{
      const start=definition ? lines.indexOf(definition) : -1;
      if (definition) assert.ok(start>=0 && lines.lastIndexOf(definition)===start,label+" の関数が不明");
      const next=definition ? lines.findIndex((text,index)=>index>start && /^(?:async )?(?:def|class) /.test(text)) : -1;
      const end=next<0 ? lines.length : next;
      const matches=lines.flatMap((text,index)=>index>start && index<end && text.includes(fragment)?[index+1]:[]);
      assert.equal(matches.length,1,label+" のソース位置が一意ではない");
      return [label,{source:plan[name].source,line:matches[0]}];
    });
  });
  assert.equal(new Set(entries.map(([label])=>label)).size,entries.length,"計測名が重複");
  return Object.fromEntries(entries);
}

function verifyFlowTrace(plan, report, steps) {
  const points=flowTraceLocations(plan,steps);
  for (const [label,{source,line}] of Object.entries(points)) {
    assert.ok(report.coverage.files[sourcePath(source)].executed_lines.includes(line),label+" の計測がない");
  }
  return points;
}

async function isolate(context, measured, external, origin=base) {
  await context.route("**/*", route=>{
    const url = new URL(route.request().url());
    if (url.origin!==origin) { external.push(url.origin); return route.abort(); }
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

async function recordPhase(reports, measured, phase, page) {
  if (!measured) return;
  assert.ok(!Object.hasOwn(reports,phase),"同じ局面の重複計測");
  reports[phase]=JSON.parse(await page.evaluate(()=>window.fumiCoverageReport()));
}

// 実E2E導線を再利用し、各独立ページの終了前にPyodide内の実測を受け取る。
async function extendedFlow(browser, measured, origin, mode) {
  const reports={}, observations={}, external=[], errors=[];
  const noCapture=async()=>{};
  const normalize=value=>String(value).replace(/[a-f0-9]{32}/g,"{key}").replace(/[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}/g,"{trace}");
  async function scenario(phases, run, named=false) {
    let index=0;
    const tagged=new Map(),details=new Map();
    const expectedSubjects={"document-route":"browser-user","document-recovery-owner":"browser-user",
      "document-recovery-reader":"document-recovery-outsider","document-recovery-writer":"writer"};

    const adapter={
      coveragePhase(context,phase){
        assert.ok(named&&phases.includes(phase)&&!tagged.has(context)&&!Array.from(tagged.values()).includes(phase),"追加計測の役割・局面の重複");
        tagged.set(context,phase);
      },
      coverageObservation(context,value){
        assert.ok(named&&tagged.has(context)&&!details.has(context),"追加計測の役割別観測が不明または重複");
        details.set(context,value);
      },
      async newContext(options) {
        const context=await browser.newContext(options);
        await isolate(context,measured,external,origin);
        const writes=[],identities=[],recoveryReads=[];
        context.on("page",page=>{
          page.on("pageerror",error=>errors.push(error.message));
          page.on("response",response=>{
            const url=new URL(response.url());
            const method=response.request().method();
            if(url.origin===origin && url.pathname.startsWith("/api/") && ["POST","PUT","DELETE","PATCH"].includes(method)){
              writes.push([method,normalize(url.pathname),response.status()]);
            }
            if(named&&url.origin===origin&&method==="GET"&&url.pathname==="/api/me"&&response.status()===200)
              identities.push(response.json().then(body=>body.subject));
            if(named&&url.origin===origin&&method==="GET"&&url.pathname==="/api/documents"&&
              url.searchParams.get("workspace")==="true"&&/^[0-9a-f]{32}$/.test(url.searchParams.get("document")||""))
              recoveryReads.push(response.json().then(body=>[response.status(),Array.isArray(body)?body.length:null]));
          });
        });
        const close=context.close.bind(context);
        context.close=async()=>{
          try{
            const pages=context.pages();
            if(pages.length){
              assert.equal(pages.length,1,"追加計測のページが不明");
              const phase=named?tagged.get(context):phases[index];
              index++;
              assert.ok(phase && !Object.hasOwn(observations,phase),"追加計測の局面の重複");
              const observed={route:normalize(new URL(pages[0].url()).hash),writes};
              if(named){
                const subjects=[...new Set(await Promise.all(identities))];
                assert.deepEqual(subjects,[expectedSubjects[phase]],"追加計測の実際の役割が異なる");
                observed.subject=subjects[0];
                observed.recoveryReads=await Promise.all(recoveryReads);
                if(phase!=="document-route"){
                  assert.ok(details.has(context),"追加計測の役割別HTTP・保存の観測不足");
                  observed.outcome=details.get(context);
                }
              }
              observations[phase]=observed;
              await recordPhase(reports,measured,phase,pages[0]);
            }
          }finally{await close();}
        };
        return context;
      },
    };
    await run(adapter);
    assert.equal(index,phases.length,"追加計測の局面が不足");
    if(named){
      assert.equal(tagged.size,phases.length,"追加計測の役割別局面が不足");
      for(const phase of phases){
        assert.ok(Object.hasOwn(observations,phase),"追加計測の役割別観測が不足");
        // 並行closeの完了順に依存しない。実観測は全局面分を保持する。
        const observation=observations[phase];delete observations[phase];observations[phase]=observation;
        if(measured){
          assert.ok(Object.hasOwn(reports,phase),"追加計測の役割別実行位置が不足");
          const report=reports[phase];delete reports[phase];reports[phase]=report;
        }
      }
    }
  }

  if(mode==="approval-graph"){
    const graph=require("../../../tests/e2e/flows/approval_graph105.cjs");
    const layers=require("../../../tests/e2e/flows/approval_graph_layers105.cjs");
    await scenario(["graph-settings","publication-s2","publication-s1","publication-s3","access-s2","access-s1"],
      adapter=>graph(adapter,origin+"/",noCapture,{widths:[390]}));
    await scenario(["policy-graph","group-graph","layer-trial"],
      adapter=>layers(adapter,origin+"/",noCapture,{widths:[390]}));
  }else if(mode==="input-validation"){
    await scenario(["selection-limit"],adapter=>require("../../../tests/e2e/flows/collection_limits115.cjs")(adapter,origin+"/",noCapture));
    await scenario(["editor-limit"],adapter=>require("../../../tests/e2e/flows/editor_limits115.cjs")(adapter,origin+"/",noCapture));
    await scenario(["document-route","document-recovery-owner","document-recovery-reader","document-recovery-writer"],
      adapter=>require("../../../tests/e2e/flows/document_guard115.cjs")(adapter,origin+"/"),true);
  }else if(mode==="management-recovery"){
    await scenario(["audit-snapshot"],adapter=>require("../../../tests/e2e/flows/audit114.cjs")(adapter,origin+"/"));
    await scenario(["metadata-retry"],adapter=>require("../../../tests/e2e/flows/form_retry115.cjs")(
      adapter,origin+"/",noCapture,async(page,observed)=>{
        const phase="rule-proposal-retry";
        assert.ok(!Object.hasOwn(observations,phase));
        observations[phase]=observed;
        await recordPhase(reports,measured,phase,page);
      }));
    await scenario(["bulletin-preview"],adapter=>require("../../../tests/e2e/flows/bulletin115.cjs")(adapter,origin+"/",noCapture));
  }else{
    const fixture=await browser.newContext();
    try{
      const group=await fixture.request.post(origin+"/api/groups",{data:{kind:"プロジェクト",name:"合成・役割境界",leaders:["writer"]},headers:{Authorization:"Bearer browser-fixture"}});
      assert.equal(group.status(),201);
    }finally{await fixture.close();}
    const navigation=require("../../../tests/e2e/flows/navigation116.cjs");
    const options={accountWidths:[390],routeWidths:[390,1280]};
    await scenario(["reader-role","auditor-role"],adapter=>navigation.accountRoles(adapter,origin+"/",noCapture,options));
    await scenario(["writer-role","reviewer-role"],adapter=>navigation.accountWorkRoles(adapter,origin+"/",noCapture,options));
  }
  assert.deepEqual(external,[],"外部のブラウザー通信を検出");
  assert.deepEqual(errors,[],"ブラウザーで実行例外を検出");
  return {observations,reports};
}

async function intakeFlow(browser, measured) {
  const {markdownIntake,travel}=require("../../../tests/e2e/markdown-intake.cjs");
  const reports={}, external=[], errors=[];
  const context=await browser.newContext({locale:"ja-JP",viewport:{width:390,height:844},isMobile:true,hasTouch:true});
  try {
    await isolate(context,measured,external);
    await context.addInitScript(()=>localStorage.setItem("access","browser-fixture"));
    const page=await context.newPage();
    page.on("pageerror",()=>errors.push("pageerror"));
    const qualifier=measured?"計測":"基準";
    const scenario={...travel, groupName:travel.groupName+qualifier, title:travel.title+"（"+qualifier+"）"};
    const saved=await markdownIntake(page,base+"/",undefined,scenario,{
      narrow:true, checkpoint:(phase,p)=>recordPhase(reports,measured,phase,p),
    });
    assert.equal(saved.title,scenario.title);
    assert.deepEqual(external,[],"外部のブラウザー通信を検出");
    assert.deepEqual(errors,[],"ブラウザーで実行例外を検出");
    return {observations:{filename:saved.filename,attachmentSha256:digest(saved.contents)},reports};
  } finally {
    await context.close();
  }
}

async function lifecycleFlow(browser, measured) {
  const {localLifecycle}=require("../../../tests/e2e/lifecycle.cjs");
  const reports={}, external=[], errors=[];
  const observations=await localLifecycle(browser,base,{
    name:"承認のブラウザー計測（"+(measured?"計測":"基準")+"）",
    prepare:async (context,page)=>{
      await isolate(context,measured,external);
      page.on("pageerror",()=>errors.push("pageerror"));
    },
    checkpoint:(phase,page)=>recordPhase(reports,measured,phase,page),
  });
  assert.deepEqual(external,[],"外部のブラウザー通信を検出");
  assert.deepEqual(errors,[],"ブラウザーで実行例外を検出");
  return {observations,reports};
}

async function ruleReviewFlow(browser, measured) {
  const runReview = require("../../../tests/e2e/flows/rule_review.cjs");
  const reports={}, external=[], errors=[];
  const context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:900}});
  let page;
  try {
    await isolate(context,measured,external);
    const qualifier=measured?"計測":"基準";
    const projectName="合成・規程レビュー（"+qualifier+"）";
    const documentTitle="設備校閲のガイド（"+qualifier+"）";
    async function post(route,data,token="editor-fixture") {
      const response=await context.request.post(base+"/api/"+route,{data,headers:{Authorization:"Bearer "+token}});
      assert.equal(response.status(),201,route);
      return response.json();
    }
    const project=await post("groups",{
      kind:"プロジェクト",name:projectName,leaders:["browser-user","reviewer"],members:["writer"],
    },"browser-fixture");
    const draft=await post("documents",{project:project.id,steps:[]});
    const quote="校閲は作業完了から3営業日以内に実施します。";
    await post("documents/"+draft.id+"/revisions",{
      title:documentTitle, expected:draft.sequence, sections:[{heading:"校閲の期日",text:quote}],
    });
    async function switchActor(token) {
      if (page) await page.close();
      page=await context.newPage();
      page.on("pageerror",()=>errors.push("pageerror"));
      await page.addInitScript(value=>localStorage.setItem("access",value),token);
      await page.goto(base+"/");
      await page.getByRole("heading",{level:1,name:"文書",exact:true}).waitFor();
    }
    async function go(name) {
      const nav=page.getByRole("navigation",{name:"目的内メニュー"});
      const item=nav.getByRole("link",{name,exact:true});
      if (!await item.isVisible()) {
        const purpose=name==="レビュー"?"編集・公開":"文書を探す";
        await page.locator("#purpose").getByRole("link",{name:purpose,exact:true}).click();
      }
      await item.click();
      await page.getByRole("heading",{level:1,name,exact:true}).waitFor();
    }
    const observations=await runReview({
      switchActor, go, currentPage:()=>page, projectName, documentTitle,
      ruleTitle:"設備のレビュー条件（"+qualifier+"）", query:"校閲", quote,
      checkpoint:(phase,active)=>recordPhase(reports,measured,phase,active),
    });
    assert.deepEqual(external,[],"外部のブラウザー通信を検出");
    assert.deepEqual(errors,[],"ブラウザーで実行例外を検出");
    return {observations,reports};
  } finally {
    await context.close();
  }
}

async function usageFlow(browser, measured, origin) {
  const usageOverview=require("../../../tests/e2e/flows/usage126.cjs");
  const reports={}, external=[], errors=[];
  const observations=await usageOverview(browser,origin+"/",undefined,{
    prepare:async(context,page)=>{
      await isolate(context,measured,external,origin);
      page.on("pageerror",()=>errors.push("pageerror"));
    },
    checkpoint:(phase,page)=>recordPhase(reports,measured,phase,page),
  });
  assert.deepEqual(external,[]);
  assert.deepEqual(errors,[]);
  return {reports,observations};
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
    checkpoint:(phase,page)=>recordPhase(reports,measured,phase,page),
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
      missing_lines:row.missing_lines,
      excluded_lines:row.excluded_lines,
      executed_branches:row.executed_branches,
      missing_branches:row.missing_branches,
    }])),
  };
}

module.exports={sha,excluded,distributionPlan,distributionFingerprint,isolate,checkedReport,traceReceipt};

if(require.main===module)(async()=>{
  if (wheels==="--check-flow-anchors" && !output) {
    const plan=distributionPlan();
    const counts=Object.fromEntries(Object.entries(workflowSteps).map(([workflow,phases])=>[
      workflow,Object.values(phases).reduce((count,steps)=>count+Object.keys(flowTraceLocations(plan,steps)).length,0),
    ]));
    console.log(JSON.stringify(counts));
    return;
  }
  if (wheels==="--check-inventory" && !output) {
    console.log(JSON.stringify(distributionPlan()));
    return;
  }
  assert.ok(wheels && output,"node frontend_browser_coverage.cjs <pinned-wheel-directory> <new-receipt.json> [reader|editor-history|markdown-intake|lifecycle|rule-review|usage]");
  assert.ok(Object.hasOwn(workflowSteps,mode),"計測する導線が不明");
  assert.ok(!fs.existsSync(output),"計測結果の保存先は新規ファイルを指定してください。");
  const plan=distributionPlan();
  const distribution=distributionFingerprint();
  const {chromium}=require("playwright");
  const browser=await chromium.launch({headless:true,executablePath:process.env.CHROMIUM_PATH});
  try {
    const common={
      trace_schema:2, sha, distribution, workflow:mode, browser:browser.version(),
      production_gate:"not evaluated", standard_build_unchanged:true, external_browser_requests:0,
      source_inventory:plan, excluded,
    };
    let evidence;
    if(Object.hasOwn(extendedSteps,mode)){
      const port=Number(process.env.FUMITSUGI_BASELINE_PORT);
      assert.ok(Number.isInteger(port)&&port>=1024&&port<=65535,"通常版の合成データ用ポートが不明");
      const baselineOrigin="http://127.0.0.1:"+port;
      assert.notEqual(base,baselineOrigin,"通常版と計測版の合成データを分離する");
      const baseline=await extendedFlow(browser,false,baselineOrigin,mode);
      const measured=await extendedFlow(browser,true,base,mode);
      assert.deepEqual(measured.observations,baseline.observations,"通常版と計測版で実操作の応答が異なります");
      assert.deepEqual(Object.keys(measured.reports),Object.keys(extendedSteps[mode]),"追加導線の局面が不足");
      evidence={...common,scope:"local synthetic / "+mode,baseline_matched:true,
        observations:measured.observations,aggregation:"none / isolated browser contexts",
        phases:Object.fromEntries(Object.entries(measured.reports).map(([phase,report])=>{
          const essential=["app.py","apis/session.py","components/ui.py",...Object.keys(extendedSteps[mode][phase])];
          try{checkedReport(report,plan,essential);}catch(error){throw new Error(phase+": "+error.message,{cause:error});}
          if(mode==="input-validation"&&phase==="document-recovery-reader"){
            const points=flowTraceLocations(plan,extendedSteps[mode][phase]);
            const from=points["未所属の作業版入口を認可する"].line,to=points["未所属の作業版入口を拒否する"].line;
            assert.ok(report.coverage.files["components/ui.py"].executed_branches.some(([a,b])=>a===from&&b===to),
              "未所属の作業版入口拒否分岐の実測がない");
          }
          return [phase,{...traceReceipt(report,plan,extendedSteps[mode][phase]),
            rejected:checkRejectedReports(report,plan,essential,"app.py")}];
        })),
      };
      console.log(sha,mode,Object.fromEntries(Object.entries(evidence.phases).map(([phase,r])=>[phase,r.totals])));
    } else if (mode==="usage") {
      const port=Number(process.env.FUMITSUGI_USAGE_BASELINE_PORT);
      assert.ok(Number.isInteger(port) && port>=1024 && port<=65535,"通常版の合成データ用ポートが不明");
      const baselineOrigin="http://127.0.0.1:"+port;
      assert.notEqual(base,baselineOrigin,"通常版と計測版の合成データを分離する");
      const baseline=await usageFlow(browser,false,baselineOrigin);
      const measured=await usageFlow(browser,true,base);
      assert.deepEqual(baseline.observations,measured.observations,"通常版と計測版で利用集計・閲覧明細が不一致");
      const required=["app.py","apis/session.py","components/ui.py"];
      assert.deepEqual(Object.keys(measured.reports),Object.keys(usageSteps));
      evidence={
        ...common, scope:"local synthetic / owner metrics and authorized audit detail",
        baseline_matched:true, aggregation:"none / separate role snapshots and fixture stores",
        observations:measured.observations,
        phases:Object.fromEntries(Object.entries(measured.reports).map(([phase,report])=>{
          checkedReport(report,plan,required);
          return [phase,traceReceipt(report,plan,usageSteps[phase])];
        })),
      };
      console.log(sha,Object.fromEntries(Object.entries(evidence.phases).map(([phase,r])=>[phase,r.totals])));
    } else if (mode==="rule-review") {
      const baseline=await ruleReviewFlow(browser,false);
      const measured=await ruleReviewFlow(browser,true);
      assert.deepEqual(baseline.observations,measured.observations,"通常版と計測版で規程の判定が不一致");
      assert.deepEqual(Object.keys(measured.reports),Object.keys(ruleReviewSteps),"規程の提案・承認・判定・再現の計測が不足");
      const necessary=["app.py","apis/session.py","components/ui.py","pages/review_ui.py"];
      evidence={
        ...common, scope:"local synthetic / review rule, decision and replay",
        observations:measured.observations, aggregation:"none / cumulative reviewer checkpoints",
        phases:Object.fromEntries(Object.entries(measured.reports).map(([phase,report])=>{
          checkedReport(report,plan,necessary);
          return [phase,{
            ...traceReceipt(report,plan,ruleReviewSteps[phase]),
            rejected:checkRejectedReports(report,plan,necessary,"pages/review_ui.py"),
          }];
        })),
      };
      console.log(sha,Object.fromEntries(Object.entries(evidence.phases).map(([phase,r])=>[phase,r.totals])));
    } else if (mode==="lifecycle") {
      const baseline=await lifecycleFlow(browser,false);
      const measured=await lifecycleFlow(browser,true);
      assert.deepEqual(baseline.observations,measured.observations,"通常版と計測版で承認結果が不一致");
      assert.deepEqual(Object.keys(measured.reports),Object.keys(lifecycleSteps),"承認・取消の計測局面が不足");
      const essential=["app.py","apis/session.py","components/ui.py"];
      evidence={
        ...common, scope:"local synthetic / publication, reading access and revocation",
        observations:measured.observations, aggregation:"none / separate role snapshots; same-page counts are cumulative",
        phases:Object.fromEntries(Object.entries(measured.reports).map(([phase,report])=>{
          checkedReport(report,plan,essential);
          return [phase,{
            ...traceReceipt(report,plan,lifecycleSteps[phase]),
            rejected:checkRejectedReports(report,plan,essential,"app.py"),
          }];
        })),
      };
      console.log(sha,Object.fromEntries(Object.entries(evidence.phases).map(([phase,r])=>[phase,r.totals])));
    } else if (mode==="markdown-intake") {
      const baseline=await intakeFlow(browser,false);
      const measured=await intakeFlow(browser,true);
      assert.deepEqual(baseline.observations,measured.observations,"通常版と計測版で添付の検証結果が不一致");
      assert.deepEqual(Object.keys(measured.reports),["saved","restored"],"取り込みの保存・復元計測が不足");
      evidence={
        ...common, scope:"local synthetic / mobile markdown intake / invalid input, draft and published attachment",
        observations:measured.observations, aggregation:"none / separate browser lifetimes",
        phases:Object.fromEntries(Object.entries(measured.reports).map(([phase,report])=>{
          checkedReport(report,plan,intakeRequired[phase]);
          return [phase,{
            ...traceReceipt(report,plan,intakeSteps[phase]),
            rejected:checkRejectedReports(report,plan,intakeRequired[phase],phase==="saved"?"pages/intake_ui.py":"pages/workspace.py"),
          }];
        })),
      };
      console.log(sha,Object.fromEntries(Object.entries(evidence.phases).map(([phase,r])=>[phase,r.totals])));
    } else if (mode==="editor-history") {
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
        rejected:checkRejectedReports(report,plan,readerRequired,"actions/reader_ai.py"),
      };
      console.log(sha, report.runtime, report.coverage_version, evidence.totals);
    }
    assert.equal(distributionFingerprint(),distribution,"計測後に通常配布が変わりました。");
    fs.writeFileSync(output,JSON.stringify(evidence,null,2)+"\n",{flag:"wx"});
  } finally {
    await browser.close();
  }
})().catch(e=>{console.error(e.message); process.exitCode=1;});
