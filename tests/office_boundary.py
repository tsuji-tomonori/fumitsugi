"""取込と保存の上限値で、直前・一致・超過の合成データを個別に作る。"""

import json
import sys
from datetime import UTC, datetime
from io import BytesIO
from pathlib import Path
from time import monotonic
from zipfile import ZIP_DEFLATED, ZipFile

from packages.model.src import office_package as opc
from packages.model.src.office_create import address, document, workbook
from packages.model.src.office_workspace import excerpts, opened
from tests.office_fixtures import modify, package


def zip_with(raw, *, compressed=True):
    data = BytesIO()
    with ZipFile(data, "w", compression=ZIP_DEFLATED if compressed else 0, compresslevel=6) as z:
        z.writestr("a", raw)
    return data.getvalue()


def matrix(length, formulas):
    roots = []
    for i in range(0, length, 100):
        r = i // 100 + 1
        value = "<f>1</f>" if formulas else "<v>1</v>"
        cells = "".join(f'<c r="{address(r, j + 1)}">{value}</c>' for j in range(min(100, length - i)))
        roots.append(f'<row r="{r}">{cells}</row>')
    data = "<sheetData>" + "".join(roots) + "</sheetData>"
    return modify(workbook({"明細": []}), "xl/worksheets/sheet1.xml", b"<sheetData/>", data.encode())


def check(limit, n):
    if limit == "bytes":
        raw = zip_with(b"z" * (n - len(zip_with(b"", compressed=False))), compressed=False)
        assert len(raw) == n
        opc.unpack(raw, monotonic())
    elif limit == "expanded":
        from hashlib import shake_256

        block = shake_256(b"synthetic").digest(2048) * (n // 2048 + 1)
        opc.unpack(zip_with(block[:n]), monotonic())
    elif limit == "parts":
        opc.unpack(package({str(i): b"" for i in range(n)}), monotonic())
    elif limit == "ratio":
        import zlib

        size = next(k for k in range(1, 500) if len(zlib.compress(b"x" * (k * n), level=6, wbits=-15)) == k)
        opc.unpack(zip_with(b"x" * (n * size)), monotonic())
    elif limit == "depth":
        opc.parse(b"<x>" * n + b"</x>" * n, monotonic(), opc.LIMITS["nodes"])
    elif limit == "nodes":
        opc.parse(b"<x>" + b"<y/>" * (n - 1) + b"</x>", monotonic(), opc.LIMITS["nodes"])
    elif limit == "sheets":
        assert len(opened(workbook({str(i): [] for i in range(n)}), "xlsx").sheets) == n
    elif limit in {"cells", "formulas"}:
        model = opened(matrix(n, limit == "formulas"), "xlsx")
        assert len(getattr(model, limit)) == n
    elif limit == "paragraphs":
        assert len(opened(document([(0, str(i)) for i in range(n)]), "docx").lines) == n
    elif limit == "output":
        result = excerpts(["x" * 8000] * (n // 8000) + ["x" * (n % 8000)], "対象")
        assert sum(len(t["text"].encode()) for t in result) == n
    else:
        raise ValueError("未定義の境界です。")


def probe():
    results = {}
    for limit, maximum in opc.LIMITS.items():
        if limit == "seconds":
            continue
        values = []
        for count in (maximum - 1, maximum, maximum + 1):
            start = monotonic()
            try:
                check(limit, count)
                status = "許可"
            except ValueError as exc:
                status = str(exc)
            values.append({"count": count, "result": status, "ms": round((monotonic() - start) * 1000, 3)})
        results[limit] = values
        print(limit, [v["result"] for v in values], flush=True)
    return {"utc": datetime.now(UTC).isoformat(), "tests": results}


if __name__ == "__main__":
    Path(sys.argv[1]).write_text(json.dumps(probe(), ensure_ascii=False, indent=2) + "\n")
