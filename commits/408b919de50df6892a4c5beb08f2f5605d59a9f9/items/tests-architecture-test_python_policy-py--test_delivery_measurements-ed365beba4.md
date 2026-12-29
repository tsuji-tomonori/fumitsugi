# 開発者は実際のビルド対象から規模を再測定し、配布漏れや理由を失った例外と読取契約の変更を検出できる。

検査項目 `tests/architecture/test_python_policy.py::test_delivery_measurements`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L100 set(result) == {
        p
        for p in paths
        if p.startswith(
            (
                "packages/agent/",
                "packages/backend/",
                "packages/database/",
                "packages/frontend/",
                "packages/model/",
                "packages/infra/",
                "packages/tools/ci/cognito/",
            )
        )
        and p.endswith(".py")
        and p.split("/")[2] != "tests"
    } → {'packages/ag.../api.py', ...} == {'packages/ag.../api.py', ...}
L117 "packages/frontend/tests/test_reader_state.py" in paths → 'packages/frontend/tests/test_reader_state.py' in ['.agents/skills/verify-fumitsugi-tests/SKILL.md', '.agents/skills/write-fumitsugi-pr/SKILL.md', '.editorconfig', '.gitattributes', '.githooks/commit-msg', '.githooks/pre-commit', ...]
L118 "packages/frontend/tests/test_reader_state.py" not in result → 'packages/frontend/tests/test_reader_state.py' not in {'packages/agent/src/candidates.py': {'delivery': ['業務Lambda'], 'module': 12, 'function': 2, 'branch': 1, ...}, 'packa.....}, 'packages/agent/src/semantic.py': {'delivery': ['業務Lambda'], 'module': 18, 'function': 14, 'branch': 9, ...}, ...}
L119 result["packages/model/encoder/handler.py"]["delivery"] == ["独立推論"] → ['独立推論'] == ['独立推論']
L120 result["packages/model/src/spreadsheet_formula.py"]["delivery"] == ["業務Lambda", "画面"] → ['業務Lambda', '画面'] == ['業務Lambda', '画面']
L121 result["packages/backend/src/api.py"]["delivery"] == ["業務Lambda"] → ['業務Lambda'] == ['業務Lambda']
L122 result["packages/frontend/src/web_app/app.py"]["delivery"] == ["画面"] → ['画面'] == ['画面']
L123 (
        reader_contract(Path("."))
        == json.loads(Path("deploy/approval-graph.json").read_text())["floor"]["reader_contract"]
    ) → '041f30abca9c...7640deae85d17' == '041f30abca9c...7640deae85d17'
L129 all(name in rendered for name in result) → True
L130 all(why in rendered for _, why in policy.LEGACY.values()) → True
L131 all(why in rendered for _, why in policy.EMPTY.values()) → True
期待した例外 ValueError → 配布ファイルに未追跡の実装または読取契約外の例外があります。
期待した例外 ValueError → 配布範囲未確定 packages/frontend/src/other.py
期待した例外 ValueError → 配布の構文規則に違反しています。/tmp/pytest-of-runner/pytest-0/test_delivery_measurements0/new.py [(1, '未実装例外')]
期待した例外 ValueError → 不要になった規模または例外処理の登録が残っています。
```
