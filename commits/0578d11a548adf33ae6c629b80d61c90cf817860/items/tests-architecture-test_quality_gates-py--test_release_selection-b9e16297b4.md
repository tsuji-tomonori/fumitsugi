# 試験配備の成功、異なる版の公開失敗、直前版への復旧をHTTP応答で確認する。

検査項目 `tests/architecture/test_quality_gates.py::test_release_selection`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 実サイトの配備SHAが不一致です。
L162 json.loads(path.read_text()) == marker(previous) → {'sha': 'aaaa...aaaaaaaaaaaa'} == {'sha': 'aaaa...aaaaaaaaaaaa'}
```
