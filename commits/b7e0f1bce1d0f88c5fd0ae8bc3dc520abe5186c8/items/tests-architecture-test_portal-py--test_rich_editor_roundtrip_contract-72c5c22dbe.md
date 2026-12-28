# 空の節から書き始めても、見出し・リスト・表・強調・対応外の記法と相対リンクを原文に残す。

検査項目 `tests/architecture/test_portal.py::test_rich_editor_roundtrip_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

``````text
L2037 blank == [("h2", "## 概要", "概要"), ("blank", "", None)] → [('h2', '## 概...k', '', None)] == [('h2', '## 概...k', '', None)]
L2038 blocks("## 概要\n") == [("h3", [("span", "概要")])] → [('h3', [('span', '概要')])] == [('h3', [('span', '概要')])]
L2040 "\n".join(raw for _, raw, _ in entries) == source → '## \u7cbe\u7...\u66f8.xlsx>)' == '## \u7cbe\u7...\u66f8.xlsx>)'
L2041 [tag for tag, _, _ in entries] == ["h2", "p", "h3", "list", "list", "blank", "table", "raw", "raw", "p"] → ['h2', 'p', '... 'blank', ...] == ['h2', 'p', '... 'blank', ...]
L2042 inline("**==重要==**、==目印==") == [("strong_mark", "重要"), ("span", "、"), ("mark", "目印")] → [('strong_mar...'mark', '目印')] == [('strong_mar...'mark', '目印')]
L2043 [kind for kind, _ in blocks(source)] == ["h3", "p", "h4", "ol", "table", "pre", "p", "p"] → ['h3', 'p', '...', 'pre', ...] == ['h3', 'p', '...', 'pre', ...]
L2045 link == "[精算票](<./旅費 精算書.xlsx>)" → '[\u7cbe\u7b9...\u66f8.xlsx>)' == '[\u7cbe\u7b9...\u66f8.xlsx>)'
L2046 list(visual_inline(link)) == [("link", "精算票", "./旅費 精算書.xlsx")] → [('link', '精算...旅費 精算書.xlsx')] == [('link', '精算...旅費 精算書.xlsx')]
L2053 inline_link(label, url) is None → None is None
L2053 inline_link(label, url) is None → None is None
L2053 inline_link(label, url) is None → None is None
L2053 inline_link(label, url) is None → None is None
L2054 list(visual_inline("[別の文書](../ファイル)")) == [("span", "[別の文書](../ファイル)", None)] → [('span', '[別...ファイル)', None)] == [('span', '[別...ファイル)', None)]
L2062 sections(document) == [
            {"heading": "最初", "text": "本文\n" + fence},
            {"heading": "次の節", "text": "次の本文"},
        ] → [{'heading': ...ext': '次の本文'}] == [{'heading': ...ext': '次の本文'}]
L2066 blocks(sections(document)[0]["text"])[1] == ("pre", [("span", fence)]) → ('pre', [('sp...[1,2]\n```')]) == ('pre', [('sp...[1,2]\n```')])
L2062 sections(document) == [
            {"heading": "最初", "text": "本文\n" + fence},
            {"heading": "次の節", "text": "次の本文"},
        ] → [{'heading': ...ext': '次の本文'}] == [{'heading': ...ext': '次の本文'}]
L2066 blocks(sections(document)[0]["text"])[1] == ("pre", [("span", fence)]) → ('pre', [('sp...部見出し\n~~~~')]) == ('pre', [('sp...部見出し\n~~~~')])
L2062 sections(document) == [
            {"heading": "最初", "text": "本文\n" + fence},
            {"heading": "次の節", "text": "次の本文"},
        ] → [{'heading': ...ext': '次の本文'}] == [{'heading': ...ext': '次の本文'}]
L2066 blocks(sections(document)[0]["text"])[1] == ("pre", [("span", fence)]) → ('pre', [('sp...見出し\n`````')]) == ('pre', [('sp...見出し\n`````')])
L2073 sections("## 節\n" + body) == [{"heading": "節", "text": body}] → [{'heading': ...n## 未閉鎖\n本文'}] == [{'heading': ...n## 未閉鎖\n本文'}]
L2074 blocks(body)[1] == ("pre", [("span", unclosed)]) → ('pre', [('sp...## 未閉鎖\n本文')]) == ('pre', [('sp...## 未閉鎖\n本文')])
L2073 sections("## 節\n" + body) == [{"heading": "節", "text": body}] → [{'heading': ...n## 未閉鎖\n本文'}] == [{'heading': ...n## 未閉鎖\n本文'}]
L2074 blocks(body)[1] == ("pre", [("span", unclosed)]) → ('pre', [('sp...## 未閉鎖\n本文')]) == ('pre', [('sp...## 未閉鎖\n本文')])
L2073 sections("## 節\n" + body) == [{"heading": "節", "text": body}] → [{'heading': ...n## 未閉鎖\n本文'}] == [{'heading': ...n## 未閉鎖\n本文'}]
L2074 blocks(body)[1] == ("pre", [("span", unclosed)]) → ('pre', [('sp...## 未閉鎖\n本文')]) == ('pre', [('sp...## 未閉鎖\n本文')])
``````
