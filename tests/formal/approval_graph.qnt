// 上位段階、順不同の二段階、適用条件のある追加段階、合流の承認。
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
