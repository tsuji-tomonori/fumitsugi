# POST /api/activity/{trace}/inquiries

Submit Inquiry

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
    },
    {
      "name": "X-Fumitsugi-Answer",
      "in": "header",
      "required": false,
      "schema": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "type": "null"
          }
        ],
        "description": "回答から発行された受付情報。誤った証明値や他人の値は履歴不存在として扱います。",
        "title": "X-Fumitsugi-Answer"
      },
      "description": "回答から発行された受付情報。誤った証明値や他人の値は履歴不存在として扱います。"
    }
  ],
  "responses": {
    "200": {
      "description": "Successful Response",
      "content": {
        "application/json": {
          "schema": {
            "$ref": "#/components/schemas/Inquiry"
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
