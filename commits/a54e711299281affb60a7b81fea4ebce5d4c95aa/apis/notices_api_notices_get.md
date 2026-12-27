# GET /api/notices

Notices

[入出力スキーマ](../schemas.md)

```json
{
  "parameters": [
    {
      "name": "limit",
      "in": "query",
      "required": false,
      "schema": {
        "anyOf": [
          {
            "type": "integer",
            "maximum": 100,
            "minimum": 1
          },
          {
            "type": "null"
          }
        ],
        "title": "Limit"
      }
    },
    {
      "name": "after",
      "in": "query",
      "required": false,
      "schema": {
        "type": "string",
        "default": "",
        "title": "After"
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
              "$ref": "#/components/schemas/DocumentSummary"
            },
            "title": "Response Notices Api Notices Get"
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
