const fs = require("node:fs");
const assert = require("node:assert/strict");
const { isAuthorized } = require("@cedar-policy/cedar-wasm/nodejs");

const uid = (type,id) => ({type,id});
const ref = (type,id) => ({__entity: uid(type,id)});
const group = id => uid("Group",id);
const policy = fs.readFileSync("tests/formal/operations96.cedar","utf8");

function decide(row, policies, stale=false) {
  const f = row.facts;
  const {tokenAdmin, currentAdmin, auditor, disabled} = f;
  const effectiveLeader = f.projectLeaders.includes(row.actor) || (stale && row.actor === "stale-leader");
  const member = f.projectMembers.includes(row.actor), parentManager = f.verifiedParentManagers.includes(row.actor);
  const principal = uid("User",row.actor);
  const resource = uid("Governance","synthetic-96");
  const groupEntities = [
    {uid:group("leaders"),attrs:{},parents:[group("members")]},
    {uid:group("members"),attrs:{},parents:[group("scope")]},
    {uid:group("verified-parent"),attrs:{},parents:[group("scope")]},
    {uid:group("scope"),attrs:{},parents:[]}
  ];
  const attrs = {
    receiptOwner:ref("User",f.receiptOwner??"not-issued"), reporter:ref("User",f.reporter), assignee:ref("User",f.assignee),
    author:ref("User",f.ruleAuthor), projectLeaders:ref("Group","leaders"),
    projectMembers:ref("Group","members"), verifiedParentManagers:ref("Group","verified-parent"),
    organizationScope:ref("Group","scope"), inProgress:f.inProgress, approved:f.approved,
  };
  const parents = [
    ...(effectiveLeader ? [group("leaders")] : member ? [group("members")] : []),
    ...(parentManager ? [group("verified-parent")] : []),
    ...(f.organizationScope.includes(row.actor) ? [group("scope")] : [])
  ];
  const result = isAuthorized({principal,resource,action:uid("Action",row.operation),context:{},
    policies:{staticPolicies:policies},entities:[
      {uid:principal,attrs:{currentAdmin:stale ? tokenAdmin : currentAdmin,auditor,disabled},parents},
      {uid:resource,attrs,parents:[]},...groupEntities
    ]});
  assert.equal(result.type,"success",JSON.stringify(result));
  assert.deepEqual(result.response.diagnostics.errors,[]);
  return result.response.decision === "allow";
}

module.exports = function compareOperations96(file) {
  const {rows, excluded, attribute_sources} = JSON.parse(fs.readFileSync(file,"utf8"));
  const diffs = (policies, stale=false) => rows.flatMap(row => {
    const cedar = decide(row,policies,stale);
    return cedar === row.allowed ? [] : [{...row,cedar}];
  });
  const mismatches = diffs(policy);
  // 現在の管理権限を古いトークンで置き換え、失ったリーダー所属を復元する。
  const stale = diffs(policy,true);
  // 管理者制限を一操作だけ除去する負例。
  const widened = diffs(policy+'\npermit(principal, action == Action::"policy_read", resource);');
  // 作成者以外の正規リーダーも拒否する負例。
  const narrowed = diffs(policy+'\nforbid(principal, action == Action::"rule_approve", resource);');
  assert.ok(widened.some(row=>row.actor === "stale-admin" && row.operation === "policy_read" && row.cedar));
  assert.ok(narrowed.some(row=>row.actor === "leader" && row.operation === "rule_approve" && !row.cedar));
  assert.ok(stale.some(row=>row.actor === "stale-admin" && row.cedar));
  assert.ok(stale.some(row=>row.actor === "assigned" && !row.cedar));
  assert.ok(stale.some(row=>row.actor === "stale-leader" && row.cedar));
  assert.deepEqual(mismatches,[]);
  const minimal = (values, predicate) => values.find(predicate) ?? null;
  return {
    source:"tests/formal/operations96.cedar", cases:rows.length, excluded, attribute_sources,
    expectedAllows:rows.filter(row=>row.expected).length,
    expectedDenials:rows.filter(row=>!row.expected).length, differences:mismatches,
    widened:minimal(widened,row=>row.actor==="stale-admin"),
    narrowed:minimal(narrowed,row=>row.actor==="leader"),
    staleAdmin:minimal(stale,row=>row.actor==="stale-admin"),
    staleGrant:minimal(stale,row=>row.actor==="assigned"),
    staleLeader:minimal(stale,row=>row.actor==="stale-leader")
  };
};
