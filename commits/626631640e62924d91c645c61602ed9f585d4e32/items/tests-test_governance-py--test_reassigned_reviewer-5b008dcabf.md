# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '4280546b7795fd5fccdd7884a153ab099d1bd4773207660d727ffabfc4690528', 'document': 'f6c928da4cb041909126aa938da46c95', 'author': 'reader', 'steps': ['386d5e420bc549af927e68c56c34b994'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
