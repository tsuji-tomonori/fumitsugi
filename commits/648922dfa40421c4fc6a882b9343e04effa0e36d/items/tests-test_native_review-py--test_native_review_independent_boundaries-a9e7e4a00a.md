# 旧版と新版それぞれの集計・グラフの証跡、承認差分と旧比較元の現在権限を照合し、未公開・欠損・改変を拒む。

検査項目 `tests/test_native_review.py::test_native_review_independent_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L78 native_review.derivation_receipt(empty) == {
        "version": 2,
        "digest": hashlib.sha256(b'{"charts":[],"tables":[],"version":2}').hexdigest(),
    } → {'version': 2...3893a6d41bee'} == {'version': 2...3893a6d41bee'}
L85 native_review.require_publishable(valid) is None → None is None
L86 valid == before → {'format_vers...a/two'}], ...} == {'format_vers...a/two'}], ...}
L88 proof["version"] == 2 and len(proof["digest"]) == 64 → (2 == 2 and 64 == 64)
L92 native_review.verify_derivation(valid, previous, previous, required=True) is None → None is None
L93 native_review.derivation_v1(valid) != proof["digest"] → '327a6823d9e22cef6eb4bd0d016cf8efbce647e00fec339526146d87399886e7' != '2a9b5d0caaa3e18871a3ab8c5bc448f50ce9174fb08101de5d15614451eb8164'
期待した例外 Problem → 保存した版の派生結果が一致しません。
期待した例外 Problem → 保存した版の派生結果が一致しません。
L99 native_review.derivation_receipt(copy.deepcopy(valid)) == proof → {'version': 2...614451eb8164'} == {'version': 2...614451eb8164'}
L100 native_review.derivation_receipt(changed) != proof → {'version': 2, 'digest': '422d92ff8d515e6a44333b2b632c54c80320fb943fc898b1f9cc3875363d01e8'} != {'version': 2, 'digest': '2a9b5d0caaa3e18871a3ab8c5bc448f50ce9174fb08101de5d15614451eb8164'}
L103 native_review.derivation_receipt(reordered) == proof → {'version': 2...614451eb8164'} == {'version': 2...614451eb8164'}
L105 native_review.verify_derivation(valid, marker, marker, required=True) is None → None is None
期待した例外 Problem → 派生結果の版証跡が一致しません。
期待した例外 Problem → 派生結果の版証跡が一致しません。
期待した例外 Problem → 派生結果の版証跡が一致しません。
期待した例外 Problem → この版の派生計算方式を復元できません。
期待した例外 Problem → 派生結果の版証跡が一致しません。
期待した例外 Problem → 保存した版の派生結果が一致しません。
期待した例外 Problem → 保存した版の派生結果が一致しません。
期待した例外 Problem → 保存した版の派生結果が一致しません。
期待した例外 Problem → 派生結果の版証跡が一致しません。
L142 any("A1" in problem for problem in native_review.publication_problems(grid_book(grid))) → True
期待した例外 Problem → 表計算を修正してから申請・公開してください: 数量 / シート1 A1 範囲内の整数を入力してください。
L145 rejected.value.code == 422 → 422 == 422
L148 native_review.publication_problems(warning) == [] → [] == []
L155 len(native_review.publication_problems(invalid)) == 21 → 21 == 21
期待した例外 Problem → 表計算を修正してから申請・公開してください: 異常一覧 / シート1 A1 #REF!、異常一覧 / シート1 A2 #REF!、異常一覧 / シート1 A3 #REF!、異常一覧 / シート1 A4 #REF!、異常一覧 / シート1 A5 #REF!、異常一覧 / シート1 A6 #REF!、異常一覧 / シート1 A7 #REF!、異常一覧 / シート1 A8 #REF!、異常一覧 / シー
L158 capped.value.code == 422 → 422 == 422
L196 publication_review_data.comparison(wiki, unavailable, candidate, new_body) is None → None is None
L196 publication_review_data.comparison(wiki, unavailable, candidate, new_body) is None → None is None
L197 observed == [] → [] == []
L205 denied == {
            "base": None,
            "base_number": None,
            "proposed": "new",
            "reason": "現行公開版を閲覧できないため、比較できません。",
            "changes": [],
            "spreadsheet_changes": [],
        } → {'base': None...較できません。', ...} == {'base': None...較できません。', ...}
L213 observed == [] → [] == []
L205 denied == {
            "base": None,
            "base_number": None,
            "proposed": "new",
            "reason": "現行公開版を閲覧できないため、比較できません。",
            "changes": [],
            "spreadsheet_changes": [],
        } → {'base': None...較できません。', ...} == {'base': None...較できません。', ...}
L213 observed == [] → [] == []
L205 denied == {
            "base": None,
            "base_number": None,
            "proposed": "new",
            "reason": "現行公開版を閲覧できないため、比較できません。",
            "changes": [],
            "spreadsheet_changes": [],
        } → {'base': None...較できません。', ...} == {'base': None...較できません。', ...}
L213 observed == [] → [] == []
L217 first == {
        "base": None,
        "base_number": None,
        "proposed": "new",
        "reason": None,
        "changes": [{"removed": [], "added": ["文書名：最初", "節：手順", "初版"]}],
        "spreadsheet_changes": [],
    } → {'base': None...n': None, ...} == {'base': None...n': None, ...}
L225 observed == [] → [] == []
L188 kind == "rev" and identifier == "old" → ('rev' == 'rev'
L183 identifier == "old" → 'old' == 'old'
L227 observed == [("row", "old"), ("body", "old")] → [('row', 'old...body', 'old')] == [('row', 'old...body', 'old')]
L228 (result["base"], result["base_number"], result["proposed"], result["reason"]) == ("old", 1, "new", None) → ('old', 1, 'new', None) == ('old', 1, 'new', None)
L229 result["changes"] == [{"removed": ["5営業日以内"], "added": ["3営業日以内"]}] → [{'removed': ...: ['3営業日以内']}] == [{'removed': ...: ['3営業日以内']}]
L231 any(
        c["kind"] == "セル"
        and (c["before"].get("result") or {}).get("value") == 2000
        and (c["after"].get("result") or {}).get("value") == 4000
        for c in diffs
        if c["before"] and c["after"]
    ) → True
L238 {"セル", "ピボット結果", "グラフ系列"} <= {c["kind"] for c in diffs} → {'グラフ系列', 'セル', 'ピボット結果'} <= {'グラフ系列', 'セル', 'ピボット結果'}
L239 (old, old_body, new, new_body) == originals → ({'id': 'old'...75363d01e8'}}) == ({'id': 'old'...75363d01e8'}})
L188 kind == "rev" and identifier == "old" → ('rev' == 'rev'
L183 identifier == "old" → 'old' == 'old'
L244 text_result["changes"] == [{"removed": ["期限は5日"], "added": ["期限は3日"]}] → [{'removed': ...': ['期限は3日']}] == [{'removed': ...': ['期限は3日']}]
L245 text_result["spreadsheet_changes"] == [] → [] == []
L188 kind == "rev" and identifier == "old" → ('rev' == 'rev'
L183 identifier == "old" → 'old' == 'old'
期待した例外 Problem → 派生結果の版証跡が一致しません。
```
