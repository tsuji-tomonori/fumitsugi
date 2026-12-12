# GET /api/activity

Activity List

[入出力スキーマ](../schemas.md)

```json
{
  "parameters": [
    {
      "name": "scope",
      "in": "query",
      "required": false,
      "schema": {
        "enum": [
          "self",
          "organization"
        ],
        "type": "string",
        "default": "self",
        "title": "Scope"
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
              "$ref": "#/components/schemas/Activity"
            },
            "title": "Response Activity List Api Activity Get"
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
