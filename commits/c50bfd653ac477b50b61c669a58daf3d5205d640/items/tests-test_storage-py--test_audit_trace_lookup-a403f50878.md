# 要求IDの新規索引と旧監査を統合し、他の新規監査の走査を避け、削除と失敗を原子的に反映する。

検査項目 `tests/test_storage.py::test_audit_trace_lookup`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1087 len(db.audit_index_key(event("y/" + "a" * 32 + "/" + "b" * 32, "a" * 32, trace))) == 98 → 98 == 98
期待した例外 ValueError → 監査索引のキーが不正です。
L1095 set(row["id"] for row in db.indexed_audit(trace)) == {"legacy", "z/doc/old", current["id"]} → {'legacy', 'y..., 'z/doc/old'} == {'legacy', 'y..., 'z/doc/old'}
L1104 {row["id"] for row in legacy_reader} == {row["id"] for row in db.document_audit("doc")} → {'legacy', 'y..., 'z/doc/old'} == {'legacy', 'y..., 'z/doc/old'}
L1105 len(legacy_reader) == 3 → 3 == 3
L1108 any("INDEX" in row[-1] and "kind=? AND id>?" in row[-1] for row in plan) → True
L1118 len(list(db.indexed_audit(trace))) == 3 → 3 == 3
L1121 work < 600 → 77 < 600
L1133 len(history(wiki, "organization")) == 3 → 3 == 3
L1137 len(selects) <= 4 and not any("kind='doc' AND id=" in query for query in selects) → (4 <= 4 and not False)
L1138 list(db.indexed_audit(str(UUID(int=3)))) == [] → [] == []
L1140 db.get("audit-trace", db.audit_index_key(current)) is None → None is None
L1141 {row["id"] for row in db.indexed_audit(trace)} == {"legacy", "z/doc/old"} → {'legacy', 'z/doc/old'} == {'legacy', 'z/doc/old'}
期待した例外 Conflict → 
L1152 read.get("audit", collision["id"]) is None → None is None
L1153 read.get("audit-trace", index["id"]) == index → {'id': '00000...y/other/new1'} == {'id': '00000...y/other/new1'}
L1205 len(result) == 405 and all(
        row["document"] == "doc" and row["decision"]["reason_recorded"] for row in result
    ) → (405 == 405 and True)
L1208 "合成非公開理由" not in str(result) and "他組織の非公開理由" not in str(result) → ('合成非公開理由' not in "[{'id': 'y/...ed': True}}]"
L1211 len(decision_queries) == 2 and all(" id IN (" in query for query in decision_queries) → (2 == 2 and True)
L1212 len(document_queries) == 1 and all(" id IN (" in query for query in document_queries) → (1 == 1 and True)
L1213 not any("publication/outside" in query for query in decision_queries) → not False
L1222 all(
        any("INDEX" in step[-1] and "kind=? AND id=?" in step[-1] for step in plan)
        for plan in (decision_plan, document_plan)
    ) → True
L1238 all_rows == result → [{'id': 'y/do...r', ...}, ...] == [{'id': 'y/do...r', ...}, ...]
L1239 len([q for q in queries if q.startswith("SELECT ") and "kind='decision'" in q]) == 2 → 2 == 2
L1240 len([q for q in queries if q.startswith("SELECT ") and "kind='doc'" in q]) == 1 → 1 == 1
L1241 not any("kind='doc' AND id=" in q for q in queries) → not False
```
