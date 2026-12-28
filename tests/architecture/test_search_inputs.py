"""一覧検索とヘッダー検索の送信契約を確認する。"""

import ast
import json
from pathlib import Path

from pydantic import ValidationError

from packages.backend.src.schemas import Query
from packages.tools.build_frontend import editor_contract

FRONT = Path("packages/frontend/src/web_app")


def test_search_input_contract(expected_error):
    """2つの検索欄は空欄のまま使え、200文字を超えた入力は保持して通信せず、取得失敗の後も一覧位置を保って再試行できる。"""
    schema = Query.model_json_schema()
    fields = editor_contract()["FORM_FIELDS"]
    for key in ("search", "screen-search"):
        entry = fields[key]
        assert entry["model"] == Query.__name__
        assert entry["attribute"] == "query"
        assert entry["maximum"] == schema["properties"]["query"]["maxLength"] == 200
        assert entry["required"] is False
        assert entry["request_required"] is Query.model_fields["query"].is_required() is True
        assert entry["send_when"] == "nonempty" and entry["default"] == ""
    assert Query(query=" ß" + "ß" * 199 + " ").query == "ß" * 200
    with expected_error(ValidationError):
        Query(query="字" * 201)
    with expected_error(ValidationError):
        Query(query="  ")

    module = ast.parse((FRONT / "app.py").read_text())
    (field,) = [
        call
        for call in ast.walk(module)
        if isinstance(call, ast.Call)
        and isinstance(call.func, ast.Name)
        and call.func.id == "field"
        and call.args
        and ast.unparse(call.args[0]) == "'search'"
    ]
    assert {kw.arg: ast.literal_eval(kw.value) for kw in field.keywords} == {"count_characters": True}
    (button,) = [
        call
        for call in ast.walk(module)
        if isinstance(call, ast.Call)
        and isinstance(call.func, ast.Name)
        and call.func.id == "button"
        and len(call.args) >= 2
        and ast.unparse(call.args[1]) == "filter_documents"
    ]
    options = {kw.arg: ast.literal_eval(kw.value) for kw in button.keywords}
    assert options["validate"] is True and options["preserve_on_error"] is True
    module = ast.parse((FRONT / "components/shell.py").read_text())
    (input_call,) = [
        call
        for call in ast.walk(module)
        if isinstance(call, ast.Call)
        and any(kw.arg == "id" and ast.unparse(kw.value) == "'screen-search'" for kw in call.keywords)
    ]
    attributes = {kw.arg: ast.unparse(kw.value) for kw in input_call.keywords}
    assert attributes["data_max_characters"] == "FORM_FIELDS['screen-search']['maximum']"
    assert attributes["aria_describedby"] == "'search-status'"
    assert "maxlength" not in attributes and "required" not in attributes

    portal = Path("tests/e2e/portal.cjs").read_text()
    assert 'await require("./flows/search_input115.cjs")(page,capture);' in portal
    flow = Path("tests/e2e/flows/search_input115.cjs").read_text()
    for key in ("list-search", "header-search"):
        for condition in ("before-request", "corrected-once", "empty-no-request"):
            assert f"[{key}-{condition}]" in flow
    listing = Path("tests/e2e/flows/list_return112.cjs").read_text()
    assert 'await require("./search_retry115.cjs")(page,width,scope.id);' in listing
    retry = Path("tests/e2e/flows/search_retry115.cjs").read_text()
    for condition in ("route", "input", "tag", "results", "position", "retry-once"):
        assert f"[list-search-503-{condition}]" in retry
    screens = json.loads(Path("tests/e2e/screens.json").read_text())
    for key in ("115-list-search-invalid", "115-header-search-invalid"):
        assert screens[key].startswith("UI-084：")
        assert f'capture("{key}",' in flow
