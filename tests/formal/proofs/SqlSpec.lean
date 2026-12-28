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
