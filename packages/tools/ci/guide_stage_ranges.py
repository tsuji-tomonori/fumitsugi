"""通常案内の観測点を、本来の各Nodeブラウザー工程の実行範囲で独立計測する。"""

import json
import subprocess
from collections import Counter
from pathlib import Path

from packages.tools.ci.browser_runs import CAPTURE_STAGES, COMMANDS, GUIDE_STAGES, RUN_RECEIPT, check_receipt
from packages.tools.ci.guide_range_probe import covered_sources, digest, range_segments, spans

REPORT = Path("build/evidence/guide-node-ranges.json")
FORMAT = "guide-node-v8-ranges-v1"
PARTS = {"capture": CAPTURE_STAGES, "guides": GUIDE_STAGES}
SCOPE = "Nodeの実行範囲。assert式の評価結果や業務条件の合否、ブラウザー内部、物理端末の保証とは区別します。"
ALL, SOME, NONE, UNKNOWN = "全実行範囲あり", "一部実行範囲あり", "未実行範囲", "未計測"


def plan(checkout):
    from packages.tools.ci.guide_traceability import MAP, browser_sources, load

    mapping = load(checkout / MAP)
    sources = browser_sources(checkout)
    observations = []
    files = {
        stage: {path.as_posix(): text for path, text in modules.items()} for stage, modules in sources.items()
    }
    normal = {cid: row for cid, row in mapping["user"].items() if not row.get("scope")}
    for cid, row in sorted(normal.items()):
        if not row["followups"]:
            raise ValueError(f"通常案内の観測点がありません。{cid}")
        for stage, name, marker in row["followups"]:
            source = sources.get(stage, {}).get(Path(name))
            if source is None:
                raise ValueError(f"工程に対応するソースがありません。{cid}: {name}")
            files[stage][name] = source
            observations.append((cid, stage, name, marker, spans(source, marker)))
    if not observations or len({tuple(row[:4]) for row in observations}) != len(observations):
        raise ValueError("通常案内の観測点が欠落または重複しています。")
    hashes = {
        stage: {name: digest(text.encode()) for name, text in items.items()} for stage, items in files.items()
    }
    return {
        "map_sha256": digest((checkout / MAP).read_bytes()),
        "files": hashes,
        "conditions": sorted(normal),
        "observations": observations,
        "lengths": {
            stage: {name: len(text.encode("utf-16-le")) // 2 for name, text in items.items()}
            for stage, items in files.items()
        },
    }


def source_guard(checkout, source):
    """実行元とは別のローカル変更を、同じ版のソースとして扱わない。"""
    head = subprocess.check_output(["git", "-C", str(checkout), "rev-parse", "HEAD"], text=True).strip()
    if (
        head != source["sha"]
        or subprocess.run(
            ["git", "-C", str(checkout), "diff", "--quiet", "HEAD", "--", "tests/e2e"], check=False
        ).returncode
    ):
        raise ValueError("案内の計測ソースと実行元SHAが一致しません。")


def collected(directory, checkout, files):
    """Nodeの生データから登録ソースだけ採用する。依存ライブラリの内容や絶対パスは保存しない。"""
    paths = sorted(directory.glob("coverage-*.json"))
    if not paths:
        raise ValueError("Nodeの実行範囲が保存されませんでした。")
    measured = covered_sources(directory, checkout, files)
    return {
        "coverage_files": len(paths),
        "ranges": {
            name: [[list(item) for item in sample] for sample in samples] for name, samples in measured.items()
        },
    }


def sample_status(interval, sample):
    states = range_segments(interval, sample)
    if states and all(state is True for state in states):
        return ALL
    if any(state is True for state in states):
        return SOME
    return NONE if states and all(state is False for state in states) else UNKNOWN


def combine_status(states):
    if states and all(state == ALL for state in states):
        return ALL
    if ALL in states or SOME in states:
        return SOME
    return NONE if states and all(state == NONE for state in states) else UNKNOWN


def occurrence_status(interval, samples):
    states = [sample_status(interval, sample) for sample in samples]
    # 同一の出現箇所について、一つの測定で全範囲が観測された場合のみ「全」。
    return ALL if ALL in states else combine_status(states)


def checked_samples(record, stage, expected, *, official):
    if (
        set(record) != {"command", "coverage_files", "ranges"}
        or official
        and record["command"] != ["node", *COMMANDS[stage]]
        or not isinstance(record["command"], list)
        or not record["command"]
        or any(not isinstance(arg, str) for arg in record["command"])
        or type(record["coverage_files"]) is not int
        or record["coverage_files"] < 1
        or record["ranges"].keys() != expected["files"][stage].keys()
    ):
        raise ValueError(f"Nodeの工程・記録元またはソースが不一致です。{stage}")
    for name, samples in record["ranges"].items():
        if not isinstance(samples, list):
            raise ValueError(f"Nodeの実行範囲記録が不正です。{name}")
        for sample in samples:
            if not isinstance(sample, list) or not sample:
                raise ValueError(f"Nodeの実行範囲記録が不正です。{name}")
            for item in sample:
                if not isinstance(item, list) or len(item) != 4:
                    raise ValueError(f"Nodeの実行範囲記録が不正です。{name}")
                start, end, count, block = item
                if (
                    any(type(n) is not int for n in (start, end, count))
                    or not 0 <= start < end <= expected["lengths"][stage][name]
                    or count < 0
                    or type(block) is not bool
                ):
                    raise ValueError(f"Nodeの実行範囲記録が不正です。{name}")
    if official and not record["ranges"][COMMANDS[stage][0]]:
        raise ValueError(f"Nodeの工程入口を実測できませんでした。{stage}")


def summarize(expected, stages, *, official):
    if not stages.keys() <= COMMANDS.keys() or official and stages.keys() != COMMANDS.keys():
        raise ValueError("Nodeの計測工程に過不足があります。")
    for stage, record in stages.items():
        checked_samples(record, stage, expected, official=official)
    rows = []
    for cid, stage, name, marker, points in expected["observations"]:
        samples = stages.get(stage, {}).get("ranges", {}).get(name, [])
        outcomes = [occurrence_status(point, samples) for point in points]
        rows.append(
            {
                "condition": cid,
                "stage": stage,
                "file": name,
                "marker": marker,
                "occurrences": [
                    {"offset": list(point), "status": state} for point, state in zip(points, outcomes, strict=True)
                ],
                "status": combine_status(outcomes),
                "measurement": "工程未計測"
                if stage not in stages
                else "ソース未観測"
                if not samples
                else "実行範囲記録あり",
            }
        )
    by_stage = {stage: dict(Counter(row["status"] for row in rows if row["stage"] == stage)) for stage in COMMANDS}
    by_condition = {
        cid: combine_status([row["status"] for row in rows if row["condition"] == cid])
        for cid in expected["conditions"]
    }
    return {"rows": rows, "stages": by_stage, "conditions": by_condition}


def report(source, attempt, expected, stages, *, official, browser_receipt=None):
    if type(attempt) is not int or attempt < 1:
        raise ValueError("Nodeの計測試行が不正です。")
    # 集計は成功stageの既存受領書とは別。局所診断は正式受領書を持たない。
    if official:
        if browser_receipt is None:
            raise ValueError("Nodeの全工程に対応するブラウザー実行記録がありません。")
        check_receipt(json.loads(browser_receipt), source)
    elif browser_receipt is not None:
        raise ValueError("局所診断に正式ブラウザー実行記録を混ぜられません。")
    return {
        "format": FORMAT,
        "scope": SCOPE,
        "mode": "正式全工程" if official else "局所診断",
        "source": source,
        "attempt": attempt,
        "browser_run_sha256": digest(browser_receipt) if browser_receipt is not None else None,
        "map_sha256": expected["map_sha256"],
        "files": expected["files"],
        "stage_samples": stages,
        "summary": summarize(expected, stages, official=official),
    }


def part_report(source, attempt, expected, stages, part, browser_receipt):
    """一つの実撮影runnerで成功した登録工程と範囲を封印する。"""
    if part not in PARTS or stages.keys() != set(PARTS[part]):
        raise ValueError("分割案内の計測工程に過不足があります。")
    if type(attempt) is not int or attempt < 1:
        raise ValueError("分割案内の計測試行が不正です。")
    receipt = json.loads(browser_receipt)
    check_receipt(receipt, source, PARTS[part])
    for stage, sample in stages.items():
        checked_samples(sample, stage, expected, official=True)
    # 分割JSONは他のproducerに埋め込まれるので、受領書のJSON正本を正規化して結ぶ。
    return {
        "format": FORMAT + "-part",
        "part": part,
        "source": source,
        "attempt": attempt,
        "browser_run_sha256": digest(json.dumps(receipt, sort_keys=True, ensure_ascii=False).encode()),
        "map_sha256": expected["map_sha256"],
        "files": {stage: expected["files"][stage] for stage in PARTS[part]},
        "stage_samples": stages,
    }


def check_part(data, source, checkout, attempt, browser_receipt, part, *, expected=None):
    source_guard(checkout, source)
    expected = plan(checkout) if expected is None else expected
    if data != part_report(source, attempt, expected, data["stage_samples"], part, browser_receipt):
        raise ValueError("分割案内の実行元・原本・実行範囲が不一致です。")
    return data["stage_samples"]


def join_parts(primary, secondary, source, checkout, attempt, primary_receipt, secondary_receipt, full_receipt):
    expected = plan(checkout)
    first = check_part(primary, source, checkout, attempt, primary_receipt, "capture", expected=expected)
    second = check_part(secondary, source, checkout, attempt, secondary_receipt, "guides", expected=expected)
    receipt_a, receipt_b = json.loads(primary_receipt), json.loads(secondary_receipt)
    if json.loads(full_receipt) != receipt_a | {"stages": receipt_a["stages"] + receipt_b["stages"]}:
        raise ValueError("分割案内と全工程の実行記録が不一致です。")
    # 完了した四工程＋一工程だけを正式全工程として生成する。結果は範囲の実測であってassertの値ではない。
    return report(source, attempt, expected, first | second, official=True, browser_receipt=full_receipt)


def check_report(data, source, checkout, attempt, browser_receipt):
    """別SHA、別試行、局所測定の公式流用、改変された集計を拒否。範囲の充足率は合否を決めない。"""
    source_guard(checkout, source)
    expected = plan(checkout)
    if data != report(
        source, attempt, expected, data["stage_samples"], official=True, browser_receipt=browser_receipt
    ):
        raise ValueError("案内のNode実行範囲と実行元・集計が不一致です。")
    return data["summary"]


class GuideStageRanges:
    def __init__(self, directory, source, attempt, checkout=Path(".")):
        self.checkout = checkout.resolve()
        source_guard(self.checkout, source)
        self.source = source
        self.attempt = attempt
        self.expected = plan(self.checkout)
        self.directory = directory.resolve()
        self.stages = {}

    def environment(self, stage, env):
        source_guard(self.checkout, self.source)
        target = self.directory / stage
        target.mkdir()
        return env | {"NODE_V8_COVERAGE": str(target)}

    def complete(self, stage):
        """本来のstage subprocess成功後にだけ呼ぶ。"""
        source_guard(self.checkout, self.source)
        if stage in self.stages:
            raise ValueError(f"Nodeの工程を二重に計測しています。{stage}")
        self.stages[stage] = {
            "command": ["node", *COMMANDS[stage]],
            **collected(self.directory / stage, self.checkout, self.expected["files"][stage]),
        }

    def write(self, path=REPORT, browser_receipt=RUN_RECEIPT, *, part=None):
        source_guard(self.checkout, self.source)
        if plan(self.checkout) != self.expected:
            raise ValueError("案内の計測前後でソースが一致しません。")
        if part is None:
            if self.stages.keys() != COMMANDS.keys():
                raise ValueError("Nodeの計測工程に過不足があります。")
            data = report(
                self.source,
                self.attempt,
                self.expected,
                self.stages,
                official=True,
                browser_receipt=browser_receipt.read_bytes(),
            )
        else:
            data = part_report(
                self.source, self.attempt, self.expected, self.stages, part, browser_receipt.read_bytes()
            )
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            json.dumps(data, ensure_ascii=False, indent=2, sort_keys=part is not None) + "\n", encoding="utf-8"
        )


def markdown(summary):
    counts = Counter(row["status"] for row in summary["rows"])
    conditions = Counter(summary["conditions"].values())
    table = ["| 工程 | 全範囲 | 一部範囲 | 未実行範囲 | 未計測 |", "| --- | ---: | ---: | ---: | ---: |"]
    for stage, values in summary["stages"].items():
        table.append(
            f"| {stage} | " + " | ".join(str(values.get(state, 0)) for state in (ALL, SOME, NONE, UNKNOWN)) + " |"
        )
    return [
        f"[Node実行範囲の明細]({REPORT.name})",
        SCOPE,
        f"登録観測点 {sum(counts.values())}件／通常案内 {sum(conditions.values())}条件。次の表は実行範囲だけの集計です。",
        *table,
        "",
        "条件別内訳：" + "、".join(f"{state} {conditions[state]}件" for state in (ALL, SOME, NONE, UNKNOWN)),
    ]


if __name__ == "__main__":
    import os

    from packages.tools.ci.provenance import identity

    print(
        "\n".join(
            markdown(
                check_report(
                    json.loads(REPORT.read_text(encoding="utf-8")),
                    identity(),
                    Path("."),
                    int(os.environ["GITHUB_RUN_ATTEMPT"]),
                    RUN_RECEIPT.read_bytes(),
                )
            )
        )
    )
