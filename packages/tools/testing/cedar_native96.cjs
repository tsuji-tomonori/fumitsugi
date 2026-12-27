const fs = require("node:fs");
const assert = require("node:assert/strict");
const { isAuthorized } = require("@cedar-policy/cedar-wasm/nodejs");
const policy = fs.readFileSync("tests/formal/native96.cedar", "utf8");
function decision(row, policies, stale=false) {
  const f=structuredClone(row.facts);
  if(stale&&row.case.startsWith("revoked-"))f.grant.status="承認済み";
  if(stale&&row.case.startsWith("removed-"))f.members.push(f.actor);
  const principal={type:"User",id:f.actor};
  const resource={type:"Version",id:"selected"};
  const grant=f.grant;
  const currentGrant=!!grant && grant.author===f.actor && grant.status==="承認済み" && grant.epoch===f.epoch
    && JSON.stringify(grant.steps)===JSON.stringify(f.route) && grant.votes.length===1 && f.leaders.includes(grant.votes[0]);
  const entities=[
    {uid:principal,parents:[],attrs:{member:f.members.includes(f.actor)}},
    {uid:resource,parents:[],attrs:{current:f.selected===f.published,released:f.released,currentGrant}},
  ];
  const r=isAuthorized({principal,resource,action:{type:"Action",id:row.operation},context:{},
    policies:{staticPolicies:policies},entities});
  assert.equal(r.type,"success",JSON.stringify(r));
  assert.deepEqual(r.response.diagnostics.errors,[]);
  return r.response.decision==="allow";
}
module.exports=function compareNative96(file){
  const {rows,attribute_sources}=JSON.parse(fs.readFileSync(file,"utf8"));
  const diffs=(p,stale=false)=>rows.flatMap(row=>{
    const cedar=decision(row,p,stale);
    return cedar===row.allowed?[]:[{...row,cedar}];
  });
  const choose=(xs,label)=>xs.find(row=>row.case===label)??null;
  const widen=diffs(policy+'\npermit(principal,action == Action::"native_archive",resource);');
  const narrow=diffs(policy+'\nforbid(principal,action == Action::"native_attachment",resource);');
  const old=diffs(policy.replace("resource.current && ",""));
  const unreleased=diffs(policy.replace("principal.member && resource.released","principal.member"));
  const stale=diffs(policy,true);
  const counterexamples={
    widened:choose(widen,"after-reader-archive-old"),
    narrowed:choose(narrow,"after-reader-attachment-new"),
    wrongVersion:choose(old,"after-owner-attachment-old"),
    unpublished:choose(unreleased,"before-editor-archive-draft"),
    revokedGrant:choose(stale,"revoked-reader-attachment"),
    staleEditor:choose(stale,"removed-editor-archive")
  };
  return {source:"tests/formal/native96.cedar",cases:rows.length,expectedAllows:rows.filter(x=>x.allowed).length,
    expectedDenials:rows.filter(x=>!x.allowed).length,differences:diffs(policy),counterexamples,attribute_sources,
    excluded:["上位制限なし・一段階閲覧承認・実SQLite合成原本。継承は既存Cedar比較に含む。全表計算状態、実JWT/DSQL、本番Cedar切替は対象外。"]};
};
