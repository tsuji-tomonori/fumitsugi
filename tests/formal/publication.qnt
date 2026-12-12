// 文書の公開・改訂と段階承認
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
