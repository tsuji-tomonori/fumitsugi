# Lambda生成計測のGit正本・単体・再生成・出力指紋を分離し、余剰資材・誤った版・失敗ケース・上書きを拒否する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_lambda_builder_receipt_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L8444 revision == git("rev-parse", "HEAD") and set(inventory) == set(files) → ('40fd542f7c42...157b513f88daa' == '40fd542f7c42...157b513f88daa'
L8445 all((stage / name).read_text() == raw for name, raw in files.items()) → True
L8446 inventory[build.ENTRY]["role"] == "測定" and inventory["uv.lock"]["role"] == "ビルド設定・依存ロック" → ('\u6e2c\u5b9a' == '\u6e2c\u5b9a'
期待した例外 ValueError → 生成コードの境界を見直してください。
L8469 counts["line"]["covered"] == 95 and counts["branch"]["covered"] == 90 → (95 == 95 and 90 == 90)
期待した例外 ValueError → 配布生成の分岐測定がありません。
期待した例外 ValueError → 配布生成 branch: 測定の分母がありません。
L8489 all(f"{build.SUITE}::{case}" in args for case in build.CASES) → True
L8555 build.unit(root, work) == coverage → {'meta': {'br...s': [], ...}}} == {'meta': {'br...s': [], ...}}}
L8489 all(f"{build.SUITE}::{case}" in args for case in build.CASES) → True
期待した例外 ValueError → 配布生成の単体実行が不足しています。
L8489 all(f"{build.SUITE}::{case}" in args for case in build.CASES) → True
期待した例外 ValueError → 配布生成の単体実行が不足しています。
L8528 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L8506 args[1:5] == ["-I", "-S", "-B", "-c"] → ['-I', '-S', '-B', '-c'] == ['-I', '-S', '-B', '-c']
L8507 kwargs["env"] == {"AWS_EC2_METADATA_DISABLED": "true"} → {'AWS_EC2_MET...BLED': 'true'} == {'AWS_EC2_MET...BLED': 'true'}
L8508 (kwargs["cwd"] / "task/packages").is_dir() → True
L8509 (kwargs["cwd"] / "python/certifi/cacert.pem").exists() → True
L8528 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L8506 args[1:5] == ["-I", "-S", "-B", "-c"] → ['-I', '-S', '-B', '-c'] == ['-I', '-S', '-B', '-c']
L8507 kwargs["env"] == {"AWS_EC2_METADATA_DISABLED": "true"} → {'AWS_EC2_MET...BLED': 'true'} == {'AWS_EC2_MET...BLED': 'true'}
L8508 (kwargs["cwd"] / "task/packages").is_dir() → True
L8509 (kwargs["cwd"] / "python/certifi/cacert.pem").exists() → True
L8561 details == coverage and outputs["layer_members"] == 1 and outputs["modules"] == 4 → ({'meta': {'br...s': [], ...}}} == {'meta': {'br...s': [], ...}}}
L8562 outputs["boot"]["anonymous"] == 401 and outputs["boot"]["office"] == ["post"] → (401 == 401 and ['post'] == ['post']
L8563 sum("-I" in cmd for cmd in calls) == 2 → 2 == 2
L8528 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L8506 args[1:5] == ["-I", "-S", "-B", "-c"] → ['-I', '-S', '-B', '-c'] == ['-I', '-S', '-B', '-c']
L8507 kwargs["env"] == {"AWS_EC2_METADATA_DISABLED": "true"} → {'AWS_EC2_MET...BLED': 'true'} == {'AWS_EC2_MET...BLED': 'true'}
L8508 (kwargs["cwd"] / "task/packages").is_dir() → True
L8509 (kwargs["cwd"] / "python/certifi/cacert.pem").exists() → True
期待した例外 ValueError → Lambda配布物の起動失敗。missing
L8528 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L8506 args[1:5] == ["-I", "-S", "-B", "-c"] → ['-I', '-S', '-B', '-c'] == ['-I', '-S', '-B', '-c']
L8507 kwargs["env"] == {"AWS_EC2_METADATA_DISABLED": "true"} → {'AWS_EC2_MET...BLED': 'true'} == {'AWS_EC2_MET...BLED': 'true'}
L8508 (kwargs["cwd"] / "task/packages").is_dir() → True
L8509 (kwargs["cwd"] / "python/certifi/cacert.pem").exists() → True
期待した例外 ValueError → Lambda配布物の起動失敗。missing
L8528 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L8506 args[1:5] == ["-I", "-S", "-B", "-c"] → ['-I', '-S', '-B', '-c'] == ['-I', '-S', '-B', '-c']
L8507 kwargs["env"] == {"AWS_EC2_METADATA_DISABLED": "true"} → {'AWS_EC2_MET...BLED': 'true'} == {'AWS_EC2_MET...BLED': 'true'}
L8508 (kwargs["cwd"] / "task/packages").is_dir() → True
L8509 (kwargs["cwd"] / "python/certifi/cacert.pem").exists() → True
期待した例外 ValueError → Lambda配布物の起動経路が異なります。{'module': 'task/packages/backend/src/api.py', 'driver': 'python/psycopg/__init__.py', 'origin': 403, 'anonymous': 401, 'routes': 58, 'office': ['post']}
L8528 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L8506 args[1:5] == ["-I", "-S", "-B", "-c"] → ['-I', '-S', '-B', '-c'] == ['-I', '-S', '-B', '-c']
L8507 kwargs["env"] == {"AWS_EC2_METADATA_DISABLED": "true"} → {'AWS_EC2_MET...BLED': 'true'} == {'AWS_EC2_MET...BLED': 'true'}
L8508 (kwargs["cwd"] / "task/packages").is_dir() → True
L8509 (kwargs["cwd"] / "python/certifi/cacert.pem").exists() → True
期待した例外 ValueError → Lambda配布物の起動経路が異なります。{'module': 'task/packages/backend/src/api.py', 'driver': 'python/psycopg/__init__.py', 'origin': 403, 'anonymous': 401, 'routes': 59, 'office': ['get']}
L8574 archive.infolist()[0].date_time == (1980, 1, 1, 0, 0, 0) → (1980, 1, 1, 0, 0, 0) == (1980, 1, 1, 0, 0, 0)
L8528 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
期待した例外 ValueError → Lambda業務ソースの配布在庫とGitが一致しません。
L8528 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
期待した例外 ValueError → 再生成したLayerの内容が不正です。
L8528 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L8506 args[1:5] == ["-I", "-S", "-B", "-c"] → ['-I', '-S', '-B', '-c'] == ['-I', '-S', '-B', '-c']
L8507 kwargs["env"] == {"AWS_EC2_METADATA_DISABLED": "true"} → {'AWS_EC2_MET...BLED': 'true'} == {'AWS_EC2_MET...BLED': 'true'}
L8508 (kwargs["cwd"] / "task/packages").is_dir() → True
L8509 (kwargs["cwd"] / "python/certifi/cacert.pem").exists() → True
期待した例外 ValueError → 通常ビルドが再構築の成功を報告しました。
L8528 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L8506 args[1:5] == ["-I", "-S", "-B", "-c"] → ['-I', '-S', '-B', '-c'] == ['-I', '-S', '-B', '-c']
L8507 kwargs["env"] == {"AWS_EC2_METADATA_DISABLED": "true"} → {'AWS_EC2_MET...BLED': 'true'} == {'AWS_EC2_MET...BLED': 'true'}
L8508 (kwargs["cwd"] / "task/packages").is_dir() → True
L8509 (kwargs["cwd"] / "python/certifi/cacert.pem").exists() → True
L8528 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L8506 args[1:5] == ["-I", "-S", "-B", "-c"] → ['-I', '-S', '-B', '-c'] == ['-I', '-S', '-B', '-c']
L8507 kwargs["env"] == {"AWS_EC2_METADATA_DISABLED": "true"} → {'AWS_EC2_MET...BLED': 'true'} == {'AWS_EC2_MET...BLED': 'true'}
L8508 (kwargs["cwd"] / "task/packages").is_dir() → True
L8509 (kwargs["cwd"] / "python/certifi/cacert.pem").exists() → True
期待した例外 ValueError → 通常と再構築のDSQL Layerが一致しません。
L8528 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L8506 args[1:5] == ["-I", "-S", "-B", "-c"] → ['-I', '-S', '-B', '-c'] == ['-I', '-S', '-B', '-c']
L8507 kwargs["env"] == {"AWS_EC2_METADATA_DISABLED": "true"} → {'AWS_EC2_MET...BLED': 'true'} == {'AWS_EC2_MET...BLED': 'true'}
L8508 (kwargs["cwd"] / "task/packages").is_dir() → True
L8509 (kwargs["cwd"] / "python/certifi/cacert.pem").exists() → True
L8528 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L8506 args[1:5] == ["-I", "-S", "-B", "-c"] → ['-I', '-S', '-B', '-c'] == ['-I', '-S', '-B', '-c']
L8507 kwargs["env"] == {"AWS_EC2_METADATA_DISABLED": "true"} → {'AWS_EC2_MET...BLED': 'true'} == {'AWS_EC2_MET...BLED': 'true'}
L8508 (kwargs["cwd"] / "task/packages").is_dir() → True
L8509 (kwargs["cwd"] / "python/certifi/cacert.pem").exists() → True
期待した例外 ValueError → 通常と再構築のDSQL Layerが一致しません。
L8528 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L8506 args[1:5] == ["-I", "-S", "-B", "-c"] → ['-I', '-S', '-B', '-c'] == ['-I', '-S', '-B', '-c']
L8507 kwargs["env"] == {"AWS_EC2_METADATA_DISABLED": "true"} → {'AWS_EC2_MET...BLED': 'true'} == {'AWS_EC2_MET...BLED': 'true'}
L8508 (kwargs["cwd"] / "task/packages").is_dir() → True
L8509 (kwargs["cwd"] / "python/certifi/cacert.pem").exists() → True
L8528 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runner/py...rk/coverage.rc', '--data-file=/tmp/pytest-of-runner/pytest-0/test_lambda_builder_receipt_un0/work/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/pytest-of-runn
L8506 args[1:5] == ["-I", "-S", "-B", "-c"] → ['-I', '-S', '-B', '-c'] == ['-I', '-S', '-B', '-c']
L8507 kwargs["env"] == {"AWS_EC2_METADATA_DISABLED": "true"} → {'AWS_EC2_MET...BLED': 'true'} == {'AWS_EC2_MET...BLED': 'true'}
L8508 (kwargs["cwd"] / "task/packages").is_dir() → True
L8509 (kwargs["cwd"] / "python/certifi/cacert.pem").exists() → True
L8590 (package / "build/dsql-layer.zip").read_bytes() == (stage / "build/dsql-layer.zip").read_bytes() → b'PK\x03\x04\...0\x00\x00\x00' == b'PK\x03\x04\...0\x00\x00\x00'
期待した例外 ValueError → 配布検証済みの既存ビルドを上書きしません。
期待した例外 ValueError → CDKの入力Layerと計測済みのLayerが一致しません。
L8489 all(f"{build.SUITE}::{case}" in args for case in build.CASES) → True
L8528 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/tmprr3jhbpj/coverage.rc', '--data-file=/tmp/tmprr3jhbpj/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/tmprr3jhbpj/coverage.rc', '--data-file=/tmp/tmprr3jhbpj/local-coverage', ...] 
L8506 args[1:5] == ["-I", "-S", "-B", "-c"] → ['-I', '-S', '-B', '-c'] == ['-I', '-S', '-B', '-c']
L8507 kwargs["env"] == {"AWS_EC2_METADATA_DISABLED": "true"} → {'AWS_EC2_MET...BLED': 'true'} == {'AWS_EC2_MET...BLED': 'true'}
L8508 (kwargs["cwd"] / "task/packages").is_dir() → True
L8509 (kwargs["cwd"] / "python/certifi/cacert.pem").exists() → True
L8528 "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args → ('-m' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/tmprr3jhbpj/coverage.rc', '--data-file=/tmp/tmprr3jhbpj/local-coverage', ...] and 'packages.tools.build_lambda' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--rcfile=/tmp/tmprr3jhbpj/coverage.rc', '--data-file=/tmp/tmprr3jhbpj/local-coverage', ...] 
L8506 args[1:5] == ["-I", "-S", "-B", "-c"] → ['-I', '-S', '-B', '-c'] == ['-I', '-S', '-B', '-c']
L8507 kwargs["env"] == {"AWS_EC2_METADATA_DISABLED": "true"} → {'AWS_EC2_MET...BLED': 'true'} == {'AWS_EC2_MET...BLED': 'true'}
L8508 (kwargs["cwd"] / "task/packages").is_dir() → True
L8509 (kwargs["cwd"] / "python/certifi/cacert.pem").exists() → True
期待した例外 SystemExit → 0
L8603 stopped.value.code == 0 → 0 == 0
L8605 receipt["source"] == revision and receipt["unit"]["coverage"] == receipt["build"]["coverage"] == counts → ('585bcbd0a3de...d004e54e8f458' == '585bcbd0a3de...d004e54e8f458'
期待した例外 ValueError → 配布生成の検証対象が同じSHAではありません。
期待した例外 ValueError → 配布生成の出力識別子が不足しています。
期待した例外 ValueError → 配布生成の測定手順が不足しています。
```
