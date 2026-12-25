const fs = require("node:fs");
const assert = require("node:assert/strict");
const { isAuthorized } = require("@cedar-policy/cedar-wasm/nodejs");
const uid = (type,id) => ({type,id});
const ref = (type,id) => ({__entity: uid(type,id)});
const group = id => uid("Group",id);
const user = id => uid("User",id);
const policy = fs.readFileSync("tests/formal/lifecycle96.cedar","utf8");

// 実DBの確定行をCedarの所属グラフに写す。期待許可表や実装の判定結果を属性にしない。
function decision(row, policies, stale=false) {
  const facts=structuredClone(row.facts), actor=row.actor;
  const project=facts.scopeGroups[0], groups=facts.groups;
  const upper= facts.scopeGroups.slice(1).flatMap(key=>groups[key].viewers);
  const docViewers=groups["document-viewers"].viewers;
  assert.equal(upper.length,1,"祖先の閲覧制限を明示");
  assert.equal(docViewers.length,1,"文書の閲覧制限を明示");
  assert.deepEqual(facts.accessRoute,["project_leader"],"対象はこの順次経路だけ");
  if(stale){
    facts.currentAdmin=facts.tokenAdmin;
    if(actor==="stale-upper"){
      groups[facts.scopeGroups.at(-1)].leaders.push(actor);
      if(facts.extra)facts.extra.verifiedSupervisors.push(actor);
    }
    if(actor==="excluded-leader")groups[upper[0]].members.push(actor);
    if(actor==="reader-removed")groups[docViewers[0]].members.push(actor);
    if(actor==="reader-revoked")facts.grant.status="承認済み";
    if(actor==="reader-epoch")facts.grant.epoch=facts.epoch;
    if(actor==="reader-voter")facts.grant.votes=["leader"];
    if(facts.extra){
      facts.extra.routeUsable=true;
      if(row.operation==="catalog_paused"||row.operation==="catalog_metrics_paused")facts.extra.catalogActive=true;
      if(actor==="upper-auditor"&&(row.operation==="audit_snapshot_revoked"||row.operation==="audit_export_snapshot_revoked")){
        groups[facts.scopeGroups.at(-1)].leaders.push(actor);
        facts.extra.snapshotCurrent=true;
      }
    }
  }
  const entities=[
    {uid:group("scope-members"),attrs:{},parents:[]},
    {uid:group("scope-leaders"),attrs:{},parents:[group("scope-members")]},
    {uid:group("verified-supervisors"),attrs:{},parents:[]},
    {uid:group("no-metadata-group"),attrs:{},parents:[]},
  ];
  const extra=facts.extra||{verifiedSupervisors:[],activityActor:"no-actor",recipient:"no-recipient",draftAuthor:"no-draft",approvedRule:false,routeUsable:true,catalogActive:true,metadataGroup:"no-metadata-group",snapshotIssuer:"no-snapshot",snapshotCurrent:false,snapshotHash:"",snapshotAsOf:""};
  const persons=new Set([actor,facts.owner,"no-grant",...(facts.grant?.votes||[]),extra.activityActor,extra.recipient,extra.draftAuthor,extra.snapshotIssuer]);
  for(const [name,g] of Object.entries(groups)){
    if(name==="document-viewers")continue;
    const scoped=facts.scopeGroups.includes(name);
    entities.push({uid:group(name),attrs:{},parents:scoped?[group("scope-members")]:[]});
    entities.push({uid:group("leaders:"+name),attrs:{},parents:[group(name),...(scoped?[group("scope-leaders")]:[])]});
    for(const id of [...g.leaders,...g.members])persons.add(id);
  }
  for(const id of persons){
    const parents=[];
    for(const [name,g] of Object.entries(groups)){
      if(name==="document-viewers")continue;
      if(g.leaders.includes(id))parents.push(group("leaders:"+name));
      else if(g.members.includes(id))parents.push(group(name));
    }
    if(extra.verifiedSupervisors.includes(id))parents.push(group("verified-supervisors"));
    entities.push({uid:user(id),attrs:{currentAdmin:id===actor&&facts.currentAdmin,auditor:id===actor&&facts.tokenAuditor,disabled:id===actor&&facts.disabled},parents});
  }
  const grant=facts.grant;
  const res=uid("Document","doc");
  entities.push({uid:res,parents:[],attrs:{
    owner:ref("User",facts.owner),projectMembers:ref("Group",project),projectLeaders:ref("Group","leaders:"+project),
    scopeMembers:ref("Group","scope-members"),scopeLeaders:ref("Group","scope-leaders"),
    upperAudience:ref("Group",upper[0]),documentAudience:ref("Group",docViewers[0]),
    verifiedSupervisors:ref("Group","verified-supervisors"),upperLeaders:ref("Group","leaders:"+facts.scopeGroups.at(-1)),
    activityActor:ref("User",extra.activityActor),recipient:ref("User",extra.recipient),draftAuthor:ref("User",extra.draftAuthor),approvedRule:extra.approvedRule,
    routeUsable:extra.routeUsable,catalogActive:extra.catalogActive,metadataMembers:ref("Group",extra.metadataGroup),
    snapshotIssuer:ref("User",extra.snapshotIssuer),snapshotCurrent:extra.snapshotCurrent,
    archiveValid:facts.archive?.valid??false,archivePublished:facts.archive?.published??false,
    archiveOwned:facts.archive?.owned??false,
    epoch:facts.epoch,grantState:grant?.status||"なし",grantEpoch:grant?.epoch??-1,
    grantAuthor:ref("User",grant?.author||"no-grant"),priorVoter:ref("User",grant?.votes[0]||"no-grant"),
    voteCount:grant?.votes.length??0,grantRouteMatches:JSON.stringify(grant?.steps)===JSON.stringify(facts.accessRoute)
  }});
  const result=isAuthorized({principal:user(actor),resource:res,action:uid("Action",row.operation),context:{},policies:{staticPolicies:policies},entities});
  assert.equal(result.type,"success",JSON.stringify(result));
  assert.deepEqual(result.response.diagnostics.errors,[]);
  return result.response.decision==="allow";
}
module.exports=function compareLifecycle96(file){
  const {rows,attribute_sources,inventory}=JSON.parse(fs.readFileSync(file,"utf8"));
  const diffs=(policies,stale=false)=>rows.flatMap(row=>{
    const cedar=decision(row,policies,stale);
    return cedar===row.allowed?[]:[{...row,cedar}];
  });
  const differences=diffs(policy);
  const stale=diffs(policy,true);
  const wider=diffs(policy+'\npermit(principal, action == Action::"settings", resource);');
  const narrower=diffs(policy+'\nforbid(principal, action == Action::"draft_read", resource);');
  const select=(all,actor,operation,permit)=>all.find(row=>row.actor===actor&&row.operation===operation&&row.cedar===permit)??null;
  const counterexamples={
    widened:select(wider,"excluded-leader","settings",true),
    narrowed:select(narrower,"writer","draft_read",false),
    staleAdmin:select(stale,"stale-admin","grant_revoke",true),
    staleGrant:select(stale,"admin","grant_revoke",false),
    staleParent:select(stale,"stale-upper","audit",true),
    staleInheritedAudience:select(stale,"excluded-leader","settings",true),
    revoked:select(stale,"reader-revoked","notice",true),
    oldEpoch:select(stale,"reader-epoch","notice",true),
    oldVoter:select(stale,"reader-voter","notice",true),
    removedAudience:select(stale,"reader-removed","notice",true),
  };
  return {source:"tests/formal/lifecycle96.cedar",cases:rows.length,expectedAllows:rows.filter(row=>row.expected).length,
    expectedDenials:rows.filter(row=>!row.expected).length,attribute_sources,inventory,
    excluded:["実Cognito/JWT署名、実DSQL並行性、新DAG、全入力状態、本番Cedar切替は検証していない。"],
    differences,counterexamples};
};

module.exports.decision=decision;
