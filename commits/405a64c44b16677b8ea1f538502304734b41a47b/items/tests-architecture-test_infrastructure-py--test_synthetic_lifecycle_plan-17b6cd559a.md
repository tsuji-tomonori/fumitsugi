# 合成したAWSの入口・本文・索引・ロールを実際の参照と照合し、欠落・誤接続・古い証跡を拒む。

検査項目 `tests/architecture/test_infrastructure.py::test_synthetic_lifecycle_plan`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L936 resources[config["body"]]["Type"] == "AWS::S3::Bucket" → 'AWS::S3::Bucket' == 'AWS::S3::Bucket'
L937 resources[config["queue"]]["Type"] == "AWS::SQS::Queue" → 'AWS::SQS::Queue' == 'AWS::SQS::Queue'
L938 config["batch"] == 5 and config["visibility"] == 180 → (5 == 5 and 180 == 180)
L942 verify(good, original, source, 1, original) == good → {'source': {'...aluated', ...} == {'source': {'...aluated', ...}
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 模擬経路の版・構成・検査集合・未実行の記録が不一致です。
期待した例外 ValueError → 合成構成の不一致: 関数の配備元SHA
期待した例外 ValueError → 合成構成の不一致: 関数の配備元SHA
期待した例外 ValueError → 合成構成の不一致: 必要な構成権限 s3:GetObject,s3:PutObject
期待した例外 ValueError → 合成構成の不一致: キューの索引先・部分失敗
期待した例外 ValueError → 合成構成の不一致: キューの索引先・部分失敗
期待した例外 ValueError → 合成構成の不一致: 入口のJWT・スコープ
```
