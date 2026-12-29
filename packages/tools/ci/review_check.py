"""PRの編集時は最新の本文を照合し、同じPRのコード検査を置き換えない。"""

import io
import json
import os
import zipfile
from datetime import UTC, datetime
from hashlib import sha256
from pathlib import Path

from packages.tools.ci import gates, requirements
from packages.tools.ci.difference import api, binding, latest, read
from packages.tools.ci.provenance import identity


def content(pull):
    return {key: pull[key] for key in ("number", "title", "body", "state")} | {
        "head": pull["head"]["sha"],
        "base": pull["base"]["sha"],
        "repository": pull["base"]["repo"]["full_name"],
        "branch": pull["head"]["ref"],
    }


def current(source):
    event = read(Path(os.environ["GITHUB_EVENT_PATH"]).read_bytes())
    actual = content(read(api(f"repos/{source['repository']}/pulls/{source['pr']}")))
    if (
        event["action"] != "edited"
        or actual != content(event["pull_request"])
        or actual["state"] != "open"
        or actual["repository"] != source["repository"]
        or str(actual["number"]) != source["pr"]
        or actual["head"] != source["sha"]
        or actual["base"] != os.environ["PR_BASE"]
        or actual["title"] != os.environ["PR_TITLE"]
        or actual["branch"] != os.environ["PR_BRANCH"]
    ):
        raise ValueError("本文、PR、先端、比較版が最新の編集と一致しません。")
    return actual


def original(prefix, run, name, member):
    attempt = run["run_attempt"]
    listing = read(api(f"{prefix}/actions/runs/{run['id']}/artifacts?per_page=100"))
    if listing["total_count"] != len(listing["artifacts"]):
        raise ValueError("成果物を全件照合できません。")
    matches = [item for item in listing["artifacts"] if item["name"] == f"{name}-{attempt}"]
    if len(matches) != 1 or matches[0]["expired"]:
        raise ValueError("最新試行の原本が失効・欠落・重複しています。")
    item = matches[0]
    origin = item["workflow_run"]
    if origin["id"] != run["id"] or origin["head_sha"] != run["head_sha"] or type(item["id"]) is not int:
        raise ValueError("成果物が別の版または実行です。")
    archive = api(f"{prefix}/actions/artifacts/{item['id']}/zip")
    if item["digest"] != "sha256:" + sha256(archive).hexdigest():
        raise ValueError("検査原本が変更されています。")
    with zipfile.ZipFile(io.BytesIO(archive)) as zip_file:
        if zip_file.namelist() != [member] or zip_file.getinfo(member).file_size > 128 * 1024 * 1024:
            raise ValueError("検査原本の構成が異なります。")
        return read(zip_file.read(member))


def source_run(source):
    repo = source["repository"]
    prefix = f"repos/{repo}"
    runs = read(api(prefix + "/actions/workflows/check.yml/runs?event=pull_request&head_sha=" + source["sha"]))
    return latest(runs["workflow_runs"], source["sha"], repo, "pull_request", datetime.now(UTC))


def verify(source, pull, review, run):
    prefix = f"repos/{source['repository']}"
    code = source | {"run": str(run["id"])}
    attempt = run["run_attempt"]
    impact = original(prefix, run, "pr-impact", "pr-impact.json")
    plan = original(prefix, run, "difference", "difference.json")
    if (
        code == source
        or impact["producer"] != code
        or impact["attempt"] != attempt
        or impact["base"] != pull["base"]
        or impact["source"] != pull["head"]
        or impact["declaration"]["status"] != "照合済み"
        or review["producer"] != source
        or review["attempt"] != int(os.environ["GITHUB_RUN_ATTEMPT"])
        or review["declaration"]["status"] != "照合済み"
        or review["declaration"]["body_sha256"] != sha256((pull["body"] or "").encode()).hexdigest()
    ):
        raise ValueError("別のPR、版、試行、または古い本文の検査です。")
    ignore = {"attempt", "producer", "declaration"}
    if {k: v for k, v in impact.items() if k not in ignore} != {
        k: v for k, v in review.items() if k not in ignore
    }:
        raise ValueError("検査したコードの影響範囲が異なります。")
    if any(plan.get(k) != v for k, v in binding(code, attempt).items()):
        raise ValueError("ツリー、依存、実行方針または入力が異なります。")
    return dict(code=code, attempt=attempt, body_sha256=review["declaration"]["body_sha256"], source=source)


def main():
    source = identity()
    pull = current(source)
    requirements.main()
    gates.references()
    run = source_run(source)
    review = read(Path("build/evidence/pr-impact.json").read_bytes())
    result = verify(source, pull, review, run)
    if current(source) != pull or source_run(source) != run:
        raise ValueError("検査中に本文または最新の実行が変わりました。")
    Path("build/review.json").write_text(json.dumps(result, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
