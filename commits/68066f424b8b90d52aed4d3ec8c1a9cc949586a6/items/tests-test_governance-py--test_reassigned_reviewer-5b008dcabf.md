# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '70c0b0571d66992972e80e3dd2837bbeffe7b4186567eb029e554f37f1d0c63d', 'document': '09e8b622e2ac4726beb7999436baa87e', 'author': 'reader', 'steps': ['ac7d831aa9e640d7b1fe20fe64eaf691'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
