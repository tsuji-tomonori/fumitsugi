# 承認者は申請版と許可された現行版の差分を確認し、未承認の版や閲覧できない比較元を公開しない。

検査項目 `tests/test_publication.py::test_review_comparison`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L101 changed["base"] == initial_id and changed["proposed"] == draft["draft"] → ('6a93ea55f06b...3dde5fe89450b' == '6a93ea55f06b...3dde5fe89450b'
L102 changed["changes"] == [{"removed": ["帰着後5営業日以内"], "added": ["帰着後3営業日以内"]}] → [{'removed': ...'帰着後3営業日以内']}] == [{'removed': ...'帰着後3営業日以内']}]
L103 "publication_comparison" not in wiki.read(key) → 'publication_comparison' not in {'id': '6a93ea55f06b4c33bf03dde5fe89450b', 'document': '0beb09db32844b689323b125d5048547', 'author': 'owner', 'title': '復旧手順', ...}
L106 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': '31b5462635b04ee3b80298c5ca5e7abb', 'document': '0beb09db32844b689323b125d5048547', 'author': 'owner', 'title': '復旧手順', ...}
L110 hidden["base"] is None and not hidden["changes"] → (None is None and not [])
L111 "閲覧できない" in hidden["reason"] → '閲覧できない' in '現行公開版を閲覧できないため、比較できません。'
L114 wiki.read(key)["id"] == initial_id → '6a93ea55f06b...3dde5fe89450b' == '6a93ea55f06b...3dde5fe89450b'
期待した例外 Problem → この操作を行う権限がありません。
L118 wiki.read(key, workspace=True)["publication_comparison"] == changed → {'base': '6a9...n': None, ...} == {'base': '6a9...n': None, ...}
L120 final["published"] == draft["draft"] → '31b5462635b0...298c5ca5e7abb' == '31b5462635b0...298c5ca5e7abb'
L121 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': '31b5462635b04ee3b80298c5ca5e7abb', 'document': '0beb09db32844b689323b125d5048547', 'author': 'owner', 'title': '復旧手順', ...}
```
