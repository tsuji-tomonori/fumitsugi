# 受入項目の全収集・正しい対応・同じSHAの目次を、別版・余分・不正画像・CLIでも拒否確認する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_item_evidence_cli_independent_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
L9678 "2 件" in capsys.readouterr().out → '2 件' in '受入証跡の先行照合: 2 件\n'
L9683 "/commit/" + "a" * 40 in index and "/actions/runs/42" in index → (('/commit/' + ('a' * 40)) in '# 受入条件別の証跡\n\n検証コミット [aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa](https://github.com/fixture/repository/commit/aaaaaaaa..._plain-26c10c459c.md)\n- [公開文書](items/browser-document-62d4ea540f.md)\n- [別工程](items/browser-unlinked-c6305b48e7.md)\n' and '/actions/runs/42' in '# 受入条件別の証跡\n\n検証コミット [aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa](https://github.com/fixture/repository/
L9684 len(list((out / "items").glob("*.md"))) == 4 → 4 == 4
L9685 "関連するHTTP検査" not in (out / "items" / evidence.item_name("browser-unlinked")).read_text() → '関連するHTTP検査' not in '# 別工程\n\n![...inked.png)\n'
L9686 "関連する実ブラウザー" not in (out / "items" / evidence.item_name(plain)).read_text() → '関連する実ブラウザー' not in '# 純粋検査\n\n検...t = 2\n```\n'
L9687 evidence.block("text", "a" + "`" * 4).startswith("`" * 5 + "text\n") → True
L9688 evidence.item_name("日本語/a") != evidence.item_name("日本語?a") → '----a-8fac89aa51.md' != '----a-210dcd4da5.md'
期待した例外 ValueError → 証跡の目次が一致しません。
期待した例外 ValueError → 実行結果のない項目があります。['extra.md']
期待した例外 ValueError → 未対応・重複・未成功の検査です。tests/test_demo.py::test_plain
期待した例外 ValueError → 未対応・重複・未成功の検査です。tests/test_demo.py::test_plain
期待した例外 ValueError → 未対応・重複・未成功の検査です。tests/test_demo.py::test_plain
期待した例外 ValueError → 未対応・重複・未成功の検査です。tests/test_api.py::test_portal_journey
期待した例外 ValueError → 未実行の受入条件があります。['missing']
期待した例外 ValueError → 操作と画面の対応がありません。
期待した例外 ValueError → 操作と画面の対応がありません。
期待した例外 ValueError → 操作と画面の対応に未登録か重複があります。tests/test_api.py::test_portal_journey
期待した例外 ValueError → 操作と画面の対応に未登録か重複があります。tests/test_api.py::test_portal_journey
期待した例外 ValueError → 操作と画面の対応に未登録か重複があります。tests/test_api.py::test_portal_journey
期待した例外 ValueError → 操作と画面の対応に未登録か重複があります。missing
期待した例外 ValueError → 操作と画面の対応に未登録か重複があります。tests/test_api.py::test_portal_journey
期待した例外 ValueError → BAD
````
