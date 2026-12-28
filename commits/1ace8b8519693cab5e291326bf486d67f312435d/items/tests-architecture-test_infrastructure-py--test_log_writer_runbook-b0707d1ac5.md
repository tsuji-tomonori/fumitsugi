# 型・実装出力式・APIとCDKの受け口を照合し、運用台帳から出力箇所・条件・重要度・対応が漏れない。

検査項目 `tests/architecture/test_infrastructure.py::test_log_writer_runbook`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1186 set(sites) == set(WRITERS) and sum(map(len, sites.values())) == 10 → ({('api.py', '....ASYNC'), ...} == {('api.py', '....ASYNC'), ...}
L1187 {key[2] for key in sites} == {op.value for op in Operation} → {'api', 'inde...'publication'} == {'api', 'inde...'publication'}
L1195 all(f"`{path}:{line}`" in report for line in lines) → True
L1196 all(s in report for s in (function, op, status, condition, level, advice)) → True
L1195 all(f"`{path}:{line}`" in report for line in lines) → True
L1196 all(s in report for s in (function, op, status, condition, level, advice)) → True
L1195 all(f"`{path}:{line}`" in report for line in lines) → True
L1196 all(s in report for s in (function, op, status, condition, level, advice)) → True
L1195 all(f"`{path}:{line}`" in report for line in lines) → True
L1196 all(s in report for s in (function, op, status, condition, level, advice)) → True
L1195 all(f"`{path}:{line}`" in report for line in lines) → True
L1196 all(s in report for s in (function, op, status, condition, level, advice)) → True
L1195 all(f"`{path}:{line}`" in report for line in lines) → True
L1196 all(s in report for s in (function, op, status, condition, level, advice)) → True
L1195 all(f"`{path}:{line}`" in report for line in lines) → True
L1196 all(s in report for s in (function, op, status, condition, level, advice)) → True
L1195 all(f"`{path}:{line}`" in report for line in lines) → True
L1196 all(s in report for s in (function, op, status, condition, level, advice)) → True
L1195 all(f"`{path}:{line}`" in report for line in lines) → True
L1196 all(s in report for s in (function, op, status, condition, level, advice)) → True
L1205 env["FAILURE_LOG_GROUP"] == sub["LogGroupName"] → {'Ref': 'Operations993AC38D'} == {'Ref': 'Operations993AC38D'}
期待した例外 ValueError → 配送関数の通知元グループが購読先と一致しません。
期待した例外 ValueError → 業務ログの障害購読条件が登録と一致しません。
L1224 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 業務ログの障害購読条件が登録と一致しません。
L1224 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 業務ログの障害購読条件が登録と一致しません。
L1224 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
L1229 writer_sites(fixture) == sites → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
期待した例外 ValueError → 業務ログの実出力条件: packages/backend/src/synthetic_untyped.py:2 型付きEvent以外のLambda直接ログ出力
L1235 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 業務ログの実出力箇所と運用台帳が一致しません。
L1247 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 業務ログの実出力箇所と運用台帳が一致しません。
L1247 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 業務ログの実出力箇所と運用台帳が一致しません。
L1247 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 業務ログの実出力条件と運用台帳が一致しません。
L1252 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
L1263 changed != original_source → '"""文書ポータルAPI。\n\n入出力：HTTP要求と認証済み利用者を受け取り、文書や承認の操作結果を返す。\n副作用：更新系の操作は文書・承認状態・監査履歴を保存する。\n"""\n\nimport base64\nimport ...t, context, 500)\n            raise\n        api_result(event, context, result["statusCode"])\n        return result\n' != '"""文書ポータルAPI。\n\n入出力：HTTP要求と認証済み利用者を受け取り、文書や承認の操作結果を返す。\n副作用：更新系の操作は文書・承認状態・監査履歴を保存する。\n"""\n\nimport base64\nimport ...t, context, 500)\n            raise
期待した例外 ValueError → 業務ログの実出力条件と運用台帳が一致しません。
L1267 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
L1263 changed != original_source → '"""AWSリクエストの識別子を使い、業務データを含めずに障害を通知する。"""\n\nimport base64\nimport gzip\nimport hashlib\nimport json\nimport os\nimpor...IDを推定しない。旧グループ化のキーだけを保持する。\n    return category, str(req) if req else None, str(req) if req else None, [safe], False\n' != '"""AWSリクエストの識別子を使い、業務データを含めずに障害を通知する。"""\n\nimport base64\nimport gzip\nimport hashlib\nimport json\nimport os\nimpor...IDを推定しない。旧グループ化のキーだけを保持する。\n    ret
期待した例外 ValueError → 業務ログの実出力条件と運用台帳が一致しません。
L1267 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
L1263 changed != original_source → '"""API・公開・索引で共有する、業務データを含まないログ項目と相関ID。"""\n\nimport hashlib\nimport json\nimport logging\nfrom contextlib import cont... }\n        )\n    )\n    logging.getLogger(__name__).log(logging.INFO, record.model_dump_json())\n    return record\n' != '"""API・公開・索引で共有する、業務データを含まないログ項目と相関ID。"""\n\nimport hashlib\nimport json\nimport logging\nfrom contextlib import cont...tLogger(__name__).log(logging.ERROR
期待した例外 ValueError → 業務ログの実出力条件: packages/backend/src/event_log.py:132 型付きEvent以外のLambda直接ログ出力
L1267 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
L1263 changed != original_source → '"""確定した公開版だけを索引キューへ送る。"""\n\nimport os\nimport time\n\nfrom packages.backend.src.event_log import Failure, Operation,...now + 300})\n        dispatch([job])\n    except Exception:\n        emit(Operation.PUBLICATION, 503, Failure.ASYNC)\n' != '"""確定した公開版だけを索引キューへ送る。"""\n\nimport os\nimport time\n\nfrom packages.backend.src.event_log import Failure, Operation,...now + 300})\n        dispatch([job]
期待した例外 ValueError → 業務ログの実出力条件と運用台帳が一致しません。
L1267 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → AWS実行ログ専用の業務関数が障害通知対象から外れています。
L1280 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → AWS実行ログ専用の業務関数が障害通知対象から外れています。
L1280 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → AWS実行ログ専用の業務関数が障害通知対象から外れています。
L1280 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
L1283 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
```
