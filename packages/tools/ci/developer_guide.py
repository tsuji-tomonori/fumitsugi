"""ローカルと正式CIの手順、テスト別の再実行方法を生成する。"""

import argparse
import json
import re
import tomllib
from pathlib import Path

from packages.tools.ci.entrypoints import ACTIONS, ROOT, check_generated, inventory
from packages.tools.ci.registry import catalog
from packages.tools.ci.requirements import acceptance
from packages.tools.ci.suite_layout import SUITES
from packages.tools.testing.local_portal import ADDRESS

OUT = Path("build/evidence")


def readme(index):
    actions = index["tasks"]
    tasks = [f"`task {name}`" for name in ("setup", "serve", "verify", "docs") if name in actions]
    setup, serve, verify, docs = tasks
    return (
        "# 文継（Fumitsugi）\n\n"
        "社内文書の公開・承認・根拠確認を行うポータル。\n\n"
        f"Git・Task・uvを用意して {setup} を実行する。{serve} で合成環境を起動し、"
        f"{verify} で検証する。個別テストと配備の手順は {docs} が生成する "
        "`build/evidence/developer-guide.md` と[検証履歴](https://github.com/tsuji-tomonori/fumitsugi/tree/evidence)にある。\n\n"
        "初回はCDK bootstrap済みのリージョンを使い、[OIDCロール](deploy/aws/github-actions-oidc.yml)の出力と"
        "対象リージョンをGitHub Environment `main` の `AWS_DEPLOY_ROLE_ARN` と `AWS_REGION` に設定する。"
        "[配備](.github/workflows/deploy.yml)後に利用者をCognitoへ招待し、監査担当者は `auditors` グループに追加する。\n"
    )


def individual(root):
    registry = {test: cid for goal in catalog().values() for cid, test in goal["conditions"].items() if test}
    result = {}
    for path in sorted(name for name in SUITES if Path(name).match("test_*.py")):
        for node in acceptance((root / path).read_text(), path):
            if not re.fullmatch(r"[\w/]+\.py::test_\w+", node):
                raise ValueError("受入条件のパスが不正です。")
            cid = registry[node.split("::")[1]]
            if cid in result:
                raise ValueError(f"{cid} の実行先が重複しています。")
            result[cid] = f"uv run --locked --all-groups python -m pytest -q {node}"
    if set(result) != set(registry.values()):
        raise ValueError("個別実行の案内に未登録の受入条件があります。")
    return dict(sorted(result.items()))


def render(data, infra):
    rows = [
        "# 起動・検証・配備の手順",
        "",
        "## ローカルで試す",
        "",
        f"Git、Task v3、uv と Python `{data['python']}` を利用する。完全な履歴を取得し、ルートで `task setup` を実行する。"
        "比較元を読む検査には過去のコミットが必要となる。依存取得と初回の画面構築には外部接続が必要となる。",
        "",
        f"`task serve` を実行し {ADDRESS} でログインする。認証・利用者は合成用で、DBと添付は停止時に破棄する。"
        "本番用の環境変数やAWS認証情報は不要。ポート8042を空け、終了時に Ctrl+C を押す。",
        "",
        "変更後に `task verify`、続いて `task test:mutation` を実行する。"
        "受入試験の個別再実行は下表を使う。ブラウザー、形式検証、配布物、配備の結果は正式CIで別に確認する。",
        "",
        "案内を更新するときは `task docs:write` の後に `task docs:check` を実行する。",
        "",
        "[実行入口の一覧](entry-points.json)・[パッケージ配置](repository-layout.md)・[完成の定義](completion.md)",
        "",
        "## タスク",
        "",
    ]
    for name, task in data["tasks"].items():
        before = "、".join(task["requires"])
        rows.append(f"- `task {name}` {ACTIONS[name]}" + (f"（先行タスク {before}）" if before else ""))
    rows.extend(
        [
            "",
            "## 予約同時実行の余裕を照合する",
            "",
            "明示的な読取権限を持つ担当者が、対象の統合コミットをチェックアウトし、同じVerifyの配布物を別の空ディレクトリに展開する。"
            "FUMITSUGI_DISTRIBUTION に展開先、FUMITSUGI_QUOTA_ACCOUNT に照会対象、AWS_REGION に対象リージョンを指定し、"
            "手動で task capacity:account を実行する。STSの認証先とLambdaのアカウント設定を照会する。"
            "認証情報はSDKの標準設定を使う。アカウント番号と認証値は掲載しない。",
            "",
            "結果は build/private/lambda-capacity.json に保存する。現在の予約を残したまま今回の設定を追加する保守的な見込みであり、"
            "実際の同時実行数や料金の見積りとは区別する。取得失敗と残量不足は異常終了する。通常CIでは照会しない。",
            "",
            "## 正式CIと配備",
            "",
            "作業ブランチからmain宛てにPRを作成する。最新の先端でVerifyのtest成功を確認してマージする。"
            "統合コミットで再検証し、証跡公開とDeploy to AWSのG6まで同じSHAで確認する。",
            "",
            "初回の設定はリポジトリのREADMEを参照する。環境名mainでOIDCとCDKを使用し、"
            "同じ検証済み配布物を反映して移行、公開操作、権限失効、保存した結果の読み戻しを行う。"
            "復旧演習の手動実行は隔離した合成環境に限る。",
        ]
    )
    if infra:
        rows.extend(["", "[CDKで合成したAWS構成と設定](infrastructure.md)"])
    for path, flow in data["workflows"].items():
        rows.extend(["", f"### `{path}`", "", "起動条件　" + "、".join(flow["events"]), ""])
        for field, label in [("env", "環境変数"), ("vars", "GitHub変数"), ("secrets", "シークレット")]:
            rows.append(f"- {label}　" + ("、".join(f"`{x}`" for x in flow[field]) or "なし"))
        rows.append("")
        for job, steps in flow["jobs"].items():
            destinations = dict.fromkeys(step["path"] for step in steps)
            rows.append(f"- `{job}`　" + ("、".join(f"`{x}`" for x in destinations) or "ワークフロー内の処理"))
    rows.extend(["", "## 受入条件ごとの再実行", ""])
    rows.extend(f"- {cid}　`{cmd}`" for cid, cmd in data["tests"].items())
    return "\n".join(rows) + "\n"


def outputs(root, infra=False):
    data = inventory(root)
    data["python"] = tomllib.loads((root / "pyproject.toml").read_text())["project"]["requires-python"]
    data["tests"] = individual(root)
    return {
        "README.md": readme(data),
        "developer-guide.md": render(data, infra),
        "entry-points.json": json.dumps(data, sort_keys=True, ensure_ascii=False, indent=2) + "\n",
    }


def materialize(root=ROOT, out=OUT, *, write=False, check=False, infra=False):
    generated = outputs(root, infra)
    present = any((out / name).exists() for name in generated)
    for name, content in generated.items():
        path = (root if name == "README.md" else out) / name
        should_write = write if name == "README.md" else not check
        if should_write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
        elif name == "README.md" or present:
            if not path.is_file() or path.read_bytes() != content.encode():
                raise ValueError(f"{name} の生成結果が古くなっています。task docs:write で再生成してください。")
    if check and present:
        check_generated(out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = parser.parse_args()
    materialize(write=args.write, check=args.check, infra=Path("cdk.out/Fumitsugi.template.json").is_file())
