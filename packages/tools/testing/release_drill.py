"""配布物を提供中の試験サイトで、版ずれの検知と復旧を実測する。"""

import json
import os
from pathlib import Path

from packages.tools.ci.provenance import identity
from packages.tools.ci.release import check, marker

if __name__ == "__main__":
    url = "http://127.0.0.1:8042"
    source = identity()
    target = Path("packages/frontend/dist/release.json")
    sha = source["sha"]
    original = json.dumps(marker(sha))
    target.write_text(original)
    check(url, sha)
    try:
        target.write_text(json.dumps(marker(("a" if sha[0] != "a" else "b") * 40)))
        try:
            check(url, sha)
        except ValueError as exc:
            if str(exc) != "実サイトの配備SHAが不一致です。":
                raise
        else:
            raise ValueError("配備版の誤りを見逃しました。")
    finally:
        target.write_text(original)
    check(url, sha)
    Path("build/evidence/recovery.json").write_text(
        json.dumps(
            {
                "source": source,
                "environment": "ローカル配布E2E",
                "observations": ["配布版一致", "版不一致を拒否", "切り戻し後の版一致"],
                "browser_job": os.environ["GITHUB_JOB"],
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n"
    )
