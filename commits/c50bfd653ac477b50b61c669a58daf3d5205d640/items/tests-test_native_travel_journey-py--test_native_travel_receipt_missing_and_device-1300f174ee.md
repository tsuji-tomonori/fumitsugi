# 二つの異なる旅費・幅を固定し、場面未実行・重複・偽の実機・狭幅スクロール欠落を拒否する。

検査項目 `tests/test_native_travel_journey.py::test_native_travel_receipt_missing_and_device`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L130 check_measurements(honest[:1], cases=["travel-parent"]) is None → None is None
L131 check_measurements(honest[1:], cases=["travel-independent"]) is None → None is None
期待した例外 ValueError → 旅費業務証跡: 検証対象のシナリオ指定不正。
期待した例外 ValueError → 旅費業務証跡: シナリオの欠落・重複・順序不一致。
期待した例外 ValueError → 旅費業務証跡: シナリオの欠落・重複・順序不一致。
期待した例外 ValueError → 旅費業務証跡: シナリオの欠落・重複・順序不一致。
期待した例外 ValueError → 旅費業務証跡: 実行条件・証跡の欠落または重複。
期待した例外 ValueError → 旅費業務証跡: 端末条件を偽ってはいけません。
期待した例外 ValueError → 旅費業務証跡: 狭幅で実際に横スクロールしていません。
期待した例外 ValueError → 旅費業務証跡: スクロール計測が不正です。
期待した例外 ValueError → 旅費業務証跡: 検索の版が一致しません。
期待した例外 ValueError → 旅費業務証跡: 証跡の欠落・余剰項目があります。
```
