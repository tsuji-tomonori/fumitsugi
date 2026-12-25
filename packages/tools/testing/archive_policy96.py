"""固定公開履歴の許可を独立した業務上の期待集合と結ぶ。"""

import json
from xml.etree.ElementTree import parse

from packages.tools.testing.lifecycle_policy96 import ACTORS, ATTRIBUTE_SOURCES, EDITORS

ROUTE = "GET /api/documents/{key}/versions/{revision}"
CONDITION = "QA-152"
SCENARIOS = {
    "current": EDITORS,
    "old": EDITORS,
    "unpublished": set(),
    "foreign": set(),
    "missing": set(),
    "membership_lost": EDITORS - {"writer"},
    "audience_lost": EDITORS - {"owner"},
    "malformed": set(),
}
ARCHIVE_SOURCES = {
    "valid": "指定された版IDの32桁小文字16進書式",
    "published": "対象doc.idと指定rev.idに一致する公開監査の確定行",
    "owned": "指定revの確定行のdocumentが対象doc.idと一致",
    "current": "doc.publishedの確定行と指定rev.idの比較",
}


def expected_cases():
    return {(actor, scenario): actor in allowed for scenario, allowed in SCENARIOS.items() for actor in ACTORS}


def expected_status(actor, scenario):
    if actor == "disabled":
        return 403
    if scenario == "malformed":
        return 422
    if expected_cases()[actor, scenario]:
        return 200
    if actor in EDITORS and scenario in {"unpublished", "foreign", "missing"}:
        return 404
    return 403


def validate(rows):
    required = expected_cases()
    seen = set()
    for row in rows:
        key = row["actor"], row["scenario"]
        if key in seen or key not in required:
            raise ValueError("固定公開履歴の観測ケースが不明または重複しています。")
        seen.add(key)
        if (
            row["route"] != ROUTE
            or row["condition"] != CONDITION
            or row["operation"] != "archive"
            or row["expected"] is not required[key]
            or row["allowed"] is not required[key]
            or row["status"] != expected_status(*key)
        ):
            raise ValueError("固定公開履歴の独立期待値と実HTTPが不一致です。")
        facts = row["facts"]
        archive = facts.get("archive", {})
        if (
            set(facts) != set(ATTRIBUTE_SOURCES) | {"archive"}
            or set(archive) != set(ARCHIVE_SOURCES)
            or any(type(value) is not bool for value in archive.values())
            or archive["valid"] is not (key[1] != "malformed")
            or archive["published"] is not (key[1] not in {"unpublished", "malformed"})
            or archive["owned"] is not (key[1] not in {"foreign", "missing", "malformed"})
            or archive["current"] is not (key[1] == "current")
            or type(facts.get("disabled")) is not bool
            or facts["disabled"] is not (key[0] == "disabled")
            or len(facts.get("scopeGroups", [])) != 3
            or not set(facts["scopeGroups"]) <= facts.get("groups", {}).keys()
        ):
            raise ValueError("固定公開履歴の確定した版・公開監査・所属属性が不一致です。")
        if (
            row["objects"]
            or row["external_calls"] != 0
            or row["changed"] != (["audit", "audit-trace"] if required[key] else [])
        ):
            raise ValueError("固定公開履歴の監査以外の確定行または原本が変化しています。")
    if seen != set(required):
        raise ValueError("固定公開履歴の観測ケースが欠落しています。")
    return rows


def extract_archive96(path):
    props = parse(path).findall(".//property[@name='archive_observations96']")
    if len(props) != 1:
        raise ValueError("固定公開履歴の観測が欠落または重複しています。")
    rows = validate(json.loads(props[0].attrib["value"]))
    return {"rows": rows, "route": ROUTE, "attribute_sources": ATTRIBUTE_SOURCES | {"archive": ARCHIVE_SOURCES}}
