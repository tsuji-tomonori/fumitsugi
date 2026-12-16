# 承認者は申請版と許可された現行版の差分を確認し、未承認の版や閲覧できない比較元を公開しない。

検査項目 `tests/test_publication.py::test_review_comparison`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L101 changed["base"] == initial_id and changed["proposed"] == draft["draft"] → ('07db871da18b...91ae00406fb30' == '07db871da18b...91ae00406fb30'
L102 changed["changes"] == [{"removed": ["帰着後5営業日以内"], "added": ["帰着後3営業日以内"]}] → [{'removed': ...'帰着後3営業日以内']}] == [{'removed': ...'帰着後3営業日以内']}]
L103 "publication_comparison" not in wiki.read(key) → 'publication_comparison' not in {'id': '07db871da18b4a9883b91ae00406fb30', 'document': '663a56f33727493896ffaa4a808b0aff', 'title': '復旧手順', 'author': 'owner', ...}
L106 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': '2dfe5cf8b9d1486297c4aaf53687311a', 'document': '663a56f33727493896ffaa4a808b0aff', 'author': 'owner', 'title': '復旧手順', ...}
L110 hidden["base"] is None and not hidden["changes"] → (None is None and not [])
L111 "閲覧できない" in hidden["reason"] → '閲覧できない' in '現行公開版を閲覧できないため、比較できません。'
L114 wiki.read(key)["id"] == initial_id → '07db871da18b...91ae00406fb30' == '07db871da18b...91ae00406fb30'
期待した例外 Problem → この操作を行う権限がありません。
L118 wiki.read(key, workspace=True)["publication_comparison"] == changed → {'base': '07d...n': None, ...} == {'base': '07d...n': None, ...}
L120 final["published"] == draft["draft"] → '2dfe5cf8b9d1...4aaf53687311a' == '2dfe5cf8b9d1...4aaf53687311a'
L121 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': '2dfe5cf8b9d1486297c4aaf53687311a', 'document': '663a56f33727493896ffaa4a808b0aff', 'author': 'owner', 'title': '復旧手順', ...}
```
