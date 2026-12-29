# 固定の公開節で推論障害・件数不一致・不正ベクトル時は語彙検索の根拠だけを使う。

検査項目 `tests/test_embeddings.py::test_model_failure_falls_back`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L66 rank_keys("復旧", sections, scores) == [("a", "one", 1)] → [('a', 'one', 1)] == [('a', 'one', 1)]
L67 rank_keys("交通費", sections, scores) == [] → [] == []
L66 rank_keys("復旧", sections, scores) == [("a", "one", 1)] → [('a', 'one', 1)] == [('a', 'one', 1)]
L67 rank_keys("交通費", sections, scores) == [] → [] == []
L66 rank_keys("復旧", sections, scores) == [("a", "one", 1)] → [('a', 'one', 1)] == [('a', 'one', 1)]
L67 rank_keys("交通費", sections, scores) == [] → [] == []
L70 rank_keys("交通費", sections, scores) == [] → [] == []
L70 rank_keys("交通費", sections, scores) == [] → [] == []
L70 rank_keys("交通費", sections, scores) == [] → [] == []
L70 rank_keys("交通費", sections, scores) == [] → [] == []
L70 rank_keys("交通費", sections, scores) == [] → [] == []
L72 rank_keys("交通費", sections, {("one", 1): ["本文"]}) == [] → [] == []
```
