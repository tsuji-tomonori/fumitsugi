"""形式対象の条件をモデル・実装観測へ結び、仕様だけの更新を検出する。"""

import ast
from pathlib import Path

BINDINGS = {
    "QA-552": ("tests/formal/proofs/SqlSpec.lean", "packages/tools/testing/sql_replay.py"),
    "QA-553": ("tests/formal/proofs/SqlSpec.lean", "packages/tools/testing/sql_meaning.py"),
    "QA-554": ("tests/formal/proofs/SqlSpec.lean", "packages/tools/ci/sql_proofs.py"),
    "QA-549": ("tests/formal/proofs/Contracts.lean", "tests/formal/proofs/SqlSpec.lean"),
    "QA-550": ("tests/formal/proofs/Audit.lean", "tests/formal/proofs/Proofs.lean"),
    "QA-551": ("packages/tools/ci/lean_proofs.py",),
    "QA-545": (
        "tests/formal/access.qnt",
        "tests/formal/admin.qnt",
        "tests/formal/approval_graph.qnt",
        "tests/formal/approval_graph_layers.qnt",
        "tests/formal/decision_race.qnt",
        "tests/formal/document_authorization.qnt",
        "tests/formal/publication.qnt",
        "tests/formal/storage_governance.qnt",
        "tests/formal/storage_records.qnt",
        "tests/formal/suspension.qnt",
    ),
    "QA-548": (
        "tests/formal/access.qnt",
        "tests/formal/decision_race.qnt",
        "tests/formal/publication.qnt",
        "packages/tools/ci/finite_traces.py",
    ),
    "QA-139": ("tests/formal/storage_governance.qnt",),
    "QA-210": ("tests/formal/approval_graph_layers.qnt",),
    "QA-136": ("tests/formal/storage_records.qnt",),
    "PUB-051": ("tests/formal/approval_graph.qnt",),
    "ACCESS-045": ("tests/formal/approval_graph.qnt",),
    "ACCESS-047": ("tests/formal/suspension.qnt", "tests/formal/approval_graph.qnt", "tests/formal/admin.qnt"),
    "PUB-038": ("tests/formal/publication.qnt",),
    "PUB-463": ("tests/formal/publication.qnt",),
    "PUB-470": ("tests/formal/publication.qnt",),
    "PUB-471": ("tests/formal/publication.qnt",),
    "PUB-472": ("tests/formal/publication.qnt",),
    "ACCESS-042": ("tests/formal/access.qnt",),
    "PUB-037": ("tests/formal/publication.qnt", "packages/tools/testing/interruptions.py"),
    "PUB-001": ("tests/formal/publication.qnt", "packages/tools/testing/publication_replay.py"),
    "PUB-006": ("tests/formal/publication.qnt", "packages/tools/testing/publication_replay.py"),
    "ACCESS-030": ("tests/formal/document_authorization.qnt", "packages/tools/testing/authorization_cases.py"),
    "ACCESS-031": ("tests/formal/document_authorization.qnt", "packages/tools/testing/authorization_cases.py"),
    "ACCESS-028": ("tests/formal/admin.qnt",),
    "ACCESS-014": ("tests/formal/access.qnt",),
    "KNOW-004": ("tests/formal/Decision.lean", "packages/tools/testing/compare_lean.py"),
    "KNOW-007": ("tests/formal/Decision.lean", "packages/tools/testing/compare_lean.py"),
}


def observation(source, test):
    for node in ast.parse(source).body:
        if isinstance(node, ast.FunctionDef) and node.name == test:
            return ast.dump(ast.Module(body=node.body[1:], type_ignores=[]))
    raise ValueError(f"形式対象の観測がありません: {test}")


def verify(records, current, previous, changed, read_old):
    by_test = {path.split("::")[-1]: path for path in current}
    for cid, sources in BINDINGS.items():
        test = records[cid.split("-")[0]]["conditions"][cid]
        node = by_test[test]
        path = Path(node.split("::")[0])
        if not all(Path(source).is_file() for source in sources):
            raise ValueError(f"形式対象の参照先がありません: {cid}")
        if node in previous and current[node] != previous[node] and not changed.intersection(sources):
            if observation(path.read_text(), test) == observation(read_old(path), test):
                raise ValueError(f"受入変更に対応するモデル・実装観測の変更がありません: {cid}")
