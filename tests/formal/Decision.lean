import Std

inductive Verdict where
  | pass | fail | unknown
  deriving DecidableEq, Repr

def decide (xs : List (Option Bool)) : Verdict :=
  if xs.contains (some false) then .fail
  else if xs.isEmpty || xs.contains none then .unknown
  else .pass

theorem pass_iff (xs : List (Option Bool)) :
    decide xs = .pass ↔ xs ≠ [] ∧ none ∉ xs ∧ some false ∉ xs := by
  simp [decide, List.isEmpty_iff, List.contains_iff_mem] <;> grind

theorem fail_iff (xs : List (Option Bool)) :
    decide xs = .fail ↔ some false ∈ xs := by
  simp [decide, List.contains_iff_mem] <;> grind

def main (args : List String) : IO Unit := do
  for arg in args do
    let facts := arg.toList.map fun c => if c == '1' then some true else if c == '0' then some false else none
    IO.println (repr (decide facts))
