# 運用担当者は停止・補填・再適用・旧画面再送・権限・共同床の欠落や差替えを検出し、実環境の未測定を区別できる。

検査項目 `tests/architecture/test_migration_report.py::test_migration_report`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L14 len(baseline["ddl_stops"]) == 12 and len(baseline["format_stops"]) == 8 → (12 == 12 and 8 == 8)
L15 set(baseline["migration_matrix"]["cases"]) == {"new-0", "old-0", "new-1", "old-1"} → {'new-0', 'ne...d-0', 'old-1'} == {'new-0', 'ne...d-0', 'old-1'}
L16 baseline["format_stops"]["before-floor"]["interrupted"] == 0 → 0 == 0
L17 baseline["double_migration"]["versions"] == [5, 8, 9] → [5, 8, 9] == [5, 8, 9]
L33 result["measurements"] == baseline and result["source"] == source and result["attempt"] == 3 → ({'ddl_stops':...version': 2}}} == {'ddl_stops':...'閲覧'], ...}}}}
L34 result["environment"] == {
        "physical": "SQLite",
        "permissions": "合成権限",
        "dsql": None,
        "cost": None,
        "rto": None,
    } → {'cost': None...'SQLite', ...} == {'physical': ...t': None, ...}
L41 "未計測" in (tmp_path / "migration-resumption.md").read_text() → '未計測' in '# 移行停止と旧新形式の相互運用\n\n対象版 `bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb`\u3000実行 25\u3000試行 3\n\n共同読取床の配備元 `aaaaaaaaaaaaaaa...|1|404|409|\n|old-1|2|404|409|\n|new-0|1|404|409|\n|new-1|2|404|409|\n\n[全停止位置・配備元・監査の実測](migration-resumption.json)\n'
期待した例外 ValueError → 移行の試験原本が一致しません。ddl_stops
期待した例外 ValueError → 移行の停止位置、確定順、再適用または互換性床に差があります。ddl_stops
期待した例外 ValueError → 移行の停止位置、確定順、再適用または互換性床に差があります。ddl_stops
期待した例外 ValueError → 移行の停止位置、確定順、再適用または互換性床に差があります。double_migration
期待した例外 ValueError → 移行の停止位置、確定順、再適用または互換性床に差があります。format_stops
期待した例外 ValueError → 移行の停止位置、確定順、再適用または互換性床に差があります。format_stops
期待した例外 ValueError → 移行の停止位置、確定順、再適用または互換性床に差があります。format_stops
期待した例外 ValueError → 移行の停止位置、確定順、再適用または互換性床に差があります。migration_matrix
期待した例外 ValueError → 移行の停止位置、確定順、再適用または互換性床に差があります。migration_matrix
期待した例外 ValueError → 移行の停止位置、確定順、再適用または互換性床に差があります。migration_matrix
期待した例外 ValueError → 移行の停止位置、確定順、再適用または互換性床に差があります。migration_matrix
期待した例外 ValueError → 移行の停止位置、確定順、再適用または互換性床に差があります。migration_matrix
期待した例外 ValueError → 移行の停止位置、確定順、再適用または互換性床に差があります。migration_matrix
期待した例外 ValueError → 移行の停止位置、確定順、再適用または互換性床に差があります。migration_matrix
期待した例外 ValueError → 移行の停止位置、確定順、再適用または互換性床に差があります。migration_matrix
```
