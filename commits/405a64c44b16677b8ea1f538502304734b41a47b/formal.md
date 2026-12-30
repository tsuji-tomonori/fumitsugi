# 形式仕様の検証条件

## 規程レビューの三値判定

Leanによる証明 · `Decision.lean`

```lean
import Std

inductive Verdict where
  | pass | fail | unknown
  deriving DecidableEq, Repr

def policyVerdict (xs : List (Option Bool)) : Verdict :=
  if some false ∈ xs then .fail
  else if xs = [] ∨ none ∈ xs then .unknown
  else .pass

-- 適合するのは、判定材料が一つ以上あり、すべて真のときに限る。
theorem pass_iff (xs : List (Option Bool)) :
    policyVerdict xs = .pass ↔ xs ≠ [] ∧ none ∉ xs ∧ some false ∉ xs := by
  by_cases h : some false ∈ xs <;> by_cases e : xs = [] <;> by_cases u : none ∈ xs <;> simp_all [policyVerdict]

-- 不適合になるのは、偽の判定材料が一つ以上あるときに限る。
theorem fail_iff (xs : List (Option Bool)) :
    policyVerdict xs = .fail ↔ some false ∈ xs := by
  by_cases h : some false ∈ xs <;> by_cases e : xs = [] <;> by_cases u : none ∈ xs <;> simp_all [policyVerdict]

def main (args : List String) : IO Unit := do
  for arg in args do
    let facts := arg.toList.map fun c => if c == '1' then some true else if c == '0' then some false else none
    IO.println (repr (policyVerdict facts))
```

## 閲覧承認の取消と再申請

Quintによる状態遷移の検査 · `access.qnt`

```quint
module access {
  type Status = NoneYet | Pending | Granted | Revoked | Withdrawn
  var request: { status: Status, generation: int }
  action init = request' = { status: NoneYet, generation: 0 }
  action change(expected: int, target: Status): bool = all {
    expected == request.generation,
    request' = { status: target, generation: expected + 1 }
  }
  action apply = all { request.status == NoneYet or request.status == Revoked or request.status == Withdrawn, change(request.generation, Pending) }
  action grant = all { request.status == Pending, change(request.generation, Granted) }
  def canRevoke(expected: int, manager: bool): bool = manager and request.status == Granted and expected == request.generation
  action revoke(expected: int, manager: bool): bool = all { canRevoke(expected, manager), change(expected, Revoked) }
  action withdraw = all { request.status == Pending, change(request.generation, Withdrawn) }
  run withdrawTest = init.then(apply).then(withdraw).then(apply).expect(request.status == Pending and request.generation == 3)
  action step = any { apply, grant, withdraw, revoke(request.generation, true) }
  val safe = request.status != Revoked or request.generation >= 3
  run revokeAndReapplyTest = init.then(apply).then(grant).then(revoke(2, true))
    .expect(request.status == Revoked).then(apply).expect(request.status == Pending)
  run staleRevokeTest = init.then(apply).then(grant).expect(not(canRevoke(1, true)))
  run unrelatedUserTest = init.then(apply).then(grant).expect(not(canRevoke(2, false)))
}
```

## 管理権限の変更と古い確認結果の失効

Quintによる状態遷移の検査 · `admin.qnt`

```quint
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
```

## 上位段階、順不同の二段階、適用条件のある追加段階、合流の承認。

Quintによる状態遷移の検査 · `approval_graph.qnt`

```quint
module approval_graph {
  type State = {
    root: bool, a: bool, b: bool, extra: bool, joint: bool,
    includeExtra: bool, valid: bool, generation: int
  }
  pure def initial(includeExtra: bool): State = {
    root: false, a: false, b: false, extra: false, joint: false,
    includeExtra: includeExtra, valid: true, generation: 0
  }
  pure def complete(s: State): bool =
    s.root and s.a and s.b and (not(s.includeExtra) or s.extra) and s.joint
  pure def authorized(s: State, stage: str, actor: str, expected: int, target: int): bool = all {
    expected == s.generation,
    target == 1,
    actor != "author",
    s.valid,
    not(s.joint),
    any {
      stage == "root" and actor == "admin-reviewer" and not(s.root),
      stage == "a" and actor == "review-a" and s.root and not(s.a),
      stage == "b" and actor == "review-b" and s.root and not(s.b),
      stage == "extra" and actor == "review-c" and s.includeExtra and s.a and not(s.extra),
      stage == "joint" and actor == "lead" and s.a and s.b and (not(s.includeExtra) or s.extra),
    },
  }
  pure def decide(s: State, stage: str, actor: str, expected: int, target: int): State =
    if (authorized(s, stage, actor, expected, target))
      {root: s.root or stage == "root", a: s.a or stage == "a", b: s.b or stage == "b",
       extra: s.extra or stage == "extra", joint: s.joint or stage == "joint",
       includeExtra: s.includeExtra, valid: s.valid, generation: s.generation + 1}
    else s
  var state: State
  action init = any { state' = initial(false), state' = initial(true) }
  action cast(stage: str, actor: str, expected: int, target: int): bool =
    state' = decide(state, stage, actor, expected, target)
  action withdrawEligibility = state' = state.with("valid", false)
  action step = any {
    cast("root", "admin-reviewer", state.generation, 1),
    cast("a", "review-a", state.generation, 1),
    cast("b", "review-b", state.generation, 1),
    cast("extra", "review-c", state.generation, 1),
    cast("joint", "lead", state.generation, 1),
    cast("a", "author", state.generation, 1),
    cast("a", "review-b", state.generation, 1),
    cast("b", "review-b", state.generation, 2),
    cast("b", "review-b", state.generation - 1, 1),
    withdrawEligibility
  }
  val safe = all {
    not(state.a) or state.root,
    not(state.b) or state.root,
    not(state.extra) or (state.includeExtra and state.a),
    not(state.joint) or complete(state),
    state.generation ==
      (if (state.root) 1 else 0) + (if (state.a) 1 else 0) +
      (if (state.b) 1 else 0) + (if (state.extra) 1 else 0) + (if (state.joint) 1 else 0),
  }
  run skippedOrderABTest = (state' = initial(false))
    .then(cast("root", "admin-reviewer", 0, 1))
    .then(cast("a", "review-a", 1, 1))
    .then(cast("joint", "lead", 2, 1)).expect(state.generation == 2 and not(complete(state)))
    .then(cast("b", "review-b", 2, 1))
    .then(cast("extra", "review-c", 3, 1)).expect(state.generation == 3 and not(state.extra))
    .then(cast("joint", "lead", 3, 1)).expect(complete(state) and state.generation == 4)
  run skippedOrderBATest = (state' = initial(false))
    .then(cast("root", "admin-reviewer", 0, 1))
    .then(cast("b", "review-b", 1, 1))
    .then(cast("a", "review-a", 2, 1))
    .then(cast("joint", "lead", 3, 1)).expect(complete(state) and state.generation == 4)
  run requiredExtraTest = (state' = initial(true))
    .then(cast("root", "admin-reviewer", 0, 1))
    .then(cast("b", "review-b", 1, 1))
    .then(cast("extra", "review-c", 2, 1)).expect(state.generation == 2)
    .then(cast("a", "review-a", 2, 1))
    .then(cast("joint", "lead", 3, 1)).expect(not(complete(state)))
    .then(cast("extra", "review-c", 3, 1))
    .then(cast("joint", "lead", 4, 1)).expect(complete(state) and state.generation == 5)
  run rejectionBoundaryTest = (state' = initial(false))
    .then(cast("root", "author", 0, 1))
    .then(cast("a", "review-a", 0, 1))
    .then(cast("root", "admin-reviewer", 0, 1))
    .then(cast("a", "review-b", 1, 1))
    .then(cast("a", "review-a", 1, 2))
    .then(cast("a", "review-a", 0, 1)).expect(state.generation == 1)
    .then(cast("a", "review-a", 1, 1))
    .then(cast("a", "review-a", 2, 1)).expect(state.generation == 2)
    .then(withdrawEligibility)
    .then(cast("b", "review-b", 2, 1)).expect(state.generation == 2 and not(complete(state)))
  run concurrentExpectedTest = (state' = initial(false))
    .then(cast("root", "admin-reviewer", 0, 1))
    .then(cast("b", "review-b", 1, 1))
    .then(cast("a", "review-a", 1, 1)).expect(state.generation == 2 and state.b and not(state.a))
    .then(cast("joint", "lead", 2, 1)).expect(state.generation == 2 and not(complete(state)))
    .then(cast("a", "review-a", 2, 1))
    .then(cast("joint", "lead", 3, 1)).expect(complete(state) and state.generation == 4)
}
```

## 省略段階をまたぐ複数先行・全中間層省略・独立終端の合流と、旧申請の保存。

Quintによる状態遷移の検査 · `approval_graph_layers.qnt`

```quint
module approval_graph_layers {
  type State = {
    matched: bool, valid: bool, votes: Set[str], generation: int, base: int,
    archived: bool, archivedMatched: bool, archivedVotes: Set[str]
  }
  pure def required(matched: bool): Set[str] =
    Set("left", "right", "free", "tail", "legacy", "final").union(
      if (matched) Set("bridge", "middle") else Set())
  // 独立した有限の期待関係。設定解決の実装を参照しない。
  pure def predecessors(matched: bool, stage: str): Set[str] =
    if (stage == "bridge") Set("left", "right")
    else if (stage == "tail") (if (matched) Set("bridge") else Set("left", "right"))
    else if (stage == "middle") Set("free", "tail")
    else if (stage == "legacy") (if (matched) Set("middle") else Set("free", "tail"))
    else if (stage == "final") Set("legacy")
    else Set()
  pure def actorFor(stage: str): str =
    if (Set("left", "legacy").contains(stage)) "review-a"
    else if (Set("right", "middle", "final").contains(stage)) "review-b"
    else if (Set("bridge", "free").contains(stage)) "review-c"
    else "lead"
  pure def initial(matched: bool): State = {
    matched: matched, valid: true, votes: Set(), generation: 0, base: 0,
    archived: false, archivedMatched: false, archivedVotes: Set()
  }
  pure def complete(s: State): bool = s.valid and s.votes == required(s.matched)
  pure def consistent(votes: Set[str], matched: bool): bool =
    votes.subseteq(required(matched)) and votes.forall(stage => predecessors(matched, stage).subseteq(votes))
  pure def decide(s: State, stage: str, actor: str, expected: int, target: int): State =
    if (s.valid and expected == s.generation and target == 1 and actor != "author"
        and actor == actorFor(stage) and required(s.matched).contains(stage)
        and not(s.votes.contains(stage)) and predecessors(s.matched, stage).subseteq(s.votes))
      s.with("votes", s.votes.union(Set(stage))).with("generation", s.generation + 1)
    else s
  pure def renewed(s: State): State =
    if (not(s.valid) and not(s.archived))
      {matched: not(s.matched), valid: true, votes: Set(), generation: s.generation + 1,
       base: s.generation + 1, archived: true, archivedMatched: s.matched, archivedVotes: s.votes}
    else s
  var state: State
  action init = any { state' = initial(false), state' = initial(true) }
  action cast(stage: str, actor: str, expected: int, target: int): bool =
    state' = decide(state, stage, actor, expected, target)
  action membershipChanged = state' = state.with("valid", false)
  action reapply = state' = renewed(state)
  action step = any {
    cast("left", "review-a", state.generation, 1),
    cast("right", "review-b", state.generation, 1),
    cast("free", "review-c", state.generation, 1),
    cast("bridge", "review-c", state.generation, 1),
    cast("tail", "lead", state.generation, 1),
    cast("middle", "review-b", state.generation, 1),
    cast("legacy", "review-a", state.generation, 1),
    cast("final", "review-b", state.generation, 1),
    cast("left", "author", state.generation, 1),
    cast("right", "review-b", state.generation - 1, 1),
    cast("right", "review-b", state.generation, 2),
    membershipChanged,
    reapply
  }
  val safe = all {
    consistent(state.votes, state.matched),
    state.generation == state.base + state.votes.size(),
    state.archived implies consistent(state.archivedVotes, state.archivedMatched),
    state.archived implies state.base == state.archivedVotes.size() + 1,
    not(state.archived) implies state.base == 0,
    state.votes.contains("final") implies state.votes == required(state.matched),
  }
  run skippedParentsAndLayerTest = (state' = initial(false))
    .then(cast("right", "review-b", 0, 1))
    .then(cast("tail", "lead", 1, 1)).expect(state.votes == Set("right"))
    .then(cast("bridge", "review-c", 1, 1)).expect(state.generation == 1)
    .then(cast("left", "review-a", 1, 1))
    .then(cast("tail", "lead", 2, 1))
    .then(cast("legacy", "review-a", 3, 1)).expect(state.generation == 3)
    .then(cast("free", "review-c", 3, 1))
    .then(cast("middle", "review-b", 4, 1)).expect(state.generation == 4)
    .then(cast("legacy", "review-a", 4, 1)).expect(not(complete(state)))
    .then(cast("final", "review-b", 5, 1)).expect(complete(state) and state.generation == 6)
  run matchedAndReapplyTest = (state' = initial(false))
    .then(cast("left", "review-a", 0, 1))
    .then(membershipChanged)
    .then(cast("right", "review-b", 1, 1)).expect(state.votes == Set("left") and not(complete(state)))
    .then(reapply).expect(state.archived and state.archivedVotes == Set("left") and state.matched and state.votes == Set())
    .then(cast("right", "review-b", 1, 1)).expect(state.generation == 2)
    .then(cast("left", "review-a", 2, 1))
    .then(cast("right", "review-b", 3, 1))
    .then(cast("tail", "lead", 4, 1)).expect(state.generation == 4)
    .then(cast("bridge", "review-c", 4, 1))
    .then(cast("tail", "lead", 5, 1))
    .then(cast("middle", "review-b", 6, 1)).expect(state.generation == 6)
    .then(cast("free", "review-c", 6, 1))
    .then(cast("legacy", "review-a", 7, 1)).expect(state.generation == 7)
    .then(cast("middle", "review-b", 7, 1))
    .then(cast("legacy", "review-a", 8, 1))
    .then(cast("final", "review-b", 9, 1)).expect(complete(state) and state.archivedVotes == Set("left"))
}
```

## 同じ世代に対する二つの決定と再送は一つの監査だけを確定する

Quintによる状態遷移の検査 · `decision_race.qnt`

```quint
module decision_race {
  type Decision = { generation: int, result: str, audits: int }
  pure val initial: Decision = { generation: 0, result: "pending", audits: 0 }
  pure def decide(s: Decision, expected: int, accept: bool): Decision =
    if (s.generation == expected and s.result == "pending")
      {generation: expected + 1, result: if (accept) "approved" else "returned", audits: s.audits + 1}
    else s
  var state: Decision
  action init = state' = initial
  action step = any {state' = decide(state, 0, true), state' = decide(state, 0, false)}
  val safe = state.audits <= 1 and (state.result == "pending" iff state.audits == 0)
  pure def outcomes(first: bool): (str, int) = {
    val s = decide(decide(decide(initial, 0, first), 0, not(first)), 0, first)
    (s.result,s.audits)
  }
  run approveFirstTest = init.then(state' = decide(state,0,true)).then(step).expect(state.result=="approved" and state.audits==1)
  run returnFirstTest = init.then(state' = decide(state,0,false)).then(step).expect(state.result=="returned" and state.audits==1)
}
```

## 制限付き文書の公開・閲覧承認と失効直後の操作範囲

Quintによる状態遷移の検査 · `document_authorization.qnt`

```quint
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
```

## 文書の公開・改訂と段階承認

Quintによる状態遷移の検査 · `publication.qnt`

```quint
module publication {
  var state: { paused: bool, published: int, draft: int, next: int, votes: int, required: int, queued: int, indexed: int,
    working: int, submitted: int, released: int, writer: bool, position: int }
  action init = state' = { paused: false, published: 0, draft: 0, next: 1, votes: 0, required: 0, queued: 0, indexed: 0,
    working: 0, submitted: 0, released: 0, writer: true, position: 0 }
  action save(n: int): bool = state' = {
    paused: state.paused,
    published: if (n == 0) state.next else state.published,
    draft: if (n == 0) 0 else state.next,
    next: state.next + 1, votes: 0, required: n,
    queued: if (n == 0) state.next else state.queued, indexed: state.indexed,
    working: state.working, submitted: if (n == 0) 0 else state.working,
    released: if (n == 0) state.working else state.released, writer: state.writer, position: state.position }
  action approve = all {
    state.draft > 0,
    state' = if (state.votes + 1 == state.required)
      state.with("published", state.draft).with("queued", state.draft).with("draft", 0).with("votes", 0)
        .with("released", state.submitted).with("submitted", 0)
    else state.with("votes", state.votes + 1)
  }
  action reject = all { state.draft > 0, state' = state.with("draft", 0).with("votes", 0).with("submitted", 0) }
  action withdraw = all { state.draft > 0, state' = state.with("draft", 0).with("votes", 0).with("submitted", 0) }
  run withdrawTest = init.then(save(2)).then(approve).then(withdraw).then(save(2)).expect(state.votes == 0 and state.published == 0)
  action deliver = all { state.queued > 0, state' = state.with("indexed",state.queued).with("queued",0) }
  action pause = all { state.published > 0, state' = state.with("paused", true) }
  action resume = all { state.paused, state' = state.with("paused", false) }
  val visible = if (state.paused) 0 else state.published
  val officeVisible = if (visible == 0) 0 else state.released
  action editOffice(base: int): bool = state' =
    if (state.writer and state.working == base)
      state.with("working", base + 1).with("position", 0)
    else state
  action announce = state' = if (state.writer) state.with("position", state.working) else state
  action revokeEditor = state' = state.with("writer", false).with("position", 0)
  run officeSnapshotTest = init.then(editOffice(0)).then(save(0)).then(editOffice(1)).then(save(1))
    .then(editOffice(2)).expect(officeVisible == 1 and state.submitted == 2)
    .then(reject).expect(officeVisible == 1 and state.submitted == 0)
    .then(save(1)).then(editOffice(3)).then(approve).expect(officeVisible == 3 and state.working == 4)
    .then(pause).expect(officeVisible == 0)
  run officeRetryTest = init.then(editOffice(0)).then(editOffice(0)).expect(state.working == 1)
    .then(save(1)).then(editOffice(1)).then(editOffice(1)).then(approve)
    .expect(state.working == 2 and officeVisible == 1)
  run officePresenceTest = init.then(editOffice(0)).then(announce).expect(state.position == 1)
    .then(editOffice(1)).expect(state.position == 0)
    .then(announce).then(revokeEditor).then(announce).then(editOffice(2))
    .expect(state.working == 2 and state.position == 0)
  run pauseTest = init.then(save(0)).then(pause).expect(visible == 0)
    .then(save(2)).expect(visible == 0).then(resume).expect(visible == 1)
  action interrupt = state' = state
  action step = any { save(0), save(1), save(2), approve, reject, withdraw, pause, resume, interrupt, deliver,
    editOffice(state.working), editOffice(state.working - 1), announce, revokeEditor }
  run interruptionTest = init.then(save(0)).then(save(1)).then(interrupt)
    .expect(state.published == 1 and state.draft == 2)
    .then(approve).then(interrupt).expect(state.published == 2 and state.draft == 0)
  val safe = all {
    state.released <= state.working and state.submitted <= state.working,
    state.draft != 0 or state.submitted == 0,
    state.position == 0 or (state.writer and state.position == state.working),
    visible != 0 or officeVisible == 0,
    not(state.paused) or visible == 0,
    // 公開版は次に割り当てる版番号より小さい。
    state.published < state.next,
    state.queued == 0 or state.queued == state.published,
    state.indexed <= state.published,
    // 審査中の版は公開版より新しい。
    state.draft == 0 or state.draft > state.published,
    // 審査中の版には未承認の段階が残る。
    state.draft == 0 or state.votes < state.required,
    // 審査中の版がなければ承認数はゼロに戻る。
    state.draft != 0 or state.votes == 0
  }
  run twoStagesTest = init.then(save(0)).then(save(2)).then(approve)
    .expect(state.published == 1).then(approve).expect(state.published == 2)
  run returnedRequestTest = init.then(save(0)).then(save(2)).then(approve).then(reject)
    .expect(state.draft == 0 and state.published == 1).then(save(2))
    .expect(state.votes == 0 and state.published == 1)
  run replacesVotesTest = init.then(save(2)).then(approve).then(save(2))
    .expect(state.votes == 0 and state.draft == 2)
}
```

## 設定世代・組織確認票・問い合わせ・周知・規程の有限状態

Quintによる状態遷移の検査 · `storage_governance.qnt`

```quint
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
```

## 監査索引・再申請履歴・理由・個人データの有限保存不変条件

Quintによる状態遷移の検査 · `storage_records.qnt`

```quint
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
```

## 停止・移管後の既票と未投票の資格を抽象化する。閲覧権は公開済みの版と別に扱う。

Quintによる状態遷移の検査 · `suspension.qnt`

```quint
module suspension {
  type State = {
    parallel: bool, access: bool, a: int, b: bool,
    primaryA: bool, alternativeA: bool, activeB: bool,
    audienceA: bool, audienceAlternative: bool, audienceB: bool,
    epochValid: bool, generation: int, published: int, grant: bool
  }
  pure def initial(parallel: bool, access: bool, alternativeA: bool): State = {
    parallel: parallel, access: access, a: 0, b: false,
    primaryA: true, alternativeA: alternativeA, activeB: true,
    audienceA: true, audienceAlternative: true, audienceB: true,
    epochValid: true, generation: 0, published: 1, grant: false
  }
  pure def eligibleA(s: State, actor: int): bool =
    (actor == 1 and s.primaryA and s.audienceA) or
    (actor == 2 and s.alternativeA and s.audienceAlternative)
  pure def eligibleB(s: State): bool = s.activeB and s.audienceB
  pure def complete(s: State): bool = s.a != 0 and s.b
  pure def valid(s: State): bool =
    (not(s.access) or s.epochValid) and eligibleB(s) and
    (if (s.a == 0) eligibleA(s, 1) or eligibleA(s, 2) else eligibleA(s, s.a))
  pure def readable(s: State): bool = s.access and s.grant and valid(s)
  pure def permitted(s: State, stage: str, actor: int, expected: int): bool = all {
    valid(s), not(complete(s)), expected == s.generation,
    any {
      stage == "a" and s.a == 0 and (s.parallel or s.b) and eligibleA(s, actor),
      stage == "b" and not(s.b) and actor == 3 and eligibleB(s),
    }
  }
  pure def decide(s: State, stage: str, actor: int, expected: int): State =
    if (permitted(s, stage, actor, expected)) {
      val castState = s.with("a", if (stage == "a") actor else s.a)
        .with("b", s.b or stage == "b").with("generation", s.generation + 1)
      if (complete(castState))
        if (s.access) castState.with("grant", true) else castState.with("published", 2)
      else castState
    } else s
  var state: State
  action init = any {
    state' = initial(false, false, false), state' = initial(false, false, true),
    state' = initial(true, false, false), state' = initial(true, false, true),
    state' = initial(false, true, false), state' = initial(false, true, true),
    state' = initial(true, true, false), state' = initial(true, true, true),
  }
  action cast(stage: str, actor: int, expected: int): bool =
    state' = decide(state, stage, actor, expected)
  action stopA = state' = state.with("primaryA", false)
  action stopB = state' = state.with("activeB", false)
  action move(audienceA: bool, audienceB: bool): bool =
    state' = state.with("audienceA", audienceA).with("audienceB", audienceB)
      .with("epochValid", state.epochValid and not(state.access))
  action reapply = all {
    state.access, not(state.epochValid),
    state' = state.with("epochValid", true).with("a", 0).with("b", false)
      .with("generation", state.generation + 1).with("grant", false),
  }
  action step = any {
    cast("a", 1, state.generation),
    cast("a", 2, state.generation),
    cast("b", 3, state.generation),
    cast("a", 1, state.generation - 1),
    stopA, stopB, move(true, true), move(false, true), move(true, false), reapply,
  }
  val safe = all {
    state.a == 0 or state.a == 1 or state.a == 2,
    state.generation >= (if (state.a == 0) 0 else 1) + (if (state.b) 1 else 0),
    state.parallel or state.a == 0 or state.b,
    state.published == 1 or (not(state.access) and complete(state)),
    not(state.grant) or (state.access and complete(state)),
    not(readable(state)) or complete(state),
  }
  run unvotedStopTest = (state' = initial(true, false, false))
    .then(cast("b", 3, 0)).then(stopA).then(cast("a", 1, 1))
    .expect(state.generation == 1 and state.published == 1 and not(valid(state)))
  run alternativeStopTest = (state' = initial(true, false, true))
    .then(cast("b", 3, 0)).then(stopA).then(cast("a", 1, 1))
    .expect(state.generation == 1 and valid(state))
    .then(cast("a", 2, 1)).expect(complete(state) and state.published == 2)
  run priorVoteStopAccessTest = (state' = initial(false, true, true))
    .then(cast("b", 3, 0)).then(cast("a", 1, 1)).expect(readable(state))
    .then(stopA).expect(state.grant and not(readable(state)) and state.generation == 2)
  run movePriorVoteTest = (state' = initial(true, false, false))
    .then(cast("b", 3, 0)).then(move(true, false)).then(cast("a", 1, 1))
    .expect(state.generation == 1 and state.published == 1 and not(valid(state)))
  run retainPublishedTest = (state' = initial(false, false, true))
    .then(cast("b", 3, 0)).then(cast("a", 1, 1)).then(stopA)
    .expect(complete(state) and state.published == 2 and not(valid(state)))
  run moveAccessReapplyTest = (state' = initial(false, true, true))
    .then(cast("b", 3, 0)).then(cast("a", 1, 1))
    .then(move(true, true)).expect(not(readable(state)))
    .then(reapply).expect(state.generation == 3 and not(complete(state)))
    .then(cast("b", 3, 3)).then(cast("a", 1, 4)).expect(readable(state))
}
```
