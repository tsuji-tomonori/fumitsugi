"""文継の認証に同時に必要な二つの資格情報をOpenAPIに反映する。"""

from packages.backend.src.browser_session import COOKIE


def session_contract(build):
    def openapi():
        spec = build()
        spec["components"]["securitySchemes"] = {
            "accessToken": {"type": "http", "scheme": "bearer", "bearerFormat": "JWT"},
            "browserSession": {"type": "apiKey", "in": "cookie", "name": COOKIE},
        }
        spec["security"] = [{"accessToken": [], "browserSession": []}]
        return spec

    return openapi
