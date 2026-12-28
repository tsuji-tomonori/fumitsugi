# 保存前のプレビューは引継ぎ・取込み・追加から選んだ添付にだけMarkdownのリンクを結び付ける。

検査項目 `tests/architecture/test_markdown_intake.py::test_intake_preview_attachment_names`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L127 names == ["手順.pdf", "精算表.xlsx", "補足.md"] → ['手順.pdf', '精...lsx', '補足.md'] == ['手順.pdf', '精...lsx', '補足.md']
L128 [name for _, kind, name, _ in reader_ranges(text, names) if kind == "attachment"] == names → ['手順.pdf', '精...lsx', '補足.md'] == ['手順.pdf', '精...lsx', '補足.md']
L130 [name for _, kind, name, _ in reader_ranges(text, unchecked) if kind == "attachment"] == [
        "手順.pdf",
        "補足.md",
    ] → ['手順.pdf', '補足.md'] == ['手順.pdf', '補足.md']
L134 missing_links(text, unchecked) == [("精算表.xlsx", "リンク先の添付を追加してください。")] → [('精算表.xlsx',...付を追加してください。')] == [('精算表.xlsx',...付を追加してください。')]
```
