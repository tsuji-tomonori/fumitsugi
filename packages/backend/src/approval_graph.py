"""保存する承認段階と、申請者ごとに解決した経路を区別する。"""

import json
import os

from pydantic import ValidationError

from packages.backend.src.errors import Problem, require
from packages.backend.src.schemas import ApprovalStage

STAGE = "stage:"
PLAN = "plan:"


def token(prefix, value):
    return prefix + json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def graph_config(values):
    return any(not isinstance(value, str) or value.startswith(STAGE) for value in values)


def require_activation(*settings):
    if any(graph_config(row.get(route, [])) for row in settings for route in ("steps", "access_steps")):
        require(
            os.environ.get("FUMITSUGI_APPROVAL_GRAPH_ENABLED") == "1",
            409,
            "並列承認の設定は互換性を確認してから有効になります。",
        )


def configured(value):
    try:
        if isinstance(value, str):
            return ApprovalStage.model_validate_json(value.removeprefix(STAGE)).model_dump()
        return ApprovalStage.model_validate(value).model_dump()
    except ValidationError as exc:
        raise Problem(422, "承認段階のID・担当・先行段階・条件を確認してください。") from exc


def ordered(stages):
    by_id = {stage["id"]: stage for stage in stages}
    require(len(by_id) == len(stages), 422, "承認段階IDが重複しています。")
    for stage in stages:
        after = stage["after"]
        require(len(after) == len(set(after)) and set(after) <= by_id.keys(), 422, "先行段階を確認してください。")
        when, unless = set(stage["when_any"]), set(stage["unless_any"])
        require(not when or when - unless, 422, "適用条件が成立しません。")
    expanded = set()
    result = []
    while len(result) < len(stages):
        ready = [s for s in stages if s["id"] not in expanded and set(s["after"]) <= expanded]
        require(ready, 422, "循環または到達できない承認段階があります。")
        result.extend(ready)
        expanded.update(stage["id"] for stage in ready)
    return result


def normalize(values):
    if not graph_config(values):
        require(
            all(not value.startswith(PLAN) for value in values),
            422,
            "試行結果ではなく承認設定を指定してください。",
        )
        return values
    require(
        all(not isinstance(v, str) or v.startswith(STAGE) for v in values),
        422,
        "順次承認と段階IDの指定を同じ設定に混在させないでください。",
    )
    return [token(STAGE, stage) for stage in ordered([configured(value) for value in values])]


def assignee(value):
    if value.startswith(STAGE):
        return configured(value)["assignee"]
    if value.startswith(PLAN):
        return plan_stage(value)["assignee"]
    return value


def configuration_groups(value):
    if not value.startswith(STAGE):
        return []
    spec = configured(value)
    return spec["when_any"] + spec["unless_any"]


def plan_stage(value):
    return json.loads(value.removeprefix(PLAN))


def graph_plan(steps):
    return any(step.startswith(PLAN) for step in steps)


def resolve(layers, member, applicant):
    """上位の全終端を完了してから下位へ進む。除外段階はその先行段階へ接続し直す。"""
    legacy = set()
    terminals = []
    result = []
    for namespace, values in layers:
        if graph_config(values):
            stages = [configured(value) for value in values]
        else:
            stages = []
            for index, role in enumerate(values):
                role = delegated(role, member, applicant)
                if role not in legacy:
                    legacy.add(role)
                    stages.append(
                        dict(
                            id=str(index),
                            assignee=role,
                            after=[stages[-1]["id"]] if stages else [],
                            when_any=[],
                            unless_any=[],
                        )
                    )
        resolved = {}
        included = []
        for stage in ordered(stages):
            parents = sorted({id for parent in stage["after"] for id in resolved[parent]})
            if not stage["after"]:
                parents = terminals
            active = applicant is None or (
                (not stage["when_any"] or any(member(key, applicant) for key in stage["when_any"]))
                and not any(member(key, applicant) for key in stage["unless_any"])
            )
            qualified = namespace + "/" + stage["id"]
            resolved[stage["id"]] = [qualified] if active else parents
            if active:
                row = dict(id=qualified, assignee=delegated(stage["assignee"], member, applicant), after=parents)
                included.append(row)
                result.append(token(PLAN, row))
        if included:
            predecessors = {parent for stage in included for parent in stage["after"]}
            terminals = sorted(({stage["id"] for stage in included} | set(terminals)) - predecessors)
    require(len(result) <= 320, 422, "適用される承認段階は320以内にしてください。")
    return result


def delegated(role, member, applicant):
    if applicant is not None and role.startswith("delegate/"):
        key = role[9:]
        return key if member(key, applicant) else "project_leader"
    return role


def ready(steps, voted):
    return [stage for stage in steps if stage["id"] not in voted and set(stage["after"]) <= voted]


def history(item):
    """段階への投票順・先行制約を再検査し、誰がどこに投票したかを返す。"""
    if not graph_plan(item["steps"]):
        return [(None, step, voter) for step, voter in zip(item["steps"], item["votes"], strict=False)]
    stages = [plan_stage(step) for step in item["steps"]]
    ids = item.get("vote_stages", [])
    require(len(ids) == len(item["votes"]), 409, "保存された承認段階が一致しません。")
    voted = set()
    entries = []
    for stage_id, voter in zip(ids, item["votes"], strict=True):
        current = {stage["id"]: stage for stage in ready(stages, voted)}
        require(stage_id in current, 409, "保存された承認順が一致しません。")
        entries.append((stage_id, current[stage_id]["assignee"], voter))
        voted.add(stage_id)
    return entries


def unvoted(item):
    """並列段階は保存した投票先IDで未投票を識別する。"""
    if not graph_plan(item["steps"]):
        return item["steps"][len(item.get("votes", [])) :]
    voted = {stage_id for stage_id, _, _ in history(item)}
    return [step for step in item["steps"] if plan_stage(step)["id"] not in voted]
