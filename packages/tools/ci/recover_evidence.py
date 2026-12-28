"""統合版の検証済み成果物を照合し、履歴の欠落ファイルだけを復旧する。"""

import json
import os
import re
from pathlib import Path

from packages.tools.ci.archive_storage import store
from packages.tools.ci.provenance import lineage, manifest


def impact_receipt(artifact, checks, source):
    """旧公開版は旧形式で復元し、新producerの宣言とreceiptは必ず対で照合する。"""
    metadata = json.loads((artifact / "producers.json").read_text()) if "producers.json" in checks else {}
    if not isinstance(metadata, dict):
        raise ValueError("保存する証跡の生成元台帳が不正です。")
    declared = "pr_impact" in metadata
    if declared != ("pr-impact.json" in checks):
        raise ValueError("PR影響証跡と生成元台帳の対が不足しています。")
    if not declared:
        return
    origin = metadata["pr_impact"]
    report = json.loads((artifact / "pr-impact.json").read_text())
    attempt = metadata.get("attempt")
    if (
        metadata.get("source") != source
        or type(attempt) is not int
        or attempt < 1
        or not isinstance(origin, dict)
        or set(origin) != {"artifact", "digest", "attempt"}
        or not isinstance(origin["artifact"], str)
        or not origin["artifact"].isdecimal()
        or int(origin["artifact"]) < 1
        or not isinstance(origin["digest"], str)
        or not re.fullmatch(r"(?:sha256:)?[a-f0-9]{64}", origin["digest"])
        or origin["attempt"] != str(attempt)
        or not isinstance(report, dict)
        or report.get("producer") != source
        or report.get("source") != source["sha"]
        or type(report.get("attempt")) is not int
        or report["attempt"] != attempt
        or not isinstance(report.get("base"), str)
        or not re.fullmatch(r"[a-f0-9]{40}", report["base"])
        or report["base"] == source["sha"]
        or report.get("declaration")
        != {"status": "PR本文適用外", "body_sha256": None, "classification": None, "links": {}}
    ):
        raise ValueError("PR影響証跡の保存する検証元・試行が不一致です。")
    from packages.tools.ci.history_impact import validate_pr_impact_partition

    validate_pr_impact_partition(report)


def recover(artifact, archive, source, pulls):
    sha = source["sha"]
    if not re.fullmatch("[0-9a-f]{40}", sha):
        raise ValueError("統合SHAが不正です。")
    merged = lineage(pulls, source)
    manifest("verification", artifact, source, check=True)
    required = {"README.md", "evidence.md", "condition-results.json"}
    checks = json.loads((artifact / "verification.json").read_text())["files"]
    if not required <= checks.keys() or "merge.json" in checks:
        raise ValueError("保存に必要な証跡が不足しています。")
    impact_receipt(artifact, checks, source)
    report = json.loads((artifact / "condition-results.json").read_text())
    if (
        report["source"] != source
        or not report["conditions"]
        or any(row["status"] not in ("合格", "対象外") for row in report["conditions"].values())
    ):
        raise ValueError("受入結果が不一致です。")
    for key in checks:
        if key.startswith("/") or any(part in ("", ".", "..", ".git") for part in key.split("/")):
            raise ValueError("保存先が不正です。")
    if any(p.is_symlink() for p in artifact.rglob("*")):
        raise ValueError("成果物のリンクは保存できません。")
    dest = archive / "commits" / sha
    if any(p.is_symlink() for p in (dest.parent, dest, *dest.rglob("*"))):
        raise ValueError("履歴のリンクを更新できません。")
    metadata = dest / "merge.json"
    if metadata.exists() and json.loads(metadata.read_text()) != merged:
        raise ValueError("既存の統合記録と実行元が異なります。")
    missing = store(artifact, dest)
    if not metadata.exists():
        with metadata.open("x") as out:
            out.write(json.dumps(merged, indent=2) + "\n")
    index = archive / "README.md"
    if index.is_symlink():
        raise ValueError("索引のリンクを更新できません。")
    lines = index.read_text() if index.exists() else "# 文継の設計資料と検証履歴\n"
    if f"(commits/{sha}/README.md)" not in lines:
        index.write_text(lines.rstrip() + f"\n\n- [{sha}](commits/{sha}/README.md)\n")
    return missing


if __name__ == "__main__":
    tmp = Path(os.environ["RUNNER_TEMP"])
    source = dict(
        repository=os.environ["GITHUB_REPOSITORY"],
        sha=os.environ["TARGET_SHA"],
        run=os.environ["SOURCE_RUN"],
        pr="",
        event="push",
    )
    changes = recover(
        tmp / "verification", Path("archive"), source, json.loads((tmp / "merged-pulls.json").read_text())
    )
    print(f"同一実行から確認した欠落は{len(changes)}ファイルです。")
