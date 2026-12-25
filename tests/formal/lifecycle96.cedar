// #96: independent comparison candidate. No production policy switch.
forbid(principal, action, resource) when { principal.disabled };

permit(principal, action in [Action::"settings", Action::"preview", Action::"publication_control"], resource)
when {
    principal in resource.upperAudience && principal in resource.documentAudience
    && principal in resource.projectMembers
    && (principal == resource.owner || principal in resource.projectLeaders)
};
permit(principal, action in [Action::"versions", Action::"draft_read", Action::"draft_save"], resource)
when {
    principal in resource.upperAudience && principal in resource.documentAudience
    && principal in resource.projectMembers
};
permit(principal, action == Action::"grant_revoke", resource)
when {
    resource.grantState == "承認済み"
    && principal in resource.upperAudience && principal in resource.documentAudience
    && (principal.currentAdmin || (principal == resource.owner && principal in resource.projectMembers)
        || principal in resource.scopeLeaders)
};
permit(principal, action == Action::"grant_withdraw", resource)
when {
    principal in resource.upperAudience && principal in resource.documentAudience
    && principal == resource.grantAuthor && resource.grantState == "承認待ち"
    && resource.grantEpoch == resource.epoch && resource.grantRouteMatches
    && resource.voteCount == 0
};
permit(principal, action == Action::"metrics", resource)
when { principal == resource.owner || ((principal.currentAdmin || principal.auditor) && principal in resource.scopeMembers) };
permit(principal, action == Action::"audit", resource)
when { (principal.currentAdmin || principal.auditor) && principal in resource.scopeMembers };
permit(principal, action in [Action::"notice", Action::"favorite"], resource)
when {
    principal in resource.upperAudience && principal in resource.documentAudience
    && (principal in resource.projectMembers || (
        principal == resource.grantAuthor && resource.grantState == "承認済み"
        && resource.grantEpoch == resource.epoch && resource.grantRouteMatches
        && resource.voteCount == 1 && resource.priorVoter in resource.projectLeaders
    ))
};
permit(principal, action == Action::"usage", resource)
when {
    (principal == resource.owner || ((principal.currentAdmin || principal.auditor) && principal in resource.scopeMembers))
    && principal in resource.upperAudience && principal in resource.documentAudience
    && (principal in resource.projectMembers || (
        principal == resource.grantAuthor && resource.grantState == "承認済み"
        && resource.grantEpoch == resource.epoch && resource.grantRouteMatches
        && resource.voteCount == 1 && resource.priorVoter in resource.projectLeaders
    ))
};
