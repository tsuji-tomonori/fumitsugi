"""動画用の合成HTTP境界。通常の画面計測とは別プロセスで起動する。"""

import json
import os
import secrets
import socket
import subprocess
import sys
import threading
from http.server import ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit


def session(root):
    if socket.if_nameindex() != [(1, "lo")] or root.is_symlink() or set(root.iterdir()) != {root / "plan.json"}:
        raise ValueError("撮影にはループバックだけの新しい専用環境が必要です。")
    os.environ.clear()
    os.environ.update(
        HOME=str(root),
        TMPDIR=str(root),
        WIKI_DB=str(root / "local.sqlite"),
        WIKI_OBJECTS=str(root / "bodies"),
        AWS_EC2_METADATA_DISABLED="true",
    )
    from tests.e2e import server

    tickets = {secrets.token_hex(32): who for who in ("editor", "review", "reader")}

    class Private(server.Portal):
        def log_message(self, *args):
            pass

        def parse_request(self):
            if not super().parse_request():
                return False
            who = tickets.get(self.headers.get("X-Capture"))
            path = urlsplit(self.path).path
            api = path.startswith("/api/")
            static = (Path("packages/frontend/dist") / path.lstrip("/")).resolve()
            if (
                not who
                or self.headers.get("Host") != origin.split("//")[1]
                or not path.startswith("/")
                or path.startswith(("/login", "/fixture"))
                or (api and self.headers.get("Authorization") != f"Bearer {who}-fixture")
                or (
                    not api
                    and (
                        self.command != "GET"
                        or not static.is_relative_to(Path("packages/frontend/dist").resolve())
                    )
                )
                or self.command not in ("POST", "GET", "PUT")
            ):
                self.send_error(403)
                return False
            return True

    with ThreadingHTTPServer(("127.0.0.1", 0), Private) as local:
        origin = server.ORIGIN = "http://127.0.0.1:" + str(local.server_port)
        threading.Thread(target=local.serve_forever, daemon=True).start()
        plan = json.loads((root / "plan.json").read_text())
        try:
            subprocess.run(
                [sys.argv[2], "demo/operation.cjs", str(root)],
                input=json.dumps(dict(plan=plan, origin=origin, tickets={v: k for k, v in tickets.items()})),
                text=True,
                env=dict(
                    HOME=str(root),
                    TMPDIR=str(root),
                    PATH="/usr/bin:/bin",
                    NODE_PATH=sys.argv[3],
                    PLAYWRIGHT_BROWSERS_PATH=sys.argv[4],
                    LANG="C.UTF-8",
                ),
                check=True,
                timeout=360,
            )
        finally:
            local.shutdown()


if __name__ == "__main__":
    session(Path(sys.argv[1]))
