// 表計算付き固定版・添付の独立比較候補。上位制限なしの限定fixture。
permit(principal, action in [Action::"native_read", Action::"native_attachment"], resource)
when {
  resource.current && resource.released && (principal.member || resource.currentGrant)
};
permit(principal, action == Action::"native_archive", resource)
when { principal.member && resource.released };
