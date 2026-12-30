"""本文・添付・編集用ファイルの容量、実測条件、保存応答がない場合の復旧を検査する。"""

import json
import os
from base64 import b64decode, b64encode
from pathlib import Path
from types import SimpleNamespace

from packages.backend.src import office_versions as versions
from packages.backend.src.errors import Problem
from packages.backend.src.schemas import Revision
from packages.backend.src.spreadsheet import Table, Workbook
from packages.database.src.objects import Objects
from packages.database.src.store import Store
from packages.model.src import office_opc
from packages.model.src import office_package as opc
from packages.model.src.office_create import document, workbook
from packages.model.src.office_workspace import excerpts, opened
from packages.model.src.spreadsheet_import import normalized_book_bytes
from packages.model.src.spreadsheet_limits import capacity
from packages.tools.build_frontend import editor_contract
from tests import office_boundary, office_capacity
from tests.office_fixtures import Client, ledger, pages
from tests.test_native_capacity import performance_book

EVIDENCE = Path(__file__).parent / "office_evidence"


def boundary_revision(n, case):
    data = {"title": "費用", "expected": 1, "sections": [{"heading": "経費", "text": "申請"}]}
    if case == "section":
        data["sections"][0]["text"] = "文" * n
    elif case == "sections":
        data["sections"] *= n
    elif case == "bytes":
        data["sections"] = [{"heading": "項目", "text": "字" * 8000}] * 2 + [
            {"heading": "区分", "text": "x" * (n - 48000)}
        ]
    elif case == "total":
        data["attachments"] = [
            {"name": f"資料{i}", "data": b64encode(b"w" * length).decode()}
            for i, length in enumerate((500000, n - 500000))
        ]
    elif case == "count":
        data["attachments"] = [{"name": f"資料{i}", "data": "YQ=="} for i in range(n)]
    elif case == "each":
        data["attachments"] = [{"name": "資料", "data": b64encode(b"x" * n).decode()}]
    return Revision.model_validate(data)


def native_bounds(expected_error):
    large = performance_book()
    cells = large["tables"][0]["sheets"][0]["cells"]
    cells.extend(
        {"row": f"r{n + 1}", "column": "c20", "input": {"kind": "text", "value": "x" * (8000 if n < 11 else 1)}}
        for n in range(12)
    )
    first = normalized_book_bytes(large) - 1
    for n in (499999, 500000):
        cells[-1]["input"]["value"] = "y" * (n - first)
        assert len(Workbook.model_validate(large).model_dump_json().encode()) == n
    cells[-1]["input"]["value"] += "y"
    assert normalized_book_bytes(large) == 500001
    with expected_error(ValueError, match="500 KB"):
        Workbook.model_validate(large)
    table = large["tables"][0]
    sheet = table["sheets"][0]
    table["sheets"] = [
        sheet | {"name": "計算" + str(n), "id": f"s{n}", "cells": [], "pivot_views": []} for n in range(11)
    ]
    for n in (9, 10):
        assert len(Table.model_validate(table | {"sheets": table["sheets"][:n]}).sheets) == n
    with expected_error(ValueError):
        Table.model_validate(table)


def test_office_458_1_budgets(client, expected_error, monkeypatch):
    """Officeの取込・展開・保存、本文内の表、公開本文と添付の異なる上限を画面とAPIで確認し、上限ちょうどまで保存できる。"""
    config = editor_contract()
    limits = Client(client).run("open")["limits"]
    assert limits == config["OFFICE_LIMITS"] == opc.budgets()
    sheet = limits["spreadsheet"]
    assert sheet == capacity()
    assert [
        sheet[k]
        for k in ("rows", "columns", "cells", "sheets", "workbook_bytes", "import_file", "import_expanded")
    ] == [1000, 100, 5000, 10, 500000, 5000000, 12000000]
    previous = config["IMPORT_LIMITS"]
    assert limits["markdown"] == {
        "section_chars": previous["section"],
        "sections": previous["sections"],
        "bytes": previous["text_bytes"],
    }
    assert limits["attachments"] == {
        "count": previous["attachments"],
        "encoded_each": previous["attachment_base64"],
        "total": previous["attachment_bytes"],
    }
    for label, size in (
        ("section", 8000),
        ("sections", 50),
        ("bytes", 50000),
        ("total", 1000000),
        ("count", 5),
        ("each", 525000),
    ):
        for n in (size - 1, size):
            assert boundary_revision(n, label).title == "費用"
        with expected_error(ValueError):
            boundary_revision(size + 1, label)
    native_bounds(expected_error)
    assert excerpts(["x" * 8000], "営業") == [{"heading": "営業", "text": "x" * 8000}]
    with expected_error(ValueError, match="8,000文字"):
        excerpts(["x" * 8001], "営業")
    observed = json.loads((EVIDENCE / "boundary.json").read_text())["tests"]
    assert set(observed) == set(limits["office"]) - {"seconds"}
    for key, values in observed.items():
        size = limits["office"][key]
        assert [sample["count"] for sample in values] == [size - 1, size, size + 1]
        assert [sample["result"] for sample in values[:2]] == ["許可", "許可"]
        assert values[-1]["result"] != "許可" and "処理時間" not in values[-1]["result"]
    for limit in ("sheets", "cells", "formulas", "paragraphs", "nodes"):
        with monkeypatch.context() as env:
            env.setitem(opc.LIMITS, limit, 4)
            for n in (3, 4):
                office_boundary.check(limit, n)
            with expected_error(ValueError, match="要素数|段落数|シート数|セル数|数式数"):
                office_boundary.check(limit, 5)
    with monkeypatch.context() as env:
        env.setattr(office_opc, "time", SimpleNamespace(monotonic=lambda: 100))
        assert office_opc.guard(89) is office_opc.guard(88) is None
        with expected_error(ValueError, match="処理時間"):
            office_opc.guard(87)


def test_office_458_2_performance(tmp_path, expected_error):
    """密な台帳・疎な台帳・長文の先頭を編集し、表示範囲の移動、再集計と全ページの再組版を、初回表示・保存・再読込と分けて比較できる。"""
    data = json.loads((EVIDENCE / "capacity.json").read_text())
    assert office_capacity.measured(data) == data["summary"] and data["prices"] == office_capacity.PRICES
    engine, browser = data["engine"], data["client"]
    assert browser["warmup"] == engine["warmup"] == 2 and browser["language"] == "ja-JP"
    for name, cells in (("dense.xlsx", 200004), ("sparse.xlsx", 20004), ("pages.docx", 0)):
        model, client = engine[name], browser[name]
        assert data["summary"][name]["status"] == "達成"
        assert client["input_target_met"] and model["calculation_target_met"]
        assert 0 < model["peak_kib_process"] < 1024 * 1024
        assert model["stored_bytes"] <= opc.LIMITS["bytes"] and model["expanded"] <= opc.LIMITS["expanded"]
        assert 0 < min(client["open_ms"], client["save_ms"], client["reload_ms"])
        if cells:
            assert (
                model["cells"] == cells
                and model["sheets"] == 3
                and model["formulas"] == 10002
                and model["charts"] == 1
            )
            assert model["total"] == sum(range(2, 10002)) + 32 and (client["shown"], client["lastShown"]) == (
                160,
                40,
            )
        else:
            assert (model["composed_pages"], model["pages"], model["tables"], model["images"]) == (
                100,
                100,
                10,
                20,
            )
            assert (client["shown"], client["lastShown"]) == (60, 10)
    for name, raw in (
        ("dense.xlsx", ledger(30)),
        ("sparse.xlsx", ledger(30, sparse=True)),
        ("pages.docx", pages(5)),
    ):
        path = tmp_path / name
        path.write_bytes(raw)
        measured = office_capacity.measure(path, 1)
        assert len(measured["samples"]) == 1 and not measured["calculation_target_met"]
    browser["dense.xlsx"]["samples"] = [120] * 30
    browser["dense.xlsx"]["p95_ms"] = 120
    assert office_capacity.measured(data)["dense.xlsx"]["status"] == "未達"
    engine["pages.docx"]["failed"] = "中断"
    assert office_capacity.measured(data)["pages.docx"] == {"status": "失敗"}
    browser["sparse.xlsx"]["samples"].pop()
    with expected_error(ValueError, match="計測"):
        office_capacity.measured(data)


def s3_retry(expected_error):
    from botocore.exceptions import ClientError, ReadTimeoutError

    storage = SimpleNamespace(bucket="synthetic")
    wiki = SimpleNamespace(objects=storage)
    raw = b"synthetic"

    def stale(*_args):
        raise ClientError({"Error": {"Code": "PreconditionFailed"}}, "PutObject")

    storage.save = stale
    storage.read = lambda _: {"document": "one", "data": versions.encoded(raw)}
    assert versions.store(wiki, "one", raw) == opc.digest(raw)
    with expected_error(Problem, match="復元"):
        versions.store(wiki, "two", raw)

    def timeout(*_args):
        raise ReadTimeoutError(endpoint_url="https://example.invalid")

    storage.save = storage.read = timeout
    with expected_error(Problem, match="再試行"):
        versions.store(wiki, "one", raw)
    with expected_error(Problem, match="復元"):
        versions.read_bytes(wiki, "one", opc.digest(raw))
    assert not versions.available({"sections": []}, {"office_stamp": "lost"})


def test_office_458_3_recovery(client, monkeypatch, expected_error):
    """容量不足・時間切れ・保存中断・競合に遭っても原本と直前の下書きを失わず、読取専用への切替と再試行を挟んで同じ変更を一度だけ確定できる。"""
    s3_retry(expected_error)
    actor = Client(client, approval=True)
    actor.submit(None)
    old = actor.vote()["published"]
    assert "office" not in client.get(actor.path).json()
    assert "配布用" in actor.run("distribution", 404, revision=old)["detail"]
    assert "Office版" in actor.run("restore", 404, consent=True, revision=old)["detail"]
    source = workbook({"旅費": [[1]]})
    actor.load(source)
    actor.cell("A1", 2, "旅費")
    start = actor.generation
    path = Path(os.environ["WIKI_OBJECTS"])
    before = set(path.glob("office-*"))
    assert len(before) == 2
    change = {"generation": start, "retry_id": "6" * 32}
    with monkeypatch.context() as env:
        env.setitem(opc.LIMITS, "cells", 1)
        assert "セル数" in actor.cell("B1", 3, "旅費", code=422, **change)["detail"]
    with monkeypatch.context() as env:
        env.setitem(opc.LIMITS, "seconds", 0)
        assert "処理時間" in actor.cell("B1", 3, "旅費", code=422, **change)["detail"]
    assert set(path.glob("office-*")) == before
    save = Objects.save

    def interrupted(self, key, payload):
        save(self, key, payload)
        raise TimeoutError("応答欠落")

    with monkeypatch.context() as env:
        env.setattr(Objects, "save", interrupted)
        assert "再試行" in actor.cell("B1", 3, "旅費", code=503, **change)["detail"]
    staged = set(path.glob("office-*"))
    assert len(staged - before) == 1
    put = Store.put

    def disconnected(self, kind, row):
        value = put(self, kind, row)
        if kind == "office-operation":
            raise Problem(503, "保存中断")
        return value

    with monkeypatch.context() as env:
        env.setattr(Store, "put", disconnected)
        assert "保存中断" in actor.cell("B1", 3, "旅費", code=503, **change)["detail"]
    untouched = actor.run("open")
    assert untouched["generation"] == start and [x["text"] for x in untouched["view"]["rows"][0][:2]] == ["2", ""]
    assert b64decode(actor.run("original")["file"]["data"]) == source
    saved = actor.cell("B1", 3, "旅費", **change)
    assert saved["generation"] == start + 1 and actor.cell("B1", 3, "旅費", **change)["repeated"]
    assert set(path.glob("office-*")) == staged
    assert "比較" in actor.cell("B1", 4, "旅費", generation=start, code=409)["detail"]
    actor.submit(actor.prepare("旅費", "A1:B1"))
    published = actor.vote()["published"]
    binding = actor.prepare("旅費", "A1:B1")
    with monkeypatch.context() as env:
        env.setenv("FUMITSUGI_OFFICE_MODE", "read")
        assert "読取専用" in actor.cell("B1", 4, "旅費", code=503)["detail"]
        assert "読取専用" in actor.submit(binding, 503)["detail"]
        assert actor.cell("B1", 3, "旅費", **change)["repeated"]
        assert client.get(actor.path).json()["sections"][-1]["text"] == "2\t3"
        raw = b64decode(actor.run("distribution", revision=published)["file"]["data"])
        assert opened(raw, "xlsx").projection("公開範囲", "A1:B1") == [[2, 3]]
        assert b64decode(actor.run("original")["file"]["data"]) == source
        assert actor.run("open")["generation"] == start + 1
    actor.cell("B1", 4, "旅費")
    actor.submit(actor.prepare("旅費", "A1:B1"))
    with monkeypatch.context() as env:
        env.setenv("FUMITSUGI_OFFICE_MODE", "read")
        assert "読取専用" in actor.vote(code=503)["detail"]
        assert client.get(actor.path).json()["id"] == published
    assert actor.vote()["published"] != published
    assert actor.run("restore", revision=published, consent=True)["view"]["rows"][0][1]["text"] == "3"
    actor.load(document([(0, "先頭"), (0, "末尾")]), "docx")
    assert actor.run("open")["view"]["pages"] == 1
