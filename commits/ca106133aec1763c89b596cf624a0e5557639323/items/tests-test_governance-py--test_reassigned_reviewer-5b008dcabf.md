# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L166 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '16e1288d581e8332905cccaf1121d9cab1d64436d5a518cf16d544f84520d742', 'document': 'd61d309d008c4398a5d8fa95623de6ff', 'author': 'reader', 'time': '2026-12-14T17:30:41.227997+00:00', ...}] and True)
L170 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
