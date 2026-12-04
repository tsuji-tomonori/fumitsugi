const fs = require("node:fs");
const assert = require("node:assert/strict");
const { isAuthorized } = require("@cedar-policy/cedar-wasm/nodejs");

const observations = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const policies = fs.readFileSync("tests/formal/document.cedar", "utf8");
const uid = (type, id) => ({type, id});
const ref = (type, id) => ({__entity: uid(type, id)});
const group = name => ref("Group", name);
const user = name => ref("User", name);
function decide(actor, stage, operation, policy) {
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
      {uid: principal, attrs: {}, parents: parents.map(id => uid("Group", id))},
      {uid: resource, attrs, parents: []}
    ]});
  assert.equal(result.type, "success", JSON.stringify(result));
  assert.deepEqual(result.response.diagnostics.errors, []);
  return result.response.decision === "allow";
}
const differences = policy => observations.filter(({actor, stage, operation, allowed}) =>
  decide(actor, stage, operation, policy) !== allowed);
const mismatches = differences(policies);
assert.deepEqual(mismatches, []);
assert.ok(differences("").length > 0);
assert.ok(differences(policies + '\npermit(principal, action, resource);').length > 0);
console.log(`HTTPの実測とCedarの比較 ${observations.length}件、差異 ${mismatches.length}件。許可削除・全許可の変異を検出。`);
