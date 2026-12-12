"""固定依存の監査結果を失敗時も保存し、ブラウザー取得の一時障害だけを再試行する。"""

import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path


def transient(message):
    return bool(
        re.search(
            r"(?i)\b(?:ECONNRESET|ETIMEDOUT|EAI_AGAIN|502 Bad Gateway|503 Service Unavailable|504 Gateway Timeout)\b",
            message,
        )
    )


def browser(command, run=subprocess.run, wait=time.sleep):
    for attempt in range(3):
        result = run(command, capture_output=True, text=True)
        output = result.stdout + result.stderr
        print(output)
        if result.returncode == 0:
            return
        if attempt == 2 or not transient(output):
            raise RuntimeError("ブラウザー取得に失敗しました。")
        wait(2**attempt)


def audit(name, lock, requirements):
    dest = Path("build/dependencies")
    dest.mkdir(parents=True, exist_ok=True)
    raw = dest / (name + ".json")
    receipt = {
        "status": "取得失敗",
        "source": str(lock),
        "lock": None,
        "requirements": None,
    }
    try:
        raw.unlink(missing_ok=True)
        receipt["lock"] = hashlib.sha256(lock.read_bytes()).hexdigest()
        receipt["requirements"] = hashlib.sha256(requirements.read_bytes()).hexdigest()
        result = subprocess.run(
            [
                "uvx",
                "--python",
                "3.14",
                "pip-audit==2.10.0",
                "--disable-pip",
                "--no-deps",
                "-r",
                str(requirements),
                "-f",
                "json",
                "-o",
                str(raw),
            ],
            timeout=300,
        )
        receipt["exit"] = result.returncode
        if raw.exists():
            output = json.loads(raw.read_text())
            dependencies = output.get("dependencies") if isinstance(output, dict) else None
            if not isinstance(dependencies, list) or not all(isinstance(row, dict) for row in dependencies):
                raise ValueError("監査の結果形式が一致しません。")
            receipt["count"] = len(dependencies)
            if any(d.get("vulns") for d in dependencies):
                receipt["status"] = "脆弱性"
            elif (
                result.returncode == 0
                and dependencies
                and all("skip_reason" not in d and "vulns" in d for d in dependencies)
            ):
                receipt["status"] = "合格"
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        receipt["error"] = type(error).__name__
    finally:
        (dest / (name + "-result.json")).write_text(json.dumps(receipt, ensure_ascii=False, indent=2))
    return receipt["status"] == "合格"


if __name__ == "__main__":
    if len(sys.argv) > 1:
        browser(sys.argv[1:])
    else:
        temp = Path(os.environ["RUNNER_TEMP"])
        results = [
            audit(name, Path(lock), temp / (name + ".txt"))
            for name, lock in (("requirements", "uv.lock"), ("encoder", "packages/model/encoder/uv.lock"))
        ]
        if not all(results):
            raise SystemExit("固定依存の監査結果を確認してください。")
