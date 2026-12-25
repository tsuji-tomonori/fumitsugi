const fs=require("node:fs");
const assert=require("node:assert/strict");
const {decision}=require("./cedar_lifecycle96.cjs");
const base=fs.readFileSync("tests/formal/lifecycle96.cedar","utf8");
const archive=fs.readFileSync("tests/formal/archive96.cedar","utf8");
module.exports=function compareArchive96(file){
  const {rows,route,attribute_sources}=JSON.parse(fs.readFileSync(file,"utf8"));
  const diffs=(policy,update=row=>row)=>rows.flatMap(row=>{
    const cedar=decision(update(structuredClone(row)),policy);
    return cedar===row.allowed?[]:[{...row,cedar}];
  });
  const policy=base+"\n"+archive,differences=diffs(policy);
  const widened=diffs(policy+'\npermit(principal,action == Action::"archive",resource);');
  const narrowed=diffs(policy+'\nforbid(principal,action == Action::"archive",resource);');
  const missingPublication=diffs(base+"\n"+archive.replace("resource.archivePublished && ",""));
  const missingOwner=diffs(base+"\n"+archive.replace(" && resource.archiveOwned",""));
  const staleMembership=diffs(policy,row=>{
    if(row.scenario==="membership_lost")row.facts.groups[row.facts.scopeGroups[0]].members.push("writer");
    return row;
  });
  const staleAudience=diffs(policy,row=>{
    if(row.scenario==="audience_lost")row.facts.groups["doc-audience"].members.push("owner");
    return row;
  });
  const malformed=diffs(base+"\n"+archive.replace(
    "resource.archiveValid && resource.archivePublished && resource.archiveOwned",
    "((resource.archivePublished && resource.archiveOwned) || !resource.archiveValid)"
  ));
  const select=(all,actor,scenario,permit)=>all.find(row=>row.actor===actor&&row.scenario===scenario&&row.cedar===permit)??null;
  const counterexamples={
    widened:select(widened,"reader-granted","old",true),
    narrowed:select(narrowed,"writer","old",false),
    unpublished:select(missingPublication,"owner","unpublished",true),
    wrongOwner:select(missingOwner,"leader","foreign",true),
    missingRevision:select(missingOwner,"owner","missing",true),
    lostEditor:select(staleMembership,"writer","membership_lost",true),
    lostAudience:select(staleAudience,"owner","audience_lost",true),
    malformed:select(malformed,"owner","malformed",true),
  };
  assert.deepEqual(differences,[]);
  assert.ok(Object.values(counterexamples).every(Boolean),"固定公開履歴の変異検出が不足");
  return {source:"tests/formal/archive96.cedar",route,cases:rows.length,
    expectedAllows:rows.filter(row=>row.expected).length,expectedDenials:rows.filter(row=>!row.expected).length,
    attribute_sources,differences,counterexamples,
    excluded:["合成JWT・SQLite・原本の固定ケース。全入力・実DSQLの並行性・本番Cedar切替は未検証。"]};
};
