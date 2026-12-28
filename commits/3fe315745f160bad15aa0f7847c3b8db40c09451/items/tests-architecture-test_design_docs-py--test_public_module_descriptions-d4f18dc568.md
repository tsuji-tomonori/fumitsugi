# 公開境界の和名・入出力・副作用を生成資料に反映し、内部・第三者・生成ファイルを検査対象から除く。

検査項目 `tests/architecture/test_design_docs.py::test_public_module_descriptions`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L201 "## 判定" in report and "観測から結果を返す。" in report and "外部に書き込まない。" in report → ('## 判定' in '# 公開モジュールの責務\n\n配布・業務の入口と設計生成の出典を掲載する。内部補助・生成物・第三者コードは対象外。\n\n## 判定\n\n`packages/public.py`\n\n観測から結果を返す。\n\n副作用：外部に書き込まない。\n' and '観測から結果を返す。' in '# 公開モジュールの責務\n\n配布・業務の入口と設計生成の出典を掲載する。内部補助・生成物・第三者コードは対象外。\n\n## 判定\n\n`packages/public.py`\n\n観測から結果を返す。\n\n副作用：外部に書き込まない。\n' and '外部に書き込まない。' in '# 公開モジュールの責務\n\n配布・業務の入口と設計生成の出典を掲載する。内部補助・生成物・第三者コードは対象外。\n\n## 判定\n\n`packages/public.py`
L202 "example.py" not in report and "internal.py" not in report → ('example.py' not in '# 公開モジュールの責...外部に書き込まない。\n'
期待した例外 ValueError → 公開モジュールの和名・入出力・副作用を記入してください。public.py
期待した例外 ValueError → 公開モジュールの和名・入出力・副作用を記入してください。public.py
L219 len(by_path) == len(rows) → 254 == 254
L220 {row[1] for row in rows} == set(LAYOUT_ROLES) → {'agent', 'ba... 'model', ...} == {'agent', 'ba... 'model', ...}
L221 set(by_path) == {path.as_posix() for path in layout_python(root, "packages")} → {'packages/ag.../api.py', ...} == {'packages/ag.../api.py', ...}
L222 by_path["packages/backend/src/api.py"][2] == ("業務Lambda:packages/backend/src/api.py",) → ('業務Lambda:pa.../src/api.py',) == ('業務Lambda:pa.../src/api.py',)
L223 by_path["packages/frontend/src/web_app/app.py"][2] == ("Web:app.py",) → ('Web:app.py',) == ('Web:app.py',)
L224 by_path["packages/model/src/spreadsheet_formula.py"][2] == (
        "業務Lambda:packages/model/src/spreadsheet_formula.py",
        "Web:spreadsheet_formula.py",
    ) → ('業務Lambda:pa...t_formula.py') == ('業務Lambda:pa...t_formula.py')
L228 by_path["packages/model/encoder/handler.py"][2] == ("独立推論Lambda:handler.py",) → ('独立推論Lambda:handler.py',) == ('独立推論Lambda:handler.py',)
L229 by_path["packages/tools/ci/cognito/index.py"][2] == ("認証補助Lambda:index.py",) → ('認証補助Lambda:index.py',) == ('認証補助Lambda:index.py',)
L230 "packages/backend/src/wiki.py" in by_path["packages/backend/src/api.py"][3] → 'packages/backend/src/wiki.py' in ('packages/backend/src/apis/announcements.py', 'packages/backend/src/apis/approvals.py', 'packages/backend/src/apis/do...nd/src/apis/inquiries.py', 'packages/backend/src/apis/knowledge.py', 'packages/backend/src/apis/organizations.py', ...)
L231 by_path["packages/backend/src/api.py"][4] → ('tests/architecture/layout/test_boundaries.py', 'tests/architecture/test_api.py', 'tests/architecture/test_design_doc...ed_unit88.py', 'tests/architecture/test_feature_receipt_contract.py', 'tests/architecture/test_history_impact.py', ...)
L235 (out / "repository-layout.md").read_bytes() == current → b'# \xe3\x83\...xe3\x80\x82\n' == b'# \xe3\x83\...xe3\x80\x82\n'
L236 "直接参照なしは未テストを意味しない" in current.decode() → '直接参照なしは未テストを意味しない' in '# リポジトリの責務と実配置\n\n実ファイル、ビルドの配布選択、Pythonの静的直接importから生成した現状棚卸し。\n移動完了・実行網羅の主張ではない。直接参照なしは未テストを意味しない。E2E・形式仕様・間接参照は別証跡で...入口・業務・入出力・認可・画面の責務単位で小さく移す。\nHTTP/OpenAPI、永続化、認可、URL、AWS論理ID、配布物、検査対象・閾値は維持する。\n空ディレクトリや単なる転送レイヤーを作らず、旧参照は実移行後に取り除く。\n'
期待した例外 ValueError → 責務の未登録または欠落: ['agent', 'backend', 'database', 'frontend', 'infra', 'model', 'tools', 'unknown']
L247 lambda_layout(shadow) == (Path("packages/backend/src"), Path("packages/agent/src")) → (PosixPath('p...s/agent/src')) == (PosixPath('p...s/agent/src'))
期待した例外 ValueError → Lambda配布の正本集合が不足または重複しています。
期待した例外 ValueError → Lambda配布の正本集合が不足または重複しています。
期待した例外 ValueError → Lambda配布の正本集合を解決できません。
期待した例外 ValueError → 配置正本にリンクがあります: packages/agent/src/linked.py
```
