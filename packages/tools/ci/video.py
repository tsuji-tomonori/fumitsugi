"""ネットワークから分離した新規DBの試作動画を、通常証跡と別に発行する。"""

import argparse
import hashlib
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from time import monotonic_ns, time_ns

from packages.tools.ci import video_codec as codec
from packages.tools.ci import video_manifest as manifest
from packages.tools.ci.native_distribution import attempt
from packages.tools.ci.obligation_scope import digest, unique
from packages.tools.ci.provenance import identity
from packages.tools.ci.video_manifest import require

REPORT = "tutorial-proof.json"
PROGRAMS = [
    "demo/operation.cjs",
    "demo/safe_clone.cjs",
    "tests/e2e/video_server.py",
    "packages/frontend/src/web_app/runtime/guide.py",
    "packages/tools/ci/video.py",
    "packages/tools/ci/video_manifest.py",
    "packages/tools/ci/video_codec.py",
]


def stamp():
    return dict(
        identity(),
        attempt=attempt(),
        programs={p: hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in PROGRAMS},
    )


def clock():
    return monotonic_ns() // 1000


def operate(root, branch, source):
    session = secrets.token_hex(16)
    start = clock()
    wall = time_ns() // 1000
    plan = manifest.script(branch) | dict(source=source, session=session)
    (root / "plan.json").write_text(json.dumps(plan))
    node = shutil.which("node")
    require(node and all(os.path.isabs(os.environ[k]) for k in ("NODE_PATH", "PLAYWRIGHT_BROWSERS_PATH")))
    process = subprocess.run(
        [
            sys.executable,
            "-m",
            "tests.e2e.video_server",
            str(root),
            node,
            os.environ["NODE_PATH"],
            os.environ["PLAYWRIGHT_BROWSERS_PATH"],
        ],
        env={"PATH": "/usr/bin:/bin", "HOME": str(root), "TMPDIR": str(root), "LANG": "C.UTF-8"},
        capture_output=True,
        timeout=400,
    )
    require(process.returncode == 0 and not process.stdout)
    return manifest.capture(root, branch, source, session, start, clock(), wall)


def validate(receipt, source, root=None):
    require(set(receipt) == set(manifest.BRANCHES))
    sessions = set()
    for branch in manifest.BRANCHES:
        item = receipt[branch]
        require(set(item) == {"manifest", "film", "binding"})
        record = manifest.validate(item["manifest"], branch, source)
        info = item["film"]
        require(set(info) == {"frames", "caption", "min_psnr", "sha256"})
        require(info["frames"] == 750 and type(info["min_psnr"]) in (float, int) and 35 <= info["min_psnr"] <= 100)
        require(info["caption"] == hashlib.sha256(codec.subtitles(branch).encode()).hexdigest())
        require(re.fullmatch("[a-f0-9]{64}", info["sha256"]) and digest([record, info]) == item["binding"])
        if root is not None:
            file = root / (branch + ".mp4")
            require(not file.is_symlink() and hashlib.sha256(file.read_bytes()).hexdigest() == info["sha256"])
        sessions.add(record["session"])
    require(len(sessions) == 2)
    return receipt


def generate(dest, source):
    dest = dest.absolute()
    require(not dest.exists() and not dest.is_symlink() and not dest.resolve().is_relative_to(Path.cwd()))
    with tempfile.TemporaryDirectory(dir=dest.parent) as scratch:
        work = Path(scratch)
        output = work / "complete"
        output.mkdir()
        proof = {}
        for branch in manifest.BRANCHES:
            private = work / branch
            private.mkdir(mode=0o700)
            record = operate(private, branch, source)
            info = codec.encode(private, record, source)
            proof[branch] = dict(manifest=record, film=info, binding=digest([record, info]))
            (private / "film.mp4").rename(output / (branch + ".mp4"))
        validate(proof, source, output)
        (output / "manifest.json").write_text(json.dumps(proof, sort_keys=True, ensure_ascii=False))
        require(not dest.exists())
        output.rename(dest)


def readback(root, out, source):
    require({p.name for p in root.iterdir()} == {"approve.mp4", "return.mp4", "manifest.json"})
    data = validate(json.loads((root / "manifest.json").read_text(), object_pairs_hook=unique), source, root)
    for item in data.values():
        item["manifest"].pop("scenes")
    out.mkdir(exist_ok=True, parents=True)
    (out / REPORT).write_text(json.dumps(data, sort_keys=True, ensure_ascii=False))


def check(path, expected):
    data = json.loads(path.read_text(), object_pairs_hook=unique)
    current = stamp()
    require(type(expected) is int and 1 <= expected <= current["attempt"])
    for branch, item in data.items():
        require("scenes" not in item["manifest"])
        item["manifest"]["scenes"] = manifest.script(branch)["scenes"]
    return validate(data, current | {"attempt": expected})


def write(out, graph):
    path = out / REPORT
    origin = json.loads(path.read_text(), object_pairs_hook=unique)["approve"]["manifest"]["source"]
    require(all(origin[k] == v for k, v in graph["source"].items()))
    receipt = check(path, origin["attempt"])
    for node in ("test_tutorial_privacy", "test_tutorial_manifest", "test_tutorial_decode"):
        require(f"tests/architecture/test_tutorial.py::{node}" in graph["observations"])
    rows = [
        "# 操作動画の検証",
        "",
        "QA-555〜QA-557。合成DBで初回公開、承認を要する設定への変更、改訂、承認または差戻し、閲覧を確認した。版番号には設定保存も含む。画面と入力の原本は保存しない。",
        "",
        "独立した実行成果物に日本語字幕付き試作2編を収録した。全操作の案内・配布用プレーヤー・実データの撮影は対象外。",
        "",
        "| 分岐 | 操作 | 原画 | 復号 | 最低PSNR | 動画SHA-256 |",
        "|---|---:|---:|---:|---:|---|",
    ]
    for branch, item in receipt.items():
        info = item["film"]
        rows.append(
            f"| {branch} | {len(item['manifest']['steps'])} | 12 | {info['frames']} | {info['min_psnr']} | {info['sha256']} |"
        )
    (out / "tutorial.md").write_text("\n".join(rows) + "\n")


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("target", type=Path)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--readback", action="store_true")
    modes.add_argument("--check-attempt", type=int)
    args = parser.parse_args(argv)
    if args.check_attempt is not None:
        check(args.target, args.check_attempt)
    elif args.readback:
        readback(args.target, Path("build/evidence"), stamp())
    else:
        generate(args.target, stamp())


if __name__ == "__main__":
    main()
