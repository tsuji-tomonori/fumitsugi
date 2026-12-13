# 承認者は申請版と許可された現行版の差分を確認し、未承認の版や閲覧できない比較元を公開しない。

検査項目 `tests/test_publication.py::test_review_comparison`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L101 changed["base"] == initial_id and changed["proposed"] == draft["draft"] → ('cebb60b775c2...a8e6bb6739a0c' == 'cebb60b775c2...a8e6bb6739a0c'
L102 changed["changes"] == [{"removed": ["帰着後5営業日以内"], "added": ["帰着後3営業日以内"]}] → [{'removed': ...'帰着後3営業日以内']}] == [{'removed': ...'帰着後3営業日以内']}]
L103 "publication_comparison" not in wiki.read(key) → 'publication_comparison' not in {'id': 'cebb60b775c24c45a49a8e6bb6739a0c', 'document': 'b4814a4a487f45e9958d0ec05e6b2ce2', 'author': 'owner', 'title': '復旧手順', ...}
L106 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': 'ce0bb65ced6b4b199b1f12de4c0564e1', 'document': 'b4814a4a487f45e9958d0ec05e6b2ce2', 'author': 'owner', 'title': '復旧手順', ...}
L110 hidden["base"] is None and not hidden["changes"] → (None is None and not [])
L111 "閲覧できない" in hidden["reason"] → '閲覧できない' in '現行公開版を閲覧できないため、比較できません。'
L114 wiki.read(key)["id"] == initial_id → 'cebb60b775c2...a8e6bb6739a0c' == 'cebb60b775c2...a8e6bb6739a0c'
期待した例外 Problem → この操作を行う権限がありません。
L118 wiki.read(key, workspace=True)["publication_comparison"] == changed → {'base': 'ceb...n': None, ...} == {'base': 'ceb...n': None, ...}
L120 final["published"] == draft["draft"] → 'ce0bb65ced6b...f12de4c0564e1' == 'ce0bb65ced6b...f12de4c0564e1'
L121 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': 'ce0bb65ced6b4b199b1f12de4c0564e1', 'document': 'b4814a4a487f45e9958d0ec05e6b2ce2', 'author': 'owner', 'title': '復旧手順', ...}
```
