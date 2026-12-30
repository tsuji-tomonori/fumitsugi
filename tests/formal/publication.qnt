// 文書の公開・改訂と段階承認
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
