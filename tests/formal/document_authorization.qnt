// 制限付き文書の公開・閲覧承認と失効直後の操作範囲
module document_authorization {
  pure def audience(actor: str, stage: str): bool =
    actor != "outside" and not(actor == "reader" and stage == "removed")
  pure def member(actor: str): bool = actor == "owner" or actor == "approver"
  pure def visible(actor: str, stage: str): bool =
    stage != "draft" and audience(actor, stage) and (member(actor) or (actor == "reader" and stage == "granted"))
  pure def permits(actor: str, stage: str, op: str): bool =
    if (op == "publish_vote") stage == "draft" and actor == "approver"
    else if (op == "access_vote") stage == "pending" and member(actor)
    else if (op == "workspace") audience(actor,stage) and member(actor)
    else Set("read", "attachment", "sections", "search", "citation").contains(op) and visible(actor,stage)
  var stage: str
  action init = stage' = "draft"
  action step = any {
    all { stage == "draft", stage' = "pending" },
    all { stage == "pending", stage' = "granted" },
    all { stage == "granted", stage' = "revoked" },
    all { stage == "revoked", stage' = "pending" },
    all { stage == "granted", stage' = "removed" },
    all { stage == "removed", stage' = "removed" },
  }
  val safe = all {
    not(permits("outside", stage, "attachment")),
    stage != "revoked" or not(permits("reader", stage, "citation")),
    stage != "removed" or not(permits("reader", stage, "read")),
    not(permits("owner", stage, "publish_vote")),
  }
  run revokeTest = init.then(step).then(step).expect(permits("reader",stage,"read"))
    .then(all { stage' = "revoked" }).expect(not(permits("reader",stage,"attachment")))
  run unknownTest = init.expect(not(permits("owner",stage,"unknown")))
}
