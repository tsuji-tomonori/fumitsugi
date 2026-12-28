"""一時データだけを使い、手元のブラウザーで合成利用者の操作を試す。"""

import os
import signal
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
        command = [sys.executable, "-m", "tests.e2e.server"]
        with subprocess.Popen(command, env=env, start_new_session=True) as server:
            try:
                code = server.wait()
            except KeyboardInterrupt:
                server.terminate()
                return
            if code:
                raise subprocess.CalledProcessError(code, command)


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, signal.default_int_handler)
    run()
