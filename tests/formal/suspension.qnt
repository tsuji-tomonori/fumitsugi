// 停止・移管後の既票と未投票の資格を抽象化する。閲覧権は公開済みの版と別に扱う。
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
