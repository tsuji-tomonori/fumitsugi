"""同じ配布版の独立した合成DBで通常画面を撮影し、全工程の原本を照合する。"""

import ast
import json
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
from time import monotonic

from packages.tools.ci.browser_trace import checked_stage
from packages.tools.ci.browser_trace import inventory as python_inventory
from packages.tools.ci.guide_images import IDS, png_dimensions
from packages.tools.ci.guide_range_probe import range_status
from packages.tools.ci.guide_stage_ranges import checked_samples, collected
from packages.tools.ci.guide_traceability import load

# ログイン、初回組織、公開から取消までを同一DBに残す。各組内の実行順はportal.cjsに従う。
PARTS = (
    ("journey", "publication"),
    ("editor",),
    ("attachments",),
    ("audit",),
    ("operations",),
    ("trace",),
    ("forms",),
    ("knowledge",),
)
# 初回のPyodide起動が他工程と重なる時刻に、12秒制限の整形編集と添付を置かない。
ORDER = ("journey", "audit", "editor", "knowledge", "forms", "trace", "operations", "attachments")
PORTS = ("8042", "8044", "8045", "8046", "8047", "8048", "8049", "8050")
ENTRY = "tests/e2e/portal.cjs"
OUT = Path("build/evidence")
IMAGES = OUT / "screenshots"
HTTP = OUT / "browser.jsonl"


def fingerprint(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def inventory(checkout):
    """分割指定とは別に、入口、呼出位置、画面台帳から元の全量を求める。"""
    code = (checkout / ENTRY).read_text()
    names = list(re.finditer(r'await scenario\("([a-z]+)",', code))
    if [match[1] for match in names] != [name for part in PARTS for name in part]:
        raise ValueError("ポータルの導線の欠落・重複・順序違いです。")
    calls = {}
    for marker, end in zip(names, [m.start() for m in names[1:]] + [len(code)], strict=True):
        calls[marker[1]] = [
            (len(code[: match.start()].encode("utf-16-le")) // 2, match[1])
            for match in re.compile(r'require\("(\./[^"]+\.cjs)"\)').finditer(code, marker.end(), end)
        ]
        if not calls[marker[1]]:
            raise ValueError("呼出のない空の導線です。")
    stages = load(checkout / "tests/e2e/screen_stages.json")
    screens = load(checkout / "tests/e2e/screens.json")
    return calls, {key for key in screens if stages.get(key, "portal") == "portal"}


def filenames(ids):
    return {f"{key}.png" for key in ids} | {
        f"guide-images/{key}-{mode}-{kind}.png"
        for key in set(ids).intersection(IDS)
        for mode in ("light", "dark")
        for kind in ("original", "marked")
    }


def image_digest(directory, names):
    result = {}
    for name in sorted(names):
        path = directory / name
        png_dimensions(path)
        result[name] = sha256(path.read_bytes()).hexdigest()
    return fingerprint(result)


def observed_calls(samples, calls, selection):
    found = []
    for name, points in calls.items():
        for offset, module in points:
            hit = any(range_status((offset, offset + 7), sample) is True for sample in samples)
            if hit != (name in selection):
                raise ValueError(f"実行したNode呼出が導線と一致しません。{name} {module}")
            if hit:
                found.append([name, offset, module])
    return found


def checked_nodes(nodes, part):
    if [row["name"] for row in nodes] != list(part) or any(
        not row["images"] or type(row["elapsed_ms"]) is not int or row["elapsed_ms"] <= 0 for row in nodes
    ):
        raise ValueError("撮影導線が欠落・重複・未完了です。")
    return [value for row in nodes for value in row["images"]]


def merge_trace(rows, source, files):
    arcs = defaultdict(set)
    versions = set()
    injections = 0
    for port, row in zip(PORTS, rows, strict=True):
        versions.add(checked_stage(row, "portal", port, source, files))
        injections += row["injections"]
        for name, positions in row["arcs"].items():
            arcs[name].update(map(tuple, positions))
    if len(versions) != 1:
        raise ValueError("実行したPythonの版が異なります。")
    return rows[0] | {
        "injections": injections,
        "arcs": {name: list(map(list, sorted(points))) for name, points in arcs.items()},
    }


def check_result(data, source, attempt, checkout, out, ranges, trace):
    calls, screens = inventory(checkout)
    if (
        data["source"] != source
        or type(data["attempt"]) is not int
        or data["attempt"] != attempt
        or type(data["workers"]) is not int
        or not 1 <= data["workers"] <= len(PARTS)
        or data["trace"] != fingerprint(trace)
        or data["ranges"] != fingerprint(ranges)
    ):
        raise ValueError("通常画面の分割計測の版・試行・実行範囲が一致しません。")
    remaining = (out / "browser.jsonl").read_bytes().splitlines(keepends=True)
    seen = []
    cursors = Counter()
    coverage_files = 0
    parts = data["parts"]
    if merge_trace([row["trace"] for row in parts], source, python_inventory(checkout)) != trace:
        raise ValueError("分割計測と合算したPythonの実行範囲が異なります。")
    for index, (part, row) in enumerate(zip(PARTS, data["parts"], strict=True)):
        ids = checked_nodes(row["nodes"], part)
        if not set(ids) <= screens:
            raise ValueError("未登録の撮影画像です。")
        seen.extend(ids)
        size = row["http_lines"]
        if type(size) is not int or size <= 0 or row["samples"].keys() != ranges["ranges"].keys():
            raise ValueError("分割計測の通信・Node計測数が不正です。")
        section, remaining = remaining[:size], remaining[size:]
        samples = {}
        for name, count in row["samples"].items():
            if type(count) is not int or count < 0:
                raise ValueError("分割計測の実行範囲数が不正です。")
            start = cursors[name]
            cursors[name] += count
            samples[name] = ranges["ranges"][name][start : cursors[name]]
            if len(samples[name]) != count:
                raise ValueError("分割計測の実行範囲が不足しています。")
        if type(row["coverage_files"]) is not int or row["coverage_files"] <= 0:
            raise ValueError("分割計測の原本がありません。")
        coverage_files += row["coverage_files"]
        if (
            row["source"] != source
            or type(row["attempt"]) is not int
            or row["attempt"] != attempt
            or row["port"] != PORTS[index]
            or row["result"] != "成功"
            or len(section) != size
            or row["http"] != sha256(b"".join(section)).hexdigest()
            or row["images"] != image_digest(out / "screenshots", filenames(ids))
            or row["ranges"] != fingerprint(samples)
            or row["calls"] != observed_calls(samples[ENTRY], calls, part)
        ):
            raise ValueError("通常画面の工程・通信・原画または実行範囲が一致しません。")
    if (
        Counter(seen) != Counter(screens)
        or any(cursors[key] != len(samples) for key, samples in ranges["ranges"].items())
        or coverage_files != ranges["coverage_files"]
        or remaining
    ):
        raise ValueError("通常画面の全画像・通信・計測の欠落または重複です。")


@contextmanager
def server(directory, env, port):
    if port == PORTS[0]:
        yield
        return
    for name in ("packages", "tests"):
        (directory / name).symlink_to(Path(name).resolve(), target_is_directory=True)
    with (
        (directory / "server.log").open("xb") as log,
        subprocess.Popen(
            [sys.executable, "-m", "tests.e2e.server"],
            cwd=directory,
            env=env | {"FUMITSUGI_APPROVAL_GRAPH_ENABLED": "1", "TRACE_BROWSER": "1", "RECORD_BROWSER": "1"},
            stdout=log,
            stderr=subprocess.STDOUT,
        ) as process,
    ):
        try:
            subprocess.run(
                ["curl", "-fsS", "--retry", "8", "--retry-connrefused", f"http://127.0.0.1:{port}/"],
                stdout=subprocess.DEVNULL,
                check=True,
            )
            if process.poll() is not None:
                raise RuntimeError("隔離サーバーの起動に失敗しました。")
            yield
        finally:
            process.terminate()


def collect(index, root, env, expected, calls, screens):
    part, port = PARTS[index], PORTS[index]
    workspace = root / str(index)
    workspace.mkdir()
    directory = Path.cwd() if not index else workspace
    config = json.loads(env["FUMITSUGI_E2E_TRACE"]) | {"port": port, "output": str(workspace / "trace.json")}
    target = workspace / "measurement.json"
    browser = env | {
        "FUMITSUGI_PORTAL_PART": ",".join(part),
        "FUMITSUGI_TEST_PORT": port,
        "FUMITSUGI_PORTAL_REPORT": str(target),
        "FUMITSUGI_E2E_TRACE": json.dumps(config),
        "NODE_V8_COVERAGE": str(workspace / "ranges"),
    }
    with server(directory, browser, port):
        subprocess.run(["node", ENTRY], cwd=directory, env=browser, check=True)
    result = load(target)
    source = config["source"]
    attempt = int(env["GITHUB_RUN_ATTEMPT"])
    if (
        result["source"] != source
        or type(result["attempt"]) is not int
        or result["attempt"] != attempt
        or result["port"] != port
    ):
        raise ValueError("通常画面の分割実行元が一致しません。")
    ids = checked_nodes(result["nodes"], part)
    images = filenames(ids)
    if not set(ids) <= screens or len(set(ids)) != len(ids):
        raise ValueError("分割導線の画面名に重複または余剰があります。")
    folder = directory / IMAGES
    if index and {p.relative_to(folder).as_posix() for p in folder.rglob("*") if not p.is_dir()} != images:
        raise ValueError("分割導線に登録外のファイルがあります。")
    http = (directory / HTTP).read_bytes()
    if not http.endswith(b"\n") or not any(isinstance(json.loads(line), list) for line in http.splitlines()):
        raise ValueError("分割導線の通信記録がありません。")
    measurement = {
        "command": ["node", ENTRY],
        **collected(workspace / "ranges", Path.cwd(), expected["files"]["portal"]),
    }
    checked_samples(measurement, "portal", expected, official=True)
    samples = measurement["ranges"][ENTRY]
    row = result | {
        "result": "成功",
        "http_lines": len(http.splitlines()),
        "http": sha256(http).hexdigest(),
        "images": image_digest(folder, images),
        "samples": {name: len(group) for name, group in measurement["ranges"].items()},
        "coverage_files": measurement["coverage_files"],
        "ranges": fingerprint(measurement["ranges"]),
        "trace": load(workspace / "trace.json"),
        "calls": observed_calls(samples, calls, part),
    }
    return row, measurement, http, folder, images


def capture(env, expected, workers):
    if (
        type(workers) is not int
        or not 1 <= workers <= len(PARTS)
        or any(env.get(key) for key in ("WIKI_DB", "WIKI_OBJECTS", "DSQL_HOST", "BODY_BUCKET", "QUEUE_URL"))
    ):
        raise ValueError("通常画面の分割数または隔離先が不正です。")
    calls, screens = inventory(Path.cwd())
    config = json.loads(env["FUMITSUGI_E2E_TRACE"])
    started = monotonic()
    with tempfile.TemporaryDirectory() as scratch:
        root = Path(scratch)
        with ThreadPoolExecutor(max_workers=workers) as pool:
            indexes = {part[0]: index for index, part in enumerate(PARTS)}
            if Counter(ORDER) != Counter(indexes.keys()):
                raise ValueError("撮影の実行順に不足・重複があります。")
            futures = {
                name: pool.submit(collect, indexes[name], root, env, expected, calls, screens) for name in ORDER
            }
            results = [futures[part[0]].result() for part in PARTS]
        traces = merge_trace([item[0]["trace"] for item in results], config["source"], config["inventory"])
        samples = {
            "command": ["node", ENTRY],
            "coverage_files": sum(item[1]["coverage_files"] for item in results),
            "ranges": {
                name: [sample for item in results for sample in item[1]["ranges"][name]]
                for name in expected["files"]["portal"]
            },
        }
        if Counter(image for item in results for image in item[4]) != Counter(filenames(screens)):
            raise ValueError("分割画像の不足・余剰・重複があります。")
        with HTTP.open("ab") as output:
            for _, _, http, folder, images in results[1:]:
                for name in sorted(images):
                    with (folder / name).open("rb") as src, (IMAGES / name).open("xb") as dest:
                        shutil.copyfileobj(src, dest)
                output.write(http)
        receipt = {
            "source": config["source"],
            "attempt": int(env["GITHUB_RUN_ATTEMPT"]),
            "workers": workers,
            "trace": fingerprint(traces),
            "ranges": fingerprint(samples),
            "parts": [item[0] for item in results],
        }
        check_result(receipt, config["source"], receipt["attempt"], Path.cwd(), OUT, samples, traces)
        with Path(config["output"]).open("x") as stream:
            json.dump(traces, stream)
    return {"elapsed_ms": round((monotonic() - started) * 1000), "shards": receipt}, samples


def session_boundary(checkout, trace):
    root = checkout / "packages/frontend/src/web_app"
    [file] = root.rglob("session.py")
    tree = ast.parse(file.read_text())
    [access] = [f for f in tree.body if isinstance(f, ast.FunctionDef) and f.name == "current_access"]
    [request] = [f for f in tree.body if isinstance(f, ast.AsyncFunctionDef) and f.name == "request"]
    [denied] = [node for node in ast.walk(access) if isinstance(node, ast.Raise)]
    [guard] = [node for node in access.body if isinstance(node, ast.If) and denied in node.body]
    last = request.body[-2]
    if not isinstance(last, ast.Expr) or ast.unparse(last.value) != "current_access()":
        raise ValueError("応答を返す直前の利用者確認がありません。")
    required = {(guard.lineno, denied.lineno), (denied.lineno, -access.lineno), (last.lineno, -request.lineno)}
    positions = trace["arcs"].get(file.relative_to(root).as_posix(), [])
    if not required <= set(map(tuple, positions)):
        raise ValueError("応答取得後の利用者変更と拒否の実行範囲が不足しています。")


def check_capture(root, checkout, source, attempt):
    out = root / OUT
    receipt = load(out / "browser-run.json")
    [row] = [stage for stage in receipt["stages"] if stage["id"] == "portal"]
    ranges = load(out / "guide-node-ranges.json")["stage_samples"]["portal"]
    trace = load(out / "browser-python-trace.json")["stages"]["portal"]
    check_result(row["shards"], source, attempt, checkout, out, ranges, trace)
    session_boundary(checkout, row["shards"]["parts"][0]["trace"])
