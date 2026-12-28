# 発行SQLと独立仕様の照合

対象版 `42723863bd0e9445c3cc85fc64bfa3f63714477d`　実行 52350397776　再生試行 2　受入試行 2。

QA-552、QA-553、QA-554。SQLite・PostgreSQL 各19例。実DBの主キー順と必須列、実発行文、引数、返却行と更新件数、拒否後の全行を比較。[原本と検査ログ](sql-meaning.json)。

|操作|発行元|Lean 命題|
|---|---|---|
|`point`|`packages/database/src/store.py#L425C14`|`equal_sqlite_point`、`equal_postgres_point`|
|`createEntry`|`packages/database/src/store.py#L543C12`|`equal_sqlite_createEntry`、`equal_postgres_createEntry`|
|`replaceEntry`|`packages/database/src/store.py#L545C22`|`equal_sqlite_replaceEntry`、`equal_postgres_replaceEntry`|
|`eraseEntry`|`packages/database/src/store.py#L560C8`|`equal_sqlite_eraseEntry`、`equal_postgres_eraseEntry`|
|`candidates`|`packages/database/src/store.py#L474C19`|`equal_sqlite_candidates`、`equal_postgres_candidates`|

キー・種別は文字列の一致と順序を保つ番号として扱う。一覧は昇順を前提とし、重複は失わない。集合所属は文字列の配列に限定する。欠落・JSON null・配列以外は候補に残る。本文認可は別の検査である。
SQL NULL は追加文の実バインドを差し替えて拒否を検査した。重複・版不一致は件数0と拒否後の行不変を確認する。更新結果の比較はキー順に正規化する。実DSQL、構文変換器自体の完全性、DBエンジンと照合順序全般は証明の対象外。

## 未証明の発行位置 27 件

- `packages/database/src/store.py#L328C12` catalog_counts　集計、投影、監査範囲、一括照会は限定した式の構文外。
- `packages/database/src/store.py#L360C25` catalog_keys　集計、投影、監査範囲、一括照会は限定した式の構文外。
- `packages/database/src/store.py#L355C24` catalog_keys　集計、投影、監査範囲、一括照会は限定した式の構文外。
- `packages/database/src/store.py#L390C15` catalog_metadata　集計、投影、監査範囲、一括照会は限定した式の構文外。
- `packages/database/src/store.py#L372C12` catalog_reference_keys　集計、投影、監査範囲、一括照会は限定した式の構文外。
- `packages/database/src/store.py#L533C62` document_audit　集計、投影、監査範囲、一括照会は限定した式の構文外。
- `packages/database/src/store.py#L528C27` document_audit　集計、投影、監査範囲、一括照会は限定した式の構文外。
- `packages/database/src/store.py#L533C29` document_audit　集計、投影、監査範囲、一括照会は限定した式の構文外。
- `packages/database/src/store.py#L520C62` indexed_audit　集計、投影、監査範囲、一括照会は限定した式の構文外。
- `packages/database/src/store.py#L520C29` indexed_audit　集計、投影、監査範囲、一括照会は限定した式の構文外。
- `packages/database/src/store.py#L505C32` indexed_audit　集計、投影、監査範囲、一括照会は限定した式の構文外。
- `packages/database/src/store.py#L495C25` indexed_audit　集計、投影、監査範囲、一括照会は限定した式の構文外。
- `packages/database/src/store.py#L437C19` prefetch　集計、投影、監査範囲、一括照会は限定した式の構文外。
- `packages/database/src/store.py#L448C15` rows　集計、投影、監査範囲、一括照会は限定した式の構文外。
- `packages/database/src/store.py#L304C27` same_read_stamp　集計、投影、監査範囲、一括照会は限定した式の構文外。
- `packages/database/src/store.py#L297C23` same_read_stamp　集計、投影、監査範囲、一括照会は限定した式の構文外。
- `packages/database/src/store.py#L252C4` connect　DDLの主キーと列は実測のみ。権限操作と接続制御を証明しない。
- `packages/database/src/store.py#L275C12` renew_read　DDLの主キーと列は実測のみ。権限操作と接続制御を証明しない。
- `packages/database/src/store.py#L266C15` sql　DDLの主キーと列は実測のみ。権限操作と接続制御を証明しない。
- `packages/database/src/store.py#L570C12` transaction　DDLの主キーと列は実測のみ。権限操作と接続制御を証明しない。
- `packages/database/src/store.py#L463C19` window　集計、投影、監査範囲、一括照会は限定した式の構文外。
- `packages/database/src/store.py#L469C19` window　集計、投影、監査範囲、一括照会は限定した式の構文外。
- `packages/backend/src/worker.py#L75C15` migrate　DDLの主キーと列は実測のみ。権限操作と接続制御を証明しない。
- `packages/backend/src/worker.py#L76C12` migrate　DDLの主キーと列は実測のみ。権限操作と接続制御を証明しない。
- `packages/backend/src/worker.py#L79C8` migrate　DDLの主キーと列は実測のみ。権限操作と接続制御を証明しない。
- `packages/backend/src/worker.py#L74C8` migrate　DDLの主キーと列は実測のみ。権限操作と接続制御を証明しない。
- `packages/backend/src/worker.py#L78C12` migrate　DDLの主キーと列は実測のみ。権限操作と接続制御を証明しない。

## 実発行文からの命題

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

namespace Fumitsugi

def query_sqlite_point (rows : Table) (kind key : Nat) : Table :=
  (rows.filter (fun r => decide (r.kind = kind ∧ r.key = key)))
theorem equal_sqlite_point (rows : Table) (kind key : Nat) : query_sqlite_point rows kind key = point rows kind key := by rfl
#print axioms equal_sqlite_point

def query_sqlite_candidates (rows : Table) (kind cursor : Nat) (groups : List Nat) (limit : Nat) : Table :=
  (rows.filter (fun r => decide (r.kind = kind ∧ cursor < r.key) && (match r.payload.readers with
      | .members xs => xs.isEmpty || xs.any (fun x => groups.contains x)
      | _ => true))).take limit
theorem equal_sqlite_candidates (rows : Table) (kind cursor : Nat) (groups : List Nat) (limit : Nat) : query_sqlite_candidates rows kind cursor groups limit = candidates rows kind cursor groups limit := by rfl
#print axioms equal_sqlite_candidates

def query_sqlite_createEntry (rows : Table) (kind key : Nat) (p : Option Payload) : Effect :=
  match p with
  | none => ⟨0, rows⟩
  | some payload =>
    if (rows.filter (fun r => decide (r.kind = kind ∧ r.key = key))).isEmpty then
      ⟨1, ⟨kind, key, 1, payload⟩ :: rows⟩
    else ⟨0, rows⟩
theorem equal_sqlite_createEntry (rows : Table) (kind key : Nat) (p : Option Payload) : query_sqlite_createEntry rows kind key p = createEntry rows kind key p := by rfl
#print axioms equal_sqlite_createEntry

def query_sqlite_replaceEntry (rows : Table) (kind key expected : Nat) (p : Payload) : Effect :=
  ⟨(rows.filter (fun r => decide (r.kind = kind ∧ r.key = key ∧ r.version = expected))).length, rows.map (fun r => if decide (r.kind = kind ∧ r.key = key ∧ r.version = expected) then {r with version := r.version + 1, payload := p} else r)⟩
theorem equal_sqlite_replaceEntry (rows : Table) (kind key expected : Nat) (p : Payload) : query_sqlite_replaceEntry rows kind key expected p = replaceEntry rows kind key expected p := by rfl
#print axioms equal_sqlite_replaceEntry

def query_sqlite_eraseEntry (rows : Table) (kind key : Nat) : Effect :=
  ⟨(rows.filter (fun r => decide (r.kind = kind ∧ r.key = key))).length, rows.filter (fun r => !decide (r.kind = kind ∧ r.key = key))⟩
theorem equal_sqlite_eraseEntry (rows : Table) (kind key : Nat) : query_sqlite_eraseEntry rows kind key = eraseEntry rows kind key := by rfl
#print axioms equal_sqlite_eraseEntry

def query_postgres_point (rows : Table) (kind key : Nat) : Table :=
  (rows.filter (fun r => decide (r.kind = kind ∧ r.key = key)))
theorem equal_postgres_point (rows : Table) (kind key : Nat) : query_postgres_point rows kind key = point rows kind key := by rfl
#print axioms equal_postgres_point

def query_postgres_candidates (rows : Table) (kind cursor : Nat) (groups : List Nat) (limit : Nat) : Table :=
  (rows.filter (fun r => decide (r.kind = kind ∧ cursor < r.key) && (match r.payload.readers with
      | .members xs => xs.isEmpty || xs.any (fun x => groups.contains x)
      | _ => true))).take limit
theorem equal_postgres_candidates (rows : Table) (kind cursor : Nat) (groups : List Nat) (limit : Nat) : query_postgres_candidates rows kind cursor groups limit = candidates rows kind cursor groups limit := by rfl
#print axioms equal_postgres_candidates

def query_postgres_createEntry (rows : Table) (kind key : Nat) (p : Option Payload) : Effect :=
  match p with
  | none => ⟨0, rows⟩
  | some payload =>
    if (rows.filter (fun r => decide (r.kind = kind ∧ r.key = key))).isEmpty then
      ⟨1, ⟨kind, key, 1, payload⟩ :: rows⟩
    else ⟨0, rows⟩
theorem equal_postgres_createEntry (rows : Table) (kind key : Nat) (p : Option Payload) : query_postgres_createEntry rows kind key p = createEntry rows kind key p := by rfl
#print axioms equal_postgres_createEntry

def query_postgres_replaceEntry (rows : Table) (kind key expected : Nat) (p : Payload) : Effect :=
  ⟨(rows.filter (fun r => decide (r.kind = kind ∧ r.key = key ∧ r.version = expected))).length, rows.map (fun r => if decide (r.kind = kind ∧ r.key = key ∧ r.version = expected) then {r with version := r.version + 1, payload := p} else r)⟩
theorem equal_postgres_replaceEntry (rows : Table) (kind key expected : Nat) (p : Payload) : query_postgres_replaceEntry rows kind key expected p = replaceEntry rows kind key expected p := by rfl
#print axioms equal_postgres_replaceEntry

def query_postgres_eraseEntry (rows : Table) (kind key : Nat) : Effect :=
  ⟨(rows.filter (fun r => decide (r.kind = kind ∧ r.key = key))).length, rows.filter (fun r => !decide (r.kind = kind ∧ r.key = key))⟩
theorem equal_postgres_eraseEntry (rows : Table) (kind key : Nat) : query_postgres_eraseEntry rows kind key = eraseEntry rows kind key := by rfl
#print axioms equal_postgres_eraseEntry
end Fumitsugi

```
