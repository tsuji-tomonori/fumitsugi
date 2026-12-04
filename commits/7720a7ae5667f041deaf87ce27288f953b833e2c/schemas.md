# 入出力スキーマ

## AccessVote

```json
{
  "properties": {
    "expected": {
      "type": "integer",
      "title": "Expected"
    },
    "accept": {
      "type": "boolean",
      "title": "Accept"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "expected",
    "accept"
  ],
  "title": "AccessVote"
}
```

## Attachment

```json
{
  "properties": {
    "name": {
      "type": "string",
      "pattern": "^[^/\\\\\\x00-\\x1f]{1,100}$",
      "title": "Name"
    },
    "data": {
      "type": "string",
      "maxLength": 700000,
      "title": "Data"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "name",
    "data"
  ],
  "title": "Attachment"
}
```

## Document

```json
{
  "properties": {
    "auto_values": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1
      },
      "type": "array",
      "maxItems": 32,
      "title": "Auto Values",
      "default": []
    },
    "steps": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1
      },
      "type": "array",
      "maxItems": 32,
      "title": "Steps",
      "default": []
    },
    "access_steps": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1
      },
      "type": "array",
      "maxItems": 32,
      "title": "Access Steps",
      "default": []
    },
    "expected": {
      "type": "integer",
      "title": "Expected",
      "default": 0
    },
    "request_access": {
      "type": "boolean",
      "title": "Request Access",
      "default": false
    },
    "project": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "title": "Project"
    },
    "viewers": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1
      },
      "type": "array",
      "maxItems": 32,
      "title": "Viewers",
      "default": []
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "project"
  ],
  "title": "Document"
}
```

## Evaluation

```json
{
  "properties": {
    "facts": {
      "items": {
        "$ref": "#/components/schemas/Fact"
      },
      "type": "array",
      "maxItems": 24,
      "title": "Facts"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "facts"
  ],
  "title": "Evaluation"
}
```

## ExpectedGeneration

```json
{
  "properties": {
    "expected": {
      "type": "integer",
      "title": "Expected"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "expected"
  ],
  "title": "ExpectedGeneration"
}
```

## Fact

```json
{
  "properties": {
    "check": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "title": "Check"
    },
    "document": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "title": "Document"
    },
    "revision": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "title": "Revision"
    },
    "section": {
      "type": "integer",
      "minimum": 1.0,
      "title": "Section"
    },
    "quote": {
      "type": "string",
      "maxLength": 1500,
      "minLength": 1,
      "title": "Quote"
    },
    "holds": {
      "type": "boolean",
      "title": "Holds"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "check",
    "document",
    "revision",
    "section",
    "quote",
    "holds"
  ],
  "title": "Fact"
}
```

## Group

```json
{
  "properties": {
    "auto_values": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1
      },
      "type": "array",
      "maxItems": 32,
      "title": "Auto Values",
      "default": []
    },
    "steps": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1
      },
      "type": "array",
      "maxItems": 32,
      "title": "Steps",
      "default": []
    },
    "access_steps": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1
      },
      "type": "array",
      "maxItems": 32,
      "title": "Access Steps",
      "default": []
    },
    "expected": {
      "type": "integer",
      "title": "Expected",
      "default": 0
    },
    "name": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "title": "Name"
    },
    "kind": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "title": "Kind"
    },
    "parent": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 200,
          "minLength": 1
        },
        {
          "type": "null"
        }
      ],
      "title": "Parent"
    },
    "leaders": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1
      },
      "type": "array",
      "maxItems": 64,
      "minItems": 1,
      "title": "Leaders"
    },
    "members": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1
      },
      "type": "array",
      "maxItems": 1000,
      "title": "Members",
      "default": []
    },
    "viewers": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1
      },
      "type": "array",
      "maxItems": 32,
      "title": "Viewers",
      "default": []
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "name",
    "kind",
    "leaders"
  ],
  "title": "Group"
}
```

## HTTPValidationError

```json
{
  "properties": {
    "detail": {
      "items": {
        "$ref": "#/components/schemas/ValidationError"
      },
      "type": "array",
      "title": "Detail"
    }
  },
  "type": "object",
  "title": "HTTPValidationError"
}
```

## MetadataField

```json
{
  "properties": {
    "label": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "title": "Label"
    },
    "visibility": {
      "type": "string",
      "enum": [
        "全員",
        "所属者",
        "所属者と上長"
      ],
      "title": "Visibility"
    },
    "expected": {
      "type": "integer",
      "title": "Expected",
      "default": 0
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "label",
    "visibility"
  ],
  "title": "MetadataField"
}
```

## Query

```json
{
  "properties": {
    "query": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "title": "Query"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "query"
  ],
  "title": "Query"
}
```

## Revision

```json
{
  "properties": {
    "metadata": {
      "anyOf": [
        {
          "items": {
            "type": "string",
            "maxLength": 200,
            "minLength": 1
          },
          "type": "array",
          "maxItems": 32
        },
        {
          "type": "null"
        }
      ],
      "title": "Metadata"
    },
    "title": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "title": "Title"
    },
    "expected": {
      "type": "integer",
      "title": "Expected"
    },
    "sections": {
      "items": {
        "$ref": "#/components/schemas/Section"
      },
      "type": "array",
      "maxItems": 50,
      "minItems": 1,
      "title": "Sections"
    },
    "attachments": {
      "items": {
        "$ref": "#/components/schemas/Attachment"
      },
      "type": "array",
      "maxItems": 5,
      "title": "Attachments",
      "default": []
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "title",
    "expected",
    "sections"
  ],
  "title": "Revision"
}
```

## RouteSettings

```json
{
  "properties": {
    "auto_values": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1
      },
      "type": "array",
      "maxItems": 32,
      "title": "Auto Values",
      "default": []
    },
    "steps": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1
      },
      "type": "array",
      "maxItems": 32,
      "title": "Steps",
      "default": []
    },
    "access_steps": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1
      },
      "type": "array",
      "maxItems": 32,
      "title": "Access Steps",
      "default": []
    },
    "expected": {
      "type": "integer",
      "title": "Expected",
      "default": 0
    }
  },
  "additionalProperties": false,
  "type": "object",
  "title": "RouteSettings"
}
```

## Rule

```json
{
  "properties": {
    "project": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "title": "Project"
    },
    "title": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "title": "Title"
    },
    "checks": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1
      },
      "type": "array",
      "maxItems": 24,
      "minItems": 1,
      "title": "Checks"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "project",
    "title",
    "checks"
  ],
  "title": "Rule"
}
```

## Section

```json
{
  "properties": {
    "heading": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "title": "Heading"
    },
    "text": {
      "type": "string",
      "maxLength": 8000,
      "minLength": 1,
      "title": "Text"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "heading",
    "text"
  ],
  "title": "Section"
}
```

## ValidationError

```json
{
  "properties": {
    "loc": {
      "items": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "type": "integer"
          }
        ]
      },
      "type": "array",
      "title": "Location"
    },
    "msg": {
      "type": "string",
      "title": "Message"
    },
    "type": {
      "type": "string",
      "title": "Error Type"
    },
    "input": {
      "title": "Input"
    },
    "ctx": {
      "type": "object",
      "title": "Context"
    }
  },
  "type": "object",
  "required": [
    "loc",
    "msg",
    "type"
  ],
  "title": "ValidationError"
}
```

## Vote

```json
{
  "properties": {
    "expected": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Expected"
    },
    "revision": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "title": "Revision"
    },
    "accept": {
      "type": "boolean",
      "title": "Accept"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "revision",
    "accept"
  ],
  "title": "Vote"
}
```
