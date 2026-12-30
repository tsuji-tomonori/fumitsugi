"""実機で作成した合成文書を、承認待ち・差し戻し・再申請・復元・失効まで追跡する。"""

import os
from base64 import b64encode
from unittest.mock import patch
from uuid import uuid4

from packages.backend.src.worker import process
from tests import office_desktop as native
from tests.office_fixtures import Client, files, modify
from tests.office_journeys import download, isolated
from tests.office_oracle import fingerprint


def denied(actor, action, status, **options):
    data = {"action": action, "generation": actor.generation, "retry_id": uuid4().hex, **options}
    response = actor.client.post(actor.path + "/office", json=data)
    assert response.status_code == status, (action, response.status_code)
    return response.status_code


def preflight(actor, source, fmt):
    request = dict(data=b64encode(source).decode(), name="検査." + fmt)
    report = actor.run("inspect", source=request)["report"]
    assert report["original"] and report["fingerprint"] == fingerprint(source)
    assert not report["locked"] and report["standard"] == "Transitional"
    assert report["format"] == fmt and report["bytes"] == len(source)
    wrong = request | {"name": "検査." + ("docx" if fmt == "xlsx" else "xlsx")}
    refused = actor.run("inspect", source=wrong)["report"]
    assert refused["format"] == fmt and not refused["original"]
    actor.run("import", 422, source=wrong, consent=True)
    torn = request | {"data": b64encode(source[:-45]).decode()}
    damaged = denied(actor, "inspect", 422, source=torn)
    altered = request | {"fingerprint": "0" * 64}
    changed = denied(actor, "import", 409, source=altered, consent=True)
    assert actor.run("open")["generation"] == 0
    initial = actor.load(source, fmt)
    assert download(actor, "original") == source
    assert initial["generation"] == 1
    with patch.dict(os.environ, FUMITSUGI_OFFICE_MODE="read"):
        suspended = denied(actor, "create", 503, format=fmt, consent=True)
        assert download(actor, "original") == source
    return dict(
        damaged=damaged,
        changed=changed,
        suspended=suspended,
        original=fingerprint(download(actor, "original")),
        detected=report["format"],
        application=report["application"],
        standard=report["standard"],
        operations=report["operations"],
        kinds=len(report["parts_by_type"]),
        generation=initial["generation"],
        bytes=report["bytes"],
        expanded=report["expanded"],
        mismatched=refused["mode"],
        readOnly=actor.generation,
    )


def stop_unsafe(actor, source):
    sheet = "xl/worksheets/sheet1.xml"
    extra = b'<extLst><ext uri="unknown"><new xmlns="urn:unobserved"/></ext></extLst>'

    def injected(tag):
        return modify(source, sheet, b"</worksheet>", tag + b"</worksheet>")

    warned = actor.run("inspect", source=actor.source(injected(extra), "xlsx"))["report"]
    assert warned["mode"] == "変更せず保持" and warned["unknown"]
    assert any(f["position"] == sheet and "拡張" in f["reason"] for f in warned["findings"])
    denied = actor.source(injected(b"<oleObject/>"), "xlsx")
    blocked = actor.run("inspect", source=denied)["report"]
    assert blocked["mode"] == "拒否" and not blocked["original"]
    for _ in range(2):
        actor.run("import", 422, source=denied, consent=True, retry_id="1" * 32)
    assert download(actor, "original") == source and actor.generation == 1
    return dict(position=sheet, extension=warned["mode"], object=blocked["mode"], afterRetry=actor.generation)


def collaborate(actor):
    actor.run("sync", sheet="明細", change={"kind": "cell", "target": "C4"})
    actor.actor("writer")
    position = actor.run("sync")["people"][0]["position"]
    assert position == "明細!C4"
    actor.cell("F2", 50, "明細")
    actor.actor("owner")
    undo = denied(actor, "undo", 409)
    actor.cell("F2", 60, "明細", generation=1, code=409)
    step = dict(generation=1, retry_id="f" * 32)
    merged = actor.cell("G2", 70, "明細", **step)
    retry = actor.cell("G2", 70, "明細", **step)
    assert merged["merged"] and retry["repeated"] and merged["generation"] == retry["generation"] == 3
    cells = actor.run("open", sheet="明細", area="F2:G2")["view"]["rows"][0]
    observed = [c["value"] for c in cells]
    assert observed == ["50", "70"]
    actor.actor("writer")
    actor.run("editable", 403)
    actor.run("original", 403)
    actor.actor("owner")
    return dict(position=position, undo=undo, merged=observed, afterRetry=actor.generation)


def read_public(actor, revision, value, excluded):
    actor.actor("reader")
    try:
        item = actor.client.get(actor.path).json()
        assert item["id"] == revision and value in item["sections"][-1]["text"]
        totals = []
        for term in (value, *excluded):
            hits = actor.post("/api/search", {"query": term})
            answer = actor.post("/api/answers", {"document": actor.doc["id"], "query": term})
            totals.append([len(hits), len(answer["citations"])])
            assert hits == answer["citations"]
            assert [row["revision"] for row in hits] == ([revision] if term == value else [])
            assert (term in answer["answer"]) == (term == value)
        restricted = {
            kind: denied(actor, kind, 403, revision=revision) for kind in ("original", "editable", "preview")
        }
        raw = download(actor, "distribution", revision=revision)
        parts = files(raw)
        assert not any("comment" in k.lower() or "pivot" in k.lower() or "docProps" in k for k in parts)
        assert all(term.encode() not in b"".join(parts.values()) for term in excluded)
        return raw, dict(
            value=value,
            version=fingerprint(revision.encode()),
            distribution=fingerprint(raw),
            hits=totals,
            denied=restricted,
        )
    finally:
        actor.actor("owner")


def revoke(actor, revision, term):
    roster = actor.roster | {"expected": actor.group["generation"], "members": []}
    assert actor.client.put("/api/groups/" + actor.group["id"], json=roster).status_code == 200
    actor.actor("writer")
    failures = {kind: denied(actor, kind, 403) for kind in ("sync", "open", "editable", "original")}
    actor.actor("owner")
    settings = actor.settings | {"expected": actor.doc["sequence"], "viewers": [actor.group["id"]]}
    assert actor.client.put(actor.path + "/settings", json=settings).status_code == 200
    actor.actor("reader")
    failures["view"] = actor.client.get(actor.path).status_code
    assert failures["view"] == 404
    failures["distribution"] = denied(actor, "distribution", 404, revision=revision)
    hits = actor.post("/api/search", {"query": term})
    answers = actor.post("/api/answers", {"document": actor.doc["id"], "query": term})
    assert hits == answers["citations"] == [] and term not in answers["answer"]
    return dict(denied=failures, search=len(hits), citations=len(answers["citations"]))


def publication(client, source, fmt):
    actor = Client(client, approval=True)
    measured = dict(inspection=preflight(actor, source, fmt))
    book = fmt == "xlsx"
    if book:
        measured["stop"] = stop_unsafe(actor, source)
        measured["together"] = collaborate(actor)
        first, second, hidden = "6500", "7000", "合成メモ"
        sheet, area = "提出用", "A1:B3"
    else:
        first, second, hidden = "3営業日", "5営業日", "期限の見直し"
        old = actor.change("reject", "*")["view"]["rows"]
        sheet, area = None, next(r["target"] for r in old if first in r["text"])
    actor.submit(actor.prepare(sheet, area))
    initial = actor.vote()["published"]
    process(initial)
    records = {}

    def read(stage, revision, value, excluded):
        raw, records[stage] = read_public(actor, revision, value, excluded)
        return raw

    prior = read("initial", initial, first, [second, hidden])
    if book:
        actor.cell("C4", 4, "明細")
    else:
        actor.load(source, "docx")
        actor.change("accept", "*")
    scope = actor.prepare(sheet, area)
    pending = actor.submit(scope)
    assert pending["published"] == initial and pending["draft"] != initial
    actor.run("distribution", 404, revision=pending["draft"])
    waiting = read("waiting", initial, first, [second, hidden])
    actor.vote(False)
    rejected = read("rejected", initial, first, [second, hidden])
    assert prior == waiting == rejected
    request = actor.submit(scope)["draft"]
    actor.actor("writer")
    if book:
        actor.cell("C4", 5, "明細")
    else:
        actor.change("append", 1, "承認後だけの追記")
    published = actor.vote()["published"]
    assert published == request
    process(published)
    latest = read("latest", published, second, [first, hidden, "7500" if book else "承認後だけの追記"])
    actor.run("distribution", 404, revision=initial)
    actor.run("restore", revision=initial, consent=True)
    actor.submit(actor.prepare(sheet, area))
    restored = actor.vote()["published"]
    assert len({initial, published, restored}) == 3
    process(restored)
    back = read("back", restored, first, [second, hidden])
    assert back == prior != latest and download(actor, "original", revision=restored) == source
    recovered = download(actor, "editable", revision=restored)
    measured.update(versions=records, revoked=revoke(actor, restored, first))
    return {
        key + "." + fmt: body
        for key, body in zip(
            ["first", "approved", "restored", "recovered"], [prior, latest, back, recovered], strict=True
        )
    }, measured


def private_scope(track):
    denied = dict(original=403, editable=403, preview=403)
    revoked = dict(sync=403, open=403, editable=403, original=403, view=404, distribution=404)
    return all(row["denied"] == denied for row in track["versions"].values()) and track["revoked"] == dict(
        denied=revoked, search=0, citations=0
    )


def public_scope(track, fmt, hashes):
    records = [track["versions"][k] for k in ("initial", "waiting", "rejected", "latest", "back")]
    a, b = ("6500", "7000") if fmt == "xlsx" else ("3営業日", "5営業日")
    first, new, old = [hashes[name + "." + fmt] for name in ("first", "approved", "restored")]
    versions = [r["version"] for r in records]
    groups = [[[1, 1], [0, 0], [0, 0]] for r in records]
    groups[3].append([0, 0])
    return (
        versions[0] == versions[1] == versions[2]
        and len(set(versions)) == 3
        and [r["value"] for r in records] == [a, a, a, b, a]
        and [r["hits"] for r in records] == groups
        and first == old != new
        and [r["distribution"] for r in records] == [first, first, first, new, old]
    )


def check_release(record):
    native_result = record["desktop"]
    books = native_result["books"]
    docs = native_result["docs"]
    hashes = record["files"]
    valid = record["sdk"]["validations"]
    for fmt, app in (("xlsx", "Excel"), ("docx", "Word")):
        track = record[fmt]
        inspect = track["inspection"]
        full = "source." + fmt
        original = hashes[full] == inspect["original"]
        normal = [row for row in native_result["normalOpen"] if row["name"].endswith("." + fmt)]
        ready = (
            len(normal) == 4
            and all(r["alerts"] and not r["readOnly"] for r in normal)
            and all(
                v == valid[full] if k in {full, "recovered." + fmt} else v["count"] == 0
                for k, v in valid.items()
                if k.endswith("." + fmt)
            )
        )
        public = public_scope(track, fmt, hashes)
        clean = (
            (
                books["first"] == books["restored"] == ["公開範囲", 6500, 3500, False, 1, 0, 0, 0, 0]
                and books["approved"] == ["公開範囲", 7000, 4000, False, 1, 0, 0, 0, 0]
            )
            if fmt == "xlsx"
            else (
                docs["first"] == docs["restored"] == [True, False, 0, 0, 0, 0, 0, 1]
                and docs["approved"] == [False, True, 0, 0, 0, 0, 0, 1]
            )
        )
        restored = (
            (
                books["recovered"] == ["提出用", 6500, 3500, True, 3, 1, 1, 0, 0]
                and native_result["detail"][:2] == [6500, 6500]
            )
            if fmt == "xlsx"
            else docs["recovered"] == [True, False, 1, 0, 1, 1, 1, 4]
        )
        for issue, ac, name, ok in [
            (
                455,
                1,
                "通常形式・部品分類と操作の識別",
                inspect["detected"] == fmt
                and inspect["application"] == app
                and inspect["standard"] == "Transitional"
                and inspect["operations"] == ["取込", "表示", "作成", "編集", "出力", "再取込"]
                and inspect["kinds"] > 1,
            ),
            (
                455,
                2,
                "実機原本の拡張子を入れ替えて拒否",
                inspect["mismatched"] == "拒否" and inspect["generation"] == 1,
            ),
            (
                456,
                1,
                "切断した原本の拒否と指紋の照合",
                original and inspect["damaged"] == 422 and inspect["changed"] == 409,
            ),
            (457, 1, "読者の取得権限と失効後の検索・引用", private_scope(track)),
            (457, 2, "公開範囲の再構成と復元後の編集用ファイル", ready and clean and restored),
            (457, 3, "申請待ち・差し戻し・再承認・復元時の版と検索・引用・配布", public and clean),
            (
                458,
                1,
                "事前検査の圧縮量・展開量",
                inspect["expanded"] > inspect["bytes"] > 0 and inspect["bytes"] == track["sourceBytes"],
            ),
            (
                458,
                3,
                "読取専用時の書込停止と原本の再取得",
                inspect["readOnly"] == 1 and inspect["suspended"] == 503 and original and restored,
            ),
            (460, 3, "申請後の共同編集と失効時の配信停止", private_scope(track) and public),
        ]:
            yield dict(issue=issue, ac=ac, name=name, success=ok, format=fmt)
    safety = record["xlsx"]["stop"]
    together = record["xlsx"]["together"]
    restored = native_result["detail"] == [6500, 6500, 50, 70, "合成メモ"]
    for issue, ac, name, ok in [
        (
            455,
            3,
            "未知拡張の位置と取消後の版",
            safety["position"] == "xl/worksheets/sheet1.xml"
            and safety["extension"] == "変更せず保持"
            and safety["afterRetry"] == 1,
        ),
        (456, 2, "埋込オブジェクトの印を含む合成コピーを拒否", safety["object"] == "拒否"),
        (456, 3, "再試行後の原本と復元後の再集計", safety["afterRetry"] == 1 and restored),
        (
            460,
            1,
            "作業位置と複数の編集者による別セルの同時更新",
            together["position"] == "明細!C4" and together["merged"] == ["50", "70"] and restored,
        ),
        (
            460,
            2,
            "他者の変更の保全と再送時の世代",
            together["undo"] == 409 and together["afterRetry"] == 3 and restored,
        ),
    ]:
        yield dict(issue=issue, ac=ac, name=name, success=ok, format="xlsx")


def release(folder):
    record = {"source": native.source(folder)}
    names = []
    for fmt in ("xlsx", "docx"):
        name = "source." + fmt
        data = (folder / name).read_bytes()
        with isolated() as client:
            branches, results = publication(client, data, fmt)
        results["sourceBytes"] = len(data)
        record[fmt] = results
        for key, raw in branches.items():
            (folder / key).write_bytes(raw)
            names.append(key)
    record["desktop"] = native.desktop(
        folder, "office_release.ps1", ["Test-ReleasedBooks", "Test-ReleasedDocs"], names, []
    )
    names.extend(["source.xlsx", "source.docx"])
    record["files"] = {name: fingerprint((folder / name).read_bytes()) for name in names}
    record["sdk"] = native.desktop(folder, "office_validate.ps1", [], names, [])
    record["checks"] = list(check_release(record))
    return record
