# 同じ認証セッションの操作を照合でき、ログにはトークンや認証クレーム原文が残らない。

検査項目 `tests/test_operations.py::test_api_trace`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L27 first["session"] == second["session"] and len(first["session"]) == 24 → ('9d812dfec8a46a97a2191b6b' == '9d812dfec8a46a97a2191b6b'
L28 second["requestId"] == "00000000-0000-4000-a000-000000000002" and second["status"] == 503 → ('00000000-000...-000000000002' == '00000000-000...-000000000002'
L29 other["session"] is None → None is None
L30 caplog.records[1].levelno == logging.ERROR → 40 == 40
L31 all(value not in caplog.text for value in claims.values()) → True
```
