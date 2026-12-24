"""直接編集の公開と個人下書きの保存契約を別々に確認する。"""

import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from packages.backend.src.schemas import PersonalDraft, Revision
from packages.frontend.src.web_app.editor import sections
from packages.frontend.src.web_app.markdown_import import check_files, validate_sections
from packages.tools.build_frontend import editor_contract


def test_direct_editor_input_contract():
    """公開用の節・本文と共通添付の上限を保存前に照合し、節構造の未完成な個人下書きは保存できる。"""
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
        with pytest.raises(ValueError):
            validate_sections(data, limits)
        with pytest.raises(ValidationError):
            Revision(title="文書", sections=data, expected=1)
    unfinished = "節がまだない個人下書き"
    assert PersonalDraft(title="文書", text=unfinished, expected=1, generation=0).text == unfinished
    with pytest.raises(ValueError):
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
