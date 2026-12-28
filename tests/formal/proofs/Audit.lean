-- 生成した型と推移的依存を照合し、各証明を空の独立カーネルで再検査する。
import Main
open Lean

partial def dependencies (env : Environment) (todo : List Name) (seen : NameSet := {}) :
    IO NameSet := do
  match todo with
  | [] => return seen
  | key :: tail =>
    if seen.contains key then return ← dependencies env tail seen
    let some decl := env.find? key | throw <| IO.userError s!"unknown declaration {key}"
    if decl.isUnsafe || decl.isPartial then throw <| IO.userError s!"unsafe {key}"
    if decl.isAxiom && ![`Quot.sound, `propext, `Classical.choice].contains key then
      throw <| IO.userError s!"new axiom {key}"
    dependencies env (decl.getUsedConstantsAsSet.toList ++ tail) (seen.insert key)

unsafe def inspectProof (proof contract : Name) : IO Unit := do
  Lean.withImportModules #[{module := `Claims}] {} (trustLevel := 0) fun env => do
    let some (.thmInfo info) := env.find? proof | throw <| IO.userError s!"not a theorem {proof}"
    unless info.type == mkConst contract do throw <| IO.userError s!"different goal {proof}"
    let names ← dependencies env [proof]
    let inputs : Context := {newConstants := env.constants.map₁, checkQuot := false}
    let (count, _) ← replay inputs (.empty `Claims) (some proof)
    if count == 0 then throw <| IO.userError s!"empty replay {proof}"
    let order := (names.toList.map (·.toString)).mergeSort
    IO.println s!"checked|{proof}|{contract}|{count}|{String.intercalate "," order}"
