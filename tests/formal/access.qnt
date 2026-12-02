// 閲覧承認の取消と再申請
module access {
  type Status = NoneYet | Pending | Granted | Revoked
  var request: { status: Status, generation: int }
  action init = request' = { status: NoneYet, generation: 0 }
  action change(expected: int, target: Status): bool = all {
    expected == request.generation,
    request' = { status: target, generation: expected + 1 }
  }
  action apply = all { request.status == NoneYet or request.status == Revoked, change(request.generation, Pending) }
  action grant = all { request.status == Pending, change(request.generation, Granted) }
  def canRevoke(expected: int, manager: bool): bool = manager and request.status == Granted and expected == request.generation
  action revoke(expected: int, manager: bool): bool = all { canRevoke(expected, manager), change(expected, Revoked) }
  action step = any { apply, grant, revoke(request.generation, true) }
  val safe = request.status != Revoked or request.generation >= 3
  run revokeAndReapplyTest = init.then(apply).then(grant).then(revoke(2, true))
    .expect(request.status == Revoked).then(apply).expect(request.status == Pending)
  run staleRevokeTest = init.then(apply).then(grant).expect(not(canRevoke(1, true)))
  run unrelatedUserTest = init.then(apply).then(grant).expect(not(canRevoke(2, false)))
}
