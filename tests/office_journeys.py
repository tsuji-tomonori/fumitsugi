"""合成した原本を実際のHTTP経路で承認し、Officeでの再編集後に同じ文書へ取り込む。"""

import os
from base64 import b64decode
from contextlib import contextmanager
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from docx import Document
from fastapi.testclient import TestClient
from openpyxl import load_workbook

from packages.backend.src.api import app
from packages.model.src.office_pdf import render
from packages.model.src.office_workspace import opened
from tests import office_oracle as oracle
from tests.office_fixtures import Client


@contextmanager
def isolated():
    with TemporaryDirectory() as temporary, patch.dict(os.environ):
        for name in ("DSQL_HOST", "BODY_BUCKET", "ENCODER", "QUEUE_URL", "FUMITSUGI_OFFICE_MODE"):
            os.environ.pop(name, None)
        os.environ.update(
            WIKI_DB=str(Path(temporary) / "db"),
            WIKI_OBJECTS=str(Path(temporary) / "objects"),
            ORIGIN_SECRET="synthetic-test-origin",
        )
        with patch.dict(app.dependency_overrides), TestClient(app) as session:
            yield session


def download(actor, kind, **options):
    file = actor.run(kind, **options)["file"]
    raw = b64decode(file["data"], validate=True)
    assert oracle.fingerprint(raw) == file["fingerprint"]
    return raw


def approve(actor, fmt):
    if fmt == "xlsx":
        result = actor.cell("C4", 4, "明細")
        assert result["view"]["rows"][3][4]["text"].replace(",", "") == "2000"
        scope = actor.prepare("提出用", "A1:B3")
    else:
        view = actor.run("open")["view"]
        assert view["pending"] == 2 and view["threads"] == 1
        key = view["comments"][0]["id"]
        actor.change("reply", key, "5営業日への変更を確認しました。")
        state = actor.change("accept", "*")["view"]
        assert state["pending"] == 0 and state["threads"] == 2 and state["comments"][1]["replyTo"] == key
        selected = next(row["target"] for row in state["rows"] if "5営業日" in row["text"])
        scope = actor.prepare(None, selected)
    pending = actor.submit(scope)["draft"]
    assert pending and actor.vote()["published"] == pending
    return pending


def prepare(actor, source, fmt):
    initial = actor.load(source, fmt)
    assert initial["generation"] == 1
    assert download(actor, "original") == source
    assert opened(source, fmt).pkg.save() == source
    clean = download(actor, "editable")
    changes = oracle.preserved(source, clean, fmt, edit=False)
    assert actor.generation == 1
    approved = approve(actor, fmt)
    assert download(actor, "original", revision=approved) == source
    raw = download(actor, "editable", revision=approved)
    actor.actor("reader")
    public = download(actor, "distribution", revision=approved)
    assert actor.run("editable", 403, revision=approved)["detail"]
    actor.actor("owner")
    assert not oracle.graph(oracle.read(public))[1]
    if fmt == "xlsx":
        assert list(load_workbook(BytesIO(public), data_only=True).active.values) == [
            ("合計", 7000),
            ("営業", 4000),
            ("開発", 3000),
        ]
        assert oracle.book(source, 3) == oracle.book(clean, 3) == oracle.book(raw, 4) == []
    else:
        assert "5営業日" in Document(BytesIO(public)).paragraphs[0].text
        assert oracle.policy(source) == oracle.policy(clean)
    return (
        clean,
        raw,
        {
            "unmodified": changes,
            "partial": oracle.preserved(source, raw, fmt, edit=True),
            "distribution": oracle.fingerprint(public),
        },
    )


def verify_word(raw, *, added):
    data = oracle.policy(raw)
    assert data["ページ/明示"] == 4 and data["節/用紙"] == [[595, 842], [595, 842], [842, 595]]
    assert data["画像/点数"] == 1 and data["履歴/残数"] == 0 and "土日" in data["脚注/1"]
    assert data["表/セル"][0][1] == ["旅費", "7000"]
    assert [v for k, v in data.items() if k.startswith("コメント/")] == [
        "期限の見直し",
        "5営業日への変更を確認しました。",
    ]
    model = opened(raw, "docx")
    plan = model.paper("-")["pages"]
    dimensions = oracle.printed(render(plan))
    assert dimensions == [[595, 842]] * 3 + [[842, 595]]
    assert model.page_count == len(plan)
    assert all(row["anchored"] for row in model.review.summary()["comments"])
    assert model.review.summary()["comments"][1]["replyTo"] is not None
    contents = {
        s.split("\t")[0]: int(s.split("\t")[1]) for i, s in model.lines.items() if i in model.fields and "\t" in s
    }
    targets = {"申請期限": 3, "別表": 4}
    if added:
        targets["補足"] = 4
    assert contents == targets
    for name, page in contents.items():
        assert any(
            text == name and model.pages[n - 1] == page and model.heading(model.paragraph(n)) == 1
            for n, text in model.lines.items()
        ), name
    return {
        "pages": dimensions,
        "toc": contents,
        "comments": 2,
        "replies": 1,
        "footnotes": 1,
        "images": 1,
        "tables": 1,
        "pending": 0,
    }


def returned(actor, raw, fmt):
    if fmt == "xlsx":
        assert not oracle.book(raw, 3)
        actor.load(raw)
        view = actor.run("open", sheet="提出用", area="B1:B3")["view"]
        assert [r[0]["value"] for r in view["rows"]] == ["6500", "3500", "3000"]
        assert [r[0]["text"].replace(",", "") for r in view["rows"]] == ["6500", "3500", "3000"]
        aggregate = actor.run("open", sheet="集計", area="B6:B15")["view"]["rows"]
        assert [aggregate[i][0]["text"].replace(",", "") for i in (0, 9)] == ["6500", "6500"]
        return {"summary": [6500, 3500, 3000], "pivot": [6500, 6500]}
    result = verify_word(raw, added=True)
    imported = actor.load(raw, "docx")["view"]
    assert imported["pages"] == 4 and any(row["text"] == "補足" for row in imported["rows"])
    return result


def verify_reverse(excel, word):
    assert not oracle.graph(oracle.read(excel))[1] and not oracle.graph(oracle.read(word))[1]
    native = load_workbook(BytesIO(excel))["旅費"]
    assert (native["D2"].value, native["D3"].value) == ("=B2*C2", "=B3*C3")
    assert len(Document(BytesIO(word)).comments) == 1
    sheet = opened(excel, "xlsx")
    assert sheet.projection("旅費", "D2:D3") == [[4000], [500]]
    article = opened(word, "docx")
    assert "5営業日" in article.lines[2] and article.heading(article.paragraph(1)) == 1
    assert len(article.review.comments) == 1 and len(article.review.changes) == 2
    with isolated() as client:
        actor = Client(client)
        actor.load(excel)
        assert actor.run("open", sheet="旅費", area="D3")["view"]["rows"][0][0]["text"] == "500"
        actor.load(word, "docx")
        after = actor.change("accept", "*")["view"]
        assert after["pending"] == 0 and "5営業日" in after["rows"][1]["text"]
    return {"values": [4000, 500], "importedChanges": 2, "accepted": 2, "comments": 1}
