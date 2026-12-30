"""合成公開の操作前後を、ガイド・版・監査・原本と照合する。"""

import hashlib
import json
import re
import sqlite3

from packages.frontend.src.web_app.runtime.guide import GUIDES

ROLES = ["editor"] * 4 + ["review", "reader"]
LABELS = {"editor": "執筆者", "review": "承認担当者", "reader": "閲覧者"}
GUIDE = [("title", 0), ("preview", 1), ("100-publish-confirm", 0), ("preview", 2), ("approval", 0), ("notices", 0)]
BRANCHES = ("approve", "return")


def script(branch):
    if branch not in BRANCHES:
        raise ValueError("許可されていない分岐です。")
    accept = branch == "approve"
    lessons = {key: text for pages in GUIDES.values() for _, key, text in pages}
    headings = [
        "文書名を入力",
        "公開内容を確認",
        "初版を公開",
        "改訂版を申請",
        "新版を承認" if accept else "理由を添えて差し戻す",
        "新版を読む" if accept else "旧版の公開を確認",
    ]
    scenes = []
    for (key, i), role, title in zip(GUIDE, ROLES, headings, strict=True):
        caption = lessons[key].split("。")[i] + "。"
        if not re.fullmatch(r"[ぁ-んァ-ヶ一-鿿々、。「」・ー]{5,56}", caption):
            raise ValueError("字幕の文字または長さが不正です。")
        scenes.append(dict(guide=key, person=LABELS[role], heading=title, caption=caption))
    return dict(accept=accept, scenes=scenes)


def require(ok):
    if not ok:
        raise ValueError("撮影した操作と申請版・原本の照合に失敗しました。")


def fingerprint(session, value):
    return hashlib.sha256(f"{session}:{value}".encode()).hexdigest()


def business(db, branch, session):
    def rows(kind):
        return [json.loads(p) for (p,) in db.execute("SELECT payload FROM entries WHERE kind=?", (kind,))]

    (doc,) = rows("doc")
    first, draft = sorted(rows("rev"), key=lambda r: r["number"])
    old, new = first["id"], draft["id"]
    approved = branch == "approve"
    final = new if approved else old
    require(
        len({doc["id"], old, new}) == 3 and all(re.fullmatch("[a-f0-9]{32}", k) for k in (doc["id"], old, new))
    )
    require(
        [doc["owner"], doc["sequence"], doc["latest"], doc["published"], doc["draft"]]
        == ["writer", 5, new, final, None]
    )
    require(all(r["author"] == "writer" and r["document"] == doc["id"] for r in (first, draft)))
    require(
        [first["number"], first["status"], draft["number"], draft["comparison_base"]] == [2, "公開済み", 4, old]
    )
    require(draft["status"] == ("公開済み" if approved else "差戻し"))
    require(
        draft["votes"] == (["reviewer"] if approved else [])
        and draft.get("rejected_by") == (None if approved else "reviewer")
    )
    expected = [
        ("保存", "writer", old),
        ("公開", "writer", old),
        ("保存", "writer", new),
        ("承認" if approved else "差戻し", "reviewer", new),
        ("閲覧", "reader", final),
    ]
    if approved:
        expected.append(("公開", "reviewer", new))
    events = rows("audit")
    require(all(e["document"] == doc["id"] for e in events))
    require(
        sorted((e["kind"], e["actor"], e["revision"]) for e in events if e["kind"] != "作業版閲覧")
        == sorted(expected)
    )
    require(any(e["kind"] == "作業版閲覧" and e["actor"] == "reviewer" and e["revision"] == new for e in events))
    return [fingerprint(session, k) for k in (doc["id"], old, new)]


def versions(branch, session, doc, old, new):
    approved = branch == "approve"
    final = new if approved else old
    result = [(None, None, None)] * 2 + [
        (old, None, 2),
        (old, new, 4),
        (final, None, 5),
        (final, None, 4 if approved else 2),
    ]
    return [
        dict(
            role=role,
            kind="click" if i else "fill",
            step=i,
            session=session,
            document=doc,
            published=public,
            request=request,
            sequence=version,
            checked=True,
        )
        for i, (role, (public, request, version)) in enumerate(zip(ROLES, result, strict=True))
    ]


def frame(row, index, last, root=None):
    name = f"{index:02}.png"
    require(set(row) == {"time", "target", "scroll", "scale", "viewport", "file", "digest"})
    require(
        row["file"] == name and row["viewport"] == [1280, 760] and type(row["scale"]) is int and row["scale"] == 1
    )
    require(type(row["time"]) is int and row["time"] > last)
    require(len(row["scroll"]) == 2 and all(type(n) is int and 0 <= n < 100000 for n in row["scroll"]))
    if row["target"] is None:
        require(index % 2 == 1 and index >= 5)
    else:
        x, y, w, h = row["target"]
        require(
            all(type(n) is int for n in row["target"])
            and x >= 0
            and y >= 0
            and w > 0
            and h > 0
            and x + w <= 1280
            and y + h <= 760
        )
    require(re.fullmatch("[a-f0-9]{64}", row["digest"]))
    if root is not None:
        image = root / name
        require(not image.is_symlink() and image.is_file())
        data = image.read_bytes()
        require(data[:24] == bytes.fromhex("89504e470d0a1a0a0000000d4948445200000500000003c0"))
        require(hashlib.sha256(data).hexdigest() == row["digest"])
    return row["time"]


def validate(record, branch, source, root=None):
    require(
        set(record)
        == {
            "branch",
            "source",
            "session",
            "identity",
            "scenes",
            "steps",
            "started",
            "finished",
            "checks",
            "utc_us",
        }
    )
    require(
        record["branch"] == branch and record["source"] == source and record["scenes"] == script(branch)["scenes"]
    )
    require(record["checks"] == CHECKS and len(record["steps"]) == 6)
    session = record["session"]
    require(re.fullmatch("[a-f0-9]{32}", session))
    keys = record["identity"]
    require(len(set(keys)) == len(keys) == 3 and all(re.fullmatch("[a-f0-9]{64}", k) for k in keys))
    require(type(record["utc_us"]) is int and 10**15 <= record["utc_us"] < 10**16)
    last = record["started"]
    require(
        type(last) is int
        and last > 0
        and type(record["finished"]) is int
        and record["finished"] - last < 420_000_000
    )
    seen = set()
    for row, expected in zip(record["steps"], versions(branch, session, *keys), strict=True):
        i = expected["step"]
        require(row == expected | dict(source=source, before=row["before"], after=row["after"], time=row["time"]))
        require(row["checked"] is True and type(row["step"]) is int)
        last = frame(row["before"], i * 2, last, root)
        require(type(row["time"]) is int and last < row["time"])
        last = frame(row["after"], i * 2 + 1, row["time"], root)
        seen.update([row["before"]["digest"], row["after"]["digest"]])
    require(record["finished"] > last and len(seen) == 12)
    return record


CHECKS = [
    "external",
    "production",
    "session",
    "role",
    "unknown",
    "secret",
    "qr",
    "mfa",
    "link",
    "value",
    "office-input",
    "office-pending",
    "offline",
]


def capture(root, branch, source, session, start, finish, wall):
    plan = script(branch)
    require(json.loads((root / "plan.json").read_text()) == plan | dict(session=session, source=source))
    require({p.name for p in root.rglob("*.png")} == {f"{i:02}.png" for i in range(12)})
    with sqlite3.connect((root / "local.sqlite").as_uri() + "?mode=ro", uri=True) as db:
        keys = business(db, branch, session)
    return validate(
        dict(
            branch=branch,
            session=session,
            source=source,
            identity=keys,
            scenes=plan["scenes"],
            started=start,
            finished=finish,
            utc_us=wall,
            steps=json.loads((root / "steps.json").read_text()),
            checks=json.loads((root / "checks.json").read_text()),
        ),
        branch,
        source,
        root,
    )
