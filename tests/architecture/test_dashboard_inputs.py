"""集計・出力条件の送信前検証とHTTP契約の一致。"""

import json
from pathlib import Path
from uuid import UUID

from pydantic import TypeAdapter, ValidationError

from packages.frontend.src.web_app.runtime.dashboard_inputs import filter_errors


def test_dashboard_input_contract(expected_error):
    """任意の期間・要求IDを狭めずに検証し、訂正後は実際の集計・出力を行う。"""
    for start, end in (("", ""), ("2026-12-25", ""), ("", "2026-12-25"), ("2026-12-25", "2026-12-25")):
        assert filter_errors(start, end) == {}
    assert "period-end" in filter_errors("2026-12-26", "2026-12-25")
    assert "period-start" in filter_errors("10000-12-25", "")
    assert "period-end" in filter_errors("", "2026-02-29")
    trace = "b8a471e2-31b6-47ae-aa78-39e015ed0b6f"
    adapter = TypeAdapter(UUID)
    for valid in (trace, trace.replace("-", ""), trace.upper(), "{" + trace + "}", "urn:uuid:" + trace):
        adapter.validate_python(valid)
        assert filter_errors("", "", valid) == {}
    for invalid in (
        "x",
        trace + "a",
        "{" + trace.replace("-", "") + "}",
        "urn:uuid:" + trace.replace("-", ""),
        trace.replace("-", "--"),
    ):
        with expected_error(ValidationError):
            adapter.validate_python(invalid)
        assert "audit-trace" in filter_errors("", "", invalid)
    assert set(filter_errors("2026-12-26", "2026-12-25", "x")) == {"period-end", "audit-trace"}
    flow = Path("tests/e2e/flows/dashboard_inputs115.cjs").read_text()
    for marker in (
        "dashboard-period-before-request",
        "dashboard-trace-before-request",
        "dashboard-corrected-requests",
        "dashboard-filters-optional",
    ):
        assert f"[{marker}]" in flow
    assert (
        'await require("./flows/dashboard_inputs115.cjs")(browser, portal, captureOn);'
        in Path("tests/e2e/portal.cjs").read_text()
    )
    screens = json.loads(Path("tests/e2e/screens.json").read_text())
    for key in ("period", "trace"):
        assert screens[f"115-dashboard-{key}-invalid"].startswith("UI-088：")
