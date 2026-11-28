import Std

inductive Verdict where
  | pass | fail | unknown
  deriving DecidableEq, Repr

def policyVerdict (xs : List (Option Bool)) : Verdict :=
  if some false ∈ xs then .fail
  else if xs = [] ∨ none ∈ xs then .unknown
  else .pass

theorem pass_iff (xs : List (Option Bool)) :
    policyVerdict xs = .pass ↔ xs ≠ [] ∧ none ∉ xs ∧ some false ∉ xs := by
  by_cases h : some false ∈ xs <;> by_cases e : xs = [] <;> by_cases u : none ∈ xs <;> simp_all [policyVerdict]

theorem fail_iff (xs : List (Option Bool)) :
    policyVerdict xs = .fail ↔ some false ∈ xs := by
  by_cases h : some false ∈ xs <;> by_cases e : xs = [] <;> by_cases u : none ∈ xs <;> simp_all [policyVerdict]

def main (args : List String) : IO Unit := do
  for arg in args do
    let facts := arg.toList.map fun c => if c == '1' then some true else if c == '0' then some false else none
    IO.println (repr (policyVerdict facts))
