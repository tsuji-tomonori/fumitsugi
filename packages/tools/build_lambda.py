import shutil
import subprocess
from pathlib import Path


def build():
    target = Path("build/lambda")
    target.mkdir(parents=True, exist_ok=True)
    requirements = target.parent / "lambda-requirements.txt"
    subprocess.run(
        ["uv", "export", "--locked", "--no-dev", "--no-emit-project", "--output-file", str(requirements)],
        check=True,
        stdout=subprocess.DEVNULL,
    )
    subprocess.run(
        [
            "uv",
            "pip",
            "install",
            "--require-hashes",
            "--only-binary",
            ":all:",
            "--python-platform",
            "x86_64-manylinux_2_34",
            "--python-version",
            "3.14",
            "--target",
            str(target),
            "-r",
            str(requirements),
        ],
        check=True,
    )
    for part in ("agent", "backend", "database", "model"):
        dest = target / "packages" / part / "src"
        shutil.copytree(
            Path("packages") / part / "src", dest, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__")
        )


if __name__ == "__main__":
    build()
