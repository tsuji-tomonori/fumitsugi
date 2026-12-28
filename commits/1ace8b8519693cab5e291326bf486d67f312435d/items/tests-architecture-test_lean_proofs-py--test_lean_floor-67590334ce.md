# 審査者は比較元の型や遷移の差替え、結論を前提にする改変、証明の省略を拒否できる。

検査項目 `tests/architecture/test_lean_proofs.py::test_lean_floor`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L26 changed != texts["Contracts.lean"] → '-- 文継の確定済み操作を順に適用する。外部認証の変更と送信後の回収は含めない。\nnamespace Fumitsugi\n\nstructure Roles where\n  active : Nat → Bool\n  gene...([.grant true, .revoke true, .read key .attachment true].foldl (respond key) waiting).returned = []\n\nend Fumitsugi\n' != '-- 文継の確定済み操作を順に適用する。外部認証の変更と送信後の回収は含めない。\nnamespace Fumitsugi\n\nstructure Roles where\n  active : Nat → Bool\n  gene...([.grant true, .revoke true, .read 
期待した例外 ValueError → 命題、遷移、独立検査器の変更は証明と別に審査してください。
L26 changed != texts["Contracts.lean"] → '-- 文継の確定済み操作を順に適用する。外部認証の変更と送信後の回収は含めない。\nnamespace Fumitsugi\n\nstructure Roles where\n  active : Nat → Bool\n  gene...([.grant true, .revoke true, .read key .attachment true].foldl (respond key) waiting).returned = []\n\nend Fumitsugi\n' != '-- 文継の確定済み操作を順に適用する。外部認証の変更と送信後の回収は含めない。\nnamespace Fumitsugi\n\nstructure Roles where\n  active : Nat → Bool\n  gene...([.grant true, .revoke true, .read 
期待した例外 ValueError → 命題、遷移、独立検査器の変更は証明と別に審査してください。
L26 changed != texts["Contracts.lean"] → '-- 文継の確定済み操作を順に適用する。外部認証の変更と送信後の回収は含めない。\nnamespace Fumitsugi\n\nstructure Roles where\n  active : Nat → Bool\n  gene...([.grant true, .revoke true, .read key .attachment true].foldl (respond key) waiting).returned = []\n\nend Fumitsugi\n' != '-- 文継の確定済み操作を順に適用する。外部認証の変更と送信後の回収は含めない。\nnamespace Fumitsugi\n\nstructure Roles where\n  active : Nat → Bool\n  gene...([.grant true, .revoke true, .read 
期待した例外 ValueError → 命題、遷移、独立検査器の変更は証明と別に審査してください。
L26 changed != texts["Contracts.lean"] → '-- 文継の確定済み操作を順に適用する。外部認証の変更と送信後の回収は含めない。\nnamespace Fumitsugi\n\nstructure Roles where\n  active : Nat → Bool\n  gene...([.grant true, .revoke true, .read key .attachment true].foldl (respond key) waiting).returned = []\n\nend Fumitsugi\n' != '-- 文継の確定済み操作を順に適用する。外部認証の変更と送信後の回収は含めない。\nnamespace Fumitsugi\n\nstructure Roles where\n  active : Nat → Bool\n  gene...([.grant true, .revoke true, .read 
期待した例外 ValueError → 命題、遷移、独立検査器の変更は証明と別に審査してください。
期待した例外 ValueError → 命題、遷移、独立検査器の変更は証明と別に審査してください。
期待した例外 ValueError → 許可しない証明宣言です。
期待した例外 ValueError → 許可しない証明宣言です。
期待した例外 ValueError → 許可しない証明宣言です。
期待した例外 ValueError → 許可しない証明宣言です。
期待した例外 ValueError → 許可しない証明宣言です。
期待した例外 ValueError → 許可しない証明宣言です。
期待した例外 ValueError → 許可しない証明宣言です。
期待した例外 ValueError → 許可しない証明宣言です。
期待した例外 ValueError → 証明すべき宣言、順序または型が異なります。
期待した例外 ValueError → 証明すべき宣言、順序または型が異なります。
期待した例外 ValueError → 証明すべき宣言、順序または型が異なります。
期待した例外 ValueError → 証明すべき宣言、順序または型が異なります。
期待した例外 ValueError → 命題の比較元が不正です。
L54 len(head) == 40 → 40 == 40
L57 all(texts[key] in module for key in ("Contracts.lean", "SqlSpec.lean")) → True
L58 all(
        f"inspectProof `Fumitsugi.{name} `Fumitsugi.{claim}" in audit for name, (claim, _) in lean.GOALS.items()
    ) → True
```
