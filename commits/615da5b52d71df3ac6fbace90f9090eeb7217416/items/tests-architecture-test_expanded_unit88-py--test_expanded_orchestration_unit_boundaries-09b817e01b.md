# 必須ゲート・画面工程・証跡復旧の実際の入口で、欠落・失敗・別版・意図しない上書きを拒む。

検査項目 `tests/architecture/test_expanded_unit88.py::test_expanded_orchestration_unit_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L875 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → '76727df72019...75650001aaa4b' == '76727df72019...75650001aaa4b'
L885 set(result["required"]) == {"G1", "G2", "G3", "G4", "G5"} → {'G1', 'G2', 'G3', 'G4', 'G5'} == {'G1', 'G2', 'G3', 'G4', 'G5'}
L886 (root / "build/evidence/objectives.md").read_text().count("QA-001") == 1 → 1 == 1
L887 reach_calls == [(None, None, None)] → [(None, None, None)] == [(None, None, None)]
L875 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → 'f3ea8ae55aed...9fc751b65fa84' == 'f3ea8ae55aed...9fc751b65fa84'
L905 changed["changes"] == ["実装・要件"] → ['実装・要件'] == ['実装・要件']
L906 reach_calls[-1] == (
        old,
        {"repository": "fixture/repo", "sha": current, "run": "42", "pr": "7", "event": "pull_request"},
        2,
    ) → ('76727df7201... '7', ...}, 2) == ('76727df7201... '7', ...}, 2)
L911 "原本と保存後の値" in (root / "build/evidence/objectives.md").read_text() → '原本と保存後の値' in '# 要求と受入条件\n\n## QA\n文書の確認\n\n利用者\u3000読者  \n前提\u3000閲覧権  \n文書\u3000最新版\n\n- `GET /api/access-requests`\n- `GET /api/a.../api/profile`\n- `PUT /api/shelf/{key}`\n\n- **QA-001** 原本と保存後の値を照合する。\n  - 検査：`tests/test_fixture.py::test_fixture`\n'
L875 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → 'f3ea8ae55aed...9fc751b65fa84' == 'f3ea8ae55aed...9fc751b65fa84'
期待した例外 ValueError → PR本文に「受入変更理由：」と変更内容の根拠を記載してください。
L875 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → 'f3ea8ae55aed...9fc751b65fa84' == 'f3ea8ae55aed...9fc751b65fa84'
期待した例外 ValueError → 機能追加・変更には要件対応と検査先が必要です。
L875 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → '23808fa2568a...792467b6dba10' == '23808fa2568a...792467b6dba10'
L926 json.loads(capsys.readouterr().out)["required"] == ["G1", "G2", "G3", "G4", "G5"] → ['G1', 'G2', 'G3', 'G4', 'G5'] == ['G1', 'G2', 'G3', 'G4', 'G5']
L875 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → 'bab49e3216d6...f9d74ce49d686' == 'bab49e3216d6...f9d74ce49d686'
L932 json.loads(capsys.readouterr().out)["required"] == ["G1", "G2", "G3", "G4", "G5"] → ['G1', 'G2', 'G3', 'G4', 'G5'] == ['G1', 'G2', 'G3', 'G4', 'G5']
期待した例外 ValueError → 必須ジョブの構成が不一致: ['G1', 'G2', 'G3', 'G4', 'G5', 'references']
期待した例外 ValueError → 要件への影響は機能追加または機能変更を指定してください。
期待した例外 ValueError → 要件対応は固定条件IDと対応するテストノードを指定してください。
期待した例外 ValueError → 公開操作の追加・廃止・変更を影響なしと記載できません。
期待した例外 ValueError → 条件ID: QA
L969 gates.selection(["pyproject.toml"])["changes"] == ["依存"] → ['依存'] == ['依存']
L970 gates.selection(["docs/readme.md"])["changes"] == ["文書"] → ['文書'] == ['文書']
L971 gates.selection(["unmapped"])["changes"] == ["影響不明"] → ['影響不明'] == ['影響不明']
L973 gates.validate_impact_declaration("要件への影響なし：内部のみ", records, {point: "観測"}) == {
        "classification": "影響なし",
        "reason": "内部のみ",
        "links": {},
    } → {'classificat..., 'links': {}} == {'classificat..., 'links': {}}
期待した例外 ValueError → 影響なしの宣言と要件対応を混在できません。
L983 gates.validate_impact_declaration(declared, records, {point: "観測"}, records)["links"] == {
        "QA-001": point
    } → {'QA-001': 't...test_fixture'} == {'QA-001': 't...test_fixture'}
L986 gates.validate_impact_declaration(
        declared, records, {point: "観測"}, retired, {}, changed_tests=(point,)
    )["links"] == {"QA-001": point} → {'QA-001': 't...test_fixture'} == {'QA-001': 't...test_fixture'}
L994 "tests/test_api.py" in affected["impacted_suites"] → 'tests/test_api.py' in ['tests/architecture/test_api.py', 'tests/architecture/test_browser_python_trace.py', 'tests/architecture/test_collect.../test_dashboard_inputs.py', 'tests/architecture/test_distribution.py', 'tests/architecture/test_editor_limits.py', ...]
L995 "tests/architecture/test_portal.py" in affected["impacted_suites"] → 'tests/architecture/test_portal.py' in ['tests/architecture/test_api.py', 'tests/architecture/test_browser_python_trace.py', 'tests/architecture/test_collect.../test_dashboard_inputs.py', 'tests/architecture/test_distribution.py', 'tests/architecture/test_editor_limits.py', ...]
L996 affected["required"] == ["G1", "G2", "G3", "G4", "G5"] → ['G1', 'G2', 'G3', 'G4', 'G5'] == ['G1', 'G2', 'G3', 'G4', 'G5']
L1039 receipt["source"] == source and receipt["workers"] == 1 → ({'repository'...pr': '7', ...} == {'repository'...pr': '7', ...}
L1040 tuple(r["id"] for r in receipt["stages"]) == ("lifecycle", "intake", "portal", "demo", "guides") → ('lifecycle',...mo', 'guides') == ('lifecycle',...mo', 'guides')
L1044 records_from_node["lifecycle"]["args"] == ["tests/e2e/lifecycle.cjs", "--local"] → ['tests/e2e/l...s', '--local'] == ['tests/e2e/l...s', '--local']
L1045 records_from_node["intake"]["comparison"] == "build/evidence/demo-intake" → 'build/evidence/demo-intake' == 'build/evidence/demo-intake'
L1046 records_from_node["portal"]["comparison"] is None and not records_from_node["portal"]["traced"] → (None is None and not False)
L1047 records_from_node["guides"]["port"] == "8042" and records_from_node["demo"]["port"] == "8043" → ('8042' == '8042'
L1048 all(v["python"] == sys.executable for v in records_from_node.values()) → True
L1051 set(verified["stages"]) == set(browser_runs.COMMANDS) → {'demo', 'gui...le', 'portal'} == {'demo', 'gui...le', 'portal'}
L1052 verified["source"] == source and verified["stages"]["portal"]["versions"] == ["3.12.7"] → ({'event': 'pu...n': '42', ...} == {'repository'...pr': '7', ...}
L1053 verified["inventory"]["app.py"]["sha256"] == hashlib.sha256((src / "app.py").read_bytes()).hexdigest() → 'ce6d3527261e...700ab9ae8d9a5' == 'ce6d3527261e...700ab9ae8d9a5'
L1054 json.loads((recorded / "intake.json").read_text())["traced"] → True
L1059 (
            tuple(row["id"] for row in json.loads((reports / browser_runs.RUN_RECEIPT.name).read_text())["stages"])
            == stages
        ) → ('lifecycle',...rtal', 'demo') == ('lifecycle',...rtal', 'demo')
L1063 set(json.loads((reports / browser_trace.REPORT.name).read_text())["stages"]) == set(stages) → {'demo', 'int...le', 'portal'} == {'demo', 'int...le', 'portal'}
L1059 (
            tuple(row["id"] for row in json.loads((reports / browser_runs.RUN_RECEIPT.name).read_text())["stages"])
            == stages
        ) → ('guides',) == ('guides',)
L1063 set(json.loads((reports / browser_trace.REPORT.name).read_text())["stages"]) == set(stages) → {'guides'} == {'guides'}
L1065 "| portal | 3.12.7 | 2/2 | 4 |" in capsys.readouterr().out → '| portal | 3.12.7 | 2/2 | 4 |' in '### Chromium内のPython実行観測\n\n行間遷移の観測数です。通常のPythonのC0/C1や全行の網羅率とは別です。\n\n| 工程 | PyodideのPython | 観測ファイル | 重複を除いた遷移 |\n|...| 3.12.7 | 2/2 | 4 |\n| intake | 3.12.7 | 2/2 | 4 |\n| lifecycle | 3.12.7 | 2/2 | 4 |\n| portal | 3.12.7 | 2/2 | 4 |\n'
期待した例外 ValueError → ブラウザー試験の分割数は1または2です。
期待した例外 ValueError → 完了していないブラウザー試験があります。
期待した例外 CalledProcessError → Command '['node', 'tests/e2e/demo_review.cjs']' returned non-zero exit status 9.
L1076 not browser_runs.RUN_RECEIPT.exists() and not browser_trace.REPORT.exists() → (not False and not False)
期待した例外 CalledProcessError → Command '['node', 'tests/e2e/guide_check.cjs']' returned non-zero exit status 9.
L1076 not browser_runs.RUN_RECEIPT.exists() and not browser_trace.REPORT.exists() → (not False and not False)
期待した例外 ValueError → ブラウザーPythonの実行版を確定できません。
期待した例外 ValueError → ブラウザーPythonの実行版を確定できません。
期待した例外 ValueError → ブラウザーPythonの実行元、バンドル、工程または計測に不一致があります。
期待した例外 ValueError → ブラウザーPythonの実行明細がありません: app.py
L1120 "4ファイル" in capsys.readouterr().out → '4ファイル' in '同一実行から確認した欠落は4ファイルです。\n'
L1122 (destination / "README.md").read_text() == "原本" → '\u539f\u672c' == '\u539f\u672c'
L1123 json.loads((destination / "merge.json").read_text()) == merged_source | {
        "head": "a" * 40,
        "merged_pr": 9,
    } → {'repository'...'pr': '', ...} == {'sha': 'bbbb...'pr': '', ...}
L1127 (archive / "README.md").read_text().count(merge_sha) == 2 → 2 == 2
L1129 "0ファイル" in capsys.readouterr().out → '0ファイル' in '同一実行から確認した欠落は0ファイルです。\n'
期待した例外 ValueError → 統合SHAが不正です。
期待した例外 ValueError → 既存の統合記録と実行元が異なります。
期待した例外 ValueError → 受入結果が不一致です。
期待した例外 ValueError → 保存に必要な証跡が不足しています。
期待した例外 ValueError → 成果物のリンクは保存できません。
期待した例外 ValueError → 保存先が不正です。
期待した例外 ValueError → 履歴のリンクを更新できません。
期待した例外 ValueError → 索引のリンクを更新できません。
L1172 external.read_text() == "保持" → '\u4fdd\u6301' == '\u4fdd\u6301'
```
