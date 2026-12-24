// 監査索引・再申請履歴・理由・個人データの有限保存不変条件
module storage_records {
  type Event = { id: int, actor: int, document: int, revision: int, trace: int }
  type Pointer = { id: int, trace: int }
  type History = { generation: int, status: str }
  type Decision = { generation: int, event: int, reviewer: int, reason: bool }
  type Person = { draft: int, attached: bool, favorite: bool, hidden: bool, read: bool }
  type State = {
    audits: Set[Event], indexes: Set[Pointer],
    generation: int, status: str, history: Set[History],
    decisions: Set[Decision], decisionsAudit: Set[Decision],
    a: Person, b: Person, beforeA: Person, beforeB: Person, last: int, published: int
  }
  pure val empty: Person = { draft: 0, attached: false, favorite: false, hidden: false, read: false }
  pure val initial: State = {
    audits: Set(), indexes: Set(),
    generation: 0, status: "none", history: Set(), decisions: Set(), decisionsAudit: Set(),
    a: empty, b: empty, beforeA: empty, beforeB: empty, last: 0, published: 1
  }
  pure val first: Event = { id: 1, actor: 1, document: 1, revision: 1, trace: 1 }
  pure val other: Event = { id: 2, actor: 2, document: 2, revision: 1, trace: 2 }
  var state: State
  action init = state' = initial

  // 監査本体と要求ID索引は同じ確定単位。既存キーの衝突・失敗は両方不変。
  pure def pointer(event: Event): Pointer = {id: event.id, trace: event.trace}
  pure def canRecord(s: State, event: Event, success: bool): bool =
    success and not(s.audits.exists(e => e.id == event.id))
  pure def record(s: State, event: Event, success: bool): State =
    if (canRecord(s,event,success))
      s.with("audits",s.audits.union(Set(event))).with("indexes",s.indexes.union(Set(pointer(event))))
    else s
  pure def remove(s: State, id: int): State =
    s.with("audits",s.audits.filter(e => e.id != id)).with("indexes",s.indexes.filter(e => e.id != id))

  // 一申請の世代・終結結果。再申請時は前の確定状態を新世代に上書きせず履歴として残す。
  pure def apply(s: State): State =
    if (s.status == "none")
      s.with("generation",s.generation+1).with("status","pending")
    else if (Set("returned","withdrawn","revoked").contains(s.status))
      s.with("history",s.history.union(Set({generation:s.generation,status:s.status})))
        .with("generation",s.generation+1).with("status","pending")
    else s
  pure def decide(s: State, expected: int, reviewer: int, accept: bool, reason: bool): State =
    if (s.status == "pending" and s.generation == expected and reviewer == 2) {
      val changed = s.with("generation",s.generation+1).with("status",if (accept) "granted" else "returned")
      val link = {generation:changed.generation,event:changed.generation,reviewer:reviewer,reason:reason}
      if (not(accept) or reason)
        changed.with("decisions",s.decisions.union(Set(link))).with("decisionsAudit",s.decisionsAudit.union(Set(link)))
      else changed
    } else s
  pure def withdraw(s: State, expected: int, actor: int): State =
    if (s.status == "pending" and s.generation == expected and actor == 1)
      s.with("generation",s.generation+1).with("status","withdrawn")
    else s
  pure def revoke(s: State, expected: int, actor: int): State =
    if (s.status == "granted" and s.generation == expected and actor == 2)
      s.with("generation",s.generation+1).with("status","revoked")
    else s

  // 二人・一文書・一通知の分離。所有者をキーに含み、他人の領域を更新しない。
  pure def person(s: State, actor: int): Person = if (actor == 1) s.a else s.b
  pure def update(s: State, actor: int, p: Person): State = {
    val recorded = s.with("beforeA",s.a).with("beforeB",s.b).with("last",actor)
    if (actor == 1) recorded.with("a",p) else recorded.with("b",p)
  }
  pure def save(s: State, actor: int, expected: int, attached: bool): State =
    if (expected == person(s,actor).draft)
      update(s,actor,person(s,actor).with("draft",expected+1).with("attached",attached))
    else s
  pure def favorite(s: State, actor: int, added: bool): State =
    update(s,actor,person(s,actor).with("favorite",added))
  pure def hide(s: State, actor: int): State =
    update(s,actor,person(s,actor).with("hidden",true))
  pure def readNotice(s: State, actor: int, recipient: int): State =
    if (actor == recipient) update(s,actor,person(s,actor).with("read",true)) else s

  action step = any {
    state' = record(state,first,true),
    state' = record(state,other,false),
    state' = remove(state,1),
    state' = apply(state),
    state' = decide(state,state.generation,2,true,true),
    state' = decide(state,state.generation,2,false,false),
    state' = decide(state,state.generation,1,true,true),
    state' = withdraw(state,state.generation,1),
    state' = revoke(state,state.generation,2),
    state' = save(state,1,state.a.draft,true),
    state' = save(state,2,state.b.draft,false),
    state' = favorite(state,1,true),
    state' = favorite(state,2,false),
    state' = hide(state,1),
    state' = readNotice(state,1,1),
    state' = readNotice(state,2,1)
  }
  val safe = all {
    state.indexes == state.audits.map(e => pointer(e)),
    state.audits.map(e => e.id).size() == state.audits.size(),
    state.history.forall(h => h.generation < state.generation and Set("returned","withdrawn","revoked").contains(h.status)),
    state.history.map(h => h.generation).size() == state.history.size(),
    state.decisions == state.decisionsAudit,
    state.decisions.forall(d => d.reviewer == 2 and d.event == d.generation and d.generation <= state.generation),
    state.published == 1,
    state.a.attached implies state.a.draft > 0,
    state.b.attached implies state.b.draft > 0,
    state.last == 1 implies state.b == state.beforeB,
    state.last == 2 implies state.a == state.beforeA
  }
  run auditAtomicTest = init.then(state' = record(state,first,true))
    .then(state' = record(state,other,false))
    .expect(state.audits == Set(first) and state.indexes == Set(pointer(first)))
    .then(state' = remove(state,1)).expect(state.audits == Set() and state.indexes == Set())
  run historyReapplyTest = init.then(state' = apply(state))
    .then(state' = withdraw(state,1,1)).then(state' = apply(state))
    .then(state' = decide(state,3,2,false,true)).then(state' = apply(state))
    .expect(state.generation == 5 and state.status == "pending" and state.history == Set(
      {generation:2,status:"withdrawn"},{generation:4,status:"returned"}))
  run linkedDecisionTest = init.then(state' = apply(state))
    .then(state' = decide(state,1,1,true,true)).expect(state.decisions == Set())
    .then(state' = decide(state,1,2,true,true))
    .then(state' = decide(state,1,2,false,true))
    .expect(state.status == "granted" and state.decisions == Set({generation:2,event:2,reviewer:2,reason:true})
      and state.decisions == state.decisionsAudit)
  run draftIsolationTest = init.then(state' = save(state,1,0,true)).then(state' = save(state,2,0,false))
    .then(state' = save(state,1,0,false)).expect(state.a.draft == 1 and state.a.attached and state.b.draft == 1)
    .then(state' = save(state,1,1,false)).expect(state.a.draft == 2 and not(state.a.attached) and state.published == 1)
  run favoriteIsolationTest = init.then(state' = favorite(state,1,true)).then(state' = favorite(state,2,true))
    .then(state' = favorite(state,1,false)).expect(not(state.a.favorite) and state.b.favorite)
  run hiddenIsolationTest = init.then(state' = favorite(state,1,true)).then(state' = hide(state,1))
    .expect(state.a.favorite and state.a.hidden and not(state.b.hidden))
  run receiptIsolationTest = init.then(state' = readNotice(state,1,1)).then(state' = readNotice(state,2,1))
    .expect(state.a.read and not(state.b.read)).then(state' = readNotice(state,2,2)).expect(state.a.read and state.b.read)
}
