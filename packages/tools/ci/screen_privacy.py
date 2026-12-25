"""掲載用PNGを文字認識し、合成の認証値・メールアドレスの写り込みを検査する。"""

import os
import re
import struct
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from time import monotonic

from packages.tools.ci.sanitize_evidence import EMAIL, JWT

# 公式の長尺画像25.1M画素は単独でも47秒を要した。4並列の小画像の
# 合計画素を24M未満に抑え、それ以上の単一画像は競合させない。
LARGE_IMAGE_PIXELS = 6_000_000
FIXTURES = re.compile(r"(?i)(?:browser|reader|review|login)[ -]?fixture|Bearer\s+\S+")


def inspect(path):
    result = subprocess.run(
        ["tesseract", str(path), "stdout", "-l", "eng"],
        capture_output=True,
        text=True,
        check=True,
        timeout=60,
        env=os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"},
    )
    return any(pattern.search(result.stdout) for pattern in (FIXTURES, EMAIL, JWT))


def png_pixels(path):
    with path.open("rb") as stream:
        header = stream.read(24)
    if len(header) != 24 or not header.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"):
        raise ValueError(f"掲載画像のPNG寸法が不正です: {path.name}")
    width, height = struct.unpack(">II", header[16:24])
    if not width or not height:
        raise ValueError(f"掲載画像のPNG寸法が不正です: {path.name}")
    return width * height


def verify(root, sample):
    started = monotonic()
    if not inspect(sample):
        raise ValueError("合成メールの写り込みを検出できません。")
    images = sorted(root.rglob("*.png"))
    if not images:
        raise ValueError("掲載画像がありません。")
    workers = min(4, max(1, getattr(os, "process_cpu_count", os.cpu_count)() or 1))
    small, large = [], []
    for path in images:
        pixels = png_pixels(path)
        if pixels >= LARGE_IMAGE_PIXELS:
            large.append((path, pixels))
        else:
            small.append(path)

    def require_clean(path, leaked):
        if leaked:
            raise ValueError(f"掲載画像に認証値・メールの候補があります: {path.name}")

    # 同じ原本・OCR設定を全画像に適用する。小画像の並列が終了するまで大画像を開始しない。
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for path, leaked in zip(small, pool.map(inspect, small), strict=True):
            require_clean(path, leaked)
    for path, pixels in large:
        print(f"大画像OCR開始: {path.name} / {pixels}画素", flush=True)
        start = monotonic()
        require_clean(path, inspect(path))
        print(f"大画像OCR完了: {path.name} / {monotonic() - start:.1f}秒", flush=True)
    print(f"画像OCR: {len(images)}件 / {workers}並列 / {monotonic() - started:.1f}秒 / 大画像{len(large)}件直列")


if __name__ == "__main__":
    verify(*map(Path, sys.argv[1:]))
