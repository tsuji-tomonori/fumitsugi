"""掲載用PNGを文字認識し、合成の認証値・メールアドレスの写り込みを検査する。"""

import re
import subprocess
import sys
from pathlib import Path

from packages.tools.ci.sanitize_evidence import EMAIL, JWT

FIXTURES = re.compile(r"(?i)(?:browser|reader|review|login)[ -]?fixture|Bearer\s+\S+")


def inspect(path):
    result = subprocess.run(
        ["tesseract", str(path), "stdout", "-l", "eng"], capture_output=True, text=True, check=True, timeout=60
    )
    return any(pattern.search(result.stdout) for pattern in (FIXTURES, EMAIL, JWT))


if __name__ == "__main__":
    root, sample = map(Path, sys.argv[1:])
    if not inspect(sample):
        raise ValueError("合成メールの写り込みを検出できません。")
    images = sorted(root.rglob("*.png"))
    if not images:
        raise ValueError("掲載画像がありません。")
    for path in images:
        if inspect(path):
            raise ValueError(f"掲載画像に認証値・メールの候補があります: {path.name}")
