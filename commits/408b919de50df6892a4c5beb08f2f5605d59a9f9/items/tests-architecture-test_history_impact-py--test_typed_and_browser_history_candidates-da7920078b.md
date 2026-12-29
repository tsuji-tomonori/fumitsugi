# 明示型・validator・DOM操作から当時の条件を逆引きし、無関係な型・普通のメソッド・コメントを候補にしない。

検査項目 `tests/architecture/test_history_impact.py::test_typed_and_browser_history_candidates`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1082 detected["QA-001"] == {
        "packages.database.src.store.Store.read",
        "packages.database.src.store.Store.from_fixture",
    } → {'packages.da...e.Store.read'} == {'packages.da...e.Store.read'}
L1086 detected["QA-002"] == {"packages.frontend.src.web_app.panel.Grid.move"} → {'packages.fr...el.Grid.move'} == {'packages.fr...el.Grid.move'}
L1087 detected["QA-003"] == {"packages.backend.src.schemas.Contract.validate"} → {'packages.ba...act.validate'} == {'packages.ba...act.validate'}
L1088 {
        "packages.frontend.src.web_app.panel.panel",
        "packages.frontend.src.web_app.panel.helper_panel",
        "packages.frontend.src.web_app.panel.Editor.callback",
    } <= detected["QA-004"] → {'packages.frontend.src.web_app.panel.Editor.callback', 'packages.frontend.src.web_app.panel.helper_panel', 'packages.frontend.src.web_app.panel.panel'} <= {'packages.frontend.src.web_app.panel.Editor.callback', 'packages.frontend.src.web_app.panel.Grid.move', 'packages.frontend.src.web_app.panel.helper_panel', 'packages.frontend.src.web_app.panel.panel'}
L1093 "当時のCJS明示操作要素" in result["links"]["QA-004"]["via"] → '当時のCJS明示操作要素' in ['当時のCJS明示操作要素', '当時のテスト静的依存']
L1094 {
        "packages.database.src.store.Store.unused",
        "packages.database.src.store.Other.read",
        "packages.backend.src.schemas.Contract.ignored",
        "packages.frontend.src.web_app.panel.Grid.unused",
        "packages.frontend.src.web_app.panel.unused",
        "packages.frontend.src.web_app.panel.hidden",
        "packages.frontend.src.web_app.panel.string_only",
        "packages.frontend.src.web_app.panel.shadowed",
        "packages.frontend.src.web_app.panel.unrelated_id",
        "packages.frontend.src.web_app.panel.duplicate_a",
        "packages.frontend.src.web_app.panel.duplicate_b",
        "packages.frontend.src.web_app.panel.short_role",
        "packages.frontend.src.web_app.panel.longer_role",
    } <= set(result["untraced"]) → {'packages.backend.src.schemas.Contract.ignored', 'packages.database.src.store.Other.read', 'packages.database.src.sto...rid.unused', 'packages.frontend.src.web_app.panel.duplicate_a', 'packages.frontend.src.web_app.panel.duplicate_b', ...} <= {'packages.backend.src.schemas.Contract.ignored', 'packages.database.src.store.Other.read', 'packages.database.src.sto...rid.unused', 'packages.frontend.src
L1113 impact(after, moved)["changes"] == {} → {} == {}
```
