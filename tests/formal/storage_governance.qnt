// 設定世代・組織確認票・問い合わせ・周知・規程の有限状態
module storage_governance {
  type Version = {generation: int, value: bool}
  type Inquiry = {generation: int, status: str, assignee: int, events: List[int], receipt: bool}
  type State = {
    field: Version, policy: Version, group: Version, aProfile: Version, bProfile: Version,
    parent: int, groupExists: bool, organizationReceipt: int, orgAudit: Set[int],
    bulletinPreview: int, bulletins: Set[int], inquiry: Inquiry,
    published: int, queued: Set[int], notices: Set[int], everPublished: Set[int],
    approvedBy: int, ruleProject: int, evaluated: Set[int], exported: Set[int], emptyExports: Set[int]
  }
  pure val zero: Version = {generation:0,value:false}
  pure val initial: State = {
    field:zero, policy:zero, group:zero, aProfile:zero, bProfile:zero,
    parent:1,groupExists:true,organizationReceipt:-1,orgAudit:Set(),
    bulletinPreview:-1,bulletins:Set(),
    inquiry:{generation:0,status:"open",assignee:0,events:List(1),receipt:false},
    published:0,queued:Set(),notices:Set(),everPublished:Set(),
    approvedBy:0,ruleProject:1,evaluated:Set(),exported:Set(),emptyExports:Set()
  }
  var state: State
  action init = state' = initial

  // 二役割・二人、一つの設定行につき世代一致時だけ変更する。
  pure def setting(v: Version, allowed: bool, expected: int, value: bool): Version =
    if (allowed and v.generation == expected) {generation:expected+1,value:value} else v
  pure def configure(s: State, target: str, actor: int, expected: int, value: bool): State =
    if (target == "field") s.with("field",setting(s.field,actor == 2,expected,value))
    else if (target == "policy") s.with("policy",setting(s.policy,actor == 2,expected,value))
    else if (target == "a") s.with("aProfile",setting(s.aProfile,actor == 1,expected,value))
    else s.with("bProfile",setting(s.bProfile,actor == 2,expected,value))
  pure def changeGroup(s: State, actor: int, expected: int, parent: int, member: bool): State =
    if (s.groupExists and parent == s.parent) s.with("group",setting(s.group,actor == 2,expected,member)) else s
  // 一対象の集合・世代を確認票に結ぶ。同一票は再実行しない。
  pure def previewOrg(s: State, actor: int): State =
    if (actor == 2 and s.groupExists) s.with("organizationReceipt",s.group.generation) else s
  pure def applyOrg(s: State, actor: int, ticket: int): State =
    if (actor == 2 and s.groupExists and not(s.orgAudit.contains(ticket)) and ticket >= 0
      and ticket == s.organizationReceipt and ticket == s.group.generation)
      s.with("orgAudit",s.orgAudit.union(Set(ticket))).with("groupExists",false)
    else s
  // 周知の有限受取人集合を表すmembership boolean。プレビュー後の宛先変更を拒否。
  pure def previewBulletin(s: State, actor: int): State =
    if (actor == 2 and s.groupExists) s.with("bulletinPreview",if (s.group.value) 1 else 0) else s
  pure def sendBulletin(s: State, actor: int, receipt: int): State =
    if (actor == 2 and s.groupExists and receipt >= 0 and receipt == s.bulletinPreview
      and receipt == (if (s.group.value) 1 else 0))
      s.with("bulletins",s.bulletins.union(Set(receipt)))
    else s
  pure def bulletinVisible(s: State): bool = s.groupExists and s.group.value and s.bulletins.contains(1)

  // 一受付、本人=1、担当者=2/3。各確定遷移は世代・監査一件を同時に増やす。
  pure def transition(q: Inquiry, actor: int, expected: int, op: str): Inquiry = {
    val admin = Set(2,3).contains(actor)
    val admit = expected == q.generation and any {
      op == "take" and admin and q.status == "open",
      op == "handover" and admin and q.status == "working" and q.assignee != actor,
      op == "answer" and admin and q.status == "working" and q.assignee == actor,
      op == "confirm" and actor == 1 and q.status == "answered"
    }
    if (not(admit)) q
    else {
      val nextStatus = if (op == "answer") "answered" else if (op == "confirm") "closed" else "working"
      {generation:q.generation+1,status:nextStatus,
        assignee:if (op == "take" or op == "handover") actor else q.assignee,
        events:q.events.append(actor),receipt:q.receipt or op == "answer"}
    }
  }
  pure def inquire(s: State, actor: int, expected: int, op: str): State = s.with("inquiry",transition(s.inquiry,actor,expected,op))
  pure def inquiryVisible(s: State, actor: int): bool = actor == 1 and s.inquiry.status == "answered"

  // 現在の公開版に一致するworkerだけが通知を登録し、同一版の再配送で増やさない。
  pure def publish(s: State, version: int): State =
    if (version > s.published)
      s.with("published",version).with("queued",s.queued.union(Set(version)))
        .with("everPublished",s.everPublished.union(Set(version)))
    else s
  pure def deliver(s: State, version: int): State =
    if (s.queued.contains(version)) {
      val removed = s.with("queued",s.queued.exclude(Set(version)))
      if (s.published == version) removed.with("notices",s.notices.union(Set(version))) else removed
    } else s
  pure def approveRule(s: State, actor: int, project: int): State =
    if (actor == 2 and project == s.ruleProject and s.approvedBy == 0) s.with("approvedBy",actor) else s
  pure def evaluate(s: State, actor: int, project: int, version: int, visible: bool, quoteMatches: bool): State =
    if (actor == 2 and project == s.ruleProject and s.approvedBy == 2
      and visible and quoteMatches and version > 0 and version == s.published)
      s.with("evaluated",s.evaluated.union(Set(version))) else s
  // 二つの固定監査要求。無認可は記録しない。成功した範囲外検索は空の出力として記録。
  pure def exportAudit(s: State, allowed: bool, request: int, scope: int): State =
    if (allowed and not(s.exported.contains(request))) {
      val recorded = s.with("exported",s.exported.union(Set(request)))
      if (scope == 1) recorded else recorded.with("emptyExports",s.emptyExports.union(Set(request)))
    } else s

  action step = any {
    state' = configure(state,"field",2,state.field.generation,true),
    state' = configure(state,"field",1,state.field.generation,false),
    state' = configure(state,"policy",2,state.policy.generation,true),
    state' = configure(state,"policy",2,state.policy.generation-1,false),
    state' = configure(state,"a",1,state.aProfile.generation,true),
    state' = configure(state,"b",2,state.bProfile.generation,false),
    state' = changeGroup(state,2,state.group.generation,1,not(state.group.value)),
    state' = changeGroup(state,2,state.group.generation,2,true),
    state' = previewOrg(state,2),
    state' = applyOrg(state,2,state.organizationReceipt),
    state' = previewBulletin(state,2),
    state' = sendBulletin(state,2,state.bulletinPreview),
    state' = inquire(state,2,state.inquiry.generation,"take"),
    state' = inquire(state,3,state.inquiry.generation,"handover"),
    state' = inquire(state,2,state.inquiry.generation,"answer"),
    state' = inquire(state,3,state.inquiry.generation,"answer"),
    state' = inquire(state,1,state.inquiry.generation,"confirm"),
    state' = inquire(state,1,state.inquiry.generation,"answer"),
    state' = publish(state,1),
    state' = publish(state,2),
    state' = deliver(state,1),
    state' = deliver(state,2),
    state' = approveRule(state,2,1),
    state' = approveRule(state,1,1),
    state' = evaluate(state,2,1,state.published,true,true),
    state' = evaluate(state,2,2,state.published,true,true),
    state' = evaluate(state,2,1,state.published,false,true),
    state' = exportAudit(state,true,1,1),
    state' = exportAudit(state,false,2,1),
    state' = exportAudit(state,true,2,2)
  }
  val safe = all {
    state.parent == 1,
    state.orgAudit.forall(g => g <= state.group.generation),
    not(state.groupExists) implies state.orgAudit.size() == 1,
    state.bulletins.subseteq(Set(0,1)),
    state.inquiry.events.length() == state.inquiry.generation+1,
    state.inquiry.events[0] == 1,
    state.inquiry.receipt == Set("answered","closed").contains(state.inquiry.status),
    state.inquiry.status == "closed" implies state.inquiry.events[state.inquiry.generation] == 1,
    state.queued.subseteq(state.everPublished),
    state.notices.subseteq(state.everPublished),
    state.evaluated.subseteq(state.everPublished),
    state.evaluated.size() > 0 implies state.approvedBy == 2,
    state.approvedBy == 0 or state.approvedBy == 2,
    state.ruleProject == 1,
    state.exported.subseteq(Set(1,2)),
    state.emptyExports.subseteq(state.exported)
  }
  run settingsTest = init.then(state' = configure(state,"field",2,0,true))
    .then(state' = configure(state,"field",1,1,false))
    .then(state' = configure(state,"policy",2,0,true))
    .then(state' = configure(state,"policy",2,0,false))
    .expect(state.field == {generation:1,value:true} and state.policy == {generation:1,value:true})
  run profileTest = init.then(state' = configure(state,"a",1,0,true))
    .then(state' = configure(state,"a",2,1,false)).then(state' = configure(state,"a",1,0,false))
    .then(state' = configure(state,"b",2,0,true))
    .expect(state.aProfile == {generation:1,value:true} and state.bProfile == {generation:1,value:true})
  run groupOrgTest = init.then(state' = changeGroup(state,2,0,1,true))
    .then(state' = previewOrg(state,2)).then(state' = changeGroup(state,2,1,2,false))
    .then(state' = changeGroup(state,2,1,1,true)).then(state' = applyOrg(state,2,1))
    .expect(state.orgAudit == Set() and state.group.generation == 2)
    .then(state' = previewOrg(state,2)).then(state' = applyOrg(state,2,2)).then(state' = applyOrg(state,2,2))
    .expect(state.orgAudit == Set(2) and state.group.generation == 2 and not(state.groupExists))
  run bulletinTest = init.then(state' = changeGroup(state,2,0,1,true))
    .then(state' = previewBulletin(state,2)).then(state' = sendBulletin(state,2,1))
    .then(state' = sendBulletin(state,2,1)).expect(bulletinVisible(state) and state.bulletins == Set(1))
    .then(state' = changeGroup(state,2,1,1,false)).then(state' = sendBulletin(state,2,1))
    .expect(not(bulletinVisible(state)) and state.bulletins == Set(1))
  run inquiryTest = init.then(state' = inquire(state,2,0,"take"))
    .then(state' = inquire(state,3,1,"handover")).then(state' = inquire(state,2,2,"answer"))
    .expect(state.inquiry.status == "working" and state.inquiry.generation == 2 and not(state.inquiry.receipt))
    .then(state' = inquire(state,3,2,"answer")).then(state' = inquire(state,3,2,"answer"))
    .expect(inquiryVisible(state,1) and not(inquiryVisible(state,3)) and state.inquiry.events == List(1,2,3,3))
    .then(state' = inquire(state,1,3,"confirm")).then(state' = inquire(state,1,3,"confirm"))
    .expect(state.inquiry.generation == 4 and state.inquiry.receipt and not(inquiryVisible(state,1))
      and state.inquiry.events == List(1,2,3,3,1))
  run noticeTest = init.then(state' = deliver(state,1)).expect(state.notices == Set())
    .then(state' = publish(state,1)).then(state' = deliver(state,1)).then(state' = deliver(state,1))
    .expect(state.notices == Set(1) and state.queued == Set())
  run reviewTest = init.then(state' = publish(state,1))
    .then(state' = approveRule(state,1,1)).then(state' = evaluate(state,2,1,1,true,true))
    .expect(state.evaluated == Set())
    .then(state' = approveRule(state,2,1)).then(state' = evaluate(state,2,1,1,true,false))
    .then(state' = evaluate(state,2,1,1,true,true)).then(state' = publish(state,2))
    .then(state' = evaluate(state,2,1,1,true,true)).then(state' = evaluate(state,2,2,2,true,true))
    .expect(state.approvedBy == 2 and state.evaluated == Set(1))
  run auditExportTest = init.then(state' = exportAudit(state,false,2,1)).then(state' = exportAudit(state,true,2,2))
    .then(state' = exportAudit(state,true,1,1)).expect(state.exported == Set(1,2) and state.emptyExports == Set(2))
}
