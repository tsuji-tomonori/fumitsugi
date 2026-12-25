const fs = require("node:fs");
const assert = require("node:assert/strict");
const { isAuthorized } = require("@cedar-policy/cedar-wasm/nodejs");
const policy = fs.readFileSync("tests/formal/parallel96.cedar", "utf8");
const user = id => ({ type: "User", id });
function decision(row, policies, stale=false) {
  const f = structuredClone(row.facts);
  if (stale) f.members = [...new Set([...f.members, ...f.voters])];
  const selected = f.plan.find(item => item.id === f.selected);
  const priorEligible = f.voters.every((voter,i) =>
    f.members.includes(voter) && !f.disabled.includes(voter)
      && f.plan.find(item => item.id === f.completed[i])?.assignee === "person/" + voter);
  const principal = user(f.actor);
  const resource = {type:"Stage",id:"selected"};
  const people = new Set([f.actor, f.applicant, selected?.assignee.slice(7) || "missing"]);
  const entities = [...people].map(id => ({
    uid:user(id), parents:[], attrs:{active:!f.disabled.includes(id), member:f.members.includes(id)}
  }));
  entities.push({
    uid:resource, parents:[], attrs:{
      applicant:{__entity:user(f.applicant)}, assignee:{__entity:user(selected?.assignee.slice(7) || "missing")},
      pending:f.pending, generationMatches:f.generation===f.requested, stageKnown:!!selected,
      completed:f.completed.includes(f.selected),
      dependenciesSatisfied:!!selected && selected.after.every(key=>f.completed.includes(key)),
      priorEligible
    }
  });
  const result = isAuthorized({principal,action:{type:"Action",id:row.channel},resource,context:{},
    policies:{staticPolicies:policies},entities});
  assert.equal(result.type,"success",JSON.stringify(result));
  assert.deepEqual(result.response.diagnostics.errors,[]);
  return result.response.decision==="allow";
}
module.exports=function compareParallel96(file) {
  const {rows,attribute_sources}=JSON.parse(fs.readFileSync(file,"utf8"));
  const compare=(source,stale=false)=>rows.flatMap(row=>{
    const cedar=decision(row,source,stale);
    return cedar===row.allowed?[]:[{...row,cedar}];
  });
  const choose=(differences,label)=>differences.find(row=>row.case===label)??null;
  const expanded=compare(policy+'\npermit(principal,action == Action::"publication",resource);');
  const reduced=compare(policy+'\nforbid(principal,action == Action::"access",resource);');
  const early=compare(policy.replace("resource.dependenciesSatisfied && ",""));
  const staleGeneration=compare(policy.replace(" && resource.generationMatches",""));
  const repeated=compare(policy.replace(" && !resource.completed",""));
  const closed=compare(policy.replace("resource.pending && ",""));
  const prior=compare(policy.replace(" && resource.priorEligible",""));
  const staleMember=compare(policy,true);
  const unknown=rows.map(row=>({...row, channel:"unknown"})).filter(row=>decision(row,policy));
  const counterexamples={
    widened:choose(expanded,"pub-foreign"),
    narrowed:choose(reduced,"access-a"),
    premature:choose(early,"pub-early-join"),
    staleGeneration:choose(staleGeneration,"pub-stale"),
    repeated:choose(repeated,"pub-repeated"),
    priorLost:choose(prior,"access-prior-lost"),
    staleMember:choose(staleMember,"access-prior-lost")
  };
  // 終了済みは全段階が投票済みのため、pendingだけを消す単独変異はこの固定ケースでは等価。
  assert.deepEqual(closed,[]);
  assert.deepEqual(unknown,[]);
  return {source:"tests/formal/parallel96.cedar",cases:rows.length,
    expectedAllows:rows.filter(row=>row.allowed).length,expectedDenials:rows.filter(row=>!row.allowed).length,
    differences:compare(policy),counterexamples,attribute_sources,
    excluded:["名前指定の固定DAG・条件成立/不成立・確定世代・所属取消のみ。管理者段階等の全組合せ、実JWT/実DSQL、本番Cedar切替は未検証。終了済み単独変異は固定ケースで等価。"]};
};
