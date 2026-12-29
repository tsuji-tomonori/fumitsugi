# 利用者は共同読取床と現行版で移行前後の本文と添付を読み、旧画面の再送、権限外の読取を拒否される。

検査項目 `tests/test_migration_resumption.py::test_app_format_matrix`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L144 versions["old"] != versions["new"] → '823c7de933cb8f31db721daf7339f424f58f0b1f' != '3d52dee11a6597ff938e646a7113d65bd877a408'
L163 before[0] == after[0] == number → 0 == 0
L164 before[1] == after[1] and before[4] == after[4] → ({('doc', '830...on': 0}), ...} == {('doc', '830...on': 0}), ...}
L165 before[2].items() <= after[2].items() and before[3].items() <= after[3].items() → (dict_items([(...e9049038'}))]) <= dict_items([(...e9049038'}))])
L167 observed == ["添付取得", "閲覧"] → ['添付取得', '閲覧'] == ['添付取得', '閲覧']
L168 len(after[3]) - len(before[3]) == 2 → (6 - 4) == 2
L169 reply["replay"] == 409 and reply["denied"] == reply["attachment"] == 404 → (409 == 409 and 404 == 404)
L170 reply["native"] >= 2 and reply["graph"] >= 1 → (2 >= 2 and 1 >= 1)
L172 reply["contract"] == floor["reader_contract"] → '041f30abca9c...7640deae85d17' == '041f30abca9c...7640deae85d17'
L174 doc.get("access_epoch") == (0 if number else None) → None == None
L175 doc["viewers"] == [doc["project"]] → ['2acafad3586...dff1cf467b1c'] == ['2acafad3586...dff1cf467b1c']
L177 len(revisions) == len(after[4]) == number + 1 → 1 == (0 + 1)
L163 before[0] == after[0] == number → 0 == 0
L164 before[1] == after[1] and before[4] == after[4] → ({('doc', '830...on': 0}), ...} == {('doc', '830...on': 0}), ...}
L165 before[2].items() <= after[2].items() and before[3].items() <= after[3].items() → (dict_items([(...e9049038'}))]) <= dict_items([(...e9049038'}))])
L167 observed == ["添付取得", "閲覧"] → ['添付取得', '閲覧'] == ['添付取得', '閲覧']
L168 len(after[3]) - len(before[3]) == 2 → (8 - 6) == 2
L169 reply["replay"] == 409 and reply["denied"] == reply["attachment"] == 404 → (409 == 409 and 404 == 404)
L170 reply["native"] >= 2 and reply["graph"] >= 1 → (2 >= 2 and 1 >= 1)
L174 doc.get("access_epoch") == (0 if number else None) → None == None
L175 doc["viewers"] == [doc["project"]] → ['2acafad3586...dff1cf467b1c'] == ['2acafad3586...dff1cf467b1c']
L177 len(revisions) == len(after[4]) == number + 1 → 1 == (0 + 1)
L163 before[0] == after[0] == number → 1 == 1
L164 before[1] == after[1] and before[4] == after[4] → ({('doc', '830...502409}), ...} == {('doc', '830...502409}), ...}
L165 before[2].items() <= after[2].items() and before[3].items() <= after[3].items() → (dict_items([(...e9049038'}))]) <= dict_items([(...e9049038'}))])
L167 observed == ["添付取得", "閲覧"] → ['添付取得', '閲覧'] == ['添付取得', '閲覧']
L168 len(after[3]) - len(before[3]) == 2 → (14 - 12) == 2
L169 reply["replay"] == 409 and reply["denied"] == reply["attachment"] == 404 → (409 == 409 and 404 == 404)
L170 reply["native"] >= 2 and reply["graph"] >= 1 → (2 >= 2 and 1 >= 1)
L172 reply["contract"] == floor["reader_contract"] → '041f30abca9c...7640deae85d17' == '041f30abca9c...7640deae85d17'
L174 doc.get("access_epoch") == (0 if number else None) → 0 == 0
L175 doc["viewers"] == [doc["project"]] → ['2acafad3586...dff1cf467b1c'] == ['2acafad3586...dff1cf467b1c']
L177 len(revisions) == len(after[4]) == number + 1 → 2 == (1 + 1)
L163 before[0] == after[0] == number → 1 == 1
L164 before[1] == after[1] and before[4] == after[4] → ({('doc', '830...502409}), ...} == {('doc', '830...502409}), ...}
L165 before[2].items() <= after[2].items() and before[3].items() <= after[3].items() → (dict_items([(...e9049038'}))]) <= dict_items([(...e9049038'}))])
L167 observed == ["添付取得", "閲覧"] → ['添付取得', '閲覧'] == ['添付取得', '閲覧']
L168 len(after[3]) - len(before[3]) == 2 → (16 - 14) == 2
L169 reply["replay"] == 409 and reply["denied"] == reply["attachment"] == 404 → (409 == 409 and 404 == 404)
L170 reply["native"] >= 2 and reply["graph"] >= 1 → (2 >= 2 and 1 >= 1)
L174 doc.get("access_epoch") == (0 if number else None) → 0 == 0
L175 doc["viewers"] == [doc["project"]] → ['2acafad3586...dff1cf467b1c'] == ['2acafad3586...dff1cf467b1c']
L177 len(revisions) == len(after[4]) == number + 1 → 2 == (1 + 1)
L181 len(proofs) == 4 → 4 == 4
```
