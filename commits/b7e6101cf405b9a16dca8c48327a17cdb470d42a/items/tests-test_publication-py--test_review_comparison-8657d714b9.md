# 承認者は申請版と許可された現行版の差分を確認し、未承認の版や閲覧できない比較元を公開しない。

検査項目 `tests/test_publication.py::test_review_comparison`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L101 changed["base"] == initial_id and changed["proposed"] == draft["draft"] → ('344d7352394c...adc12a614e346' == '344d7352394c...adc12a614e346'
L102 changed["changes"] == [{"removed": ["帰着後5営業日以内"], "added": ["帰着後3営業日以内"]}] → [{'removed': ...'帰着後3営業日以内']}] == [{'removed': ...'帰着後3営業日以内']}]
L103 "publication_comparison" not in wiki.read(key) → 'publication_comparison' not in {'id': '344d7352394c4f7a8abadc12a614e346', 'document': '4ba0e9d56abc41759da32022bfe8561e', 'author': 'owner', 'title': '復旧手順', ...}
L106 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': 'b5856730cb2a41fbb5d10e7f2c649e69', 'document': '4ba0e9d56abc41759da32022bfe8561e', 'author': 'owner', 'title': '復旧手順', ...}
L110 hidden["base"] is None and not hidden["changes"] → (None is None and not [])
L111 "閲覧できない" in hidden["reason"] → '閲覧できない' in '現行公開版を閲覧できないため、比較できません。'
L114 wiki.read(key)["id"] == initial_id → '344d7352394c...adc12a614e346' == '344d7352394c...adc12a614e346'
期待した例外 Problem → この操作を行う権限がありません。
L118 wiki.read(key, workspace=True)["publication_comparison"] == changed → {'base': '344...n': None, ...} == {'base': '344...n': None, ...}
L120 final["published"] == draft["draft"] → 'b5856730cb2a...10e7f2c649e69' == 'b5856730cb2a...10e7f2c649e69'
L121 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': 'b5856730cb2a41fbb5d10e7f2c649e69', 'document': '4ba0e9d56abc41759da32022bfe8561e', 'author': 'owner', 'title': '復旧手順', ...}
```
