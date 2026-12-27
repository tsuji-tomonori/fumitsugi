# 認可済み候補・版別メタデータ・作業と監査のページを独立した権限境界の単体で照合する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_catalog_independent_unit88`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1767 list(spaces_for("p", {row["id"]: row for row in groups})) == ["p", "dept"] → ['p', 'dept'] == ['p', 'dept']
L1768 list(spaces_for("a", {"a": {"parent": "b"}, "b": {"parent": "a"}})) == ["a", "b"] → ['a', 'b'] == ['a', 'b']
L1769 list(spaces_for("unknown", {})) == [] → [] == []
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1753 kind == "rev" → 'rev' == 'rev'
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1753 kind == "rev" → 'rev' == 'rev'
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1758 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1776 (initial["number"], initial["total"], ids(initial)) == (1, 15, [f"p{i:02}" for i in range(10)]) → (1, 15, ['p00..., 'p05', ...]) == (1, 15, ['p00..., 'p05', ...])
L1777 wiki.db.windows == ["", "p06", "q00", "q04"] → ['', 'p06', 'q00', 'q04'] == ['', 'p06', 'q00', 'q04']
L1778 wiki.summaries == [tuple(f"p{i:02}" for i in range(10))] → [('p00', 'p01..., 'p05', ...)] == [('p00', 'p01..., 'p05', ...)]
L1779 initial["permitted"] == [
        {"id": "p00", "revision": "rev-p00", "project": "p", "metadata": ["tag"]},
        {"id": "q04", "revision": "rev-q04", "project": None, "metadata": []},
    ] → [{'id': 'p00'...etadata': []}] == [{'id': 'p00'...etadata': []}]
L1783 initial["spaces"] == ["dept", "p", "q"] and initial["work"] and initial["metrics"] → (['dept', 'p', 'q'] == ['dept', 'p', 'q']
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1758 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1785 (final["number"], final["total"], ids(final)) == (2, 15, ["p10", "p11", "p12", "q00", "q04"]) → (2, 15, ['p10...'q00', 'q04']) == (2, 15, ['p10...'q00', 'q04'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1758 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1787 scoped["total"] == 13 and ids(scoped) == [f"p{i:02}" for i in range(10)] → (13 == 13 and ['p00', 'p01'...', 'p05', ...] == ['p00', 'p01'...', 'p05', ...]
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1758 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1789 (hidden["number"], hidden["total"], hidden["rows"]) == (1, 0, []) → (1, 0, []) == (1, 0, [])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1753 kind == "rev" → 'rev' == 'rev'
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1791 (summary["number"], summary["total"], summary["rows"]) == (0, 0, []) → (0, 0, []) == (0, 0, [])
L1792 [row["id"] for row in summary["permitted"]] == ["q00"] → ['q00'] == ['q00']
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept', 'p']) == ('doc', 100, ['dept', 'p'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept', 'p']) == ('doc', 100, ['dept', 'p'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept', 'p']) == ('doc', 100, ['dept', 'p'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept', 'p']) == ('doc', 100, ['dept', 'p'])
L1794 page(member, 0, "", "", [])["work"] is True and member.db.prefetches == [] → (True is True and [] == []
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1753 kind == "rev" → 'rev' == 'rev'
L1753 kind == "rev" → 'rev' == 'rev'
L1753 kind == "rev" → 'rev' == 'rev'
L1753 kind == "rev" → 'rev' == 'rev'
L1753 kind == "rev" → 'rev' == 'rev'
L1753 kind == "rev" → 'rev' == 'rev'
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1753 kind == "rev" → 'rev' == 'rev'
L1753 kind == "rev" → 'rev' == 'rev'
L1753 kind == "rev" → 'rev' == 'rev'
L1753 kind == "rev" → 'rev' == 'rev'
L1753 kind == "rev" → 'rev' == 'rev'
L1753 kind == "rev" → 'rev' == 'rev'
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1758 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1797 tagged["total"] == 11 and ids(tagged) == ["p00", *[f"p{i:02}" for i in range(3, 12)]] → (11 == 11 and ['p00', 'p03'...', 'p07', ...] == ['p00', 'p03'...', 'p07', ...]
L1798 ("access", ("access-p01",)) in tag_wiki.db.prefetches → ('access', ('access-p01',)) in [('rev', ()), ('rev', ('rev-p00', 'rev-p01', 'rev-p02', 'rev-p03', 'rev-p04', 'rev-p05', ...)), ('access', ('access-p01',)), ('rev', ()), ('rev', ('rev-p07', 'rev-p08', 'rev-p09', 'rev-p10', 'rev-p11', 'rev-p12')), ('access', ()), ...]
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1758 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1800 forbidden_tag["total"] == 0 and forbidden_tag["rows"] == [] → (0 == 0 and [] == []
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1758 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1758 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1758 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1802 workspace["pending_total"] == 2 and workspace["total"] == 4 → (2 == 2 and 4 == 4)
L1803 ids(workspace) == ["p04", "q01", "p03", "q02"] → ['p04', 'q01', 'p03', 'q02'] == ['p04', 'q01', 'p03', 'q02']
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1758 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1758 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1758 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1805 workspace_scoped["pending_total"] == 1 and ids(workspace_scoped) == ["p04", "p03"] → (1 == 1 and ['p04', 'p03'] == ['p04', 'p03']
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1758 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1807 metrics["total"] == 2 and ids(metrics) == ["p00", "q04"] → (2 == 2 and ['p00', 'q04'] == ['p00', 'q04']
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1758 set(labels) == {"dept", "p", "q", "tag"} → {'dept', 'p', 'q', 'tag'} == {'dept', 'p', 'q', 'tag'}
L1809 managed["total"] == 14 and ids(managed) == ["p10", "p11", "p12", "q04"] → (14 == 14 and ['p10', 'p11', 'p12', 'q04'] == ['p10', 'p11', 'p12', 'q04']
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1753 kind == "rev" → 'rev' == 'rev'
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1709 (kind, limit, memberships) == ("doc", 100, self.memberships) → ('doc', 100, ['dept']) == ('doc', 100, ['dept'])
L1810 page(Wiki(auditor=True), 0, "", "", ["q00"])["metrics"] is True → True is True
```
