# 画面の短縮名と別名を解決し、移動では増えない孤立・相互再帰・循環・非公開参照を検出する。

検査項目 `tests/architecture/test_dependencies.py::test_packaged_references`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L166 regression(before, before | {feature: "\n\n" + before[feature]}, {"app"}) == [[], [], [], []] → [[], [], [], []] == [[], [], [], []]
L172 {"feature.first", "feature.second"} <= set(lost) → {'feature.first', 'feature.second'} <= {'feature._hidden', 'feature.first', 'feature.second'}
L173 ("feature", "app") in cycles and ("app", "feature._hidden") in private → (('feature', 'app') in [('app', 'feature'), ('feature', 'app')] and ('app', 'feature._hidden') in [('app', 'feature._hidden')])
L174 not unused → not []
L175 regression(before, before | {entry: "pass"}, {"app"})[-1] == ["feature"] → ['feature'] == ['feature']
```
