# 開発者は比較元の全規則と採否を確認し、適用規則の削除や理由・担当の置換を検出できる。

検査項目 `tests/architecture/test_development.py::test_development_registry`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L20 set(rules) == {f"DEV-{number:03}" for number in range(1, 63)} → {'DEV-001', '...DEV-006', ...} == {'DEV-001', '...DEV-006', ...}
L21 [row["id"] for row in refs] == [f"TS-{i:03}" for i in range(1, 171)] → ['TS-001', 'T...'TS-006', ...] == ['TS-001', 'T...'TS-006', ...]
L22 len({r["path"] for r in refs}) == len({r["blob"] for r in refs}) == 170 → 170 == 170
L23 {r["status"] for r in refs} == {"採用済", "適用候補", "非対象"} → {'採用済', '適用候補', '非対象'} == {'採用済', '適用候補', '非対象'}
期待した例外 ValueError → 規則のIDまたは名前が重複しています。
期待した例外 ValueError → 規則のIDまたは名前が重複しています。
期待した例外 ValueError → 根拠または説明がありません。DEV-024
期待した例外 ValueError → 担当検査の参照が不正です。DEV-024
期待した例外 ValueError → 担当検査の参照が不正です。DEV-024
期待した例外 ValueError → 確認済みの適用範囲・規則・担当検査との差異があります。
期待した例外 ValueError → 確認済みの適用範囲・規則・担当検査との差異があります。
期待した例外 ValueError → 根拠または説明がありません。DEV-024
期待した例外 ValueError → 開発規則に欠番があります。
期待した例外 ValueError → 既存の開発規則から担当検査を変更できません。
期待した例外 ValueError → 比較元の判定根拠または参照が不正です。
期待した例外 ValueError → 比較元の判定根拠または参照が不正です。
期待した例外 ValueError → 比較元の判定根拠または参照が不正です。
期待した例外 ValueError → 比較元170規則の原本または採否に差異があります。
期待した例外 ValueError → 比較元170規則の原本または採否に差異があります。
期待した例外 ValueError → 未登録の規則ファイルまたは分野の欠落です。
期待した例外 ValueError → 規則のない分野です。rules/api/policy.toml
```
