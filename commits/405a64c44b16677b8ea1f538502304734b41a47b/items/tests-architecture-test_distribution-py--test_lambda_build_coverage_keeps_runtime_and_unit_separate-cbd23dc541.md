# Lambda配布生成は単体と固定ロックからの実ビルドを別々に判定し、未達・欠測・別の版を拒否する。

検査項目 `tests/architecture/test_distribution.py::test_lambda_build_coverage_keeps_runtime_and_unit_separate`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 配布生成の出力識別子が不足しています。
期待した例外 ValueError → 配布生成の出力識別子が不足しています。
期待した例外 ValueError → 配布生成の出力識別子が不足しています。
期待した例外 ValueError → 配布生成の出力識別子が不足しています。
期待した例外 ValueError → 配布生成の出力識別子が不足しています。
期待した例外 ValueError → 配布生成の出力識別子が不足しています。
L511 "| 単体 | C0（行） | 90 / 100 | 90.00％ | 90％ |" in rows → '| 単体 | C0（行） | 90 / 100 | 90.00％ | 90％ |' in ['## Lambda・DSQL Layer生成の専用計測', '', '[同じ版の実行明細](lambda-build-coverage.json)', '', '配布物を作るPythonだけを対象にし、単体テストと固定ロックからの実ビルドを別に判定します。', '他のパッケージやAWS上の実行とは合算しません。', ...]
L512 "| 実ビルド | C1（分岐） | 85 / 100 | 85.00％ | 85％ |" in rows → '| 実ビルド | C1（分岐） | 85 / 100 | 85.00％ | 85％ |' in ['## Lambda・DSQL Layer生成の専用計測', '', '[同じ版の実行明細](lambda-build-coverage.json)', '', '配布物を作るPythonだけを対象にし、単体テストと固定ロックからの実ビルドを別に判定します。', '他のパッケージやAWS上の実行とは合算しません。', ...]
期待した例外 ValueError → 配布生成 unit: 測定明細が不一致または閾値に未達です。
期待した例外 ValueError → 網羅率ファイル欠落: ['packages/tools/build_lambda.py']
期待した例外 ValueError → 配布生成 unit: 測定明細が不一致または閾値に未達です。
期待した例外 ValueError → 配布生成 build: 測定明細が不一致または閾値に未達です。
期待した例外 ValueError → 網羅率ファイル欠落: ['packages/tools/build_lambda.py']
期待した例外 ValueError → 配布生成 build: 測定明細が不一致または閾値に未達です。
期待した例外 ValueError → 配布生成の測定が別のソースまたは依存ロックです。
期待した例外 ValueError → 配布生成の測定が別のソースまたは依存ロックです。
L542 (checkout / "build/lambda/app.py").read_bytes() == (payload / "app.py").read_bytes() → b'fixture = True\n' == b'fixture = True\n'
L543 (checkout / "build/dsql-layer.zip").read_bytes() == b"fixture layer" → b'fixture layer' == b'fixture layer'
期待した例外 ValueError → 配布検証済みの既存ビルドを上書きしません。
L550 run.index("lambda_build_coverage --install-build") < run.index("aws-cdk") → 49 < 257
L552 REPORT.as_posix() in upload → 'build/evidence/lambda-build-coverage.json' in ['distribution-core.json', 'distribution-capture-proof.json', 'build/verified-site', 'build/frontend.json', 'cdk.out/Fumitsugi.template.json', 'build/evidence/screenshots', ...]
```
