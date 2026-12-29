# 表のセルと原文を保ち、不正な区切りや列数のずれ、HTMLは文字として表示する。

検査項目 `tests/architecture/test_portal.py::test_editor_table_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2011 "## " + section["heading"] + "\n" + section["text"] == source → '## \u6848\u5...u306a|\u5217|' == '## \u6848\u5...u306a|\u5217|'
L2013 table[0] == "table" and len(table[1]) == 3 → ('table' == 'table'
L2014 table[1][1] == [[("strong", "確認")], [("span", "A|B")]] → [[('strong', ...pan', 'A|B')]] == [[('strong', ...pan', 'A|B')]]
L2015 table[1][2][0] == [("span", "<b>")] → [('span', '<b>')] == [('span', '<b>')]
L2016 other == ("p", [("span", "|余分|な|列|")]) → ('p', [('span', '|余分|な|列|')]) == ('p', [('span', '|余分|な|列|')])
L2017 all(tag == "p" for tag, _ in blocks("|列|\n|--|\n|値|")) → True
```
