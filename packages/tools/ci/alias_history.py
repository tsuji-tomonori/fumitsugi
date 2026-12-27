"""公開中の関数版・配備元と本番検証の組を、環境変数の値を公開せずに保存する。"""

import argparse
import json
import os
import re
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import urlopen

from packages.tools.ci.release import marker

PREFIXES = {"Api": "ApiHandler", "Worker": "IndexHandler", "Encoder": "JapaneseEncoder"}


def collect(cfn, functions, site_sha):
    marker(site_sha)
    entries = [
        r
        for page in cfn.get_paginator("list_stack_resources").paginate(StackName="Fumitsugi")
        for r in page["StackResourceSummaries"]
        if r["ResourceType"] == "AWS::Lambda::Function"
    ]
    aliases = {}
    for key, prefix in PREFIXES.items():
        [name] = [r["PhysicalResourceId"] for r in entries if r["LogicalResourceId"].startswith(prefix)]
        alias = functions.get_alias(FunctionName=name, Name="live")
        version = alias["FunctionVersion"]
        if not version.isdigit() or alias.get("RoutingConfig", {}).get("AdditionalVersionWeights"):
            raise ValueError("切戻し先の関数版を一意に特定できません。")
        config = functions.get_function_configuration(FunctionName=name, Qualifier=version)
        if config["Version"] != version:
            raise ValueError("公開版が一致しません。")
        origin = config.get("Environment", {}).get("Variables", {}).get("FUMITSUGI_SOURCE_SHA")
        if origin is not None:
            marker(origin)
        aliases[key] = {"version": version, "source_sha": origin, "code_sha256": config["CodeSha256"]}
        if key == "Api":
            variables = config.get("Environment", {}).get("Variables", {})
            for feature, format_key, enabled_key, versions in (
                ("approval_graph", "FUMITSUGI_APPROVAL_GRAPH_FORMAT", "FUMITSUGI_APPROVAL_GRAPH_ENABLED", ("1",)),
                (
                    "native_spreadsheet",
                    "FUMITSUGI_NATIVE_SPREADSHEET_FORMAT",
                    "FUMITSUGI_NATIVE_SPREADSHEETS",
                    ("1", "2"),
                ),
            ):
                version_marker = variables.get(format_key)
                enabled = variables.get(enabled_key)
                if version_marker is not None or enabled is not None:
                    if version_marker not in versions and not (version_marker is None and enabled == "0"):
                        raise ValueError(f"公開中の{feature}の読取り形式を確認できません。")
                    if version_marker is None:
                        continue
                    if enabled not in ("0", "1"):
                        raise ValueError(f"公開中の{feature}の有効化状態を確認できません。")
                    aliases[key][feature + "_format"] = int(version_marker)
                    aliases[key][feature + "_enabled"] = enabled == "1"
            contract = variables.get("FUMITSUGI_SHARED_READER_SHA256")
            if contract is not None or aliases[key].get("native_spreadsheet_format") == 2:
                if not isinstance(contract, str) or not re.fullmatch("[a-f0-9]{64}", contract):
                    raise ValueError("公開中APIの共同読取り契約を確認できません。")
                aliases[key]["reader_contract"] = contract
            if aliases[key].get("native_spreadsheet_format") == 2:
                for feature, run_key in (
                    ("approval_graph", "FUMITSUGI_APPROVAL_GRAPH_ACTIVATION_RUN"),
                    ("native_spreadsheet", "FUMITSUGI_NATIVE_SPREADSHEET_ACTIVATION_RUN"),
                ):
                    run = variables.get(run_key)
                    enabled = aliases[key].get(feature + "_enabled")
                    if (
                        not isinstance(run, str)
                        or not re.fullmatch("0|[1-9][0-9]*", run)
                        or ((run != "0") != (enabled is True))
                    ):
                        raise ValueError(f"公開中の{feature}の有効化証跡を確認できません。")
                    aliases[key][feature + "_activation_run"] = int(run) or None
                if aliases[key]["native_spreadsheet_enabled"]:
                    for field in ("run", "attempt"):
                        value = variables.get("FUMITSUGI_NATIVE_RELEASE_" + field.upper(), "")
                        if not re.fullmatch("[1-9][0-9]*", value):
                            raise ValueError("表計算を配備した実行・試行を確認できません。")
                        aliases[key]["native_release_" + field] = int(value)
    return {"release_sha": site_sha, "functions": aliases}


def verified(before, after, sha, pins, run):
    if after["release_sha"] != sha or set(after["functions"]) != PREFIXES.keys():
        raise ValueError("本番で検証した版が一致しません。")
    for name, fn in after["functions"].items():
        if name in pins:
            if str(pins[name]) != fn["version"]:
                raise ValueError("指定した切戻し版が使われていません。")
        elif fn["source_sha"] != sha:
            raise ValueError("関数の配備元が一致しません。")
    return {"rollback": before, "verified": after, "production_run": run}


def snapshot(first=False):
    import boto3
    from botocore.exceptions import ClientError

    cfn = boto3.client("cloudformation")
    try:
        [stack] = cfn.describe_stacks(StackName="Fumitsugi")["Stacks"]
    except ClientError as error:
        info = error.response.get("Error", {})
        if first and info.get("Code") == "ValidationError" and "does not exist" in info.get("Message", ""):
            return {"release_sha": None, "functions": {}}
        raise
    [url] = [item["OutputValue"] for item in stack["Outputs"] if item["OutputKey"] == "PortalUrl"]
    parsed = urlsplit(url)
    if parsed.scheme != "https" or not (parsed.hostname or "").endswith(".cloudfront.net"):
        raise ValueError("公開入口を確認してください。")
    with urlopen(url.rstrip("/") + "/release.json?run=" + os.environ["GITHUB_RUN_ID"], timeout=20) as reply:
        sha = json.load(reply)["sha"]
    current = collect(cfn, boto3.client("lambda"), sha)
    for feature, output in (
        ("approval_graph", "ApprovalGraphFloor"),
        ("native_spreadsheet", "NativeSpreadsheetFloor"),
    ):
        floors = [item["OutputValue"] for item in stack["Outputs"] if item["OutputKey"] == output]
        if len(floors) > 1:
            raise ValueError("公開中の共同互換性床を特定できません。")
        current[feature + "_floor"] = json.loads(floors[0]) if floors else None
    return current


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("before", "after"))
    parser.add_argument("directory", type=Path)
    parser.add_argument("--lifecycle", type=Path)
    args = parser.parse_args()
    args.directory.mkdir(exist_ok=True, parents=True)
    previous = args.directory / "previous.json"
    snapshot_data = snapshot(first=args.phase == "before")
    if args.phase == "before":
        previous.write_text(json.dumps(snapshot_data, sort_keys=True))
    else:
        result = verified(
            json.loads(previous.read_text()),
            snapshot_data,
            os.environ["GITHUB_SHA"],
            json.loads(Path("deploy/rollback.json").read_text()),
            os.environ["GITHUB_RUN_ID"],
        )
        from packages.infra.approval_graph_floor import deployment_configuration
        from packages.tools.ci.native_spreadsheet_floor import verify_after

        pins = json.loads(Path("deploy/rollback.json").read_text())
        config = deployment_configuration(
            Path("deploy/approval-graph.json"), Path("deploy/native-spreadsheet.json"), pins
        )
        verify_after(config, pins, snapshot_data)
        if args.lifecycle or config["native_spreadsheet"]["enabled"]:
            from packages.infra.approval_graph_floor import deployment_identity
            from packages.tools.ci.lifecycle import verify_delivery

            if not args.lifecycle:
                raise ValueError("表計算の本番検証が必要です。")
            result["lifecycle"] = json.loads(args.lifecycle.read_text())
            if config["native_spreadsheet"]["enabled"]:
                result["native_grant"] = json.loads((args.directory / "graph-gate.json").read_text())
                if result["native_grant"]["features"] != config:
                    raise ValueError("実配備した表計算の有効化設定が異なります。")
            verify_delivery(result, deployment_identity())
        (args.directory / "verified.json").write_text(json.dumps(result, sort_keys=True, indent=2))
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as out:
            out.write("直前の検証済み配備と関数別の切戻し先\n\n")
            out.write("| 関数 | 直前の版 | 直前の配備SHA | 現在の版 |\n|---|---:|---|---:|\n")
            for key, current in result["verified"]["functions"].items():
                old = result["rollback"]["functions"].get(key, {"version": "初回"})
                out.write(
                    f"| {key} | {old['version']} | {result['rollback']['release_sha']} | {current['version']} |\n"
                )
