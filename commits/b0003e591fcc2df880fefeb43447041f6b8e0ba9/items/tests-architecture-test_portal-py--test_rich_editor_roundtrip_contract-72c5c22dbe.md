# 空の節から書き始めても、見出し・リスト・表・強調・対応外の記法と相対リンクを原文に残す。

検査項目 `tests/architecture/test_portal.py::test_rich_editor_roundtrip_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L869 blank == [("h2", "## 概要", "概要"), ("blank", "", None)] → [('h2', '## 概...k', '', None)] == [('h2', '## 概...k', '', None)]
L870 blocks("## 概要\n") == [("h3", [("span", "概要")])] → [('h3', [('span', '概要')])] == [('h3', [('span', '概要')])]
L872 "\n".join(raw for _, raw, _ in entries) == source → '## \u7cbe\u7...\u66f8.xlsx>)' == '## \u7cbe\u7...\u66f8.xlsx>)'
L873 [tag for tag, _, _ in entries] == ["h2", "p", "h3", "list", "list", "blank", "table", "raw", "raw", "p"] → ['h2', 'p', '... 'blank', ...] == ['h2', 'p', '... 'blank', ...]
L874 inline("**==重要==**、==目印==") == [("strong_mark", "重要"), ("span", "、"), ("mark", "目印")] → [('strong_mar...'mark', '目印')] == [('strong_mar...'mark', '目印')]
L875 [kind for kind, _ in blocks(source)] == ["h3", "p", "h4", "ol", "table", "pre", "p", "p"] → ['h3', 'p', '...', 'pre', ...] == ['h3', 'p', '...', 'pre', ...]
L877 link == "[精算票](<./旅費 精算書.xlsx>)" → '[\u7cbe\u7b9...\u66f8.xlsx>)' == '[\u7cbe\u7b9...\u66f8.xlsx>)'
L878 list(visual_inline(link)) == [("link", "精算票", "./旅費 精算書.xlsx")] → [('link', '精算...旅費 精算書.xlsx')] == [('link', '精算...旅費 精算書.xlsx')]
L885 inline_link(label, url) is None → None is None
L885 inline_link(label, url) is None → None is None
L885 inline_link(label, url) is None → None is None
L885 inline_link(label, url) is None → None is None
L886 list(visual_inline("[別の文書](../ファイル)")) == [("span", "[別の文書](../ファイル)", None)] → [('span', '[別...ファイル)', None)] == [('span', '[別...ファイル)', None)]
```
