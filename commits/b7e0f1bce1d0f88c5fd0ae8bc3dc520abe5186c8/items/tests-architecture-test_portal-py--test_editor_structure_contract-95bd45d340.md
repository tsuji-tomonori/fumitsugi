# 編集の見出し・リスト・表の追加行と未対応原文を損なわず、PCと狭幅のIME取消・再保存をブラウザーで実行する。

検査項目 `tests/architecture/test_portal.py::test_editor_structure_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
L2223 nodes[1][0] == tag → 'h3' == 'h3'
L2224 "\n".join(raw for _, raw, _ in nodes) == source → '## \u6982\u8...4\u6ce8\u8a18' == '## \u6982\u8...4\u6ce8\u8a18'
L2225 nodes[-2:] == [
            ("raw", "```settings\n## 設定用見出し\nvalue = [1,2]\n```", None),
            ("raw", "> 変更しない注記", None),
        ] → [('raw', '```...しない注記', None)] == [('raw', '```...しない注記', None)]
L2223 nodes[1][0] == tag → 'list' == 'list'
L2224 "\n".join(raw for _, raw, _ in nodes) == source → '## \u6982\u8...4\u6ce8\u8a18' == '## \u6982\u8...4\u6ce8\u8a18'
L2225 nodes[-2:] == [
            ("raw", "```settings\n## 設定用見出し\nvalue = [1,2]\n```", None),
            ("raw", "> 変更しない注記", None),
        ] → [('raw', '```...しない注記', None)] == [('raw', '```...しない注記', None)]
L2223 nodes[1][0] == tag → 'list' == 'list'
L2224 "\n".join(raw for _, raw, _ in nodes) == source → '## \u6982\u8...4\u6ce8\u8a18' == '## \u6982\u8...4\u6ce8\u8a18'
L2225 nodes[-2:] == [
            ("raw", "```settings\n## 設定用見出し\nvalue = [1,2]\n```", None),
            ("raw", "> 変更しない注記", None),
        ] → [('raw', '```...しない注記', None)] == [('raw', '```...しない注記', None)]
L2223 nodes[1][0] == tag → 'h2' == 'h2'
L2224 "\n".join(raw for _, raw, _ in nodes) == source → '## \u6982\u8...4\u6ce8\u8a18' == '## \u6982\u8...4\u6ce8\u8a18'
L2225 nodes[-2:] == [
            ("raw", "```settings\n## 設定用見出し\nvalue = [1,2]\n```", None),
            ("raw", "> 変更しない注記", None),
        ] → [('raw', '```...しない注記', None)] == [('raw', '```...しない注記', None)]
L2223 nodes[1][0] == tag → 'p' == 'p'
L2224 "\n".join(raw for _, raw, _ in nodes) == source → '## \u6982\u8...4\u6ce8\u8a18' == '## \u6982\u8...4\u6ce8\u8a18'
L2225 nodes[-2:] == [
            ("raw", "```settings\n## 設定用見出し\nvalue = [1,2]\n```", None),
            ("raw", "> 変更しない注記", None),
        ] → [('raw', '```...しない注記', None)] == [('raw', '```...しない注記', None)]
L2233 table[0] == "table" → 'table' == 'table'
L2234 table[2][1][-1] == (["", ""] if row == "|||" else ["交通費", "領収書"]) → ['', ''] == ['', '']
L2235 "\n".join(raw for _, raw, _ in items) == source → '## \u6982\u8...4\u6ce8\u8a18' == '## \u6982\u8...4\u6ce8\u8a18'
L2237 section["heading"] == "概要" → '\u6982\u8981' == '\u6982\u8981'
L2238 [kind for kind, _ in blocks(section["text"])] == ["p", "table", "pre", "p"] → ['p', 'table', 'pre', 'p'] == ['p', 'table', 'pre', 'p']
L2233 table[0] == "table" → 'table' == 'table'
L2234 table[2][1][-1] == (["", ""] if row == "|||" else ["交通費", "領収書"]) → ['交通費', '領収書'] == ['交通費', '領収書']
L2235 "\n".join(raw for _, raw, _ in items) == source → '## \u6982\u8...4\u6ce8\u8a18' == '## \u6982\u8...4\u6ce8\u8a18'
L2237 section["heading"] == "概要" → '\u6982\u8981' == '\u6982\u8981'
L2238 [kind for kind, _ in blocks(section["text"])] == ["p", "table", "pre", "p"] → ['p', 'table', 'pre', 'p'] == ['p', 'table', 'pre', 'p']
L2241 entry.count('require("./flows/editor_structure145.cjs")') == 1 → 1 == 1
L2242 'Input.imeSetComposition",{text:"",selectionStart:0,selectionEnd:0}' in scenario → 'Input.imeSetComposition",{text:"",selectionStart:0,selectionEnd:0}' in 'const assert=require("node:assert/strict");\nconst fs=require("node:fs");\nconst path=require("node:path");\nconst {c...ations.json"),JSON.stringify(observations,null,2));\n    return observations;\n  }finally{await fixture.close()}\n};\n'
L2243 "変換を取り消して選択前の原文を保持する" in scenario → '変換を取り消して選択前の原文を保持する' in 'const assert=require("node:assert/strict");\nconst fs=require("node:fs");\nconst path=require("node:path");\nconst {c...ations.json"),JSON.stringify(observations,null,2));\n    return observations;\n  }finally{await fixture.close()}\n};\n'
L2244 "[1280,390]" in scenario → '[1280,390]' in 'const assert=require("node:assert/strict");\nconst fs=require("node:fs");\nconst path=require("node:path");\nconst {c...ations.json"),JSON.stringify(observations,null,2));\n    return observations;\n  }finally{await fixture.close()}\n};\n'
````
