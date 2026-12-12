# 表のセルと原文を保ち、不正な区切りや列数のずれ、HTMLは文字として表示する。

検査項目 `tests/architecture/test_portal.py::test_editor_table_contract`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L158 "## " + section["heading"] + "\n" + section["text"] == source → '## \u6848\u5...u306a|\u5217|' == '## \u6848\u5...u306a|\u5217|'
L160 table[0] == "table" and len(table[1]) == 3 → ('table' == 'table'
L161 table[1][1] == [[("strong", "確認")], [("span", "A|B")]] → [[('strong', ...pan', 'A|B')]] == [[('strong', ...pan', 'A|B')]]
L162 table[1][2][0] == [("span", "<b>")] → [('span', '<b>')] == [('span', '<b>')]
L163 other == ("p", [("span", "|余分|な|列|")]) → ('p', [('span', '|余分|な|列|')]) == ('p', [('span', '|余分|な|列|')])
L164 all(tag == "p" for tag, _ in blocks("|列|\n|--|\n|値|")) → True
```
