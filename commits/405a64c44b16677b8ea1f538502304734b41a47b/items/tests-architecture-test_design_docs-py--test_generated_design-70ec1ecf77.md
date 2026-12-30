# 仕様の変更がAPI詳細・スキーマ・DB定義・インフラ設定の各資料に反映される。

検査項目 `tests/architecture/test_design_docs.py::test_generated_design`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
L24 "(apis/example.md)" in (tmp_path / "api.md").read_text(encoding="utf-8") → '(apis/example.md)' in '# API一覧\n\n| 操作 | 入出力仕様 |\n| --- | --- |\n| `POST /api/example` | [登録](apis/example.md) |\n'
L26 json.loads(detail.split("```json\n")[1].split("\n```")[0])["responses"]["201"]["description"] == "作成" → '\u4f5c\u6210' == '\u4f5c\u6210'
L27 "## Example" in (tmp_path / "schemas.md").read_text(encoding="utf-8") → '## Example' in '# 入出力スキーマ\n\n## Example\n\n```json\n{\n  "type": "object"\n}\n```\n'
L29 "PRIMARY KEY (kind, id)" in (tmp_path / "database.md").read_text(encoding="utf-8") → 'PRIMARY KEY (kind, id)' in '# データベース定義\n\n```sql\nCREATE TABLE IF NOT EXISTS entries (\n    kind varchar(32) NOT NULL,\n    id varchar(100) NOT N...version bigint NOT NULL,\n    payload text NOT NULL,\n    PRIMARY KEY (kind, id)\n)\n```\n\n[レコード種別ごとの読み書き](crud.md)\n'
L30 "`activity.metrics`" in (tmp_path / "crud.md").read_text(encoding="utf-8") → '`activity.metrics`' in '# レコード種別ごとの読み書き\n\nバックエンドがレコード種別を指定する呼び出し箇所を示す。\n\n| 種別 | 操作 | 呼び出し元 |\n| --- | --- | --- |\n| `access` | 一覧 | `gover...tのモデル検査はCIのquintジョブで実施する。DDL・実HTTP・SQL照合は PUB-035、OPS-006、QA-006 の実行証跡を参照。\n実DSQLの移行実績と全レコードのCRUD実行網羅率はこの資料からは確定しない。\n'
L31 "| `outbox` | 削除 | `worker.process` |" in (tmp_path / "crud.md").read_text(encoding="utf-8") → '| `outbox` | 削除 | `worker.process` |' in '# レコード種別ごとの読み書き\n\nバックエンドがレコード種別を指定する呼び出し箇所を示す。\n\n| 種別 | 操作 | 呼び出し元 |\n| --- | --- | --- |\n| `access` | 一覧 | `gover...tのモデル検査はCIのquintジョブで実施する。DDL・実HTTP・SQL照合は PUB-035、OPS-006、QA-006 の実行証跡を参照。\n実DSQLの移行実績と全レコードのCRUD実行網羅率はこの資料からは確定しない。\n'
L34 physical_schema()[0][-1] == 1 → 1 == 1
L35 physical_schema()[1][-1] == 2 → 2 == 2
L36 ("outbox", "D", "worker.py") in {(r[0], r[1], r[2]) for r in sources()} → ('outbox', 'D', 'worker.py') in {('access', 'C/U', 'governance.py'), ('access', 'D', 'verification_cleanup.py'), ('access', 'R', 'catalog.py'), ('access', 'R', 'governance.py'), ('access', 'R', 'insights.py'), ('access', 'R', 'organization_changes.py'), ...}
L38 {
        ("audit-trace", "C/U", "store.py", "record_audit"),
        ("audit-trace", "D", "store.py", "remove"),
        ("audit-trace", "R", "insights.py", "audit_rows"),
    } <= indexed → {('audit-trace', 'C/U', 'store.py', 'record_audit'), ('audit-trace', 'D', 'store.py', 'remove'), ('audit-trace', 'R', 'insights.py', 'audit_rows')} <= {('access', 'C/U', 'governance.py', 'access_vote'), ('access', 'C/U', 'governance.py', 'request_access'), ('access', '...raw_access'), ('access', 'D', 'verification_cleanup.py', 'cleanup'), ('access', 'R', 'catalog.py', 'window_page'), ...}
L43 "migration" not in formal_references() → 'migration' not in {'office-draft': ('publication.qnt', 'safe', 'officeSnapshotTest', 'tests/test_office_versions.py', 'test_office_457_3...'doc': ('publication.qnt', 'safe', 'interruptionTest', 'tests/test_storage.py', 'test_publication_interruptions'), ...}
L44 "物理表・論理レコードの登録" in (tmp_path / "crud.md").read_text() → '物理表・論理レコードの登録' in '# レコード種別ごとの読み書き\n\nバックエンドがレコード種別を指定する呼び出し箇所を示す。\n\n| 種別 | 操作 | 呼び出し元 |\n| --- | --- | --- |\n| `access` | 一覧 | `gover...tのモデル検査はCIのquintジョブで実施する。DDL・実HTTP・SQL照合は PUB-035、OPS-006、QA-006 の実行証跡を参照。\n実DSQLの移行実績と全レコードのCRUD実行網羅率はこの資料からは確定しない。\n'
L51 receipt(values, node) → ['#### SQLiteの実行SQLと確定行の照合（PUB-035）', 'HTTP経路は実装のFastAPI、キューの配送は合成イベント。SQLiteトレースとStore引数を照合し、別接続で読み取った全行の差分・物理版・版と本文の...| 6 | INSERT audit × 1、INSERT audit-trace × 1、INSERT rev × 1、UPDATE doc × 1、UPDATE group × 1、UPDATE policy × 1 |', ...]
期待した例外 ValueError → 保存先検査証跡が欠落または重複しています。
期待した例外 ValueError → SQLと確定行の照合結果が期待と一致しません。
期待した例外 ValueError → 保存先検査式が未実行です。
L51 receipt(values, node) → ['#### 表計算再送・非同期索引の実SQLと確定行（QA-212）', '下書きHTTPの同一再送・拒否、実ワーカーの破損検出・通知SQL直後の中断・再配送・重複を独立SQLiteで観測。', 'ワーカーの200/500はHTTPで...件という区分。', '対象キーの物理版差分・確定原本を照合し、破損は読取り境界で注入して原本を書き換えない。実DSQL・SQSは未実行。', '', '| 工程 | 結果 | 確定 | 確定行差分 | 実行した更新SQL |', ...]
期待した例外 ValueError → 保存先検査証跡が欠落または重複しています。
期待した例外 ValueError → SQLと確定行の照合結果が期待と一致しません。
期待した例外 ValueError → 保存先検査式が未実行です。
L51 receipt(values, node) → ['#### 移行の検査（OPS-006）', '合成SQLiteでDDLを適用。DSQLロールと権限付与はスタブ。途中停止後に再適用した。', '- DDL：2 回、ロール作成：1 回、権限対象：2 件', '- 失敗を検出し再試行で付与成功。既存行・物理版・内容の維持：1 件']
期待した例外 ValueError → 保存先検査証跡が欠落または重複しています。
期待した例外 ValueError → SQLと確定行の照合結果が期待と一致しません。
期待した例外 ValueError → 保存先検査式が未実行です。
L51 receipt(values, node) → ['#### 公開履歴の再認可と保存先（QA-148）', '実HTTP・別接続の合成SQLite。固定旧版の原本を読み終えた時点で、別の許可されたHTTPが編集資格を更新する。', '- 正常HTTP 200：読取り再開 1 回、確定...外部の組織変更 1 行後に旧版取得 HTTP 403：拒否側の確定差分 0 行、ROLLBACK 2 回。', '- 旧版・現行版の原本を変更せず、拒否側の新規監査なし。実DSQLの並行性や最終認可後の競合を一般証明するものではない。']
期待した例外 ValueError → 保存先検査証跡が欠落または重複しています。
期待した例外 ValueError → SQLと確定行の照合結果が期待と一致しません。
期待した例外 ValueError → 保存先検査式が未実行です。
L59 native_operation("INSERT INTO entries(kind,id,version,payload) VALUES('doc','key',1,'a''b')") == insert → ('INSERT', 'doc', 'key') == ('INSERT', 'doc', 'key')
L60 native_operation("UPDATE unrelated SET version=1") == ("UNREGISTERED", None, None) → ('UNREGISTERED', None, None) == ('UNREGISTERED', None, None)
L62 checked([insert], [insert, ("COMMIT", None, None)], {}, committed, set(committed))["changed"] == 1 → 1 == 1
期待した例外 ValueError → 実行したSQLite SQLと共通Storeの観測が一致しません。
期待した例外 ValueError → 許可した更新行と実測の差分またはSQL対象が一致しません。
期待した例外 ValueError → 拒否・障害時に確定行が変わりました。
L79 count == 1 → 1 == 1
期待した例外 ValueError → レコード種別が未登録です。unregistered
期待した例外 ValueError → SQLまたは動的種別の登録が不一致です。set() {('worker.py', 'migrate', 'SCHEMA'), ('worker.py', 'migrate', "'DROP TABLE entries'")} set()
期待した例外 ValueError → レコード種別が未登録です。unregistered
期待した例外 ValueError → SQLまたは動的種別の登録が不一致です。set() set() {('indexed_audit', 'TRACE_RANGE'), ('indexed_audit', 'AUDIT_RANGE')}
L99 changed != original → '"""配備検証の利用者・所有者・閲覧範囲を照合し、その実行の合成データを片付ける。"""\n\nimport hashlib\nimport os\nimport re\n\nimport boto3\nfrom botocore.c...native=native\n        )\n    return {"removed": True, "native_revisions": receipt} if native else {"removed": True}\n' != '"""配備検証の利用者・所有者・閲覧範囲を照合し、その実行の合成データを片付ける。"""\n\nimport hashlib\nimport os\nimport re\n\nimport boto3\nfrom botocore.c...native=native\n        )\n    retur
期待した例外 ValueError → 動的レコードのループが登録と異なります。cleanup
期待した例外 ValueError → 共通Store外のSQL呼出しが未登録です。
期待した例外 ValueError → 動的レコード種別が未登録です。('activity.py', 'surprise', 'get')
期待した例外 ValueError → 保存先の別名が未登録です。activity.py:217
期待した例外 ValueError → 保存先の反射呼出しが未登録です。activity.py:217
期待した例外 ValueError → 保存先の読取り・SQL呼出しが未登録です。activity.py:217
L121 changed != original → '"""本人・組織の監査を現在の権限で投影し、問い合わせには要求IDだけを引き渡す。"""\n\nimport hashlib\nimport hmac\nimport os\nfrom datetime import date, da...),\n                    }\n                )\n        return result | {"by_group": by_department}\n    return result\n' != '"""本人・組織の監査を現在の権限で投影し、問い合わせには要求IDだけを引き渡す。"""\n\nimport hashlib\nimport hmac\nimport os\nfrom datetime import date, da...),\n                    }\n        
期待した例外 ValueError → 個人別の動的レコード種別が登録と異なります。
L129 changed != original → '"""本人と分類項目のHTTP操作。"""\n\nimport os\nfrom typing import Annotated\n\nfrom fastapi import FastAPI, Path, Request\nfrom ...data,\n        methods=["PUT"],\n        response_model=gov_out.FieldDefinition,\n        responses=CONFLICT,\n    )\n' != '"""本人と分類項目のHTTP操作。"""\n\nimport os\nfrom typing import Annotated\n\nfrom fastapi import FastAPI, Path, Request\nfrom ...data,\n        methods=["PUT"],\n  
期待した例外 ValueError → 設定の動的レコード種別が登録と異なります。
L134 sources(tmp_path) == sources() → [('access', '...efetch'), ...] == [('access', '...efetch'), ...]
L137 invalid != inventory.SCHEMA → '\nCREATE TABLE IF NOT EXISTS entries (\n    kind varchar(32) NOT NULL,\n    id varchar(100) NOT NULL,\n    version bigint NOT NULL,\n    payload text NOT NULL,\n    PRIMARY KEY (id)\n)\n' != '\nCREATE TABLE IF NOT EXISTS entries (\n    kind varchar(32) NOT NULL,\n    id varchar(100) NOT NULL,\n    version bigint NOT NULL,\n    payload text NOT NULL,\n    PRIMARY KEY (kind, id)\n)\n'
期待した例外 ValueError → 物理表の定義か主キーが登録と異なります。
期待した例外 ValueError → レコード台帳に実装のない参照または未登録の種別があります。
L149 formal_references(tmp_path) == inventory.FORMAL → {'office-draf...ptions'), ...} == {'office-draf...ptions'), ...}
L154 changed != original → '// 文書の公開・改訂と段階承認\nmodule publication {\n  var state: { paused: bool, published: int, draft: int, next: int, votes: in...cesVotesTest = init.then(save(2)).then(approve).then(save(2))\n    .expect(state.votes == 0 and state.draft == 2)\n}\n' != '// 文書の公開・改訂と段階承認\nmodule publication {\n  var state: { paused: bool, published: int, draft: int, next: int, votes: in...cesVotesTest = init.then(save(2)).t
期待した例外 ValueError → 形式検査の参照が存在しません。publication.qnt
L154 changed != original → '// 文書の公開・改訂と段階承認\nmodule publication {\n  var state: { paused: bool, published: int, draft: int, next: int, votes: in...cesVotesTest = init.then(save(2)).then(approve).then(save(2))\n    .expect(state.votes == 0 and state.draft == 2)\n}\n' != '// 文書の公開・改訂と段階承認\nmodule publication {\n  var state: { paused: bool, published: int, draft: int, next: int, votes: in...cesVotesTest = init.then(save(2)).t
期待した例外 ValueError → 形式検査の参照が存在しません。publication.qnt
期待した例外 ValueError → 実装検査の関数か検査式がありません。test_publication_interruptions
期待した例外 ValueError → 形式対応の範囲と未登録種別の理由が不一致です。
L169 formal_references(tmp_path) == inventory.FORMAL → {'office-draf...ptions'), ...} == {'office-draf...ptions'), ...}
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_generated_design0/tests/formal/publication.qnt'
L176 '"Timeout": 45' in (tmp_path / "infrastructure.md").read_text(encoding="utf-8") → '"Timeout": 45' in '# AWS構成\n\n| 論理ID | リソース種別 |\n| --- | --- |\n| `Worker` | `AWS::Lambda::Function` |\n\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|種...メモリ・タイムアウト・保持期間などは配備設定で、運用実績やアカウント割当を意味しません。管理タグは構成要素の一覧で確認します。\n\n### Worker\n\n```json\n{\n  "Timeout": 45\n}\n```\n'
````
