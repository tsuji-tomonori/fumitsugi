# 仕様の変更がAPI詳細・スキーマ・DB定義・インフラ設定の各資料に反映される。

検査項目 `tests/architecture/test_design_docs.py::test_generated_design`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
L24 "(apis/example.md)" in (tmp_path / "api.md").read_text(encoding="utf-8") → '(apis/example.md)' in '# API一覧\n\n| 操作 | 入出力仕様 |\n| --- | --- |\n| `POST /api/example` | [登録](apis/example.md) |\n'
L26 json.loads(detail.split("```json\n")[1].split("\n```")[0])["responses"]["201"]["description"] == "作成" → '\u4f5c\u6210' == '\u4f5c\u6210'
L27 "## Example" in (tmp_path / "schemas.md").read_text(encoding="utf-8") → '## Example' in '# 入出力スキーマ\n\n## Example\n\n```json\n{\n  "type": "object"\n}\n```\n'
L29 "PRIMARY KEY (kind, id)" in (tmp_path / "database.md").read_text(encoding="utf-8") → 'PRIMARY KEY (kind, id)' in '# データベース定義\n\n```sql\nCREATE TABLE IF NOT EXISTS entries (\n    kind varchar(32) NOT NULL,\n    id varchar(100) NOT N...version bigint NOT NULL,\n    payload text NOT NULL,\n    PRIMARY KEY (kind, id)\n)\n```\n\n[レコード種別ごとの読み書き](crud.md)\n'
L30 "`wiki.metrics`" in (tmp_path / "crud.md").read_text(encoding="utf-8") → '`wiki.metrics`' in '# レコード種別ごとの読み書き\n\nバックエンドがレコード種別を指定する呼び出し箇所を示す。\n\n| 種別 | 操作 | 呼び出し元 |\n| --- | --- | --- |\n| `access` | 一覧 | `gover... | `reviews.approve`, `reviews.evaluate`, `reviews.replay` |\n| `rule` | 登録・更新 | `reviews.approve`, `reviews.rule` |\n'
L31 "| `outbox` | 削除 | `worker.process` |" in (tmp_path / "crud.md").read_text(encoding="utf-8") → '| `outbox` | 削除 | `worker.process` |' in '# レコード種別ごとの読み書き\n\nバックエンドがレコード種別を指定する呼び出し箇所を示す。\n\n| 種別 | 操作 | 呼び出し元 |\n| --- | --- | --- |\n| `access` | 一覧 | `gover... | `reviews.approve`, `reviews.evaluate`, `reviews.replay` |\n| `rule` | 登録・更新 | `reviews.approve`, `reviews.rule` |\n'
L35 '"Timeout": 45' in (tmp_path / "infrastructure.md").read_text(encoding="utf-8") → '"Timeout": 45' in '# AWS構成\n\n| 論理ID | リソース種別 |\n| --- | --- |\n| `Worker` | `AWS::Lambda::Function` |\n\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|管...`GET /api/documents/{key}/audit`\u3000api（応答時）・OPS\n\n## 主要な設定値\n\n### Worker\n\n```json\n{\n  "Timeout": 45\n}\n```\n'
````
