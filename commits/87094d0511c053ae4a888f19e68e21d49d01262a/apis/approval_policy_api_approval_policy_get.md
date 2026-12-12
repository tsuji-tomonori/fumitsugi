# GET /api/approval-policy

Approval Policy

[入出力スキーマ](../schemas.md)

```json
{
  "responses": {
    "200": {
      "description": "Successful Response",
      "content": {
        "application/json": {
          "schema": {
            "$ref": "#/components/schemas/Policy"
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
