# 入出力スキーマ

## AccessRequest

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "document": {
      "type": "string",
      "title": "Document"
    },
    "author": {
      "type": "string",
      "title": "Author"
    },
    "steps": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Steps"
    },
    "votes": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Votes"
    },
    "generation": {
      "type": "integer",
      "title": "Generation"
    },
    "status": {
      "type": "string",
      "title": "Status"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "document",
    "author",
    "steps",
    "votes",
    "generation",
    "status"
  ],
  "title": "AccessRequest"
}
```

## AccessTask

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "document": {
      "type": "string",
      "title": "Document"
    },
    "author": {
      "type": "string",
      "title": "Author"
    },
    "steps": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Steps"
    },
    "votes": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Votes"
    },
    "generation": {
      "type": "integer",
      "title": "Generation"
    },
    "status": {
      "type": "string",
      "title": "Status"
    },
    "task_kind": {
      "type": "string",
      "title": "Task Kind"
    },
    "assignee": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Assignee"
    },
    "next_action": {
      "type": "string",
      "title": "Next Action"
    },
    "title": {
      "type": "string",
      "title": "Title"
    },
    "can_revoke": {
      "type": "boolean",
      "title": "Can Revoke"
    },
    "can_vote": {
      "type": "boolean",
      "title": "Can Vote"
    },
    "stages": {
      "items": {
        "anyOf": [
          {
            "$ref": "#/components/schemas/GraphStageProgress"
          },
          {
            "$ref": "#/components/schemas/Stage"
          }
        ]
      },
      "type": "array",
      "title": "Stages"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "document",
    "author",
    "steps",
    "votes",
    "generation",
    "status",
    "task_kind",
    "assignee",
    "next_action",
    "title",
    "can_revoke",
    "can_vote",
    "stages"
  ],
  "title": "AccessTask"
}
```

## AccessVote

```json
{
  "properties": {
    "expected": {
      "type": "integer",
      "title": "Expected"
    },
    "stage_id": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 200,
          "minLength": 1,
          "pattern": "\\S",
          "x-strip-whitespace": true
        },
        {
          "type": "null"
        }
      ],
      "title": "Stage Id"
    },
    "accept": {
      "type": "boolean",
      "title": "Accept"
    },
    "reason": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 200,
          "minLength": 1,
          "pattern": "\\S",
          "x-strip-whitespace": true
        },
        {
          "type": "null"
        }
      ],
      "title": "Reason"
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

## Activity

```json
{
  "properties": {
    "time": {
      "type": "string",
      "title": "Time"
    },
    "kind": {
      "type": "string",
      "title": "Kind"
    },
    "trace": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Trace"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "time",
    "kind",
    "trace"
  ],
  "title": "Activity"
}
```

## Answer

```json
{
  "properties": {
    "request_id": {
      "type": "string",
      "title": "Request Id"
    },
    "inquiry_proof": {
      "type": "string",
      "title": "Inquiry Proof"
    },
    "answer": {
      "type": "string",
      "title": "Answer"
    },
    "citations": {
      "items": {
        "$ref": "#/components/schemas/Citation"
      },
      "type": "array",
      "title": "Citations"
    },
    "status": {
      "type": "string",
      "enum": [
        "引用",
        "根拠不足"
      ],
      "title": "Status"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "request_id",
    "inquiry_proof",
    "answer",
    "citations",
    "status"
  ],
  "title": "Answer"
}
```

## AnswerQuery

```json
{
  "properties": {
    "query": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "pattern": "\\S",
      "title": "Query",
      "x-strip-whitespace": true
    },
    "document": {
      "anyOf": [
        {
          "type": "string",
          "pattern": "^[0-9a-f]{32}$"
        },
        {
          "type": "null"
        }
      ],
      "title": "Document"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "query"
  ],
  "title": "AnswerQuery"
}
```

## ApprovalPreview-Input

```json
{
  "properties": {
    "applicant": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "pattern": "\\S",
      "title": "Applicant",
      "x-strip-whitespace": true
    },
    "settings": {
      "$ref": "#/components/schemas/Document"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "applicant",
    "settings"
  ],
  "title": "ApprovalPreview"
}
```

## ApprovalPreview-Output

```json
{
  "properties": {
    "document": {
      "type": "string",
      "title": "Document"
    },
    "applicant": {
      "type": "string",
      "title": "Applicant"
    },
    "sequence": {
      "type": "integer",
      "title": "Sequence"
    },
    "saved": {
      "anyOf": [
        {
          "$ref": "#/components/schemas/GraphPreviewRoute"
        },
        {
          "$ref": "#/components/schemas/PreviewRoute"
        }
      ],
      "title": "Saved"
    },
    "candidate": {
      "anyOf": [
        {
          "$ref": "#/components/schemas/GraphPreviewRoute"
        },
        {
          "$ref": "#/components/schemas/PreviewRoute"
        }
      ],
      "title": "Candidate"
    },
    "pending_publication": {
      "anyOf": [
        {
          "$ref": "#/components/schemas/PendingRoute"
        },
        {
          "type": "null"
        }
      ]
    },
    "pending_access": {
      "anyOf": [
        {
          "$ref": "#/components/schemas/PendingRoute"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "document",
    "applicant",
    "sequence",
    "saved",
    "candidate",
    "pending_publication",
    "pending_access"
  ],
  "title": "ApprovalPreview"
}
```

## ApprovalStage

```json
{
  "properties": {
    "id": {
      "type": "string",
      "pattern": "^[A-Za-z0-9_-]{1,24}$",
      "title": "Id"
    },
    "assignee": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "pattern": "\\S",
      "title": "Assignee",
      "x-strip-whitespace": true
    },
    "after": {
      "items": {
        "type": "string",
        "pattern": "^[A-Za-z0-9_-]{1,24}$"
      },
      "type": "array",
      "maxItems": 32,
      "title": "After",
      "default": []
    },
    "when_any": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1,
        "pattern": "\\S",
        "x-strip-whitespace": true
      },
      "type": "array",
      "maxItems": 32,
      "title": "When Any",
      "default": []
    },
    "unless_any": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1,
        "pattern": "\\S",
        "x-strip-whitespace": true
      },
      "type": "array",
      "maxItems": 32,
      "title": "Unless Any",
      "default": []
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "id",
    "assignee"
  ],
  "title": "ApprovalStage"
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
      "contentEncoding": "base64",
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

## AttachmentDetails

```json
{
  "properties": {
    "name": {
      "type": "string",
      "title": "Name"
    },
    "media_type": {
      "type": "string",
      "title": "Media Type"
    },
    "size": {
      "type": "integer",
      "title": "Size"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "name",
    "media_type",
    "size"
  ],
  "title": "AttachmentDetails"
}
```

## AuditDecision

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "actor": {
      "type": "string",
      "title": "Actor"
    },
    "time": {
      "type": "string",
      "title": "Time"
    },
    "result": {
      "type": "string",
      "title": "Result"
    },
    "reason_recorded": {
      "type": "boolean",
      "title": "Reason Recorded"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "actor",
    "time",
    "result",
    "reason_recorded"
  ],
  "title": "AuditDecision"
}
```

## AuditEvent

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "time": {
      "type": "string",
      "title": "Time"
    },
    "actor": {
      "type": "string",
      "title": "Actor"
    },
    "kind": {
      "type": "string",
      "title": "Kind"
    },
    "document": {
      "type": "string",
      "title": "Document"
    },
    "revision": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Revision"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "time",
    "actor",
    "kind",
    "document",
    "revision"
  ],
  "title": "AuditEvent"
}
```

## AuditPage

```json
{
  "properties": {
    "rows": {
      "items": {
        "$ref": "#/components/schemas/ExportedEvent"
      },
      "type": "array",
      "title": "Rows"
    },
    "total": {
      "type": "integer",
      "title": "Total"
    },
    "page": {
      "type": "integer",
      "title": "Page"
    },
    "pages": {
      "type": "integer",
      "title": "Pages"
    },
    "as_of": {
      "type": "string",
      "title": "As Of"
    },
    "snapshot": {
      "type": "string",
      "title": "Snapshot"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "rows",
    "total",
    "page",
    "pages",
    "as_of",
    "snapshot"
  ],
  "title": "AuditPage"
}
```

## Axis

```json
{
  "properties": {
    "id": {
      "type": "string",
      "pattern": "^[a-zA-Z0-9_-]{1,64}$",
      "title": "Id"
    },
    "size": {
      "anyOf": [
        {
          "type": "integer",
          "maximum": 2000.0,
          "minimum": 1.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Size"
    },
    "frozen": {
      "type": "boolean",
      "title": "Frozen",
      "default": false
    },
    "hidden": {
      "anyOf": [
        {
          "type": "boolean"
        },
        {
          "type": "null"
        }
      ],
      "title": "Hidden"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "id"
  ],
  "title": "Axis"
}
```

## Border

```json
{
  "properties": {
    "line": {
      "type": "string",
      "enum": [
        "solid",
        "double",
        "dashed",
        "dotted"
      ],
      "title": "Line"
    },
    "width": {
      "type": "integer",
      "maximum": 6.0,
      "minimum": 1.0,
      "title": "Width"
    },
    "color": {
      "type": "string",
      "pattern": "^#[0-9a-fA-F]{6}$",
      "title": "Color"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "line",
    "width",
    "color"
  ],
  "title": "Border"
}
```

## Bulletin

```json
{
  "properties": {
    "target": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "pattern": "\\S",
      "title": "Target",
      "x-strip-whitespace": true
    },
    "title": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "pattern": "\\S",
      "title": "Title",
      "x-strip-whitespace": true
    },
    "nonce": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "pattern": "\\S",
      "title": "Nonce",
      "x-strip-whitespace": true
    },
    "receipt": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 200,
          "minLength": 1,
          "pattern": "\\S",
          "x-strip-whitespace": true
        },
        {
          "type": "null"
        }
      ],
      "title": "Receipt"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "target",
    "title",
    "nonce"
  ],
  "title": "Bulletin"
}
```

## BulletinPreview

```json
{
  "properties": {
    "target": {
      "type": "string",
      "title": "Target"
    },
    "kind": {
      "type": "string",
      "title": "Kind"
    },
    "count": {
      "type": "integer",
      "title": "Count"
    },
    "title": {
      "type": "string",
      "title": "Title"
    },
    "receipt": {
      "type": "string",
      "title": "Receipt"
    },
    "sent": {
      "type": "boolean",
      "title": "Sent"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "target",
    "kind",
    "count",
    "title",
    "receipt",
    "sent"
  ],
  "title": "BulletinPreview"
}
```

## CatalogPage

```json
{
  "properties": {
    "number": {
      "type": "integer",
      "title": "Number"
    },
    "total": {
      "type": "integer",
      "title": "Total"
    },
    "rows": {
      "items": {
        "$ref": "#/components/schemas/DocumentSummary"
      },
      "type": "array",
      "title": "Rows"
    },
    "spaces": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Spaces"
    },
    "work": {
      "type": "boolean",
      "title": "Work"
    },
    "metrics": {
      "type": "boolean",
      "title": "Metrics"
    },
    "permitted": {
      "items": {
        "$ref": "#/components/schemas/PermittedVersion"
      },
      "type": "array",
      "title": "Permitted"
    },
    "pending_total": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Pending Total"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "number",
    "total",
    "rows",
    "spaces",
    "work",
    "metrics",
    "permitted"
  ],
  "title": "CatalogPage"
}
```

## Cell

```json
{
  "properties": {
    "row": {
      "type": "string",
      "pattern": "^[a-zA-Z0-9_-]{1,64}$",
      "title": "Row"
    },
    "column": {
      "type": "string",
      "pattern": "^[a-zA-Z0-9_-]{1,64}$",
      "title": "Column"
    },
    "input": {
      "$ref": "#/components/schemas/Value"
    },
    "formula": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 2000,
          "pattern": "^="
        },
        {
          "type": "null"
        }
      ],
      "title": "Formula"
    },
    "result": {
      "anyOf": [
        {
          "$ref": "#/components/schemas/Value"
        },
        {
          "type": "null"
        }
      ]
    },
    "style": {
      "anyOf": [
        {
          "$ref": "#/components/schemas/Style"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "row",
    "column",
    "input"
  ],
  "title": "Cell"
}
```

## ChangeAudit

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "actor": {
      "type": "string",
      "title": "Actor"
    },
    "time": {
      "type": "string",
      "title": "Time"
    },
    "impact": {
      "$ref": "#/components/schemas/ChangeImpact"
    },
    "command": {
      "$ref": "#/components/schemas/OrganizationChange"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "actor",
    "time",
    "impact",
    "command"
  ],
  "title": "ChangeAudit"
}
```

## ChangeImpact

```json
{
  "properties": {
    "receipt": {
      "type": "string",
      "title": "Receipt"
    },
    "generation": {
      "type": "integer",
      "title": "Generation"
    },
    "groups": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Groups"
    },
    "documents": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Documents"
    },
    "references": {
      "type": "integer",
      "title": "References"
    },
    "sole": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Sole"
    },
    "tickets": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Tickets"
    },
    "pending": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Pending"
    },
    "reviews": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Reviews"
    },
    "grants": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Grants"
    },
    "admin_possible": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Admin Possible"
    },
    "admin_retained": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Admin Retained"
    },
    "basis": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Basis"
    },
    "profile_generation": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Profile Generation"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "receipt",
    "generation",
    "groups",
    "documents",
    "references"
  ],
  "title": "ChangeImpact"
}
```

## Chart

```json
{
  "properties": {
    "id": {
      "type": "string",
      "pattern": "^[a-zA-Z0-9_-]{1,64}$",
      "title": "Id"
    },
    "kind": {
      "type": "string",
      "enum": [
        "bar",
        "line",
        "pie",
        "scatter"
      ],
      "title": "Kind"
    },
    "title": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "title": "Title"
    },
    "source": {
      "anyOf": [
        {
          "$ref": "#/components/schemas/Range"
        },
        {
          "type": "null"
        }
      ]
    },
    "pivot": {
      "anyOf": [
        {
          "type": "string",
          "pattern": "^[a-zA-Z0-9_-]{1,64}$"
        },
        {
          "type": "null"
        }
      ],
      "title": "Pivot"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "id",
    "kind",
    "title"
  ],
  "title": "Chart"
}
```

## Citation

```json
{
  "properties": {
    "document": {
      "type": "string",
      "title": "Document"
    },
    "revision": {
      "type": "string",
      "title": "Revision"
    },
    "number": {
      "type": "integer",
      "title": "Number"
    },
    "title": {
      "type": "string",
      "title": "Title"
    },
    "section": {
      "type": "integer",
      "title": "Section"
    },
    "heading": {
      "type": "string",
      "title": "Heading"
    },
    "text": {
      "type": "string",
      "title": "Text"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "document",
    "revision",
    "number",
    "title",
    "section",
    "heading",
    "text"
  ],
  "title": "Citation"
}
```

## ConfirmChange

```json
{
  "properties": {
    "change": {
      "$ref": "#/components/schemas/OrganizationChange"
    },
    "receipt": {
      "type": "string",
      "pattern": "^[0-9a-f]{64}$",
      "title": "Receipt"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "change",
    "receipt"
  ],
  "title": "ConfirmChange"
}
```

## CoverImage

```json
{
  "properties": {
    "name": {
      "type": "string",
      "title": "Name"
    },
    "media_type": {
      "type": "string",
      "const": "image/png",
      "title": "Media Type"
    },
    "size": {
      "type": "integer",
      "title": "Size"
    },
    "width": {
      "type": "integer",
      "title": "Width"
    },
    "height": {
      "type": "integer",
      "title": "Height"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "name",
    "media_type",
    "size",
    "width",
    "height"
  ],
  "title": "CoverImage"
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
        "minLength": 1,
        "pattern": "\\S",
        "x-strip-whitespace": true
      },
      "type": "array",
      "maxItems": 32,
      "title": "Auto Values",
      "default": []
    },
    "steps": {
      "items": {
        "anyOf": [
          {
            "type": "string",
            "maxLength": 200,
            "minLength": 1,
            "pattern": "\\S",
            "x-strip-whitespace": true
          },
          {
            "$ref": "#/components/schemas/ApprovalStage"
          },
          {
            "type": "string",
            "maxLength": 16384,
            "pattern": "^stage:"
          }
        ]
      },
      "type": "array",
      "maxItems": 32,
      "title": "Steps",
      "default": []
    },
    "access_steps": {
      "items": {
        "anyOf": [
          {
            "type": "string",
            "maxLength": 200,
            "minLength": 1,
            "pattern": "\\S",
            "x-strip-whitespace": true
          },
          {
            "$ref": "#/components/schemas/ApprovalStage"
          },
          {
            "type": "string",
            "maxLength": 16384,
            "pattern": "^stage:"
          }
        ]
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
      "pattern": "\\S",
      "title": "Project",
      "x-strip-whitespace": true
    },
    "viewers": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1,
        "pattern": "\\S",
        "x-strip-whitespace": true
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

## DocumentRecord

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "project": {
      "type": "string",
      "title": "Project"
    },
    "owner": {
      "type": "string",
      "title": "Owner"
    },
    "published": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Published"
    },
    "draft": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Draft"
    },
    "sequence": {
      "type": "integer",
      "title": "Sequence"
    },
    "steps": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Steps"
    },
    "viewers": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Viewers"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "project",
    "owner",
    "published",
    "draft",
    "sequence",
    "steps",
    "viewers"
  ],
  "title": "DocumentRecord"
}
```

## DocumentSummary

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "title": {
      "type": "string",
      "title": "Title"
    },
    "revision": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Revision"
    },
    "metadata": {
      "additionalProperties": {
        "type": "string"
      },
      "type": "object",
      "title": "Metadata"
    },
    "requires_request": {
      "type": "boolean",
      "title": "Requires Request"
    },
    "can_view_metrics": {
      "type": "boolean",
      "title": "Can View Metrics"
    },
    "pending": {
      "type": "boolean",
      "title": "Pending"
    },
    "sequence": {
      "type": "integer",
      "title": "Sequence"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "title",
    "revision",
    "metadata",
    "requires_request",
    "can_view_metrics",
    "pending",
    "sequence"
  ],
  "title": "DocumentSummary"
}
```

## DocumentVersion

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "document": {
      "type": "string",
      "title": "Document"
    },
    "title": {
      "type": "string",
      "title": "Title"
    },
    "author": {
      "type": "string",
      "title": "Author"
    },
    "created": {
      "type": "string",
      "title": "Created"
    },
    "published_on": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Published On"
    },
    "number": {
      "type": "integer",
      "title": "Number"
    },
    "status": {
      "type": "string",
      "title": "Status"
    },
    "sections": {
      "items": {
        "$ref": "#/components/schemas/SectionContent"
      },
      "type": "array",
      "title": "Sections"
    },
    "spreadsheet": {
      "anyOf": [
        {
          "$ref": "#/components/schemas/Workbook"
        },
        {
          "type": "null"
        }
      ]
    },
    "attachments": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Attachments"
    },
    "attachment_details": {
      "items": {
        "$ref": "#/components/schemas/AttachmentDetails"
      },
      "type": "array",
      "title": "Attachment Details"
    },
    "cover": {
      "anyOf": [
        {
          "$ref": "#/components/schemas/CoverImage"
        },
        {
          "type": "null"
        }
      ]
    },
    "metadata": {
      "additionalProperties": {
        "type": "string"
      },
      "type": "object",
      "title": "Metadata"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "document",
    "title",
    "author",
    "created",
    "number",
    "status",
    "sections",
    "attachments",
    "attachment_details",
    "metadata"
  ],
  "title": "DocumentVersion"
}
```

## DraftAttachment

```json
{
  "properties": {
    "name": {
      "type": "string",
      "title": "Name"
    },
    "data": {
      "type": "string",
      "title": "Data"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "name",
    "data"
  ],
  "title": "DraftAttachment"
}
```

## DraftLookup

```json
{
  "properties": {
    "draft": {
      "anyOf": [
        {
          "$ref": "#/components/schemas/SavedDraft"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "draft"
  ],
  "title": "DraftLookup"
}
```

## ErrorDetail

```json
{
  "properties": {
    "detail": {
      "type": "string",
      "title": "Detail"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "detail"
  ],
  "title": "ErrorDetail"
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

## ExportedEvent

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "time": {
      "type": "string",
      "title": "Time"
    },
    "actor": {
      "type": "string",
      "title": "Actor"
    },
    "kind": {
      "type": "string",
      "title": "Kind"
    },
    "document": {
      "type": "string",
      "title": "Document"
    },
    "revision": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Revision"
    },
    "trace": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Trace"
    },
    "reason_recorded": {
      "anyOf": [
        {
          "type": "boolean"
        },
        {
          "type": "null"
        }
      ],
      "title": "Reason Recorded"
    },
    "decision": {
      "anyOf": [
        {
          "$ref": "#/components/schemas/AuditDecision"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "time",
    "actor",
    "kind",
    "document",
    "revision",
    "trace"
  ],
  "title": "ExportedEvent"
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
      "pattern": "\\S",
      "title": "Check",
      "x-strip-whitespace": true
    },
    "document": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "pattern": "\\S",
      "title": "Document",
      "x-strip-whitespace": true
    },
    "revision": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "pattern": "\\S",
      "title": "Revision",
      "x-strip-whitespace": true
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
      "pattern": "\\S",
      "title": "Quote",
      "x-strip-whitespace": true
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

## Favorite

```json
{
  "properties": {
    "favorite": {
      "type": "boolean",
      "title": "Favorite"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "favorite"
  ],
  "title": "Favorite"
}
```

## Feed

```json
{
  "properties": {
    "items": {
      "items": {
        "$ref": "#/components/schemas/Message"
      },
      "type": "array",
      "title": "Items"
    },
    "unread": {
      "type": "integer",
      "title": "Unread"
    },
    "pending": {
      "type": "integer",
      "title": "Pending"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "items",
    "unread",
    "pending"
  ],
  "title": "Feed"
}
```

## FieldDefinition

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "label": {
      "type": "string",
      "title": "Label"
    },
    "visibility": {
      "type": "string",
      "title": "Visibility"
    },
    "generation": {
      "type": "integer",
      "title": "Generation"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "label",
    "visibility",
    "generation"
  ],
  "title": "FieldDefinition"
}
```

## GraphPreviewRoute

```json
{
  "properties": {
    "publication": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Publication"
    },
    "access": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Access"
    },
    "audience": {
      "type": "boolean",
      "title": "Audience"
    },
    "editor": {
      "type": "boolean",
      "title": "Editor"
    },
    "requires_access": {
      "type": "boolean",
      "title": "Requires Access"
    },
    "publication_graph": {
      "items": {
        "$ref": "#/components/schemas/ResolvedStage"
      },
      "type": "array",
      "title": "Publication Graph"
    },
    "access_graph": {
      "items": {
        "$ref": "#/components/schemas/ResolvedStage"
      },
      "type": "array",
      "title": "Access Graph"
    },
    "publication_blocked": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Publication Blocked"
    },
    "access_blocked": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Access Blocked"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "publication",
    "access",
    "audience",
    "editor",
    "requires_access",
    "publication_graph",
    "access_graph",
    "publication_blocked",
    "access_blocked"
  ],
  "title": "GraphPreviewRoute"
}
```

## GraphStageProgress

```json
{
  "properties": {
    "label": {
      "type": "string",
      "title": "Label"
    },
    "status": {
      "type": "string",
      "title": "Status"
    },
    "actor": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Actor"
    },
    "id": {
      "type": "string",
      "title": "Id"
    },
    "after": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "After"
    },
    "can_vote": {
      "type": "boolean",
      "title": "Can Vote"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "label",
    "status",
    "actor",
    "id",
    "after",
    "can_vote"
  ],
  "title": "GraphStageProgress"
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
        "minLength": 1,
        "pattern": "\\S",
        "x-strip-whitespace": true
      },
      "type": "array",
      "maxItems": 32,
      "title": "Auto Values",
      "default": []
    },
    "steps": {
      "items": {
        "anyOf": [
          {
            "type": "string",
            "maxLength": 200,
            "minLength": 1,
            "pattern": "\\S",
            "x-strip-whitespace": true
          },
          {
            "$ref": "#/components/schemas/ApprovalStage"
          },
          {
            "type": "string",
            "maxLength": 16384,
            "pattern": "^stage:"
          }
        ]
      },
      "type": "array",
      "maxItems": 32,
      "title": "Steps",
      "default": []
    },
    "access_steps": {
      "items": {
        "anyOf": [
          {
            "type": "string",
            "maxLength": 200,
            "minLength": 1,
            "pattern": "\\S",
            "x-strip-whitespace": true
          },
          {
            "$ref": "#/components/schemas/ApprovalStage"
          },
          {
            "type": "string",
            "maxLength": 16384,
            "pattern": "^stage:"
          }
        ]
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
    "aliases": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1,
        "pattern": "\\S",
        "x-strip-whitespace": true
      },
      "type": "array",
      "maxItems": 32,
      "title": "Aliases",
      "default": []
    },
    "keywords": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1,
        "pattern": "\\S",
        "x-strip-whitespace": true
      },
      "type": "array",
      "maxItems": 32,
      "title": "Keywords",
      "default": []
    },
    "exclusions": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1,
        "pattern": "\\S",
        "x-strip-whitespace": true
      },
      "type": "array",
      "maxItems": 32,
      "title": "Exclusions",
      "default": []
    },
    "name": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "pattern": "\\S",
      "title": "Name",
      "x-strip-whitespace": true
    },
    "kind": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "pattern": "\\S",
      "title": "Kind",
      "x-strip-whitespace": true
    },
    "parent": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 200,
          "minLength": 1,
          "pattern": "\\S",
          "x-strip-whitespace": true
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
        "minLength": 1,
        "pattern": "\\S",
        "x-strip-whitespace": true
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
        "minLength": 1,
        "pattern": "\\S",
        "x-strip-whitespace": true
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
        "minLength": 1,
        "pattern": "\\S",
        "x-strip-whitespace": true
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

## GroupRecord

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "kind": {
      "type": "string",
      "title": "Kind"
    },
    "name": {
      "type": "string",
      "title": "Name"
    },
    "generation": {
      "type": "integer",
      "title": "Generation"
    },
    "leaders": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Leaders"
    },
    "members": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Members"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "kind",
    "name",
    "generation",
    "leaders",
    "members"
  ],
  "title": "GroupRecord"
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
  "title": "HTTPValidationError",
  "required": [
    "detail"
  ],
  "additionalProperties": false
}
```

## Identity

```json
{
  "properties": {
    "subject": {
      "type": "string",
      "title": "Subject"
    },
    "auditor": {
      "type": "boolean",
      "title": "Auditor"
    },
    "admin": {
      "type": "boolean",
      "title": "Admin"
    },
    "approval_graph_enabled": {
      "anyOf": [
        {
          "type": "boolean"
        },
        {
          "type": "null"
        }
      ],
      "title": "Approval Graph Enabled"
    },
    "native_spreadsheets": {
      "anyOf": [
        {
          "type": "boolean"
        },
        {
          "type": "null"
        }
      ],
      "title": "Native Spreadsheets"
    },
    "catalog_paging": {
      "anyOf": [
        {
          "type": "boolean",
          "const": true
        },
        {
          "type": "null"
        }
      ],
      "title": "Catalog Paging"
    },
    "catalog_views": {
      "anyOf": [
        {
          "type": "boolean",
          "const": true
        },
        {
          "type": "null"
        }
      ],
      "title": "Catalog Views"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "subject",
    "auditor",
    "admin"
  ],
  "title": "Identity"
}
```

## Inquiry

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "reporter": {
      "type": "string",
      "title": "Reporter"
    },
    "time": {
      "type": "string",
      "title": "Time"
    },
    "trace": {
      "type": "string",
      "title": "Trace"
    },
    "status": {
      "type": "string",
      "title": "Status"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "reporter",
    "time",
    "trace",
    "status"
  ],
  "title": "Inquiry"
}
```

## InquiryAction

```json
{
  "if": {
    "properties": {
      "action": {
        "const": "回答"
      }
    },
    "required": [
      "action"
    ]
  },
  "then": {
    "properties": {
      "answer": {
        "type": "string"
      }
    },
    "required": [
      "answer"
    ]
  },
  "else": {
    "properties": {
      "answer": {
        "type": "null"
      }
    }
  },
  "properties": {
    "expected": {
      "type": "integer",
      "title": "Expected"
    },
    "action": {
      "type": "string",
      "enum": [
        "引受",
        "引継",
        "回答",
        "確認"
      ],
      "title": "Action"
    },
    "answer": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 200,
          "minLength": 1,
          "pattern": "\\S",
          "x-strip-whitespace": true
        },
        {
          "type": "null"
        }
      ],
      "title": "Answer"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "expected",
    "action"
  ],
  "title": "InquiryAction"
}
```

## InquiryThread

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "reporter": {
      "type": "string",
      "title": "Reporter"
    },
    "time": {
      "type": "string",
      "title": "Time"
    },
    "trace": {
      "type": "string",
      "title": "Trace"
    },
    "status": {
      "type": "string",
      "title": "Status"
    },
    "generation": {
      "type": "integer",
      "title": "Generation"
    },
    "assignee": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Assignee"
    },
    "answer": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Answer"
    },
    "history": {
      "items": {
        "additionalProperties": {
          "type": "string"
        },
        "type": "object"
      },
      "type": "array",
      "title": "History"
    },
    "actions": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Actions"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "reporter",
    "time",
    "trace",
    "status",
    "generation",
    "assignee",
    "answer",
    "history",
    "actions"
  ],
  "title": "InquiryThread"
}
```

## Invitation

```json
{
  "properties": {
    "email": {
      "type": "string",
      "maxLength": 254,
      "pattern": "^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$",
      "title": "Email",
      "x-strip-whitespace": true
    },
    "name": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "pattern": "\\S",
      "title": "Name",
      "x-strip-whitespace": true
    },
    "display_name": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "pattern": "\\S",
      "title": "Display Name",
      "x-strip-whitespace": true
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "email",
    "name",
    "display_name"
  ],
  "title": "Invitation"
}
```

## Membership

```json
{
  "properties": {
    "subject": {
      "type": "string",
      "title": "Subject"
    },
    "name": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Name"
    },
    "display_name": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Display Name"
    },
    "source": {
      "type": "string",
      "title": "Source"
    },
    "group": {
      "type": "string",
      "title": "Group"
    },
    "membership": {
      "type": "string",
      "title": "Membership"
    },
    "role": {
      "type": "string",
      "title": "Role"
    },
    "status": {
      "type": "string",
      "enum": [
        "有効",
        "利用停止"
      ],
      "title": "Status",
      "default": "有効"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "subject",
    "name",
    "display_name",
    "source",
    "group",
    "membership",
    "role"
  ],
  "title": "Membership"
}
```

## Message

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "kind": {
      "type": "string",
      "title": "Kind"
    },
    "title": {
      "type": "string",
      "title": "Title"
    },
    "action": {
      "type": "boolean",
      "title": "Action"
    },
    "target": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Target"
    },
    "read": {
      "type": "boolean",
      "title": "Read"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "kind",
    "title",
    "action",
    "target",
    "read"
  ],
  "title": "Message"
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
      "pattern": "\\S",
      "title": "Label",
      "x-strip-whitespace": true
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

## Metrics

```json
{
  "properties": {
    "views": {
      "type": "integer",
      "title": "Views"
    },
    "readers": {
      "type": "integer",
      "title": "Readers"
    },
    "citations": {
      "type": "integer",
      "title": "Citations"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "views",
    "readers",
    "citations"
  ],
  "title": "Metrics"
}
```

## NewDocument

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "project": {
      "type": "string",
      "title": "Project"
    },
    "owner": {
      "type": "string",
      "title": "Owner"
    },
    "published": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Published"
    },
    "draft": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Draft"
    },
    "sequence": {
      "type": "integer",
      "title": "Sequence"
    },
    "steps": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Steps"
    },
    "viewers": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Viewers"
    },
    "publication_plan": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Publication Plan"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "project",
    "owner",
    "published",
    "draft",
    "sequence",
    "steps",
    "viewers",
    "publication_plan"
  ],
  "title": "NewDocument"
}
```

## OrganizationChange

```json
{
  "if": {
    "properties": {
      "action": {
        "const": "移管"
      }
    },
    "required": [
      "action"
    ]
  },
  "then": {
    "properties": {
      "parent": {
        "type": "string"
      }
    },
    "required": [
      "parent"
    ]
  },
  "else": {
    "properties": {
      "parent": {
        "type": "null"
      }
    }
  },
  "properties": {
    "action": {
      "type": "string",
      "enum": [
        "移管",
        "削除",
        "付与",
        "剥奪",
        "利用停止"
      ],
      "title": "Action"
    },
    "target": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "pattern": "\\S",
      "title": "Target",
      "x-strip-whitespace": true
    },
    "parent": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 200,
          "minLength": 1,
          "pattern": "\\S",
          "x-strip-whitespace": true
        },
        {
          "type": "null"
        }
      ],
      "title": "Parent"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "action",
    "target"
  ],
  "title": "OrganizationChange"
}
```

## OwnProfile

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "name": {
      "type": "string",
      "title": "Name"
    },
    "display_name": {
      "type": "string",
      "title": "Display Name"
    },
    "generation": {
      "type": "integer",
      "title": "Generation"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "name",
    "display_name",
    "generation"
  ],
  "title": "OwnProfile"
}
```

## OwnProfileContact

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "name": {
      "type": "string",
      "title": "Name"
    },
    "display_name": {
      "type": "string",
      "title": "Display Name"
    },
    "generation": {
      "type": "integer",
      "title": "Generation"
    },
    "contact_status": {
      "anyOf": [
        {
          "type": "string",
          "enum": [
            "確認済み",
            "未確認"
          ]
        },
        {
          "type": "null"
        }
      ],
      "title": "Contact Status"
    },
    "verified_contact": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Verified Contact"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "name",
    "display_name",
    "generation"
  ],
  "title": "OwnProfileContact"
}
```

## PendingRoute

```json
{
  "properties": {
    "steps": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Steps"
    },
    "status": {
      "type": "string",
      "title": "Status"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "steps",
    "status"
  ],
  "title": "PendingRoute"
}
```

## PermittedVersion

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "revision": {
      "type": "string",
      "title": "Revision"
    },
    "project": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Project"
    },
    "metadata": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Metadata"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "revision",
    "project",
    "metadata"
  ],
  "title": "PermittedVersion"
}
```

## PersonalDraft

```json
{
  "properties": {
    "title": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "pattern": "\\S",
      "title": "Title",
      "x-strip-whitespace": true
    },
    "text": {
      "type": "string",
      "maxLength": 50000,
      "minLength": 1,
      "title": "Text"
    },
    "reason": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 200,
          "minLength": 1,
          "pattern": "\\S",
          "x-strip-whitespace": true
        },
        {
          "type": "null"
        }
      ],
      "title": "Reason"
    },
    "expected": {
      "type": "integer",
      "title": "Expected"
    },
    "generation": {
      "type": "integer",
      "title": "Generation"
    },
    "spreadsheet": {
      "anyOf": [
        {
          "$ref": "#/components/schemas/Workbook"
        },
        {
          "type": "null"
        }
      ]
    },
    "attachments": {
      "anyOf": [
        {
          "items": {
            "$ref": "#/components/schemas/Attachment"
          },
          "type": "array",
          "maxItems": 5
        },
        {
          "type": "null"
        }
      ],
      "title": "Attachments"
    },
    "metadata": {
      "anyOf": [
        {
          "items": {
            "type": "string",
            "maxLength": 200,
            "minLength": 1,
            "pattern": "\\S",
            "x-strip-whitespace": true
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
    "cover_attachment": {
      "anyOf": [
        {
          "type": "string",
          "pattern": "^[^/\\\\\\x00-\\x1f]{1,100}$"
        },
        {
          "type": "null"
        }
      ],
      "title": "Cover Attachment"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "title",
    "text",
    "expected",
    "generation"
  ],
  "title": "PersonalDraft",
  "x-files-max-bytes": 1000000,
  "x-text-max-bytes": 50000,
  "x-unique-attachment-names": true
}
```

## Pivot

```json
{
  "properties": {
    "id": {
      "type": "string",
      "pattern": "^[a-zA-Z0-9_-]{1,64}$",
      "title": "Id"
    },
    "source": {
      "$ref": "#/components/schemas/Range"
    },
    "rows": {
      "items": {
        "type": "string",
        "pattern": "^[a-zA-Z0-9_-]{1,64}$"
      },
      "type": "array",
      "maxItems": 100,
      "title": "Rows"
    },
    "columns": {
      "items": {
        "type": "string",
        "pattern": "^[a-zA-Z0-9_-]{1,64}$"
      },
      "type": "array",
      "maxItems": 100,
      "title": "Columns"
    },
    "value_column": {
      "type": "string",
      "pattern": "^[a-zA-Z0-9_-]{1,64}$",
      "title": "Value Column"
    },
    "aggregate": {
      "type": "string",
      "enum": [
        "sum",
        "count",
        "average",
        "min",
        "max"
      ],
      "title": "Aggregate"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "id",
    "source",
    "rows",
    "columns",
    "value_column",
    "aggregate"
  ],
  "title": "Pivot"
}
```

## Placement

```json
{
  "properties": {
    "section": {
      "type": "integer",
      "maximum": 50.0,
      "minimum": 1.0,
      "title": "Section"
    },
    "table": {
      "type": "string",
      "pattern": "^[0-9a-f]{32}/[a-zA-Z0-9_-]{1,64}$",
      "title": "Table"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "section",
    "table"
  ],
  "title": "Placement"
}
```

## Policy

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "steps": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Steps"
    },
    "access_steps": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Access Steps"
    },
    "generation": {
      "type": "integer",
      "title": "Generation"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "steps",
    "access_steps",
    "generation"
  ],
  "title": "Policy"
}
```

## PreviewRoute

```json
{
  "properties": {
    "publication": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Publication"
    },
    "access": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Access"
    },
    "audience": {
      "type": "boolean",
      "title": "Audience"
    },
    "editor": {
      "type": "boolean",
      "title": "Editor"
    },
    "requires_access": {
      "type": "boolean",
      "title": "Requires Access"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "publication",
    "access",
    "audience",
    "editor",
    "requires_access"
  ],
  "title": "PreviewRoute"
}
```

## Profile

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "name": {
      "type": "string",
      "title": "Name"
    },
    "display_name": {
      "type": "string",
      "title": "Display Name"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "name",
    "display_name"
  ],
  "title": "Profile"
}
```

## ProfileUpdate

```json
{
  "properties": {
    "expected": {
      "type": "integer",
      "title": "Expected"
    },
    "name": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "pattern": "\\S",
      "title": "Name",
      "x-strip-whitespace": true
    },
    "display_name": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "pattern": "\\S",
      "title": "Display Name",
      "x-strip-whitespace": true
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "expected",
    "name",
    "display_name"
  ],
  "title": "ProfileUpdate"
}
```

## PublicationControl

```json
{
  "properties": {
    "expected": {
      "type": "integer",
      "title": "Expected"
    },
    "action": {
      "type": "string",
      "enum": [
        "掲載停止",
        "再公開",
        "受付停止",
        "受付再開"
      ],
      "title": "Action"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "expected",
    "action"
  ],
  "title": "PublicationControl"
}
```

## PublishedVersion

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "title": {
      "type": "string",
      "title": "Title"
    },
    "number": {
      "type": "integer",
      "title": "Number"
    },
    "time": {
      "type": "string",
      "title": "Time"
    },
    "current": {
      "type": "boolean",
      "title": "Current"
    },
    "reason": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Reason"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "title",
    "number",
    "time",
    "current",
    "reason"
  ],
  "title": "PublishedVersion"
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
      "pattern": "\\S",
      "title": "Query",
      "x-strip-whitespace": true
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

## Range

```json
{
  "properties": {
    "first_row": {
      "type": "string",
      "pattern": "^[a-zA-Z0-9_-]{1,64}$",
      "title": "First Row"
    },
    "last_row": {
      "type": "string",
      "pattern": "^[a-zA-Z0-9_-]{1,64}$",
      "title": "Last Row"
    },
    "first_column": {
      "type": "string",
      "pattern": "^[a-zA-Z0-9_-]{1,64}$",
      "title": "First Column"
    },
    "last_column": {
      "type": "string",
      "pattern": "^[a-zA-Z0-9_-]{1,64}$",
      "title": "Last Column"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "first_row",
    "last_row",
    "first_column",
    "last_column"
  ],
  "title": "Range"
}
```

## ResolvedStage

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "assignee": {
      "type": "string",
      "title": "Assignee"
    },
    "after": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "After"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "assignee",
    "after"
  ],
  "title": "ResolvedStage"
}
```

## ReviewRecord

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "rule": {
      "type": "string",
      "title": "Rule"
    },
    "reviewer": {
      "type": "string",
      "title": "Reviewer"
    },
    "time": {
      "type": "string",
      "title": "Time"
    },
    "trace": {
      "items": {
        "$ref": "#/components/schemas/ReviewTrace"
      },
      "type": "array",
      "title": "Trace"
    },
    "project": {
      "type": "string",
      "title": "Project"
    },
    "verdict": {
      "type": "string",
      "enum": [
        "OK",
        "NG",
        "根拠不足"
      ],
      "title": "Verdict"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "rule",
    "reviewer",
    "time",
    "trace",
    "project",
    "verdict"
  ],
  "title": "ReviewRecord"
}
```

## ReviewTrace

```json
{
  "properties": {
    "criterion_id": {
      "type": "string",
      "title": "Criterion Id"
    },
    "check": {
      "type": "string",
      "title": "Check"
    },
    "evidence": {
      "anyOf": [
        {
          "additionalProperties": true,
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "title": "Evidence"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "criterion_id",
    "check",
    "evidence"
  ],
  "title": "ReviewTrace"
}
```

## Revision

```json
{
  "properties": {
    "reason": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 200,
          "minLength": 1,
          "pattern": "\\S",
          "x-strip-whitespace": true
        },
        {
          "type": "null"
        }
      ],
      "title": "Reason"
    },
    "metadata": {
      "anyOf": [
        {
          "items": {
            "type": "string",
            "maxLength": 200,
            "minLength": 1,
            "pattern": "\\S",
            "x-strip-whitespace": true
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
      "pattern": "\\S",
      "title": "Title",
      "x-strip-whitespace": true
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
    "expected_route": {
      "anyOf": [
        {
          "items": {
            "anyOf": [
              {
                "type": "string",
                "maxLength": 200,
                "minLength": 1,
                "pattern": "\\S",
                "x-strip-whitespace": true
              },
              {
                "type": "string",
                "maxLength": 16384,
                "pattern": "^plan:"
              }
            ]
          },
          "type": "array",
          "maxItems": 320
        },
        {
          "type": "null"
        }
      ],
      "title": "Expected Route"
    },
    "spreadsheet": {
      "anyOf": [
        {
          "$ref": "#/components/schemas/Workbook"
        },
        {
          "type": "null"
        }
      ]
    },
    "attachments": {
      "items": {
        "$ref": "#/components/schemas/Attachment"
      },
      "type": "array",
      "maxItems": 5,
      "title": "Attachments",
      "default": []
    },
    "cover_attachment": {
      "anyOf": [
        {
          "type": "string",
          "pattern": "^[^/\\\\\\x00-\\x1f]{1,100}$"
        },
        {
          "type": "null"
        }
      ],
      "title": "Cover Attachment",
      "description": "この版の静止PNG添付のファイル名。指定しない場合はカバーを表示しません。"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "title",
    "expected",
    "sections"
  ],
  "title": "Revision",
  "x-files-max-bytes": 1000000,
  "x-text-max-bytes": 50000,
  "x-unique-attachment-names": true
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
        "minLength": 1,
        "pattern": "\\S",
        "x-strip-whitespace": true
      },
      "type": "array",
      "maxItems": 32,
      "title": "Auto Values",
      "default": []
    },
    "steps": {
      "items": {
        "anyOf": [
          {
            "type": "string",
            "maxLength": 200,
            "minLength": 1,
            "pattern": "\\S",
            "x-strip-whitespace": true
          },
          {
            "$ref": "#/components/schemas/ApprovalStage"
          },
          {
            "type": "string",
            "maxLength": 16384,
            "pattern": "^stage:"
          }
        ]
      },
      "type": "array",
      "maxItems": 32,
      "title": "Steps",
      "default": []
    },
    "access_steps": {
      "items": {
        "anyOf": [
          {
            "type": "string",
            "maxLength": 200,
            "minLength": 1,
            "pattern": "\\S",
            "x-strip-whitespace": true
          },
          {
            "$ref": "#/components/schemas/ApprovalStage"
          },
          {
            "type": "string",
            "maxLength": 16384,
            "pattern": "^stage:"
          }
        ]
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
      "pattern": "\\S",
      "title": "Project",
      "x-strip-whitespace": true
    },
    "title": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "pattern": "\\S",
      "title": "Title",
      "x-strip-whitespace": true
    },
    "checks": {
      "items": {
        "type": "string",
        "maxLength": 200,
        "minLength": 1,
        "pattern": "\\S",
        "x-strip-whitespace": true
      },
      "type": "array",
      "maxItems": 24,
      "minItems": 1,
      "uniqueItems": true,
      "title": "Checks",
      "x-distinct-after-strip": true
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

## RuleRecord

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "project": {
      "type": "string",
      "title": "Project"
    },
    "title": {
      "type": "string",
      "title": "Title"
    },
    "checks": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Checks"
    },
    "author": {
      "type": "string",
      "title": "Author"
    },
    "approved_by": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Approved By"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "project",
    "title",
    "checks",
    "author",
    "approved_by"
  ],
  "title": "RuleRecord"
}
```

## SavedDraft

```json
{
  "properties": {
    "title": {
      "type": "string",
      "title": "Title"
    },
    "text": {
      "type": "string",
      "title": "Text"
    },
    "reason": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Reason"
    },
    "expected": {
      "type": "integer",
      "title": "Expected"
    },
    "generation": {
      "type": "integer",
      "title": "Generation"
    },
    "attachments": {
      "items": {
        "$ref": "#/components/schemas/DraftAttachment"
      },
      "type": "array",
      "title": "Attachments",
      "default": []
    },
    "metadata": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Metadata"
    },
    "cover_attachment": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Cover Attachment"
    },
    "spreadsheet": {
      "anyOf": [
        {
          "$ref": "#/components/schemas/Workbook"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "title",
    "text",
    "reason",
    "expected",
    "generation"
  ],
  "title": "SavedDraft"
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
      "pattern": "\\S",
      "title": "Heading",
      "x-strip-whitespace": true
    },
    "text": {
      "type": "string",
      "maxLength": 8000,
      "minLength": 0,
      "title": "Text",
      "x-strip-whitespace": true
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

## SectionContent

```json
{
  "properties": {
    "heading": {
      "type": "string",
      "title": "Heading"
    },
    "text": {
      "type": "string",
      "title": "Text"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "heading",
    "text"
  ],
  "title": "SectionContent"
}
```

## Sheet

```json
{
  "properties": {
    "id": {
      "type": "string",
      "pattern": "^[a-zA-Z0-9_-]{1,64}$",
      "title": "Id"
    },
    "name": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "title": "Name"
    },
    "rows": {
      "items": {
        "$ref": "#/components/schemas/Axis"
      },
      "type": "array",
      "maxItems": 1000,
      "minItems": 1,
      "title": "Rows"
    },
    "columns": {
      "items": {
        "$ref": "#/components/schemas/Axis"
      },
      "type": "array",
      "maxItems": 100,
      "minItems": 1,
      "title": "Columns"
    },
    "cells": {
      "items": {
        "$ref": "#/components/schemas/Cell"
      },
      "type": "array",
      "maxItems": 5000,
      "title": "Cells"
    },
    "merges": {
      "items": {
        "$ref": "#/components/schemas/Range"
      },
      "type": "array",
      "maxItems": 100,
      "title": "Merges"
    },
    "pivots": {
      "items": {
        "$ref": "#/components/schemas/Pivot"
      },
      "type": "array",
      "maxItems": 20,
      "title": "Pivots"
    },
    "charts": {
      "items": {
        "$ref": "#/components/schemas/Chart"
      },
      "type": "array",
      "maxItems": 20,
      "title": "Charts"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "id",
    "name",
    "rows",
    "columns",
    "cells"
  ],
  "title": "Sheet"
}
```

## ShelfChange

```json
{
  "properties": {
    "action": {
      "type": "string",
      "enum": [
        "追加",
        "解除",
        "履歴から削除"
      ],
      "title": "Action"
    },
    "revision": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "pattern": "\\S",
      "title": "Revision",
      "x-strip-whitespace": true
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "action",
    "revision"
  ],
  "title": "ShelfChange"
}
```

## Stage

```json
{
  "properties": {
    "label": {
      "type": "string",
      "title": "Label"
    },
    "status": {
      "type": "string",
      "title": "Status"
    },
    "actor": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Actor"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "label",
    "status",
    "actor"
  ],
  "title": "Stage"
}
```

## Style

```json
{
  "properties": {
    "number_format": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 200
        },
        {
          "type": "null"
        }
      ],
      "title": "Number Format"
    },
    "alignment": {
      "anyOf": [
        {
          "type": "string",
          "enum": [
            "left",
            "center",
            "right"
          ]
        },
        {
          "type": "null"
        }
      ],
      "title": "Alignment"
    },
    "background": {
      "anyOf": [
        {
          "type": "string",
          "pattern": "^#[0-9a-fA-F]{6}$"
        },
        {
          "type": "null"
        }
      ],
      "title": "Background"
    },
    "foreground": {
      "anyOf": [
        {
          "type": "string",
          "pattern": "^#[0-9a-fA-F]{6}$"
        },
        {
          "type": "null"
        }
      ],
      "title": "Foreground"
    },
    "bold": {
      "type": "boolean",
      "title": "Bold",
      "default": false
    },
    "borders": {
      "additionalProperties": {
        "$ref": "#/components/schemas/Border"
      },
      "propertyNames": {
        "enum": [
          "top",
          "right",
          "bottom",
          "left"
        ]
      },
      "type": "object",
      "title": "Borders"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "title": "Style"
}
```

## Table

```json
{
  "properties": {
    "id": {
      "type": "string",
      "pattern": "^[0-9a-f]{32}/[a-zA-Z0-9_-]{1,64}$",
      "title": "Id"
    },
    "name": {
      "type": "string",
      "maxLength": 200,
      "minLength": 1,
      "title": "Name"
    },
    "sheets": {
      "items": {
        "$ref": "#/components/schemas/Sheet"
      },
      "type": "array",
      "maxItems": 10,
      "minItems": 1,
      "title": "Sheets"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "id",
    "name",
    "sheets"
  ],
  "title": "Table"
}
```

## Usage

```json
{
  "properties": {
    "views": {
      "type": "integer",
      "title": "Views"
    },
    "readers": {
      "type": "integer",
      "title": "Readers"
    },
    "citations": {
      "type": "integer",
      "title": "Citations"
    },
    "document": {
      "type": "string",
      "title": "Document"
    },
    "title": {
      "type": "string",
      "title": "Title"
    },
    "audience": {
      "type": "integer",
      "title": "Audience"
    },
    "arrivals": {
      "type": "integer",
      "title": "Arrivals"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "views",
    "readers",
    "citations",
    "document",
    "title",
    "audience",
    "arrivals"
  ],
  "title": "Usage"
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
  "title": "ValidationError",
  "additionalProperties": false
}
```

## Value

```json
{
  "properties": {
    "kind": {
      "type": "string",
      "enum": [
        "blank",
        "text",
        "number",
        "boolean",
        "date",
        "error"
      ],
      "title": "Kind"
    },
    "value": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "integer"
        },
        {
          "type": "number"
        },
        {
          "type": "boolean"
        },
        {
          "type": "null"
        }
      ],
      "title": "Value"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "kind",
    "value"
  ],
  "title": "Value"
}
```

## VisibleGroup

```json
{
  "properties": {
    "id": {
      "type": "string",
      "title": "Id"
    },
    "kind": {
      "type": "string",
      "title": "Kind"
    },
    "name": {
      "type": "string",
      "title": "Name"
    },
    "is_member": {
      "type": "boolean",
      "title": "Is Member"
    },
    "can_list_members": {
      "type": "boolean",
      "title": "Can List Members"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "id",
    "kind",
    "name",
    "is_member",
    "can_list_members"
  ],
  "title": "VisibleGroup"
}
```

## Vote

```json
{
  "properties": {
    "stage_id": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 200,
          "minLength": 1,
          "pattern": "\\S",
          "x-strip-whitespace": true
        },
        {
          "type": "null"
        }
      ],
      "title": "Stage Id"
    },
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
      "pattern": "\\S",
      "title": "Revision",
      "x-strip-whitespace": true
    },
    "accept": {
      "type": "boolean",
      "title": "Accept"
    },
    "reason": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 200,
          "minLength": 1,
          "pattern": "\\S",
          "x-strip-whitespace": true
        },
        {
          "type": "null"
        }
      ],
      "title": "Reason"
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

## Workbook

```json
{
  "properties": {
    "format_version": {
      "type": "integer",
      "maximum": 1.0,
      "minimum": 1.0,
      "title": "Format Version"
    },
    "document": {
      "type": "string",
      "pattern": "^[0-9a-f]{32}$",
      "title": "Document"
    },
    "tables": {
      "items": {
        "$ref": "#/components/schemas/Table"
      },
      "type": "array",
      "maxItems": 20,
      "title": "Tables"
    },
    "placements": {
      "items": {
        "$ref": "#/components/schemas/Placement"
      },
      "type": "array",
      "maxItems": 20,
      "title": "Placements"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "format_version",
    "document",
    "tables",
    "placements"
  ],
  "title": "Workbook"
}
```
