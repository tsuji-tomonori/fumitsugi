# 仕様生成は登録済みAPIの契約とテストに記載した受入条件を出力する。

検査項目 `tests/architecture/test_verification.py::test_generated_contracts`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
L71 "backend --> database" in (evidence / "architecture.md").read_text(encoding="utf-8") → 'backend --> database' in '# 業務パッケージ間の依存\n\nPythonのインポートから生成した参照関係。\n\n```mermaid\nflowchart TD\n    backend --> agent\n    backend --> database\n    backend --> model\n    frontend --> model\n```\n'
L72 json.loads((evidence / "openapi.json").read_text(encoding="utf-8")) == app.openapi() → {'openapi': '...}}, ...}, ...} == {'openapi': '...}}, ...}, ...}
L74 requirements["tests/architecture/test_verification.py::test_generated_contracts"] → '仕様生成は登録済みAPIの契約とテストに記載した受入条件を出力する。'
L75 not any(key.startswith(case.as_posix()) for key in requirements) → not False
L76 "[全受入条件と操作ガイド・画面追試](guide-traceability.md)" in (evidence / "README.md").read_text() → '[全受入条件と操作ガイド・画面追試](guide-traceability.md)' in '# 文継の設計資料と検証結果\n\n- [業務パッケージ間の依存](architecture.md)\n- [公開モジュールの責務](boundaries.md)\n- [API一覧](api.md)\n- [OpenAPI](ope...rements.json)\n- [完成の定義](completion.md)\n- [役割別クイックスタート](quickstart.md)\n- [全受入条件と操作ガイド・画面追試](guide-traceability.md)\n'
L77 "[形式仕様の検証条件](formal.md)" in (evidence / "README.md").read_text(encoding="utf-8") → '[形式仕様の検証条件](formal.md)' in '# 文継の設計資料と検証結果\n\n- [業務パッケージ間の依存](architecture.md)\n- [公開モジュールの責務](boundaries.md)\n- [API一覧](api.md)\n- [OpenAPI](ope...rements.json)\n- [完成の定義](completion.md)\n- [役割別クイックスタート](quickstart.md)\n- [全受入条件と操作ガイド・画面追試](guide-traceability.md)\n'
L79 "## distribution" in completion and "先行ジョブ：acceptance、distribution" in completion → ('## distribution' in '# 完成の定義\n\n- パッケージ別 C0 90％、C1 85％\n\n## references\n\n先行ジョブ：なし\n\n- ロック済み依存を取得\n- 固定ID・公開操作・受入変更理由と検査選定を照合\n- 到達性の比較結...e-coverage-c、native-coverage\n\n- 必須検査の結果を照合\n\n## test\n\n先行ジョブ：G1、G2、G3、G4、G5\n\n- 全検査の成功を確認\n- 受入条件と網羅率の実測を最終判定する\n' and '先行ジョブ：acceptance、distribution' in '# 完成の定義\n\n- パッケージ別 C0 90％、C1 85％\n\n## references\n\n先行ジョブ：なし\n\n- ロック済み依存を取得\n- 固定ID・公開操作・受入変更理
L80 "## publish" not in completion → '## publish' not in '# 完成の定義\n\n...の実測を最終判定する\n'
L81 "(evidence.md)" not in (evidence / "README.md").read_text(encoding="utf-8") → '(evidence.md)' not in '# 文継の設計資料と検...bility.md)\n'
L84 "[受入条件別の証跡](evidence.md)" in (evidence / "README.md").read_text(encoding="utf-8") → '[受入条件別の証跡](evidence.md)' in '# 文継の設計資料と検証結果\n\n- [業務パッケージ間の依存](architecture.md)\n- [公開モジュールの責務](boundaries.md)\n- [API一覧](api.md)\n- [OpenAPI](ope...mpletion.md)\n- [役割別クイックスタート](quickstart.md)\n- [全受入条件と操作ガイド・画面追試](guide-traceability.md)\n- [受入条件別の証跡](evidence.md)\n'
````
