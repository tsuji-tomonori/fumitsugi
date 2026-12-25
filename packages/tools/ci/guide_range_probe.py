"""案内の観測式がある実行範囲をNode V8の実測と照合する（試験工程の成功とは別の指標）。"""

import hashlib
import json
import os
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import unquote, urlsplit


def digest(data):
    return hashlib.sha256(data).hexdigest()


def spans(text, marker):
    if not marker:
        raise ValueError("空の観測点は計測できません。")
    result = []
    position = 0
    while (start := text.find(marker, position)) >= 0:
        # NodeのoffsetはUTF-16コード単位。日本語・サロゲートペアをバイト数にしない。
        offset = len(text[:start].encode("utf-16-le")) // 2
        result.append((offset, offset + len(marker.encode("utf-16-le")) // 2))
        position = start + len(marker)
    if not result:
        raise ValueError("実装に存在しない観測点です。")
    return result


def ranges(script):
    result = []
    for function in script["functions"]:
        block = function["isBlockCoverage"]
        if type(block) is not bool or not function["ranges"]:
            raise ValueError("Nodeの実行範囲記録が不正です。")
        for item in function["ranges"]:
            start, end, count = item["startOffset"], item["endOffset"], item["count"]
            if any(type(n) is not int or n < 0 for n in (start, end, count)) or start >= end:
                raise ValueError("Nodeの実行範囲記録が不正です。")
            result.append((start, end, count, block))
    return result


def range_segments(interval, measured):
    """狭い子範囲を優先し、親funcが実行済みというだけで未実行分岐を合格にしない。"""
    start, end = interval
    points = sorted({start, end, *(p for a, b, _, _ in measured for p in (a, b) if start < p < end)})
    states = []
    for left, right in zip(points, points[1:], strict=False):
        candidates = [(b - a, n, block) for a, b, n, block in measured if a <= left and right <= b]
        if not candidates:
            states.append(None)
            continue
        finest = min(r[0] for r in candidates)
        selected = [(n, block) for length, n, block in candidates if length == finest]
        if any(n == 0 for n, _ in selected):
            states.append(False)
        elif all(block for _, block in selected):
            states.append(True)
        else:
            states.append(None)
    return states


def range_status(interval, measured):
    states = range_segments(interval, measured)
    if any(state is False for state in states):
        return False
    return True if states and all(state is True for state in states) else None


def covered_sources(directory, root, files):
    measured = {file: [] for file in files}
    root = root.resolve()
    for coverage in sorted(directory.glob("coverage-*.json")):
        data = json.loads(coverage.read_text(encoding="utf-8"))
        for script in data["result"]:
            parsed = urlsplit(script["url"])
            if parsed.scheme != "file" or parsed.netloc or parsed.query or parsed.fragment:
                continue
            file = Path(unquote(parsed.path)).resolve()
            if not file.is_relative_to(root):
                continue
            name = file.relative_to(root).as_posix()
            if name in measured:
                measured[name].append(ranges(script))
    return measured


def measure(command, root, observations, *, env=None):
    """新規の一時ディレクトリで本物のNodeを起動し、失敗・別ソースの計測を結果にしない。"""
    root = root.resolve()
    observations = tuple(tuple(row) for row in observations)
    if not observations or len(set(observations)) != len(observations):
        raise ValueError("計測対象の欠落または重複があります。")
    files = {}
    for _, file, marker in observations:
        source = (root / file).resolve()
        if not source.is_relative_to(root) or source.suffix != ".cjs" or not source.is_file():
            raise ValueError("計測対象のソースがありません。")
        if file not in files:
            files[file] = source.read_bytes()
        spans(files[file].decode("utf-8"), marker)
    with tempfile.TemporaryDirectory(prefix="fumitsugi-guide-range-") as temporary:
        coverage = Path(temporary)
        subprocess.run(command, cwd=root, env=(env or os.environ) | {"NODE_V8_COVERAGE": temporary}, check=True)
        if any((root / file).read_bytes() != data for file, data in files.items()):
            raise ValueError("実行の前後で計測対象のソースが異なります。")
        measured = covered_sources(coverage, root, files)
    rows = []
    for condition, file, marker in observations:
        points = spans(files[file].decode("utf-8"), marker)
        outcomes = []
        for point in points:
            matches = [range_status(point, sample) for sample in measured[file]]
            outcomes.append(
                True if True in matches else False if matches and all(x is False for x in matches) else None
            )
        status = (
            "全実行範囲あり"
            if all(x is True for x in outcomes)
            else "一部実行範囲あり"
            if True in outcomes
            else "未実行範囲"
            if all(x is False for x in outcomes)
            else "未計測"
        )
        rows.append(
            {"condition": condition, "file": file, "marker": marker, "status": status, "occurrences": outcomes}
        )
    return {
        "scope": "Nodeの実行範囲。assert式の評価結果・ブラウザーDOMの内部処理・物理端末を証明しない。",
        "files": {file: digest(data) for file, data in files.items()},
        "rows": rows,
    }
