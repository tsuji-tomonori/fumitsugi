import hashlib
import shutil
import subprocess
from pathlib import Path

PACKAGE = Path("packages/model/encoder")
TARGET = Path("build/encoder")
ASSETS = [
    (
        "onnx-community/ruri-v3-30m-ONNX",
        "1b41a27",
        "onnx/model_quantized.onnx",
        "model.onnx",
        "bd07545fa4eb8e7765939536944da1138a7e61441d81633adfa1faf218df6bb1",
    ),
    (
        "cl-nagoya/ruri-v3-30m",
        "08c17d3",
        "tokenizer.json",
        "tokenizer.json",
        "0a94ac9a0a02c067bdef25b72ae9f4ee33f48f552e55988d444f6d25eeb1d062",
    ),
]


def build():
    TARGET.mkdir(parents=True, exist_ok=True)
    lock = TARGET.parent / "encoder-requirements.txt"
    subprocess.run(
        [
            "uv",
            "export",
            "--project",
            str(PACKAGE),
            "--locked",
            "--no-dev",
            "--no-emit-project",
            "--no-emit-package",
            "boto3",
            "--no-emit-package",
            "botocore",
            "--no-emit-package",
            "s3transfer",
            "-o",
            str(lock.resolve()),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
    )
    subprocess.run(
        [
            "uv",
            "pip",
            "install",
            "--no-deps",
            "--require-hashes",
            "--only-binary",
            ":all:",
            "--python-platform",
            "x86_64-manylinux_2_34",
            "--python-version",
            "3.14",
            "--target",
            str(TARGET),
            "-r",
            str(lock),
        ],
        check=True,
    )
    shutil.copy(PACKAGE / "handler.py", TARGET)
    for repo, rev, filename, target, digest in ASSETS:
        dest = TARGET / target
        subprocess.run(
            [
                "curl",
                "-fsSL",
                "--retry",
                "3",
                "-o",
                str(dest),
                f"https://huggingface.co/{repo}/resolve/{rev}/{filename}",
            ],
            check=True,
        )
        if digest and hashlib.sha256(dest.read_bytes()).hexdigest() != digest:
            raise ValueError("モデルのハッシュが一致しません。")
    if sum(p.stat().st_size for p in TARGET.rglob("*") if p.is_file()) > 250 * 1024**2:
        raise ValueError("推論関数の配布物がLambdaの上限を超えました。")


if __name__ == "__main__":
    build()
