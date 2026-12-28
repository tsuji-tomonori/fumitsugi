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
