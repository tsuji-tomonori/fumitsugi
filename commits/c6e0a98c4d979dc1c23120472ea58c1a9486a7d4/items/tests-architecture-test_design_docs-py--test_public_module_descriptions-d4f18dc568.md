# 公開境界の和名・入出力・副作用を生成資料に反映し、内部・第三者・生成ファイルを検査対象から除く。

検査項目 `tests/architecture/test_design_docs.py::test_public_module_descriptions`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L130 "## 判定" in report and "観測から結果を返す。" in report and "外部に書き込まない。" in report → ('## 判定' in '# 公開モジュールの責務\n\n配布・業務の入口と設計生成の出典を掲載する。内部補助・生成物・第三者コードは対象外。\n\n## 判定\n\n`packages/public.py`\n\n観測から結果を返す。\n\n副作用：外部に書き込まない。\n' and '観測から結果を返す。' in '# 公開モジュールの責務\n\n配布・業務の入口と設計生成の出典を掲載する。内部補助・生成物・第三者コードは対象外。\n\n## 判定\n\n`packages/public.py`\n\n観測から結果を返す。\n\n副作用：外部に書き込まない。\n' and '外部に書き込まない。' in '# 公開モジュールの責務\n\n配布・業務の入口と設計生成の出典を掲載する。内部補助・生成物・第三者コードは対象外。\n\n## 判定\n\n`packages/public.py`
L131 "example.py" not in report and "internal.py" not in report → ('example.py' not in '# 公開モジュールの責...外部に書き込まない。\n'
期待した例外 ValueError → 公開モジュールの和名・入出力・副作用を記入してください。public.py
期待した例外 ValueError → 公開モジュールの和名・入出力・副作用を記入してください。public.py
```
