"""通常版の全撮影工程を対象に、逐次・並列の原本と集約を照合する。"""

import json
import subprocess
from contextlib import nullcontext
from copy import deepcopy
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

from packages.tools.ci import browser_runs
from packages.tools.ci import portal_shards as shards


def test_portal_shards(tmp_path, monkeypatch, expected_error):
    """開発者は分割した全導線の通信・原画・赤枠と実行範囲を同じ版と試行で漏れなく照合できる。"""
    root = Path.cwd()
    calls, screens = shards.inventory(root)
    names = [name for part in shards.PARTS for name in part]
    assert list(calls) == names and len(screens) > len(names)
    assert len(shards.filenames(screens)) > len(screens)
    assert len(set(shards.PORTS)) == len(shards.PARTS)
    monkeypatch.chdir(tmp_path)
    entry = Path(shards.ENTRY)
    entry.parent.mkdir(parents=True)
    entry.write_text("")
    with expected_error(ValueError, match="順序"):
        shards.inventory(tmp_path)
    code = "".join(f'await scenario("{name}",()=>require("./{name}.cjs"));\n' for name in names)
    entry.write_text(code.replace('require("./editor.cjs")', '""'))
    with expected_error(ValueError, match="空の導線"):
        shards.inventory(tmp_path)
    entry.write_text(code)
    entry.with_name("screens.json").write_text(json.dumps(dict.fromkeys([*names, "intake"], "画面")))
    entry.with_name("screen_stages.json").write_text('{"intake":"intake"}')
    monkeypatch.setattr(shards, "IDS", ["journey"])
    calls, screens = shards.inventory(tmp_path)
    assert screens == set(names)
    assert len(shards.filenames(screens)) == len(names) + 4
    source = {"sha": "1" * 40, "run": "42", "event": "local"}
    inventory = {"app.py": {"lines": 100}, "reader.py": {"lines": 10}}
    monkeypatch.setattr(shards, "python_inventory", lambda _: inventory)
    config = {
        "port": "8042",
        "inventory": inventory,
        "source": source,
        "stage": "portal",
        "output": str(tmp_path / "total.json"),
    }
    expected = {"files": {"portal": {shards.ENTRY: "x"}}, "lengths": {"portal": {shards.ENTRY: len(code)}}}
    env = {"GITHUB_RUN_ATTEMPT": "2", "FUMITSUGI_E2E_TRACE": json.dumps(config)}
    for workers in (0, True, 9):
        with expected_error(ValueError, match="隔離"):
            shards.capture(env, expected, workers)
    with expected_error(ValueError, match="隔離"):
        shards.capture(env | {"WIKI_DB": "shared"}, expected, 1)
    with expected_error(ValueError, match="未完了"):
        shards.checked_nodes([], shards.PARTS[0])
    with expected_error(ValueError, match="Node呼出"):
        shards.observed_calls([], calls, names)
    monkeypatch.setenv("FUMITSUGI_PORTAL_WORKERS", "3")
    with expected_error(ValueError, match="同時計測"):
        browser_runs.execute("portal")
    process = Mock()
    process.poll.return_value = None
    monkeypatch.setattr(subprocess, "Popen", lambda *args, **kwargs: nullcontext(process))
    mode = "正常"
    png = b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR" + (1).to_bytes(4) * 2 + b"\x00\x00\x00\x00IEND\xaeB\x60\x82"

    def run(command, *, check, cwd=None, env=None, stdout=None):
        if command[0] == "curl":
            return
        if mode == "失敗":
            raise subprocess.CalledProcessError(1, command)
        port = env["FUMITSUGI_TEST_PORT"]
        selection = env["FUMITSUGI_PORTAL_PART"].split(",")
        row = {
            "source": source,
            "attempt": 2,
            "port": port,
            "nodes": [{"name": name, "images": [name], "elapsed_ms": 100} for name in selection],
        }
        if mode == "実行元":
            row["attempt"] = 3
        if mode == "重複":
            row["nodes"][0]["images"] *= 2
        if mode == "衝突":
            row["nodes"][0]["images"] = ["journey"]
        Path(env["FUMITSUGI_PORTAL_REPORT"]).write_text(json.dumps(row))
        trace = {
            "stage": "portal",
            "source": source,
            "port": port,
            "injections": 1,
            "errors": 0,
            "versions": ["3.14.0"],
            "arcs": {"app.py": [[1, shards.PORTS.index(port) + 2]], "reader.py": [[1, 2]]},
        }
        Path(json.loads(env["FUMITSUGI_E2E_TRACE"])["output"]).write_text(json.dumps(trace))
        ranges = [
            {"startOffset": offset, "endOffset": offset + 7, "count": int(name in selection)}
            for name, points in calls.items()
            for offset, _ in points
        ]
        target = Path(env["NODE_V8_COVERAGE"])
        target.mkdir()
        script = {"url": entry.resolve().as_uri(), "functions": [{"ranges": ranges, "isBlockCoverage": True}]}
        (target / "coverage-1.json").write_text(json.dumps({"result": [script]}))
        images = shards.filenames({img for node in row["nodes"] for img in node["images"]})
        if mode == "余分":
            images.add("extra.png")
        for name in images:
            file = cwd / shards.IMAGES / name
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(png)
        (cwd / shards.HTTP).write_text(
            "" if mode == "空" else json.dumps([port, "GET", "/api/me", 200, []]) + "\n"
        )

    monkeypatch.setattr(subprocess, "run", run)
    for mode, error in (("実行元", "実行元"), ("重複", "画面名"), ("余分", "登録外"), ("空", "通信記録")):
        folder = tmp_path / mode
        folder.mkdir()
        with expected_error(ValueError, match=error):
            shards.collect(1, folder, env, expected, calls, screens)
    process.poll.return_value = 1
    with expected_error(RuntimeError, match="起動"):
        shards.collect(1, tmp_path, env, expected, calls, screens)
    process.poll.return_value = None
    assert shards.ORDER[:2] == ("journey", "audit")
    with monkeypatch.context() as context:
        context.setattr(shards, "ORDER", shards.ORDER[:-1] + shards.ORDER[:1])
        with expected_error(ValueError, match="実行順"):
            shards.capture(env, expected, 2)
    mode = "失敗"
    with expected_error(subprocess.CalledProcessError):
        shards.capture(env, expected, 3)
    assert not Path(config["output"]).exists()
    mode = "衝突"
    with expected_error(ValueError, match="分割画像"):
        shards.capture(env, expected, 3)
    mode = "正常"
    trace = SimpleNamespace(environment=lambda stage, original: env | {"FUMITSUGI_PORTAL_WORKERS": "3"})
    guide = SimpleNamespace(environment=lambda stage, original: original, expected=expected, stages={})
    record = browser_runs.execute("portal", trace=trace, guide_ranges=guide)
    receipt = record["shards"]
    sample = guide.stages["portal"]
    total = json.loads(Path(config["output"]).read_text())
    assert process.terminate.called and receipt["workers"] == 3
    assert [row["port"] for row in receipt["parts"]] == list(shards.PORTS)
    assert total["arcs"] == {"app.py": [[1, n] for n in range(2, 10)], "reader.py": [[1, 2]]}
    assert sample["coverage_files"] == len(shards.PARTS)
    assert {p.relative_to(shards.IMAGES).as_posix() for p in shards.IMAGES.rglob("*.png")} == shards.filenames(
        names
    )
    assert [json.loads(line)[0] for line in shards.HTTP.read_text().splitlines()] == list(shards.PORTS)
    for name, value in (
        ("browser-run", {"stages": [{"id": "portal", **record}]}),
        ("guide-node-ranges", {"stage_samples": {"portal": sample}}),
        ("browser-python-trace", {"stages": {"portal": total}}),
    ):
        (shards.OUT / (name + ".json")).write_text(json.dumps(value))
    session = tmp_path / "packages/frontend/src/web_app/apis/session.py"
    session.parent.mkdir(parents=True, exist_ok=True)
    code = "def current_access():\n    if disabled:\n        raise ValueError()\n    return current\nasync def request():\n    result = await receive()\n    current_access()\n    return result\n"
    session.write_text(code)
    positions = [[2, 3], [3, -1], [7, -5]]
    shards.session_boundary(tmp_path, {"arcs": {"apis/session.py": positions}})
    for i in range(len(positions)):
        with expected_error(ValueError, match="応答取得後"):
            shards.session_boundary(tmp_path, {"arcs": {"apis/session.py": positions[:i] + positions[i + 1 :]}})
    with expected_error(ValueError, match="応答取得後"):
        shards.check_capture(tmp_path, tmp_path, source, 2)
    session.write_text(code.replace("    current_access()", "    unchanged()"))
    with expected_error(ValueError, match="直前"):
        shards.session_boundary(tmp_path, {"arcs": {"apis/session.py": positions}})
    with monkeypatch.context() as patch:
        boundary = Mock()
        patch.setattr(shards, "session_boundary", boundary)
        shards.check_capture(tmp_path, tmp_path, source, 2)
        assert boundary.call_args.args == (tmp_path, receipt["parts"][0]["trace"])

    def check(data, measurement=sample, observed=total):
        shards.check_result(data, source, 2, tmp_path, shards.OUT, measurement, observed)

    for key, value in (
        ("source", source | {"sha": "2" * 40}),
        ("attempt", 1),
        ("workers", True),
        ("trace", ""),
        ("ranges", ""),
        ("parts", receipt["parts"][:-1]),
    ):
        with expected_error(ValueError):
            check(receipt | {key: value})
    for key, value in (
        ("source", source | {"run": "43"}),
        ("attempt", 1),
        ("port", "8051"),
        ("result", "取消"),
        ("nodes", []),
        ("http", ""),
        ("http_lines", 0),
        ("images", ""),
        ("calls", []),
        ("samples", {shards.ENTRY: 2}),
        ("samples", {shards.ENTRY: 9}),
        ("samples", {shards.ENTRY: -1}),
        ("coverage_files", 0),
        ("coverage_files", 2),
        ("ranges", ""),
    ):
        data = deepcopy(receipt)
        data["parts"][0][key] = value
        with expected_error(ValueError):
            check(data)
    for key, value in (("versions", ["3.15.0"]), ("arcs", {"app.py": [[2, 9]], "reader.py": [[1, 2]]})):
        data = deepcopy(receipt)
        data["parts"][1]["trace"][key] = value
        with expected_error(ValueError, match="Python"):
            check(data)
    data = deepcopy(receipt)
    data["parts"][1]["nodes"][0]["images"] = ["unknown"]
    with expected_error(ValueError, match="未登録"):
        check(data)
    with expected_error(ValueError, match="実行範囲"):
        check(receipt, sample | {"coverage_files": 1})
    with expected_error(ValueError, match="実行範囲"):
        check(receipt, observed=total | {"arcs": {}})
    with expected_error(FileExistsError):
        shards.capture(env, expected, 1)
    (shards.IMAGES / "journey.png").write_bytes(b"broken")
    with expected_error(ValueError, match="PNG"):
        check(receipt)
