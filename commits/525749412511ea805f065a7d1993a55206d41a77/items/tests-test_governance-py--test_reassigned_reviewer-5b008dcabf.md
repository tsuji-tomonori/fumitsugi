# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L198 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': 'fcdf03231401306ebdeddce6d9370ff1456c3151abb0395a8e62b55d08de377a', 'document': 'c600aa48101b4f3a8eae617d64794c12', 'author': 'reader', 'time': '2026-12-16T18:15:21.122672+00:00', ...}] and True)
L202 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
