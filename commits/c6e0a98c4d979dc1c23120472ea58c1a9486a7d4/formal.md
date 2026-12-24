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
  var state: { paused: bool, published: int, draft: int, next: int, votes: int, required: int, queued: int, indexed: int }
  action init = state' = { paused: false, published: 0, draft: 0, next: 1, votes: 0, required: 0, queued: 0, indexed: 0 }
  action save(n: int): bool = state' = {
    paused: state.paused,
    published: if (n == 0) state.next else state.published,
    draft: if (n == 0) 0 else state.next,
    next: state.next + 1, votes: 0, required: n,
    queued: if (n == 0) state.next else state.queued, indexed: state.indexed }
  action approve = all {
    state.draft > 0,
    state' = if (state.votes + 1 == state.required)
      state.with("published", state.draft).with("queued", state.draft).with("draft", 0).with("votes", 0)
    else state.with("votes", state.votes + 1)
  }
  action reject = all { state.draft > 0, state' = state.with("draft", 0).with("votes", 0) }
  action withdraw = all { state.draft > 0, state' = state.with("draft", 0).with("votes", 0) }
  run withdrawTest = init.then(save(2)).then(approve).then(withdraw).then(save(2)).expect(state.votes == 0 and state.published == 0)
  action deliver = all { state.queued > 0, state' = state.with("indexed",state.queued).with("queued",0) }
  action pause = all { state.published > 0, state' = state.with("paused", true) }
  action resume = all { state.paused, state' = state.with("paused", false) }
  val visible = if (state.paused) 0 else state.published
  run pauseTest = init.then(save(0)).then(pause).expect(visible == 0)
    .then(save(2)).expect(visible == 0).then(resume).expect(visible == 1)
  action interrupt = state' = state
  action step = any { save(0), save(1), save(2), approve, reject, withdraw, pause, resume, interrupt, deliver }
  run interruptionTest = init.then(save(0)).then(save(1)).then(interrupt)
    .expect(state.published == 1 and state.draft == 2)
    .then(approve).then(interrupt).expect(state.published == 2 and state.draft == 0)
  val safe = all {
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
