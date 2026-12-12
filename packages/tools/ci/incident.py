"""同一配備の再試行では、終了した障害も再起票しない。"""

import json
import os
import subprocess
from pathlib import Path


def report(repo, run, sha, issues, create):
    url = f"https://github.com/{repo}/actions/runs/{run}"
    marker = f"<!-- deploy-run {url} -->"
    for issue in issues:
        if "pull_request" not in issue and (
            marker in (issue.get("body") or "") or url in (issue.get("body") or "").splitlines()
        ):
            return issue["number"]
    body = f"{marker}\n\n[配備の実行記録]({url})\n\n統合版 `{sha}`。失敗した工程と匿名化済みの検証結果を確認し、同じ版の配備と本番確認を追跡する。"
    return create(f"配備の失敗を確認する（実行 {run}）", body)


def execute():
    repo = os.environ["GITHUB_REPOSITORY"]
    endpoint = f"repos/{repo}/issues"

    def create(title, body):
        return json.loads(
            subprocess.check_output(["gh", "api", endpoint, "-f", f"title={title}", "-f", f"body={body}"])
        )["number"]

    pages = json.loads(
        subprocess.check_output(["gh", "api", "--paginate", "--slurp", endpoint + "?state=all&per_page=100"])
    )
    number = report(
        repo,
        os.environ["GITHUB_RUN_ID"],
        os.environ["GITHUB_SHA"],
        [row for page in pages for row in page],
        create,
    )
    with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a") as out:
        out.write(f"障害の記録 #{number}\n")


if __name__ == "__main__":
    execute()
