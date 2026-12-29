# 通常ガイドの撮影元、テーマ、SHA、試行、原画・赤枠の対を拘束し、旧画面や欠測、秘密値の持ち込みを拒否する。

検査項目 `tests/architecture/test_guide_pages.py::test_guide_page_sources`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 操作例と画像の撮影元・版・明暗・属性が異なります。search-dark
期待した例外 ValueError → 操作例と画像の撮影元・版・明暗・属性が異なります。search-dark
期待した例外 ValueError → 操作例と画像の撮影元・版・明暗・属性が異なります。search-dark
期待した例外 ValueError → 操作例と画像の撮影元・版・明暗・属性が異なります。search-dark
期待した例外 ValueError → 操作例と画像の撮影元・版・明暗・属性が異なります。search-dark
期待した例外 ValueError → 操作例と画像の撮影元・版・明暗・属性が異なります。search-dark
期待した例外 ValueError → 操作例と画像の撮影元・版・明暗・属性が異なります。search-dark
期待した例外 ValueError → 操作例と画像の撮影元・版・明暗・属性が異なります。search-dark
期待した例外 ValueError → 操作例と画像の撮影元・版・明暗・属性が異なります。search-dark
期待した例外 ValueError → 操作例と画像の撮影元・版・明暗・属性が異なります。search-dark
期待した例外 ValueError → 操作例と画像の撮影元・版・明暗・属性が異なります。search-dark
期待した例外 ValueError → 操作例と画像の撮影元・版・明暗・属性が異なります。search-dark
期待した例外 ValueError → 操作例の撮影記録がありません。
期待した例外 ValueError → 操作例の撮影記録に過不足があります。
期待した例外 ValueError → 手順の画像が不足しているか、余分な画像があります。
L142 (
        "packages.tools.ci.guide_pages packages/frontend/dist"
        in (pages.ROOT.parents[1] / ".github/workflows/check.yml").read_text()
    ) → 'packages.tools.ci.guide_pages packages/frontend/dist' in 'name: Verify\non:\n  schedule:\n    - cron: \'18 17 * * 1\'\n  push:\n    branches: [main]\n  pull_request:\n    type...ER_TEMP/pulls.json" . > "$RUNNER_TEMP/verification/merge.json"\n          bash packages/tools/ci/publish_evidence.sh\n'
```
