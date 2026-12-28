"""一時データだけを使い、手元のブラウザーで合成利用者の操作を試す。"""

import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ADDRESS = "http://127.0.0.1:8042/"


def run():
    with TemporaryDirectory() as temp:
        root = Path(temp)
        env = {
            "PATH": os.defpath,
            "HOME": temp,
            "WIKI_DB": str(root / "local.sqlite"),
            "WIKI_OBJECTS": str(root / "objects"),
            "AWS_EC2_METADATA_DISABLED": "true",
        }
        print(f"合成環境 {ADDRESS} を開いてログインしてください。停止は Ctrl+C です。", flush=True)
        subprocess.run([sys.executable, "-m", "tests.e2e.server"], env=env, check=True)


if __name__ == "__main__":
    run()
