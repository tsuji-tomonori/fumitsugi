# 仕様生成は登録済みAPIの契約とテストに記載した受入条件を出力する。

検査項目 `tests/architecture/test_verification.py::test_generated_contracts`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
期待した例外 ValueError → 登録されていない受入テスト、または受入テストの欠落・重複があります。
L104 "backend --> database" in (evidence / "architecture.md").read_text(encoding="utf-8") → 'backend --> database' in '# 業務パッケージ間の依存\n\nPythonのインポートから生成した参照関係。\n\n```mermaid\nflowchart TD\n    backend --> agent\n    backend --> database\n    backend --> model\n    frontend --> model\n```\n'
L105 "[リポジトリの責務と実配置](repository-layout.md)" in (evidence / "README.md").read_text() → '[リポジトリの責務と実配置](repository-layout.md)' in '# 文継の設計資料と検証結果\n\n- [業務パッケージ間の依存](architecture.md)\n- [公開モジュールの責務](boundaries.md)\n- [リポジトリの責務と実配置](repository-layout...rements.json)\n- [完成の定義](completion.md)\n- [役割別クイックスタート](quickstart.md)\n- [全受入条件と操作ガイド・画面追試](guide-traceability.md)\n'
L106 "packages/backend/src/api.py" in (evidence / "repository-layout.md").read_text() → 'packages/backend/src/api.py' in '# リポジトリの責務と実配置\n\n実ファイル、ビルドの配布選択、Pythonの静的直接importから生成した現状棚卸し。\n移動完了・実行網羅の主張ではない。直接参照なしは未テストを意味しない。E2E・形式仕様・間接参照は別証跡で...入口・業務・入出力・認可・画面の責務単位で小さく移す。\nHTTP/OpenAPI、永続化、認可、URL、AWS論理ID、配布物、検査対象・閾値は維持する。\n空ディレクトリや単なる転送レイヤーを作らず、旧参照は実移行後に取り除く。\n'
L107 json.loads((evidence / "openapi.json").read_text(encoding="utf-8")) == app.openapi() → {'openapi': '...}}, ...}, ...} == {'openapi': '...}}, ...}, ...}
L109 requirements["tests/architecture/test_verification.py::test_generated_contracts"] → '仕様生成は登録済みAPIの契約とテストに記載した受入条件を出力する。'
L110 not any(key.startswith(case.as_posix()) for key in requirements) → not False
L111 "[全受入条件と操作ガイド・画面追試](guide-traceability.md)" in (evidence / "README.md").read_text() → '[全受入条件と操作ガイド・画面追試](guide-traceability.md)' in '# 文継の設計資料と検証結果\n\n- [業務パッケージ間の依存](architecture.md)\n- [公開モジュールの責務](boundaries.md)\n- [リポジトリの責務と実配置](repository-layout...rements.json)\n- [完成の定義](completion.md)\n- [役割別クイックスタート](quickstart.md)\n- [全受入条件と操作ガイド・画面追試](guide-traceability.md)\n'
L112 "[形式仕様の検証条件](formal.md)" in (evidence / "README.md").read_text(encoding="utf-8") → '[形式仕様の検証条件](formal.md)' in '# 文継の設計資料と検証結果\n\n- [業務パッケージ間の依存](architecture.md)\n- [公開モジュールの責務](boundaries.md)\n- [リポジトリの責務と実配置](repository-layout...rements.json)\n- [完成の定義](completion.md)\n- [役割別クイックスタート](quickstart.md)\n- [全受入条件と操作ガイド・画面追試](guide-traceability.md)\n'
L114 "## distribution" in completion and "先行ジョブ：acceptance、distribution" in completion → ('## distribution' in '# 完成の定義\n\n- パッケージ別 C0 90％、C1 85％\n\n## references\n\n先行ジョブ：なし\n\n- ロック済み依存を取得\n- 固定ID・公開操作・受入変更理由と検査選定を照合\n- PR影響候補の...e-coverage-c、native-coverage\n\n- 必須検査の結果を照合\n\n## test\n\n先行ジョブ：G1、G2、G3、G4、G5\n\n- 全検査の成功を確認\n- 受入条件と網羅率の実測を最終判定する\n' and '先行ジョブ：acceptance、distribution' in '# 完成の定義\n\n- パッケージ別 C0 90％、C1 85％\n\n## references\n\n先行ジョブ：なし\n\n- ロック済み依存を取得\n- 固定ID・公開操作・受入変更理
L115 "## publish" not in completion → '## publish' not in '# 完成の定義\n\n...の実測を最終判定する\n'
L116 "(evidence.md)" not in (evidence / "README.md").read_text(encoding="utf-8") → '(evidence.md)' not in '# 文継の設計資料と検...bility.md)\n'
L119 "[受入条件別の証跡](evidence.md)" in (evidence / "README.md").read_text(encoding="utf-8") → '[受入条件別の証跡](evidence.md)' in '# 文継の設計資料と検証結果\n\n- [業務パッケージ間の依存](architecture.md)\n- [公開モジュールの責務](boundaries.md)\n- [リポジトリの責務と実配置](repository-layout...mpletion.md)\n- [役割別クイックスタート](quickstart.md)\n- [全受入条件と操作ガイド・画面追試](guide-traceability.md)\n- [受入条件別の証跡](evidence.md)\n'
````
