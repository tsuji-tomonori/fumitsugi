# リンクのラベルに太字・マーカーを付けても原文・整形・引用・安全なリンク先の対応を失わない。

検査項目 `tests/architecture/test_portal.py::test_formatted_link196`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2691 body_inline(raw) == [(outer, plain)] → [('span', '[*...est/format)')] == [('span', '[*...est/format)')]
L2692 list(visual_inline(raw)) == [("link" if outer == "span" else f"link_{outer}", label, href)] → [('link', '**...test/format')] == [('link', '**...test/format')]
L2693 source_blocks(raw) == [("p", [(outer, plain)], raw)] → [('p', [('spa...est/format)')] == [('p', [('spa...est/format)')]
L2694 display_offset(raw, len(raw)) == len(plain) → 38 == 38
L2695 list(reader_ranges(plain, [], external_href)) == [(label, "external", href, (1, len(label) + 1))] → [('**参照先**', ...mat', (1, 8))] == [('**参照先**', ...mat', (1, 8))]
L2696 "".join(text for _, text in link_label_projection(label)[0]) == "参照先" → '\u53c2\u7167\u5148' == '\u53c2\u7167\u5148'
L2691 body_inline(raw) == [(outer, plain)] → [('span', '[=...est/format)')] == [('span', '[=...est/format)')]
L2692 list(visual_inline(raw)) == [("link" if outer == "span" else f"link_{outer}", label, href)] → [('link', '==...test/format')] == [('link', '==...test/format')]
L2693 source_blocks(raw) == [("p", [(outer, plain)], raw)] → [('p', [('spa...est/format)')] == [('p', [('spa...est/format)')]
L2694 display_offset(raw, len(raw)) == len(plain) → 38 == 38
L2695 list(reader_ranges(plain, [], external_href)) == [(label, "external", href, (1, len(label) + 1))] → [('==参照先==', ...mat', (1, 8))] == [('==参照先==', ...mat', (1, 8))]
L2696 "".join(text for _, text in link_label_projection(label)[0]) == "参照先" → '\u53c2\u7167\u5148' == '\u53c2\u7167\u5148'
L2691 body_inline(raw) == [(outer, plain)] → [('span', '[=...est/format)')] == [('span', '[=...est/format)')]
L2692 list(visual_inline(raw)) == [("link" if outer == "span" else f"link_{outer}", label, href)] → [('link', '==...test/format')] == [('link', '==...test/format')]
L2693 source_blocks(raw) == [("p", [(outer, plain)], raw)] → [('p', [('spa...est/format)')] == [('p', [('spa...est/format)')]
L2694 display_offset(raw, len(raw)) == len(plain) → 42 == 42
L2695 list(reader_ranges(plain, [], external_href)) == [(label, "external", href, (1, len(label) + 1))] → [('==**参照先**=...at', (1, 12))] == [('==**参照先**=...at', (1, 12))]
L2696 "".join(text for _, text in link_label_projection(label)[0]) == "参照先" → '\u53c2\u7167\u5148' == '\u53c2\u7167\u5148'
L2691 body_inline(raw) == [(outer, plain)] → [('strong', '...est/format)')] == [('strong', '...est/format)')]
L2692 list(visual_inline(raw)) == [("link" if outer == "span" else f"link_{outer}", label, href)] → [('link_stron...test/format')] == [('link_stron...test/format')]
L2693 source_blocks(raw) == [("p", [(outer, plain)], raw)] → [('p', [('str...t/format)**')] == [('p', [('str...t/format)**')]
L2694 display_offset(raw, len(raw)) == len(plain) → 34 == 34
L2695 list(reader_ranges(plain, [], external_href)) == [(label, "external", href, (1, len(label) + 1))] → [('参照先', 'ext...mat', (1, 4))] == [('参照先', 'ext...mat', (1, 4))]
L2696 "".join(text for _, text in link_label_projection(label)[0]) == "参照先" → '\u53c2\u7167\u5148' == '\u53c2\u7167\u5148'
L2691 body_inline(raw) == [(outer, plain)] → [('mark', '[参...est/format)')] == [('mark', '[参...est/format)')]
L2692 list(visual_inline(raw)) == [("link" if outer == "span" else f"link_{outer}", label, href)] → [('link_mark'...test/format')] == [('link_mark'...test/format')]
L2693 source_blocks(raw) == [("p", [(outer, plain)], raw)] → [('p', [('mar...t/format)==')] == [('p', [('mar...t/format)==')]
L2694 display_offset(raw, len(raw)) == len(plain) → 34 == 34
L2695 list(reader_ranges(plain, [], external_href)) == [(label, "external", href, (1, len(label) + 1))] → [('参照先', 'ext...mat', (1, 4))] == [('参照先', 'ext...mat', (1, 4))]
L2696 "".join(text for _, text in link_label_projection(label)[0]) == "参照先" → '\u53c2\u7167\u5148' == '\u53c2\u7167\u5148'
L2691 body_inline(raw) == [(outer, plain)] → [('strong_mar...est/format)')] == [('strong_mar...est/format)')]
L2692 list(visual_inline(raw)) == [("link" if outer == "span" else f"link_{outer}", label, href)] → [('link_stron...test/format')] == [('link_stron...test/format')]
L2693 source_blocks(raw) == [("p", [(outer, plain)], raw)] → [('p', [('str...format)==**')] == [('p', [('str...format)==**')]
L2694 display_offset(raw, len(raw)) == len(plain) → 34 == 34
L2695 list(reader_ranges(plain, [], external_href)) == [(label, "external", href, (1, len(label) + 1))] → [('参照先', 'ext...mat', (1, 4))] == [('参照先', 'ext...mat', (1, 4))]
L2696 "".join(text for _, text in link_label_projection(label)[0]) == "参照先" → '\u53c2\u7167\u5148' == '\u53c2\u7167\u5148'
L2697 combined_markup("span", "span") == "span" → 'span' == 'span'
L2698 combined_markup("strong", "span") == combined_markup("strong", "strong") == "strong" → 'strong' == 'strong'
L2699 combined_markup("mark", "mark") == "mark" → 'mark' == 'mark'
L2700 combined_markup("mark", "strong") == combined_markup("strong_mark", "strong") == "strong_mark" → 'strong_mark' == 'strong_mark'
L2701 combined_markup("strong", "code") == "code" → 'code' == 'code'
L2702 link_label_projection("**参照先**", (3, 4)) == ([("strong", "参照先")], (1, 2)) → ([('strong', '参照先')], (1, 2)) == ([('strong', '参照先')], (1, 2))
L2703 link_label_projection("**参照先**", (0, 2))[1] is None → None is None
L2704 link_label_projection("**参照先**", (2, 5))[1] == (0, 3) → (0, 3) == (0, 3)
L2706 list(reader_ranges(attach, ["資料.xlsx"], external_href)) == [
        ("==**資料**==", "attachment", "資料.xlsx", (1, 11))
    ] → [('==**資料**==...sx', (1, 11))] == [('==**資料**==...sx', (1, 11))]
L2709 list(reader_ranges(attach, [], external_href)) == [(attach, None, None, (0, len(attach)))] → [('[==**資料**=...one, (0, 23))] == [('[==**資料**=...one, (0, 23))]
L2711 body_inline(sentence) == [("span", sentence)] → [('span', '前[..../資料.xlsx)後')] == [('span', '前[..../資料.xlsx)後')]
L2713 span == (len(sentence) - 1, len(sentence)) → (24, 25) == (24, 25)
L2714 structured_quote(sentence, attach, "p") == (1, len(sentence) - 1) → (1, 24) == (1, 24)
L2716 all(not kind.startswith("link") for kind, _, _ in visual_inline(raw)) → True
L2716 all(not kind.startswith("link") for kind, _, _ in visual_inline(raw)) → True
L2716 all(not kind.startswith("link") for kind, _, _ in visual_inline(raw)) → True
L2716 all(not kind.startswith("link") for kind, _, _ in visual_inline(raw)) → True
L2717 list(visual_inline("前[参照先](" + href + ")後")) == [
        ("span", "前", None),
        ("link", "参照先", href),
        ("span", "後", None),
    ] → [('span', '前'...', '後', None)] == [('span', '前'...', '後', None)]
L2722 list(visual_inline("前 **[参照先](" + href + ") 後**")) == [
        ("span", "前 ", None),
        ("link_strong", "参照先", href),
        ("strong", " 後", None),
    ] → [('span', '前 ..., ' 後', None)] == [('span', '前 ..., ' 後', None)]
L15 path.is_relative_to(FRONT.resolve()) and path.is_file() → (True and True)
L2783 renderer("span", external, doc, False, (1, len("**参照先**") + 1)) → True
L2784 (
        "open",
        "a",
        {"href": href, "target": "_blank", "rel": "noopener noreferrer", "data_reader_quote": True},
    ) in calls → ('open', 'a', {'href': 'https://example.test/format', 'target': '_blank', 'rel': 'noopener noreferrer', 'data_reader_quote': True}) in [('open', 'a', {'href': 'https://example.test/format', 'target': '_blank', 'rel': 'noopener noreferrer', 'data_reader_quote': True}), ('evidence', [('strong', '参照先')], None), ('close', 'a')]
L2789 ("evidence", [("strong", "参照先")], None) in calls → ('evidence', [('strong', '参照先')], None) in [('open', 'a', {'href': 'https://example.test/format', 'target': '_blank', 'rel': 'noopener noreferrer', 'data_reader_quote': True}), ('evidence', [('strong', '参照先')], None), ('close', 'a')]
L2791 renderer("span", external, doc, False, (3, 4)) → True
L2792 ("evidence", [("strong", "参照先")], (0, 1)) in calls → ('evidence', [('strong', '参照先')], (0, 1)) in [('open', 'a', {'href': 'https://example.test/format', 'target': '_blank', 'rel': 'noopener noreferrer'}), ('evidence', [('strong', '参照先')], (0, 1)), ('close', 'a')]
L2794 renderer("strong_mark", attach, doc, False) → True
L2795 calls[0][0:2] == ("open", "strong") → ('open', 'strong') == ('open', 'strong')
L2796 calls[1][0:2] == ("open", "mark") → ('open', 'mark') == ('open', 'mark')
L2797 ("attachment", "資料.xlsx", "version", "資料", False) in calls → ('attachment', '資料.xlsx', 'version', '資料', False) in [('open', 'strong', {}), ('open', 'mark', {}), ('attachment', '資料.xlsx', 'version', '資料', False), ('evidence', [('strong_mark', '資料')], None), ('close', 'mark'), ('close', 'strong')]
L2798 ("evidence", [("strong_mark", "資料")], None) in calls → ('evidence', [('strong_mark', '資料')], None) in [('open', 'strong', {}), ('open', 'mark', {}), ('attachment', '資料.xlsx', 'version', '資料', False), ('evidence', [('strong_mark', '資料')], None), ('close', 'mark'), ('close', 'strong')]
L2759 args == ("document", "資料.xlsx", True, "version") → ('document', ...ue, 'version') == ('document', ...ue, 'version')
L2800 renderer("span", attach, doc, True) → True
L2801 ("work", "資料") in calls → ('work', '資料') in [('work', '資料'), ('evidence', [('strong_mark', '資料')], None)]
L2803 not renderer("code", external, doc, False) → not False
L2804 not renderer("span", "[危険](javascript:alert)", doc, False) → not False
L2805 not renderer("span", attach, doc | {"attachments": []}, False) → not False
L2806 calls == [] → [] == []
L2809 entry.count('require("./flows/formatted_link196.cjs")') == 1 → 1 == 1
L2818 f"[{marker}]" in flow → '[formatted-link-draft-roundtrip]' in 'const assert=require("node:assert/strict"),fs=require("node:fs/promises");\nconst {workbookFixture}=require("../markd...)await readingContext.close();await context.close()}\n    }\n    return seen;\n  }finally{await fixture.close()}\n};\n'
L2818 f"[{marker}]" in flow → '[formatted-link-publication]' in 'const assert=require("node:assert/strict"),fs=require("node:fs/promises");\nconst {workbookFixture}=require("../markd...)await readingContext.close();await context.close()}\n    }\n    return seen;\n  }finally{await fixture.close()}\n};\n'
L2818 f"[{marker}]" in flow → '[formatted-link-quote]' in 'const assert=require("node:assert/strict"),fs=require("node:fs/promises");\nconst {workbookFixture}=require("../markd...)await readingContext.close();await context.close()}\n    }\n    return seen;\n  }finally{await fixture.close()}\n};\n'
L2818 f"[{marker}]" in flow → '[formatted-link-safety]' in 'const assert=require("node:assert/strict"),fs=require("node:fs/promises");\nconst {workbookFixture}=require("../markd...)await readingContext.close();await context.close()}\n    }\n    return seen;\n  }finally{await fixture.close()}\n};\n'
L2818 f"[{marker}]" in flow → '[formatted-link-same-file]' in 'const assert=require("node:assert/strict"),fs=require("node:fs/promises");\nconst {workbookFixture}=require("../markd...)await readingContext.close();await context.close()}\n    }\n    return seen;\n  }finally{await fixture.close()}\n};\n'
L2818 f"[{marker}]" in flow → '[formatted-link-revoked]' in 'const assert=require("node:assert/strict"),fs=require("node:fs/promises");\nconst {workbookFixture}=require("../markd...)await readingContext.close();await context.close()}\n    }\n    return seen;\n  }finally{await fixture.close()}\n};\n'
```
