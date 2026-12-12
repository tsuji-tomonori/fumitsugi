# 閲覧可能な一覧の文書だけをスペースで絞り込み、同名の所属や非表示の上位組織と混同しない。

検査項目 `tests/architecture/test_portal.py::test_space_navigation_preserves_visible_scope`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L221 space_index(groups, documents) == {
        "department": ("公開部署", {"a"}),
        "first": ("同名", {"a"}),
        "second": ("同名", {"b"}),
    } → {'department'...('同名', {'b'})} == {'department'...('同名', {'b'})}
L227 decode(address("文書", **params)) == ("文書", "", params) → ('文書', '', {'...shelf': '最近'}) == ('文書', '', {'...shelf': '最近'})
```
