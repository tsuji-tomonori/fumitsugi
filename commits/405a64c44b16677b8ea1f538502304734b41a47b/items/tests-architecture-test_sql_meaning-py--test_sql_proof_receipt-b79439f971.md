# 審査者は証明した発行位置と未証明を区別し、旧SHA、誤った命題、未検査のSQLを公開前に拒否できる。

検査項目 `tests/architecture/test_sql_meaning.py::test_sql_proof_receipt`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
L133 len(scope["covered"]) + len(scope["unproved"]) == len(proof.statements()) → (5 + 27) == 32
L134 all(row["reason"] for row in scope["unproved"].values()) → True
L135 "r.version = expected" in positive.split("def query_sqlite_replaceEntry")[1] → 'r.version = expected' in ' (rows : Table) (kind key expected : Nat) (p : Payload) : Effect :=\n  ⟨(rows.filter (fun r => decide (r.kind = kind ...raseEntry rows kind key = eraseEntry rows kind key := by rfl\n#print axioms equal_postgres_eraseEntry\nend Fumitsugi\n'
L136 "r.version = expected" not in negative.split("def query_sqlite_replaceEntry")[1] → 'r.version = expected' not in ' (rows : Ta... Fumitsugi\n'
L137 "theorem equal_postgres_candidates" in positive → 'theorem equal_postgres_candidates' in '-- 物理表 entries の観測範囲。識別子は照合順を保つ番号、一覧入力は id の昇順。\nnamespace Fumitsugi\n\ninductive Readers where\n  | missing | jsonNu...raseEntry rows kind key = eraseEntry rows kind key := by rfl\n#print axioms equal_postgres_eraseEntry\nend Fumitsugi\n'
L138 all(set(values["statements"]) == set(model.SLOTS) for values in engines.values()) → True
期待した例外 ValueError → 未対応のSQL方言です。
期待した例外 ValueError → SQL・命題・実表の対応が異なります。
期待した例外 ValueError → 対象SQLの発行位置が不足しています。
期待した例外 ValueError → SQLの対象に重複があります。
期待した例外 ValueError → 信頼済みのSQL独立仕様が異なります。
期待した例外 ValueError → 実発行SQLと構文の原本が異なります。
L178 (folder / "Missing.lean").read_text() == negative → '-- \u7269\u7...d Fumitsugi\n' == '-- \u7269\u7...d Fumitsugi\n'
L179 (folder / "Translated.lean").read_text() == positive → '-- \u7269\u7...d Fumitsugi\n' == '-- \u7269\u7...d Fumitsugi\n'
L178 (folder / "Missing.lean").read_text() == negative → '-- \u7269\u7...d Fumitsugi\n' == '-- \u7269\u7...d Fumitsugi\n'
L179 (folder / "Translated.lean").read_text() == positive → '-- \u7269\u7...d Fumitsugi\n' == '-- \u7269\u7...d Fumitsugi\n'
L178 (folder / "Missing.lean").read_text() == negative → '-- \u7269\u7...d Fumitsugi\n' == '-- \u7269\u7...d Fumitsugi\n'
L179 (folder / "Translated.lean").read_text() == positive → '-- \u7269\u7...d Fumitsugi\n' == '-- \u7269\u7...d Fumitsugi\n'
L184 not outputs → not []
期待した例外 ValueError → 未来のSQL証跡です。
期待した例外 ValueError → SQL・変換器・証明の版または試行が異なります。
期待した例外 ValueError → SQL・変換器・証明の版または試行が異なります。
期待した例外 ValueError → SQL・変換器・証明の版または試行が異なります。
期待した例外 ValueError → SQL・変換器・証明の版または試行が異なります。
期待した例外 ValueError → SQL・変換器・証明の版または試行が異なります。
期待した例外 ValueError → SQL命題の公理または判定順が異なります。Fumitsugi.equal_sqlite_point
期待した例外 ValueError → SQL再検査または版条件の反例がありません。
期待した例外 ValueError → SQL再検査または版条件の反例がありません。
期待した例外 ValueError → SQL命題と変換器の負例の検査に失敗しました。
L209 "未証明" in (tmp_path / "sql-meaning.md").read_text() → '未証明' in '# 発行SQLと独立仕様の照合\n\n対象版 `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa`\u3000実行 5\u3000再生試行 2\u3000受入試行 1。\n\nQA-552、QA-553...ry rows kind key = eraseEntry rows kind key := by rfl\n#print axioms equal_postgres_eraseEntry\nend Fumitsugi\n\n```\n'
期待した例外 ValueError → SQLiteの受入原本が同版の実行と一致しません。
````
