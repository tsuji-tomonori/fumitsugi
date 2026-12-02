"""設計書の各項目を実装の定義と照合する。"""

import json
from pathlib import Path

from packages.tools.design_docs import api_docs, database_docs, formal_docs, infra_docs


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
    assert "`wiki.metrics`" in (tmp_path / "crud.md").read_text(encoding="utf-8")
    assert "| `outbox` | 削除 | `worker.process` |" in (tmp_path / "crud.md").read_text(encoding="utf-8")
    infra_docs(
        tmp_path, {"Resources": {"Worker": {"Type": "AWS::Lambda::Function", "Properties": {"Timeout": 45}}}}
    )
    assert '"Timeout": 45' in (tmp_path / "infrastructure.md").read_text(encoding="utf-8")


def test_formal_docs(tmp_path):
    """レビュー担当者は日本語の対象業務と、Quintの不変条件・Leanの定理を検証対象のソースと照合できる。"""
    source = Path("tests/formal")
    formal_docs(tmp_path, source)
    report = (tmp_path / "formal.md").read_text(encoding="utf-8")
    for path in (source / "publication.qnt", source / "Decision.lean"):
        title, body = path.read_text(encoding="utf-8").split("\n", 1)
        assert f"## {title[3:]}\n" in report
        assert body.rstrip("\n") in report
