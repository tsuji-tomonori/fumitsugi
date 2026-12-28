"""entries の限定した発行文から述語・引数位置・更新式を抽出する。"""

import json
import re

SELECT = "SELECT id,version,payload FROM entries WHERE "
ASSIGN = "UPDATE entries SET version=version+1,payload=? WHERE "
INSERT = "INSERT INTO entries(kind,id,version,payload) VALUES(?,?,1,?)"
DELETE = "DELETE FROM entries WHERE "
FIELDS = {"kind=?": "kind", "id=?": "key", "version=?": "version", "id>?": "cursor"}
SLOTS = {
    "point": ["kind", "key"],
    "candidates": ["kind", "cursor", "groups", "limit"],
    "createEntry": ["kind", "key", "value"],
    "replaceEntry": ["value", "kind", "key", "version"],
    "eraseEntry": ["kind", "key"],
}
FILTERS = {
    "sqlite": "CASE WHEN json_type(payload,'$.viewers')='array' THEN json_array_length(payload,'$.viewers')=0 OR EXISTS (SELECT 1 FROM json_each(payload,'$.viewers') AS viewer WHERE viewer.value IN (SELECT value FROM json_each(?))) ELSE 1 END",
    "postgres": "CASE WHEN jsonb_typeof(payload::jsonb->'viewers')='array' THEN jsonb_array_length(payload::jsonb->'viewers')=0 OR EXISTS (SELECT 1 FROM jsonb_array_elements_text(payload::jsonb->'viewers') AS viewer(value) WHERE viewer.value IN (SELECT jsonb_array_elements_text(?::jsonb))) ELSE TRUE END",
}
PROPS = {
    "kind": "r.kind = kind",
    "key": "r.key = key",
    "version": "r.version = expected",
    "cursor": "cursor < r.key",
}


def schema(sql):
    if (
        " ".join(sql.split())
        != "CREATE TABLE IF NOT EXISTS entries ( kind varchar(32) NOT NULL, id varchar(100) NOT NULL, version bigint NOT NULL, payload text NOT NULL, PRIMARY KEY (kind, id) )"
    ):
        raise ValueError("主キーまたは型・NULL制約の異なるスキーマは未対応です。")
    return {"primary": ["kind", "id"], "non_null": ["kind", "id", "version", "payload"]}


def parse(sql, dialect):
    gate = FILTERS[dialect]
    wrong = "%s" if dialect == "sqlite" else "?"
    if wrong in sql:
        raise ValueError("ドライバーのバインド記号が異なります。")
    text = sql.replace("%s", "?")
    left, right = [], []
    if text == INSERT:
        return dict(name="createEntry", conditions=[], slots=["kind", "key", "value"])
    if text.startswith(ASSIGN):
        name = "replaceEntry"
        condition = text[len(ASSIGN) :]
        left = ["value"]
    elif text.startswith(DELETE):
        name = "eraseEntry"
        condition = text[len(DELETE) :]
    elif text.startswith(SELECT):
        condition = text[len(SELECT) :]
        name = "point"
        if condition.endswith(" ORDER BY id LIMIT ?"):
            name = "candidates"
            right = ["limit"]
            condition = condition.removesuffix(" ORDER BY id LIMIT ?")
            if condition.endswith(" AND " + gate):
                right.insert(0, "groups")
                condition = condition.removesuffix(" AND " + gate)
    else:
        raise ValueError("未対応のSQLです。")
    parts = condition.split(" AND ")
    if not set(parts) <= set(FIELDS) or len(parts) != len(set(parts)):
        raise ValueError("未対応のSQL条件です。")
    fields = [FIELDS[item] for item in parts]

    if not set(fields) <= set(SLOTS[name]):
        raise ValueError("バインド対象が異なります。")
    return dict(name=name, conditions=fields, slots=left + fields + right)


def contract(parsed, bindings):
    name = parsed["name"]
    expected = SLOTS[name]
    clauses = [k for k in expected if k in PROPS and name != "createEntry"]
    if parsed["slots"] != expected or parsed["conditions"] != clauses or len(bindings) != len(expected):
        raise ValueError(f"SQL条件・バインド順・個数が異なります。{name}")
    return dict(zip(parsed["slots"], bindings, strict=True))


def evaluate(plan, bindings, table):
    args = contract(plan, bindings)

    def accepts(row):
        for field in plan["conditions"]:
            if field == "cursor":
                if row["key"] <= args["cursor"]:
                    return False
            elif row[field] != args[field]:
                return False
        if "groups" in args:
            groups = json.loads(args["groups"])
            readers = row["payload"].get("viewers")
            return not isinstance(readers, list) or not readers or any(item in groups for item in readers)
        return True

    op = plan["name"]
    if op == "createEntry":
        if args["value"] is None:
            return dict(status="null", rows=table, count=0)
        if any((r["kind"], r["key"]) == (args["kind"], args["key"]) for r in table):
            return dict(status="duplicate", rows=table, count=0)
        row = dict(kind=args["kind"], key=args["key"], version=1, payload=json.loads(args["value"]))
        return dict(status="ok", rows=ordered([*table, row]), count=1)
    matches = [r for r in table if accepts(r)]
    if op in ("point", "candidates"):
        selection = matches[: args.get("limit")]
        return dict(status="ok", rows=table, count=len(selection), selection=selection)
    if op == "eraseEntry":
        return dict(status="ok", rows=[r for r in table if not accepts(r)], count=len(matches))
    output = [
        r | dict(version=r["version"] + 1, payload=json.loads(args["value"])) if accepts(r) else r for r in table
    ]
    return dict(status="ok" if matches else "conflict", count=len(matches), rows=output)


def ordered(rows):
    return sorted(rows, key=lambda row: (row["kind"], row["key"]))


SIGNATURES = {
    "point": "(rows : Table) (kind key : Nat)",
    "candidates": "(rows : Table) (kind cursor : Nat) (groups : List Nat) (limit : Nat)",
    "createEntry": "(rows : Table) (kind key : Nat) (p : Option Payload)",
    "replaceEntry": "(rows : Table) (kind key expected : Nat) (p : Payload)",
    "eraseEntry": "(rows : Table) (kind key : Nat)",
}


def expression(model):
    name = model["name"]
    if name == "createEntry":
        return """match p with
  | none => ⟨0, rows⟩
  | some payload =>
    if (rows.filter (fun r => decide (r.kind = kind ∧ r.key = key))).isEmpty then
      ⟨1, ⟨kind, key, 1, payload⟩ :: rows⟩
    else ⟨0, rows⟩"""
    test = "decide (" + " ∧ ".join(PROPS[x] for x in model["conditions"]) + ")"
    selected = f"(rows.filter (fun r => {test}))"
    if name == "point":
        return selected
    if name == "candidates":
        readers = (
            """(match r.payload.readers with
      | .members xs => xs.isEmpty || xs.any (fun x => groups.contains x)
      | _ => true)"""
            if "groups" in model["slots"]
            else "true"
        )
        return f"(rows.filter (fun r => {test} && {readers})).take limit"
    if name == "eraseEntry":
        return f"⟨{selected}.length, rows.filter (fun r => !{test})⟩"
    return f"⟨{selected}.length, rows.map (fun r => if {test} then {{r with version := r.version + 1, payload := p}} else r)⟩"


def theorem(model, dialect):
    name = model["name"]
    key = dialect + "_" + name
    sig = SIGNATURES[name]
    args = " ".join(re.findall(r"\b[a-z]+\b", sig))
    return f"""
def query_{key} {sig} : {"Table" if name in ("point", "candidates") else "Effect"} :=
  {expression(model)}
theorem equal_{key} {sig} : query_{key} {args} = {name} {args} := by rfl
#print axioms equal_{key}
"""
