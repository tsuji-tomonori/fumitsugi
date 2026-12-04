// 管理権限の変更と古い確認結果の失効
module admin {
  var admins: Set[int]
  var generation: int
  action init = all { admins' = Set(0, 1), generation' = 0 }
  def allowed(actor: int, target: int, expected: int): bool =
    admins.contains(actor) and actor != target and generation == expected
  action change(actor: int, target: int, expected: int, grant: bool): bool = all {
    allowed(actor, target, expected),
    admins' = if (grant) admins.union(Set(target)) else admins.exclude(Set(target)),
    generation' = generation + 1,
  }
  action step = {
    nondet actor = Set(0,1,2).oneOf()
    nondet target = Set(0,1,2).oneOf()
    nondet grant = Set(true,false).oneOf()
    change(actor,target,generation,grant)
  }
  val safe = admins.size() >= 1
  run revokeTest = init.then(change(0,1,0,false)).expect(not(allowed(1,0,1)))
  run staleTest = init.then(change(0,1,0,false)).expect(not(allowed(0,2,0)))
  run selfTest = init.expect(not(allowed(0,0,0)))
}
