"""制限付き一段承認・現行権限・保存版の入力空間と優先規則。"""

from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import combinations, product

DELTAS = (-1, 0, 1)
ROLES = ("owner", "approver", "member", "reader", "outside")
STATES = ("pending", "granted", "revoked", "returned")
SCOPE = {
    "publish": ("PUB-001", "PUB-002", "PUB-007"),
    "grant": ("ACCESS-014", "ACCESS-030", "ACCESS-031"),
    "revoke": ("ACCESS-014", "ACCESS-031"),
    "read": ("ACCESS-014", "ACCESS-030", "ACCESS-031"),
    "revise": ("PUB-002", "PUB-001"),
    "retire": ("ACCESS-028", "QA-198"),
    "sheet": ("UI-231", "UI-233", "QA-284"),
}
BOUNDS = {
    "publish": dict(role=ROLES, sequence=DELTAS, revision=DELTAS, route=("current", "changed")),
    "grant": dict(role=ROLES, generation=DELTAS, state=STATES, epoch=DELTAS),
    "revoke": dict(role=ROLES, generation=DELTAS, state=STATES),
    "read": dict(role=ROLES, state=STATES, epoch=DELTAS, release=("current", "paused", "absent"), revision=DELTAS),
    "revise": dict(role=ROLES, sequence=DELTAS, route=("current", "changed")),
    "retire": dict(admin=("active", "revoked", "disabled"), target=("self", "other"), receipt=DELTAS),
    "sheet": dict(mode=("display", "approve"), proof=("legacy", "v1", "v2", "unknown", "mismatch", "tampered")),
}
NOT_APPLICABLE = {
    "publish": "一段の最終承認を扱う。並列の合流・差戻しは別の遷移検査。",
    "grant": "申請者は読者。承認者の候補として現在の責任者が存在する。",
    "revoke": "組織管理権限のない利用者による取消。責任者と編集可能な所有者を区別する。",
    "read": "公開版を番号指定で取得する。外部所属は閲覧部署の全層で対象外。",
    "revise": "有効な本文と承認経路のある新規改訂。編集途中の個人保存は別経路。",
    "retire": "登録済みの管理者同士の剥奪。未登録の外部権限の人数を推定しない。",
    "sheet": "固定版の派生結果の照合。数式の再計算と表示内容の正当性は別の検査。",
}
EXAMPLES = {
    "publish": "申請者と別人の責任者が現在の申請版を承認する",
    "grant": "責任者が読者の閲覧申請に回答する",
    "revoke": "公開範囲から外す前に付与済みの閲覧承認を取り消す",
    "read": "承認済みの読者が公開時の版を再取得する",
    "revise": "所属する編集者が改訂を提出する",
    "retire": "現在の管理者が別の管理者の権限を剥奪する",
    "sheet": "旧形式の保存版を表示し、派生証跡のない旧申請の承認を拒む",
}


@dataclass(frozen=True)
class Rule:
    name: str
    priority: int
    status: int
    when: tuple

    def matches(self, point):
        return all(point[key] in values for key, values in self.when)


def rule(name, priority, status, **when):
    return Rule(
        name, priority, status, tuple((k, (v,) if not isinstance(v, tuple) else v) for k, v in when.items())
    )


# 数字の小さい拒否を先に適用する。許可にも全ての前提を明記する。
MOVED = (-1, 1)
LEADERS = ("owner", "approver")
TEAM = (*LEADERS, "member")
RULES = {
    "publish": (
        rule("対象外所属", 1, 403, role="outside"),
        rule("異なる世代", 2, 409, sequence=MOVED),
        rule("異なる申請版", 3, 409, revision=MOVED),
        rule("経路変更", 4, 409, route="changed"),
        rule("本人または非担当", 5, 403, role=("owner", "member", "reader")),
        rule("最終承認", 6, 200, role="approver", sequence=0, revision=0, route="current"),
    ),
    "grant": (
        rule("対象外所属", 1, 403, role="outside"),
        rule("異なる世代", 2, 409, generation=MOVED),
        rule("承認待ち以外", 3, 409, state=("granted", "revoked", "returned")),
        rule("設定変更", 4, 409, epoch=MOVED),
        rule("本人または非担当", 5, 403, role=("member", "reader")),
        rule("付与", 6, 200, role=LEADERS, generation=0, state="pending", epoch=0),
    ),
    "revoke": (
        rule("管理対象外", 1, 403, role=("member", "reader", "outside")),
        rule("異なる世代", 2, 409, generation=MOVED),
        rule("未承認", 3, 409, state=("pending", "returned", "revoked")),
        rule("失効", 4, 200, role=LEADERS, generation=0, state="granted"),
    ),
    "read": (
        rule("別所属", 1, 404, role="outside"),
        rule("公開中以外", 2, 404, release=("paused", "absent")),
        rule("別版", 3, 404, revision=MOVED),
        rule("閲覧権なし", 4, 404, role="reader", state=("pending", "revoked", "returned")),
        rule("設定変更", 5, 404, role="reader", epoch=MOVED),
        rule("所属編集者", 6, 200, role=TEAM, release="current", revision=0),
        rule("閲覧承認", 6, 200, role="reader", state="granted", epoch=0, release="current", revision=0),
    ),
    "revise": (
        rule("編集不可", 1, 403, role=("outside", "reader")),
        rule("異なる世代", 2, 409, sequence=MOVED),
        rule("経路変更", 3, 409, route="changed"),
        rule("改訂", 4, 200, role=TEAM, sequence=0, route="current"),
    ),
    "retire": (
        rule("権限失効", 1, 403, admin=("revoked", "disabled")),
        rule("自己剥奪", 2, 422, target="self"),
        rule("確認対象の変更", 3, 409, receipt=MOVED),
        rule("他者剥奪", 4, 200, admin="active", target="other", receipt=0),
    ),
    "sheet": (
        rule("旧申請", 1, 409, proof="legacy", mode="approve"),
        rule("未知または破損", 2, 409, proof=("unknown", "mismatch", "tampered")),
        rule("旧保存版", 3, 200, proof="legacy", mode="display"),
        rule("照合済み", 3, 200, proof=("v1", "v2")),
    ),
}

# 操作の有無を決定表の行数から推定しない。
TRANSITIONS = (
    ("draft", "publish", "released"),
    ("released", "revise", "draft"),
    ("released", "request", "pending"),
    ("pending", "grant", "granted"),
    ("pending", "return", "returned"),
    ("granted", "revoke", "revoked"),
    ("revoked", "request", "pending"),
    ("returned", "request", "pending"),
    ("granted", "read", "granted"),
)


def domain(name):
    axes = BOUNDS[name]
    for values in product(*axes.values()):
        yield dict(zip(axes, values, strict=True))


def transitions(edges):
    reached = {"draft"}
    witnesses = {"draft": []}
    for _ in range(len(edges)):
        for start, op, end in edges:
            if start in reached and end not in reached:
                reached.add(end)
                witnesses[end] = [*witnesses[start], op]
    if Counter(edges) != Counter(TRANSITIONS) or any(start not in reached for start, _, _ in edges):
        raise ValueError(f"遷移削除・重複または到達不能です。{sorted(set(TRANSITIONS) ^ set(edges))}")
    return witnesses


def analyze(name, rules):
    points = list(domain(name))
    conflicts = {}
    used = Counter()
    selections = []
    supports = defaultdict(set)
    witnesses = {}

    def defect(key, index, names):
        conflicts.setdefault(
            (key, tuple(names)),
            {
                "class": key,
                "claims": list(SCOPE[name]),
                "operation": name,
                "input": points[index] if index is not None else None,
                "rules": list(names),
                "example": EXAMPLES[name],
            },
        )

    for index, point in enumerate(points):
        hits = [r for r in rules if r.matches(point)]
        for hit in hits:
            supports[hit.name].add(index)
        if not hits:
            defect("未分類", index, [])
            continue
        priority = min(r.priority for r in hits)
        choices = [r for r in hits if r.priority == priority]
        names = [r.name for r in choices]
        outcomes = {r.status for r in choices}
        if len(choices) > 1:
            defect("矛盾" if len(outcomes) > 1 else "重複", index, names)
        selected = choices[0]
        if selected.status not in (200, 403, 404, 409, 422):
            defect("未決", index, names)
        if selected.status == 200 and point.get("role") == "outside":
            defect("別所属への許可", index, names)
        used[selected.name] += 1
        witnesses.setdefault(selected.name, point)
        selections.append({"input": point, "rule": selected.name, "status": selected.status})
    for r in rules:
        if not used[r.name]:
            defect(
                "到達不能" if supports[r.name] else "前提が常に偽", min(supports[r.name], default=None), [r.name]
            )
    if len({rule.name for rule in rules}) != len(rules):
        defect("重複名", None, [])
    if {s["status"] == 200 for s in selections} != {True, False}:
        defect("許可・拒否の証人不足", None, [])
    relations = []
    for left, right in combinations(sorted(supports), 2):
        a, b = supports[left], supports[right]
        if not (a and b and (a <= b or b <= a)):
            continue
        first, second = (left, right) if a <= b else (right, left)
        relations.append(
            {
                "class": "等価候補" if a == b else "含意候補",
                "from": first,
                "to": second,
                "input": points[min(a & b)],
            }
        )
    return {
        "claims": list(SCOPE[name]),
        "scope": NOT_APPLICABLE[name],
        "example": EXAMPLES[name],
        "denominator": len(points),
        "decisions": selections,
        "witnesses": witnesses,
        "relations": relations,
        "defects": list(conflicts.values()),
    }


def check(rules=RULES, edges=TRANSITIONS):
    if rules.keys() != BOUNDS.keys() or BOUNDS.keys() != SCOPE.keys():
        raise ValueError("対象操作が一致しません。")
    results = {name: analyze(name, rows) for name, rows in rules.items()}
    for result in results.values():
        if result["defects"]:
            raise ValueError(f"有限入力の判定に不備があります。{result['defects'][0]}")
    return {"tables": results, "paths": transitions(edges), "transitions": list(map(list, edges))}
