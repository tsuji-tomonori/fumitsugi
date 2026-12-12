# GET /api/groups/{key}/members

Group Members

[入出力スキーマ](../schemas.md)

```json
{
  "parameters": [
    {
      "name": "key",
      "in": "path",
      "required": true,
      "schema": {
        "type": "string",
        "title": "Key"
      }
    }
  ],
  "responses": {
    "200": {
      "description": "Successful Response",
      "content": {
        "application/json": {
          "schema": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/Membership"
            },
            "title": "Response Group Members Api Groups  Key  Members Get"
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
    },
    "422": {
      "description": "Validation Error",
      "content": {
        "application/json": {
          "schema": {
            "$ref": "#/components/schemas/HTTPValidationError"
          }
        }
      }
    }
  }
}
```
