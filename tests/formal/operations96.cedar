// #96: separate candidate, not a production authorization engine.
// A disabled identity cannot exercise any protected operation.
forbid(principal, action, resource) when { principal.disabled };

permit(principal, action in [
    Action::"policy_read", Action::"policy_write", Action::"metadata_write",
    Action::"move_preview", Action::"inbox"
], resource) when { principal.currentAdmin };

permit(principal, action == Action::"move_commit", resource)
when { principal.currentAdmin && principal == resource.receiptOwner };

permit(principal, action == Action::"group_edit", resource)
when { principal.currentAdmin || principal in resource.projectLeaders };

permit(principal, action == Action::"roster", resource)
when {
    principal.currentAdmin || principal in resource.projectMembers
    || principal in resource.verifiedParentManagers
};

permit(principal, action in [Action::"organization_audit", Action::"audit_export"], resource)
when {
    (principal.currentAdmin || principal.auditor) && principal in resource.organizationScope
};

permit(principal, action == Action::"private_answer", resource)
when { principal == resource.reporter || (principal.currentAdmin && principal == resource.assignee) };

permit(principal, action == Action::"answer", resource)
when {
    principal.currentAdmin && principal == resource.assignee
    && principal != resource.reporter && resource.inProgress
};

permit(principal, action == Action::"rule_approve", resource)
when {
    principal in resource.projectLeaders && principal != resource.author && !resource.approved
};
