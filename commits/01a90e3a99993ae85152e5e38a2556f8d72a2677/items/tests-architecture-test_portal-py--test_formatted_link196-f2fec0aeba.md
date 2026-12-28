# リンクのラベルに太字・マーカーを付けても原文・整形・引用・安全なリンク先の対応を失わない。

検査項目 `tests/architecture/test_portal.py::test_formatted_link196`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2634 body_inline(raw) == [(outer, plain)] → [('span', '[*...est/format)')] == [('span', '[*...est/format)')]
L2635 list(visual_inline(raw)) == [("link" if outer == "span" else f"link_{outer}", label, href)] → [('link', '**...test/format')] == [('link', '**...test/format')]
L2636 source_blocks(raw) == [("p", [(outer, plain)], raw)] → [('p', [('spa...est/format)')] == [('p', [('spa...est/format)')]
L2637 display_offset(raw, len(raw)) == len(plain) → 38 == 38
L2638 list(reader_ranges(plain, [], external_href)) == [(label, "external", href, (1, len(label) + 1))] → [('**参照先**', ...mat', (1, 8))] == [('**参照先**', ...mat', (1, 8))]
L2639 "".join(text for _, text in link_label_projection(label)[0]) == "参照先" → '\u53c2\u7167\u5148' == '\u53c2\u7167\u5148'
L2634 body_inline(raw) == [(outer, plain)] → [('span', '[=...est/format)')] == [('span', '[=...est/format)')]
L2635 list(visual_inline(raw)) == [("link" if outer == "span" else f"link_{outer}", label, href)] → [('link', '==...test/format')] == [('link', '==...test/format')]
L2636 source_blocks(raw) == [("p", [(outer, plain)], raw)] → [('p', [('spa...est/format)')] == [('p', [('spa...est/format)')]
L2637 display_offset(raw, len(raw)) == len(plain) → 38 == 38
L2638 list(reader_ranges(plain, [], external_href)) == [(label, "external", href, (1, len(label) + 1))] → [('==参照先==', ...mat', (1, 8))] == [('==参照先==', ...mat', (1, 8))]
L2639 "".join(text for _, text in link_label_projection(label)[0]) == "参照先" → '\u53c2\u7167\u5148' == '\u53c2\u7167\u5148'
L2634 body_inline(raw) == [(outer, plain)] → [('span', '[=...est/format)')] == [('span', '[=...est/format)')]
L2635 list(visual_inline(raw)) == [("link" if outer == "span" else f"link_{outer}", label, href)] → [('link', '==...test/format')] == [('link', '==...test/format')]
L2636 source_blocks(raw) == [("p", [(outer, plain)], raw)] → [('p', [('spa...est/format)')] == [('p', [('spa...est/format)')]
L2637 display_offset(raw, len(raw)) == len(plain) → 42 == 42
L2638 list(reader_ranges(plain, [], external_href)) == [(label, "external", href, (1, len(label) + 1))] → [('==**参照先**=...at', (1, 12))] == [('==**参照先**=...at', (1, 12))]
L2639 "".join(text for _, text in link_label_projection(label)[0]) == "参照先" → '\u53c2\u7167\u5148' == '\u53c2\u7167\u5148'
L2634 body_inline(raw) == [(outer, plain)] → [('strong', '...est/format)')] == [('strong', '...est/format)')]
L2635 list(visual_inline(raw)) == [("link" if outer == "span" else f"link_{outer}", label, href)] → [('link_stron...test/format')] == [('link_stron...test/format')]
L2636 source_blocks(raw) == [("p", [(outer, plain)], raw)] → [('p', [('str...t/format)**')] == [('p', [('str...t/format)**')]
L2637 display_offset(raw, len(raw)) == len(plain) → 34 == 34
L2638 list(reader_ranges(plain, [], external_href)) == [(label, "external", href, (1, len(label) + 1))] → [('参照先', 'ext...mat', (1, 4))] == [('参照先', 'ext...mat', (1, 4))]
L2639 "".join(text for _, text in link_label_projection(label)[0]) == "参照先" → '\u53c2\u7167\u5148' == '\u53c2\u7167\u5148'
L2634 body_inline(raw) == [(outer, plain)] → [('mark', '[参...est/format)')] == [('mark', '[参...est/format)')]
L2635 list(visual_inline(raw)) == [("link" if outer == "span" else f"link_{outer}", label, href)] → [('link_mark'...test/format')] == [('link_mark'...test/format')]
L2636 source_blocks(raw) == [("p", [(outer, plain)], raw)] → [('p', [('mar...t/format)==')] == [('p', [('mar...t/format)==')]
L2637 display_offset(raw, len(raw)) == len(plain) → 34 == 34
L2638 list(reader_ranges(plain, [], external_href)) == [(label, "external", href, (1, len(label) + 1))] → [('参照先', 'ext...mat', (1, 4))] == [('参照先', 'ext...mat', (1, 4))]
L2639 "".join(text for _, text in link_label_projection(label)[0]) == "参照先" → '\u53c2\u7167\u5148' == '\u53c2\u7167\u5148'
L2634 body_inline(raw) == [(outer, plain)] → [('strong_mar...est/format)')] == [('strong_mar...est/format)')]
L2635 list(visual_inline(raw)) == [("link" if outer == "span" else f"link_{outer}", label, href)] → [('link_stron...test/format')] == [('link_stron...test/format')]
L2636 source_blocks(raw) == [("p", [(outer, plain)], raw)] → [('p', [('str...format)==**')] == [('p', [('str...format)==**')]
L2637 display_offset(raw, len(raw)) == len(plain) → 34 == 34
L2638 list(reader_ranges(plain, [], external_href)) == [(label, "external", href, (1, len(label) + 1))] → [('参照先', 'ext...mat', (1, 4))] == [('参照先', 'ext...mat', (1, 4))]
L2639 "".join(text for _, text in link_label_projection(label)[0]) == "参照先" → '\u53c2\u7167\u5148' == '\u53c2\u7167\u5148'
L2640 combined_markup("span", "span") == "span" → 'span' == 'span'
L2641 combined_markup("strong", "span") == combined_markup("strong", "strong") == "strong" → 'strong' == 'strong'
L2642 combined_markup("mark", "mark") == "mark" → 'mark' == 'mark'
L2643 combined_markup("mark", "strong") == combined_markup("strong_mark", "strong") == "strong_mark" → 'strong_mark' == 'strong_mark'
L2644 combined_markup("strong", "code") == "code" → 'code' == 'code'
L2645 link_label_projection("**参照先**", (3, 4)) == ([("strong", "参照先")], (1, 2)) → ([('strong', '参照先')], (1, 2)) == ([('strong', '参照先')], (1, 2))
L2646 link_label_projection("**参照先**", (0, 2))[1] is None → None is None
L2647 link_label_projection("**参照先**", (2, 5))[1] == (0, 3) → (0, 3) == (0, 3)
L2649 list(reader_ranges(attach, ["資料.xlsx"], external_href)) == [
        ("==**資料**==", "attachment", "資料.xlsx", (1, 11))
    ] → [('==**資料**==...sx', (1, 11))] == [('==**資料**==...sx', (1, 11))]
L2652 list(reader_ranges(attach, [], external_href)) == [(attach, None, None, (0, len(attach)))] → [('[==**資料**=...one, (0, 23))] == [('[==**資料**=...one, (0, 23))]
L2654 body_inline(sentence) == [("span", sentence)] → [('span', '前[..../資料.xlsx)後')] == [('span', '前[..../資料.xlsx)後')]
L2656 span == (len(sentence) - 1, len(sentence)) → (24, 25) == (24, 25)
L2657 structured_quote(sentence, attach, "p") == (1, len(sentence) - 1) → (1, 24) == (1, 24)
L2659 all(not kind.startswith("link") for kind, _, _ in visual_inline(raw)) → True
L2659 all(not kind.startswith("link") for kind, _, _ in visual_inline(raw)) → True
L2659 all(not kind.startswith("link") for kind, _, _ in visual_inline(raw)) → True
L2659 all(not kind.startswith("link") for kind, _, _ in visual_inline(raw)) → True
L2660 list(visual_inline("前[参照先](" + href + ")後")) == [
        ("span", "前", None),
        ("link", "参照先", href),
        ("span", "後", None),
    ] → [('span', '前'...', '後', None)] == [('span', '前'...', '後', None)]
L2665 list(visual_inline("前 **[参照先](" + href + ") 後**")) == [
        ("span", "前 ", None),
        ("link_strong", "参照先", href),
        ("strong", " 後", None),
    ] → [('span', '前 ..., ' 後', None)] == [('span', '前 ..., ' 後', None)]
L2724 renderer("span", external, doc, False, (1, len("**参照先**") + 1)) → True
L2725 (
        "open",
        "a",
        {"href": href, "target": "_blank", "rel": "noopener noreferrer", "data_reader_quote": True},
    ) in calls → ('open', 'a', {'href': 'https://example.test/format', 'target': '_blank', 'rel': 'noopener noreferrer', 'data_reader_quote': True}) in [('open', 'a', {'href': 'https://example.test/format', 'target': '_blank', 'rel': 'noopener noreferrer', 'data_reader_quote': True}), ('evidence', [('strong', '参照先')], None), ('close', 'a')]
L2730 ("evidence", [("strong", "参照先")], None) in calls → ('evidence', [('strong', '参照先')], None) in [('open', 'a', {'href': 'https://example.test/format', 'target': '_blank', 'rel': 'noopener noreferrer', 'data_reader_quote': True}), ('evidence', [('strong', '参照先')], None), ('close', 'a')]
L2732 renderer("span", external, doc, False, (3, 4)) → True
L2733 ("evidence", [("strong", "参照先")], (0, 1)) in calls → ('evidence', [('strong', '参照先')], (0, 1)) in [('open', 'a', {'href': 'https://example.test/format', 'target': '_blank', 'rel': 'noopener noreferrer'}), ('evidence', [('strong', '参照先')], (0, 1)), ('close', 'a')]
L2735 renderer("strong_mark", attach, doc, False) → True
L2736 calls[0][0:2] == ("open", "strong") → ('open', 'strong') == ('open', 'strong')
L2737 calls[1][0:2] == ("open", "mark") → ('open', 'mark') == ('open', 'mark')
L2738 ("attachment", "資料.xlsx", "version", "資料", False) in calls → ('attachment', '資料.xlsx', 'version', '資料', False) in [('open', 'strong', {}), ('open', 'mark', {}), ('attachment', '資料.xlsx', 'version', '資料', False), ('evidence', [('strong_mark', '資料')], None), ('close', 'mark'), ('close', 'strong')]
L2739 ("evidence", [("strong_mark", "資料")], None) in calls → ('evidence', [('strong_mark', '資料')], None) in [('open', 'strong', {}), ('open', 'mark', {}), ('attachment', '資料.xlsx', 'version', '資料', False), ('evidence', [('strong_mark', '資料')], None), ('close', 'mark'), ('close', 'strong')]
L2702 args == ("document", "資料.xlsx", True, "version") → ('document', ...ue, 'version') == ('document', ...ue, 'version')
L2741 renderer("span", attach, doc, True) → True
L2742 ("work", "資料") in calls → ('work', '資料') in [('work', '資料'), ('evidence', [('strong_mark', '資料')], None)]
L2744 not renderer("code", external, doc, False) → not False
L2745 not renderer("span", "[危険](javascript:alert)", doc, False) → not False
L2746 not renderer("span", attach, doc | {"attachments": []}, False) → not False
L2747 calls == [] → [] == []
L2750 entry.count('require("./flows/formatted_link196.cjs")') == 1 → 1 == 1
L2759 f"[{marker}]" in flow → '[formatted-link-draft-roundtrip]' in 'const assert=require("node:assert/strict"),fs=require("node:fs/promises");\nconst {workbookFixture}=require("../markd...)await readingContext.close();await context.close()}\n    }\n    return seen;\n  }finally{await fixture.close()}\n};\n'
L2759 f"[{marker}]" in flow → '[formatted-link-publication]' in 'const assert=require("node:assert/strict"),fs=require("node:fs/promises");\nconst {workbookFixture}=require("../markd...)await readingContext.close();await context.close()}\n    }\n    return seen;\n  }finally{await fixture.close()}\n};\n'
L2759 f"[{marker}]" in flow → '[formatted-link-quote]' in 'const assert=require("node:assert/strict"),fs=require("node:fs/promises");\nconst {workbookFixture}=require("../markd...)await readingContext.close();await context.close()}\n    }\n    return seen;\n  }finally{await fixture.close()}\n};\n'
L2759 f"[{marker}]" in flow → '[formatted-link-safety]' in 'const assert=require("node:assert/strict"),fs=require("node:fs/promises");\nconst {workbookFixture}=require("../markd...)await readingContext.close();await context.close()}\n    }\n    return seen;\n  }finally{await fixture.close()}\n};\n'
L2759 f"[{marker}]" in flow → '[formatted-link-same-file]' in 'const assert=require("node:assert/strict"),fs=require("node:fs/promises");\nconst {workbookFixture}=require("../markd...)await readingContext.close();await context.close()}\n    }\n    return seen;\n  }finally{await fixture.close()}\n};\n'
L2759 f"[{marker}]" in flow → '[formatted-link-revoked]' in 'const assert=require("node:assert/strict"),fs=require("node:fs/promises");\nconst {workbookFixture}=require("../markd...)await readingContext.close();await context.close()}\n    }\n    return seen;\n  }finally{await fixture.close()}\n};\n'
```
