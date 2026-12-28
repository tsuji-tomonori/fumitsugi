# GET /api/catalog

Catalog Page

[入出力スキーマ](../schemas.md)

```json
{
  "parameters": [
    {
      "name": "number",
      "in": "query",
      "required": false,
      "schema": {
        "type": "integer",
        "maximum": 99999999,
        "minimum": 0,
        "default": 0,
        "title": "Number"
      }
    },
    {
      "name": "metadata",
      "in": "query",
      "required": false,
      "schema": {
        "type": "string",
        "default": "",
        "title": "Metadata"
      }
    },
    {
      "name": "space",
      "in": "query",
      "required": false,
      "schema": {
        "type": "string",
        "default": "",
        "title": "Space"
      }
    },
    {
      "name": "references",
      "in": "query",
      "required": false,
      "schema": {
        "anyOf": [
          {
            "type": "array",
            "items": {
              "type": "string",
              "pattern": "^[0-9a-f]{32}$"
            },
            "maxItems": 200
          },
          {
            "type": "null"
          }
        ],
        "title": "References"
      }
    },
    {
      "name": "view",
      "in": "query",
      "required": false,
      "schema": {
        "enum": [
          "public",
          "workspace",
          "metrics"
        ],
        "type": "string",
        "default": "public",
        "title": "View"
      }
    }
  ],
  "responses": {
    "200": {
      "description": "Successful Response",
      "content": {
        "application/json": {
          "schema": {
            "$ref": "#/components/schemas/CatalogPage"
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
    "409": {
      "description": "更新状態が変わりました。",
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
            "anyOf": [
              {
                "$ref": "#/components/schemas/HTTPValidationError"
              },
              {
                "$ref": "#/components/schemas/ErrorDetail"
              }
            ]
          }
        }
      }
    },
    "403": {
      "description": "操作権限がありません。",
      "content": {
        "application/json": {
          "schema": {
            "$ref": "#/components/schemas/ErrorDetail"
          }
        }
      }
    },
    "404": {
      "description": "対象が存在しないか表示できません。",
      "content": {
        "application/json": {
          "schema": {
            "$ref": "#/components/schemas/ErrorDetail"
          }
        }
      }
    },
    "500": {
      "description": "要求を処理できません。",
      "content": {
        "application/json": {
          "schema": {
            "$ref": "#/components/schemas/ErrorDetail"
          }
        }
      }
    },
    "503": {
      "description": "依存先を利用できません。",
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
