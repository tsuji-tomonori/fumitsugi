# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '05835c37164a9f8afaad12babb58c4bffb4ee319be07cd64267e93b2299ad974', 'document': 'f2e7c5559fe749f0b0fbed20c7a7156f', 'author': 'reader', 'steps': ['3c282c6475124c9296c5b2706e198616'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
