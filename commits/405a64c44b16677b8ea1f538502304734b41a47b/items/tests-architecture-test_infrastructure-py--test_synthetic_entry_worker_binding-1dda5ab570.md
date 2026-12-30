# 合成経路の入口権限・配備資材・索引起動を正本から照合し、実モック成功とは別に構成不一致を拒否する。

検査項目 `tests/architecture/test_infrastructure.py::test_synthetic_entry_worker_binding`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2072 resources[api]["Properties"]["Code"] == resources[worker]["Properties"]["Code"] → {'S3Bucket': ...d82c8ceb.zip'} == {'S3Bucket': ...d82c8ceb.zip'}
L2073 resources[permission]["Properties"]["Principal"] == "apigateway.amazonaws.com" → 'apigateway.amazonaws.com' == 'apigateway.amazonaws.com'
L2074 resources[mapping]["Properties"].get("Enabled", True) is True → True is True
L2078 verify(receipt, original, source, 1, original) == receipt → {'source': {'...aluated', ...} == {'source': {'...aluated', ...}
期待した例外 ValueError → 合成構成の不一致: API・索引の同じ配布資材
期待した例外 ValueError → 合成構成の不一致: API・索引の同じ配布資材
期待した例外 ValueError → 合成構成の不一致: API・索引の同じ配布資材
期待した例外 ValueError → 合成構成の不一致: API・索引の同じ配布資材
期待した例外 ValueError → 合成構成の不一致: 入口の限定されたLambda起動許可
期待した例外 ValueError → 合成構成の不一致: 入口の限定されたLambda起動許可
期待した例外 ValueError → 合成構成の不一致: 入口の限定されたLambda起動許可
期待した例外 ValueError → 合成構成の不一致: 入口の限定されたLambda起動許可
期待した例外 ValueError → 合成構成の不一致: 入口の限定されたLambda起動許可
期待した例外 ValueError → 合成構成の不一致: 入口の限定されたLambda起動許可
期待した例外 ValueError → 合成構成の不一致: 入口の限定されたLambda起動許可
期待した例外 ValueError → 合成構成の不一致: 入口の限定されたLambda起動許可
期待した例外 ValueError → 合成構成の不一致: 入口の限定されたLambda起動許可
期待した例外 ValueError → 合成構成の不一致: 入口の限定されたLambda起動許可
期待した例外 ValueError → 合成構成の不一致: キューの索引先・部分失敗
期待した例外 ValueError → 合成構成の不一致: キューの索引先・部分失敗
期待した例外 ValueError → 合成構成の不一致: キューの索引先・部分失敗
期待した例外 ValueError → 合成構成の不一致: キューの索引先・部分失敗
期待した例外 ValueError → 合成構成の不一致: 入口の配備ステージ
期待した例外 ValueError → 合成構成の不一致: 入口の配備ステージ
期待した例外 ValueError → 合成構成の不一致: AWS::ApiGatewayV2::Stage
期待した例外 ValueError → 合成構成の不一致: AWS::ApiGatewayV2::Stage
期待した例外 ValueError → 合成構成の不一致: Lambdaロールの信頼関係
期待した例外 ValueError → 合成構成の不一致: Lambdaロールの信頼関係
期待した例外 ValueError → 合成構成の不一致: 未評価の追加IAMポリシー
期待した例外 ValueError → 合成構成の不一致: 未評価の追加IAMポリシー
期待した例外 ValueError → 合成構成の不一致: 未評価の追加IAMポリシー
期待した例外 ValueError → 合成構成の不一致: 未評価の追加IAMポリシー
期待した例外 ValueError → 合成構成の不一致: 入口の限定されたLambda起動許可
期待した例外 ValueError → 合成構成の不一致: 入口の限定されたLambda起動許可
期待した例外 ValueError → 合成構成の不一致: 入口の限定されたLambda起動許可
期待した例外 ValueError → 合成構成の不一致: 入口の限定されたLambda起動許可
期待した例外 ValueError → 合成構成の不一致: 入口の限定されたLambda起動許可
期待した例外 ValueError → 合成構成の不一致: 入口の限定されたLambda起動許可
期待した例外 ValueError → 合成構成の不一致: CloudFrontのAPI転送先
期待した例外 ValueError → 合成構成の不一致: CloudFrontのAPI転送先
期待した例外 ValueError → 合成構成の不一致: 配布資材のアカウント・リージョン
期待した例外 ValueError → 合成構成の不一致: 配布資材のアカウント・リージョン
L2145 verify(receipt, original, source, 1, path) == receipt → {'source': {'...aluated', ...} == {'source': {'...aluated', ...}
L2146 receipt["scope"] == "synthetic only; production G6 not evaluated" → 'synthetic on...not evaluated' == 'synthetic on...not evaluated'
```
