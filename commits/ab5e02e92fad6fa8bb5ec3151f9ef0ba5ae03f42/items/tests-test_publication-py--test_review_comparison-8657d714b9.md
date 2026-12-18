# 承認者は申請版と許可された現行版の差分を確認し、未承認の版や閲覧できない比較元を公開しない。

検査項目 `tests/test_publication.py::test_review_comparison`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L101 changed["base"] == initial_id and changed["proposed"] == draft["draft"] → ('ce5113c59032...d1e1a3a84b06e' == 'ce5113c59032...d1e1a3a84b06e'
L102 changed["changes"] == [{"removed": ["帰着後5営業日以内"], "added": ["帰着後3営業日以内"]}] → [{'removed': ...'帰着後3営業日以内']}] == [{'removed': ...'帰着後3営業日以内']}]
L103 "publication_comparison" not in wiki.read(key) → 'publication_comparison' not in {'id': 'ce5113c590324ec4b5ed1e1a3a84b06e', 'document': 'daaeae6b26734b27994b75620c197496', 'title': '復旧手順', 'author': 'owner', ...}
L106 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': '1783cb689a8e46e3a701249161d0935d', 'document': 'daaeae6b26734b27994b75620c197496', 'author': 'owner', 'title': '復旧手順', ...}
L110 hidden["base"] is None and not hidden["changes"] → (None is None and not [])
L111 "閲覧できない" in hidden["reason"] → '閲覧できない' in '現行公開版を閲覧できないため、比較できません。'
L114 wiki.read(key)["id"] == initial_id → 'ce5113c59032...d1e1a3a84b06e' == 'ce5113c59032...d1e1a3a84b06e'
期待した例外 Problem → この操作を行う権限がありません。
L118 wiki.read(key, workspace=True)["publication_comparison"] == changed → {'base': 'ce5...n': None, ...} == {'base': 'ce5...n': None, ...}
L120 final["published"] == draft["draft"] → '1783cb689a8e...1249161d0935d' == '1783cb689a8e...1249161d0935d'
L121 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': '1783cb689a8e46e3a701249161d0935d', 'document': 'daaeae6b26734b27994b75620c197496', 'author': 'owner', 'title': '復旧手順', ...}
```
