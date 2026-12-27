# Lambda生成計測のGit正本・単体・再生成・出力指紋を分離し、余剰資材・誤った版・失敗ケース・上書きを拒否する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_lambda_builder_receipt_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L7359 revision == git("rev-parse", "HEAD") and set(inventory) == set(files) → ('ba0af3e4c62a...ed6594704ec65' == 'ba0af3e4c62a...ed6594704ec65'
L7360 all((stage / name).read_text() == raw for name, raw in files.items()) → True
L7361 inventory[build.ENTRY]["role"] == "測定" and inventory["uv.lock"]["role"] == "ビルド設定・依存ロック" → ('\u6e2c\u5b9a' == '\u6e2c\u5b9a'
期待した例外 ValueError → 生成コードの境界を見直してください。
L7384 counts["line"]["covered"] == 95 and counts["branch"]["covered"] == 90 → (95 == 95 and 90 == 90)
期待した例外 ValueError → 配布生成の分岐測定がありません。
期待した例外 ValueError → 配布生成 branch: 測定の分母がありません。
L7404 all(f"{build.SUITE}::{case}" in args for case in build.CASES) → True
L7445 build.unit(root, work) == coverage → {'meta': {'br...s': [], ...}}} == {'meta': {'br...s': [], ...}}}
L7404 all(f"{build.SUITE}::{case}" in args for case in build.CASES) → True
期待した例外 ValueError → 配布生成の単体実行が不足しています。
L7404 all(f"{build.SUITE}::{case}" in args for case in build.CASES) → True
期待した例外 ValueError → 配布生成の単体実行が不足しています。
L7420 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L7420 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L7451 details == coverage and outputs["layer_members"] == 1 and outputs["modules"] == 4 → ({'meta': {'br...s': [], ...}}} == {'meta': {'br...s': [], ...}}}
L7420 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
期待した例外 ValueError → Lambda業務ソースの配布在庫とGitが一致しません。
L7420 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
期待した例外 ValueError → 再生成したLayerの内容が不正です。
L7420 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
期待した例外 ValueError → 通常ビルドが再構築の成功を報告しました。
L7420 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L7420 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
期待した例外 ValueError → 通常と再構築のDSQL Layerが一致しません。
L7420 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L7420 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
期待した例外 ValueError → 通常と再構築のDSQL Layerが一致しません。
L7420 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L7420 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L7467 (package / "build/dsql-layer.zip").read_bytes() == (stage / "build/dsql-layer.zip").read_bytes() → b'PK\x03\x04\...0\x00\x00\x00' == b'PK\x03\x04\...0\x00\x00\x00'
期待した例外 ValueError → 配布検証済みの既存ビルドを上書きしません。
期待した例外 ValueError → CDKの入力Layerと計測済みのLayerが一致しません。
L7404 all(f"{build.SUITE}::{case}" in args for case in build.CASES) → True
L7420 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/tmpodeyvly8/coverage.rc', '--data-file=/tmp/tmpodeyvly8/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/tmpodeyvly8/coverage.rc', '--data-file=/tmp/tmpodeyvly8/local-coverage', ...] 
L7420 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/tmpodeyvly8/coverage.rc', '--data-file=/tmp/tmpodeyvly8/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/tmpodeyvly8/coverage.rc', '--data-file=/tmp/tmpodeyvly8/local-coverage', ...] 
期待した例外 SystemExit → 0
L7480 stopped.value.code == 0 → 0 == 0
L7482 receipt["source"] == revision and receipt["unit"]["coverage"] == receipt["build"]["coverage"] == counts → ('87c76321a06b...74f74dad45ada' == '87c76321a06b...74f74dad45ada'
期待した例外 ValueError → 配布生成の検証対象が同じSHAではありません。
期待した例外 ValueError → 配布生成の出力識別子が不足しています。
期待した例外 ValueError → 配布生成の測定手順が不足しています。
```
