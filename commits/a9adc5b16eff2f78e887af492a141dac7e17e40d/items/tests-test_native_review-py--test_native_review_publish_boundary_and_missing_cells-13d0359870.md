# 固定版の旧式・セルエラー・集計エラー・グラフ参照切れを公開前だけ拒否する。

検査項目 `tests/test_native_review.py::test_native_review_publish_boundary_and_missing_cells`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L42 publication_problems(valid) == [] → [] == []
期待した例外 Problem → 旧申請の派生結果を再検証して再提出してください。
L48 any("未検証の数式" in e for e in publication_problems(legacy)) → True
L49 any("未検証の旧集計" in e for e in publication_problems(legacy)) → True
L55 any("#REF!" in e for e in publication_problems(invalid)) → True
L56 any("#VALUE!" in e for e in publication_problems(invalid)) → True
L57 any("計算エラー" in e for e in publication_problems(invalid)) → True
L58 any("元のピボット" in e for e in publication_problems(invalid)) → True
L61 any("開始セル" in e for e in publication_problems(broken)) → True
```
