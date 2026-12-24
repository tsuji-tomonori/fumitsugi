// 固定公開履歴の独立比較候補。本番Cedarへの切替ではない。
permit(principal, action == Action::"archive", resource)
when {
    resource.archiveValid && resource.archivePublished && resource.archiveOwned
    && principal in resource.projectMembers && principal in resource.upperAudience && principal in resource.documentAudience
};
