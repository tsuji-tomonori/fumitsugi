# 必須ゲート・画面工程・証跡復旧の実際の入口で、欠落・失敗・別版・意図しない上書きを拒む。

検査項目 `tests/architecture/test_expanded_unit88.py::test_expanded_orchestration_unit_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L934 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → 'c4b3a5bd1af7...1a21102f0bcd9' == 'c4b3a5bd1af7...1a21102f0bcd9'
L944 set(result["required"]) == {"G1", "G2", "G3", "G4", "G5"} → {'G1', 'G2', 'G3', 'G4', 'G5'} == {'G1', 'G2', 'G3', 'G4', 'G5'}
L945 (root / "build/evidence/objectives.md").read_text().count("QA-001") == 1 → 1 == 1
L946 reach_calls == [(None, None, None)] → [(None, None, None)] == [(None, None, None)]
L934 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → '4de7a42f0fa4...9cdd81f1bcfff' == '4de7a42f0fa4...9cdd81f1bcfff'
L964 changed["changes"] == ["実装・要件"] → ['実装・要件'] == ['実装・要件']
L965 reach_calls[-1] == (
        old,
        {"repository": "fixture/repo", "sha": current, "run": "42", "pr": "7", "event": "pull_request"},
        2,
    ) → ('c4b3a5bd1af... '7', ...}, 2) == ('c4b3a5bd1af... '7', ...}, 2)
L970 "原本と保存後の値" in (root / "build/evidence/objectives.md").read_text() → '原本と保存後の値' in '# 要求と受入条件\n\n## QA\n文書の確認\n\n利用者\u3000読者  \n前提\u3000閲覧権  \n文書\u3000最新版\n\n- `GET /api/access-requests`\n- `GET /api/a.../api/profile`\n- `PUT /api/shelf/{key}`\n\n- **QA-001** 原本と保存後の値を照合する。\n  - 検査：`tests/test_fixture.py::test_fixture`\n'
L934 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → '4de7a42f0fa4...9cdd81f1bcfff' == '4de7a42f0fa4...9cdd81f1bcfff'
期待した例外 ValueError → PR本文に「受入変更理由：」と変更内容の根拠を記載してください。
L934 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → '4de7a42f0fa4...9cdd81f1bcfff' == '4de7a42f0fa4...9cdd81f1bcfff'
期待した例外 ValueError → 機能追加・変更には要件対応と検査先が必要です。
L934 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → 'fd4e6fe87bb7...7c3af8cb6cd74' == 'fd4e6fe87bb7...7c3af8cb6cd74'
L985 json.loads(capsys.readouterr().out)["required"] == ["G1", "G2", "G3", "G4", "G5"] → ['G1', 'G2', 'G3', 'G4', 'G5'] == ['G1', 'G2', 'G3', 'G4', 'G5']
L934 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → '2baeeeef97e8...8d0a5f2c633c8' == '2baeeeef97e8...8d0a5f2c633c8'
L991 json.loads(capsys.readouterr().out)["required"] == ["G1", "G2", "G3", "G4", "G5"] → ['G1', 'G2', 'G3', 'G4', 'G5'] == ['G1', 'G2', 'G3', 'G4', 'G5']
期待した例外 ValueError → 必須ジョブの構成が不一致: ['G1', 'G2', 'G3', 'G4', 'G5', 'references']
期待した例外 ValueError → 要件への影響は機能追加または機能変更を指定してください。
期待した例外 ValueError → 要件対応は固定条件IDと対応するテストノードを指定してください。
期待した例外 ValueError → 公開操作の追加・廃止・変更を影響なしと記載できません。
期待した例外 ValueError → 条件ID: QA
L1028 gates.selection(["pyproject.toml"])["changes"] == ["依存"] → ['依存'] == ['依存']
L1029 gates.selection(["docs/readme.md"])["changes"] == ["文書"] → ['文書'] == ['文書']
L1030 gates.selection(["unmapped"])["changes"] == ["影響不明"] → ['影響不明'] == ['影響不明']
L1032 gates.validate_impact_declaration("要件への影響なし：内部のみ", records, {point: "観測"}) == {
        "classification": "影響なし",
        "reason": "内部のみ",
        "links": {},
    } → {'classificat..., 'links': {}} == {'classificat..., 'links': {}}
期待した例外 ValueError → 影響なしの宣言と要件対応を混在できません。
L1042 gates.validate_impact_declaration(declared, records, {point: "観測"}, records)["links"] == {
        "QA-001": point
    } → {'QA-001': 't...test_fixture'} == {'QA-001': 't...test_fixture'}
L1045 gates.validate_impact_declaration(
        declared, records, {point: "観測"}, retired, {}, changed_tests=(point,)
    )["links"] == {"QA-001": point} → {'QA-001': 't...test_fixture'} == {'QA-001': 't...test_fixture'}
L1053 "tests/test_api.py" in affected["impacted_suites"] → 'tests/test_api.py' in ['tests/architecture/test_api.py', 'tests/architecture/test_browser_python_trace.py', 'tests/architecture/test_collect.../test_dashboard_inputs.py', 'tests/architecture/test_distribution.py', 'tests/architecture/test_editor_limits.py', ...]
L1054 "tests/architecture/test_portal.py" in affected["impacted_suites"] → 'tests/architecture/test_portal.py' in ['tests/architecture/test_api.py', 'tests/architecture/test_browser_python_trace.py', 'tests/architecture/test_collect.../test_dashboard_inputs.py', 'tests/architecture/test_distribution.py', 'tests/architecture/test_editor_limits.py', ...]
L1055 affected["required"] == ["G1", "G2", "G3", "G4", "G5"] → ['G1', 'G2', 'G3', 'G4', 'G5'] == ['G1', 'G2', 'G3', 'G4', 'G5']
L1103 receipt["source"] == source and receipt["workers"] == 1 → ({'repository'...pr': '7', ...} == {'repository'...pr': '7', ...}
L1104 tuple(r["id"] for r in receipt["stages"]) == ("lifecycle", "intake", "portal", "demo", "guides") → ('lifecycle',...mo', 'guides') == ('lifecycle',...mo', 'guides')
L1108 records_from_node["lifecycle"]["args"] == ["tests/e2e/lifecycle.cjs", "--local"] → ['tests/e2e/l...s', '--local'] == ['tests/e2e/l...s', '--local']
L1109 records_from_node["intake"]["comparison"] == "build/evidence/demo-intake" → 'build/evidence/demo-intake' == 'build/evidence/demo-intake'
L1110 records_from_node["portal"]["comparison"] is None and not records_from_node["portal"]["traced"] → (None is None and not False)
L1111 records_from_node["guides"]["port"] == "8042" and records_from_node["demo"]["port"] == "8043" → ('8042' == '8042'
L1112 all(v["python"] == sys.executable for v in records_from_node.values()) → True
L1115 set(verified["stages"]) == set(browser_runs.COMMANDS) → {'demo', 'gui...le', 'portal'} == {'demo', 'gui...le', 'portal'}
L1116 verified["source"] == source and verified["stages"]["portal"]["versions"] == ["3.12.7"] → ({'event': 'pu...n': '42', ...} == {'repository'...pr': '7', ...}
L1117 verified["inventory"]["app.py"]["sha256"] == hashlib.sha256((src / "app.py").read_bytes()).hexdigest() → 'ce6d3527261e...700ab9ae8d9a5' == 'ce6d3527261e...700ab9ae8d9a5'
L1118 json.loads((recorded / "intake.json").read_text())["traced"] → True
L1123 (
            tuple(row["id"] for row in json.loads((reports / browser_runs.RUN_RECEIPT.name).read_text())["stages"])
            == stages
        ) → ('lifecycle',...rtal', 'demo') == ('lifecycle',...rtal', 'demo')
L1127 set(json.loads((reports / browser_trace.REPORT.name).read_text())["stages"]) == set(stages) → {'demo', 'int...le', 'portal'} == {'demo', 'int...le', 'portal'}
L1123 (
            tuple(row["id"] for row in json.loads((reports / browser_runs.RUN_RECEIPT.name).read_text())["stages"])
            == stages
        ) → ('guides',) == ('guides',)
L1127 set(json.loads((reports / browser_trace.REPORT.name).read_text())["stages"]) == set(stages) → {'guides'} == {'guides'}
期待した例外 SystemExit → 2
L1131 "| portal | 3.12.7 | 2/2 | 4 |" in capsys.readouterr().out → '| portal | 3.12.7 | 2/2 | 4 |' in '### Chromium内のPython実行観測\n\n行間遷移の観測数です。通常のPythonのC0/C1や全行の網羅率とは別です。\n\n| 工程 | PyodideのPython | 観測ファイル | 重複を除いた遷移 |\n|...| 3.12.7 | 2/2 | 4 |\n| intake | 3.12.7 | 2/2 | 4 |\n| lifecycle | 3.12.7 | 2/2 | 4 |\n| portal | 3.12.7 | 2/2 | 4 |\n'
期待した例外 ValueError → ブラウザー試験の分割数は1または2です。
期待した例外 ValueError → 完了していないブラウザー試験があります。
期待した例外 CalledProcessError → Command '['node', 'tests/e2e/demo_review.cjs']' returned non-zero exit status 9.
L1142 not browser_runs.RUN_RECEIPT.exists() and not browser_trace.REPORT.exists() → (not False and not False)
期待した例外 CalledProcessError → Command '['node', 'tests/e2e/guide_check.cjs']' returned non-zero exit status 9.
L1142 not browser_runs.RUN_RECEIPT.exists() and not browser_trace.REPORT.exists() → (not False and not False)
期待した例外 ValueError → ブラウザーPythonの実行版を確定できません。
期待した例外 ValueError → ブラウザーPythonの実行版を確定できません。
期待した例外 ValueError → ブラウザーPythonの実行元、バンドル、工程または計測に不一致があります。
期待した例外 ValueError → ブラウザーPythonの実行明細がありません: app.py
L1175 range_report["source"]["sha"] == guide_source → '5fb8833f256d...d0edcd5561a21' == '5fb8833f256d...d0edcd5561a21'
L1176 range_report["attempt"] == 2 → 2 == 2
L1177 len(range_report["summary"]["rows"]) == len(browser_runs.COMMANDS) → 5 == 5
L1178 (
            range_report["browser_run_sha256"] == hashlib.sha256(browser_runs.RUN_RECEIPT.read_bytes()).hexdigest()
        ) → '30548c9d9b2b...3186eeb0d04f2' == '30548c9d9b2b...3186eeb0d04f2'
L1182 "Nodeの実行範囲" in capsys.readouterr().out → 'Nodeの実行範囲' in '[Node実行範囲の明細](guide-node-ranges.json)\nNodeの実行範囲。assert式の評価結果や業務条件の合否、ブラウザー内部、物理端末の保証とは区別します。\n登録観測点 5件／通常案内 5条件。次の表は... | 0 | 0 | 0 |\n| demo | 1 | 0 | 0 | 0 |\n| guides | 1 | 0 | 0 | 0 |\n\n条件別内訳：全実行範囲あり 5件、一部実行範囲あり 0件、未実行範囲 0件、未計測 0件\n'
L1175 range_report["source"]["sha"] == guide_source → '5fb8833f256d...d0edcd5561a21' == '5fb8833f256d...d0edcd5561a21'
L1176 range_report["attempt"] == 2 → 2 == 2
L1177 len(range_report["summary"]["rows"]) == len(browser_runs.COMMANDS) → 5 == 5
L1178 (
            range_report["browser_run_sha256"] == hashlib.sha256(browser_runs.RUN_RECEIPT.read_bytes()).hexdigest()
        ) → '52239e0bb447...b720fff089af2' == '52239e0bb447...b720fff089af2'
L1182 "Nodeの実行範囲" in capsys.readouterr().out → 'Nodeの実行範囲' in '[Node実行範囲の明細](guide-node-ranges.json)\nNodeの実行範囲。assert式の評価結果や業務条件の合否、ブラウザー内部、物理端末の保証とは区別します。\n登録観測点 5件／通常案内 5条件。次の表は... | 0 | 0 | 0 |\n| demo | 1 | 0 | 0 | 0 |\n| guides | 1 | 0 | 0 | 0 |\n\n条件別内訳：全実行範囲あり 5件、一部実行範囲あり 0件、未実行範囲 0件、未計測 0件\n'
期待した例外 CalledProcessError → Command '['node', 'tests/e2e/markdown-intake.cjs']' returned non-zero exit status 9.
L1186 not guide_stage_ranges.REPORT.exists() and not browser_runs.RUN_RECEIPT.exists() → (not False and not False)
L1214 "4ファイル" in capsys.readouterr().out → '4ファイル' in '同一実行から確認した欠落は4ファイルです。\n'
L1216 (destination / "README.md").read_text() == "原本" → '\u539f\u672c' == '\u539f\u672c'
L1217 json.loads((destination / "merge.json").read_text()) == merged_source | {
        "head": "a" * 40,
        "merged_pr": 9,
    } → {'repository'...'pr': '', ...} == {'sha': 'bbbb...'pr': '', ...}
L1221 (archive / "README.md").read_text().count(merge_sha) == 2 → 2 == 2
L1223 "0ファイル" in capsys.readouterr().out → '0ファイル' in '同一実行から確認した欠落は0ファイルです。\n'
期待した例外 ValueError → 統合SHAが不正です。
期待した例外 ValueError → 既存の統合記録と実行元が異なります。
期待した例外 ValueError → 受入結果が不一致です。
期待した例外 ValueError → 保存に必要な証跡が不足しています。
期待した例外 ValueError → 成果物のリンクは保存できません。
期待した例外 ValueError → 保存先が不正です。
期待した例外 ValueError → 履歴のリンクを更新できません。
期待した例外 ValueError → 索引のリンクを更新できません。
L1266 external.read_text() == "保持" → '\u4fdd\u6301' == '\u4fdd\u6301'
```
