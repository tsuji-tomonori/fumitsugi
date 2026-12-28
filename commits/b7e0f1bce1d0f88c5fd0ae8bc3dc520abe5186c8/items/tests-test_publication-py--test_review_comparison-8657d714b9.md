# 承認者は申請版と許可された現行版の差分を確認し、未承認の版や閲覧できない比較元を公開しない。

検査項目 `tests/test_publication.py::test_review_comparison`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L101 changed["base"] == initial_id and changed["proposed"] == draft["draft"] → ('6bc3c7bd8a53...5e67be19df6bd' == '6bc3c7bd8a53...5e67be19df6bd'
L102 changed["changes"] == [{"removed": ["帰着後5営業日以内"], "added": ["帰着後3営業日以内"]}] → [{'removed': ...'帰着後3営業日以内']}] == [{'removed': ...'帰着後3営業日以内']}]
L103 "publication_comparison" not in wiki.read(key) → 'publication_comparison' not in {'id': '6bc3c7bd8a534ff192c5e67be19df6bd', 'document': '1754db94b7d740e5b1ade0dc9c684311', 'title': '復旧手順', 'author': 'owner', ...}
L106 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': 'ef9ff5338dd54d73b84dfc6a52cfa9d5', 'document': '1754db94b7d740e5b1ade0dc9c684311', 'author': 'owner', 'title': '復旧手順', ...}
L110 hidden["base"] is None and not hidden["changes"] → (None is None and not [])
L111 "閲覧できない" in hidden["reason"] → '閲覧できない' in '現行公開版を閲覧できないため、比較できません。'
L114 wiki.read(key)["id"] == initial_id → '6bc3c7bd8a53...5e67be19df6bd' == '6bc3c7bd8a53...5e67be19df6bd'
期待した例外 Problem → この操作を行う権限がありません。
L118 wiki.read(key, workspace=True)["publication_comparison"] == changed → {'base': '6bc...n': None, ...} == {'base': '6bc...n': None, ...}
L120 final["published"] == draft["draft"] → 'ef9ff5338dd5...dfc6a52cfa9d5' == 'ef9ff5338dd5...dfc6a52cfa9d5'
L121 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': 'ef9ff5338dd54d73b84dfc6a52cfa9d5', 'document': '1754db94b7d740e5b1ade0dc9c684311', 'author': 'owner', 'title': '復旧手順', ...}
```
