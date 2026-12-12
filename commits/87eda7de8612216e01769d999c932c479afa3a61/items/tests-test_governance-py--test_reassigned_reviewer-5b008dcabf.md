# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '8d46f1d34844557e4adceb9282a0b16568428bfe82d260403cc9a893a3ae9090', 'document': '7ba2edad38014fb08e0522375796d969', 'author': 'reader', 'steps': ['2cb444d999244ba48c0705f9b85cca15'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
