# 検証担当者は主張から検査式・実通信・SQL・移行・変異・モデルを逆引きし、古い試行や未実行を拒否できる。

検査項目 `tests/architecture/test_obligations.py::test_obligation_graph`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 検証義務の実行元・試行・ケースが不一致です。tests/test_sample.py::test_item
期待した例外 ValueError → 検証義務の実行元・試行・ケースが不一致です。tests/test_sample.py::test_item
期待した例外 ValueError → 検証義務の実行元・試行・ケースが不一致です。tests/test_sample.py::test_item
期待した例外 ValueError → 検証義務の実行元・試行・ケースが不一致です。tests/test_sample.py::test_item
期待した例外 ValueError → 検証義務の実行元・試行・ケースが不一致です。tests/test_sample.py::test_item
L322 result["forward"][cid]["migration"] == ["packages.backend.src.worker.migrate"] → ['packages.ba...rker.migrate'] == ['packages.ba...rker.migrate']
L323 result["reverse"]["check"]["tests/test_sample.py#L3"] == [cid] → ['PUB-001'] == ['PUB-001']
L324 result["reverse"]["calls"]["packages/unit.py#L1"] == [cid] → ['PUB-001'] == ['PUB-001']
L325 result["reverse"]["table"]["entries"] == [cid] → ['PUB-001'] == ['PUB-001']
L326 result["reverse"]["ddl"]["entries"] == [cid] → ['PUB-001'] == ['PUB-001']
L327 result["reverse"]["issued_statement"]["key"] == [cid] → ['PUB-001'] == ['PUB-001']
L328 result["reverse"]["proof_obligation"]["tests/formal/model.qnt valid check doc"] == [cid] → ['PUB-001'] == ['PUB-001']
L329 result["reverse"]["route"]["packages/unit.py#L1"] == [cid] → ['PUB-001'] == ['PUB-001']
L330 result["reverse"]["entry_sql"]["process INSERT outbox"] == [cid] → ['PUB-001'] == ['PUB-001']
期待した例外 ValueError → 発行元の重複したSQL定義があります。
L337 any("置換済み" in line for line in graph.markdown(build(events))) → True
L338 result["reverse"]["model"]["model.qnt"] == [cid] → ['PUB-001'] == ['PUB-001']
L339 result["reverse"]["mutation"]["欠陥"] == [cid] → ['PUB-001'] == ['PUB-001']
L340 result["reverse"]["executed_handler"]["worker"] == [cid] → ['PUB-001'] == ['PUB-001']
L341 result["reverse"]["http"]["GET /doc"] == [cid] → ['PUB-001'] == ['PUB-001']
L342 not result["exclusions"][cid] → not {}
期待した例外 ValueError → 実行位置の重複または順序違いです。
期待した例外 ValueError → 非HTTP経路のSQLと発行位置の対応が欠落しています。
期待した例外 ValueError → 非HTTP経路のSQLと発行位置の対応が欠落しています。
期待した例外 ValueError → 主張の検査式に未観測・差替えがあります。PUB-001
期待した例外 ValueError → 未接続の入口・物理表があります。['GET /doc']
期待した例外 ValueError → 未登録の論理レコードです。
期待した例外 ValueError → 未登録の実通信です。
期待した例外 ValueError → 非HTTP経路のSQLと発行位置の対応が欠落しています。
期待した例外 ValueError → SQLの列番号がありません。
期待した例外 ValueError → 収集済み検査と実行観測に過不足があります。
期待した例外 ValueError → 指定変異の対象条件・観測が重複または欠落しています。
期待した例外 ValueError → 変異と検査式・実行結果が一致しません。
期待した例外 ValueError → 検証義務に空または重複した関係があります。
期待した例外 ValueError → 実行位置のソースが配布領域外です。
期待した例外 ValueError → 実行位置の行が存在しません。
期待した例外 ValueError → 受入結果と検証義務の実行原本が一致しません。
期待した例外 ValueError → 検証義務から参照するケースの証跡がありません。
L393 scope.load(out / "obligations.json") == result → {'attempt': 3...e}, ...}, ...} == {'source': {'...], ...}}, ...}
L394 "未接続 0" in (out / "obligations.md").read_text() → '未接続 0' in '# 主張と検証義務\n\n対象版 `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa`\u3000実行 25\u3000試行 3\n\n対象 1 条件、対象外 0、未接続 0。実行 1 ケース、検査位置...3000検査式 1、実装位置 1、SQL 3\n- [`tests/test_sample.py::test_item`](items/tests-test_sample-py--test_item-c3d4828117.md)\n\n'
L396 any("形式証明の対象外" in line for line in graph.markdown(build(events))) → True
```
