# 転送の中断・転送後の不一致・復元点自身への上書きを拒否し、同じ復元点から実DBと原本を再復元できる。

検査項目 `tests/test_recovery.py::test_recovery_copy_retry`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L28 set(manifest) == {"db", "objects/r1"} and all(len(value) == 64 for value in manifest.values()) → ({'db', 'objects/r1'} == {'db', 'objects/r1'}
期待した例外 OSError → 転送途中
L40 not destination.exists() → not False
L41 recovery.inventory(source) == manifest → {'db': '3164a...5ffc357a4631'} == {'db': '3164a...5ffc357a4631'}
期待した例外 ValueError → 復元後のDBまたは本文のハッシュが一致しません。
L53 not destination.exists() and recovery.inventory(source) == manifest → (not False and {'db': '3164a...5ffc357a4631'} == {'db': '3164a...5ffc357a4631'}
期待した例外 ValueError → 復元点の内部には復元できません。
L56 recovery.inventory(source) == manifest → {'db': '3164a...5ffc357a4631'} == {'db': '3164a...5ffc357a4631'}
期待した例外 ValueError → 復元先が既にあります。
L61 occupied.is_dir() and not list(occupied.iterdir()) → (True and not [])
期待した例外 ValueError → 隔離復元点の実体を確認できません。
L68 not destination.exists() and external.read_bytes() == b"must not be touched" → (not False and b'must not be touched' == b'must not be touched'
L74 recovery.inventory(destination) == recovery.inventory(again) == manifest → {'db': '3164a...5ffc357a4631'} == {'db': '3164a...5ffc357a4631'}
L79 db.get("access", grant["id"]) == grant and Objects().read("r1") == payload → ({'id': 'grant...atus': '取消済み'} == {'id': 'grant...atus': '取消済み'}
L81 recovery.inventory(source) == recovery.inventory(again) == manifest → {'db': '3164a...5ffc357a4631'} == {'db': '3164a...5ffc357a4631'}
L86 db.get("access", grant["id"]) == grant and Objects().read("r1") == payload → ({'id': 'grant...atus': '取消済み'} == {'id': 'grant...atus': '取消済み'}
```
