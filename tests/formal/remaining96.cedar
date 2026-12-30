// #96: fixed scope of the remaining HTTP operations; not installed as production policy.
permit(principal, action in [Action::"identity", Action::"profile_read", Action::"profile_update", Action::"metadata"], resource);
permit(principal, action == Action::"groups_projection", resource)
when { principal.currentAdmin || principal in resource.projectMembers || principal in resource.verifiedSupervisors };
permit(principal, action in [Action::"documents_projection", Action::"shelf_projection", Action::"feed", Action::"message_read"], resource)
when {
    principal in resource.upperAudience && principal in resource.documentAudience
    && (principal in resource.projectMembers || (
        principal == resource.grantAuthor && resource.grantState == "承認済み"
        && resource.grantEpoch == resource.epoch && resource.grantRouteMatches
        && resource.voteCount == 1 && resource.priorVoter in resource.projectLeaders
    ))
};
permit(principal, action == Action::"message_foreign", resource)
when {
    principal == resource.recipient && principal in resource.upperAudience && principal in resource.documentAudience
    && (principal in resource.projectMembers || (
        principal == resource.grantAuthor && resource.grantState == "承認済み"
        && resource.grantEpoch == resource.epoch && resource.grantRouteMatches
        && resource.voteCount == 1 && resource.priorVoter in resource.projectLeaders
    ))
};
permit(principal, action == Action::"access_tasks", resource)
when {
    principal in resource.upperAudience && principal in resource.documentAudience
    && (principal == resource.grantAuthor || principal in resource.projectLeaders || (
        resource.grantState == "承認済み" && (principal.currentAdmin || principal in resource.scopeLeaders
          || (principal == resource.owner && principal in resource.projectMembers))
    ))
};
permit(principal, action in [Action::"self_activity", Action::"inquiry"], resource)
when { principal == resource.activityActor };
permit(principal, action in [Action::"bulletin", Action::"invite"], resource)
when { principal.currentAdmin };
permit(principal, action == Action::"group_create", resource)
when { principal.currentAdmin || principal in resource.upperLeaders };
permit(principal, action in [Action::"document_create", Action::"office_sync"], resource)
when { principal in resource.projectMembers && principal in resource.upperAudience && principal in resource.documentAudience };
permit(principal, action == Action::"revision", resource)
when { resource.routeUsable && principal in resource.projectMembers && principal in resource.upperAudience && principal in resource.documentAudience };
permit(principal, action == Action::"withdraw", resource)
when { principal == resource.draftAuthor && principal in resource.projectMembers && principal in resource.upperAudience && principal in resource.documentAudience };
permit(principal, action == Action::"access_request", resource)
when { resource.routeUsable && principal in resource.upperAudience && principal in resource.documentAudience };
permit(principal, action in [Action::"rule_list", Action::"rule_create"], resource)
when { principal in resource.projectMembers };
permit(principal, action == Action::"review_evaluate", resource)
when {
    principal in resource.projectLeaders && resource.approvedRule
    && principal in resource.upperAudience && principal in resource.documentAudience
};
permit(principal, action == Action::"review_read", resource)
when {
    principal in resource.projectMembers
    && principal in resource.upperAudience && principal in resource.documentAudience
};

// 新API: 申請対象の一覧と版ID・限定属性・停止状態を別の認可として扱う。
permit(principal, action == Action::"catalog_audience", resource)
when { resource.catalogActive && principal in resource.upperAudience && principal in resource.documentAudience };
permit(principal, action in [Action::"catalog_reference", Action::"catalog_paused"], resource)
when {
    resource.catalogActive && principal in resource.upperAudience && principal in resource.documentAudience
    && (principal in resource.projectMembers || (
        principal == resource.grantAuthor && resource.grantState == "承認済み"
        && resource.grantEpoch == resource.epoch && resource.grantRouteMatches
        && resource.voteCount == 1 && resource.priorVoter in resource.projectLeaders
    ))
};
permit(principal, action == Action::"catalog_metadata", resource)
when {
    resource.catalogActive && principal in resource.upperAudience && principal in resource.documentAudience
    && (principal.currentAdmin || principal in resource.metadataMembers)
    && (principal in resource.projectMembers || (
        principal == resource.grantAuthor && resource.grantState == "承認済み"
        && resource.grantEpoch == resource.epoch && resource.grantRouteMatches
        && resource.voteCount == 1 && resource.priorVoter in resource.projectLeaders
    ))
};
permit(principal, action == Action::"audit_records", resource)
when { (principal.currentAdmin || principal.auditor) && principal in resource.scopeMembers };
permit(principal, action in [Action::"audit_snapshot", Action::"audit_snapshot_revoked", Action::"audit_export_snapshot_revoked"], resource)
when {
    (principal.currentAdmin || principal.auditor) && principal in resource.scopeMembers
    && principal == resource.snapshotIssuer && resource.snapshotCurrent
};

// 作業一覧は停止した版も編集可能。利用集計は現在の業務範囲の公開中文書のみ。
permit(principal, action in [Action::"catalog_workspace", Action::"catalog_workspace_paused"], resource)
when { principal in resource.projectMembers && principal in resource.upperAudience && principal in resource.documentAudience };
permit(principal, action in [Action::"catalog_metrics", Action::"catalog_metrics_paused"], resource)
when {
    resource.catalogActive && principal in resource.upperAudience && principal in resource.documentAudience
    && (principal == resource.owner || ((principal.currentAdmin || principal.auditor) && principal in resource.scopeMembers))
};
