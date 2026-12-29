# 引用原文を見出し・箇条書き・表・コード・添付の表示位置へ一意に対応させ、曖昧な引用は節だけを示す。

検査項目 `tests/architecture/test_portal.py::test_structured_quote_projection`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
L2363 blocks(raw) == [(tag, entries)] → [('ul', [[('s...n', ' 続き')]])] == [('ul', [[('s...n', ' 続き')]])]
L2367 visible(entries, bounds) == expected → '\u5370\u5237...5\u5185\u3002' == '\u5370\u5237...5\u5185\u3002'
L2363 blocks(raw) == [(tag, entries)] → [('ol', [[('s...を提出する。 次')]])] == [('ol', [[('s...を提出する。 次')]])]
L2367 visible(entries, bounds) == expected → '\u78ba\u8a8d...9\u308b\u3002' == '\u78ba\u8a8d...9\u308b\u3002'
L2363 blocks(raw) == [(tag, entries)] → [('h3', [('sp... '提出期限です。')])] == [('h3', [('sp... '提出期限です。')])]
L2367 visible(entries, bounds) == expected → '\u63d0\u51fa...7\u3059\u3002' == '\u63d0\u51fa...7\u3059\u3002'
L2363 blocks(raw) == [(tag, entries)] → [('p', [('spa...ong', '期限')])] == [('p', [('spa...ong', '期限')])]
L2367 visible(entries, bounds) == expected → '\u671f\u9650' == '\u671f\u9650'
L2363 blocks(raw) == [(tag, entries)] → [('p', [('str...'先頭 原文 後尾')])] == [('p', [('str...'先頭 原文 後尾')])]
L2367 visible(entries, bounds) == expected → '\u539f\u6587' == '\u539f\u6587'
L2363 blocks(raw) == [(tag, entries)] → [('p', [('spa...は毎月10日です。')])] == [('p', [('spa...は毎月10日です。')])]
L2367 visible(entries, bounds) == expected → '> \u76e3\u67...7\u3059\u3002' == '> \u76e3\u67...7\u3059\u3002'
L2363 blocks(raw) == [(tag, entries)] → [('pre', [('s...す。**\n```')])] == [('pre', [('s...す。**\n```')])]
L2367 visible(entries, bounds) == expected → '**\u30b3\u30...7\u3059\u3002' == '**\u30b3\u30...7\u3059\u3002'
L2368 structured_quote("期限 **期限**", "**期限**", "p") == (3, 5) → (3, 5) == (3, 5)
L2369 unique_quote("確認です。\n確認です。", "確認です。") is None → None is None
L2370 unique_quote("aaa", "aa") is None → None is None
L2371 unique_quote("他の節の原文です。", "この節の引用") is None → None is None
L2372 unique_quote("本文", "") is None → None is None
L2375 tag == "table" and blocks(table) == [(tag, rows)] → ('table' == 'table'
L2376 raw_rows == ["|項目|条件|", "|点検|**点検証明は7営業日以内。**|", "|確認|A\\|B|"] → ['|項目|条件|', '... '|確認|A\\|B|'] == ['|項目|条件|', '... '|確認|A\\|B|']
L2378 [
        visible(cell, bounds) for cell, bounds in zip(rows[1], table_quotes(raw_rows[1], excerpt), strict=True)
    ] == [
        "点検",
        "点検証明は7営業日以内。",
    ] → ['点検', '点検証明は7営業日以内。'] == ['点検', '点検証明は7営業日以内。']
L2384 table_quotes(raw_rows[0], excerpt) == [None, None] → [None, None] == [None, None]
L2385 table_quotes(raw_rows[2], excerpt) == [None, None] → [None, None] == [None, None]
L2386 [
        visible(cell, bounds) for cell, bounds in zip(rows[2], table_quotes(raw_rows[2], r"A\|B"), strict=True)
    ] == ["", "A|B"] → ['', 'A|B'] == ['', 'A|B']
L2389 table_quotes(raw_rows[2], "|B") == [None, None] → [None, None] == [None, None]
L2392 labels == [
        ("添付資料は", None, None, (0, 5)),
        ("照合票", "attachment", "照合票.txt", (6, 9)),
        ("です。", None, None, (21, 24)),
    ] → [('添付資料は', No...ne, (21, 24))] == [('添付資料は', No...ne, (21, 24))]
L2397 [text[start:end] for _, _, _, (start, end) in labels] == [label for label, _, _, _ in labels] → ['添付資料は', '照合票', 'です。'] == ['添付資料は', '照合票', 'です。']
L15 path.is_relative_to(FRONT.resolve()) and path.is_file() → (True and True)
L2438 calls == [
            ("open", outer),
            (inner, "前", {}),
            ("mark", "根拠", quote),
            (inner, "後", {}),
            ("close", outer),
        ] → [('open', 'sp...ose', 'span')] == [('open', 'sp...ose', 'span')]
L2438 calls == [
            ("open", outer),
            (inner, "前", {}),
            ("mark", "根拠", quote),
            (inner, "後", {}),
            ("close", outer),
        ] → [('open', 'st...e', 'strong')] == [('open', 'st...e', 'strong')]
L2438 calls == [
            ("open", outer),
            (inner, "前", {}),
            ("mark", "根拠", quote),
            (inner, "後", {}),
            ("close", outer),
        ] → [('open', 'st...e', 'strong')] == [('open', 'st...e', 'strong')]
L2438 calls == [
            ("open", outer),
            (inner, "前", {}),
            ("mark", "根拠", quote),
            (inner, "後", {}),
            ("close", outer),
        ] → [('open', 'ma...ose', 'mark')] == [('open', 'ma...ose', 'mark')]
L2438 calls == [
            ("open", outer),
            (inner, "前", {}),
            ("mark", "根拠", quote),
            (inner, "後", {}),
            ("close", outer),
        ] → [('open', 'co...ose', 'code')] == [('open', 'co...ose', 'code')]
L2447 calls == [
        ("span", "前", {}),
        ("open", "strong"),
        ("mark", "根拠", quote),
        ("close", "strong"),
        ("span", "後", {}),
    ] → [('span', '前'...an', '後', {})] == [('span', '前'...an', '後', {})]
L2456 calls == [("open", "strong"), ("mark", "既存の強調", {}), ("close", "strong"), ("span", "通常", {})] → [('open', 'st...n', '通常', {})] == [('open', 'st...n', '通常', {})]
L2460 handled == [("span", "添付", (0, 2))] and calls == [] → ([('span', '添付', (0, 2))] == [('span', '添付', (0, 2))]
L2464 entry.count('require("./flows/reader_structured_quote157.cjs")') == 1 → 1 == 1
L2465 "[structured-quote-exact]" in flow and "[structured-quote-ambiguous]" in flow → ('[structured-quote-exact]' in 'const assert=require("node:assert/strict");\nconst fs=require("node:fs"),path=require("node:path");\nconst name="構造化し...    return observations;\n  }finally{await fixture.close()}\n};\n\nmodule.exports.openCurrentQuote=openCurrentQuote;\n' and '[structured-quote-ambiguous]' in 'const assert=require("node:assert/strict");\nconst fs=require("node:fs"),path=require("no
L2466 "[structured-quote-attachment]" in flow and "[1280,390]" in flow → ('[structured-quote-attachment]' in 'const assert=require("node:assert/strict");\nconst fs=require("node:fs"),path=require("node:path");\nconst name="構造化し...    return observations;\n  }finally{await fixture.close()}\n};\n\nmodule.exports.openCurrentQuote=openCurrentQuote;\n' and '[1280,390]' in 'const assert=require("node:assert/strict");\nconst fs=require("node:fs"),path=require("node:path");\nc
````
