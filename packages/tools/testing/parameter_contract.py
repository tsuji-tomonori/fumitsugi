"""OpenAPIの制約付きURL入力と、拒否する境界を対応付ける。"""

from typing import NamedTuple


class Parameter(NamedTuple):
    method: str
    path: str
    location: str
    name: str
    schema: dict
    required: bool
    failures: tuple
    failure_locations: tuple[tuple[int, ...], ...] = ()

    def location_for(self, index):
        suffix = self.failure_locations[index] if self.failure_locations else ()
        return [self.location, self.name, *suffix]

    @property
    def keys(self):
        return tuple(f"{self.method}-{self.path}-{self.name}-{i}" for i in range(len(self.failures)))


DOCUMENT = "/api/documents/{key}"
ATTACHMENT = DOCUMENT + "/attachments/{name}"
ACTIVITY = "/api/activity/{trace}"
ROSTER = "/api/groups/{key}/members"
METADATA = "/api/metadata/{key}"
EXPORT = "/api/audit-export"
AUDIT_RECORDS = "/api/audit-records"


def query(method, path, name, schema, failures, *, required=False, failure_locations=()):
    return Parameter(method, path, "query", name, schema, required, tuple(failures), failure_locations)


def optional(schema):
    return {"anyOf": [schema, {"type": "null"}]}


LIMIT = optional({"type": "integer", "minimum": 1, "maximum": 100})
LIMIT_ERRORS = (("0", "greater_than_equal"), ("101", "less_than_equal"), ("one", "int_parsing"))
BOOLEAN_ERRORS = (("invalid", "bool_parsing"),)
REVISION = optional({"type": "string", "pattern": "^[0-9a-f]{32}$"})
REVISION_ERRORS = (("a" * 31, "string_pattern_mismatch"), ("A" * 32, "string_pattern_mismatch"))
DAY = optional({"type": "string", "format": "date"})
DAY_ERRORS = (("2026-02-30", "date_from_datetime_parsing"),)
UUID = {"type": "string", "format": "uuid"}
UUID_ERRORS = (("invalid", "uuid_parsing"),)
SCOPE = {"type": "string", "enum": ["self", "organization"]}

PARAMETERS = (
    Parameter(
        "GET",
        DOCUMENT + "/versions/{revision}",
        "path",
        "revision",
        {"type": "string", "pattern": "^[0-9a-f]{32}$"},
        True,
        REVISION_ERRORS,
    ),
    Parameter(
        "PUT",
        METADATA,
        "path",
        "key",
        {"type": "string", "pattern": "^(部署|プロジェクト|[a-z][a-z0-9-]{0,62})$"},
        True,
        (("A", "string_pattern_mismatch"), ("a" * 64, "string_pattern_mismatch")),
    ),
    *(query("GET", route, "limit", LIMIT, LIMIT_ERRORS) for route in (ROSTER, "/api/documents", "/api/notices")),
    query("GET", ROSTER, "offset", {"type": "integer", "minimum": 0}, (("-1", "greater_than_equal"),)),
    query("GET", "/api/me", "catalog", {"type": "boolean"}, BOOLEAN_ERRORS),
    query("GET", "/api/profile", "contact", {"type": "boolean"}, BOOLEAN_ERRORS),
    query("GET", "/api/documents", "document", REVISION, REVISION_ERRORS),
    query(
        "GET",
        "/api/catalog",
        "number",
        {"type": "integer", "minimum": 0, "maximum": 99999999},
        (("-1", "greater_than_equal"), ("100000000", "less_than_equal"), ("one", "int_parsing")),
    ),
    query(
        "GET",
        "/api/catalog",
        "view",
        {"type": "string", "enum": ["public", "workspace", "metrics"]},
        (("unknown", "literal_error"),),
    ),
    query(
        "GET",
        "/api/catalog",
        "references",
        optional({"type": "array", "items": {"type": "string", "pattern": "^[0-9a-f]{32}$"}, "maxItems": 200}),
        ((["a" * 31], "string_pattern_mismatch"), (["a" * 32] * 201, "too_long")),
        failure_locations=((0,), ()),
    ),
    *(
        query("GET", route, "workspace", {"type": "boolean"}, BOOLEAN_ERRORS)
        for route in ("/api/documents", DOCUMENT, ATTACHMENT)
    ),
    query(
        "GET",
        "/api/shelf",
        "kind",
        {"type": "string", "enum": ["最近", "お気に入り"]},
        ((None, "missing"), ("invalid", "literal_error")),
        required=True,
    ),
    *(query("GET", route, "revision", REVISION, REVISION_ERRORS) for route in (DOCUMENT, ATTACHMENT)),
    query(
        "GET", DOCUMENT, "source", optional({"type": "string", "const": "検索"}), (("invalid", "literal_error"),)
    ),
    query(
        "GET",
        ATTACHMENT,
        "purpose",
        {"type": "string", "enum": ["download", "cover"]},
        (("invalid", "literal_error"),),
    ),
    *(
        query(method, route, field, DAY, DAY_ERRORS)
        for method, route in (
            ("GET", DOCUMENT + "/metrics"),
            ("GET", DOCUMENT + "/audit"),
            ("GET", "/api/usage"),
            ("GET", AUDIT_RECORDS),
            ("POST", EXPORT),
        )
        for field in ("start", "end")
    ),
    query("GET", DOCUMENT + "/metrics", "by_group", {"type": "boolean"}, BOOLEAN_ERRORS),
    *(
        query(method, path, "scope", SCOPE, (("invalid", "literal_error"),))
        for method, path in (("GET", "/api/activity"), ("GET", ACTIVITY), ("POST", ACTIVITY + "/inquiries"))
    ),
    *(
        Parameter(method, path, "path", "trace", UUID, True, UUID_ERRORS)
        for method, path in (("GET", ACTIVITY), ("POST", ACTIVITY + "/inquiries"))
    ),
    query("POST", EXPORT, "trace", optional(UUID), UUID_ERRORS),
    query("GET", AUDIT_RECORDS, "trace", optional(UUID), UUID_ERRORS),
    *(
        query(
            method,
            route,
            "as_of",
            optional({"type": "string", "format": "date-time"}),
            (("invalid", "datetime_from_date_parsing"),),
        )
        for method, route in (("GET", AUDIT_RECORDS), ("POST", EXPORT))
    ),
    query(
        "GET",
        AUDIT_RECORDS,
        "page",
        {"type": "integer", "minimum": 1},
        (("0", "greater_than_equal"), ("one", "int_parsing")),
    ),
    query("GET", AUDIT_RECORDS, "limit", {"type": "integer", "minimum": 1, "maximum": 100}, LIMIT_ERRORS),
)


def constrained(schema, required, location):
    # 文字列の自由入力とパスの識別子文字列以外は、明示された制約を独立に検査する。
    return (
        schema.get("type") not in ("string", None)
        or bool({"pattern", "format", "enum", "const", "minimum", "maximum"} & schema.keys())
        or any(
            constrained(item, required, location) for item in schema.get("anyOf", ()) if item.get("type") != "null"
        )
        or (required and location == "query")
    )


def inventory(spec):
    actual = {}
    for path, methods in spec["paths"].items():
        for method, operation in methods.items():
            for row in operation.get("parameters", ()):
                if constrained(row["schema"], row["required"], row["in"]):
                    schema = {k: v for k, v in row["schema"].items() if k not in ("title", "default")}
                    actual[(method.upper(), path, row["in"], row["name"])] = (schema, row["required"])
    expected = {(p.method, p.path, p.location, p.name): (p.schema, p.required) for p in PARAMETERS}
    if actual != expected:
        raise ValueError("OpenAPIのURL入力制約と境界検査の差分があります。")
    return {(*p[:2], 422): {key for p2 in PARAMETERS if p2[:2] == p[:2] for key in p2.keys} for p in PARAMETERS}
