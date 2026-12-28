# 実Gitの同版資材・型import分離・配布源・欠落と改変の拒否を照合する。

検査項目 `tests/architecture/test_reachability_unit.py::test_reachability_inventory_independent_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L17 reach.shared_browser_paths({builder: source, model: "def f(): pass"}) == {model} → {'packages/mo...rc/shared.py'} == {'packages/mo...rc/shared.py'}
L18 reach.shared_browser_paths({builder: "pass"}) == set() → set() == set()
期待した例外 ValueError → 共有ブラウザー配布正本が解決できません。
期待した例外 ValueError → 共有ブラウザー配布正本が解決できません。
期待した例外 ValueError → 共有ブラウザー配布正本が欠落または重複しています。
期待した例外 ValueError → 共有ブラウザー配布正本が欠落または重複しています。
期待した例外 ValueError → 共有ブラウザー配布正本が欠落または重複しています。
期待した例外 ValueError → 共有ブラウザーのimport名が欠落または衝突しています。
L37 [ast.unparse(ref) for ref in refs] == ["from typing import TYPE_CHECKING as checking", "import runtime"] → ['from typing...port runtime'] == ['from typing...port runtime']
L38 [ast.unparse(ref) for ref in reach.runtime_imports(tree, {"checking": "typing.TYPE_CHECKING"})][
        -1
    ] == "import lazy" → 'import lazy' == 'import lazy'
L41 (
        reach.cdk_script_imports(
            ast.parse("if __package__:\n import wrong\nelse:\n import wrong\n"), "packages.infra.app"
        )
        == []
    ) → [] == []
L47 reach.asset("packages/demo/__init__.py") is False → False is False
L61 roots["tests/conftest.py"] == "pytestのfixture登録" → 'pytest\u306e...e\u767b\u9332' == 'pytest\u306e...e\u767b\u9332'
L62 "packages/file.json" in edges[".github/workflows/deploy.yml"] → 'packages/file.json' in {'packages/file.json'}
L63 "packages/tools/config.json" in edges["tests/test_uses.py"] → 'packages/tools/config.json' in {'packages/tools/config.json', 'packages/tools/pyproject.toml'}
L64 edges["packages/tools/cli.py"] == {"packages/tools/cli.py.lock"} → {'packages/tools/cli.py.lock'} == {'packages/tools/cli.py.lock'}
L65 edges["packages/tools/pyproject.toml"] == {"packages/tools/uv.lock"} → {'packages/tools/uv.lock'} == {'packages/tools/uv.lock'}
L66 "packages/frontend/public/asset.png" in reach.asset_analysis(paths)[0] → 'packages/frontend/public/asset.png' in {'packages/frontend/public/asset.png', 'packages/tools/cli.py', 'packages/tools/cli.py.lock'}
L67 "packages/frontend/public/index.html" not in reach.asset_analysis(paths)[1] → 'packages/frontend/public/index.html' not in {'.github/workflows/deploy.yml': 'GitHub Actionsの直接トリガー', 'tests/test_uses.py': 'pytestの試験収集', 'tests/conftest.py': 'pytestのfixture登録'}
L103 reach.snapshot(sha, git)["binary.data"] is None → None is None
期待した例外 ValueError → 到達性の証跡元・試行が一致しません。
期待した例外 ValueError → 到達性の証跡元・試行が一致しません。
期待した例外 ValueError → 到達性の証跡元がありません。
L113 report["test_only_references"]["packages.backend.src.api.for_test_only"] == ["tests/test_fixture.py"] → ['tests/test_fixture.py'] == ['tests/test_fixture.py']
L114 all(row["new"] == [] for row in report["checks"].values()) → True
L115 reach.verify_saved(path, git, sha, producer, 1)["source"] == sha → 'e99e1222e5cb...4034ed8ab962d' == 'e99e1222e5cb...4034ed8ab962d'
期待した例外 ValueError → 到達性の成果物に欠落・余剰または検証元の欠落があります。
L141 child.returncode == 0 → 0 == 0
L142 json.loads(path.read_text())["producer"] == producer → {'event': 'pu...n': '42', ...} == {'repository'...'pr': '', ...}
```
