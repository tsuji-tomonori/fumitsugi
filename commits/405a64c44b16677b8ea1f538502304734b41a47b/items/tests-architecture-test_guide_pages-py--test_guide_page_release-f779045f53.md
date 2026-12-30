# 配布したHTMLを全件読み戻し、旧SHA、別の画像、危険な要素の追記、異なる形式と余分なページを拒否する。

検査項目 `tests/architecture/test_guide_pages.py::test_guide_page_release`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L154 actual.keys() == pages.PAGES → dict_keys(['s...earch-light']) == {'search-dark...search-light'}
L170 json.loads(capsys.readouterr().out) == {k: sha256(v).hexdigest() for k, v in actual.items()} → {'search-dark...4b613b66fea1'} == {'search-dark...4b613b66fea1'}
L171 sorted(calls) == sorted((f"{portal}/guide-pages/{key}.html?sha={SHA}", 25) for key in actual) → [('https://ex...ddddddd', 25)] == [('https://ex...ddddddd', 25)]
期待した例外 ValueError → 配備した操作例が検証済みのHTMLと異なります。search-dark
期待した例外 ValueError → 配備した操作例が検証済みのHTMLと異なります。search-dark
期待した例外 ValueError → 操作例の版・明暗が一致しません。
期待した例外 ValueError → 操作例の版・明暗が一致しません。
期待した例外 ValueError → 操作例の配布資材に過不足があります。
L185 (
        'packages.tools.ci.guide_pages packages/frontend/dist --portal "$portal" --sha "$GITHUB_SHA"'
        in (pages.ROOT.parents[1] / ".github/workflows/deploy.yml").read_text()
    ) → 'packages.tools.ci.guide_pages packages/frontend/dist --portal "$portal" --sha "$GITHUB_SHA"' in 'name: Deploy to AWS\n\non:\n  push:\n    branches: [main]\n  workflow_dispatch:\n\npermissions: {}\n\njobs:\n  verify...・終了済み障害を照合\n        env:\n          GH_TOKEN: ${{ github.token }}\n        run: python -m packages.tools.ci.incident\n'
```
