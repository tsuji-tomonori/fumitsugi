# すべての受入条件を利用者の要求に対応させ、孤立したケースや削除された検査を検出する。

検査項目 `tests/architecture/test_verification.py::test_objective_mapping`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L91 "閲覧承認" in (tmp_path / "objectives.md").read_text(encoding="utf-8") → '閲覧承認' in '# 要求と受入条件\n\n## PUB\u3000執筆者が改訂版を安全に公開できる\n\n- 編集者は公開済み・承認待ち・差戻しを区別でき、全体方針と所属部署の承認を順番に受ける。\n  - 検査：`tests/test_govern...n\n- 認証値を除いた実測値を証跡に残し、標準出力の原文は公開しない。\n  - 検査：`tests/architecture/test_item_evidence.py::test_sanitized_observations`\n'
期待した例外 ValueError → 要求の対応先がありません。test_missing
期待した例外 ValueError → 受入テストが存在しません。['test_api_trace']
```
