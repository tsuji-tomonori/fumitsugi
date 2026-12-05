# 保存用の節と表示要素を分離し、見出し・タイトルの入力エラーとプレビューの無害な表示を確かめる。

検査項目 `tests/architecture/test_portal.py::test_editor_preview_contract`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L138 validate_title(" 題名 ", limit) == "題名" → '\u984c\u540d' == '\u984c\u540d'
期待した例外 ValueError → 文書名は1〜200文字で入力してください。
期待した例外 ValueError → 文書名は1〜200文字で入力してください。
期待した例外 ValueError → 各節に見出しと本文を入力してください。
L145 blocks(old["text"]) == [("p", [("span", "本文")])] → [('p', [('span', '本文')])] == [('p', [('span', '本文')])]
L146 blocks(new["text"]) == [
        ("ul", [[("strong", "確認"), ("span", "と"), ("code", "実行")]]),
        ("p", [("span", "<img src=x>")]),
    ] → [('ul', [[('s...mg src=x>')])] == [('ul', [[('s...mg src=x>')])]
```
