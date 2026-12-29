# 同じ接続依存から再現可能なLayerを生成し、CAが欠けた配布物を拒否する。

検査項目 `tests/architecture/test_distribution.py::test_dsql_layer`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 FileNotFoundError → [Errno 2] No such file or directory
期待した例外 ValueError → DSQL接続用の依存がありません。psycopg
L1844 not archive.exists() → not False
期待した例外 ValueError → DSQL接続用の依存がありません。psycopg_binary
L1844 not archive.exists() → not False
期待した例外 ValueError → DSQL接続用の依存がありません。certifi
L1844 not archive.exists() → not False
L1851 sorted(p.name for p in root.iterdir()) == ["unrelated"] → ['unrelated'] == ['unrelated']
L1853 set(packed.namelist()) == {
                "python/certifi/cacert.pem",
                "python/certifi/__init__.py",
                "python/psycopg/__init__.py",
                "python/psycopg_binary/__init__.py",
                "python/psycopg_binary.libs/__init__.py",
            } → {'python/cert.../__init__.py'} == {'python/cert.../__init__.py'}
期待した例外 FileNotFoundError → [Errno 2] No such file or directory
期待した例外 ValueError → DSQL接続用の依存がありません。psycopg
L1844 not archive.exists() → not False
期待した例外 ValueError → DSQL接続用の依存がありません。psycopg_binary
L1844 not archive.exists() → not False
期待した例外 ValueError → DSQL接続用の依存がありません。certifi
L1844 not archive.exists() → not False
L1851 sorted(p.name for p in root.iterdir()) == ["unrelated"] → ['unrelated'] == ['unrelated']
L1853 set(packed.namelist()) == {
                "python/certifi/cacert.pem",
                "python/certifi/__init__.py",
                "python/psycopg/__init__.py",
                "python/psycopg_binary/__init__.py",
                "python/psycopg_binary.libs/__init__.py",
            } → {'python/cert.../__init__.py'} == {'python/cert.../__init__.py'}
L1861 archives[0] == archives[1] → b'PK\x03\x04\...1\x00\x00\x00' == b'PK\x03\x04\...1\x00\x00\x00'
```
