"""直接編集の公開と個人下書きの保存契約を別々に確認する。"""

import json
from pathlib import Path

from pydantic import ValidationError

from packages.backend.src.schemas import PersonalDraft, Revision
from packages.frontend.src.web_app.actions.markdown_import import check_files, validate_sections
from packages.frontend.src.web_app.editor import sections
from packages.tools.build_frontend import editor_contract


def test_direct_editor_input_contract(expected_error):
    """公開用の節・本文と共通添付の上限を保存前に照合し、節構造の未完成な個人下書きは保存できる。"""
    assert check_draft_response_matcher(expected_error) == [
        ("ServiceUnavailable", True),
        ("ServiceUnavailable", True),
        ("ServiceUnavailable", True),
        ("ValueError", False),
    ]
    limits = editor_contract()["IMPORT_LIMITS"]
    revision = Revision.model_json_schema()
    personal = PersonalDraft.model_json_schema()
    section = revision["$defs"]["Section"]["properties"]
    assert limits["sections"] == revision["properties"]["sections"]["maxItems"] == 50
    assert limits["heading"] == section["heading"]["maxLength"] == 200
    assert limits["section"] == section["text"]["maxLength"] == 8000
    assert limits["text_bytes"] == revision["x-text-max-bytes"] == 50_000
    boundary = [
        {"heading": "一", "text": "字" * 8000},
        {"heading": "二", "text": "字" * 8000},
        {"heading": "三", "text": "a" * 2000},
    ]
    validate_sections(boundary, limits)
    assert Revision(title="文書", sections=boundary, expected=1).sections[0].text == boundary[0]["text"]
    for data in (
        [{"heading": "節", "text": "本文"}] * 51,
        [{"heading": "見" * 201, "text": "本文"}],
        [{"heading": "節", "text": "字" * 8001}],
        [*boundary[:2], {"heading": "三", "text": "a" * 2001}],
    ):
        with expected_error(ValueError):
            validate_sections(data, limits)
        with expected_error(ValidationError):
            Revision(title="文書", sections=data, expected=1)
    unfinished = "節がまだない個人下書き"
    assert PersonalDraft(title="文書", text=unfinished, expected=1, generation=0).text == unfinished
    with expected_error(ValueError):
        sections(unfinished)
    files = [("補足.md", 525000), ("補足.txt", 475000)]
    assert check_files(files, limits, intake=False) == []
    assert check_files([("補足.md", 1)] * 6, limits, intake=False)
    assert check_files([("補足.md", 525001)], limits, intake=False)
    assert check_files([("a.txt", 500001), ("b.txt", 500000)], limits, intake=False)
    assert check_files([("a.txt", 1), ("A.txt", 1)], limits, intake=False)
    assert check_files([("不" * 101, 1)], limits, intake=False)
    assert personal["$defs"]["Attachment"]["properties"]["data"]["maxLength"] == limits["attachment_base64"]
    assert limits["attachments"] == next(
        option["maxItems"]
        for option in personal["properties"]["attachments"]["anyOf"]
        if option["type"] == "array"
    )
    flow = Path("tests/e2e/flows/editor_limits115.cjs").read_text()
    for marker in (
        "editor-title-before-request",
        "editor-section-before-request",
        "editor-file-before-publication",
        "editor-file-before-draft",
        "editor-cover-before-request",
        "editor-unfinished-draft-once",
        "editor-publication-corrected-once",
    ):
        assert f"[{marker}]" in flow
    assert (
        'await require("./flows/editor_limits115.cjs")(browser, portal, captureOn);'
        in Path("tests/e2e/portal.cjs").read_text()
    )
    screens = json.loads(Path("tests/e2e/screens.json").read_text())
    for key in ("section", "file", "cover"):
        assert screens[f"115-editor-{key}-invalid"].startswith("UI-087：")


def check_draft_response_matcher(expected_error):
    """実際の保存呼出しが誤った200を確定に扱わず、同一再送を維持する純試験。"""
    import ast
    import asyncio

    from packages.backend.src import spreadsheet
    from packages.frontend.src.web_app.editor import (
        NATIVE_EMPTY_DEFAULTS,
        NATIVE_FALSE_DEFAULTS,
        NATIVE_NULL_DEFAULTS,
        draft_response_matches,
        submitted_content_matches,
    )

    # Pydantic側で明示された省略既定値だけを認め、将来追加された省略属性を黙って認めない。
    optional = {type(None): set(), bool: set(), list: set()}
    for cls in vars(spreadsheet).values():
        if not isinstance(cls, type) or not issubclass(cls, spreadsheet.Data):
            continue
        for key, field in cls.model_fields.items():
            if field.exclude_if:
                value = field.get_default(call_default_factory=True)
                if field.exclude_if(value):
                    optional[type(value)].add(key)
    assert optional == {type(None): NATIVE_NULL_DEFAULTS, bool: NATIVE_FALSE_DEFAULTS, list: NATIVE_EMPTY_DEFAULTS}
    assert not submitted_content_matches({"value": None}, {})
    assert not submitted_content_matches({"hidden": True}, {})
    assert not submitted_content_matches({"chart_views": [{}]}, {})
    assert not submitted_content_matches({"a": 1}, [])
    assert not submitted_content_matches([1], {})
    assert not submitted_content_matches([1], [True])
    assert not submitted_content_matches([1], [1, 2])
    assert submitted_content_matches({"hidden": False, "font": None, "removed_sheets": []}, {})
    assert submitted_content_matches({"value": 1}, {"value": 1.0})

    body = {
        "title": "合成",
        "text": "本文",
        "reason": None,
        "expected": 3,
        "generation": 0,
        "attachments": [{"name": "a.txt", "data": "eA=="}],
        "metadata": ["tag"],
        "cover_attachment": None,
        "retry_id": "a" * 32,
    }
    saved = {k: v for k, v in body.items() if k != "retry_id"} | {"generation": 1}
    assert draft_response_matches(body, saved)
    for wrong in (
        None,
        saved | {"generation": True},
        saved | {"generation": 0},
        saved | {"expected": True},
        saved | {"expected": 4},
        saved | {"title": "別"},
        saved | {"text": "別"},
        saved | {"reason": "別"},
        saved | {"attachments": None},
        saved | {"attachments": [{"name": "a.txt", "data": "eQ=="}]},
        saved | {"metadata": []},
        saved | {"cover_attachment": "a.txt"},
        saved | {"spreadsheet": {}},
    ):
        assert not draft_response_matches(body, wrong)
    native = {"document": "synthetic", "tables": [{"name": "表"}]}
    native_body = body | {"spreadsheet": native}
    assert draft_response_matches(native_body, saved | {"spreadsheet": native | {"chart_views": []}})
    assert not draft_response_matches(native_body, saved)
    assert not draft_response_matches(native_body, saved | {"spreadsheet": native | {"tables": [{"name": "別"}]}})

    # 新しい表の削除履歴は空配列だけを正規化で省略できる。実入力モデルの保存形式を照合する。
    document = "a" * 32
    removed = document + "/removed"
    workbook = {
        "format_version": 1,
        "document": document,
        "tables": [],
        "placements": [],
        "removed_tables": [],
    }
    empty_body = body | {"spreadsheet": workbook}
    empty_saved = PersonalDraft.model_validate(empty_body).model_dump(mode="json") | {"generation": 1}
    assert "removed_tables" not in empty_saved["spreadsheet"]
    assert draft_response_matches(empty_body, empty_saved)
    deleted_body = body | {"spreadsheet": workbook | {"removed_tables": [removed]}}
    deleted_saved = PersonalDraft.model_validate(deleted_body).model_dump(mode="json") | {"generation": 1}
    assert deleted_saved["spreadsheet"]["removed_tables"] == [removed]
    assert draft_response_matches(deleted_body, deleted_saved)
    assert not draft_response_matches(deleted_body, empty_saved)
    for wrong_history in ([], [document + "/different"], [removed, removed], None, False, ""):
        assert not draft_response_matches(
            deleted_body,
            deleted_saved | {"spreadsheet": deleted_saved["spreadsheet"] | {"removed_tables": wrong_history}},
        )
    for unexpected in (None, False, "", {}, [removed]):
        assert not submitted_content_matches({"removed_tables": unexpected}, {})

    class ServiceUnavailable(Exception):
        pass

    class Request:
        reply = saved

        async def __call__(self, path, method, outgoing):
            assert (path, method, outgoing) == ("documents/synthetic/personal-draft", "PUT", body)
            if isinstance(self.reply, Exception):
                raise self.reply
            return self.reply

    request = Request()
    # JSから独立して、実workspace関数そのものを同じソースから取り出し実行する。
    source = Path("packages/frontend/src/web_app/pages/workspace.py").read_text()
    [handler] = [
        node
        for node in ast.parse(source).body
        if isinstance(node, ast.AsyncFunctionDef) and node.name == "personal_request"
    ]
    state = {"personal_retry": {"document": "synthetic", "body": body}}
    scope = {
        "request": request,
        "state": state,
        "ServiceUnavailable": ServiceUnavailable,
        "draft_response_matches": draft_response_matches,
    }
    exec(compile(ast.Module(body=[handler], type_ignores=[]), "workspace.personal_request", "exec"), scope)
    rejections = []
    for wrong in (saved | {"metadata": []}, saved | {"attachments": []}, ServiceUnavailable("応答消失")):
        request.reply = wrong
        with expected_error(ServiceUnavailable) as failure:
            asyncio.run(scope["personal_request"]("synthetic", body))
        assert state["personal_retry"] == {"document": "synthetic", "body": body}
        rejections.append((failure.typename, "personal_retry" in state))
    request.reply = saved
    assert asyncio.run(scope["personal_request"]("synthetic", body)) == saved
    request.reply = ValueError("明示的拒否")
    with expected_error(ValueError) as failure:
        asyncio.run(scope["personal_request"]("synthetic", body))
    assert "personal_retry" not in state
    rejections.append((failure.typename, "personal_retry" in state))
    return rejections
