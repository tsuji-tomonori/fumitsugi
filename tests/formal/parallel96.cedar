// 名前指定の並列段階の独立比較候補。本番認可へ適用しない。
permit(principal, action in [Action::"publication", Action::"access"], resource)
when {
  principal.active && principal.member && principal != resource.applicant
  && resource.pending && resource.generationMatches && resource.stageKnown
  && principal == resource.assignee && !resource.completed
  && resource.dependenciesSatisfied && resource.priorEligible
};
