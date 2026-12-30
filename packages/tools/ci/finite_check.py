"""有限の遷移グラフをTLCで閉じ、生成したITFと独立例・確定行を照合する。"""

import argparse
import hashlib
import json
import os
import re
import subprocess
import tempfile
import time
from pathlib import Path

from packages.tools.ci.finite_traces import NODE, ROOT, plan, validate_itf
from packages.tools.ci.native_distribution import attempt
from packages.tools.ci.obligation_scope import digest, unique
from packages.tools.ci.provenance import identity
from packages.tools.design_docs import save

VERSION = "0.34.0"
FILE = "finite-models.json"
CONFIG = {"workers": "2", "maxHeap": "-Xmx2G", "stackSize": "-Xss12m"}
# 最大操作数、生成数、相異なる状態数、初期状態を含めた深さ。Noneは到達集合が有限。
FLOOR = {
    "access": (16, 68, 57, 17),
    "admin": (16, 705, 109, 17),
    "approval_graph": (None, 282, 28, 7),
    "approval_graph_layers": (None, 10064, 774, 18),
    "decision_race": (None, 7, 3, 2),
    "document_authorization": (None, 7, 5, 4),
    "publication": (10, 488557, 78656, 11),
    "storage_governance": (5, 91561, 11510, 6),
    "storage_records": (6, 39201, 5783, 7),
    "suspension": (10, 79424, 10523, 11),
}


def inventory(root=ROOT):
    paths = sorted(root.rglob("*.qnt"))
    if paths != sorted(root / (key + ".qnt") for key in FLOOR):
        raise ValueError(f"有限検査の未対応・欠落モデルです。{paths}")
    return paths


def finite(path, negative=False):
    model = path.read_text()
    steps = FLOOR[path.stem][0]
    if negative:
        guard = "state.audits <= 1"
        if path.stem != "decision_race" or model.count(guard) != 1:
            raise ValueError("反例の対象が一致しません。")
        return model.replace(guard, "state.audits == 0")
    if steps is None:
        return model
    body, end = model.rstrip().rsplit("}", 1)
    if end:
        raise ValueError("モデルの終端が不正です。")
    return (
        body
        + f"""
  var depth: int
  action finiteInit = all {{ init, depth' = 0 }}
  action finiteStep = all {{ depth < {steps}, step, depth' = depth + 1 }}
}}
"""
    )


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def case(path, negative=False):
    limit = FLOOR[path.stem][0]
    args = [
        "verify",
        path.name,
        "--backend=tlc",
        "--invariant=safe",
        "--verbosity=3",
        "--apalache-version=0.62.4",
        "--tlc-config=config.json",
    ]
    if limit:
        args.extend(["--init=finiteInit", "--step=finiteStep"])
    return dict(
        file=str(path),
        original=sha(path.read_text()),
        input=sha(finite(path, negative)),
        args=args,
        bound=limit,
        negative=negative,
        typecheck=["typecheck", path.name],
    )


def trace_command(step):
    return [
        "test",
        str(ROOT / (step["model"] + ".qnt")),
        "--backend=typescript",
        "--seed=42",
        "--match=^" + step["name"] + "$",
        "--out-itf={test}.itf.json",
    ]


def command(binary, arguments, directory):
    started = time.monotonic()
    try:
        run = subprocess.run(
            [binary, *arguments],
            cwd=directory,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            timeout=180,
            check=False,
            env=os.environ | {"NO_COLOR": "1", "JAVA_TOOL_OPTIONS": "-XX:ActiveProcessorCount=2"},
        )
        code, log = run.returncode, run.stdout
    except subprocess.TimeoutExpired:
        code, log = 124, "timeout"
    return dict(code=code, log=log, seconds=round(time.monotonic() - started, 3), sha256=sha(log))


def checked(row, code):
    if row["code"] != code or row["seconds"] < 0 or sha(row["log"]) != row["sha256"]:
        raise ValueError("形式検査の終了値または実行ログが不正です。")
    return row["log"]


def counts(model, log, negative):
    markers = [
        "[TLC] Running TLC model checker...",
        "Linting of module " + model + "\n",
        "Computing initial states...",
    ]
    if negative:
        markers += [
            "Error: Invariant q_inv is violated.",
            "State 1: <Initial predicate>",
            "State 2: <",
            "audits |-> 1",
            "[violation] Found an issue",
            "error: found a counterexample",
        ]
    else:
        markers += [
            "Model checking completed. No error has been found.",
            "0 states left on queue.",
            "The depth of the complete state graph search is ",
            "Finished in ",
            "[ok] No violation found",
        ]
    output = log
    for marker in markers:
        _, found, rest = log.partition(marker)
        if not found:
            raise ValueError(f"TLCの完走または反例ログが欠落しました。{model} {marker}")
        log = rest
    if not negative:
        [(generated, distinct)] = re.findall(
            r"^([0-9]+) states generated, ([0-9]+) distinct states found, 0 states left on queue\.$", output, re.M
        )
        [depth] = re.findall(r"^The depth of the complete state graph search is ([0-9]+)\.$", output, re.M)
        if (int(generated), int(distinct), int(depth)) != FLOOR[model][1:] or "Error:" in output:
            raise ValueError(f"TLCの探索範囲が異なります。{model}")


def validate(record, source, producer):
    if (
        record["source"] != source
        or type(producer) is not int
        or producer < 1
        or type(record["attempt"]) is not int
        or record["attempt"] != producer
        or record["config"] != CONFIG
        or checked(record["version"], 0).strip() != VERSION
    ):
        raise ValueError("有限検査の版、実行、試行または設定が異なります。")
    paths = inventory()
    for index, (path, row) in enumerate(zip([*paths, ROOT / "decision_race.qnt"], record["checks"], strict=True)):
        negative = index == len(paths)
        if row["case"] != case(path, negative):
            raise ValueError("TLCの対象・順序・入力が異なります。")
        checked(row["typecheck"], 0)
        counts(path.stem, checked(row["verify"], int(negative)), negative)
    result = []
    for step, row in zip(plan(), record["traces"], strict=True):
        log = checked(row["run"], 0)
        if row["args"] != trace_command(step) or log.count("ok " + step["name"] + " passed 1 test(s)") != 1:
            raise ValueError("固定seedの名前付きトレースが欠落しました。")
        result.append(validate_itf(step, row["itf"]))
    return result


def read(file):
    return json.loads(file.read_text(), object_pairs_hook=unique)


def checked_traces(file):
    return validate(read(file), identity(), attempt())


def run(binary, file):
    binary = str(Path(binary).resolve())
    record = dict(
        source=identity(),
        attempt=attempt(),
        config=CONFIG,
        checks=[],
        traces=[],
        version=command(binary, ["--version"], Path.cwd()),
    )
    try:
        paths = inventory()
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            (directory / "config.json").write_text(json.dumps(CONFIG))
            for index, path in enumerate([*paths, ROOT / "decision_race.qnt"]):
                negative = index == len(paths)
                (directory / path.name).write_text(finite(path, negative))
                job = case(path, negative)
                types = command(binary, job["typecheck"], directory)
                verification = command(binary, job["args"], directory)
                record["checks"].append(dict(case=job, typecheck=types, verify=verification))
                print(path.stem, types["code"], verification["code"], verification["seconds"], flush=True)
            for step in plan():
                args = trace_command(step)
                target = directory / (step["name"] + ".itf.json")
                produced = command(
                    binary, [*args[:-1], "--out-itf=" + str(directory / "{test}.itf.json")], Path.cwd()
                )
                record["traces"].append(
                    dict(args=args, run=produced, itf=read(target) if target.is_file() else None)
                )
        validate(record, identity(), attempt())
    finally:
        file.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")


def write(out, graph):
    raw = read(out / FILE)
    source = graph["source"]
    producer = read(out / "tools-cli-coverage.json")["attempt"]
    expected = validate(raw, source, producer)
    events = graph["observations"]
    if [key for key, row in events.items() if row["finite_replay"]] != [NODE]:
        raise ValueError("実装再生の原本が欠落または重複しています。")
    [actual] = events[NODE]["finite_replay"]
    if digest(json.loads(actual, object_pairs_hook=unique)) != digest(expected):
        raise ValueError("TLCと同版の名前付き操作・実装の保存結果が一致しません。")
    lines = [
        "# 有限モデルと実装再生",
        "",
        f"対象版 `{source['sha']}`　実行 {source['run']}　TLC 試行 {producer}　受入試行 {graph['attempt']}。",
        "",
        f"[型検査とTLCログ、反例、ITF]({FILE})。全{len(raw['checks']) - 1}モデル完走。未対応・未完走なし。Quint {VERSION}、Apalache 0.62.4、safe を検査。",
        "",
        "|モデル|操作上限|生成数|相異なる状態|深さ|秒|",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for row in raw["checks"][:-1]:
        model = Path(row["case"]["file"]).stem
        limit, generated, distinct, depth = FLOOR[model]
        lines.append(
            f"|{model}|{limit or '有限集合全体'}|{generated}|{distinct}|{depth}|{row['verify']['seconds']}|"
        )
    lines += [
        "",
        "上限付きは原モデルの init・step に操作回数を加えた有限射影。世代を更新し続ける申請と管理権限は16、版の更新と停止後の再申請は10、物理行は6、設定と問合せは5操作まで。深さには初期状態を含む。TLCは指紋による状態比較を使い、デッドロックと活性は対象外。既存の乱択検査（seed 42、最大16操作、1000標本）および任意列の帰納証明とは区別する。",
        "",
        "## 固定 seed 42 の実装照合",
        "",
        f"`{NODE}` は確定後の閲覧状態・世代、公開版・未決版・未決票数、競合時の状態・世代差・決定監査件数を照合する。公開通知など投影外の値はこの照合には含めない。反例では最初の承認で監査0件の仮説を棄却した。",
        "",
    ]
    lines += [
        f"- {step['model']} / {step['name']}　{len(step['steps'])}操作、初期状態を含む{len(step['states'])}段階"
        for step in expected
    ]
    save(out / "finite-models.md", lines)


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("file", type=Path)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--binary")
    group.add_argument("--check-attempt", type=int)
    args = parser.parse_args(argv)
    if args.binary:
        run(args.binary, args.file)
    elif args.check_attempt > attempt():
        raise ValueError("未来の試行です。")
    else:
        validate(read(args.file), identity(), args.check_attempt)


if __name__ == "__main__":
    main()
