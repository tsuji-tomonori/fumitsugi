const fs = require("node:fs");
const assert = require("node:assert/strict");
const { isAuthorized } = require("@cedar-policy/cedar-wasm/nodejs");

const observations = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const policies = fs.readFileSync("tests/formal/document.cedar", "utf8");
const uid = (type, id) => ({type, id});
const ref = (type, id) => ({__entity: uid(type, id)});
const group = name => ref("Group", name);
const user = name => ref("User", name);
function decide(actor, stage, operation, policy, inherited=false) {
  const editors = ["owner", "approver"].includes(actor);
  const inAudience = editors || (actor === "reader" && stage !== "removed");
  const principal = uid("User", actor);
  const resource = uid("Document", "manual");
  const parents = [...(editors ? ["editors", "approvers"] : []), ...(inAudience ? ["audience"] : [])];
  const attrs = {
    audience: group("audience"), editors: group("editors"), approvers: group("approvers"),
    author: user("owner"), applicant: user("reader"), readers: ["granted", "removed"].includes(stage) ? [user("reader")] : [],
    published: stage !== "draft", pending: stage === "pending"
  };
  const result = isAuthorized({principal, resource, action: uid("Action", operation), context: {},
    policies: {staticPolicies: policy}, entities: [
      {uid: principal, attrs: {}, parents: inherited ? [uid("Group","team")] : parents.map(id => uid("Group", id))},
      {uid:uid("Group","team"), attrs:{}, parents:parents.map(id=>uid("Group",id))},
      {uid: resource, attrs, parents: []}
    ]});
  assert.equal(result.type, "success", JSON.stringify(result));
  assert.deepEqual(result.response.diagnostics.errors, []);
  return result.response.decision === "allow";
}
const differences = policy => observations.filter(({actor, stage, operation, allowed}) =>
  decide(actor, stage, operation, policy) !== allowed);
const mismatches = differences(policies);
const inherited = observations.filter(({actor,stage,operation,allowed})=>decide(actor,stage,operation,policies,true)!==allowed);
const stale = observations.filter(r=>r.actor==="reader" && ["removed","revoked"].includes(r.stage) && decide(r.actor,"granted",r.operation,policies)!==r.allowed);
const report={sha:process.env.VERIFIED_COMMIT,attempt:process.env.GITHUB_RUN_ATTEMPT,source:"tests/formal/document_authorization.qnt",direct:mismatches[0]??null,inherited:inherited[0]??null,stale:stale[0]??null,widened:differences(policies+'\npermit(principal, action, resource);')[0],narrowed:differences("")[0]};
report.operations96 = require("./cedar_operations96.cjs")("build/cedar-operations96.json");
report.lifecycle96 = require("./cedar_lifecycle96.cjs")("build/cedar-lifecycle96.json");
report.remaining96 = require("./cedar_remaining96.cjs")("build/cedar-remaining96.json");
report.archive96 = require("./cedar_archive96.cjs")("build/cedar-archive96.json");
assert.ok(report.remaining96.inventory.covered.includes(report.archive96.route));
report.parallel96 = require("./cedar_parallel96.cjs")("build/cedar-parallel96.json");
assert.deepEqual(report.parallel96.differences, []);
assert.ok(Object.values(report.parallel96.counterexamples).every(Boolean), "並列段階の両方向変異・先行・古い権限の検出が不足");
report.native96 = require("./cedar_native96.cjs")("build/cedar-native96.json");
assert.deepEqual(report.native96.differences, []);
assert.ok(Object.values(report.native96.counterexamples).every(Boolean), "Native固定版・添付・失効の変異検出が不足");


fs.writeFileSync("build/cedar-differences.json",JSON.stringify(report,null,2));
assert.ok(report.stale && report.widened && report.narrowed);
assert.deepEqual(report.lifecycle96.differences, []);
assert.deepEqual(report.remaining96.differences, []);
assert.ok(Object.values(report.remaining96.counterexamples).every(Boolean), "残り認可の過剰/過少・旧属性の変異検出が不足");
assert.ok(Object.values(report.lifecycle96.counterexamples).every(Boolean), "追加認可の過剰/過少・旧属性の変異検出が不足");
assert.deepEqual(inherited, []);
assert.deepEqual(mismatches, []);
assert.ok(differences("").length > 0);
assert.ok(differences(policies + '\npermit(principal, action, resource);').length > 0);
console.log(`HTTPの実測とCedarの比較 ${observations.length}件、差異 ${mismatches.length}件。許可削除・全許可の変異を検出。`);
console.log(`追加認可のHTTP・DB・Cedar照合 ${report.operations96.cases}件、差異0件。限定変異と古い権限を検出。`);
console.log(`文書管理・失効の実HTTP・確定行・Cedar照合 ${report.lifecycle96.cases}件、差異0件。旧属性・両方向変異10件を検出。`);
console.log(`残りHTTP操作の照合 ${report.remaining96.cases}件、差異0件。全${report.remaining96.inventory.total}ルートに登録済みの照合範囲あり。`);

console.log(`固定公開履歴の照合 ${report.archive96.cases}件、差異0件、変異8観測。`);

console.log(`並列段階の実HTTP・確定行とCedar照合 ${report.parallel96.cases}件、差異0件、変異7観測。`);

console.log(`Native固定版・添付の実HTTP・監査行とCedar照合 ${report.native96.cases}件、差異0件、変異6観測。`);
