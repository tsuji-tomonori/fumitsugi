# 受入担当者はHTTP・キュー・再送と全配備入口に必須・許可・禁止を割り当て、欠測や余分な読書きを区別できる。

検査項目 `tests/architecture/test_operation_contract.py::test_operation_report`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L152 output["routes"].keys() == routes | {"WORKER cleanup", "WORKER consume"} → dict_keys(['G...KER consume']) == {'GET /api/ac...catalog', ...}
L153 output["handlers"].keys() == HANDLERS.keys() | WORK.keys() → dict_keys(['h...ker.process']) == {'handler.han....notify', ...}
L154 output["handlers"]["packages.backend.src.outbox.dispatch"]["allowed"] == [] → [] == []
L155 output["routes"]["GET /api/me"]["required"] == ["SELECT governance"] → ['SELECT governance'] == ['SELECT governance']
L156 "UPDATE outbox" in output["routes"]["GET /api/me"]["optional"] → 'UPDATE outbox' in ['SELECT outbox', 'UPDATE outbox']
L157 "UPDATE governance" in output["routes"]["GET /api/me"]["prohibited"] → 'UPDATE governance' in ['DELETE access', 'DELETE access-history', 'DELETE audit', 'DELETE audit-export', 'DELETE audit-trace', 'DELETE bulletin', ...]
L158 "DELETE outbox" in output["routes"]["WORKER consume"]["optional"] → 'DELETE outbox' in ['DELETE outbox', 'INSERT index', 'INSERT notice', 'SELECT doc', 'SELECT rev']
L159 output["routes"]["GET /api/documents/{key}"]["rejections"] → {'archive-ordinary-old-denied': ['SELECT doc', 'SELECT governance', 'SELECT group', 'SELECT policy', 'SELECT rev'], 'revoked-read': ['SELECT access', 'SELECT doc', 'SELECT governance', 'SELECT group']}
L160 "実DSQL" in (tmp_path / "operation-contract.md").read_text() → '実DSQL' in '# 操作別の読取・書込・返却\n\n対象版 `bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb`\u3000実行 3\u3000試行 4\n\nHTTP 59 操作、非同期を含む 152 工程、31 種...ackend.src.worker.process` OPS-007\u3000DELETE outbox、INSERT index、INSERT notice、SELECT doc、SELECT outbox、SELECT rev\n'
期待した例外 ValueError → 保存種別と許可項目の分母が異なります。
期待した例外 ValueError → HTTP経路・非同期経路に過不足があります。
期待した例外 ValueError → 非HTTP・配備入口の登録または実行が不足しています。
期待した例外 ValueError → 非HTTPの必須SQL欠落または禁止SQLの発行です。
期待した例外 ValueError → 非HTTPの必須SQL欠落または禁止SQLの発行です。
L173 report.handlers(invalid) == report.handlers(graph) → {'packages.ba...は許可しない'}, ...} == {'packages.ba...は許可しない'}, ...}
期待した例外 ValueError → 操作別CRUDの実測ケースが一致しません。
期待した例外 ValueError → 操作別CRUDの実測に欠落・差し替えがあります。
期待した例外 ValueError → 操作別CRUDの実測に欠落・差し替えがあります。
期待した例外 ValueError → 未登録の読書きまたは確定・拒否区分の不一致です。
期待した例外 ValueError → 成功経路が未観測です。GET /api/metadata
```
