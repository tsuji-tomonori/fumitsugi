# Lambda生成計測のGit正本・単体・再生成・出力指紋を分離し、余剰資材・誤った版・失敗ケース・上書きを拒否する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_lambda_builder_receipt_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L8422 revision == git("rev-parse", "HEAD") and set(inventory) == set(files) → ('7da792d557f7...6f3f580bfea21' == '7da792d557f7...6f3f580bfea21'
L8423 all((stage / name).read_text() == raw for name, raw in files.items()) → True
L8424 inventory[build.ENTRY]["role"] == "測定" and inventory["uv.lock"]["role"] == "ビルド設定・依存ロック" → ('\u6e2c\u5b9a' == '\u6e2c\u5b9a'
期待した例外 ValueError → 生成コードの境界を見直してください。
L8447 counts["line"]["covered"] == 95 and counts["branch"]["covered"] == 90 → (95 == 95 and 90 == 90)
期待した例外 ValueError → 配布生成の分岐測定がありません。
期待した例外 ValueError → 配布生成 branch: 測定の分母がありません。
L8467 all(f"{build.SUITE}::{case}" in args for case in build.CASES) → True
L8509 build.unit(root, work) == coverage → {'meta': {'br...s': [], ...}}} == {'meta': {'br...s': [], ...}}}
L8467 all(f"{build.SUITE}::{case}" in args for case in build.CASES) → True
期待した例外 ValueError → 配布生成の単体実行が不足しています。
L8467 all(f"{build.SUITE}::{case}" in args for case in build.CASES) → True
期待した例外 ValueError → 配布生成の単体実行が不足しています。
L8483 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L8483 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L8515 details == coverage and outputs["layer_members"] == 1 and outputs["modules"] == 4 → ({'meta': {'br...s': [], ...}}} == {'meta': {'br...s': [], ...}}}
L8517 archive.infolist()[0].date_time == (1980, 1, 1, 0, 0, 0) → (1980, 1, 1, 0, 0, 0) == (1980, 1, 1, 0, 0, 0)
L8483 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
期待した例外 ValueError → Lambda業務ソースの配布在庫とGitが一致しません。
L8483 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
期待した例外 ValueError → 再生成したLayerの内容が不正です。
L8483 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
期待した例外 ValueError → 通常ビルドが再構築の成功を報告しました。
L8483 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L8483 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
期待した例外 ValueError → 通常と再構築のDSQL Layerが一致しません。
L8483 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L8483 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
期待した例外 ValueError → 通常と再構築のDSQL Layerが一致しません。
L8483 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L8483 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L8533 (package / "build/dsql-layer.zip").read_bytes() == (stage / "build/dsql-layer.zip").read_bytes() → b'PK\x03\x04\...0\x00\x00\x00' == b'PK\x03\x04\...0\x00\x00\x00'
期待した例外 ValueError → 配布検証済みの既存ビルドを上書きしません。
期待した例外 ValueError → CDKの入力Layerと計測済みのLayerが一致しません。
L8467 all(f"{build.SUITE}::{case}" in args for case in build.CASES) → True
L8483 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/tmpm86z225i/coverage.rc', '--data-file=/tmp/tmpm86z225i/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/tmpm86z225i/coverage.rc', '--data-file=/tmp/tmpm86z225i/local-coverage', ...] 
L8483 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/tmpm86z225i/coverage.rc', '--data-file=/tmp/tmpm86z225i/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/tmpm86z225i/coverage.rc', '--data-file=/tmp/tmpm86z225i/local-coverage', ...] 
期待した例外 SystemExit → 0
L8546 stopped.value.code == 0 → 0 == 0
L8548 receipt["source"] == revision and receipt["unit"]["coverage"] == receipt["build"]["coverage"] == counts → ('bfd4c5466488...b17f7626ec55a' == 'bfd4c5466488...b17f7626ec55a'
期待した例外 ValueError → 配布生成の検証対象が同じSHAではありません。
期待した例外 ValueError → 配布生成の出力識別子が不足しています。
期待した例外 ValueError → 配布生成の測定手順が不足しています。
```
