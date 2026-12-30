# 検索候補を返す前に版と節の内容を照合し、再読込後の失効や索引の別版混入を除く。

検査項目 `tests/architecture/layout/test_boundaries.py::test_indexed_citations`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L150 list(citations.verified_index_hits(w, mixed)) == [hit] → [{'document':...開された本文', ...}] == [{'document':...開された本文', ...}]
L151 calls == [(w.objects, rev)] → [(<object obj...ent': 'doc'})] == [(<object obj...ent': 'doc'})]
L152 citations.current_hits(w, mixed) == [hit] → [{'document':...開された本文', ...}] == [{'document':...開された本文', ...}]
L153 citations.current_hits(w, [hit | {"revision": "old"}]) == [] → [] == []
L154 citations.current_hits(w, [hit | {"_native_stamp": ("x", "old")}]) == [] → [] == []
L156 citations.current_hits(w, [hit]) == [] → [] == []
L159 citations.current_hits(w, [hit]) == [] → [] == []
L161 citations.current_hits(w, [hit]) == [] → [] == []
L164 citations.current_hits(w, [hit]) == [] → [] == []
L165 len(calls) == 4 → 4 == 4
```
