# GET /api/rules

Rules

[入出力スキーマ](../schemas.md)

```json
{
  "responses": {
    "200": {
      "description": "Successful Response",
      "content": {
        "application/json": {
          "schema": {
            "items": {
              "$ref": "#/components/schemas/RuleRecord"
            },
            "type": "array",
            "title": "Response Rules Api Rules Get"
          }
        }
      }
    },
    "401": {
      "description": "ログインが必要です。",
      "content": {
        "application/json": {
          "schema": {
            "$ref": "#/components/schemas/ErrorDetail"
          }
        }
      }
    }
  }
}
```
