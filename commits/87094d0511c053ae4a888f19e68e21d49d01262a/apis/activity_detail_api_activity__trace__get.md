# GET /api/activity/{trace}

Activity Detail

[入出力スキーマ](../schemas.md)

```json
{
  "parameters": [
    {
      "name": "trace",
      "in": "path",
      "required": true,
      "schema": {
        "type": "string",
        "format": "uuid",
        "title": "Trace"
      }
    },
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
            "title": "Response Activity Detail Api Activity  Trace  Get"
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
