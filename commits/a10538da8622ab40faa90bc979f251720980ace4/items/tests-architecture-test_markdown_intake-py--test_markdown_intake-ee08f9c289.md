# 取り込み先を確認してMarkdownと添付を選び、保存前に文書名・節・同梱した添付と同名を含むファイルごとのエラーを確認できる。

検査項目 `tests/architecture/test_markdown_intake.py::test_markdown_intake`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L26 title == "国内出張ガイド" → '\u56fd\u5185...c\u30a4\u30c9' == '\u56fd\u5185...c\u30a4\u30c9'
L28 [entry["heading"] for entry in parsed] == ["概要", "添付"] → ['概要', '添付'] == ['概要', '添付']
L29 "|確認|経理|" in parsed[1]["text"] → '|確認|経理|' in '|手順|担当|\n|---|---|\n|確認|経理|\n[取得](<添付/旅費 精算書.xlsx>)と`[扱わない](記事内の例.xlsx)`\n~~~md\n[引用した形式](例.xlsx)\n~~~'
L30 Revision(title=title, sections=parsed, expected=0).title == title → '\u56fd\u5185...c\u30a4\u30c9' == '\u56fd\u5185...c\u30a4\u30c9'
L32 missing_links(body, []) == [("添付/" + name, "リンク先の添付を追加してください。")] → [('添付/旅費 精算書....付を追加してください。')] == [('添付/旅費 精算書....付を追加してください。')]
L33 not missing_links(body, [name]) → not []
L34 len(missing_links(body + "\n[別](./別用途/旅費%20精算書.xlsx)", [name])) == 2 → 2 == 2
L35 list(reader_ranges("[取得](<./添付/旅費 精算書.xlsx>)", [name])) == [
        ("取得", "attachment", name, (1, 3))
    ] → [('取得', 'atta...lsx', (1, 3))] == [('取得', 'atta...lsx', (1, 3))]
L43 list(reader_ranges(text, [name])) == [(text, None, None, (0, len(text)))] → [('[例](https:...one, (0, 42))] == [('[例](https:...one, (0, 42))]
L43 list(reader_ranges(text, [name])) == [(text, None, None, (0, len(text)))] → [('[例](../旅費%...one, (0, 21))] == [('[例](../旅費%...one, (0, 21))]
L43 list(reader_ranges(text, [name])) == [(text, None, None, (0, len(text)))] → [('`[例](旅費%20...one, (0, 20))] == [('`[例](旅費%20...one, (0, 20))]
L44 check_files([("出張.md", 500), (name, 525000)], limits) == [] → [] == []
L46 [(problem.name, problem.index) for problem in oversized] == [(name, 1)] → [('旅費 精算書.xlsx', 1)] == [('旅費 精算書.xlsx', 1)]
L48 [(problem.name, problem.index) for problem in total] == [("添付", None)] → [('添付', None)] == [('添付', None)]
L50 [(problem.name, problem.index) for problem in duplicates] == [("A.xlsx", 2), ("a.xlsx", 3)] → [('A.xlsx', 2), ('a.xlsx', 3)] == [('A.xlsx', 2), ('a.xlsx', 3)]
L53 check_files([("出張.md", md_limit)], limits) == [] → [] == []
L55 (long_md.name, long_md.index) == ("出張.md", 0) → ('出張.md', 0) == ('出張.md', 0)
L56 "Markdownが大きすぎます" in long_md.message → 'Markdownが大きすぎます' in 'Markdownが大きすぎます（92,432バイトまで）。'
L58 (invalid_name.name, invalid_name.index, invalid_name.message) == (
        "..",
        1,
        "ファイル名を変更してください。",
    ) → ('..', 1, 'ファイル名を変更してください。') == ('..', 1, 'ファイル名を変更してください。')
L64 (missing_md.name, missing_md.index) == ("Markdown", None) → ('Markdown', None) == ('Markdown', None)
L66 [(problem.name, problem.index, problem.message) for problem in multiple_md] == [
        ("出張.md", 0, ".mdファイルを1件だけ選んでください。"),
        ("精算.md", 1, ".mdファイルを1件だけ選んでください。"),
    ] → [('出張.md', 0,...件だけ選んでください。')] == [('出張.md', 0,...件だけ選んでください。')]
L71 check_files(permitted, limits) == [] → [] == []
L73 (over_count.name, over_count.index) == ("最後.xlsx", limits["attachments"] + 1) → ('最後.xlsx', 6) == ('最後.xlsx', 6)
L74 "添付は" in over_count.message → '添付は' in '添付は5件以内です。'
期待した例外 ValueError → Markdownの先頭に「# 文書名」を入力してください。
期待した例外 ValueError → Markdownの先頭に「# 文書名」を入力してください。
期待した例外 ValueError → Markdownの先頭に「# 文書名」を入力してください。
L80 outline("# " + title + "\n## 見出し\n内容", sections, limits)[0] == title → '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
期待した例外 ValueError → 文書名は1〜200文字で入力してください。
L84 len(sections(outline("# 出張\n" + sections_at_limit, sections, limits)[1])) == limits["sections"] → 50 == 50
期待した例外 ValueError → 本文は50節以内です。
L88 sections(outline("# 出張\n## " + heading + "\n内容", sections, limits)[1])[0]["heading"] == heading → '\u5b57\u5b57...7\u5b57\u5b57' == '\u5b57\u5b57...7\u5b57\u5b57'
期待した例外 ValueError → 見出しは200文字以内です。
期待した例外 ValueError → 各節の本文は8000文字以内です。
期待した例外 ValueError → 本文は50,000バイト以内です。
L100 list(reader_ranges(invalid_link, ["資料.xlsx"])) == [(invalid_link, None, None, (0, len(invalid_link)))] → [('[資料](<./%F...one, (0, 18))] == [('[資料](<./%F...one, (0, 18))]
```
