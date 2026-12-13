"""ブラウザー内Pythonの観測を、ホスト側のカバレッジと分けて証跡にする。"""

import hashlib
import json
import re
from pathlib import Path

REPORT = Path("build/evidence/browser-python-trace.json")
SOURCE = Path("packages/frontend/src/web_app")
PRELOAD = Path("tests/e2e/browser_trace.cjs").resolve()


def inventory(checkout=Path(".")):
    files = {}
    for path in sorted((checkout / SOURCE).glob("*.py")):
        source = path.read_bytes()
        files[path.name] = {"sha256": hashlib.sha256(source).hexdigest(), "lines": len(source.splitlines())}
    if "app.py" not in files or len(files) < 2:
        raise ValueError("画面Pythonの正本が不足しています。")
    return files


def traced_app(expected):
    """テストサーバーだけで、照合したapp.pyに観測を前置する。"""
    raw = Path("packages/frontend/dist/app.py").read_bytes()
    files = inventory()
    if hashlib.sha256(raw).hexdigest() != expected or files["app.py"]["sha256"] != expected:
        raise ValueError("ブラウザーPythonの入口と正本のハッシュが異なります。")
    script = Path("tests/e2e/browser_trace.py").read_text()
    names = json.dumps(list(files))
    return (
        script
        + f"\ntrace_start({names})\n"
        + f"exec(compile({raw.decode('utf-8')!r}, 'app.py', 'exec'), globals())\n"
    ).encode("utf-8")


def checked_stage(row, stage, port, source, expected):
    if (
        set(row) != {"source", "stage", "port", "injections", "errors", "versions", "arcs"}
        or (row["source"], row["stage"], row["port"]) != (source, stage, port)
        or type(row["injections"]) is not int
        or row["injections"] < 1
        or type(row["errors"]) is not int
        or row["errors"] != 0
    ):
        raise ValueError("ブラウザーPythonの実行元、バンドル、工程または計測に不一致があります。")
    versions = row["versions"]
    if (
        not isinstance(versions, list)
        or len(versions) != 1
        or not isinstance(versions[0], str)
        or not re.fullmatch(r"3\.\d+\.\d+", versions[0])
    ):
        raise ValueError("ブラウザーPythonの実行版を確定できません。")
    arcs = row["arcs"]
    if not isinstance(arcs, dict) or "app.py" not in arcs or len(arcs) < 2 or not arcs.keys() <= expected.keys():
        raise ValueError("ブラウザーPythonの正本に対する実行観測が不足しています。")
    for name, pairs in arcs.items():
        if not isinstance(pairs, list) or not pairs:
            raise ValueError(f"ブラウザーPythonの実行明細がありません: {name}")
        seen = set()
        for pair in pairs:
            if (
                not isinstance(pair, list)
                or len(pair) != 2
                or any(type(line) is not int or not 0 < abs(line) <= expected[name]["lines"] for line in pair)
                or tuple(pair) in seen
            ):
                raise ValueError(f"ブラウザーPythonの遷移が不正または重複しています: {name}")
            seen.add(tuple(pair))
    return versions[0]


def check_report(report, source, checkout, hashes, ports):
    expected = inventory(checkout)
    if (
        set(report) != {"format", "source", "inventory", "stages"}
        or report["format"] != "chromium-pyodide-line-transitions-v1"
        or report["source"] != source
        or report["inventory"] != expected
        or any(hashes.get(name) != entry["sha256"] for name, entry in expected.items())
    ):
        raise ValueError("ブラウザーPythonの計測対象が配布元の正本と一致しません。")
    stages = report["stages"]
    if not isinstance(stages, dict) or stages.keys() != ports.keys():
        raise ValueError("ブラウザーPythonの工程に欠落または余剰があります。")
    if len({checked_stage(stages[stage], stage, port, source, expected) for stage, port in ports.items()}) != 1:
        raise ValueError("ブラウザーPythonの工程間で実行版が一致しません。")


class BrowserTrace:
    def __init__(self, directory, source, ports):
        self.directory = directory
        self.source = source
        self.ports = ports
        self.inventory = inventory()
        dist = Path("packages/frontend/dist")
        self.hashes = {name: hashlib.sha256((dist / name).read_bytes()).hexdigest() for name in self.inventory}
        if any(self.hashes[name] != entry["sha256"] for name, entry in self.inventory.items()):
            raise ValueError("ブラウザーPythonのテスト配布物が正本と一致しません。")

    def environment(self, stage, env):
        config = {
            "source": self.source,
            "stage": stage,
            "port": self.ports[stage],
            "inventory": self.inventory,
            "output": str(self.directory / (stage + ".json")),
        }
        return env | {
            "FUMITSUGI_E2E_TRACE": json.dumps(config),
            "NODE_OPTIONS": (env.get("NODE_OPTIONS", "") + f' --require="{PRELOAD}"').strip(),
        }

    def write(self, path=REPORT):
        report = {
            "format": "chromium-pyodide-line-transitions-v1",
            "source": self.source,
            "inventory": self.inventory,
            "stages": {
                stage: json.loads((self.directory / (stage + ".json")).read_text()) for stage in self.ports
            },
        }
        check_report(report, self.source, Path("."), self.hashes, self.ports)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(report, sort_keys=True, indent=2) + "\n")


def summary(report):
    lines = [
        "### Chromium内のPython実行観測",
        "",
        "行間遷移の観測数です。通常のPythonのC0/C1や全行の網羅率とは別です。",
        "",
        "| 工程 | PyodideのPython | 観測ファイル | 重複を除いた遷移 |",
        "| --- | --- | ---: | ---: |",
    ]
    total = len(report["inventory"])
    for stage, row in sorted(report["stages"].items()):
        arcs = row["arcs"]
        lines.append(f"| {stage} | {row['versions'][0]} | {len(arcs)}/{total} | {sum(map(len, arcs.values()))} |")
    return "\n".join(lines)


if __name__ == "__main__":
    print(summary(json.loads(REPORT.read_text())))
