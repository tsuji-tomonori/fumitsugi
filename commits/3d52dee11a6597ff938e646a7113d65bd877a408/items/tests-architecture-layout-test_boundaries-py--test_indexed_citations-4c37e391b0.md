# 検索候補を返す前に版と節の内容を照合し、再読込後の失効や索引の別版混入を除く。

検査項目 `tests/architecture/layout/test_boundaries.py::test_indexed_citations`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L138 list(citations.verified_index_hits(w, mixed)) == [hit] → [{'document':...開された本文', ...}] == [{'document':...開された本文', ...}]
L139 calls == [(w.objects, rev)] → [(<object obj...ent': 'doc'})] == [(<object obj...ent': 'doc'})]
L140 citations.current_hits(w, mixed) == [hit] → [{'document':...開された本文', ...}] == [{'document':...開された本文', ...}]
L141 citations.current_hits(w, [hit | {"revision": "old"}]) == [] → [] == []
L142 citations.current_hits(w, [hit | {"_native_stamp": ("x", "old")}]) == [] → [] == []
L144 citations.current_hits(w, [hit]) == [] → [] == []
L147 citations.current_hits(w, [hit]) == [] → [] == []
L149 citations.current_hits(w, [hit]) == [] → [] == []
L152 citations.current_hits(w, [hit]) == [] → [] == []
L153 len(calls) == 4 → 4 == 4
```
