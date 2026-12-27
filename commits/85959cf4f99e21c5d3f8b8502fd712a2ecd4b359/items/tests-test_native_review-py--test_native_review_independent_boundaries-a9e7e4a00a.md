# 版の派生証跡・承認差分と旧比較元の現在権限を独立単体で照合し、未公開・欠損・改変を拒む。

検査項目 `tests/test_native_review.py::test_native_review_independent_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L78 native_review.derivation_receipt(empty) == {
        "version": 1,
        "digest": hashlib.sha256(b'{"charts":[],"tables":[]}').hexdigest(),
    } → {'version': 1...b79a793e7eac'} == {'version': 1...b79a793e7eac'}
L85 native_review.require_publishable(valid) is None → None is None
L86 valid == before → {'format_vers...a/two'}], ...} == {'format_vers...a/two'}], ...}
L88 proof["version"] == 1 and len(proof["digest"]) == 64 → (1 == 1 and 64 == 64)
L89 native_review.derivation_receipt(copy.deepcopy(valid)) == proof → {'version': 1...6d87399886e7'} == {'version': 1...6d87399886e7'}
L90 native_review.derivation_receipt(changed) != proof → {'version': 1, 'digest': '50aba0b10cac0ef67bd8539c30d7ef32e08cf865ea7541205d8ad4d34ab8f7ac'} != {'version': 1, 'digest': '327a6823d9e22cef6eb4bd0d016cf8efbce647e00fec339526146d87399886e7'}
L93 native_review.derivation_receipt(reordered) == proof → {'version': 1...6d87399886e7'} == {'version': 1...6d87399886e7'}
L95 native_review.verify_derivation(valid, marker, marker, required=True) is None → None is None
期待した例外 Problem → 派生結果の版証跡が一致しません。
期待した例外 Problem → 派生結果の版証跡が一致しません。
期待した例外 Problem → 派生結果の版証跡が一致しません。
期待した例外 Problem → この版の派生計算方式を復元できません。
期待した例外 Problem → 派生結果の版証跡が一致しません。
期待した例外 Problem → 保存した版の派生結果が一致しません。
期待した例外 Problem → 保存した版の派生結果が一致しません。
期待した例外 Problem → 保存した版の派生結果が一致しません。
期待した例外 Problem → 派生結果の版証跡が一致しません。
L132 any("A1" in problem for problem in native_review.publication_problems(grid_book(grid))) → True
期待した例外 Problem → 表計算を修正してから申請・公開してください: 数量 / シート1 A1 範囲内の整数を入力してください。
L135 rejected.value.code == 422 → 422 == 422
L138 native_review.publication_problems(warning) == [] → [] == []
L145 len(native_review.publication_problems(invalid)) == 21 → 21 == 21
期待した例外 Problem → 表計算を修正してから申請・公開してください: 異常一覧 / シート1 A1 #REF!、異常一覧 / シート1 A2 #REF!、異常一覧 / シート1 A3 #REF!、異常一覧 / シート1 A4 #REF!、異常一覧 / シート1 A5 #REF!、異常一覧 / シート1 A6 #REF!、異常一覧 / シート1 A7 #REF!、異常一覧 / シート1 A8 #REF!、異常一覧 / シー
L148 capped.value.code == 422 → 422 == 422
L186 publication_review_data.comparison(wiki, unavailable, candidate, new_body) is None → None is None
L186 publication_review_data.comparison(wiki, unavailable, candidate, new_body) is None → None is None
L187 observed == [] → [] == []
L195 denied == {
            "base": None,
            "base_number": None,
            "proposed": "new",
            "reason": "現行公開版を閲覧できないため、比較できません。",
            "changes": [],
            "spreadsheet_changes": [],
        } → {'base': None...較できません。', ...} == {'base': None...較できません。', ...}
L203 observed == [] → [] == []
L195 denied == {
            "base": None,
            "base_number": None,
            "proposed": "new",
            "reason": "現行公開版を閲覧できないため、比較できません。",
            "changes": [],
            "spreadsheet_changes": [],
        } → {'base': None...較できません。', ...} == {'base': None...較できません。', ...}
L203 observed == [] → [] == []
L195 denied == {
            "base": None,
            "base_number": None,
            "proposed": "new",
            "reason": "現行公開版を閲覧できないため、比較できません。",
            "changes": [],
            "spreadsheet_changes": [],
        } → {'base': None...較できません。', ...} == {'base': None...較できません。', ...}
L203 observed == [] → [] == []
L207 first == {
        "base": None,
        "base_number": None,
        "proposed": "new",
        "reason": None,
        "changes": [{"removed": [], "added": ["文書名：最初", "節：手順", "初版"]}],
        "spreadsheet_changes": [],
    } → {'base': None...n': None, ...} == {'base': None...n': None, ...}
L215 observed == [] → [] == []
L178 kind == "rev" and identifier == "old" → ('rev' == 'rev'
L173 identifier == "old" → 'old' == 'old'
L217 observed == [("row", "old"), ("body", "old")] → [('row', 'old...body', 'old')] == [('row', 'old...body', 'old')]
L218 (result["base"], result["base_number"], result["proposed"], result["reason"]) == ("old", 1, "new", None) → ('old', 1, 'new', None) == ('old', 1, 'new', None)
L219 result["changes"] == [{"removed": ["5営業日以内"], "added": ["3営業日以内"]}] → [{'removed': ...: ['3営業日以内']}] == [{'removed': ...: ['3営業日以内']}]
L221 any(
        c["kind"] == "セル"
        and (c["before"].get("result") or {}).get("value") == 2000
        and (c["after"].get("result") or {}).get("value") == 4000
        for c in diffs
        if c["before"] and c["after"]
    ) → True
L228 {"セル", "ピボット結果", "グラフ系列"} <= {c["kind"] for c in diffs} → {'グラフ系列', 'セル', 'ピボット結果'} <= {'グラフ系列', 'セル', 'ピボット結果'}
L229 (old, old_body, new, new_body) == originals → ({'id': 'old'...d34ab8f7ac'}}) == ({'id': 'old'...d34ab8f7ac'}})
L178 kind == "rev" and identifier == "old" → ('rev' == 'rev'
L173 identifier == "old" → 'old' == 'old'
L234 text_result["changes"] == [{"removed": ["期限は5日"], "added": ["期限は3日"]}] → [{'removed': ...': ['期限は3日']}] == [{'removed': ...': ['期限は3日']}]
L235 text_result["spreadsheet_changes"] == [] → [] == []
L178 kind == "rev" and identifier == "old" → ('rev' == 'rev'
L173 identifier == "old" → 'old' == 'old'
期待した例外 Problem → 派生結果の版証跡が一致しません。
```
