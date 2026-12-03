# 試験配備の成功、異なる版の公開失敗、直前版への復旧をHTTP応答で確認する。

検査項目 `tests/architecture/test_quality_gates.py::test_release_selection`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
期待した例外 ValueError → 実サイトの配備SHAが不一致です。
L133 json.loads(path.read_text()) == marker(previous) → {'sha': 'aaaa...aaaaaaaaaaaa'} == {'sha': 'aaaa...aaaaaaaaaaaa'}
```
