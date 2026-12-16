# 承認者は申請版と許可された現行版の差分を確認し、未承認の版や閲覧できない比較元を公開しない。

検査項目 `tests/test_publication.py::test_review_comparison`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L101 changed["base"] == initial_id and changed["proposed"] == draft["draft"] → ('9e41017b14ea...cc1a9e07b52b8' == '9e41017b14ea...cc1a9e07b52b8'
L102 changed["changes"] == [{"removed": ["帰着後5営業日以内"], "added": ["帰着後3営業日以内"]}] → [{'removed': ...'帰着後3営業日以内']}] == [{'removed': ...'帰着後3営業日以内']}]
L103 "publication_comparison" not in wiki.read(key) → 'publication_comparison' not in {'id': '9e41017b14ea43c7ab5cc1a9e07b52b8', 'document': '873e57f228744505a2cfaff33a18d582', 'title': '復旧手順', 'author': 'owner', ...}
L106 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': '02732cf807bd4d839e0a871b870bc4fe', 'document': '873e57f228744505a2cfaff33a18d582', 'author': 'owner', 'title': '復旧手順', ...}
L110 hidden["base"] is None and not hidden["changes"] → (None is None and not [])
L111 "閲覧できない" in hidden["reason"] → '閲覧できない' in '現行公開版を閲覧できないため、比較できません。'
L114 wiki.read(key)["id"] == initial_id → '9e41017b14ea...cc1a9e07b52b8' == '9e41017b14ea...cc1a9e07b52b8'
期待した例外 Problem → この操作を行う権限がありません。
L118 wiki.read(key, workspace=True)["publication_comparison"] == changed → {'base': '9e4...n': None, ...} == {'base': '9e4...n': None, ...}
L120 final["published"] == draft["draft"] → '02732cf807bd...a871b870bc4fe' == '02732cf807bd...a871b870bc4fe'
L121 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': '02732cf807bd4d839e0a871b870bc4fe', 'document': '873e57f228744505a2cfaff33a18d582', 'author': 'owner', 'title': '復旧手順', ...}
```
