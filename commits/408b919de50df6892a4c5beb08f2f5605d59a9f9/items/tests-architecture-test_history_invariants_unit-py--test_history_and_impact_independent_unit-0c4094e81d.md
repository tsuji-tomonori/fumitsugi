# 履歴の実親不一致・当時の不明定義・明示対応の誤帰属を成功扱いしない。

検査項目 `tests/architecture/test_history_invariants_unit.py::test_history_and_impact_independent_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L11 hist.fixture(ast.parse("@fixture\ndef x(): pass").body[0]) → True
L12 not hist.fixture(ast.parse("@other\ndef x(): pass").body[0]) → not False
L27 before["test_one"] == changed["test_one"] → ('tests/test_...d281b35b4bc2') == ('tests/test_...d281b35b4bc2')
L28 before["test_missing"] != changed["test_missing"] → ('tests/test_example.py', 'c5dbbef3563ad301c19e9f1acfc088c660bbeab3ebced64c849469c8b5321e36') != ('tests/test_example.py', '299c1c6d58acc681b2a1667f8978dd29557e573eb1e53083daff42ed6293eb36')
L33 set(shape) == {"first", "second"} and "doc" not in shape["first"][0] → ({'first', 'second'} == {'first', 'second'}
L34 list(hist.transition({"PUB-001": ("test_x", "x", "body")}, {})) == [("PUB-001", "廃止", "x")] → [('PUB-001', '廃止', 'x')] == [('PUB-001', '廃止', 'x')]
L37 hist.publication_checks("sha", {"PUB-001": ("test_save", "tests/test.py::test_save", "body")}) == {} → {} == {}
L45 hist.migration_version("sha") is None → None is None
L53 hist.migration_version("sha") is None → None is None
期待した例外 ValueError → 第一親の実コミットと履歴が一致しません。
期待した例外 SyntaxError → head cannot be reconstructed
L84 not (tmp_path / "history.json").exists() → not False
L86 impact.impact(None, "head") == {
        "status": "第一親なし",
        "changes": {},
        "links": {},
        "operations": {},
        "untraced": [],
        "unparsed": [],
    } → {'status': '第...ons': {}, ...} == {'status': '第...ons': {}, ...}
L107 refs["known"] == {"unique", "direct"} and refs["ambiguous"] == set() and "comment" not in refs → ({'direct', 'unique'} == {'direct', 'unique'}
L109 impact.registered_captures({"tests/e2e/screens.json": blob}, {}) == {} → defaultdict(<class 'set'>, {}) == {}
L109 impact.registered_captures({"tests/e2e/screens.json": blob}, {}) == {} → defaultdict(<class 'set'>, {}) == {}
L110 impact.catalog_blob("malformed") is None → None is None
```
