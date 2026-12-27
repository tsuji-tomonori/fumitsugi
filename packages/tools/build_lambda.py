import argparse
import hashlib
import json
import os
import shutil
import ssl
import subprocess
import tempfile
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


def database_layer(installed, dest):
    members = sorted(p for p in installed.iterdir() if p.name.startswith(("psycopg", "certifi")))
    for name in ("psycopg", "psycopg_binary", "certifi"):
        if not (installed / name).is_dir():
            raise ValueError(f"DSQL接続用の依存がありません。{name}")
    ssl.create_default_context(cafile=str(installed / "certifi/cacert.pem"))
    with ZipFile(dest, "w") as archive:
        for member in members:
            for file in sorted(member.rglob("*")):
                if not file.is_file() or "__pycache__" in file.parts or file.suffix == ".pyc":
                    continue
                entry = ZipInfo("python/" + file.relative_to(installed).as_posix(), (1980, 1, 1, 0, 0, 0))
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                archive.writestr(entry, file.read_bytes(), compress_type=ZIP_DEFLATED)
    for member in members:
        shutil.rmtree(member)


def stamp_native_activation(staging, config_dir=Path("deploy")):
    if os.environ.get("FUMITSUGI_NATIVE_DEPLOYMENT_GATE"):
        from packages.infra.approval_graph_floor import (
            NATIVE_ACTIVATION_ASSET,
            deployment_configuration,
            native_activation_payload,
        )

        pins = json.loads((config_dir / "rollback.json").read_text(encoding="utf-8"))
        config = deployment_configuration(
            config_dir / "approval-graph.json", config_dir / "native-spreadsheet.json", pins
        )
        if activation := native_activation_payload(config, pins, staging):
            (staging / NATIVE_ACTIVATION_ASSET).write_text(
                json.dumps(activation, sort_keys=True, separators=(",", ":")), encoding="utf-8"
            )


def build():
    target = Path("build/lambda")
    target.parent.mkdir(parents=True, exist_ok=True)
    requirements = target.parent / "lambda-requirements.txt"
    subprocess.run(
        ["uv", "export", "--locked", "--no-dev", "--no-emit-project", "--output-file", str(requirements)],
        check=True,
        stdout=subprocess.DEVNULL,
    )
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        staging = Path(tmp) / "function"
        staging.mkdir()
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
                str(staging),
                "-r",
                str(requirements),
            ],
            check=True,
        )
        layer = Path(tmp) / "dsql-layer.zip"
        database_layer(staging, layer)
        for part in ("agent", "backend", "database", "model"):
            dest = staging / "packages" / part / "src"
            shutil.copytree(Path("packages") / part / "src", dest, ignore=shutil.ignore_patterns("__pycache__"))
        stamp_native_activation(staging)
        if target.exists():
            shutil.rmtree(target)
        staging.rename(target)
        layer.replace(target.parent / layer.name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-rebuild", action="store_true")
    options = parser.parse_args()
    build()
    if options.check_rebuild:
        layer = Path("build/dsql-layer.zip")
        before = hashlib.sha256(layer.read_bytes()).hexdigest()
        build()
        if before != hashlib.sha256(layer.read_bytes()).hexdigest():
            raise SystemExit("同じlockから再構築したLayerのSHAが異なります。")
        print(f"DSQL Layer SHA-256: {before}")
