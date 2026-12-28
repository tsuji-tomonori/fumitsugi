"""独立した業務例。判定表・配布実装・テスト結果のいずれにも依存しない。"""

CLAIMS = {
    "publish": ("PUB-001", "PUB-002", "PUB-007"),
    "grant": ("ACCESS-014", "ACCESS-030", "ACCESS-031"),
    "revoke": ("ACCESS-014", "ACCESS-031"),
    "read": ("ACCESS-014", "ACCESS-030", "ACCESS-031"),
    "revise": ("PUB-002", "PUB-001"),
    "retire": ("ACCESS-028", "QA-198"),
    "sheet": ("UI-231", "UI-233", "QA-284"),
}
ASSERTIONS = (
    "not mismatch",
    "actual['status'] == expected['status'] == case['status']",
    "actual['writes'] == expected['writes']",
    "actual['pending'] == expected['pending']",
    "actual['audit'] == expected['audit']",
    "actual == expected",
)
ROLES = {
    "owner": {"audience", "edit", "grant", "revoke"},
    "approver": {"audience", "edit", "publish", "grant", "revoke"},
    "member": {"audience", "edit"},
    "reader": {"audience"},
    "outside": set(),
}


def outcome(operation, case):
    if operation == "sheet":
        accepted = {"display": {"legacy", "v1", "v2"}, "approve": {"v1", "v2"}}
        return 200 if case["proof"] in accepted[case["mode"]] else 409
    if operation == "retire":
        if case["admin"] != "active":
            return 403
        if case["target"] == "self":
            return 422
        return 200 if case["receipt"] == 0 else 409
    ability = ROLES[case["role"]]
    if operation == "read":
        ticket = case["state"] == "granted" and case["epoch"] == 0
        visible = "audience" in ability and ("edit" in ability or ticket)
        return 200 if visible and (case["release"], case["revision"]) == ("current", 0) else 404
    required = {"revise": "edit", "revoke": "revoke", "publish": "audience", "grant": "audience"}[operation]
    if required not in ability:
        return 403
    if operation == "revoke":
        return 200 if (case["generation"], case["state"]) == (0, "granted") else 409
    if operation == "revise":
        return 200 if (case["route"], case["sequence"]) == ("current", 0) else 409
    if operation == "publish":
        valid = (case["sequence"], case["revision"], case["route"]) == (0, 0, "current")
    else:
        valid = (case["epoch"], case["generation"], case["state"]) == (0, 0, "pending")
    if not valid:
        return 409
    return 200 if operation in ability else 403


def expected(operation, case):
    status = outcome(operation, case)
    unchanged = {
        "status": status,
        "result": None,
        "writes": {},
        "audit": [],
        "pending": [],
        "objects": 0,
        "release": None,
        "grant": None,
        "other": None,
        "draft_saved": False,
        "current": None,
        "vote": None,
    }
    if status != 200:
        return unchanged
    fence = {"group": 2, "policy": 1, "doc": 1}
    record = {"audit": 1, "audit-trace": 1}
    if operation == "publish":
        return unchanged | dict(
            result="r5",
            writes=fence | {"rev": 1, "outbox": 1, "audit": 2, "audit-trace": 2},
            audit=["公開", "承認"],
            pending=["r5"],
            release="r5",
            current="r5",
            vote="公開済み",
        )
    if operation == "revise":
        return unchanged | dict(
            result=6,
            writes=fence | record | {"rev": 1},
            audit=["保存"],
            current="r5",
            objects=1,
            draft_saved=True,
            vote="承認待ち",
        )
    if operation in {"grant", "revoke"}:
        ticket, label = {"grant": ("承認済み", "閲覧承認"), "revoke": ("取消済み", "閲覧承認取消")}[operation]
        return unchanged | dict(
            result=ticket, grant=ticket, writes=fence | record | {"access": 1}, audit=[label], current="r5"
        )
    if operation == "read":
        return unchanged | dict(result=["r5", "保存された手順"], writes=record, audit=["閲覧"])
    if operation == "retire":
        return unchanged | dict(
            result="operator", writes={"governance": 1, "org-audit": 1, "policy": 1}, other=False
        )
    return unchanged | dict(result=2)


def difference(operation, point, reference, model, actual):
    if reference != expected(operation, point):
        raise ValueError(f"差し替えた期待値です。{operation} {point}")
    kind = {(False, False): None, (True, False): "モデルのみ", (False, True): "実装のみ", (True, True): "両方"}[
        model != reference["status"], actual != reference
    ]
    if not kind:
        return None
    return {
        "operation": operation,
        "claims": list(CLAIMS[operation]),
        "input": point,
        "expected": reference,
        "actual": actual,
        "model": model,
        "assertion": ASSERTIONS[-1] if reference != actual else ASSERTIONS[1],
        "source": kind,
    }
