# 承認者は申請版と許可された現行版の差分を確認し、未承認の版や閲覧できない比較元を公開しない。

検査項目 `tests/test_publication.py::test_review_comparison`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L101 changed["base"] == initial_id and changed["proposed"] == draft["draft"] → ('18a314222a35...512a797363a17' == '18a314222a35...512a797363a17'
L102 changed["changes"] == [{"removed": ["帰着後5営業日以内"], "added": ["帰着後3営業日以内"]}] → [{'removed': ...'帰着後3営業日以内']}] == [{'removed': ...'帰着後3営業日以内']}]
L103 "publication_comparison" not in wiki.read(key) → 'publication_comparison' not in {'id': '18a314222a354a0d97c512a797363a17', 'document': 'd98ebecfd08b4f3a9c9ef09830d666ae', 'title': '復旧手順', 'author': 'owner', ...}
L106 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': 'ea127e0dd0b6458b8296c486fdaee0c7', 'document': 'd98ebecfd08b4f3a9c9ef09830d666ae', 'author': 'owner', 'title': '復旧手順', ...}
L110 hidden["base"] is None and not hidden["changes"] → (None is None and not [])
L111 "閲覧できない" in hidden["reason"] → '閲覧できない' in '現行公開版を閲覧できないため、比較できません。'
L114 wiki.read(key)["id"] == initial_id → '18a314222a35...512a797363a17' == '18a314222a35...512a797363a17'
期待した例外 Problem → この操作を行う権限がありません。
L118 wiki.read(key, workspace=True)["publication_comparison"] == changed → {'base': '18a...n': None, ...} == {'base': '18a...n': None, ...}
L120 final["published"] == draft["draft"] → 'ea127e0dd0b6...6c486fdaee0c7' == 'ea127e0dd0b6...6c486fdaee0c7'
L121 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': 'ea127e0dd0b6458b8296c486fdaee0c7', 'document': 'd98ebecfd08b4f3a9c9ef09830d666ae', 'author': 'owner', 'title': '復旧手順', ...}
```
