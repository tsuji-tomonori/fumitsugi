# 表の見える値・型・位置、集計結果、チャート系列のみを返し、非表示・内部式を根拠へ流さない。

検査項目 `tests/test_native_evidence.py::test_native_evidence_exact_display_and_hidden`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L55 by_cell["B2"]["text"] == "旅費明細 / 4月 / 3.5 / 支給額 B2: ¥3,500" → '\u65c5\u8cbb...B2: \xa53,500' == '\u65c5\u8cbb...B2: \xa53,500'
L56 by_cell["B2"]["native"] == {
        "kind": "cell",
        "table": "a" * 32 + "/one",
        "sheet": "sheet",
        "range": "B2",
        "source_range": None,
        "source_sheet": None,
        "source_sheet_name": None,
        "row": 1,
        "column": 1,
        "target": None,
    } → {'kind': 'cel...e': 'B2', ...} == {'kind': 'cel...e': 'B2', ...}
L68 any(q["native"]["kind"] == "pivot" and "3500" in q["text"] for q in quotes) → True
L69 any(q["native"]["kind"] == "chart" and "3500" in q["text"] for q in quotes) → True
L70 "秘密" not in json.dumps(quotes, ensure_ascii=False) → '秘密' not in '[{"section"...hart-one"}}]'
L71 "=A2*1000" not in json.dumps(quotes, ensure_ascii=False) → '=A2*1000' not in '[{"section"...hart-one"}}]'
L75 all(q["native"]["kind"] == "cell" for q in hidden) → True
L76 "3500" not in json.dumps(hidden, ensure_ascii=False) → '3500' not in '[{"section"...et": null}}]'
L77 "3,500" not in json.dumps(hidden, ensure_ascii=False) → '3,500' not in '[{"section"...et": null}}]'
L78 native_evidence.public_text([{"heading": "表", "text": "原文<!--表計算:" + "a" * 32 + "/one-->"}]) == [
        {"heading": "表", "text": "原文"},
    ] → [{'heading': ...'text': '原文'}] == [{'heading': ...'text': '原文'}]
```
