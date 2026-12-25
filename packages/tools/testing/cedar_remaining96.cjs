const fs=require("node:fs");
const {decision}=require("./cedar_lifecycle96.cjs");
const policy=fs.readFileSync("tests/formal/lifecycle96.cedar","utf8")+"\n"+fs.readFileSync("tests/formal/remaining96.cedar","utf8");
module.exports=function compareRemaining96(file){
  const {rows, inventory, attribute_sources}=JSON.parse(fs.readFileSync(file,"utf8"));
  const diffs=(policies,stale=false)=>rows.flatMap(row=>{
    const cedar=decision(row,policies,stale);
    return cedar===row.allowed?[]:[{...row,cedar}];
  });
  const differences=diffs(policy);
  const stale=diffs(policy,true);
  const wider=diffs(policy+'\npermit(principal, action == Action::"message_foreign", resource);');
  const ignoredTag=diffs(policy+'\npermit(principal, action == Action::"catalog_metadata", resource) when { principal in resource.projectMembers };');
  const transferableSnapshot=diffs(policy+'\npermit(principal, action == Action::"audit_snapshot", resource) when { (principal.currentAdmin || principal.auditor) && principal in resource.scopeMembers };');
  const narrower=diffs(policy+'\nforbid(principal, action == Action::"profile_read", resource);');
  const select=(all,actor,operation,permit)=>all.find(row=>row.actor===actor&&row.operation===operation&&row.cedar===permit)??null;
  const counterexamples={
    foreignReceipt:select(wider,"owner","message_foreign",true),
    deniedProfile:select(narrower,"writer","profile_read",false),
    staleInvitation:select(stale,"stale-admin","invite",true),
    lostCurrentAdmin:select(stale,"admin","invite",false),
    staleSupervisor:select(stale,"stale-upper","groups_projection",true),
    staleRevisionAudience:select(stale,"excluded-leader","revision",true),
    staleReviewEvidence:select(stale,"excluded-leader","review_evaluate",true),
    revokedNotice:select(stale,"reader-revoked","feed",true),
    oldEpoch:select(stale,"reader-epoch","message_read",true),
    oldVoter:select(stale,"reader-voter","documents_projection",true),
    removedAudience:select(stale,"reader-removed","shelf_projection",true),
    blockedRevision:select(stale,"leader","revision",true),
    blockedAccessRequest:select(stale,"leader","access_request",true),
    staleCatalogPause:select(stale,"reader-granted","catalog_paused",true),
    staleCatalogScope:select(stale,"excluded-leader","catalog_audience",true),
    staleCatalogGrant:select(stale,"reader-revoked","catalog_reference",true),
    ignoredMetadataMembership:select(ignoredTag,"writer","catalog_metadata",true),
    transferredAuditSnapshot:select(transferableSnapshot,"admin","audit_snapshot",true),
    staleWorkspaceAudience:select(stale,"excluded-leader","catalog_workspace",true),
    staleMetricsPause:select(stale,"owner","catalog_metrics_paused",true),
    revokedAuditPage:select(stale,"upper-auditor","audit_snapshot_revoked",true),
    revokedAuditExport:select(stale,"upper-auditor","audit_export_snapshot_revoked",true),
  };
  return {source:"tests/formal/remaining96.cedar",cases:rows.length,expectedAllows:rows.filter(row=>row.expected).length,
    expectedDenials:rows.filter(row=>!row.expected).length,inventory,attribute_sources,differences,counterexamples,
    excluded:["招待Lambdaは外部呼出しを合成応答に置換、実Cognitoやメール配信未実行。実JWT署名・DSQL・本番Cedar切替・各操作の全入力状態は対象外。"]};
};
