# 片付け対象全件の不整合・版一覧異常・DB操作失敗は外部削除0、部分削除とcommit失敗は未完として残し、同一主体の再実行で残分だけを消す。

検査項目 `tests/test_storage.py::test_cleanup_preflight_and_restart`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
期待した例外 ValueError → 検証文書の所有者または閲覧範囲が異なります。
L673 snapshot() == before and objects == initial_objects and not deletes and not listings → ([('access', '...udit"}'), ...] == [('access', '...udit"}'), ...]
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
期待した例外 ValueError → 検証版が一致しません。
L673 snapshot() == before and objects == initial_objects and not deletes and not listings → ([('access', '...udit"}'), ...] == [('access', '...udit"}'), ...]
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
期待した例外 ValueError → 検証版が一致しません。
L673 snapshot() == before and objects == initial_objects and not deletes and not listings → ([('access', '...udit"}'), ...] == [('access', '...udit"}'), ...]
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
期待した例外 ValueError → 検証版の形式が不正です。
L673 snapshot() == before and objects == initial_objects and not deletes and not listings → ([('access', '...udit"}'), ...] == [('access', '...udit"}'), ...]
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
期待した例外 ValueError → 検証対象を別の文書が参照しています。
L673 snapshot() == before and objects == initial_objects and not deletes and not listings → ([('access', '...udit"}'), ...] == [('access', '...udit"}'), ...]
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
期待した例外 ValueError → 検証対象を別の文書が参照しています。
L673 snapshot() == before and objects == initial_objects and not deletes and not listings → ([('access', '...udit"}'), ...] == [('access', '...udit"}'), ...]
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
期待した例外 ValueError → 検証グループを別の組織が参照しています。
L673 snapshot() == before and objects == initial_objects and not deletes and not listings → ([('access', '...udit"}'), ...] == [('access', '...udit"}'), ...]
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
期待した例外 ValueError → 検証原本の版一覧が不正です。
L682 snapshot() == initial and objects == initial_objects and not deletes → ([('access', '...udit"}'), ...] == [('access', '...udit"}'), ...]
L683 listings == ["revisions/" + revision for revision in revisions] → ['revisions/a...bbbbbbbbbbbb'] == ['revisions/a...bbbbbbbbbbbb']
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
期待した例外 RuntimeError → synthetic DB operation failure
L698 snapshot() == initial and objects == initial_objects and not deletes → ([('access', '...udit"}'), ...] == [('access', '...udit"}'), ...]
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L644 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L648 (Key, VersionId) in objects → ('revisions/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'one') in {('revisions/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'one'): b'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/one', ('revisions/aaaaaaaaa...bbbbbbbbbbbb/one', ('revisions/bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'two'): b'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb/two', ...}
L644 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
期待した例外 RuntimeError → synthetic object deletion failure
L704 snapshot() == initial → [('access', '...udit"}'), ...] == [('access', '...udit"}'), ...]
L705 deletes == [("revisions/" + revisions[0], "one")] → [('revisions/...aaaa', 'one')] == [('revisions/...aaaa', 'one')]
L706 objects == {key: value for key, value in initial_objects.items() if key not in deletes} → {('revisions/...eighbor', ...} == {('revisions/...eighbor', ...}
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L644 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L648 (Key, VersionId) in objects → ('revisions/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'two') in {('revisions/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'two'): b'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/two', ('revisions/bbbbbbbbb...bbbbbbbbbbbbbbbbbbb/two', ('revisions/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa-neighbor', 'normal-original'): b'neighbor', ...}
L644 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L648 (Key, VersionId) in objects → ('revisions/bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'one') in {('revisions/bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'one'): b'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb/one', ('revisions/bbbbbbbbb...ighbor', 'normal-original'): b'neighbor', ('revisions/cccccccccccccccccccccccccccccccc', 'normal-original'): b'normal'}
L644 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L648 (Key, VersionId) in objects → ('revisions/bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'two') in {('revisions/bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'two'): b'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb/two', ('revisions/aaaaaaaaa...ighbor', 'normal-original'): b'neighbor', ('revisions/cccccccccccccccccccccccccccccccc', 'normal-original'): b'normal'}
L708 cleanup.handler(event, None) == {"removed": True} → {'removed': True} == {'removed': True}
L709 len(deletes) == 4 and len(set(deletes)) == 4 → (4 == 4 and 4 == 4)
L710 objects == {neighbor: b"neighbor", keep: b"normal"} → {('revisions/...'): b'normal'} == {('revisions/...'): b'normal'}
L712 not db.get("doc", "doc-0") and not db.get("doc", "doc-1") → (not None and not None)
L713 db.get("doc", "keep") and db.get("rev", unrelated) and db.get("group", "keep") → ({'id': 'keep', 'project': 'keep', 'published': 'cccccccccccccccccccccccccccccccc'} and {'id': 'cccccccccccccccccccccccccccccccc', 'document': 'keep', 'author': 'ordinary', 'title': '通常'} and {'id': 'keep', 'name': '通常'})
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L644 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L648 (Key, VersionId) in objects → ('revisions/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'one') in {('revisions/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa-neighbor', 'normal-original'): b'neighbor', ('revisions/cccccccccccccccc...aaaaaaaaaaaa/one', ('revisions/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'two'): b'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/two', ...}
L644 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L648 (Key, VersionId) in objects → ('revisions/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'two') in {('revisions/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa-neighbor', 'normal-original'): b'neighbor', ('revisions/cccccccccccccccc...aaaaaaaaaaaa/two', ('revisions/bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'one'): b'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb/one', ...}
L644 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L648 (Key, VersionId) in objects → ('revisions/bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'one') in {('revisions/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa-neighbor', 'normal-original'): b'neighbor', ('revisions/cccccccccccccccc...bbbbbbbbbbbbbbbbb/one', ('revisions/bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'two'): b'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb/two'}
L644 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L648 (Key, VersionId) in objects → ('revisions/bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'two') in {('revisions/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa-neighbor', 'normal-original'): b'neighbor', ('revisions/cccccccccccccccc...-original'): b'normal', ('revisions/bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'two'): b'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb/two'}
期待した例外 RuntimeError → synthetic pre-commit failure
L731 snapshot() == before_commit and len(deletes) == 4 → ([('access', '...udit"}'), ...] == [('access', '...udit"}'), ...]
L732 objects == {neighbor: b"neighbor", keep: b"normal"} → {('revisions/...'): b'normal'} == {('revisions/...'): b'normal'}
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L735 cleanup.handler(event, None) == {"removed": True} → {'removed': True} == {'removed': True}
L736 len(deletes) == 4 and objects == {neighbor: b"neighbor", keep: b"normal"} → (4 == 4 and {('revisions/...'): b'normal'} == {('revisions/...'): b'normal'}
L738 db.get("doc", "keep") and db.get("group", "keep") and db.get("rev", unrelated) → ({'id': 'keep', 'project': 'keep', 'published': 'cccccccccccccccccccccccccccccccc'} and {'id': 'keep', 'name': '通常'} and {'id': 'cccccccccccccccccccccccccccccccc', 'document': 'keep', 'author': 'ordinary', 'title': '通常'})
L739 not db.get("doc", "doc-0") and not db.get("doc", "doc-1") → (not None and not None)
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
期待した例外 ValueError → 検証対象を別の文書が参照しています。
L751 snapshot() == orphan_with_reference and len(deletes) == 4 → ([('doc', 'kee...itle":"通常"}')] == [('doc', 'kee...itle":"通常"}')]
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L755 cleanup.handler(event, None) == {"removed": True} → {'removed': True} == {'removed': True}
L756 len(deletes) == 4 and objects == {neighbor: b"neighbor", keep: b"normal"} → (4 == 4 and {('revisions/...'): b'normal'} == {('revisions/...'): b'normal'}
L758 not db.get("group", "audience") and db.get("doc", "keep") == external → (not None and {'id': 'keep'...cccccccccccc'} == {'id': 'keep'...cccccccccccc'}
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
期待した例外 ValueError → 検証監査の主体・版・参照が異なります。
L803 not deletes → not []
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
期待した例外 ValueError → 検証版が一致しません。
L803 not deletes → not []
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
期待した例外 ValueError → 検証文書の表計算の改訂が一致しません。
L803 not deletes → not []
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
期待した例外 ValueError → 検証文書の比較元が公開済みの旧版ではありません。
L803 not deletes → not []
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
期待した例外 ValueError → 検証文書の二版の公開と閲覧取消を確認できません。
L803 not deletes → not []
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
期待した例外 ValueError → 検証原本が見つかりません。
L813 not deletes → not []
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
期待した例外 ValueError → 検証原本の削除を確認できません。
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L644 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L648 (Key, VersionId) in objects → ('revisions/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'one') in {('revisions/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa-neighbor', 'normal-original'): b'neighbor', ('revisions/cccccccccccccccc...aaaaaaaaaaaa/one', ('revisions/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'two'): b'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/two', ...}
L644 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L648 (Key, VersionId) in objects → ('revisions/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'two') in {('revisions/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa-neighbor', 'normal-original'): b'neighbor', ('revisions/cccccccccccccccc...aaaaaaaaaaaa/two', ('revisions/bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'one'): b'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb/one', ...}
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L644 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L648 (Key, VersionId) in objects → ('revisions/bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'one') in {('revisions/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa-neighbor', 'normal-original'): b'neighbor', ('revisions/cccccccccccccccc...bbbbbbbbbbbbbbbbb/one', ('revisions/bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'two'): b'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb/two'}
L644 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L648 (Key, VersionId) in objects → ('revisions/bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'two') in {('revisions/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa-neighbor', 'normal-original'): b'neighbor', ('revisions/cccccccccccccccc...-original'): b'normal', ('revisions/bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'two'): b'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb/two'}
L627 name == "list_object_versions" → 'list_object_versions' == 'list_object_versions'
L631 Bucket == "synthetic-bucket-416" → 'synthetic-bucket-416' == 'synthetic-bucket-416'
L820 cleanup.handler(native, None) == {"removed": True, "native_revisions": token} → {'removed': T...f49447ec540b'} == {'removed': T...f49447ec540b'}
L821 len(deletes) == 4 and objects == {neighbor: b"neighbor", keep: b"normal"} → (4 == 4 and {('revisions/...'): b'normal'} == {('revisions/...'): b'normal'}
L823 not db.get("doc", key) and not db.get("access", access) → (not None and not None)
L824 not list(db.document_audit(key)) and not db.rows("audit-trace") → (not [] and not [])
L825 all(
            not db.get(kind, revision) for revision in revisions for kind in ("rev", "notice", "index", "outbox")
        ) → True
L828 db.get("doc", "keep") == external → {'id': 'keep'...cccccccccccc'} == {'id': 'keep'...cccccccccccc'}
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
L619 kwargs["UserPoolId"] == "synthetic-pool-416" → 'synthetic-pool-416' == 'synthetic-pool-416'
期待した例外 ValueError → 表計算の検証文書が一意ではありません。
```
