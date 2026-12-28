"""ブラウザーの合成操作画像を検査し、同じ画像を本番から取得する。"""

import argparse
import json
import shutil
import struct
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

from packages.frontend.src.web_app.runtime.guide import GUIDES, PUBLIC_GUIDES

IDS = [key for steps in GUIDES.values() for _, key, _ in steps] + list(PUBLIC_GUIDES)
FILES = {
    f"{key}-{mode}-{kind}.png" for key in IDS for mode in ("light", "dark") for kind in ("original", "marked")
}


def png_dimensions(path):
    if not path.is_file() or path.is_symlink():
        raise ValueError(f"実画面の画像がありません。{path.name}")
    data = path.read_bytes()
    if (
        len(data) <= 32
        or not data.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
        or not data.endswith(b"\x00\x00\x00\x00IEND\xaeB\x60\x82")
    ):
        raise ValueError(f"PNG形式ではありません: {path.name}")
    dimensions = struct.unpack(">II", data[16:24])
    if not all(dimensions):
        raise ValueError(f"PNG形式の画像寸法が不正です: {path.name}")
    return dimensions


def manifest(directory):
    if not directory.is_dir() or directory.is_symlink() or {p.name for p in directory.iterdir()} != FILES:
        raise ValueError("手順の画像が不足しているか、余分な画像があります。")
    hashes, dimensions = {}, {}
    for name in sorted(FILES):
        path = directory / name
        dimensions[name] = png_dimensions(path)
        hashes[name] = sha256(path.read_bytes()).hexdigest()
    if len(set(hashes.values())) != len(hashes):
        raise ValueError("手順・テーマ・枠の異なる画像が重複しています。")
    for name, size in dimensions.items():
        if name.endswith("-original.png"):
            marked = dimensions[name.replace("-original.png", "-marked.png")]
            if marked != size:
                raise ValueError(f"原画と赤枠の画像寸法が一致しません。{name}: {size} != {marked}")
    return hashes


def verify_public(directory, portal, sha):
    hashes = manifest(directory)

    def check(item):
        name, expected = item
        with urlopen(f"{portal.rstrip('/')}/guide-images/{name}?sha={sha}", timeout=25) as response:
            if (
                response.headers.get_content_type() != "image/png"
                or sha256(response.read()).hexdigest() != expected
            ):
                raise ValueError(f"配備画像が一致しません: {name}")

    with ThreadPoolExecutor(max_workers=6) as pool:
        list(pool.map(check, hashes.items()))
    return {"sha": sha, "images": hashes}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    operation = parser.add_mutually_exclusive_group(required=True)
    operation.add_argument("--install", type=Path)
    operation.add_argument("--portal")
    parser.add_argument("--sha")
    args = parser.parse_args()
    if args.install:
        manifest(args.directory)
        shutil.copytree(args.directory, args.install, dirs_exist_ok=True)
    else:
        print(json.dumps(verify_public(args.directory, args.portal, args.sha), sort_keys=True))
