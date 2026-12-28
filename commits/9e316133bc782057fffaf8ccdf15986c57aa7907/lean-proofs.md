# 業務命題・実装例と独立したカーネル検査

対象版 `9e316133bc782057fffaf8ccdf15986c57aa7907`　実行 52377259401　証明試行 1　受入試行 1。
比較元 `c50bfd653ac477b50b61c669a58daf3d5205d640`。Lean 4.30.0 で構築、leanchecker と固定版 lean4lean で宣言と依存を再検査。[命題、版、ログと依存先](lean-proofs.json)。

|定理|命題|再検査した宣言|公理|実装照合の受入条件|
|---|---|---:|---|---|
|denyReturns|RevocationSafety|350|propext|ACCESS-014、ACCESS-030、ACCESS-031、QA-516|
|examples|Witnesses|436|propext|QA-516、QA-548|
|finalOnce|SingleDecision|159|propext|PUB-001、ACCESS-014、QA-548|
|keepOne|AdminSafety|111|propext|ACCESS-028、QA-516、QA-536|
|noCasMiss|RefusedWrite|165|propext|QA-522、QA-523|
|sqlExamples|SqlWitnesses|451|propext|QA-520、QA-521、QA-524、QA-525|

初期の有効な管理者が一人以上いて、管理者が自分以外を世代一致で変更する。付与・剥奪・利用停止を有効性の更新として扱う。認証元が独立に消滅する事象は含まない。
公開は文書と版、閲覧は申請と開始世代を同一単位とし、担当可否・最終段階は確定済みの入力とする。他の版や再申請は別のキーである。同じキーでの任意有限列に対し、差戻しと最終承認を合わせて高々一度だけ確定する。
閲覧許可後の正当な取消を起点に、同じ権利で本文・添付・節・検索・引用を新たに返さない。取消前の返却、外部送信の原子性、新たな申請世代は含まない。
SQLの版不一致では件数0と全行の不変を証明する。[具体例と判定表](decision-space.md)、[名前付き実装再生](finite-models.md)、[確定順](conflicts.md) は実装例の照合であり、全実装の形式証明は行わない。

## Contracts.lean

```lean
-- 文継の確定済み操作を順に適用する。外部認証の変更と送信後の回収は含めない。
namespace Fumitsugi

structure Roles where
  active : Nat → Bool
  generation : Nat

structure Transfer where
  actor : Nat
  subject : Nat
  expected : Nat
  assign : Bool

def administer (r : Roles) (op : Transfer) : Roles :=
  if r.active op.actor = true ∧ op.actor ≠ op.subject ∧ op.expected = r.generation then
    ⟨fun n => if n = op.subject then op.assign else r.active n, r.generation + 1⟩
  else r

def HasAdmin (r : Roles) : Prop := ∃ n, r.active n = true

def AdminSafety : Prop :=
  ∀ (r : Roles) (ops : List Transfer), HasAdmin r → HasAdmin (ops.foldl administer r)

inductive Channel where
  | publication | access
  deriving DecidableEq

-- 公開は文書と改訂版、閲覧は申請と再申請の開始世代で識別する。
structure Request where
  channel : Channel
  resource : Nat
  version : Nat
  deriving DecidableEq

structure Ballot where
  request : Request
  expected : Nat
  eligible : Bool
  lastStage : Bool
  approve : Bool

structure Tally where
  generation : Nat
  decisions : List Bool

abbrev Ledger := Request → Tally

def blank : Ledger := fun _ => ⟨0, []⟩

def vote (book : Ledger) (op : Ballot) : Ledger :=
  let t := book op.request
  if op.eligible = true ∧ t.generation = op.expected ∧ t.decisions = [] then
    let final := op.lastStage || !op.approve
    fun key => if key = op.request then
      ⟨t.generation + 1, if final then op.approve :: t.decisions else t.decisions⟩
    else book key
  else book

def SingleDecision : Prop :=
  ∀ (ops : List Ballot) (key : Request), ((ops.foldl vote blank) key).decisions.length ≤ 1

inductive Surface where
  | body | attachment | sections | search | citation
  deriving DecidableEq

structure Ticket where
  document : Nat
  reader : Nat
  generation : Nat
  deriving DecidableEq

inductive Permission where
  | waiting | granted | revoked
  deriving DecidableEq

structure Responses where
  permission : Permission
  returned : List Surface

inductive AccessOp where
  | grant (authorized : Bool)
  | revoke (authorized : Bool)
  | read (requested : Ticket) (surface : Surface) (audience : Bool)

def waiting : Responses := ⟨.waiting, []⟩

def respond (ticket : Ticket) (state : Responses) (op : AccessOp) : Responses :=
  match state.permission, op with
  | .waiting, .grant true => { state with permission := .granted }
  | .granted, .revoke true => { state with permission := .revoked }
  | .granted, .read requested surface true =>
      if ticket = requested then { state with returned := surface :: state.returned } else state
  | _, _ => state

def RevocationSafety : Prop :=
  ∀ (ticket : Ticket) (earlier later : List AccessOp),
    let prior := earlier.foldl (respond ticket) waiting
    prior.permission = .granted →
      later.foldl (respond ticket) (respond ticket prior (.revoke true)) =
        { prior with permission := .revoked }

def Witnesses : Prop :=
  let initial : Roles := ⟨fun n => n == 0, 0⟩
  let pub : Request := ⟨.publication, 1, 1⟩
  let view : Request := ⟨.access, 1, 1⟩
  let key : Ticket := ⟨1, 2, 1⟩
  (administer initial ⟨0, 1, 0, true⟩).active 1 = true ∧
  (administer initial ⟨0, 0, 0, false⟩).active 0 = true ∧
  (administer initial ⟨0, 1, 1, true⟩).active 1 = false ∧
  ((vote blank ⟨pub, 0, true, false, true⟩) pub).decisions = [] ∧
  ((vote blank ⟨pub, 0, true, true, true⟩) pub).decisions = [true] ∧
  ((vote blank ⟨view, 0, true, false, false⟩) view).decisions = [false] ∧
  ((vote blank ⟨view, 0, false, true, true⟩) view).decisions = [] ∧
  (respond key waiting (.grant true)).permission = .granted ∧
  ([.grant true, .read key .body true].foldl (respond key) waiting).returned = [.body] ∧
  ([.grant true, .revoke true, .read key .attachment true].foldl (respond key) waiting).returned = []

end Fumitsugi

```

## SqlSpec.lean

```lean
-- 物理表 entries の観測範囲。識別子は照合順を保つ番号、一覧入力は id の昇順。
namespace Fumitsugi

inductive Readers where
  | missing | jsonNull | scalar | members (groups : List Nat)
  deriving DecidableEq

structure Payload where
  readers : Readers
  content : Nat
  deriving DecidableEq

structure Entry where
  kind : Nat
  key : Nat
  version : Nat
  payload : Payload
  deriving DecidableEq

abbrev Table := List Entry

structure Effect where
  count : Nat
  rows : Table
  deriving DecidableEq

def belongs (groups : List Nat) (p : Payload) : Bool :=
  match p.readers with
  | .members xs => xs.isEmpty || xs.any (fun x => groups.contains x)
  | _ => true

def point (rows : Table) (kind key : Nat) : Table :=
  rows.filter (fun r => decide (r.kind = kind ∧ r.key = key))

def candidates (rows : Table) (kind cursor : Nat) (groups : List Nat) (limit : Nat) : Table :=
  (rows.filter (fun r => decide (r.kind = kind ∧ cursor < r.key) && belongs groups r.payload)).take limit

def createEntry (rows : Table) (kind key : Nat) (p : Option Payload) : Effect :=
  match p with
  | none => ⟨0, rows⟩
  | some value =>
    if (point rows kind key).isEmpty then ⟨1, ⟨kind, key, 1, value⟩ :: rows⟩
    else ⟨0, rows⟩

def replaceEntry (rows : Table) (kind key expected : Nat) (p : Payload) : Effect :=
  let target := fun r : Entry => decide (r.kind = kind ∧ r.key = key ∧ r.version = expected)
  ⟨(rows.filter target).length, rows.map (fun r =>
     if target r then {r with version := r.version + 1, payload := p} else r)⟩

def eraseEntry (rows : Table) (kind key : Nat) : Effect :=
  ⟨(point rows kind key).length, rows.filter (fun r => !decide (r.kind = kind ∧ r.key = key))⟩

def RefusedWrite : Prop :=
  ∀ (rows : Table) (kind key expected : Nat) (p : Payload),
    (∀ r ∈ rows, r.kind = kind → r.key = key → r.version ≠ expected) →
      replaceEntry rows kind key expected p = ⟨0, rows⟩

def SqlWitnesses : Prop :=
  let p : Payload := ⟨.members [3, 3], 0⟩
  let row : Entry := ⟨1, 2, 4, p⟩
  let other : Entry := ⟨2, 2, 4, p⟩
  candidates [row, other] 1 0 [3] 1 = [row] ∧
  candidates [row] 1 2 [3] 1 = [] ∧
  candidates [row] 1 0 [4] 1 = [] ∧
  belongs [] ⟨.missing, 0⟩ = true ∧
  belongs [] ⟨.jsonNull, 0⟩ = true ∧
  belongs [] ⟨.members [], 0⟩ = true ∧
  createEntry [row] 1 2 (some p) = ⟨0, [row]⟩ ∧
  createEntry [row] 1 3 none = ⟨0, [row]⟩ ∧
  (createEntry [row] 2 2 (some p)).count = 1 ∧
  replaceEntry [row, other] 1 2 4 p = ⟨1, [{row with version := 5}, other]⟩ ∧
  eraseEntry [row, other] 1 2 = ⟨1, [other]⟩

end Fumitsugi

```

## Proofs.lean

```lean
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

```
