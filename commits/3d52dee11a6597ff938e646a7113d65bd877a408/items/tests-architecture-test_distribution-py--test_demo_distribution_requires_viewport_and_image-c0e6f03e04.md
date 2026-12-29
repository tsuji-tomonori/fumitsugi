# デモの9場面を3つの幅で比べ、切り抜きや誤った版・差し替え画像を証跡に載せない。

検査項目 `tests/architecture/test_distribution.py::test_demo_distribution_requires_viewport_and_image`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1938 len(demo_files(directory, source)) == 38 → 38 == 38
期待した例外 ValueError → デモ比較の証跡が別の版または条件です。
期待した例外 ValueError → デモ比較の証跡が不足しています。
期待した例外 ValueError → デモ比較の撮影条件または画像が不一致です: intake-phone.png
期待した例外 ValueError → デモ比較の撮影条件または画像が不一致です: intake-phone.png
期待した例外 ValueError → デモ比較の撮影条件または画像が不一致です: intake-phone.png
期待した例外 ValueError → デモ比較の撮影条件または画像が不一致です: intake-phone.png
期待した例外 ValueError → デモ比較の撮影条件または画像が不一致です: intake-phone.png
期待した例外 ValueError → デモ比較の撮影条件または画像が不一致です: intake-phone.png
L1975 "intake-phone.png" in demo_files(directory, source) → 'intake-phone.png' in {'answer-desktop.png', 'answer-phone.png', 'answer-tablet.png', 'approval-review-desktop.png', 'approval-review-phone.png', 'approval-review-tablet.png', ...}
期待した例外 ValueError → デモ比較の証跡が不足しています。
```
