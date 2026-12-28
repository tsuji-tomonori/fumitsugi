# CI・Gitフック・HTML/CSS・Nodeの参照を追い、入口を外した資材と未利用画像を検出する。

検査項目 `tests/architecture/test_reachability.py::test_asset_entry_references`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L95 not missing → not set()
L96 roots[".github/workflows/demo.yml"] == "GitHub Actionsの直接トリガー" → 'GitHub Actio...a\u30ac\u30fc' == 'GitHub Actio...a\u30ac\u30fc'
L97 ".github/workflows/reusable.yml" not in roots → '.github/workflows/reusable.yml' not in {'.githooks/pre-commit': 'Git pre-commitフック', 'packages/frontend/public/index.html': 'ブラウザー公開入口', 'packages/frontend/src/web_app/app.py': 'Pyscript画面の配布起動点', '.github/workflows/demo.yml': 'GitHub Actionsの直接トリガー', ...}
L106 missing == {
        "packages/frontend/public/image.png",
        "packages/frontend/public/unused.png",
        "tests/e2e/flows/normal.cjs",
        "tests/e2e/flows/unused.cjs",
        ".github/workflows/uninvoked.yml",
    } → {'.github/wor...s/unused.cjs'} == {'.github/wor...s/unused.cjs'}
```
