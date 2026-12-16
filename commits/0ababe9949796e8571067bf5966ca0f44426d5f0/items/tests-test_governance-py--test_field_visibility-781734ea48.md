# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '6f394a20481b425eadfdf319fa6804ba' in {'18fda26fbe544a5f9a68a5784e38424c', '6f394a20481b425eadfdf319fa6804ba'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '9bdd9773bbcb4bcdb0daeb1bc6a9639d' not in {'18fda26fbe544a5f9a68a5784e38424c', '6f394a20481b425eadfdf319fa6804ba'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '6f394a20481b425eadfdf319fa6804ba' not in {'18fda26fbe544a5f9a68a5784e38424c', '53d2816561944f4788c107adf45b79ec'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '9bdd9773bbcb4bcdb0daeb1bc6a9639d' in {'18fda26fbe544a5f9a68a5784e38424c', '53d2816561944f4788c107adf45b79ec', '6f394a20481b425eadfdf319fa6804ba', '9bdd9773bbcb4bcdb0daeb1bc6a9639d'}
```
