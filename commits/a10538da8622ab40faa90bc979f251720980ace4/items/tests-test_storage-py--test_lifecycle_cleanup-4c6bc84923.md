# 後片付けは全対象の実行名・所有者・閲覧範囲・版一覧を事前検証し、別組織・通常文書を保持する。

検査項目 `tests/test_storage.py::test_lifecycle_cleanup`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 検証閲覧グループの構成が異なります。
L384 not removed and db.get("doc", "doc") == doc → (not [] and {'id': 'doc',... ['all'], ...} == {'id': 'doc',... ['all'], ...}
L386 removed == ["revision"] and db.get("doc", "doc") is None and db.get("rev", "revision") is None → (['revision'] == ['revision']
L387 db.get("group", "all") is None and db.get("group", "keep") and db.get("doc", "keep") → (None is None and {'id': 'keep', 'name': '通常のプロジェクト'} and {'id': 'keep', 'project': 'keep'})
期待した例外 ValueError → 検証用のグループ名が重複しています。
L442 deleted == [] and bodies == [] → ([] == []
期待した例外 ValueError → 検証閲覧グループの構成が異なります。
L442 deleted == [] and bodies == [] → ([] == []
期待した例外 ValueError → 検証プロジェクトの構成が異なります。
L442 deleted == [] and bodies == [] → ([] == []
期待した例外 ValueError → 検証プロジェクトの構成が異なります。
L442 deleted == [] and bodies == [] → ([] == []
期待した例外 ValueError → 検証文書の所有者または閲覧範囲が異なります。
L442 deleted == [] and bodies == [] → ([] == []
L420 kind == "rev" → 'rev' == 'rev'
期待した例外 ValueError → 検証版が一致しません。
L442 deleted == [] and bodies == [] → ([] == []
L420 kind == "rev" → 'rev' == 'rev'
期待した例外 ValueError → 検証版が一致しません。
L442 deleted == [] and bodies == [] → ([] == []
期待した例外 ValueError → 検証対象を別の文書が参照しています。
L448 deleted == [] and bodies == [] → ([] == []
L451 deleted == [("group", "all")] and bodies == [] → ([('group', 'all')] == [('group', 'all')]
L420 kind == "rev" → 'rev' == 'rev'
L458 bodies == [valid_revision] → ['bbbbbbbbbbb...bbbbbbbbbbbb'] == ['bbbbbbbbbbb...bbbbbbbbbbbb']
L459 deleted == [(kind, valid_revision) for kind in ("outbox", "notice", "index", "rev")] + [
        ("audit", "audit-own"),
        ("access", expected_access),
        ("doc", "doc"),
        ("group", "all"),
        ("group", "project"),
    ] → [('outbox', '...720350'), ...] == [('outbox', '...720350'), ...]
期待した例外 ValueError → 検証実行が不正です。
期待した例外 ValueError → 検証実行が不正です。
L501 endpoints == [] → [] == []
期待した例外 ValueError → 同じ検証実行・試行の独立した検証利用者を指定してください。
L504 cognito.admin_get_user.call_count == 0 → 0 == 0
期待した例外 ValueError → 同じ検証実行・試行の独立した検証利用者を指定してください。
期待した例外 ValueError → 同じ検証実行・試行の独立した検証利用者を指定してください。
L509 cognito.admin_get_user.call_count == 0 → 0 == 0
L484 kwargs["config"].read_timeout == 4 → 4 == 4
期待した例外 ValueError → 独立した検証利用者が必要です。
L513 bucket.delete_object.call_count == 0 and deleted == [] → (0 == 0 and [] == []
L484 kwargs["config"].read_timeout == 4 → 4 == 4
L484 kwargs["config"].read_timeout == 4 → 4 == 4
L489 write is True → True is True
期待した例外 ValueError → 検証版の形式が不正です。
L520 bucket.delete_object.call_count == 0 and deleted == [] → (0 == 0 and [] == []
L484 kwargs["config"].read_timeout == 4 → 4 == 4
L484 kwargs["config"].read_timeout == 4 → 4 == 4
L489 write is True → True is True
L420 kind == "rev" → 'rev' == 'rev'
L522 verification_cleanup.handler(event, None) == {"removed": True} → {'removed': True} == {'removed': True}
L524 [call.kwargs for call in bucket.delete_object.call_args_list] == [
        {"Bucket": "synthetic-bucket", "Key": prefix, "VersionId": "one"},
        {"Bucket": "synthetic-bucket", "Key": prefix, "VersionId": "two"},
    ] → [{'Bucket': '...onId': 'two'}] == [{'Bucket': '...onId': 'two'}]
L528 ("doc", "doc") in deleted and ("audit", "audit-own") in deleted → (('doc', 'doc') in [('outbox', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), ('notice', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), ('index', 'bbbbbbbbbb...bbbbbbb'), ('audit', 'audit-own'), ('access', 'cc1e178946437011a632068237594c1bce65d2f9f027e30ff4590eadb9720350'), ...] and ('audit', 'audit-own') in [('outbox', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), ('notice', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), ('index', 'bb
L529 (
        ("doc", "keep") not in deleted
        and ("group", "keep") not in deleted
        and ("audit", "audit-other") not in deleted
    ) → (('doc', 'keep') not in [('outbox', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), ('notice', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), ('index', 'bbbbbbbbbb...bbbbbbb'), ('audit', 'audit-own'), ('access', 'cc1e178946437011a632068237594c1bce65d2f9f027e30ff4590eadb9720350'), ...] and ('group', 'keep') not in [('outbox', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), ('notice', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), ('index',
```
