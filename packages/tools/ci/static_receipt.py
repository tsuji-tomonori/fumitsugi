"""同じ検査入力で固定版と現在版を計測し、担当領域・例外・検出位置を記録する。"""

import argparse
import json
import os
import re
import subprocess
import tarfile
import tempfile
from collections import Counter
from pathlib import Path

from packages.tools.ci import static_checks as checks
from packages.tools.ci.obligation_scope import digest, load
from packages.tools.ci.provenance import identity
from packages.tools.design_docs import save

RECORD = "static-analysis.json"


def tracked(ref):
    names = subprocess.check_output(
        ["git", "ls-tree", "-rz", "--name-only", ref, "--", "packages", "tests", "conftest.py"]
    )
    return names.decode().rstrip("\0").split("\0")


def input_hashes(root, paths):
    areas, files = checks.scope(paths)
    result = {}
    for path in files:
        p = root / path
        if p.is_symlink():
            raise ValueError(f"検査ソースがリンクです。{path}")
        text = p.read_text()
        if path in areas:
            checks.review(text, path)
        result[path] = checks.sha(text)
    return result


def previous(dest, paths):
    with tempfile.TemporaryFile() as archive:
        subprocess.run(["git", "archive", checks.REFERENCE, "--", "packages", "tests"], stdout=archive, check=True)
        archive.seek(0)
        with tarfile.open(fileobj=archive, mode="r:") as tar:
            for path in paths:
                if path.endswith(".py"):
                    tar.extract(path, path=dest, filter="data")
    return checks.measure(dest, paths)


def inspect_measurements(measurements, paths):
    area, files = checks.scope(paths)
    if set(measurements) != set(checks.TOOLS):
        raise ValueError("検査器の実行原本が不足しています。")
    result = {}
    for tool, output in measurements.items():
        scope = files if tool == "ruff" else sorted(area)
        prefix = "lint" if tool == "ruff" else "types"
        if (
            set(output) != {"files", "probes", "diagnostics"}
            or output["files"] != scope
            or set(output["probes"]) != {prefix + "_" + name for name in area.values()}
        ):
            raise ValueError(f"検査対象の欠落・重複です。{tool}")
        expected = checks.EXPECTED[tool]
        for observed in output["probes"].values():
            if [line for line, _ in observed] != sorted(expected) or any(
                code not in expected[line] for line, code in observed
            ):
                raise ValueError(f"検出した対照の不一致です。{tool}")
        tests: Counter[tuple[str, str, str]] = Counter()
        for name, line, code, fingerprint in output["diagnostics"]:
            if (
                name not in scope
                or not code
                or type(line) is not int
                or line < 1
                or not re.fullmatch("[0-9a-f]{64}", fingerprint)
            ):
                raise ValueError("診断位置または内容が不正です。")
            tests[name, code, fingerprint] += 1
        result[tool] = tests
    return result


def browser_moves(paths, current):
    prefix = "packages/frontend/src/web_app/"
    result = {}
    for original in paths:
        if not original.startswith(prefix) or "/" in original[len(prefix) :] or original in current:
            continue
        matches = [p for p in current if p.startswith(prefix) and Path(p).name == Path(original).name]
        if len(matches) == 1 and matches[0] not in paths:
            result[original] = matches[0]
    return result


def compare(old, new, moves=None):
    for tool, observed in new.items():
        relocated: Counter[tuple[str, str, str]] = Counter()
        for (path, code, fingerprint), count in old[tool].items():
            relocated[(moves or {}).get(path, path), code, fingerprint] += count
        changes = observed - relocated
        if changes:
            raise ValueError(f"追加された静的診断です。{tool} {[(p, c) for p, c, _ in changes][:15]}")


def validate(data, source, attempt):
    expected = set("source attempt baseline versions files tools before after digest".split())
    if (
        set(data) != expected
        or data["source"] != source
        or type(data["attempt"]) is not int
        or data["attempt"] != attempt
        or attempt < 1
        or data["baseline"] != checks.REFERENCE
    ):
        raise ValueError("静的検査の実行・対象版・比較版が異なります。")
    if data["digest"] != digest({k: v for k, v in data.items() if k != "digest"}):
        raise ValueError("静的診断が変更されています。")
    root = Path.cwd()
    current = tracked(source["sha"])
    if (
        data["versions"] != checks.validate_versions(root, installed=False)
        or data["files"] != input_hashes(root, current)
        or data["tools"] != contract()
    ):
        raise ValueError("静的検査と対象ファイル・依存・規則が異なります。")
    baseline = tracked(checks.REFERENCE)
    old = inspect_measurements(data["before"], baseline)
    new = inspect_measurements(data["after"], current)
    compare(old, new, browser_moves(set(baseline), set(current)))
    return data


def contract():
    return {
        "strict": list(checks.STRICT),
        "mypy_path": "packages/frontend/src/web_app",
        "lint": checks.LINT,
        "control": digest([checks.PROBE, checks.LINT_PROBE]),
    }


def generate(target, source, attempt):
    root = Path.cwd()
    paths = tracked(source["sha"])
    versions = checks.validate_versions(root)
    hashes = input_hashes(root, paths)
    with tempfile.TemporaryDirectory() as name:
        before = previous(Path(name), tracked(checks.REFERENCE))
    after = checks.measure(root, paths)
    data = dict(
        source=source,
        attempt=attempt,
        baseline=checks.REFERENCE,
        versions=versions,
        tools=contract(),
        files=hashes,
        before=before,
        after=after,
    )
    data["digest"] = digest(data)
    validate(data, source, attempt)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data, sort_keys=True, ensure_ascii=False) + "\n")
    print(f"配布・開発コードの検査対象 {len(hashes)} ファイル")
    for name, output in after.items():
        print(
            f"{name}　対象 {len(output['files'])}　対照 {len(output['probes'])}　既存診断 {len(output['diagnostics'])}　追加 0"
        )


def markdown(data):
    yield "# 配布・開発コードの静的検査"
    yield ""
    yield f"版 {data['source']['sha']}　実行 {data['source']['run']}　試行 {data['attempt']}"
    yield f"比較元 {data['baseline']}　[検査入力・対照・診断位置の全記録]({RECORD})"
    yield ""
    yield "実配布と開発ツールを同じ固定依存で比較。既存分はファイル・規則番号・該当行の内容と診断文が同じ残件に限定する。同じ件数でも差し替えを認めない。"
    yield "既存分にはブラウザー固有のモジュール、独立環境の依存、動的な属性や組合せ、型注釈不足がある。互換性を保って段階的に減らす。型安全の証明や診断ゼロの判定には使わない。"
    yield ""
    yield "Pyrightの基本検査とmypyの注釈なし関数の検査を全領域で行う。規程判定と公開応答の宣言はより厳格に検査する。"
    yield "追加の厳格検査　" + "、".join(checks.STRICT)
    yield f"Ruffの追加規則　{checks.LINT}。PT018は一つの検査式に対する複数観測の実行証跡を維持するため保留。テストにも追加規則を適用する。"
    yield "Lambda SDKは同じ互換系列のスタブを明示する。tyは既存の注釈あり・推論のみのSDK比較と規程判定に使用し、診断範囲の違いを独立に確認する。"
    yield "配布画面はPythonで実装しており、独自の公開JS・Tailwindは対象外。導入時に対象を追加する。"
    yield ""
    yield "| 検査器 | 対象 | 対照領域 | 比較元の診断 | 現在の診断 | 新規 |"
    yield "|---|---:|---:|---:|---:|---:|"
    for tool in checks.TOOLS:
        info = data["after"][tool]
        yield f"| {tool} {data['versions'][tool]} | {len(info['files'])} | {len(info['probes'])} | {len(data['before'][tool]['diagnostics'])} | {len(info['diagnostics'])} | 0 |"
    yield ""
    yield "## 対象と検出件数"
    yield ""
    yield "| 領域 | ファイル | mypy | Pyright | Ruff |"
    yield "|---|---|---:|---:|---:|"
    roles, files = checks.scope(data["files"])
    totals = {tool: Counter(r[0] for r in rec["diagnostics"]) for tool, rec in data["after"].items()}
    for path in files:
        counts = [str(totals[t][path]) if t == "ruff" or path in roles else "対象外" for t in checks.TOOLS]
        yield f"| {roles.get(path, '試験')} | {path} | {' | '.join(counts)} |"


def write(out, graph):
    data = load(out / RECORD)
    if data["attempt"] > graph["attempt"]:
        raise ValueError("静的検査の生成元が未来の試行です。")
    validate(data, graph["source"], data["attempt"])
    save(out / "static-analysis.md", markdown(data))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("target", type=Path)
    parser.add_argument("--check-attempt", type=int)
    args = parser.parse_args(argv)
    source = identity()
    attempt = int(os.environ["GITHUB_RUN_ATTEMPT"])
    if args.check_attempt is None:
        generate(args.target, source, attempt)
    elif 1 <= args.check_attempt <= attempt:
        validate(load(args.target), source, args.check_attempt)
    else:
        raise ValueError("静的検査の生成元試行が不正です。")


if __name__ == "__main__":
    main()
