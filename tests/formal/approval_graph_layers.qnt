// 省略段階をまたぐ複数先行・全中間層省略・独立終端の合流と、旧申請の保存。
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
