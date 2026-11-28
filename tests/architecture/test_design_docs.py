"""設計書の各項目を実装の定義と照合する。"""

import json

from packages.tools.design_docs import api_docs, database_docs, infra_docs


def test_generated_design(tmp_path):
    """仕様の変更がAPI詳細・スキーマ・DB定義・インフラ設定の各資料に反映される。"""
    spec = {
        "paths": {
            "/api/example": {
                "post": {
                    "operationId": "example",
                    "summary": "登録",
                    "responses": {"201": {"description": "作成"}},
                }
            }
        },
        "components": {"schemas": {"Example": {"type": "object"}}},
    }
    api_docs(tmp_path, spec)
    assert "(apis/example.md)" in (tmp_path / "api.md").read_text(encoding="utf-8")
    detail = (tmp_path / "apis/example.md").read_text(encoding="utf-8")
    assert json.loads(detail.split("```json\n")[1].split("\n```")[0])["responses"]["201"]["description"] == "作成"
    assert "## Example" in (tmp_path / "schemas.md").read_text(encoding="utf-8")
    database_docs(tmp_path)
    assert "PRIMARY KEY (kind, id)" in (tmp_path / "database.md").read_text(encoding="utf-8")
    assert "| `outbox` | 削除 | `worker.process` |" in (tmp_path / "crud.md").read_text(encoding="utf-8")
    infra_docs(
        tmp_path, {"Resources": {"Worker": {"Type": "AWS::Lambda::Function", "Properties": {"Timeout": 45}}}}
    )
    assert '"Timeout": 45' in (tmp_path / "infrastructure.md").read_text(encoding="utf-8")
