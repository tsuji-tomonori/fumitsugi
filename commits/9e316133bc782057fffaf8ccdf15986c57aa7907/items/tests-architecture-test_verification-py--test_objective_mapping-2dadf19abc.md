# すべての受入条件を利用者の要求に対応させ、孤立したケースや削除された検査を検出する。

検査項目 `tests/architecture/test_verification.py::test_objective_mapping`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L352 "閲覧承認" in (tmp_path / "objectives.md").read_text(encoding="utf-8") → '閲覧承認' in '# 要求と受入条件\n\n## PUB\n執筆者が改訂版を安全に公開できる\n\n利用者\u3000執筆者・承認者  \n前提\u3000文書と公開範囲が設定済み  \n公開\u3000承認を終えた版を読者に示す\n\n- `POST...6** 同一実行・同一依存の診断だけを採用し、総数が同じ別欠陥や旧試行の差替えを拒否する。\n  - 検査：`tests/architecture/test_static_checks.py::test_static_record`\n'
期待した例外 ValueError → 要求の対応先がありません。test_missing
期待した例外 ValueError → 受入テストが存在しません。['test_named_table_sort_filters_and_subtotal']
```
