# 合成の混在バッチと隔離キューの実測を欠測にせず、本文・キューのTLS限定参照が崩れた構成を拒否する。

検査項目 `tests/architecture/test_infrastructure.py::test_synthetic_partial_batch_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1106 baseline["conditions"] == ["OPS-064", "QA-146", "QA-206"] → ['OPS-064', '...46', 'QA-206'] == ['OPS-064', '...46', 'QA-206']
L1108 observed["initial_messages"] == 2 and observed["dead_messages"] == 1 → (2 == 2 and 1 == 1)
L1109 observed["failure_counts"] == [1] * 5 and observed["failed_receive_counts"] == [1, 2, 3, 4, 5] → ([1, 1, 1, 1, 1] == [1, 1, 1, 1, 1]
L1110 observed["same_failed_identity"] and observed["source_empty"] → (True and True)
L1111 observed["successful_index_and_notice"] and observed["failed_retained_outbox_only"] → (True and True)
L1112 observed["after_redrive"] == {"outbox": 1, "notice": 2, "index": 2} → {'outbox': 1,...2, 'index': 2} == {'outbox': 1,...2, 'index': 2}
L1113 baseline["scope"] == "synthetic only; production G6 not evaluated" → 'synthetic on...not evaluated' == 'synthetic on...not evaluated'
L1114 (
        "実関数の起動・配信・再配信・隔離移送は未実行"
        in baseline["not_executed"]["Lambda実行環境・イベントソースマッピング"]
    ) → '実関数の起動・配信・再配信・隔離移送は未実行' in '模擬SQSの可視性・再受信・隔離移送と直接ハンドラー実行。実関数の起動・配信・再配信・隔離移送は未実行'
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
L1138 verify(baseline, path, source, 1, path) == baseline → {'source': {'...aluated', ...} == {'source': {'...aluated', ...}
期待した例外 ValueError → 合成構成の不一致: AWS::S3::BucketPolicy
期待した例外 ValueError → 合成構成の不一致: AWS::S3::BucketPolicy
期待した例外 ValueError → 合成構成の不一致: 本文のTLS限定資源ポリシー
期待した例外 ValueError → 合成構成の不一致: 本文のTLS限定資源ポリシー
期待した例外 ValueError → 合成構成の不一致: 本文のTLS限定資源ポリシー
期待した例外 ValueError → 合成構成の不一致: 本文のTLS限定資源ポリシー
期待した例外 ValueError → 合成構成の不一致: 本文のTLS限定資源ポリシー
期待した例外 ValueError → 合成構成の不一致: 本文のTLS限定資源ポリシー
期待した例外 ValueError → 合成構成の不一致: AWS::SQS::QueuePolicy
期待した例外 ValueError → 合成構成の不一致: AWS::SQS::QueuePolicy
期待した例外 ValueError → 合成構成の不一致: キューのTLS限定資源ポリシー
期待した例外 ValueError → 合成構成の不一致: キューのTLS限定資源ポリシー
期待した例外 ValueError → 合成構成の不一致: キューのTLS限定資源ポリシー
期待した例外 ValueError → 合成構成の不一致: キューのTLS限定資源ポリシー
期待した例外 ValueError → 合成構成の不一致: キューのTLS限定資源ポリシー
期待した例外 ValueError → 合成構成の不一致: キューのTLS限定資源ポリシー
期待した例外 ValueError → 合成構成の不一致: AWS::SQS::QueuePolicy
期待した例外 ValueError → 合成構成の不一致: AWS::SQS::QueuePolicy
期待した例外 ValueError → 合成構成の不一致: キューのTLS限定資源ポリシー
期待した例外 ValueError → 合成構成の不一致: キューのTLS限定資源ポリシー
期待した例外 ValueError → 合成構成の不一致: キューのTLS限定資源ポリシー
期待した例外 ValueError → 合成構成の不一致: キューのTLS限定資源ポリシー
期待した例外 ValueError → 合成構成の不一致: キューのTLS限定資源ポリシー
期待した例外 ValueError → 合成構成の不一致: キューのTLS限定資源ポリシー
```
