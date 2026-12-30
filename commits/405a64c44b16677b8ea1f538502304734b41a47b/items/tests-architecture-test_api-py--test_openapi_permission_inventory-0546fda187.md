# 全公開操作に権限を必須とし、順序を変えても同じ一覧を生成し、定義の欠落を検出する。

検査項目 `tests/architecture/test_api.py::test_openapi_permission_inventory`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L233 len(lines) == 4 + sum(len(methods) for methods in spec["paths"].values()) → 63 == (4 + 59)
L234 inventory({**spec, "paths": dict(reversed(spec["paths"].items()))}) == lines → ['# APIの権限条件'...承認管理者 |', ...] == ['# APIの権限条件'...承認管理者 |', ...]
期待した例外 ValueError → 権限定義がありません: get /api/me
期待した例外 ValueError → 権限定義とAPIの差分: ['replay']
```
