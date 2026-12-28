"""規程レビューで判定を送る条件と根拠の入力契約を確認する。"""

import ast
import json
from pathlib import Path

from pydantic import ValidationError

from packages.backend.src.schemas import Evaluation, Fact
from packages.tools.build_frontend import editor_contract


def test_review_fact_conditional_contract(expected_error):
    """適合・不適合を選んだ観点だけ出典と引用を必須にし、未入力や1500文字超過の引用を送信しない。"""
    schema = Fact.model_json_schema()
    fields = editor_contract()["FORM_FIELDS"]
    quote = fields["quote"]
    assert quote["model"] == Fact.__name__ and quote["attribute"] == "quote"
    assert quote["required"] is False
    assert quote["request_required"] is Fact.model_fields["quote"].is_required() is True
    assert quote["send_when"] == "yes-or-no"
    assert quote["maximum"] == schema["properties"]["quote"]["maxLength"] == 1500
    source = fields["source"]
    assert source["model"] == Fact.__name__
    assert source["required"] is False and source["request_required"] is True
    assert source["attributes"] == ("document", "revision", "section")
    assert all(attr in schema["required"] for attr in source["attributes"])
    assert source["send_when"] == quote["send_when"]
    assert Evaluation(facts=[]).facts == []
    fact = dict(check="復旧", document="doc", revision="rev", section=1, holds=True)
    assert Fact(quote="字" * 1500, **fact).quote == "字" * 1500
    for invalid in ("", " ", "字" * 1501):
        with expected_error(ValidationError):
            Fact(quote=invalid, **fact)
    path = Path("packages/frontend/src/web_app/pages/review_ui.py")
    (confirm,) = [
        call
        for call in ast.walk(ast.parse(path.read_text()))
        if isinstance(call, ast.Call)
        and isinstance(call.func, ast.Name)
        and call.func.id == "button"
        and len(call.args) >= 2
        and ast.unparse(call.args[1]) == "evaluate"
    ]
    assert {kw.arg: ast.literal_eval(kw.value) for kw in confirm.keywords}["validate"] is True
    evidence = Path("tests/e2e/flows/rule_review.cjs").read_text()
    for marker in (
        "fact-conditional-required",
        "fact-required-before-request",
        "fact-over-limit-before-request",
        "fact-corrected-write-once",
    ):
        assert f"[{marker}]" in evidence
    portal = Path("tests/e2e/portal.cjs").read_text()
    assert 'await require("./flows/rule_review.cjs")({switchActor,currentPage:()=>page,go,capture,' in portal
    screens = json.loads(Path("tests/e2e/screens.json").read_text())
    for key in ("115-review-required", "115-review-quote-invalid"):
        assert screens[key].startswith("UI-085：")
        assert f'capture("{key}",' in evidence


def test_review_error_input_retention():
    """規程判定の不一致引用や存在しない判定IDを送信したとき、原因を案内し入力を保持して修正する。"""
    source = ast.parse(Path("packages/frontend/src/web_app/pages/review_ui.py").read_text())
    for handler in ("evaluate", "replay"):
        (button_call,) = [
            node
            for node in ast.walk(source)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "button"
            and len(node.args) >= 2
            and ast.unparse(node.args[1]) == handler
        ]
        attrs = {kw.arg: ast.literal_eval(kw.value) for kw in button_call.keywords}
        assert attrs["validate"] and attrs["preserve_on_error"]
    evidence = Path("tests/e2e/flows/rule_review.cjs").read_text()
    for marker in (
        "fact-backend-rejected",
        "fact-backend-input-retained",
        "replay-empty-no-request",
        "replay-backend-rejected",
        "replay-backend-input-retained",
        "replay-corrected-once",
    ):
        assert f"[{marker}]" in evidence
    screens = json.loads(Path("tests/e2e/screens.json").read_text())
    for key in ("115-review-rejected", "115-replay-rejected"):
        assert screens[key].startswith("UI-091：")


def test_review_authority_loss_removes_proof():
    """認可・公開版の不一致で拒否された根拠は表示を消し、入力を残して現在の候補を取得する。"""
    source = Path("packages/frontend/src/web_app/pages/review_ui.py").read_text()
    assert "except ResourceUnavailable:" in source and "clear_denied_candidates(rule)" in source
    assert 'state["result"] = None' in source
    assert 'button("根拠の候補を再取得", refresh_candidates, rule, preserve_on_error=True)' in source
    flow = Path("tests/e2e/flows/review_authority115.cjs").read_text()
    for marker in (
        "review-old-source-denied",
        "review-denied-source-removed",
        "review-denied-input-retained",
        "review-new-source-confirmed-once",
        "replay-rights-loss-denied",
        "replay-denied-proof-removed",
        "replay-denied-id-retained",
        "replay-rights-restored",
        "review-rights-loss-denied",
        "review-rights-loss-filtered",
    ):
        assert f"[{marker}]" in flow
    assert (
        'await require("./flows/review_authority115.cjs")(browser, portal, captureOn);'
        in Path("tests/e2e/portal.cjs").read_text()
    )
