# 全公開操作に権限を必須とし、順序を変えても同じ一覧を生成し、定義の欠落を検出する。

検査項目 `tests/architecture/test_api.py::test_openapi_permission_inventory`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L76 len(lines) == 4 + sum(len(methods) for methods in spec["paths"].values()) → 37 == (4 + 33)
L77 inventory({**spec, "paths": dict(reversed(spec["paths"].items()))}) == lines → ['# APIの権限条件'...承認管理者 |', ...] == ['# APIの権限条件'...承認管理者 |', ...]
期待した例外 ValueError → 権限定義がありません: get /api/me
期待した例外 ValueError → 権限定義とAPIの差分: ['replay']
```
