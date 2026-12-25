"""並列の固定業務ケースに対する独立期待値。"""

import json
from xml.etree.ElementTree import parse

# channel, actor, stage, expected HTTP status
CASES = {
    "pub-early-join": ("publication", "lead", "joint", 409),
    "pub-self": ("publication", "owner", "a", 403),
    "pub-foreign": ("publication", "review-a", "a", 409),
    "pub-inactive-condition": ("publication", "review-c", "extra", 409),
    "pub-a": ("publication", "review-a", "a", 200),
    "pub-stale": ("publication", "review-b", "b", 409),
    "pub-repeated": ("publication", "review-a", "a", 409),
    "pub-early-after-a": ("publication", "lead", "joint", 409),
    "pub-b": ("publication", "review-b", "b", 200),
    "pub-join": ("publication", "lead", "joint", 200),
    "access-early-extra": ("access", "review-c", "extra", 409),
    "access-self": ("access", "reader2", "a", 403),
    "access-foreign": ("access", "review-a", "a", 409),
    "access-b": ("access", "review-b", "b", 200),
    "access-a": ("access", "review-a", "a", 200),
    "access-extra-stale": ("access", "review-c", "extra", 409),
    "access-early-join": ("access", "lead", "joint", 409),
    "access-extra": ("access", "review-c", "extra", 200),
    "access-prior-lost": ("access", "lead", "joint", 409),
    "access-join": ("access", "lead", "joint", 200),
    "access-closed": ("access", "lead", "joint", 409),
}
HISTORY = {
    "pub-early-join": (),
    "pub-self": (),
    "pub-foreign": (),
    "pub-inactive-condition": (),
    "pub-a": (),
    "pub-stale": ("a",),
    "pub-repeated": ("a",),
    "pub-early-after-a": ("a",),
    "pub-b": ("a",),
    "pub-join": ("a", "b"),
    "access-early-extra": (),
    "access-self": (),
    "access-foreign": (),
    "access-b": (),
    "access-a": ("b",),
    "access-extra-stale": ("b", "a"),
    "access-early-join": ("b", "a"),
    "access-extra": ("b", "a"),
    "access-prior-lost": ("b", "a", "extra"),
    "access-join": ("b", "a", "extra"),
    "access-closed": ("b", "a", "extra", "joint"),
}
ATTRIBUTES = {
    "actor": "合成認証主体",
    "applicant": "版または閲覧申請の確定author",
    "selected": "HTTPで選択した段階ID",
    "generation": "確定したdoc.sequenceまたはaccess.generation",
    "requested": "HTTPで送信する期待世代",
    "plan": "確定した適用済み段階のID・担当・先行依存",
    "completed": "確定したvote_stages",
    "voters": "確定したvotes",
    "members": "確定したgroup.members/leadersの全員",
    "disabled": "確定したgovernance.disabled",
    "pending": "対象版のdraftまたは申請状態",
    "condition_members": "条件対象の確定group.members",
}


def validate(rows):
    seen = set()
    for row in rows:
        case = row["case"]
        if case not in CASES or case in seen:
            raise ValueError("並列認可ケースが不明または重複")
        seen.add(case)
        channel, actor, stage, status = CASES[case]
        if (
            row["channel"] != channel
            or row["status"] != status
            or row["allowed"] is not (status == 200)
            or row["changed"] is not (status == 200)
        ):
            raise ValueError("並列認可の独立期待と実測が不一致")
        f = row["facts"]
        if (
            set(f) != set(ATTRIBUTES)
            or f["actor"] != actor
            or f["selected"].split("/")[-1] != stage
            or type(f["generation"]) is not int
            or type(f["requested"]) is not int
            or f["requested"] != f["generation"] - int("stale" in case)
            or type(f["pending"]) is not bool
            or not all(
                isinstance(f[key], list)
                for key in ("plan", "completed", "voters", "members", "disabled", "condition_members")
            )
            or len(f["completed"]) != len(f["voters"])
            or any(set(item) != {"id", "after", "assignee"} for item in f["plan"])
        ):
            raise ValueError("並列認可の確定属性が不足")
        plan = {item["id"]: item for item in f["plan"]}
        if len(plan) != len(f["plan"]) or not set(f["completed"]) <= plan.keys():
            raise ValueError("並列認可の確定属性が不正")
        # 固定対象の文書/閲覧申請で条件付き段階が実際に解決されたかを別の業務表で照合する。
        prefixes = {identifier.rsplit("/", 1)[0] for identifier in plan}
        extra = f["applicant"] in f["condition_members"]
        if len(prefixes) != 1 or extra is not (channel == "access"):
            raise ValueError("並列認可の条件属性が不正")
        prefix = prefixes.pop() + "/"
        expected = {
            prefix + "a": ("person/review-a", []),
            prefix + "b": ("person/review-b", []),
            prefix + "joint": ("person/lead", [prefix + ("extra" if extra else "a"), prefix + "b"]),
        }
        if extra:
            expected[prefix + "extra"] = ("person/review-c", [prefix + "a"])
        if (
            {key: (value["assignee"], sorted(value["after"])) for key, value in plan.items()}
            != {key: (role, sorted(after)) for key, (role, after) in expected.items()}
            or (f["selected"].startswith(prefix)) is ("foreign" in case)
            or f["pending"] is (case == "access-closed")
            or ("review-a" in f["members"]) is (case == "access-prior-lost")
            or f["completed"] != [prefix + key for key in HISTORY[case]]
            or f["voters"] != [expected[key][0].removeprefix("person/") for key in f["completed"]]
            or any(not isinstance(subject, str) for subject in f["members"] + f["disabled"] + f["voters"])
        ):
            raise ValueError("並列認可の確定段階・資格属性が不正")

    if seen != set(CASES):
        raise ValueError("並列認可ケースが欠落")
    return rows


def extract_parallel96(path):
    properties = parse(path).findall(".//property[@name='parallel_observations96']")
    if len(properties) != 1:
        raise ValueError("並列認可の観測ケースが欠落または重複")
    return {"rows": validate(json.loads(properties[0].attrib["value"])), "attribute_sources": ATTRIBUTES}
