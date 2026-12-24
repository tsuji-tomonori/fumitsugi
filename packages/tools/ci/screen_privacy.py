"""掲載用PNGを文字認識し、合成の認証値・メールアドレスの写り込みを検査する。"""

import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from time import monotonic

from packages.tools.ci.sanitize_evidence import EMAIL, JWT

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


def verify(root, sample):
    started = monotonic()
    if not inspect(sample):
        raise ValueError("合成メールの写り込みを検出できません。")
    images = sorted(root.rglob("*.png"))
    if not images:
        raise ValueError("掲載画像がありません。")
    workers = min(4, max(1, getattr(os, "process_cpu_count", os.cpu_count)() or 1))
    # 画像ごとの独立OCR。全画像・陽性対照・同じ検出規則を維持し、OCR内部の過剰並列を抑える。
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for path, leaked in zip(images, pool.map(inspect, images), strict=True):
            if leaked:
                raise ValueError(f"掲載画像に認証値・メールの候補があります: {path.name}")
    print(f"画像OCR: {len(images)}件 / {workers}並列 / {monotonic() - started:.1f}秒")


if __name__ == "__main__":
    verify(*map(Path, sys.argv[1:]))
