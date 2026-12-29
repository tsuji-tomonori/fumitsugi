# 二つの担当を全件収集・受入と再照合し、未実行、分母の増減・二重実行、計測と合成テンプレートの改変を拒否する。

検査項目 `tests/architecture/test_difference.py::test_difference_execution`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L181 jobs["references"]["outputs"]["parts_path"] == "${{ steps.difference.outputs.parts_path }}" → '${{ steps.di...parts_path }}' == '${{ steps.di...parts_path }}'
L183 download == {
        "pattern": "architecture-${{ github.run_attempt }}-*",
        "path": "${{ runner.temp }}/${{ needs.references.outputs.parts_path }}",
        "digest-mismatch": "error",
    } → {'pattern': '...tch': 'error'} == {'pattern': '...tch': 'error'}
期待した例外 ValueError → 未登録の分割です。
L215 args == ["--ignore=" + p for p in sorted(set(diff.SUITE) - set(names))] → ['--ignore=te...uard.py', ...] == ['--ignore=te...uard.py', ...]
L216 all("--ignore=" + p not in args for p in names) → True
期待した例外 ValueError → 独立計測がありません。
期待した例外 ValueError → 実行ファイルの欠落、重複または誤分割があります。
期待した例外 ValueError → 実行結果に失敗・未実行・識別不能があります。
L215 args == ["--ignore=" + p for p in sorted(set(diff.SUITE) - set(names))] → ['--ignore=te.../test_api.py'] == ['--ignore=te.../test_api.py']
L216 all("--ignore=" + p not in args for p in names) → True
期待した例外 ValueError → 独立計測がありません。
期待した例外 ValueError → 実行ファイルの欠落、重複または誤分割があります。
期待した例外 ValueError → 実行結果に失敗・未実行・識別不能があります。
L244 template.read_text() == "合成原本" and len(data["rows"]) == 2 → ('\u5408\u6210\u539f\u672c' == '\u5408\u6210\u539f\u672c'
L245 (build / "provenance-coverage.impact").read_text() == "行と分岐impact" → '\u884c\u3068...6\u5c90impact' == '\u884c\u3068...6\u5c90impact'
期待した例外 ValueError → 全件収集と分割実行の検査が一致しません。
期待した例外 ValueError → 担当、実行元または独立計測の記録が不正です。
期待した例外 ValueError → 担当、実行元または独立計測の記録が不正です。
期待した例外 ValueError → 担当、実行元または独立計測の記録が不正です。
期待した例外 ValueError → 担当、実行元または独立計測の記録が不正です。
期待した例外 ValueError → 担当、実行元または独立計測の記録が不正です。
期待した例外 ValueError → 担当、実行元または独立計測の記録が不正です。
期待した例外 ValueError → 分割結果と元の検査計画が異なります。
期待した例外 ValueError → 分割したJUnit原本と実行結果が一致しません。
L273 sha256(xml).hexdigest() == row["junit"] → 'b3598d078795...05fdc8c83f8bc' == 'b3598d078795...05fdc8c83f8bc'
期待した例外 ValueError → 分割成果物の構成が異なります。
期待した例外 ValueError → 分割したJUnit原本と実行結果が一致しません。
期待した例外 ValueError → 実行結果に失敗・未実行・識別不能があります。
期待した例外 ValueError → 分割した計測原本が一致しません。
期待した例外 ValueError → 分割成果物の構成が異なります。
期待した例外 ValueError → 分割成果物の不足・余剰があります。
期待した例外 ValueError → 分割計画の原本が一致しません。
```
