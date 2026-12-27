# 認可済み候補・版別メタデータ・作業と監査のページを独立した権限境界の単体で照合する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_catalog_independent_unit88`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1817 list(spaces_for("p", {row["id"]: row for row in groups})) == ["p", "dept"] → ['p', 'dept'] == ['p', 'dept']
L1818 list(spaces_for("a", {"a": {"parent": "b"}, "b": {"parent": "a"}})) == ["a", "b"] → ['a', 'b'] == ['a', 'b']
L1819 list(spaces_for("unknown", {})) == [] → [] == []
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1762 kind == "rev" → 'rev' == 'rev'
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1762 kind == "rev" → 'rev' == 'rev'
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1808 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1826 (initial["number"], initial["total"], ids(initial)) == (1, 15, [f"p{i:02}" for i in range(10)]) → (1, 15, ['p00..., 'p05', ...]) == (1, 15, ['p00..., 'p05', ...])
L1827 wiki.db.windows == ["", "p06", "q00", "q04"] → ['', 'p06', 'q00', 'q04'] == ['', 'p06', 'q00', 'q04']
L1828 wiki.summaries == [tuple(f"p{i:02}" for i in range(10))] → [('p00', 'p01..., 'p05', ...)] == [('p00', 'p01..., 'p05', ...)]
L1829 initial["permitted"] == [
        {"id": "p00", "revision": "rev-p00", "project": "p", "metadata": ["tag"]},
        {"id": "q04", "revision": "rev-q04", "project": None, "metadata": []},
    ] → [{'id': 'p00'...etadata': []}] == [{'id': 'p00'...etadata': []}]
L1833 initial["spaces"] == ["dept", "p", "q"] and initial["work"] and initial["metrics"] → (['dept', 'p', 'q'] == ['dept', 'p', 'q']
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1808 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1835 (final["number"], final["total"], ids(final)) == (2, 15, ["p10", "p11", "p12", "q00", "q04"]) → (2, 15, ['p10...'q00', 'q04']) == (2, 15, ['p10...'q00', 'q04'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1808 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1837 scoped["total"] == 13 and ids(scoped) == [f"p{i:02}" for i in range(10)] → (13 == 13 and ['p00', 'p01'...', 'p05', ...] == ['p00', 'p01'...', 'p05', ...]
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1808 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1839 (hidden["number"], hidden["total"], hidden["rows"]) == (1, 0, []) → (1, 0, []) == (1, 0, [])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1762 kind == "rev" → 'rev' == 'rev'
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1841 (summary["number"], summary["total"], summary["rows"]) == (0, 0, []) → (0, 0, []) == (0, 0, [])
L1842 [row["id"] for row in summary["permitted"]] == ["q00"] → ['q00'] == ['q00']
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept', 'p']) == ('doc', 100, ['dept', 'p'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept', 'p']) == ('doc', 100, ['dept', 'p'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept', 'p']) == ('doc', 100, ['dept', 'p'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept', 'p']) == ('doc', 100, ['dept', 'p'])
L1844 page(member, 0, "", "", [])["work"] is True and member.db.prefetches == [] → (True is True and [] == []
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1762 kind == "rev" → 'rev' == 'rev'
L1762 kind == "rev" → 'rev' == 'rev'
L1762 kind == "rev" → 'rev' == 'rev'
L1762 kind == "rev" → 'rev' == 'rev'
L1762 kind == "rev" → 'rev' == 'rev'
L1762 kind == "rev" → 'rev' == 'rev'
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1762 kind == "rev" → 'rev' == 'rev'
L1762 kind == "rev" → 'rev' == 'rev'
L1762 kind == "rev" → 'rev' == 'rev'
L1762 kind == "rev" → 'rev' == 'rev'
L1762 kind == "rev" → 'rev' == 'rev'
L1762 kind == "rev" → 'rev' == 'rev'
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1808 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1847 tagged["total"] == 11 and ids(tagged) == ["p00", *[f"p{i:02}" for i in range(3, 12)]] → (11 == 11 and ['p00', 'p03'...', 'p07', ...] == ['p00', 'p03'...', 'p07', ...]
L1848 ("access", ("access-p01",)) in tag_wiki.db.prefetches → ('access', ('access-p01',)) in [('rev', ()), ('rev', ('rev-p00', 'rev-p01', 'rev-p02', 'rev-p03', 'rev-p04', 'rev-p05', ...)), ('access', ('access-p01',)), ('rev', ()), ('rev', ('rev-p07', 'rev-p08', 'rev-p09', 'rev-p10', 'rev-p11', 'rev-p12')), ('access', ()), ...]
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1808 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1850 forbidden_tag["total"] == 0 and forbidden_tag["rows"] == [] → (0 == 0 and [] == []
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1808 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1808 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1808 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1852 workspace["pending_total"] == 2 and workspace["total"] == 4 → (2 == 2 and 4 == 4)
L1853 ids(workspace) == ["p04", "q01", "p03", "q02"] → ['p04', 'q01', 'p03', 'q02'] == ['p04', 'q01', 'p03', 'q02']
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1808 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1808 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1808 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1855 workspace_scoped["pending_total"] == 1 and ids(workspace_scoped) == ["p04", "p03"] → (1 == 1 and ['p04', 'p03'] == ['p04', 'p03']
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1808 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1857 metrics["total"] == 2 and ids(metrics) == ["p00", "q04"] → (2 == 2 and ['p00', 'q04'] == ['p00', 'q04']
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1808 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1859 managed["total"] == 14 and ids(managed) == ["p10", "p11", "p12", "q04"] → (14 == 14 and ['p10', 'p11', 'p12', 'q04'] == ['p10', 'p11', 'p12', 'q04']
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1762 kind == "rev" → 'rev' == 'rev'
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1752 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1860 page(Wiki(auditor=True), 0, "", "", ["q00"])["metrics"] is True → True is True
期待した例外 Problem → 一覧の内容が変わりました。再取得してください。
期待した例外 Problem → 一覧の内容が変わりました。再取得してください。
L1877 board.decode_summary("doc", ("one", 4, json.dumps(candidate))) == candidate → {'id': 'one',...'viewers': []} == {'id': 'one',...'viewers': []}
L1878 board.read_stamp() == {("doc", "one"): 4} → {('doc', 'one'): 4} == {('doc', 'one'): 4}
期待した例外 ValueError → 文書の一覧投影が不正です。
L1886 board.read_stamp() == {("doc", "one"): 4} → {('doc', 'one'): 4} == {('doc', 'one'): 4}
期待した例外 ValueError → 文書の一覧投影が不正です。
L1886 board.read_stamp() == {("doc", "one"): 4} → {('doc', 'one'): 4} == {('doc', 'one'): 4}
期待した例外 ValueError → 文書の一覧投影が不正です。
L1886 board.read_stamp() == {("doc", "one"): 4} → {('doc', 'one'): 4} == {('doc', 'one'): 4}
期待した例外 ValueError → 文書一覧以外の投影はできません。
期待した例外 ValueError → 文書一覧以外の投影はできません。
期待した例外 Problem → 一覧の所属設定が不正です。
期待した例外 Problem → 一覧の所属設定が不正です。
期待した例外 Problem → 一覧の所属設定が不正です。
期待した例外 ValueError → 文書一覧以外の集約はできません。
期待した例外 ValueError → 文書一覧以外のページ取得はできません。
期待した例外 ValueError → 文書一覧以外の直接参照はできません。
期待した例外 ValueError → 文書件数の照合なしにページを取得できません。
期待した例外 ValueError → 文書件数の照合なしに直接参照できません。
L1915 board.catalog_counts("doc", "a", [], []) == () → () == ()
L1916 board.catalog_keys("doc", [], "a", [], [], 10, 0) == () → () == ()
L1917 board.catalog_reference_keys("doc", [], [], []) == () → () == ()
L1919 board.same_read_stamp(receipt) → True
L1921 board.read_stamp() == {} → {} == {}
L1969 kind == "group" → 'group' == 'group'
L1973 (kind, actor, known, memberships) == ("doc", "reader", ["hidden", "p", "q", "tag"], []) → ('doc', 'read...', 'tag'], []) == ('doc', 'read...', 'tag'], [])
L1980 kind == "doc" and actor == "reader" and memberships == [] → ('doc' == 'doc'
L1989 kind == "doc" → 'doc' == 'doc'
L1993 kind == "doc" → 'doc' == 'doc'
L1993 kind == "doc" → 'doc' == 'doc'
L1993 kind == "doc" → 'doc' == 'doc'
L1985 kind == "doc" and keys == sorted(set(keys)) and "hidden" not in allowed and memberships == [] → ('doc' == 'doc'
L1989 kind == "doc" → 'doc' == 'doc'
L1993 kind == "doc" → 'doc' == 'doc'
L1993 kind == "doc" → 'doc' == 'doc'
L1993 kind == "doc" → 'doc' == 'doc'
L2022 actual["total"] == 3 and actual["rows"] == [{"id": "a"}, {"id": "b"}, {"id": "c"}] → (3 == 3 and [{'id': 'a'},..., {'id': 'c'}] == [{'id': 'a'},..., {'id': 'c'}]
L2023 actual["spaces"] == ["p"] and actual["work"] is False and actual["metrics"] is True → (['p'] == ['p']
L2024 actual["permitted"] == [
        {"id": "a", "revision": "r-a", "project": "p", "metadata": ["tag"]},
        {"id": "c", "revision": "r-c", "project": None, "metadata": ["tag"]},
    ] → [{'id': 'a', ...ta': ['tag']}] == [{'id': 'a', ...ta': ['tag']}]
L2028 db.requests == [(["p", "q"], ["p", "q"], 3, 0, False)] → [(['p', 'q'],... 3, 0, False)] == [(['p', 'q'],... 3, 0, False)]
L1969 kind == "group" → 'group' == 'group'
L1973 (kind, actor, known, memberships) == ("doc", "reader", ["hidden", "p", "q", "tag"], []) → ('doc', 'read...', 'tag'], []) == ('doc', 'read...', 'tag'], [])
L1980 kind == "doc" and actor == "reader" and memberships == [] → ('doc' == 'doc'
L1989 kind == "doc" → 'doc' == 'doc'
L1993 kind == "doc" → 'doc' == 'doc'
L2032 catalog.page(Wiki(db), 1, "", "", [], view="metrics")["rows"] == [{"id": "a"}] → [{'id': 'a'}] == [{'id': 'a'}]
L2033 db.requests == [(["p", "q"], [], 1, 0, False)] → [(['p', 'q'],... 1, 0, False)] == [(['p', 'q'],... 1, 0, False)]
L1969 kind == "group" → 'group' == 'group'
L1973 (kind, actor, known, memberships) == ("doc", "reader", ["hidden", "p", "q", "tag"], []) → ('doc', 'read...', 'tag'], []) == ('doc', 'read...', 'tag'], [])
L2034 catalog.page(Wiki(DB()), 1, "", "unknown", [])["rows"] == [] → [] == []
L1969 kind == "group" → 'group' == 'group'
L1973 (kind, actor, known, memberships) == ("doc", "reader", ["hidden", "p", "q", "tag"], []) → ('doc', 'read...', 'tag'], []) == ('doc', 'read...', 'tag'], [])
L2035 catalog.page(Wiki(DB()), 0, "", "", [])["number"] == 0 → 0 == 0
L1969 kind == "group" → 'group' == 'group'
L1973 (kind, actor, known, memberships) == ("doc", "reader", ["hidden", "p", "q", "tag"], []) → ('doc', 'read...', 'tag'], []) == ('doc', 'read...', 'tag'], [])
L2044 catalog.aggregate_page(Wiki(db), 1, "", [], "public") is None → None is None
L2045 db.discarded and not db.requests → (True and not [])
L1969 kind == "group" → 'group' == 'group'
L1973 (kind, actor, known, memberships) == ("doc", "reader", ["hidden", "p", "q", "tag"], []) → ('doc', 'read...', 'tag'], []) == ('doc', 'read...', 'tag'], [])
L2044 catalog.aggregate_page(Wiki(db), 1, "", [], "public") is None → None is None
L2045 db.discarded and not db.requests → (True and not [])
L1969 kind == "group" → 'group' == 'group'
L1973 (kind, actor, known, memberships) == ("doc", "reader", ["hidden", "p", "q", "tag"], []) → ('doc', 'read...', 'tag'], []) == ('doc', 'read...', 'tag'], [])
L2044 catalog.aggregate_page(Wiki(db), 1, "", [], "public") is None → None is None
L2045 db.discarded and not db.requests → (True and not [])
L1969 kind == "group" → 'group' == 'group'
L1973 (kind, actor, known, memberships) == ("doc", "reader", ["hidden", "p", "q", "tag"], []) → ('doc', 'read...', 'tag'], []) == ('doc', 'read...', 'tag'], [])
L1980 kind == "doc" and actor == "reader" and memberships == [] → ('doc' == 'doc'
期待した例外 Problem → 一覧の内容が変わりました。再取得してください。
L1969 kind == "group" → 'group' == 'group'
L1973 (kind, actor, known, memberships) == ("doc", "reader", ["hidden", "p", "q", "tag"], []) → ('doc', 'read...', 'tag'], []) == ('doc', 'read...', 'tag'], [])
L1980 kind == "doc" and actor == "reader" and memberships == [] → ('doc' == 'doc'
L1989 kind == "doc" → 'doc' == 'doc'
L1993 kind == "doc" → 'doc' == 'doc'
L1993 kind == "doc" → 'doc' == 'doc'
L1993 kind == "doc" → 'doc' == 'doc'
期待した例外 Problem → 一覧の内容が変わりました。再取得してください。
L1969 kind == "group" → 'group' == 'group'
L1973 (kind, actor, known, memberships) == ("doc", "reader", ["hidden", "p", "q", "tag"], []) → ('doc', 'read...', 'tag'], []) == ('doc', 'read...', 'tag'], [])
L1980 kind == "doc" and actor == "reader" and memberships == [] → ('doc' == 'doc'
L1989 kind == "doc" → 'doc' == 'doc'
L1993 kind == "doc" → 'doc' == 'doc'
L1993 kind == "doc" → 'doc' == 'doc'
L1993 kind == "doc" → 'doc' == 'doc'
期待した例外 Problem → 一覧の内容が変わりました。再取得してください。
L1969 kind == "group" → 'group' == 'group'
L1973 (kind, actor, known, memberships) == ("doc", "reader", ["hidden", "p", "q", "tag"], []) → ('doc', 'read...', 'tag'], []) == ('doc', 'read...', 'tag'], [])
L1980 kind == "doc" and actor == "reader" and memberships == [] → ('doc' == 'doc'
L1989 kind == "doc" → 'doc' == 'doc'
L1993 kind == "doc" → 'doc' == 'doc'
期待した例外 Problem → 一覧の内容が変わりました。再取得してください。
L1969 kind == "group" → 'group' == 'group'
L1973 (kind, actor, known, memberships) == ("doc", "reader", ["hidden", "p", "q", "tag"], []) → ('doc', 'read...', 'tag'], []) == ('doc', 'read...', 'tag'], [])
L1980 kind == "doc" and actor == "reader" and memberships == [] → ('doc' == 'doc'
L1989 kind == "doc" → 'doc' == 'doc'
L1993 kind == "doc" → 'doc' == 'doc'
L1993 kind == "doc" → 'doc' == 'doc'
L2060 result["number"] == 2 and result["total"] == 12 → (2 == 2 and 12 == 12)
L2061 result["rows"] == [{"id": "p08"}, {"id": "p09"}] → [{'id': 'p08'}, {'id': 'p09'}] == [{'id': 'p08'}, {'id': 'p09'}]
L2062 db.requests == [(["p"], ["p"], 2, 0, True)] → [(['p'], ['p'], 2, 0, True)] == [(['p'], ['p'], 2, 0, True)]
```
