# 証跡公開は照合済みのチェックアウト・統合イベント・一件のマージ済みPRだけを受け入れる。

検査項目 `tests/architecture/test_quality_gates.py::test_archive_lineage`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L208 provenance.identity() == source → {'repository'...'pr': '', ...} == {'repository'...un': '4', ...}
期待した例外 ValueError → 検査対象SHAが不一致: 78dca07c8951364555542dc4cd911a869d660414
L216 provenance.identity() == {**source, "event": "pull_request", "pr": "5"} → {'repository'...pr': '5', ...} == {'repository'...un': '4', ...}
L228 result == {**source, "head": pr["head"]["sha"], "merged_pr": 5} → {'repository'...un': '4', ...} == {'repository'...un': '4', ...}
L236 json.loads(published.stdout) == result → {'repository'...'pr': '', ...} == {'repository'...un': '4', ...}
L240 stage.returncode == 2 and "stage-reports は distribution 専用" in stage.stderr → (2 == 2 and 'stage-reports は distribution 専用' in 'usage: python -m packages.tools.ci.provenance [-h]\n                                              {stamp,check,check-...                       group root\npython -m packages.tools.ci.provenance: error: stage-reports は distribution 専用です。\n')
期待した例外 ValueError → 配布物はチェックアウトと別の展開先が必要です。
期待した例外 ValueError → unknown-group
期待した例外 ValueError → 統合版とマージ済みPRが一致しません。
期待した例外 ValueError → 統合版とマージ済みPRが一致しません。
期待した例外 ValueError → 統合版とマージ済みPRが一致しません。
期待した例外 ValueError → 統合版とマージ済みPRが一致しません。
期待した例外 ValueError → 統合版とマージ済みPRが一致しません。
期待した例外 ValueError → 統合版とマージ済みPRが一致しません。
期待した例外 ValueError → PR先端SHAが不正です。
```
