"""履歴と静的な要件影響候補の拒否境界を独立単体で検査する。"""


def test_history_and_impact_independent_unit(tmp_path, monkeypatch, expected_error):
    """履歴の実親不一致・当時の不明定義・明示対応の誤帰属を成功扱いしない。"""
    import ast

    from packages.tools.ci import history as hist
    from packages.tools.ci import history_impact as impact

    assert hist.fixture(ast.parse("@fixture\ndef x(): pass").body[0])
    assert not hist.fixture(ast.parse("@other\ndef x(): pass").body[0])
    files = {
        "tests/test_example.py": (
            "from pytest import fixture\nimport tests.helper as helper\n"
            "@fixture\ndef value(): return 2\n"
            "def test_one(value): return helper.real(value)\n"
            "def test_missing(): return helper.absent()\n"
        ),
        "tests/helper.py": "def real(value): return value\n",
    }
    before = hist.test_fingerprints(files, load=hist.module)
    changed = hist.test_fingerprints(
        files | {"tests/helper.py": files["tests/helper.py"] + "def absent(): return 1\n"},
        load=hist.module,
    )
    assert before["test_one"] == changed["test_one"]
    assert before["test_missing"] != changed["test_missing"]
    definitions, imports = hist.module(
        'def first():\n    """doc"""\n    return second()\ndef second(): return first()'
    )
    shape = hist.implementation_shape("first", definitions, imports)
    assert set(shape) == {"first", "second"} and "doc" not in shape["first"][0]
    assert list(hist.transition({"PUB-001": ("test_x", "x", "body")}, {})) == [("PUB-001", "廃止", "x")]
    with monkeypatch.context() as changed_context:
        changed_context.setattr(hist, "version_text", lambda *_: "BINDINGS = []")
        assert hist.publication_checks("sha", {"PUB-001": ("test_save", "tests/test.py::test_save", "body")}) == {}
        changed_context.setattr(
            hist,
            "version_text",
            lambda _sha, path: (
                "def migrate(): pass" if path == hist.MIGRATION_WORKER else "SCHEMA=2\ndef connect(): pass"
            ),
        )
        assert hist.migration_version("sha") is None
        changed_context.setattr(
            hist,
            "version_text",
            lambda _sha, path: (
                "def migrate(): pass" if path == hist.MIGRATION_WORKER else "SCHEMA='sql'\ndef connect(): pass"
            ),
        )
        assert hist.migration_version("sha") is None

    def git(*args):
        if args == ("rev-parse", "--is-shallow-repository"):
            return "false"
        if args == ("rev-parse", "HEAD"):
            return "head"
        if args[:2] == ("log", "--format=%H%x00%B%x00"):
            return ""
        if args[:2] == ("rev-list", "--count"):
            return "1"
        if args[:3] == ("log", "--reverse", "--first-parent"):
            return "head\twrong-parent\tfixture"
        raise AssertionError(args)

    with monkeypatch.context() as changed_context:
        changed_context.setattr(hist, "git", git)
        with expected_error(ValueError, match="第一親の実コミット"):
            hist.history(tmp_path)
        changed_context.setattr(
            hist,
            "git",
            lambda *args: "head\t\tfixture" if args[:3] == ("log", "--reverse", "--first-parent") else git(*args),
        )

        def invalid(_):
            raise SyntaxError("head cannot be reconstructed")

        changed_context.setattr(hist, "snapshot", invalid)
        with expected_error(SyntaxError, match="head cannot"):
            hist.history(tmp_path)
        assert not (tmp_path / "history.json").exists()

    assert impact.impact(None, "head") == {
        "status": "第一親なし",
        "changes": {},
        "links": {},
        "operations": {},
        "untraced": [],
        "unparsed": [],
    }
    script = (
        'const fixed = page.locator("#unique");\n'
        'const conflict = page.locator("#first");\n'
        'const conflict = page.locator("#second");\n'
        'await capture("known", fixed, page.locator("#direct"));\n'
        'await capture("ambiguous", conflict);\n'
        '// await capture("comment", page.locator("#bad"));\n'
    )
    with monkeypatch.context() as changed_context:
        changed_context.setattr(
            impact, "blob_text", lambda key: {"fixture-cjs": script, "malformed": "{", "wrong": "[]"}[key]
        )
        refs = impact.cjs_references("fixture-cjs")
        assert refs["known"] == {"unique", "direct"} and refs["ambiguous"] == set() and "comment" not in refs
        for blob in ("malformed", "wrong"):
            assert impact.registered_captures({"tests/e2e/screens.json": blob}, {}) == {}
        assert impact.catalog_blob("malformed") is None
        impact.cjs_references.cache_clear()
        impact.catalog_blob.cache_clear()
