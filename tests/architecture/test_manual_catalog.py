"""案内記事の独立した登録と配布版を照合する。"""

import json
from copy import deepcopy
from email.message import Message
from io import BytesIO
from pathlib import Path

from packages.tools.ci import manual_catalog as manual


def test_manual_catalog(expected_error, monkeypatch, tmp_path):
    """各受入から実画面と記事へ往復でき、追加画面の未掲載、廃止、誤権限、操作文と条件の誤参照を拒否する。"""
    rules = manual.load(manual.MAP)
    results = manual.examples()
    trials = manual.load(manual.TRIAL)
    actual = manual.compose(rules, results, trials)
    rows = actual["articles"]
    assert len(rows) >= 119 and len(actual["public"]) == 2 and len(actual["isolated"]) >= 65
    assert set(rows) | set(actual["public"].values()) | set(actual["isolated"]) == set(rules["user"])
    assert {key for row in rows.values() for key in row["steps"]} == trials.keys()
    assert {screen for _, screen, _, _ in trials.values()} == actual["routes"].keys()
    assert set(rows["KNOW-003"]["steps"]) == {"question"} and "版と節" in rows["KNOW-003"]["result"]
    assert set(rows["PUB-001"]["steps"]) == {"100-publish-confirm"}
    for key, (_, _, _, primary) in trials.items():
        assert {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        }
    for routes in (manual.PATHS | {"追加画面": "extra"}, {k: v for k, v in manual.PATHS.items() if k != "質問"}):
        with expected_error(ValueError, match="全画面|廃止"):
            manual.compose(rules, results, trials, routes)
    for step, index, replacement in (
        ("question", 0, "管理者"),
        ("question", 2, "#/old"),
        ("metadata", 3, "KNOW-003"),
    ):
        wrong = deepcopy(trials)
        wrong[step][index] = replacement
        with expected_error(ValueError, match="入口|別条件"):
            manual.compose(rules, results, wrong)
    for path, value, message in (
        (("manual_steps", "question"), "本文を保存", "操作文"),
        (("manual_steps", "old"), "旧い操作", "集合"),
        (("guide_aliases", "old"), ["PUB-001"], "集合"),
        (("guide_aliases", "question"), ["PUB-001"], "逆引き"),
        (("user", "KNOW-003", "guide"), ["search"], "別条件"),
        (("user", "KNOW-003", "guide"), ["question", "question"], "重複"),
        (("user", "KNOW-003", "guide"), [], "操作または結果"),
        (("user", "KNOW-003", "locations"), [["admin", "questions", "操作"]], "操作名"),
        (("user", "KNOW-003", "locations"), [["reader", "questions", ""]], "操作名"),
        (("outside", "KNOW-003"), "画面なし", "条件"),
        (("outside", "QA-572"), "", "対象外"),
        (("user", "ACCESS-001", "public_guide"), ["100-login-required"], "ログイン"),
        (("user", "ACCESS-001", "public_guide"), ["100-login", "100-login"], "ログイン"),
    ):
        corrupt = deepcopy(rules)
        data = corrupt
        for key in path[:-1]:
            data = data[key]
        data[path[-1]] = value
        with expected_error(ValueError, match=message):
            manual.compose(corrupt, results, trials)
    short = deepcopy(rules)
    for cid in actual["isolated"]:
        short["outside"][cid] = "別範囲"
        del short["user"][cid]
    with expected_error(ValueError, match="分母"):
        manual.compose(short, results, trials)
    monkeypatch.setitem(manual.START, "執筆する人", ("question",))
    with expected_error(ValueError, match="開始手順"):
        manual.compose(rules, results, trials)
    testfile = "tests/test_sample.py"
    monkeypatch.setattr(manual, "SUITES", {testfile: ()})
    monkeypatch.setattr(manual, "catalog", lambda: {"QA": {"conditions": {"QA-001": "test_x"}}})
    monkeypatch.setattr(manual, "acceptance", lambda *_: {"a::test_x": "最初", "b::test_x": "重複"})
    (tmp_path / "tests").mkdir()
    (tmp_path / testfile).write_text("pass")
    monkeypatch.setattr(manual, "ROOT", tmp_path)
    with expected_error(ValueError, match="重複"):
        manual.examples()


def test_manual_public(tmp_path, monkeypatch, capsys, expected_error):
    """配備した画面の操作案内を再生成し、古い手順、違う配布物とHTMLへのフォールバックを拒否する。"""
    built = manual.build()
    assert built["routes"]["操作ガイド"] == "guide"
    monkeypatch.setattr(manual, "build", lambda: built)
    data = manual.serialize(built)
    file = tmp_path / "manual.json"
    file.write_bytes(data)
    sha = "5" * 40
    calls = []
    payload = data
    media = "application/json"

    def get(url, timeout):
        calls.append((url, timeout))
        result = BytesIO(payload)
        result.headers = Message()
        result.headers["Content-Type"] = media
        return result

    monkeypatch.setattr(manual, "urlopen", get)
    manual.main([str(tmp_path), "--portal", "https://example.invalid/", "--sha", sha])
    receipt = json.loads(capsys.readouterr().out)
    assert receipt["sha"] == sha and receipt["articles"] == len(built["articles"])
    assert receipt["routes"] == len(built["routes"]) and receipt["isolated"] == len(built["isolated"])
    assert calls == [("https://example.invalid/manual.json?sha=" + sha, 25)]
    for body, content_type in ((b"{}", "application/json"), (data, "text/html")):
        payload, media = body, content_type
        with expected_error(ValueError, match="配備した"):
            manual.public(tmp_path, "https://example.invalid", sha)
    file.write_bytes(manual.serialize(built | {"routes": {}}))
    with expected_error(ValueError, match="受入・追試"):
        manual.verify(tmp_path)
    assert (
        'python -m packages.tools.ci.manual_catalog packages/frontend/dist --portal "$portal" --sha "$GITHUB_SHA"'
        in Path(".github/workflows/deploy.yml").read_text()
    )
    assert 'await require("./flows/articles421.cjs")(page,role)' in Path("tests/e2e/guide_check.cjs").read_text()
    check = Path("tests/e2e/flows/articles421.cjs").read_text()
    assert all(
        name in check
        for name in [
            "[manual-screen-permissions]",
            "[manual-search-restored]",
            "page.goBack()",
            "page.keyboard.press",
            "390,1280",
            "/settings",
        ]
    )
