"""変更前の成功と、変異が壊した受入条件の検査式を照合する。"""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.etree import ElementTree

CASES = [
    (
        "PUB-051",
        "backend/src/governance.py",
        'ready_ids = {stage["id"] for stage in graph.ready(stages, voted)}',
        'ready_ids = {stage["id"] for stage in stages}',
        "approval_graph",
        "[graph-before-root] 上位承認より先に投票できない",
    ),
    (
        "PUB-051",
        "backend/src/governance.py",
        "or not self.audience_for(doc, voter)",
        "or False",
        "approval_graph",
        "[graph-prior-audience]",
    ),
    (
        "ACCESS-045",
        "backend/src/governance.py",
        'and not any(voter in g["leaders"] + g["members"] for g in self.db.rows("group"))',
        "and False",
        "approval_graph",
        "[graph-prior-eligibility] 承認済み担当者の資格喪失後は合流できない",
    ),
    (
        "ACCESS-048",
        "backend/src/spreadsheet.py",
        "require(proposed is not None, 409,",
        "require(True, 409,",
        "approval_graph",
        "[joint-old-client-native] 旧クライアントは表を消せない",
    ),
    (
        "KNOW-041",
        "agent/src/embeddings.py",
        'model_used.get() and candidate["model"] == model_used.get()',
        "True",
        "embeddings",
        "[encoder-stale-index] 異なる版の密検索を拒む",
    ),
    (
        "ACCESS-044",
        "backend/src/governance.py",
        "self.validate_routes(values, fence=False)",
        "self.validate_routes(values, fence=True)",
        "approval_preview",
        "[approval-preview-no-write] 試行は物理行と版を変えない",
    ),
    (
        "OPS-018",
        "backend/src/event_log.py",
        "identifier(trace) or request_id",
        "request_id",
        "operations",
        "索引まで相関を維持",
    ),
    (
        "PUB-006",
        "backend/src/wiki.py",
        'len(rev["votes"]) == len(steps)',
        "True",
        "publication",
        "公開前の草稿保持",
    ),
    ("PUB-036", "backend/src/wiki.py", 'doc["draft"] == revision', "True", "publication", "投票拒否-409"),
    ("KNOW-004", "model/src/decision.py", "value is False", "value is True", "publication", "不足時の判定"),
    ("PUB-036", "backend/src/wiki.py", 'self.me != rev["author"]', "True", "publication", "投票拒否-403"),
    (
        "ACCESS-040",
        "backend/src/wiki.py",
        'grant["status"] == "承認済み"',
        "True",
        "model_authorization",
        "取消後の添付拒否",
    ),
    ("PUB-035", "backend/src/worker.py", 'db.put("notice",', 'db.put("missed",', "storage", "確定版の通知"),
    (
        "OPS-055",
        "backend/src/operations.py",
        'if exc.response["Error"]["Code"] != "ExecutionAlreadyExists":',
        'if exc.response["Error"]["Code"] not in {"ExecutionAlreadyExists", "ThrottlingException"}:',
        "operations",
        "[incident-resume] 一時障害を配送成功にしない",
    ),
    (
        "OPS-051",
        "backend/src/insights.py",
        'd["published"] and w.visible(d)',
        'd["published"] and w.visible(d | {"paused": False})',
        "governance",
        "[usage-no-paused] 掲載停止中の文書を集計候補に残さない",
    ),
    (
        "QA-095",
        "backend/src/wiki.py",
        'require(doc is not None, 404, "文書が見つかりません。")',
        'require(doc is not None, 404, "対象が見つかりません。")',
        "http_contracts",
        "[private-document-existence] 非公開文書と不存在の区別を公開しない",
    ),
    (
        "OPS-053",
        "backend/src/insights.py",
        'if row["actor"] not in eligible:',
        'if row["actor"] not in actors:',
        "governance",
        "[usage-current-membership] 異動後は対象外の閲覧・検索・引用を表示しない",
    ),
]


def validate(root, node, code, reason):
    cases = list(root.iter("testcase"))
    if len(cases) != 1:
        raise ValueError("実行件数")
    case = cases[0]
    ids = [p.get("value") for p in case.findall("./properties/property") if p.get("name") == "nodeid"]
    if ids != [node] or case.findall("error") + case.findall("skipped"):
        raise ValueError("受入テストの不一致または未完了")
    failures = case.findall("failure")
    if not reason:
        if code != 0 or failures:
            raise ValueError("変更前の検査に失敗")
    elif (
        code != 1
        or len(failures) != 1
        or failures[0].get("message", "").split("\n")[0] != "AssertionError: " + reason
    ):
        raise ValueError("期待した検査式の失敗ではない")


def check(folder, node, reason=""):
    result = folder / "result.xml"
    result.unlink(missing_ok=True)
    run = subprocess.run(
        # 隔離先にも合格した検査式を記録させる。元の作業先の pytest 設定には依存しない。
        [
            sys.executable,
            "-m",
            "pytest",
            "-q",
            "-o",
            "enable_assertion_pass_hook=true",
            "--junitxml=result.xml",
            node,
        ],
        cwd=folder,
        capture_output=True,
        text=True,
        timeout=90,
    )
    try:
        root = ElementTree.parse(result).getroot()
        validate(root, node, run.returncode, reason)
        return root
    except (OSError, ElementTree.ParseError, ValueError) as exc:
        raise RuntimeError(f"{node} {reason}: {exc}\n{run.stdout}") from exc


def main():
    from packages.tools.ci.registry import catalog

    records = catalog()
    from packages.tools.testing.regression import benchmark, fixed

    results = []
    for cid, filename, original, mutant, suite, reason in CASES:
        test = records[cid.split("-")[0]]["conditions"][cid]
        node = f"tests/test_{suite}.py::{test}" + {"PUB-051": "[a]", "ACCESS-045": "[b]", "ACCESS-048": "[a]"}.get(
            cid, ""
        )
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            for package in ("backend", "model", "agent", "database"):
                shutil.copytree(
                    Path("packages") / package / "src",
                    folder / "packages" / package / "src",
                    ignore=shutil.ignore_patterns("__pycache__"),
                )
            shutil.copytree(
                "tests", folder / "tests", ignore=shutil.ignore_patterns("__pycache__", "node_modules")
            )
            target = folder / "packages/tools/testing"
            target.mkdir(parents=True)
            shutil.copy("packages/tools/testing/publication_replay.py", target)
            shutil.copy("packages/tools/testing/authorization_cases.py", target)
            shutil.copy("packages/tools/testing/http_trace.py", target)
            shutil.copy("packages/tools/testing/parameter_contract.py", target)
            shutil.copy("packages/tools/testing/storage_trace.py", target)
            shutil.copy("packages/tools/testing/storage_inventory.py", target)
            path = folder / "packages" / filename
            text = path.read_text(encoding="utf-8")
            if text.count(original) != 1:
                raise ValueError(f"変異対象が一意ではありません。{filename}")
            clean = check(folder, node)
            path.write_text(text.replace(original, mutant), encoding="utf-8")
            broken = check(folder, node, reason)
            issue = {
                "PUB-051": 105,
                "ACCESS-045": 105,
                "ACCESS-048": 105,
                "ACCESS-044": 105,
                "KNOW-041": 113,
                "PUB-035": 85,
                "ACCESS-040": 86,
                "OPS-051": 126,
                "OPS-053": 126,
                "OPS-055": 119,
                "QA-095": 98,
            }.get(cid, 87)
            proof = fixed(issue, node, reason, broken, clean)
            results.append(
                dict(
                    condition=cid,
                    node=node,
                    observation=reason,
                    baseline="成功",
                    mutation="検出",
                    comparison=proof,
                    fixture_scores=benchmark(),
                )
            )
            print(f"検出 {cid} {test} {reason}")
    report = Path("build/evidence/mutations.json")
    report.parent.mkdir(exist_ok=True, parents=True)
    report.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
