namespace Fumitsugi

theorem keepOne : AdminSafety := by
  intro start ops
  induction ops generalizing start with
  | nil => exact fun h => h
  | cons op tail ih =>
    intro h
    apply ih
    unfold administer
    split
    · next admitted =>
      exact ⟨op.actor, by simp [admitted.1, admitted.2.1]⟩
    · exact h

private theorem keepBound (ops : List Ballot) (book : Ledger)
    (bound : ∀ key, (book key).decisions.length ≤ 1) (key : Request) :
    ((ops.foldl vote book) key).decisions.length ≤ 1 := by
  induction ops generalizing book with
  | nil => exact bound key
  | cons op tail ih =>
    apply ih
    intro other
    simp only [vote]
    split
    · next admitted =>
      by_cases same : other = op.request
      · subst other
        by_cases done : (op.lastStage || !op.approve) = true
        · simp only [if_pos done, admitted.2.2]
          exact Nat.le_refl _
        · simp only [if_neg done, admitted.2.2]
          exact Nat.zero_le _
      · simpa only [if_neg same] using bound other
    · exact bound other

theorem finalOnce : SingleDecision := by
  intro ops key
  exact keepBound ops blank (fun _ => by simp [blank]) key

private theorem frozen (ticket : Ticket) (past : List Surface) (ops : List AccessOp) :
    ops.foldl (respond ticket) ⟨.revoked, past⟩ = ⟨.revoked, past⟩ := by
  induction ops with
  | nil => rfl
  | cons op tail ih => cases op <;> exact ih

theorem denyReturns : RevocationSafety := by
  intro ticket earlier later prior active
  show later.foldl (respond ticket) (respond ticket prior (.revoke true)) = _
  have accepted : respond ticket prior (.revoke true) = ⟨.revoked, prior.returned⟩ := by
    simp [respond, active]
  rw [accepted]
  exact frozen ticket prior.returned later

theorem examples : Witnesses := by unfold Witnesses; decide

theorem noCasMiss : RefusedWrite := by
  intro rows kind key expected p rejected
  induction rows with
  | nil => rfl
  | cons row more ih =>
    have head := rejected row (by simp)
    have miss : ¬ (row.kind = kind ∧ row.key = key ∧ row.version = expected) :=
      fun h => head h.1 h.2.1 h.2.2
    have tail := ih (fun r hr => rejected r (List.mem_cons_of_mem _ hr))
    simp only [replaceEntry, Effect.mk.injEq] at tail
    have no : decide (row.kind = kind ∧ row.key = key ∧ row.version = expected) = false :=
      decide_eq_false miss
    simp only [replaceEntry, List.filter_cons, List.map_cons, no, Bool.false_eq_true, if_false, tail.2]
    exact congrArg (fun n => Effect.mk n (row :: more)) tail.1

theorem sqlExamples : SqlWitnesses := by unfold SqlWitnesses; decide
end Fumitsugi
