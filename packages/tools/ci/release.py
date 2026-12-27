"""配備サイトの応答と検証済み統合版を照合する。"""

import argparse
import json
import re
import time
from pathlib import Path
from urllib.request import urlopen


def native_required():
    return json.loads((Path(__file__).resolve().parents[3] / "deploy/native-spreadsheet.json").read_text())[
        "enabled"
    ]


def marker(sha):
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("配備SHAが不正です。")
    return {"sha": sha}


def check(url, sha):
    with urlopen(f"{url.rstrip('/')}/release.json?sha={sha}", timeout=15) as response:
        if json.load(response) != marker(sha):
            raise ValueError("実サイトの配備SHAが不一致です。")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["write", "check"])
    parser.add_argument("target")
    parser.add_argument("sha")
    args = parser.parse_args()
    if args.command == "write":
        Path(args.target).write_text(json.dumps(marker(args.sha)) + "\n")
    else:
        for attempt in range(6):
            try:
                check(args.target, args.sha)
                break
            except OSError, ValueError:
                if attempt == 5:
                    raise
                time.sleep(5)
