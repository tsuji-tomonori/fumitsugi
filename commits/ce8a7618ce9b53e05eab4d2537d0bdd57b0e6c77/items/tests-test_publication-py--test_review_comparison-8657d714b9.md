# 承認者は申請版と許可された現行版の差分を確認し、未承認の版や閲覧できない比較元を公開しない。

検査項目 `tests/test_publication.py::test_review_comparison`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L101 changed["base"] == initial_id and changed["proposed"] == draft["draft"] → ('6f39856ca041...a7b2fc86e7678' == '6f39856ca041...a7b2fc86e7678'
L102 changed["changes"] == [{"removed": ["帰着後5営業日以内"], "added": ["帰着後3営業日以内"]}] → [{'removed': ...'帰着後3営業日以内']}] == [{'removed': ...'帰着後3営業日以内']}]
L103 "publication_comparison" not in wiki.read(key) → 'publication_comparison' not in {'id': '6f39856ca0414ab7ae4a7b2fc86e7678', 'document': 'bf819e5d0951436f9bbef3ec34dcecaf', 'author': 'owner', 'title': '復旧手順', ...}
L106 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': '2857408c370740e4ae4a92178174b745', 'document': 'bf819e5d0951436f9bbef3ec34dcecaf', 'author': 'owner', 'title': '復旧手順', ...}
L110 hidden["base"] is None and not hidden["changes"] → (None is None and not [])
L111 "閲覧できない" in hidden["reason"] → '閲覧できない' in '現行公開版を閲覧できないため、比較できません。'
L114 wiki.read(key)["id"] == initial_id → '6f39856ca041...a7b2fc86e7678' == '6f39856ca041...a7b2fc86e7678'
期待した例外 Problem → この操作を行う権限がありません。
L118 wiki.read(key, workspace=True)["publication_comparison"] == changed → {'base': '6f3...n': None, ...} == {'base': '6f3...n': None, ...}
L120 final["published"] == draft["draft"] → '2857408c3707...a92178174b745' == '2857408c3707...a92178174b745'
L121 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': '2857408c370740e4ae4a92178174b745', 'document': 'bf819e5d0951436f9bbef3ec34dcecaf', 'author': 'owner', 'title': '復旧手順', ...}
```
