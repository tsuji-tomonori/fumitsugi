# 同一SHAの比較結果と失敗根拠を保存し、未比較の棚卸しを差分合格と混同しない。

検査項目 `tests/architecture/test_reachability.py::test_reachability_same_source_report`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L135 command in {"show", "ls-tree"} → 'ls-tree' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'ls-tree' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L145 (report["source"], report["base"], report["comparison"]) == ("new-sha", "old-sha", "PR差分") → ('new-sha', 'old-sha', 'PR差分') == ('new-sha', 'old-sha', 'PR差分')
L146 report["checks"]["未到達資材"]["new"] == ["packages/frontend/public/new.png"] → ['packages/fr...blic/new.png'] == ['packages/fr...blic/new.png']
L147 report["checks"]["未解決登録"]["new"] == ["packages.backend.src.worker.missing"] → ['packages.ba...rker.missing'] == ['packages.ba...rker.missing']
L148 "panel.show" in report["checks"]["孤立定義"]["new"] → 'panel.show' in ['packages.backend.src.worker.handler', 'panel.show']
L135 command in {"show", "ls-tree"} → 'ls-tree' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L151 report["base"] is None and report["checks"]["孤立定義"]["new"] is None → (None is None and None is None)
L154 all(row["new"] == [] for row in clean["checks"].values()) → True
L135 command in {"show", "ls-tree"} → 'ls-tree' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'ls-tree' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'ls-tree' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'ls-tree' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L159 verify_saved(path, git, "old-sha", producer, 1) == original → {'attempt': 1...: 'PR差分', ...} == {'attempt': 1...: 'PR差分', ...}
L135 command in {"show", "ls-tree"} → 'ls-tree' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'ls-tree' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'ls-tree' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'ls-tree' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'ls-tree' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'ls-tree' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'ls-tree' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'ls-tree' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'ls-tree' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'ls-tree' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'ls-tree' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'ls-tree' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
L135 command in {"show", "ls-tree"} → 'show' in {'ls-tree', 'show'}
```
