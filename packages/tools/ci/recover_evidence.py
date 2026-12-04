"""統合版の検証済み成果物を照合し、履歴の欠落ファイルだけを復旧する。"""

import json
import os
import re
import shutil
from pathlib import Path

from packages.tools.ci.provenance import digest, lineage, manifest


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
    checks["verification.json"] = digest(artifact / "verification.json")
    metadata = dest / "merge.json"
    if metadata.exists() and json.loads(metadata.read_text()) != merged:
        raise ValueError("既存の統合記録と実行元が異なります。")
    existing = {p.relative_to(dest).as_posix() for p in dest.rglob("*") if p.is_file()}
    if existing - checks.keys() - {"merge.json"} or any(
        digest(dest / key) != checks[key] for key in existing & checks.keys()
    ):
        raise ValueError("既存証跡の内容が異なります。")
    missing = sorted(checks.keys() - existing)
    for key in missing:
        target = dest / key
        target.parent.mkdir(parents=True, exist_ok=True)
        with (artifact / key).open("rb") as src, target.open("xb") as dst:
            shutil.copyfileobj(src, dst)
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
