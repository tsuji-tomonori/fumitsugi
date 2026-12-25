# 要求IDの新規索引と旧監査を統合し、他の新規監査の走査を避け、削除と失敗を原子的に反映する。

検査項目 `tests/test_storage.py::test_audit_trace_lookup`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L458 len(db.audit_index_key(event("y/" + "a" * 32 + "/" + "b" * 32, "a" * 32, trace))) == 98 → 98 == 98
L467 set(row["id"] for row in db.indexed_audit(trace)) == {"legacy", "z/doc/old", current["id"]} → {'legacy', 'y..., 'z/doc/old'} == {'legacy', 'y..., 'z/doc/old'}
L476 {row["id"] for row in legacy_reader} == {row["id"] for row in db.document_audit("doc")} → {'legacy', 'y..., 'z/doc/old'} == {'legacy', 'y..., 'z/doc/old'}
L477 len(legacy_reader) == 3 → 3 == 3
L480 any("INDEX" in row[-1] and "kind=? AND id>?" in row[-1] for row in plan) → True
L490 len(list(db.indexed_audit(trace))) == 3 → 3 == 3
L493 work < 600 → 76 < 600
L505 len(history(wiki, "organization")) == 3 → 3 == 3
L509 len(selects) <= 4 and not any("kind='doc' AND id=" in query for query in selects) → (4 <= 4 and not False)
L510 list(db.indexed_audit(str(UUID(int=3)))) == [] → [] == []
L512 db.get("audit-trace", db.audit_index_key(current)) is None → None is None
L513 {row["id"] for row in db.indexed_audit(trace)} == {"legacy", "z/doc/old"} → {'legacy', 'z/doc/old'} == {'legacy', 'z/doc/old'}
L524 read.get("audit", collision["id"]) is None → None is None
L525 read.get("audit-trace", index["id"]) == index → {'id': '00000...y/other/new1'} == {'id': '00000...y/other/new1'}
```
