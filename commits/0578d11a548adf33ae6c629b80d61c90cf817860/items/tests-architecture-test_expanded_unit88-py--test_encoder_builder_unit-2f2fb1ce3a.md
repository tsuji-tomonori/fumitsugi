# 検索モデルの配布を固定ロック・取得元とバイト指紋で照合し、誤取得やサイズ超過を独立した資材で拒否する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_encoder_builder_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L8159 kwargs["check"] → True
L8162 "--locked" in args and "--no-dev" in args and "--no-emit-project" in args → ('--locked' in ['uv', 'export', '--project', '/tmp/pytest-of-runner/pytest-0/test_encoder_builder_unit0/encoder', '--locked', '--no-dev', ...] and '--no-dev' in ['uv', 'export', '--project', '/tmp/pytest-of-runner/pytest-0/test_encoder_builder_unit0/encoder', '--locked', '--no-dev', ...] and '--no-emit-project' in ['uv', 'export', '--project', '/tmp/pytest-of-runner/pytest-0/test_encoder_builder_u
L8163 args[args.index("--project") + 1] == str(root) → '/tmp/pytest-...unit0/encoder' == '/tmp/pytest-...unit0/encoder'
L8164 [args[i + 1] for i, arg in enumerate(args) if arg == "--no-emit-package"] == [
                "boto3",
                "botocore",
                "s3transfer",
            ] → ['boto3', 'bo... 's3transfer'] == ['boto3', 'bo... 's3transfer']
L8159 kwargs["check"] → True
L8171 (
                "--require-hashes" in args
                and "--no-deps" in args
                and args[args.index("--only-binary") + 1] == ":all:"
            ) → ('--require-hashes' in ['uv', 'pip', 'install', '--no-deps', '--require-hashes', '--only-binary', ...] and '--no-deps' in ['uv', 'pip', 'install', '--no-deps', '--require-hashes', '--only-binary', ...] and ':all:' == ':all:'
L8176 args[args.index("--python-platform") + 1] == "x86_64-manylinux_2_34" → 'x86_64-manylinux_2_34' == 'x86_64-manylinux_2_34'
L8177 args[args.index("--python-version") + 1] == "3.14" and args[args.index("--target") + 1] == str(
                target
            ) → ('3.14' == '3.14'
L8180 "fixture-package" in Path(args[-1]).read_text() → 'fixture-package' in 'fixture-package==1.0 --hash=sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
L8159 kwargs["check"] → True
L8185 args[:4] == ["curl", "-fsSL", "--retry", "3"] → ['curl', '-fs...--retry', '3'] == ['curl', '-fs...--retry', '3']
L8187 args[-1] == f"https://huggingface.co/fixture/repo/resolve/abc123/models/{path.name}" → 'https://hugg...ls/model.onnx' == 'https://hugg...ls/model.onnx'
L8159 kwargs["check"] → True
L8185 args[:4] == ["curl", "-fsSL", "--retry", "3"] → ['curl', '-fs...--retry', '3'] == ['curl', '-fs...--retry', '3']
L8187 args[-1] == f"https://huggingface.co/fixture/repo/resolve/abc123/models/{path.name}" → 'https://hugg...okenizer.json' == 'https://hugg...okenizer.json'
L8159 kwargs["check"] → True
L8185 args[:4] == ["curl", "-fsSL", "--retry", "3"] → ['curl', '-fs...--retry', '3'] == ['curl', '-fs...--retry', '3']
L8187 args[-1] == f"https://huggingface.co/fixture/repo/resolve/abc123/models/{path.name}" → 'https://hugg...test-only.bin' == 'https://hugg...test-only.bin'
L8195 {p.name: p.read_bytes() for p in target.iterdir()} == assets | {
        "handler.py": (root / "handler.py").read_bytes()
    } → {'tokenizer.j...return event'} == {'model.onnx'...return event'}
L8198 len(calls) == 5 → 5 == 5
L8159 kwargs["check"] → True
L8162 "--locked" in args and "--no-dev" in args and "--no-emit-project" in args → ('--locked' in ['uv', 'export', '--project', '/tmp/pytest-of-runner/pytest-0/test_encoder_builder_unit0/encoder', '--locked', '--no-dev', ...] and '--no-dev' in ['uv', 'export', '--project', '/tmp/pytest-of-runner/pytest-0/test_encoder_builder_unit0/encoder', '--locked', '--no-dev', ...] and '--no-emit-project' in ['uv', 'export', '--project', '/tmp/pytest-of-runner/pytest-0/test_encoder_builder_u
L8163 args[args.index("--project") + 1] == str(root) → '/tmp/pytest-...unit0/encoder' == '/tmp/pytest-...unit0/encoder'
L8164 [args[i + 1] for i, arg in enumerate(args) if arg == "--no-emit-package"] == [
                "boto3",
                "botocore",
                "s3transfer",
            ] → ['boto3', 'bo... 's3transfer'] == ['boto3', 'bo... 's3transfer']
L8159 kwargs["check"] → True
L8171 (
                "--require-hashes" in args
                and "--no-deps" in args
                and args[args.index("--only-binary") + 1] == ":all:"
            ) → ('--require-hashes' in ['uv', 'pip', 'install', '--no-deps', '--require-hashes', '--only-binary', ...] and '--no-deps' in ['uv', 'pip', 'install', '--no-deps', '--require-hashes', '--only-binary', ...] and ':all:' == ':all:'
L8176 args[args.index("--python-platform") + 1] == "x86_64-manylinux_2_34" → 'x86_64-manylinux_2_34' == 'x86_64-manylinux_2_34'
L8177 args[args.index("--python-version") + 1] == "3.14" and args[args.index("--target") + 1] == str(
                target
            ) → ('3.14' == '3.14'
L8180 "fixture-package" in Path(args[-1]).read_text() → 'fixture-package' in 'fixture-package==1.0 --hash=sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
L8159 kwargs["check"] → True
L8185 args[:4] == ["curl", "-fsSL", "--retry", "3"] → ['curl', '-fs...--retry', '3'] == ['curl', '-fs...--retry', '3']
L8187 args[-1] == f"https://huggingface.co/fixture/repo/resolve/abc123/models/{path.name}" → 'https://hugg...ls/model.onnx' == 'https://hugg...ls/model.onnx'
期待した例外 ValueError → モデルのハッシュが一致しません。
L8159 kwargs["check"] → True
L8162 "--locked" in args and "--no-dev" in args and "--no-emit-project" in args → ('--locked' in ['uv', 'export', '--project', '/tmp/pytest-of-runner/pytest-0/test_encoder_builder_unit0/encoder', '--locked', '--no-dev', ...] and '--no-dev' in ['uv', 'export', '--project', '/tmp/pytest-of-runner/pytest-0/test_encoder_builder_unit0/encoder', '--locked', '--no-dev', ...] and '--no-emit-project' in ['uv', 'export', '--project', '/tmp/pytest-of-runner/pytest-0/test_encoder_builder_u
L8163 args[args.index("--project") + 1] == str(root) → '/tmp/pytest-...unit0/encoder' == '/tmp/pytest-...unit0/encoder'
L8164 [args[i + 1] for i, arg in enumerate(args) if arg == "--no-emit-package"] == [
                "boto3",
                "botocore",
                "s3transfer",
            ] → ['boto3', 'bo... 's3transfer'] == ['boto3', 'bo... 's3transfer']
L8159 kwargs["check"] → True
L8171 (
                "--require-hashes" in args
                and "--no-deps" in args
                and args[args.index("--only-binary") + 1] == ":all:"
            ) → ('--require-hashes' in ['uv', 'pip', 'install', '--no-deps', '--require-hashes', '--only-binary', ...] and '--no-deps' in ['uv', 'pip', 'install', '--no-deps', '--require-hashes', '--only-binary', ...] and ':all:' == ':all:'
L8176 args[args.index("--python-platform") + 1] == "x86_64-manylinux_2_34" → 'x86_64-manylinux_2_34' == 'x86_64-manylinux_2_34'
L8177 args[args.index("--python-version") + 1] == "3.14" and args[args.index("--target") + 1] == str(
                target
            ) → ('3.14' == '3.14'
L8180 "fixture-package" in Path(args[-1]).read_text() → 'fixture-package' in 'fixture-package==1.0 --hash=sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
L8159 kwargs["check"] → True
L8185 args[:4] == ["curl", "-fsSL", "--retry", "3"] → ['curl', '-fs...--retry', '3'] == ['curl', '-fs...--retry', '3']
L8187 args[-1] == f"https://huggingface.co/fixture/repo/resolve/abc123/models/{path.name}" → 'https://hugg...ls/model.onnx' == 'https://hugg...ls/model.onnx'
期待した例外 CalledProcessError → Command '['curl', '-fsSL', '--retry', '3', '-o', '/tmp/pytest-of-runner/pytest-0/test_encoder_builder_unit0/target/model.onnx', 'https://huggingface.co/fixture/repo/resolve/abc123/models/model.onnx']'
L8159 kwargs["check"] → True
L8162 "--locked" in args and "--no-dev" in args and "--no-emit-project" in args → ('--locked' in ['uv', 'export', '--project', '/tmp/pytest-of-runner/pytest-0/test_encoder_builder_unit0/encoder', '--locked', '--no-dev', ...] and '--no-dev' in ['uv', 'export', '--project', '/tmp/pytest-of-runner/pytest-0/test_encoder_builder_unit0/encoder', '--locked', '--no-dev', ...] and '--no-emit-project' in ['uv', 'export', '--project', '/tmp/pytest-of-runner/pytest-0/test_encoder_builder_u
L8163 args[args.index("--project") + 1] == str(root) → '/tmp/pytest-...unit0/encoder' == '/tmp/pytest-...unit0/encoder'
L8164 [args[i + 1] for i, arg in enumerate(args) if arg == "--no-emit-package"] == [
                "boto3",
                "botocore",
                "s3transfer",
            ] → ['boto3', 'bo... 's3transfer'] == ['boto3', 'bo... 's3transfer']
L8159 kwargs["check"] → True
L8171 (
                "--require-hashes" in args
                and "--no-deps" in args
                and args[args.index("--only-binary") + 1] == ":all:"
            ) → ('--require-hashes' in ['uv', 'pip', 'install', '--no-deps', '--require-hashes', '--only-binary', ...] and '--no-deps' in ['uv', 'pip', 'install', '--no-deps', '--require-hashes', '--only-binary', ...] and ':all:' == ':all:'
L8176 args[args.index("--python-platform") + 1] == "x86_64-manylinux_2_34" → 'x86_64-manylinux_2_34' == 'x86_64-manylinux_2_34'
L8177 args[args.index("--python-version") + 1] == "3.14" and args[args.index("--target") + 1] == str(
                target
            ) → ('3.14' == '3.14'
L8180 "fixture-package" in Path(args[-1]).read_text() → 'fixture-package' in 'fixture-package==1.0 --hash=sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
L8159 kwargs["check"] → True
L8185 args[:4] == ["curl", "-fsSL", "--retry", "3"] → ['curl', '-fs...--retry', '3'] == ['curl', '-fs...--retry', '3']
L8187 args[-1] == f"https://huggingface.co/fixture/repo/resolve/abc123/models/{path.name}" → 'https://hugg...ls/model.onnx' == 'https://hugg...ls/model.onnx'
L8159 kwargs["check"] → True
L8185 args[:4] == ["curl", "-fsSL", "--retry", "3"] → ['curl', '-fs...--retry', '3'] == ['curl', '-fs...--retry', '3']
L8187 args[-1] == f"https://huggingface.co/fixture/repo/resolve/abc123/models/{path.name}" → 'https://hugg...okenizer.json' == 'https://hugg...okenizer.json'
L8159 kwargs["check"] → True
L8185 args[:4] == ["curl", "-fsSL", "--retry", "3"] → ['curl', '-fs...--retry', '3'] == ['curl', '-fs...--retry', '3']
L8187 args[-1] == f"https://huggingface.co/fixture/repo/resolve/abc123/models/{path.name}" → 'https://hugg...test-only.bin' == 'https://hugg...test-only.bin'
期待した例外 ValueError → 推論関数の配布物がLambdaの上限を超えました。
L8208 (target / "sparse-fixture").stat().st_size == 251 * 1024**2 → 263192576 == (251 * (1024 ** 2))
```
