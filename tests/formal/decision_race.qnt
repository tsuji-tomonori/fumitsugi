// 同じ世代に対する二つの決定と再送は一つの監査だけを確定する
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
