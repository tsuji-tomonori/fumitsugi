"""文継の認証に同時に必要な二つの資格情報をOpenAPIに反映する。"""

from packages.backend.src.browser_session import COOKIE
from packages.backend.src.responses.permissions import annotate


def session_contract(build, routes):
    def openapi():
        spec = build()
        spec["components"]["securitySchemes"] = {
            "accessToken": {"type": "http", "scheme": "bearer", "bearerFormat": "JWT"},
            "browserSession": {"type": "apiKey", "in": "cookie", "name": COOKIE},
        }
        spec["security"] = [{"accessToken": [], "browserSession": []}]
        annotate(spec, routes)
        if validation := spec["components"]["schemas"].get("HTTPValidationError"):
            validation.update(required=["detail"], additionalProperties=False)
        if validation_item := spec["components"]["schemas"].get("ValidationError"):
            validation_item["additionalProperties"] = False
        error = {"$ref": "#/components/schemas/ErrorDetail"}
        for methods in spec["paths"].values():
            for operation in methods.values():
                responses = operation["responses"]
                for code, description in (
                    ("403", "操作権限がありません。"),
                    ("404", "対象が存在しないか表示できません。"),
                    ("500", "要求を処理できません。"),
                    ("503", "依存先を利用できません。"),
                ):
                    responses.setdefault(
                        code, {"description": description, "content": {"application/json": {"schema": error}}}
                    )
                if rejection := responses.get("422"):
                    content = rejection["content"]["application/json"]
                    if "anyOf" not in content["schema"]:
                        content["schema"] = {"anyOf": [content["schema"], error]}
                if "application/octet-stream" in responses.get("200", {}).get("content", {}):
                    responses["200"]["headers"] = {
                        "Cache-Control": {"required": True, "schema": {"const": "private, no-store"}},
                        "Content-Disposition": {
                            "required": True,
                            "schema": {
                                "type": "string",
                                "pattern": r"^attachment; filename\*=UTF-8''(?:[A-Za-z0-9_.~-]|%[0-9A-F]{2})+$(?![\s\S])",
                            },
                        },
                    }
        return spec

    return openapi
