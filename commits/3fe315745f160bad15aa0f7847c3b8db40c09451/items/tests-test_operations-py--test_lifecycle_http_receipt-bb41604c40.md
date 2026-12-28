# 障害時の空応答やHTMLでもHTTP結果を保存し、本文や認証情報は証跡から除く。

検査項目 `tests/test_operations.py::test_lifecycle_http_receipt`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L873 (
        subprocess.run(
            ["node", "-e", script], env=os.environ | {"DIAGNOSTICS": str(tmp_path)}, check=True
        ).returncode
        == 0
    ) → 0 == 0
```
