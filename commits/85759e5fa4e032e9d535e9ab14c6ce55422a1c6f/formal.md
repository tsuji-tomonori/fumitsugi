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

## 文書の公開・改訂と段階承認

Quintによる状態遷移の検査 · `publication.qnt`

```quint
module publication {
  var state: { published: int, draft: int, next: int, votes: int, required: int }
  action init = state' = { published: 0, draft: 0, next: 1, votes: 0, required: 0 }
  action save(n: int): bool = state' = {
    published: if (n == 0) state.next else state.published,
    draft: if (n == 0) 0 else state.next,
    next: state.next + 1, votes: 0, required: n }
  action approve = all {
    state.draft > 0,
    state' = if (state.votes + 1 == state.required)
      state.with("published", state.draft).with("draft", 0).with("votes", 0)
    else state.with("votes", state.votes + 1)
  }
  action reject = all { state.draft > 0, state' = state.with("draft", 0).with("votes", 0) }
  action step = any { save(0), save(1), save(2), approve, reject }
  val safe = all {
    // 公開版は次に割り当てる版番号より小さい。
    state.published < state.next,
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
