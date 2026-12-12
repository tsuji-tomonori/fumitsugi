# GET /api/inquiry-threads

Inquiry Threads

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
              "$ref": "#/components/schemas/InquiryThread"
            },
            "type": "array",
            "title": "Response Inquiry Threads Api Inquiry Threads Get"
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
