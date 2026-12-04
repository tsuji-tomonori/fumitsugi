permit(principal, action in [Action::"read", Action::"sections", Action::"attachment", Action::"search", Action::"citation"], resource)
when {
    resource.published && principal in resource.audience &&
    (principal in resource.editors || resource.readers.contains(principal))
};

permit(principal, action == Action::"workspace", resource)
when { principal in resource.audience && principal in resource.editors };

permit(principal, action == Action::"publish_vote", resource)
when { !resource.published && principal != resource.author && principal in resource.approvers };

permit(principal, action == Action::"access_vote", resource)
when { resource.pending && principal != resource.applicant && principal in resource.approvers };
