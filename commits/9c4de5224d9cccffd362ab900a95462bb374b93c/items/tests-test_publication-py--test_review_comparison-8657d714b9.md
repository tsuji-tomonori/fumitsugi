# 承認者は申請版と許可された現行版の差分を確認し、未承認の版や閲覧できない比較元を公開しない。

検査項目 `tests/test_publication.py::test_review_comparison`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L101 changed["base"] == initial_id and changed["proposed"] == draft["draft"] → ('d0fc5b9f958b...b68162473157a' == 'd0fc5b9f958b...b68162473157a'
L102 changed["changes"] == [{"removed": ["帰着後5営業日以内"], "added": ["帰着後3営業日以内"]}] → [{'removed': ...'帰着後3営業日以内']}] == [{'removed': ...'帰着後3営業日以内']}]
L103 "publication_comparison" not in wiki.read(key) → 'publication_comparison' not in {'id': 'd0fc5b9f958b478b955b68162473157a', 'document': '5bdc4be3690548bba8128c70e825d590', 'author': 'owner', 'title': '復旧手順', ...}
L106 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': '372b91e74c794967a47045facbed26aa', 'document': '5bdc4be3690548bba8128c70e825d590', 'author': 'owner', 'title': '復旧手順', ...}
L110 hidden["base"] is None and not hidden["changes"] → (None is None and not [])
L111 "閲覧できない" in hidden["reason"] → '閲覧できない' in '現行公開版を閲覧できないため、比較できません。'
L114 wiki.read(key)["id"] == initial_id → 'd0fc5b9f958b...b68162473157a' == 'd0fc5b9f958b...b68162473157a'
期待した例外 Problem → この操作を行う権限がありません。
L118 wiki.read(key, workspace=True)["publication_comparison"] == changed → {'base': 'd0f...n': None, ...} == {'base': 'd0f...n': None, ...}
L120 final["published"] == draft["draft"] → '372b91e74c79...045facbed26aa' == '372b91e74c79...045facbed26aa'
L121 "publication_comparison" not in wiki.read(key, workspace=True) → 'publication_comparison' not in {'id': '372b91e74c794967a47045facbed26aa', 'document': '5bdc4be3690548bba8128c70e825d590', 'author': 'owner', 'title': '復旧手順', ...}
```
