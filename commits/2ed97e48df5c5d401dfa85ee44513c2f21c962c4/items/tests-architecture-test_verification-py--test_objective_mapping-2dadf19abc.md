# すべての受入条件を利用者の要求に対応させ、孤立したケースや削除された検査を検出する。

検査項目 `tests/architecture/test_verification.py::test_objective_mapping`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L91 "閲覧承認" in (tmp_path / "objectives.md").read_text(encoding="utf-8") → '閲覧承認' in '# 要求と受入条件\n\n## PUB\u3000執筆者が改訂版を安全に公開できる\n\n- **PUB-001** 自由編集は即時公開し、上位と文書の承認が揃うまで旧版を維持する。\n  - 検査：`tests/test_publi...用を生成資料に反映し、内部・第三者・生成ファイルを検査対象から除く。\n  - 検査：`tests/architecture/test_design_docs.py::test_public_module_descriptions`\n'
期待した例外 ValueError → 要求の対応先がありません。test_missing
期待した例外 ValueError → 受入テストが存在しません。['test_api_trace']
```
