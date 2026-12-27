# 後片付けは実行名・所有者・閲覧範囲を検証し、別グループと通常の文書を保持する。

検査項目 `tests/test_storage.py::test_lifecycle_cleanup`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 検証閲覧グループの構成が異なります。
L379 not removed and db.get("doc", "doc") == doc → (not [] and {'id': 'doc',... ['all'], ...} == {'id': 'doc',... ['all'], ...}
L381 removed == ["revision"] and db.get("doc", "doc") is None and db.get("rev", "revision") is None → (['revision'] == ['revision']
L382 db.get("group", "all") is None and db.get("group", "keep") and db.get("doc", "keep") → (None is None and {'id': 'keep', 'name': '通常のプロジェクト'} and {'id': 'keep', 'project': 'keep'})
期待した例外 ValueError → 検証用のグループ名が重複しています。
L434 deleted == [] and bodies == [] → ([] == []
期待した例外 ValueError → 検証閲覧グループの構成が異なります。
L434 deleted == [] and bodies == [] → ([] == []
期待した例外 ValueError → 検証プロジェクトの構成が異なります。
L434 deleted == [] and bodies == [] → ([] == []
期待した例外 ValueError → 検証プロジェクトの構成が異なります。
L434 deleted == [] and bodies == [] → ([] == []
期待した例外 ValueError → 検証文書の所有者または閲覧範囲が異なります。
L434 deleted == [] and bodies == [] → ([] == []
L412 kind == "rev" → 'rev' == 'rev'
期待した例外 ValueError → 検証版が一致しません。
L434 deleted == [] and bodies == [] → ([] == []
L412 kind == "rev" → 'rev' == 'rev'
期待した例外 ValueError → 検証版が一致しません。
L434 deleted == [] and bodies == [] → ([] == []
L438 deleted == [("group", "all")] and bodies == [] → ([('group', 'all')] == [('group', 'all')]
L412 kind == "rev" → 'rev' == 'rev'
L445 bodies == [valid_revision] → ['bbbbbbbbbbb...bbbbbbbbbbbb'] == ['bbbbbbbbbbb...bbbbbbbbbbbb']
L446 deleted == [(kind, valid_revision) for kind in ("outbox", "notice", "index", "rev")] + [
        ("audit", "audit-own"),
        ("access", expected_access),
        ("doc", "doc"),
        ("group", "all"),
        ("group", "project"),
    ] → [('outbox', '...720350'), ...] == [('outbox', '...720350'), ...]
期待した例外 ValueError → 検証実行が不正です。
期待した例外 ValueError → 検証実行が不正です。
L488 endpoints == [] → [] == []
L471 kwargs["config"].read_timeout == 4 → 4 == 4
期待した例外 ValueError → 検証利用者を指定してください。
L491 cognito.admin_get_user.call_count == 0 → 0 == 0
L471 kwargs["config"].read_timeout == 4 → 4 == 4
期待した例外 ValueError → 独立した検証利用者が必要です。
L495 bucket.delete_object.call_count == 0 and deleted == [] → (0 == 0 and [] == []
L471 kwargs["config"].read_timeout == 4 → 4 == 4
L471 kwargs["config"].read_timeout == 4 → 4 == 4
L476 write is True → True is True
L412 kind == "rev" → 'rev' == 'rev'
期待した例外 ValueError → 検証版の形式が不正です。
L502 bucket.delete_object.call_count == 0 and deleted == [] → (0 == 0 and [] == []
L471 kwargs["config"].read_timeout == 4 → 4 == 4
L471 kwargs["config"].read_timeout == 4 → 4 == 4
L476 write is True → True is True
L412 kind == "rev" → 'rev' == 'rev'
L504 verification_cleanup.handler(event, None) == {"removed": True} → {'removed': True} == {'removed': True}
L506 [call.kwargs for call in bucket.delete_object.call_args_list] == [
        {"Bucket": "synthetic-bucket", "Key": prefix, "VersionId": "one"},
        {"Bucket": "synthetic-bucket", "Key": prefix, "VersionId": "two"},
    ] → [{'Bucket': '...onId': 'two'}] == [{'Bucket': '...onId': 'two'}]
L510 ("doc", "doc") in deleted and ("audit", "audit-own") in deleted → (('doc', 'doc') in [('outbox', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), ('notice', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), ('index', 'bbbbbbbbbb...bbbbbbb'), ('audit', 'audit-own'), ('access', 'cc1e178946437011a632068237594c1bce65d2f9f027e30ff4590eadb9720350'), ...] and ('audit', 'audit-own') in [('outbox', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), ('notice', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), ('index', 'bb
L511 (
        ("doc", "keep") not in deleted
        and ("group", "keep") not in deleted
        and ("audit", "audit-other") not in deleted
    ) → (('doc', 'keep') not in [('outbox', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), ('notice', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), ('index', 'bbbbbbbbbb...bbbbbbb'), ('audit', 'audit-own'), ('access', 'cc1e178946437011a632068237594c1bce65d2f9f027e30ff4590eadb9720350'), ...] and ('group', 'keep') not in [('outbox', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), ('notice', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), ('index',
```
