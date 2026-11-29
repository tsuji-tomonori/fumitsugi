"""OpenAPIに掲載する操作を利用者と承認者のHTTPリクエストで検証する。"""

import re

import pytest

from packages.backend.src.api import app, principal

OPERATIONS = [
    (method.upper(), path, operation)
    for path, item in app.openapi()["paths"].items()
    for method, operation in item.items()
    if "operationId" in operation
]


def example_path(path):
    return re.sub(r"\{[^}]+\}", "example", path)


@pytest.mark.parametrize(("method", "path"), [(method, path) for method, path, _ in OPERATIONS])
def test_login_required(client, method, path):
    """未ログインの利用者には、どのAPI操作でも本人確認を求める。"""
    response = client.request(method, example_path(path))
    assert response.status_code == 401
    assert response.json()["detail"] == "ログインが必要です。"


@pytest.mark.parametrize(
    ("method", "path"), [(method, path) for method, path, op in OPERATIONS if "requestBody" in op]
)
def test_invalid_body(client, method, path):
    """定義外の入力項目を送ると、どの更新操作でも項目名を含む検証エラーが返る。"""
    app.dependency_overrides[principal] = lambda: ("staff", False, False)
    response = client.request(method, example_path(path), json={"unexpected": True})
    assert response.status_code == 422
    assert any(error["loc"] == ["body", "unexpected"] for error in response.json()["detail"])


def test_approval_and_review_contract(client):
    """担当者が文書を承認し、公開した版の引用を根拠に規程の判定を再現できる。"""
    app.dependency_overrides[principal] = lambda: ("owner", False, False)
    group = {"kind": "プロジェクト", "name": "品質", "leaders": ["owner"]}
    project = client.post("/api/groups", json=group).json()
    key = project["id"]
    change = {**group, "expected": project["generation"], "leaders": ["owner", "lead"]}
    assert client.put("/api/groups/" + key, json=change).json()["leaders"] == ["owner", "lead"]
    doc = client.post("/api/documents", json={"project": key}).json()
    url = "/api/documents/" + doc["id"]
    settings = {"project": key, "expected": doc["sequence"], "steps": [key]}
    updated = client.put(url + "/settings", json=settings).json()
    rev = {"title": "手順", "expected": updated["sequence"], "sections": [{"heading": "復旧", "text": "再開する"}]}
    draft = client.post(url + "/revisions", json=rev).json()
    rule = client.post("/api/rules", json={"project": key, "title": "手順", "checks": ["復旧"]}).json()
    app.dependency_overrides[principal] = lambda: ("lead", False, False)
    voted = client.post(url + "/votes", json={"revision": draft["draft"], "accept": True}).json()
    assert voted["published"] == draft["draft"]
    rule_url = "/api/rules/" + rule["id"]
    assert client.post(rule_url + "/approve").json()["approved_by"] == "lead"
    fact = {
        "check": "復旧",
        "document": doc["id"],
        "revision": voted["published"],
        "section": 1,
        "quote": "再開する",
        "holds": True,
    }
    reviewed = client.post(rule_url + "/reviews", json={"facts": [fact]}).json()
    assert reviewed["verdict"] == "OK"
    assert client.get("/api/reviews/" + reviewed["id"]).json() == reviewed
