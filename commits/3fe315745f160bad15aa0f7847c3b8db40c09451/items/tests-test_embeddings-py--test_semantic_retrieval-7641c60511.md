# 語の異なる観点でも意味の近い公開節を提案し無関係な節を除く。

検査項目 `tests/test_embeddings.py::test_semantic_retrieval`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L43 embeddings.similar("復旧", sections, scores) == sections[:1] → [{'document':...': '運営', ...}] == [{'document':...': '運営', ...}]
L44 embeddings.similar("切り戻し", sections, scores) == sections[:1] → [{'document':...': '運営', ...}] == [{'document':...': '運営', ...}]
```
