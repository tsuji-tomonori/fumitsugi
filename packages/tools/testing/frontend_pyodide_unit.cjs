const assert = require("node:assert/strict");
const fs = require("node:fs");
const cp = require("node:child_process");
const path = require("node:path");
const crypto = require("node:crypto");
const {pathToFileURL} = require("node:url");
const harness = require("./frontend_browser_coverage.cjs");
const digest = bytes => crypto.createHash("sha256").update(bytes).digest("hex");
const dist = path.resolve("packages/frontend/dist");
const assets = path.join(dist,"vendor/pyodide");
const modules = ["test_native_table_editor","test_native_grid","test_spreadsheet_formula","test_spreadsheet_functions","test_spreadsheet_data_table","test_spreadsheet_pivot","test_spreadsheet_chart","test_native_rules","test_native_sheets","test_spreadsheet_import","test_spreadsheet_export","test_native_capacity","test_native_travel_journey"];
const fixtureAssets = ["tests/e2e/native_import_fixture.json","tests/e2e/native_export_fixture.json","tests/e2e/native_perf_fixture.json","tests/e2e/native_perf_contract.json","tests/e2e/native_travel_fixture.json","packages/tools/ci/native_travel_receipt.py"];
const pure = ["editor.py","native_batch.py","native_borders.py","native_data_model.py","native_format.py","native_formula.py","native_grid.py","native_merges.py","native_tables.py","spreadsheet_chart.py","spreadsheet_data_table.py","spreadsheet_display.py","spreadsheet_export.py","spreadsheet_formula.py","spreadsheet_functions.py","spreadsheet_import.py","spreadsheet_layout.py","spreadsheet_limits.py","spreadsheet_pivot.py","spreadsheet_rules.py","spreadsheet_workbook.py"];

function committed(file){
  const data=fs.readFileSync(file);
  assert.equal(digest(data),digest(cp.execFileSync("git",["show",harness.sha+":"+file])));
  return data;
}

async function run(wheels,output){
  const inventory=harness.distributionPlan(),distribution=harness.distributionFingerprint();
  const lock=JSON.parse(fs.readFileSync(path.join(assets,"pyodide-lock.json")));
  // No package resolver or CDN fallback: the fixed local files are the only loaded wheels.
  const fixed=["sqlite3","coverage"].map(name=>{
    const info=lock.packages[name],file=path.resolve(wheels,info.file_name);
    assert.equal(digest(fs.readFileSync(file)),info.sha256);
    return [name,file,info.sha256];
  });
  const fetch=globalThis.fetch;
  globalThis.fetch=async(resource,options)=>{
    const address=String(resource?.url||resource);
    assert.ok(!/^https?:/i.test(address),"unexpected network request "+address);
    return fetch(resource,options);
  };
  const {loadPyodide}=await import(pathToFileURL(path.join(assets,"pyodide.mjs")));
  const py=await loadPyodide({indexURL:assets+"/"});
  for(const [,file] of fixed)await py.loadPackage(file);
  py.FS.mkdirTree("/product");
  py.FS.mkdirTree("/fixtures");
  for(const name of Object.keys(inventory)){
    const file="/product/"+name;
    py.FS.mkdirTree(path.posix.dirname(file));py.FS.writeFile(file,fs.readFileSync(path.join(dist,name)));
  }
  const fixtures=Object.fromEntries(modules.map(name=>[name,committed("tests/"+name+".py")]));
  for(const [name,data] of Object.entries(fixtures))py.FS.writeFile("/fixtures/"+name+".py",data);
  const fixtureFiles=Object.fromEntries(fixtureAssets.map(name=>[name,committed(name)]));
  for(const [name,data] of Object.entries(fixtureFiles)){py.FS.mkdirTree(path.posix.dirname("/product/"+name));py.FS.writeFile("/product/"+name,data);}

  const boot="packages/tools/testing/frontend_coverage_boot.py",runner="packages/tools/testing/frontend_pyodide_unit.py";
  py.FS.writeFile("/frontend_coverage_boot.py",committed(boot));
  py.FS.writeFile("/frontend_pyodide_unit.py",committed(runner));
  py.FS.writeFile("/inventory.json",JSON.stringify(Object.keys(inventory)));
  const report=JSON.parse(py.runPython('exec(compile(open("/frontend_pyodide_unit.py").read(), "/frontend_pyodide_unit.py", "exec")); run()'));
  // Whole distribution inventory is touched. Native pure sources must all actually execute.
  assert.deepEqual(report.pure_sources,pure);
  assert.deepEqual(report.measured_before_touch,pure);
  assert.deepEqual(report.fixture_hashes,Object.fromEntries(Object.entries({...fixtures,...fixtureFiles}).map(([name,data])=>[name,digest(data)])));
  // The limits file has only constants and a dictionary-returning function.
  // It must still have actual runtime lines and exactly zero branch positions.
  harness.checkedReport(report,inventory,pure,["spreadsheet_limits.py"]);
  assert.equal(harness.distributionFingerprint(),distribution);
  const result={
    trace_schema:2,sha:harness.sha,distribution,workflow:"native-pure-unit",scope:"Pyodide WASM standalone (Node host), not browser UI or CPython",
    standard_build_unchanged:true,external_browser_requests:0,source_inventory:inventory,excluded:harness.excluded,
    production_gate:"not evaluated",network_policy:"fixed-local-only",browser:"not a browser; Node "+process.versions.node,
    ...harness.traceReceipt(report,inventory,{}),
    pure_sources:pure,fixture_hashes:report.fixture_hashes,excluded_fixtures:report.excluded_fixtures,
    observations:report.observations,tools:{[boot]:digest(committed(boot)),[runner]:digest(committed(runner)),["packages/tools/testing/frontend_pyodide_unit.cjs"]:digest(committed("packages/tools/testing/frontend_pyodide_unit.cjs")),["packages/tools/testing/frontend_browser_coverage.cjs"]:digest(committed("packages/tools/testing/frontend_browser_coverage.cjs"))},
    wheels:Object.fromEntries(fixed.map(([name,file,sha256])=>[name,{file:path.basename(file),sha256}]))
  };
  fs.writeFileSync(output,JSON.stringify(result,null,2)+"\n",{flag:"wx"});
}
if(require.main===module){
  const [wheels,output]=process.argv.slice(2);
  assert.ok(wheels&&output,"node frontend_pyodide_unit.cjs <fixed-wheels> <new-output.json>");
  run(wheels,output).catch(error=>{console.error(error.stack||error.message);process.exitCode=1;});
}
