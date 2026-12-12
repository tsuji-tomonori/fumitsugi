# 承認者は申請版と許可された現行版の差分を確認し、未承認の版や閲覧できない比較元を公開しない。

検査項目 `tests/test_publication.py::test_review_comparison`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L101 changed["base"] == initial_id and changed["proposed"] == draft["draft"] → ('33eaa35e8d76...0f48107da9433' == '33eaa35e8d76...0f48107da9433'
L102 changed["changes"] == [{"removed": ["帰着後5営業日以内"], "added": ["帰着後3営業日以内"]}] → [{'removed': ...'帰着後3営業日以内']}] == [{'removed': ...'帰着後3営業日以内']}]
L103 "publication_comparison" not in wiki.read(key) → 'publication_comparison' not in {'id': '33eaa35e8d7646118900f48107da9433', 'document': '908321c56d2c40fb84771de5870a35a8', 'author': 'owner', 'title': '復旧手順', ...}
L106 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': '189702d182b243f790e9c4c82c13dd0c', 'document': '908321c56d2c40fb84771de5870a35a8', 'author': 'owner', 'title': '復旧手順', ...}
L110 hidden["base"] is None and not hidden["changes"] → (None is None and not [])
L111 "閲覧できない" in hidden["reason"] → '閲覧できない' in '現行公開版を閲覧できないため、比較できません。'
L114 wiki.read(key)["id"] == initial_id → '33eaa35e8d76...0f48107da9433' == '33eaa35e8d76...0f48107da9433'
期待した例外 Problem → この操作を行う権限がありません。
L118 wiki.read(key, workspace=True)["publication_comparison"] == changed → {'base': '33e...n': None, ...} == {'base': '33e...n': None, ...}
L120 final["published"] == draft["draft"] → '189702d182b2...9c4c82c13dd0c' == '189702d182b2...9c4c82c13dd0c'
L121 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': '189702d182b243f790e9c4c82c13dd0c', 'document': '908321c56d2c40fb84771de5870a35a8', 'author': 'owner', 'title': '復旧手順', ...}
```
