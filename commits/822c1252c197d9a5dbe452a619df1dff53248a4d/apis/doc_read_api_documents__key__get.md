# GET /api/documents/{key}

Doc Read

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
    },
    {
      "name": "workspace",
      "in": "query",
      "required": false,
      "schema": {
        "type": "boolean",
        "default": false,
        "title": "Workspace"
      }
    }
  ],
  "responses": {
    "200": {
      "description": "Successful Response",
      "content": {
        "application/json": {
          "schema": {
            "$ref": "#/components/schemas/DocumentVersion"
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
