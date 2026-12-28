# 開発者は全入口、物理スキーマと収集ケースから主張の適用範囲を照合し、仮定のすり替えや検査式の削除を検出できる。

検査項目 `tests/architecture/test_obligations.py::test_obligation_scope`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L30 application[identity]["path"] == "Fumitsugi/TestIdentity/Resource" → 'Fumitsugi/Te...tity/Resource' == 'Fumitsugi/Te...tity/Resource'
L31 generated[helper]["handler"] == "index.handler" → 'index.handler' == 'index.handler'
L32 "CDK" in generated[helper]["reason"] → 'CDK' in 'CDKが生成した画面配備の補助関数・権限'
L33 {
        name for name, row in infrastructure["Resources"].items() if row["Type"] == "AWS::Lambda::Function"
    } == application.keys() | generated.keys() → {'ApiHandler5...84A1098', ...} == {'ApiHandler5...84A1098', ...}
L36 [row["handler"] for row in application.values()].count("index.handler") == 1 → 1 == 1
期待した例外 ValueError → CDK合成と入口の集合が異なります。
期待した例外 ValueError → CDK合成と入口の集合が異なります。
期待した例外 ValueError → CDK合成と入口の集合が異なります。
期待した例外 ValueError → CDKの配備補助関数と参照が一致しません。
期待した例外 ValueError → CDKの配備補助関数と参照が一致しません。
期待した例外 ValueError → 画面配備の構築位置が不正です。
L60 scope.render(expected) + "\n" == scope.LOCK.read_text() → '{\n  "condit...red": {}\n}\n' == '{\n  "condit...red": {}\n}\n'
L61 scope.validate(data, expected) is data → {'claims': {'ACCESS-001': {'id': 'claim/ACCESS-001', 'objective': 'ACCESS', 'test': 'tests/test_operations.py::test_br...nd', 'varchar(32)', 1, 1], ['id', 'varchar(100)', 1, 2], ['version', 'bigint', 1, 0], ['payload', 'TEXT', 1, 0]]}, ...} is {'claims': {'ACCESS-001': {'id': 'claim/ACCESS-001', 'objective': 'ACCESS', 'test': 'tests/test_operations.py::test_br...nd', 'varchar(32)', 1, 1], ['id', '
L62 data["routes"].keys() == {
        f"{method} {route.path_format}" for route in app.routes for method in route.methods
    } → dict_keys(['G...shelf/{key}']) == {'GET /api/ac...catalog', ...}
L65 data["tables"] == {"entries": [list(row) for row in physical_schema()]} → {'entries': [...TEXT', 1, 0]]} == {'entries': [...TEXT', 1, 0]]}
L66 data["sites"] == [list(row) for row in sources()] → [['access', '...efetch'], ...] == [['access', '...efetch'], ...]
L67 data["handlers"].keys() == scope.HANDLERS.keys() | scope.WORK.keys() → dict_keys(['h...ker.process']) == {'handler.han....notify', ...}
L68 set(scope.workers()) == scope.WORK.keys() | {
        "packages.backend.src.worker.consume",
        "packages.backend.src.worker.migrate",
    } → {'packages.ba...rker.process'} == {'packages.ba...rker.process'}
L72 {
        tuple(item["syntax"]) for item in data["sql"].values()
    } == scope.storage.STORE_SQL | scope.storage.DIRECT → {('catalog_co...ETWEEN'), ...} == {('catalog_co...ETWEEN'), ...}
期待した例外 ValueError → 検証義務を削除または対象外にしています。['ACCESS-001']
期待した例外 ValueError → 検証義務を削除または対象外にしています。['GET /api/access-requests']
期待した例外 ValueError → 検証義務を削除または対象外にしています。['handler.handler']
期待した例外 ValueError → 既存主張の付替えまたはケース・検査式の削減です。PUB-001
期待した例外 ValueError → 既存主張の付替えまたはケース・検査式の削減です。PUB-001
期待した例外 ValueError → 既存主張の付替えまたはケース・検査式の削減です。PUB-001
期待した例外 ValueError → 既存主張の付替えまたはケース・検査式の削減です。PUB-001
期待した例外 ValueError → 主張の変更にPR本文の要件対応が必要です。PUB-001
期待した例外 ValueError → 要件対応または除外理由の付替えです。http
L94 sorted(case for row in data["claims"].values() for case in row["cases"]) == sorted(plan) → ['tests/archi..._routes', ...] == ['tests/archi..._routes', ...]
L95 data["claims"]["ACCESS-028"]["models"] == ["tests/formal/admin.qnt"] → ['tests/formal/admin.qnt'] == ['tests/formal/admin.qnt']
L96 data["claims"]["ACCESS-014"]["models"] == ["tests/formal/access.qnt"] → ['tests/formal/access.qnt'] == ['tests/formal/access.qnt']
L97 data["claims"]["PUB-001"]["checks"] → [[49, 'assertions', '05c72731a62ad146d87966572dc8dd473190b8866b8a0e2c96d37a343229d7e2'], [50, 'expected_errors', '7aaa...67d8c9a4ec4a66308ccafd6a7cca'], [60, 'assertions', '74fb884c5d00d79161369401ae2b6d24abd3c33e3ccd709b97aa9f8fd73bbf63']]
期待した例外 ValueError → 検証義務の分母・主張・仮定・対応先に未確認の変更があります。['ACCESS-028']
期待した例外 ValueError → 検証義務の分母・主張・仮定・対応先に未確認の変更があります。['ACCESS-028']
期待した例外 ValueError → 検証義務の分母・主張・仮定・対応先に未確認の変更があります。['ACCESS-028']
期待した例外 ValueError → 検証義務の分母・主張・仮定・対応先に未確認の変更があります。['ACCESS-028']
期待した例外 ValueError → 検証義務の分母・主張・仮定・対応先に未確認の変更があります。['ACCESS-028']
期待した例外 ValueError → 検証義務の分母・主張・仮定・対応先に未確認の変更があります。['ACCESS-028']
期待した例外 ValueError → 検証義務の分母・主張・仮定・対応先に未確認の変更があります。['ACCESS-028']
期待した例外 ValueError → 検証義務の分母・主張・仮定・対応先に未確認の変更があります。['ACCESS-001']
期待した例外 ValueError → 検証義務の分母・主張・仮定・対応先に未確認の変更があります。[]
期待した例外 ValueError → 検証義務の分母・主張・仮定・対応先に未確認の変更があります。[]
期待した例外 ValueError → 検証義務の分母・主張・仮定・対応先に未確認の変更があります。[]
期待した例外 ValueError → CDK合成の画面配備元が一意ではありません。
期待した例外 ValueError → 実登録のHTTP操作または配備関数の検証義務が不一致です。
期待した例外 ValueError → 検証義務の同じキーを二重に登録しています。
期待した例外 ValueError → 主張の観測点が空または一意でありません。/tmp/pytest-of-runner/pytest-0/test_obligation_scope0/sample.py::test_empty
期待した例外 ValueError → 収集・テスト定義・受入登録の欠落または重複です。
期待した例外 ValueError → 主張IDが重複または目的と不一致です。
期待した例外 ValueError → SQL定義と発行箇所の不一致です。
期待した例外 ValueError → 入口・仮定・証明・変異の孤立した主張があります。
```
