# 主張と検証義務

対象版 `405a64c44b16677b8ea1f538502304734b41a47b`　実行 52724018785　試行 1

対象 769 条件、対象外 0、未接続 0。実行 1200 ケース、検査位置 11978 件。

実装の呼出しとSQL発行はテスト本体から観測した位置の集合。確定行の照合結果、同じ操作内の順序、実環境での実行とは区別する。

[全件と逆引き](obligations.json) ・ [形式対応](assurance.md) ・ [実行した変異](mutations.json)

## SQL・移行の単独欠陥

同じ入力の正常版、単独欠陥、検査式削除後を順番に実行。将来形式の補填はローカル実験で、実DSQLの復元や移行ではない。
- QA-520 現行Store・SQLite　[sql-primary-key] 同じ種別とIDの重複を拒否する　検出　tests/test_sql_defects.py::test_sql_primary_key 行83
- QA-521 現行Store・SQLite　[sql-not-null] 内容のNULLを拒否する　検出　tests/test_sql_defects.py::test_sql_payload_not_null 行91
- QA-522 現行Store・SQLite　[sql-stale] 旧物理版の上書きを拒否する　検出　tests/test_sql_defects.py::test_sql_stale_version 行111
- QA-523 現行Store・SQLite　[sql-version] 更新した行の物理版を進める　検出　tests/test_sql_defects.py::test_sql_next_version 行120
- QA-524 現行Store・SQLite　[sql-kind] 種別の違う同一IDを返さない　検出　tests/test_sql_defects.py::test_sql_record_kind 行131
- QA-525 現行Store・SQLite　[sql-audience] 未所属の文書を一覧から除く　検出　tests/test_sql_defects.py::test_sql_audience 行140
- QA-526 現行Store・SQLite　[sql-rollback] 未確定の削除を取り消す　検出　tests/test_sql_defects.py::test_sql_rollback 行152
- QA-527 将来形式・隔離SQLite　[sql-partial] 移行途中の補填を確定しない　検出　tests/test_sql_defects.py::test_sql_migration_rollback 行167
- QA-528 将来形式・隔離SQLite　[sql-default] 不在の閲覧世代をゼロに補う　検出　tests/test_sql_defects.py::test_sql_epoch_default 行175
- QA-529 将来形式・隔離SQLite　[sql-overwrite] 既存の閲覧世代を上書きしない　検出　tests/test_sql_defects.py::test_sql_epoch_preserved 行183

実登録HTTP 59、非HTTP・配備入口 12、物理表 1、論理種別 31、保存呼出 317、SQL定義 32。

非HTTP入口は責任条件と実呼出を分け、保存箇所の静的検査とSQL発行の観測を分けて集計する。
- 業務入口の対象外　CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756C81C01536　index.handler　CDKが生成した画面配備の補助関数・権限（PublishSiteCustomResourceBA8A8E93から参照）

## HTTP操作

- `GET /api/access-requests`　[ACCESS-009](#access-009)、[ACCESS-014](#access-014)、[ACCESS-015](#access-015)、[ACCESS-042](#access-042)、[ACCESS-045](#access-045)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-202](#qa-202)、[QA-308](#qa-308)
- `GET /api/activity`　[ACCESS-015](#access-015)、[OPS-030](#ops-030)、[QA-091](#qa-091)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-187](#qa-187)
- `GET /api/activity/{trace}`　[ACCESS-015](#access-015)、[OPS-030](#ops-030)、[OPS-063](#ops-063)、[QA-091](#qa-091)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-140](#qa-140)、[QA-154](#qa-154)、[QA-182](#qa-182)、[QA-187](#qa-187)、[QA-200](#qa-200)
- `GET /api/approval-policy`　[ACCESS-009](#access-009)、[ACCESS-015](#access-015)、[ACCESS-028](#access-028)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-185](#qa-185)
- `GET /api/audit-records`　[ACCESS-015](#access-015)、[OPS-059](#ops-059)、[QA-091](#qa-091)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-140](#qa-140)、[QA-154](#qa-154)、[QA-182](#qa-182)、[QA-200](#qa-200)
- `GET /api/catalog`　[ACCESS-015](#access-015)、[PUB-052](#pub-052)、[QA-091](#qa-091)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-121](#qa-121)、[QA-138](#qa-138)、[QA-140](#qa-140)、[QA-141](#qa-141)、[QA-165](#qa-165)、[QA-182](#qa-182)、[QA-202](#qa-202)、[QA-296](#qa-296)
- `GET /api/documents`　[ACCESS-009](#access-009)、[ACCESS-015](#access-015)、[KNOW-006](#know-006)、[OPS-051](#ops-051)、[PUB-041](#pub-041)、[PUB-042](#pub-042)、[PUB-052](#pub-052)、[QA-091](#qa-091)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-121](#qa-121)、[QA-138](#qa-138)、[QA-140](#qa-140)、[QA-141](#qa-141)、[QA-165](#qa-165)、[QA-182](#qa-182)、[QA-202](#qa-202)、[QA-296](#qa-296)
- `GET /api/documents/{key}`　[ACCESS-009](#access-009)、[ACCESS-014](#access-014)、[ACCESS-015](#access-015)、[ACCESS-031](#access-031)、[ACCESS-041](#access-041)、[ACCESS-045](#access-045)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[ACCESS-048](#access-048)、[KNOW-006](#know-006)、[KNOW-035](#know-035)、[OPS-030](#ops-030)、[OPS-051](#ops-051)、[OPS-053](#ops-053)、[PUB-038](#pub-038)、[PUB-039](#pub-039)、[PUB-042](#pub-042)、[PUB-046](#pub-046)、[PUB-047](#pub-047)、[PUB-049](#pub-049)、[PUB-051](#pub-051)、[PUB-463](#pub-463)、[PUB-466](#pub-466)、[PUB-472](#pub-472)、[PUB-503](#pub-503)、[PUB-535](#pub-535)、[QA-048](#qa-048)、[QA-091](#qa-091)、[QA-093](#qa-093)、[QA-095](#qa-095)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-121](#qa-121)、[QA-127](#qa-127)、[QA-140](#qa-140)、[QA-155](#qa-155)、[QA-158](#qa-158)、[QA-162](#qa-162)、[QA-168](#qa-168)、[QA-172](#qa-172)、[QA-173](#qa-173)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-187](#qa-187)、[QA-200](#qa-200)、[QA-210](#qa-210)、[QA-218](#qa-218)、[QA-230](#qa-230)、[QA-254](#qa-254)、[QA-274](#qa-274)、[QA-296](#qa-296)、[QA-320](#qa-320)、[QA-322](#qa-322)、[QA-340](#qa-340)、[QA-348](#qa-348)、[QA-366](#qa-366)、[UI-054](#ui-054)
- `GET /api/documents/{key}/attachments/{name}`　[ACCESS-014](#access-014)、[ACCESS-015](#access-015)、[ACCESS-031](#access-031)、[ACCESS-040](#access-040)、[ACCESS-041](#access-041)、[ACCESS-046](#access-046)、[KNOW-006](#know-006)、[KNOW-035](#know-035)、[PUB-042](#pub-042)、[PUB-047](#pub-047)、[PUB-503](#pub-503)、[QA-047](#qa-047)、[QA-091](#qa-091)、[QA-095](#qa-095)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-140](#qa-140)、[QA-168](#qa-168)、[QA-182](#qa-182)、[QA-187](#qa-187)、[QA-218](#qa-218)、[QA-274](#qa-274)、[QA-340](#qa-340)、[QA-392](#qa-392)、[UI-054](#ui-054)
- `GET /api/documents/{key}/audit`　[ACCESS-015](#access-015)、[KNOW-006](#know-006)、[OPS-030](#ops-030)、[OPS-053](#ops-053)、[PUB-047](#pub-047)、[PUB-463](#pub-463)、[QA-091](#qa-091)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-122](#qa-122)、[QA-140](#qa-140)、[QA-182](#qa-182)
- `GET /api/documents/{key}/metrics`　[ACCESS-015](#access-015)、[KNOW-006](#know-006)、[KNOW-035](#know-035)、[QA-091](#qa-091)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-122](#qa-122)、[QA-140](#qa-140)、[QA-182](#qa-182)
- `GET /api/documents/{key}/personal-draft`　[ACCESS-015](#access-015)、[PUB-042](#pub-042)、[PUB-046](#pub-046)、[QA-093](#qa-093)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-122](#qa-122)、[QA-127](#qa-127)、[QA-136](#qa-136)、[QA-140](#qa-140)、[QA-158](#qa-158)、[QA-162](#qa-162)、[QA-168](#qa-168)、[QA-176](#qa-176)、[QA-182](#qa-182)、[QA-274](#qa-274)
- `GET /api/documents/{key}/versions`　[ACCESS-015](#access-015)、[PUB-042](#pub-042)、[PUB-049](#pub-049)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-122](#qa-122)、[QA-140](#qa-140)、[QA-182](#qa-182)
- `GET /api/documents/{key}/versions/{revision}`　[ACCESS-015](#access-015)、[QA-091](#qa-091)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-140](#qa-140)、[QA-155](#qa-155)、[QA-162](#qa-162)、[QA-173](#qa-173)、[QA-182](#qa-182)、[QA-218](#qa-218)、[QA-340](#qa-340)
- `GET /api/groups`　[ACCESS-015](#access-015)、[ACCESS-042](#access-042)、[KNOW-006](#know-006)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-202](#qa-202)、[QA-366](#qa-366)
- `GET /api/groups/{key}/members`　[ACCESS-015](#access-015)、[ACCESS-025](#access-025)、[ACCESS-046](#access-046)、[PUB-041](#pub-041)、[QA-091](#qa-091)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-138](#qa-138)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-202](#qa-202)
- `GET /api/inquiries`　[ACCESS-015](#access-015)、[OPS-030](#ops-030)、[OPS-045](#ops-045)、[QA-048](#qa-048)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-140](#qa-140)、[QA-182](#qa-182)
- `GET /api/inquiry-threads`　[ACCESS-015](#access-015)、[OPS-045](#ops-045)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-140](#qa-140)、[QA-182](#qa-182)
- `GET /api/me`　[ACCESS-015](#access-015)、[ACCESS-028](#access-028)、[ACCESS-043](#access-043)、[ACCESS-046](#access-046)、[ACCESS-048](#access-048)、[KNOW-006](#know-006)、[PUB-052](#pub-052)、[QA-048](#qa-048)、[QA-091](#qa-091)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-121](#qa-121)、[QA-140](#qa-140)、[QA-141](#qa-141)、[QA-173](#qa-173)、[QA-182](#qa-182)
- `GET /api/messages`　[ACCESS-015](#access-015)、[ACCESS-042](#access-042)、[OPS-045](#ops-045)、[PUB-038](#pub-038)、[PUB-040](#pub-040)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-136](#qa-136)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-202](#qa-202)、[QA-296](#qa-296)
- `GET /api/metadata`　[ACCESS-009](#access-009)、[ACCESS-015](#access-015)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-140](#qa-140)、[QA-182](#qa-182)
- `GET /api/notices`　[ACCESS-015](#access-015)、[ACCESS-029](#access-029)、[KNOW-006](#know-006)、[PUB-041](#pub-041)、[PUB-042](#pub-042)、[PUB-052](#pub-052)、[QA-091](#qa-091)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-121](#qa-121)、[QA-138](#qa-138)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-202](#qa-202)、[QA-296](#qa-296)
- `GET /api/profile`　[ACCESS-015](#access-015)、[ACCESS-043](#access-043)、[QA-091](#qa-091)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-121](#qa-121)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-202](#qa-202)、[QA-224](#qa-224)、[QA-366](#qa-366)
- `GET /api/reviews/{key}`　[ACCESS-015](#access-015)、[KNOW-005](#know-005)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-122](#qa-122)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-322](#qa-322)
- `GET /api/rules`　[ACCESS-015](#access-015)、[KNOW-006](#know-006)、[QA-029](#qa-029)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-140](#qa-140)、[QA-182](#qa-182)
- `GET /api/shelf`　[ACCESS-015](#access-015)、[PUB-039](#pub-039)、[QA-091](#qa-091)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-121](#qa-121)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-202](#qa-202)、[QA-296](#qa-296)、[QA-308](#qa-308)
- `GET /api/usage`　[ACCESS-015](#access-015)、[OPS-051](#ops-051)、[OPS-053](#ops-053)、[QA-091](#qa-091)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-140](#qa-140)、[QA-182](#qa-182)
- `POST /api/access-requests/{key}/revocation`　[ACCESS-014](#access-014)、[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[ACCESS-031](#access-031)、[ACCESS-040](#access-040)、[KNOW-035](#know-035)、[OPS-051](#ops-051)、[PUB-039](#pub-039)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-122](#qa-122)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-218](#qa-218)、[QA-308](#qa-308)
- `POST /api/access-requests/{key}/votes`　[ACCESS-009](#access-009)、[ACCESS-014](#access-014)、[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[ACCESS-031](#access-031)、[ACCESS-040](#access-040)、[ACCESS-041](#access-041)、[ACCESS-042](#access-042)、[ACCESS-045](#access-045)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[ACCESS-048](#access-048)、[KNOW-035](#know-035)、[KNOW-038](#know-038)、[OPS-051](#ops-051)、[OPS-059](#ops-059)、[PUB-031](#pub-031)、[PUB-039](#pub-039)、[PUB-042](#pub-042)、[PUB-046](#pub-046)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-136](#qa-136)、[QA-140](#qa-140)、[QA-173](#qa-173)、[QA-182](#qa-182)、[QA-210](#qa-210)、[QA-214](#qa-214)、[QA-218](#qa-218)、[QA-254](#qa-254)、[QA-308](#qa-308)、[QA-320](#qa-320)、[QA-348](#qa-348)
- `POST /api/access-requests/{key}/withdrawal`　[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[ACCESS-042](#access-042)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-122](#qa-122)、[QA-136](#qa-136)、[QA-140](#qa-140)、[QA-182](#qa-182)
- `POST /api/activity/{trace}/inquiries`　[ACCESS-015](#access-015)、[KNOW-036](#know-036)、[OPS-030](#ops-030)、[OPS-045](#ops-045)、[QA-072](#qa-072)、[QA-091](#qa-091)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-187](#qa-187)
- `POST /api/answers`　[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[ACCESS-031](#access-031)、[ACCESS-041](#access-041)、[KNOW-006](#know-006)、[KNOW-035](#know-035)、[KNOW-036](#know-036)、[KNOW-038](#know-038)、[OPS-045](#ops-045)、[OPS-051](#ops-051)、[OPS-053](#ops-053)、[PUB-042](#pub-042)、[PUB-463](#pub-463)、[PUB-535](#pub-535)、[QA-072](#qa-072)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-156](#qa-156)、[QA-162](#qa-162)、[QA-182](#qa-182)、[QA-230](#qa-230)、[QA-296](#qa-296)、[UI-054](#ui-054)
- `POST /api/audit-export`　[ACCESS-015](#access-015)、[OPS-051](#ops-051)、[OPS-059](#ops-059)、[QA-091](#qa-091)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-154](#qa-154)、[QA-182](#qa-182)、[QA-200](#qa-200)
- `POST /api/bulletins`　[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[PUB-040](#pub-040)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-122](#qa-122)、[QA-136](#qa-136)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-182](#qa-182)
- `POST /api/documents`　[ACCESS-009](#access-009)、[ACCESS-014](#access-014)、[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[ACCESS-029](#access-029)、[ACCESS-031](#access-031)、[ACCESS-040](#access-040)、[ACCESS-041](#access-041)、[ACCESS-042](#access-042)、[ACCESS-044](#access-044)、[ACCESS-045](#access-045)、[ACCESS-047](#access-047)、[ACCESS-048](#access-048)、[KNOW-005](#know-005)、[KNOW-006](#know-006)、[KNOW-035](#know-035)、[KNOW-038](#know-038)、[KNOW-041](#know-041)、[OPS-030](#ops-030)、[OPS-051](#ops-051)、[OPS-053](#ops-053)、[OPS-059](#ops-059)、[OPS-063](#ops-063)、[PUB-031](#pub-031)、[PUB-035](#pub-035)、[PUB-038](#pub-038)、[PUB-039](#pub-039)、[PUB-040](#pub-040)、[PUB-042](#pub-042)、[PUB-046](#pub-046)、[PUB-047](#pub-047)、[PUB-051](#pub-051)、[PUB-455](#pub-455)、[PUB-456](#pub-456)、[PUB-457](#pub-457)、[PUB-458](#pub-458)、[PUB-459](#pub-459)、[PUB-460](#pub-460)、[PUB-461](#pub-461)、[PUB-462](#pub-462)、[PUB-463](#pub-463)、[PUB-464](#pub-464)、[PUB-466](#pub-466)、[PUB-467](#pub-467)、[PUB-470](#pub-470)、[PUB-471](#pub-471)、[PUB-472](#pub-472)、[PUB-473](#pub-473)、[PUB-474](#pub-474)、[PUB-475](#pub-475)、[PUB-476](#pub-476)、[PUB-477](#pub-477)、[PUB-478](#pub-478)、[PUB-479](#pub-479)、[PUB-480](#pub-480)、[PUB-481](#pub-481)、[PUB-482](#pub-482)、[PUB-483](#pub-483)、[PUB-484](#pub-484)、[PUB-485](#pub-485)、[PUB-486](#pub-486)、[PUB-487](#pub-487)、[PUB-488](#pub-488)、[PUB-489](#pub-489)、[PUB-490](#pub-490)、[PUB-491](#pub-491)、[PUB-492](#pub-492)、[PUB-493](#pub-493)、[PUB-494](#pub-494)、[PUB-495](#pub-495)、[PUB-496](#pub-496)、[PUB-497](#pub-497)、[PUB-498](#pub-498)、[PUB-499](#pub-499)、[PUB-500](#pub-500)、[PUB-501](#pub-501)、[PUB-502](#pub-502)、[PUB-503](#pub-503)、[PUB-504](#pub-504)、[PUB-505](#pub-505)、[PUB-506](#pub-506)、[PUB-507](#pub-507)、[PUB-508](#pub-508)、[PUB-509](#pub-509)、[PUB-510](#pub-510)、[PUB-511](#pub-511)、[PUB-512](#pub-512)、[PUB-513](#pub-513)、[PUB-514](#pub-514)、[PUB-515](#pub-515)、[PUB-516](#pub-516)、[PUB-517](#pub-517)、[PUB-518](#pub-518)、[PUB-519](#pub-519)、[PUB-520](#pub-520)、[PUB-521](#pub-521)、[PUB-522](#pub-522)、[PUB-523](#pub-523)、[PUB-524](#pub-524)、[PUB-525](#pub-525)、[PUB-526](#pub-526)、[PUB-527](#pub-527)、[PUB-528](#pub-528)、[PUB-529](#pub-529)、[PUB-530](#pub-530)、[PUB-531](#pub-531)、[PUB-532](#pub-532)、[PUB-533](#pub-533)、[PUB-534](#pub-534)、[PUB-535](#pub-535)、[PUB-536](#pub-536)、[PUB-537](#pub-537)、[PUB-538](#pub-538)、[QA-029](#qa-029)、[QA-047](#qa-047)、[QA-091](#qa-091)、[QA-093](#qa-093)、[QA-095](#qa-095)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-121](#qa-121)、[QA-122](#qa-122)、[QA-127](#qa-127)、[QA-136](#qa-136)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-155](#qa-155)、[QA-156](#qa-156)、[QA-158](#qa-158)、[QA-162](#qa-162)、[QA-168](#qa-168)、[QA-169](#qa-169)、[QA-172](#qa-172)、[QA-173](#qa-173)、[QA-176](#qa-176)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-187](#qa-187)、[QA-200](#qa-200)、[QA-210](#qa-210)、[QA-212](#qa-212)、[QA-214](#qa-214)、[QA-218](#qa-218)、[QA-230](#qa-230)、[QA-254](#qa-254)、[QA-274](#qa-274)、[QA-296](#qa-296)、[QA-308](#qa-308)、[QA-320](#qa-320)、[QA-322](#qa-322)、[QA-340](#qa-340)、[QA-348](#qa-348)、[QA-366](#qa-366)、[QA-392](#qa-392)、[UI-054](#ui-054)
- `POST /api/documents/{key}/access-requests`　[ACCESS-009](#access-009)、[ACCESS-014](#access-014)、[ACCESS-015](#access-015)、[ACCESS-031](#access-031)、[ACCESS-040](#access-040)、[ACCESS-041](#access-041)、[ACCESS-042](#access-042)、[ACCESS-044](#access-044)、[ACCESS-045](#access-045)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[ACCESS-048](#access-048)、[KNOW-035](#know-035)、[KNOW-038](#know-038)、[OPS-051](#ops-051)、[OPS-059](#ops-059)、[PUB-031](#pub-031)、[PUB-039](#pub-039)、[PUB-042](#pub-042)、[PUB-046](#pub-046)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-122](#qa-122)、[QA-136](#qa-136)、[QA-140](#qa-140)、[QA-169](#qa-169)、[QA-173](#qa-173)、[QA-182](#qa-182)、[QA-187](#qa-187)、[QA-210](#qa-210)、[QA-214](#qa-214)、[QA-218](#qa-218)、[QA-254](#qa-254)、[QA-308](#qa-308)、[QA-320](#qa-320)、[QA-348](#qa-348)
- `POST /api/documents/{key}/approval-preview`　[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[ACCESS-044](#access-044)、[PUB-051](#pub-051)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-122](#qa-122)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-210](#qa-210)、[QA-254](#qa-254)、[QA-322](#qa-322)
- `POST /api/documents/{key}/office`　[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[PUB-455](#pub-455)、[PUB-456](#pub-456)、[PUB-457](#pub-457)、[PUB-458](#pub-458)、[PUB-459](#pub-459)、[PUB-460](#pub-460)、[PUB-461](#pub-461)、[PUB-462](#pub-462)、[PUB-463](#pub-463)、[PUB-464](#pub-464)、[PUB-466](#pub-466)、[PUB-467](#pub-467)、[PUB-470](#pub-470)、[PUB-471](#pub-471)、[PUB-472](#pub-472)、[PUB-473](#pub-473)、[PUB-474](#pub-474)、[PUB-475](#pub-475)、[PUB-476](#pub-476)、[PUB-477](#pub-477)、[PUB-478](#pub-478)、[PUB-479](#pub-479)、[PUB-480](#pub-480)、[PUB-481](#pub-481)、[PUB-482](#pub-482)、[PUB-483](#pub-483)、[PUB-484](#pub-484)、[PUB-485](#pub-485)、[PUB-486](#pub-486)、[PUB-487](#pub-487)、[PUB-488](#pub-488)、[PUB-489](#pub-489)、[PUB-490](#pub-490)、[PUB-491](#pub-491)、[PUB-492](#pub-492)、[PUB-493](#pub-493)、[PUB-494](#pub-494)、[PUB-495](#pub-495)、[PUB-496](#pub-496)、[PUB-497](#pub-497)、[PUB-498](#pub-498)、[PUB-499](#pub-499)、[PUB-500](#pub-500)、[PUB-501](#pub-501)、[PUB-502](#pub-502)、[PUB-503](#pub-503)、[PUB-504](#pub-504)、[PUB-505](#pub-505)、[PUB-506](#pub-506)、[PUB-507](#pub-507)、[PUB-508](#pub-508)、[PUB-509](#pub-509)、[PUB-510](#pub-510)、[PUB-511](#pub-511)、[PUB-512](#pub-512)、[PUB-513](#pub-513)、[PUB-514](#pub-514)、[PUB-515](#pub-515)、[PUB-516](#pub-516)、[PUB-517](#pub-517)、[PUB-518](#pub-518)、[PUB-519](#pub-519)、[PUB-520](#pub-520)、[PUB-521](#pub-521)、[PUB-522](#pub-522)、[PUB-523](#pub-523)、[PUB-524](#pub-524)、[PUB-525](#pub-525)、[PUB-526](#pub-526)、[PUB-527](#pub-527)、[PUB-528](#pub-528)、[PUB-529](#pub-529)、[PUB-530](#pub-530)、[PUB-531](#pub-531)、[PUB-532](#pub-532)、[PUB-533](#pub-533)、[PUB-534](#pub-534)、[PUB-535](#pub-535)、[PUB-536](#pub-536)、[PUB-537](#pub-537)、[PUB-538](#pub-538)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-122](#qa-122)、[QA-140](#qa-140)、[QA-182](#qa-182)
- `POST /api/documents/{key}/publication`　[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[OPS-051](#ops-051)、[PUB-042](#pub-042)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-122](#qa-122)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-185](#qa-185)
- `POST /api/documents/{key}/revisions`　[ACCESS-002](#access-002)、[ACCESS-009](#access-009)、[ACCESS-014](#access-014)、[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[ACCESS-029](#access-029)、[ACCESS-031](#access-031)、[ACCESS-040](#access-040)、[ACCESS-041](#access-041)、[ACCESS-042](#access-042)、[ACCESS-044](#access-044)、[ACCESS-045](#access-045)、[ACCESS-047](#access-047)、[ACCESS-048](#access-048)、[KNOW-005](#know-005)、[KNOW-006](#know-006)、[KNOW-035](#know-035)、[KNOW-038](#know-038)、[KNOW-041](#know-041)、[OPS-030](#ops-030)、[OPS-051](#ops-051)、[OPS-053](#ops-053)、[OPS-059](#ops-059)、[PUB-031](#pub-031)、[PUB-035](#pub-035)、[PUB-038](#pub-038)、[PUB-039](#pub-039)、[PUB-040](#pub-040)、[PUB-042](#pub-042)、[PUB-046](#pub-046)、[PUB-047](#pub-047)、[PUB-051](#pub-051)、[PUB-461](#pub-461)、[PUB-463](#pub-463)、[PUB-466](#pub-466)、[PUB-467](#pub-467)、[PUB-472](#pub-472)、[PUB-496](#pub-496)、[PUB-503](#pub-503)、[PUB-517](#pub-517)、[PUB-526](#pub-526)、[PUB-535](#pub-535)、[PUB-536](#pub-536)、[PUB-538](#pub-538)、[QA-029](#qa-029)、[QA-047](#qa-047)、[QA-091](#qa-091)、[QA-093](#qa-093)、[QA-095](#qa-095)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-121](#qa-121)、[QA-122](#qa-122)、[QA-127](#qa-127)、[QA-136](#qa-136)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-155](#qa-155)、[QA-156](#qa-156)、[QA-158](#qa-158)、[QA-162](#qa-162)、[QA-168](#qa-168)、[QA-169](#qa-169)、[QA-172](#qa-172)、[QA-173](#qa-173)、[QA-176](#qa-176)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-187](#qa-187)、[QA-200](#qa-200)、[QA-210](#qa-210)、[QA-212](#qa-212)、[QA-214](#qa-214)、[QA-218](#qa-218)、[QA-230](#qa-230)、[QA-254](#qa-254)、[QA-274](#qa-274)、[QA-296](#qa-296)、[QA-308](#qa-308)、[QA-320](#qa-320)、[QA-322](#qa-322)、[QA-340](#qa-340)、[QA-348](#qa-348)、[QA-366](#qa-366)、[QA-392](#qa-392)、[UI-054](#ui-054)
- `POST /api/documents/{key}/votes`　[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[ACCESS-031](#access-031)、[ACCESS-040](#access-040)、[ACCESS-041](#access-041)、[ACCESS-042](#access-042)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[ACCESS-048](#access-048)、[KNOW-005](#know-005)、[KNOW-035](#know-035)、[KNOW-038](#know-038)、[OPS-051](#ops-051)、[OPS-059](#ops-059)、[PUB-031](#pub-031)、[PUB-035](#pub-035)、[PUB-038](#pub-038)、[PUB-039](#pub-039)、[PUB-042](#pub-042)、[PUB-046](#pub-046)、[PUB-051](#pub-051)、[PUB-463](#pub-463)、[PUB-466](#pub-466)、[PUB-467](#pub-467)、[PUB-472](#pub-472)、[PUB-526](#pub-526)、[PUB-535](#pub-535)、[QA-029](#qa-029)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-122](#qa-122)、[QA-140](#qa-140)、[QA-155](#qa-155)、[QA-173](#qa-173)、[QA-182](#qa-182)、[QA-210](#qa-210)、[QA-214](#qa-214)、[QA-218](#qa-218)、[QA-254](#qa-254)、[QA-320](#qa-320)、[QA-348](#qa-348)
- `POST /api/documents/{key}/withdrawal`　[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[PUB-038](#pub-038)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-122](#qa-122)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-210](#qa-210)
- `POST /api/groups`　[ACCESS-009](#access-009)、[ACCESS-014](#access-014)、[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[ACCESS-025](#access-025)、[ACCESS-028](#access-028)、[ACCESS-029](#access-029)、[ACCESS-031](#access-031)、[ACCESS-040](#access-040)、[ACCESS-041](#access-041)、[ACCESS-042](#access-042)、[ACCESS-043](#access-043)、[ACCESS-044](#access-044)、[ACCESS-045](#access-045)、[ACCESS-047](#access-047)、[ACCESS-048](#access-048)、[KNOW-005](#know-005)、[KNOW-006](#know-006)、[KNOW-035](#know-035)、[KNOW-038](#know-038)、[KNOW-041](#know-041)、[OPS-030](#ops-030)、[OPS-051](#ops-051)、[OPS-053](#ops-053)、[OPS-059](#ops-059)、[OPS-063](#ops-063)、[PUB-031](#pub-031)、[PUB-035](#pub-035)、[PUB-038](#pub-038)、[PUB-039](#pub-039)、[PUB-040](#pub-040)、[PUB-042](#pub-042)、[PUB-046](#pub-046)、[PUB-047](#pub-047)、[PUB-051](#pub-051)、[PUB-455](#pub-455)、[PUB-456](#pub-456)、[PUB-457](#pub-457)、[PUB-458](#pub-458)、[PUB-459](#pub-459)、[PUB-460](#pub-460)、[PUB-461](#pub-461)、[PUB-462](#pub-462)、[PUB-463](#pub-463)、[PUB-464](#pub-464)、[PUB-466](#pub-466)、[PUB-467](#pub-467)、[PUB-470](#pub-470)、[PUB-471](#pub-471)、[PUB-472](#pub-472)、[PUB-473](#pub-473)、[PUB-474](#pub-474)、[PUB-475](#pub-475)、[PUB-476](#pub-476)、[PUB-477](#pub-477)、[PUB-478](#pub-478)、[PUB-479](#pub-479)、[PUB-480](#pub-480)、[PUB-481](#pub-481)、[PUB-482](#pub-482)、[PUB-483](#pub-483)、[PUB-484](#pub-484)、[PUB-485](#pub-485)、[PUB-486](#pub-486)、[PUB-487](#pub-487)、[PUB-488](#pub-488)、[PUB-489](#pub-489)、[PUB-490](#pub-490)、[PUB-491](#pub-491)、[PUB-492](#pub-492)、[PUB-493](#pub-493)、[PUB-494](#pub-494)、[PUB-495](#pub-495)、[PUB-496](#pub-496)、[PUB-497](#pub-497)、[PUB-498](#pub-498)、[PUB-499](#pub-499)、[PUB-500](#pub-500)、[PUB-501](#pub-501)、[PUB-502](#pub-502)、[PUB-503](#pub-503)、[PUB-504](#pub-504)、[PUB-505](#pub-505)、[PUB-506](#pub-506)、[PUB-507](#pub-507)、[PUB-508](#pub-508)、[PUB-509](#pub-509)、[PUB-510](#pub-510)、[PUB-511](#pub-511)、[PUB-512](#pub-512)、[PUB-513](#pub-513)、[PUB-514](#pub-514)、[PUB-515](#pub-515)、[PUB-516](#pub-516)、[PUB-517](#pub-517)、[PUB-518](#pub-518)、[PUB-519](#pub-519)、[PUB-520](#pub-520)、[PUB-521](#pub-521)、[PUB-522](#pub-522)、[PUB-523](#pub-523)、[PUB-524](#pub-524)、[PUB-525](#pub-525)、[PUB-526](#pub-526)、[PUB-527](#pub-527)、[PUB-528](#pub-528)、[PUB-529](#pub-529)、[PUB-530](#pub-530)、[PUB-531](#pub-531)、[PUB-532](#pub-532)、[PUB-533](#pub-533)、[PUB-534](#pub-534)、[PUB-535](#pub-535)、[PUB-536](#pub-536)、[PUB-537](#pub-537)、[PUB-538](#pub-538)、[QA-029](#qa-029)、[QA-047](#qa-047)、[QA-072](#qa-072)、[QA-091](#qa-091)、[QA-093](#qa-093)、[QA-095](#qa-095)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-121](#qa-121)、[QA-122](#qa-122)、[QA-127](#qa-127)、[QA-136](#qa-136)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-154](#qa-154)、[QA-155](#qa-155)、[QA-156](#qa-156)、[QA-158](#qa-158)、[QA-162](#qa-162)、[QA-168](#qa-168)、[QA-169](#qa-169)、[QA-172](#qa-172)、[QA-173](#qa-173)、[QA-176](#qa-176)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-187](#qa-187)、[QA-200](#qa-200)、[QA-210](#qa-210)、[QA-212](#qa-212)、[QA-214](#qa-214)、[QA-218](#qa-218)、[QA-230](#qa-230)、[QA-254](#qa-254)、[QA-274](#qa-274)、[QA-296](#qa-296)、[QA-308](#qa-308)、[QA-320](#qa-320)、[QA-322](#qa-322)、[QA-340](#qa-340)、[QA-348](#qa-348)、[QA-366](#qa-366)、[QA-392](#qa-392)、[UI-054](#ui-054)
- `POST /api/inquiry-threads/{key}`　[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[OPS-045](#ops-045)、[QA-072](#qa-072)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-182](#qa-182)
- `POST /api/invitations`　[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[ACCESS-025](#access-025)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-224](#qa-224)
- `POST /api/organization-changes`　[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[ACCESS-028](#access-028)、[ACCESS-043](#access-043)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[PUB-051](#pub-051)、[QA-072](#qa-072)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-122](#qa-122)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-182](#qa-182)
- `POST /api/organization-changes/preview`　[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[ACCESS-028](#access-028)、[ACCESS-043](#access-043)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[PUB-051](#pub-051)、[QA-072](#qa-072)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-122](#qa-122)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-182](#qa-182)
- `POST /api/rules`　[ACCESS-002](#access-002)、[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[KNOW-005](#know-005)、[QA-029](#qa-029)、[QA-093](#qa-093)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-122](#qa-122)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-322](#qa-322)、[QA-366](#qa-366)
- `POST /api/rules/{key}/approve`　[ACCESS-015](#access-015)、[KNOW-005](#know-005)、[QA-029](#qa-029)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-122](#qa-122)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-322](#qa-322)、[QA-366](#qa-366)
- `POST /api/rules/{key}/reviews`　[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[KNOW-005](#know-005)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-122](#qa-122)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-322](#qa-322)、[QA-366](#qa-366)
- `POST /api/search`　[ACCESS-014](#access-014)、[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[ACCESS-031](#access-031)、[ACCESS-041](#access-041)、[KNOW-006](#know-006)、[KNOW-035](#know-035)、[KNOW-038](#know-038)、[KNOW-041](#know-041)、[PUB-463](#pub-463)、[PUB-535](#pub-535)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-121](#qa-121)、[QA-138](#qa-138)、[QA-140](#qa-140)、[QA-156](#qa-156)、[QA-162](#qa-162)、[QA-182](#qa-182)、[QA-230](#qa-230)、[QA-296](#qa-296)
- `PUT /api/approval-policy`　[ACCESS-009](#access-009)、[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[ACCESS-044](#access-044)、[ACCESS-045](#access-045)、[PUB-051](#pub-051)、[QA-029](#qa-029)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-210](#qa-210)、[QA-348](#qa-348)
- `PUT /api/documents/{key}/personal-draft`　[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[PUB-042](#pub-042)、[PUB-046](#pub-046)、[QA-093](#qa-093)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-122](#qa-122)、[QA-127](#qa-127)、[QA-136](#qa-136)、[QA-140](#qa-140)、[QA-158](#qa-158)、[QA-162](#qa-162)、[QA-168](#qa-168)、[QA-176](#qa-176)、[QA-182](#qa-182)、[QA-212](#qa-212)、[QA-274](#qa-274)、[QA-366](#qa-366)
- `PUT /api/documents/{key}/settings`　[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[ACCESS-044](#access-044)、[ACCESS-045](#access-045)、[ACCESS-047](#access-047)、[ACCESS-048](#access-048)、[KNOW-005](#know-005)、[PUB-051](#pub-051)、[PUB-463](#pub-463)、[PUB-535](#pub-535)、[QA-029](#qa-029)、[QA-095](#qa-095)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-122](#qa-122)、[QA-140](#qa-140)、[QA-156](#qa-156)、[QA-169](#qa-169)、[QA-172](#qa-172)、[QA-173](#qa-173)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-210](#qa-210)、[QA-214](#qa-214)、[QA-254](#qa-254)、[QA-296](#qa-296)、[QA-320](#qa-320)、[QA-322](#qa-322)、[QA-340](#qa-340)、[QA-348](#qa-348)、[QA-392](#qa-392)
- `PUT /api/groups/{key}`　[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[ACCESS-031](#access-031)、[ACCESS-042](#access-042)、[ACCESS-045](#access-045)、[KNOW-005](#know-005)、[OPS-030](#ops-030)、[OPS-053](#ops-053)、[OPS-063](#ops-063)、[PUB-040](#pub-040)、[PUB-051](#pub-051)、[PUB-472](#pub-472)、[QA-029](#qa-029)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-122](#qa-122)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-154](#qa-154)、[QA-176](#qa-176)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-187](#qa-187)、[QA-200](#qa-200)、[QA-210](#qa-210)、[QA-214](#qa-214)、[QA-218](#qa-218)、[QA-308](#qa-308)、[QA-348](#qa-348)、[QA-366](#qa-366)
- `PUT /api/messages/{key}/read`　[ACCESS-015](#access-015)、[ACCESS-042](#access-042)、[PUB-040](#pub-040)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-136](#qa-136)、[QA-140](#qa-140)、[QA-182](#qa-182)
- `PUT /api/metadata/{key}`　[ACCESS-009](#access-009)、[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[QA-029](#qa-029)、[QA-091](#qa-091)、[QA-094](#qa-094)、[QA-095](#qa-095)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-182](#qa-182)
- `PUT /api/profile`　[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[ACCESS-043](#access-043)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-121](#qa-121)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-224](#qa-224)、[QA-366](#qa-366)
- `PUT /api/shelf/{key}`　[ACCESS-015](#access-015)、[ACCESS-016](#access-016)、[PUB-039](#pub-039)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-119](#qa-119)、[QA-120](#qa-120)、[QA-136](#qa-136)、[QA-140](#qa-140)、[QA-182](#qa-182)、[QA-308](#qa-308)

## 非HTTP・配備入口の責任条件

- `handler.handler`　[KNOW-001](#know-001)
- `index.handler`　[ACCESS-020](#access-020)
- `packages.backend.src.api.handler`　[OPS-002](#ops-002)
- `packages.backend.src.browser_session.handler`　[ACCESS-001](#access-001)
- `packages.backend.src.directory.provision`　[ACCESS-026](#access-026)
- `packages.backend.src.operations.notify`　[OPS-055](#ops-055)
- `packages.backend.src.outbox.dispatch`　[PUB-035](#pub-035)
- `packages.backend.src.outbox.recover`　[PUB-035](#pub-035)
- `packages.backend.src.verification_cleanup.handler`　[QA-416](#qa-416)
- `packages.backend.src.worker.consume`　[OPS-007](#ops-007)
- `packages.backend.src.worker.migrate`　[OPS-006](#ops-006)
- `packages.backend.src.worker.process`　[OPS-007](#ops-007)

## 業務レコード

- `access`　[ACCESS-008](#access-008)、[ACCESS-009](#access-009)、[ACCESS-010](#access-010)、[ACCESS-011](#access-011)、[ACCESS-012](#access-012)、[ACCESS-014](#access-014)、[ACCESS-025](#access-025)、[ACCESS-031](#access-031)、[ACCESS-040](#access-040)、[ACCESS-041](#access-041)、[ACCESS-042](#access-042)、[ACCESS-043](#access-043)、[ACCESS-044](#access-044)、[ACCESS-045](#access-045)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[ACCESS-048](#access-048)、[ACCESS-049](#access-049)、[ACCESS-051](#access-051)、[ACCESS-054](#access-054)、[KNOW-035](#know-035)、[KNOW-038](#know-038)、[OPS-009](#ops-009)、[OPS-016](#ops-016)、[OPS-042](#ops-042)、[OPS-045](#ops-045)、[OPS-050](#ops-050)、[OPS-051](#ops-051)、[OPS-059](#ops-059)、[PUB-031](#pub-031)、[PUB-038](#pub-038)、[PUB-039](#pub-039)、[PUB-040](#pub-040)、[PUB-042](#pub-042)、[PUB-046](#pub-046)、[PUB-050](#pub-050)、[PUB-051](#pub-051)、[PUB-187](#pub-187)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-122](#qa-122)、[QA-136](#qa-136)、[QA-139](#qa-139)、[QA-149](#qa-149)、[QA-152](#qa-152)、[QA-161](#qa-161)、[QA-169](#qa-169)、[QA-173](#qa-173)、[QA-187](#qa-187)、[QA-198](#qa-198)、[QA-202](#qa-202)、[QA-207](#qa-207)、[QA-210](#qa-210)、[QA-214](#qa-214)、[QA-218](#qa-218)、[QA-220](#qa-220)、[QA-225](#qa-225)、[QA-253](#qa-253)、[QA-254](#qa-254)、[QA-262](#qa-262)、[QA-294](#qa-294)、[QA-308](#qa-308)、[QA-314](#qa-314)、[QA-320](#qa-320)、[QA-322](#qa-322)、[QA-348](#qa-348)、[QA-350](#qa-350)、[QA-364](#qa-364)、[QA-374](#qa-374)、[QA-413](#qa-413)、[QA-416](#qa-416)、[QA-516](#qa-516)、[QA-532](#qa-532)、[QA-536](#qa-536)、[QA-537](#qa-537)、[QA-538](#qa-538)、[QA-548](#qa-548)、[UI-230](#ui-230)
- `access-history`　[ACCESS-008](#access-008)、[ACCESS-014](#access-014)、[ACCESS-042](#access-042)、[ACCESS-047](#access-047)、[ACCESS-051](#access-051)、[PUB-042](#pub-042)、[PUB-050](#pub-050)、[QA-114](#qa-114)、[QA-136](#qa-136)、[QA-210](#qa-210)、[QA-262](#qa-262)、[QA-532](#qa-532)、[QA-548](#qa-548)
- `audit`　[ACCESS-003](#access-003)、[ACCESS-004](#access-004)、[ACCESS-008](#access-008)、[ACCESS-009](#access-009)、[ACCESS-010](#access-010)、[ACCESS-011](#access-011)、[ACCESS-012](#access-012)、[ACCESS-014](#access-014)、[ACCESS-029](#access-029)、[ACCESS-031](#access-031)、[ACCESS-040](#access-040)、[ACCESS-041](#access-041)、[ACCESS-042](#access-042)、[ACCESS-044](#access-044)、[ACCESS-045](#access-045)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[ACCESS-048](#access-048)、[ACCESS-049](#access-049)、[ACCESS-051](#access-051)、[KNOW-003](#know-003)、[KNOW-004](#know-004)、[KNOW-005](#know-005)、[KNOW-006](#know-006)、[KNOW-035](#know-035)、[KNOW-036](#know-036)、[KNOW-038](#know-038)、[KNOW-041](#know-041)、[OPS-008](#ops-008)、[OPS-014](#ops-014)、[OPS-016](#ops-016)、[OPS-018](#ops-018)、[OPS-030](#ops-030)、[OPS-042](#ops-042)、[OPS-050](#ops-050)、[OPS-051](#ops-051)、[OPS-053](#ops-053)、[OPS-058](#ops-058)、[OPS-059](#ops-059)、[OPS-063](#ops-063)、[PUB-001](#pub-001)、[PUB-002](#pub-002)、[PUB-003](#pub-003)、[PUB-005](#pub-005)、[PUB-006](#pub-006)、[PUB-007](#pub-007)、[PUB-031](#pub-031)、[PUB-032](#pub-032)、[PUB-034](#pub-034)、[PUB-035](#pub-035)、[PUB-036](#pub-036)、[PUB-037](#pub-037)、[PUB-038](#pub-038)、[PUB-039](#pub-039)、[PUB-040](#pub-040)、[PUB-041](#pub-041)、[PUB-042](#pub-042)、[PUB-045](#pub-045)、[PUB-046](#pub-046)、[PUB-047](#pub-047)、[PUB-049](#pub-049)、[PUB-050](#pub-050)、[PUB-051](#pub-051)、[PUB-187](#pub-187)、[PUB-188](#pub-188)、[PUB-189](#pub-189)、[PUB-190](#pub-190)、[PUB-194](#pub-194)、[PUB-457](#pub-457)、[PUB-460](#pub-460)、[PUB-461](#pub-461)、[PUB-462](#pub-462)、[PUB-463](#pub-463)、[PUB-466](#pub-466)、[PUB-467](#pub-467)、[PUB-470](#pub-470)、[PUB-471](#pub-471)、[PUB-472](#pub-472)、[PUB-473](#pub-473)、[PUB-474](#pub-474)、[PUB-475](#pub-475)、[PUB-476](#pub-476)、[PUB-477](#pub-477)、[PUB-478](#pub-478)、[PUB-479](#pub-479)、[PUB-480](#pub-480)、[PUB-481](#pub-481)、[PUB-482](#pub-482)、[PUB-483](#pub-483)、[PUB-484](#pub-484)、[PUB-485](#pub-485)、[PUB-486](#pub-486)、[PUB-487](#pub-487)、[PUB-488](#pub-488)、[PUB-489](#pub-489)、[PUB-490](#pub-490)、[PUB-491](#pub-491)、[PUB-492](#pub-492)、[PUB-493](#pub-493)、[PUB-494](#pub-494)、[PUB-495](#pub-495)、[PUB-496](#pub-496)、[PUB-499](#pub-499)、[PUB-500](#pub-500)、[PUB-501](#pub-501)、[PUB-502](#pub-502)、[PUB-503](#pub-503)、[PUB-504](#pub-504)、[PUB-505](#pub-505)、[PUB-506](#pub-506)、[PUB-507](#pub-507)、[PUB-508](#pub-508)、[PUB-509](#pub-509)、[PUB-510](#pub-510)、[PUB-511](#pub-511)、[PUB-512](#pub-512)、[PUB-513](#pub-513)、[PUB-514](#pub-514)、[PUB-515](#pub-515)、[PUB-516](#pub-516)、[PUB-517](#pub-517)、[PUB-518](#pub-518)、[PUB-519](#pub-519)、[PUB-520](#pub-520)、[PUB-521](#pub-521)、[PUB-522](#pub-522)、[PUB-523](#pub-523)、[PUB-524](#pub-524)、[PUB-525](#pub-525)、[PUB-526](#pub-526)、[PUB-527](#pub-527)、[PUB-528](#pub-528)、[PUB-529](#pub-529)、[PUB-530](#pub-530)、[PUB-531](#pub-531)、[PUB-532](#pub-532)、[PUB-533](#pub-533)、[PUB-534](#pub-534)、[PUB-535](#pub-535)、[PUB-536](#pub-536)、[PUB-537](#pub-537)、[PUB-538](#pub-538)、[QA-029](#qa-029)、[QA-047](#qa-047)、[QA-091](#qa-091)、[QA-093](#qa-093)、[QA-095](#qa-095)、[QA-114](#qa-114)、[QA-121](#qa-121)、[QA-122](#qa-122)、[QA-127](#qa-127)、[QA-136](#qa-136)、[QA-139](#qa-139)、[QA-141](#qa-141)、[QA-148](#qa-148)、[QA-152](#qa-152)、[QA-154](#qa-154)、[QA-155](#qa-155)、[QA-156](#qa-156)、[QA-158](#qa-158)、[QA-161](#qa-161)、[QA-162](#qa-162)、[QA-165](#qa-165)、[QA-168](#qa-168)、[QA-169](#qa-169)、[QA-172](#qa-172)、[QA-173](#qa-173)、[QA-176](#qa-176)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-187](#qa-187)、[QA-200](#qa-200)、[QA-202](#qa-202)、[QA-203](#qa-203)、[QA-207](#qa-207)、[QA-210](#qa-210)、[QA-212](#qa-212)、[QA-214](#qa-214)、[QA-216](#qa-216)、[QA-218](#qa-218)、[QA-220](#qa-220)、[QA-225](#qa-225)、[QA-230](#qa-230)、[QA-232](#qa-232)、[QA-238](#qa-238)、[QA-240](#qa-240)、[QA-244](#qa-244)、[QA-252](#qa-252)、[QA-253](#qa-253)、[QA-254](#qa-254)、[QA-262](#qa-262)、[QA-274](#qa-274)、[QA-284](#qa-284)、[QA-294](#qa-294)、[QA-296](#qa-296)、[QA-308](#qa-308)、[QA-320](#qa-320)、[QA-322](#qa-322)、[QA-328](#qa-328)、[QA-340](#qa-340)、[QA-348](#qa-348)、[QA-350](#qa-350)、[QA-352](#qa-352)、[QA-366](#qa-366)、[QA-392](#qa-392)、[QA-413](#qa-413)、[QA-416](#qa-416)、[QA-512](#qa-512)、[QA-516](#qa-516)、[QA-532](#qa-532)、[QA-536](#qa-536)、[QA-537](#qa-537)、[QA-548](#qa-548)、[UI-054](#ui-054)、[UI-204](#ui-204)、[UI-209](#ui-209)、[UI-214](#ui-214)、[UI-221](#ui-221)、[UI-226](#ui-226)、[UI-229](#ui-229)、[UI-230](#ui-230)、[UI-231](#ui-231)、[UI-233](#ui-233)、[UI-235](#ui-235)、[UI-236](#ui-236)、[UI-237](#ui-237)、[UI-240](#ui-240)、[UI-248](#ui-248)、[UI-272](#ui-272)、[UI-280](#ui-280)
- `audit-export`　[ACCESS-031](#access-031)、[OPS-051](#ops-051)、[OPS-059](#ops-059)、[PUB-050](#pub-050)、[QA-114](#qa-114)、[QA-139](#qa-139)、[QA-238](#qa-238)
- `audit-trace`　[ACCESS-003](#access-003)、[ACCESS-004](#access-004)、[ACCESS-008](#access-008)、[ACCESS-009](#access-009)、[ACCESS-010](#access-010)、[ACCESS-011](#access-011)、[ACCESS-012](#access-012)、[ACCESS-014](#access-014)、[ACCESS-029](#access-029)、[ACCESS-031](#access-031)、[ACCESS-040](#access-040)、[ACCESS-041](#access-041)、[ACCESS-042](#access-042)、[ACCESS-044](#access-044)、[ACCESS-045](#access-045)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[ACCESS-048](#access-048)、[ACCESS-049](#access-049)、[ACCESS-051](#access-051)、[KNOW-003](#know-003)、[KNOW-004](#know-004)、[KNOW-005](#know-005)、[KNOW-006](#know-006)、[KNOW-035](#know-035)、[KNOW-036](#know-036)、[KNOW-038](#know-038)、[KNOW-041](#know-041)、[OPS-018](#ops-018)、[OPS-030](#ops-030)、[OPS-050](#ops-050)、[OPS-051](#ops-051)、[OPS-053](#ops-053)、[OPS-058](#ops-058)、[OPS-059](#ops-059)、[OPS-063](#ops-063)、[PUB-001](#pub-001)、[PUB-002](#pub-002)、[PUB-003](#pub-003)、[PUB-005](#pub-005)、[PUB-006](#pub-006)、[PUB-007](#pub-007)、[PUB-031](#pub-031)、[PUB-032](#pub-032)、[PUB-034](#pub-034)、[PUB-035](#pub-035)、[PUB-036](#pub-036)、[PUB-037](#pub-037)、[PUB-038](#pub-038)、[PUB-039](#pub-039)、[PUB-040](#pub-040)、[PUB-041](#pub-041)、[PUB-042](#pub-042)、[PUB-045](#pub-045)、[PUB-046](#pub-046)、[PUB-047](#pub-047)、[PUB-049](#pub-049)、[PUB-050](#pub-050)、[PUB-051](#pub-051)、[PUB-187](#pub-187)、[PUB-188](#pub-188)、[PUB-189](#pub-189)、[PUB-190](#pub-190)、[PUB-194](#pub-194)、[PUB-457](#pub-457)、[PUB-460](#pub-460)、[PUB-461](#pub-461)、[PUB-462](#pub-462)、[PUB-463](#pub-463)、[PUB-466](#pub-466)、[PUB-467](#pub-467)、[PUB-470](#pub-470)、[PUB-471](#pub-471)、[PUB-472](#pub-472)、[PUB-473](#pub-473)、[PUB-474](#pub-474)、[PUB-475](#pub-475)、[PUB-476](#pub-476)、[PUB-477](#pub-477)、[PUB-478](#pub-478)、[PUB-479](#pub-479)、[PUB-480](#pub-480)、[PUB-481](#pub-481)、[PUB-482](#pub-482)、[PUB-483](#pub-483)、[PUB-484](#pub-484)、[PUB-485](#pub-485)、[PUB-486](#pub-486)、[PUB-487](#pub-487)、[PUB-488](#pub-488)、[PUB-489](#pub-489)、[PUB-490](#pub-490)、[PUB-491](#pub-491)、[PUB-492](#pub-492)、[PUB-493](#pub-493)、[PUB-494](#pub-494)、[PUB-495](#pub-495)、[PUB-496](#pub-496)、[PUB-499](#pub-499)、[PUB-500](#pub-500)、[PUB-501](#pub-501)、[PUB-502](#pub-502)、[PUB-503](#pub-503)、[PUB-504](#pub-504)、[PUB-505](#pub-505)、[PUB-506](#pub-506)、[PUB-507](#pub-507)、[PUB-508](#pub-508)、[PUB-509](#pub-509)、[PUB-510](#pub-510)、[PUB-511](#pub-511)、[PUB-512](#pub-512)、[PUB-513](#pub-513)、[PUB-514](#pub-514)、[PUB-515](#pub-515)、[PUB-516](#pub-516)、[PUB-517](#pub-517)、[PUB-518](#pub-518)、[PUB-519](#pub-519)、[PUB-520](#pub-520)、[PUB-521](#pub-521)、[PUB-522](#pub-522)、[PUB-523](#pub-523)、[PUB-524](#pub-524)、[PUB-525](#pub-525)、[PUB-526](#pub-526)、[PUB-527](#pub-527)、[PUB-528](#pub-528)、[PUB-529](#pub-529)、[PUB-530](#pub-530)、[PUB-531](#pub-531)、[PUB-532](#pub-532)、[PUB-533](#pub-533)、[PUB-534](#pub-534)、[PUB-535](#pub-535)、[PUB-536](#pub-536)、[PUB-537](#pub-537)、[PUB-538](#pub-538)、[QA-029](#qa-029)、[QA-047](#qa-047)、[QA-091](#qa-091)、[QA-093](#qa-093)、[QA-095](#qa-095)、[QA-114](#qa-114)、[QA-121](#qa-121)、[QA-122](#qa-122)、[QA-127](#qa-127)、[QA-136](#qa-136)、[QA-139](#qa-139)、[QA-141](#qa-141)、[QA-148](#qa-148)、[QA-152](#qa-152)、[QA-154](#qa-154)、[QA-155](#qa-155)、[QA-156](#qa-156)、[QA-158](#qa-158)、[QA-161](#qa-161)、[QA-162](#qa-162)、[QA-165](#qa-165)、[QA-168](#qa-168)、[QA-169](#qa-169)、[QA-172](#qa-172)、[QA-173](#qa-173)、[QA-176](#qa-176)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-187](#qa-187)、[QA-200](#qa-200)、[QA-202](#qa-202)、[QA-203](#qa-203)、[QA-207](#qa-207)、[QA-210](#qa-210)、[QA-212](#qa-212)、[QA-214](#qa-214)、[QA-216](#qa-216)、[QA-218](#qa-218)、[QA-220](#qa-220)、[QA-230](#qa-230)、[QA-232](#qa-232)、[QA-238](#qa-238)、[QA-240](#qa-240)、[QA-244](#qa-244)、[QA-252](#qa-252)、[QA-253](#qa-253)、[QA-254](#qa-254)、[QA-262](#qa-262)、[QA-274](#qa-274)、[QA-284](#qa-284)、[QA-294](#qa-294)、[QA-296](#qa-296)、[QA-308](#qa-308)、[QA-320](#qa-320)、[QA-322](#qa-322)、[QA-328](#qa-328)、[QA-340](#qa-340)、[QA-348](#qa-348)、[QA-350](#qa-350)、[QA-352](#qa-352)、[QA-366](#qa-366)、[QA-392](#qa-392)、[QA-413](#qa-413)、[QA-416](#qa-416)、[QA-516](#qa-516)、[QA-532](#qa-532)、[QA-536](#qa-536)、[QA-537](#qa-537)、[QA-548](#qa-548)、[UI-054](#ui-054)、[UI-204](#ui-204)、[UI-209](#ui-209)、[UI-214](#ui-214)、[UI-221](#ui-221)、[UI-226](#ui-226)、[UI-229](#ui-229)、[UI-230](#ui-230)、[UI-231](#ui-231)、[UI-233](#ui-233)、[UI-235](#ui-235)、[UI-236](#ui-236)、[UI-237](#ui-237)、[UI-240](#ui-240)、[UI-248](#ui-248)、[UI-280](#ui-280)
- `bulletin`　[ACCESS-042](#access-042)、[ACCESS-051](#access-051)、[OPS-045](#ops-045)、[PUB-038](#pub-038)、[PUB-040](#pub-040)、[PUB-050](#pub-050)、[QA-114](#qa-114)、[QA-136](#qa-136)、[QA-139](#qa-139)、[QA-202](#qa-202)、[QA-262](#qa-262)、[QA-296](#qa-296)
- `decision`　[ACCESS-008](#access-008)、[ACCESS-042](#access-042)、[ACCESS-051](#access-051)、[OPS-050](#ops-050)、[OPS-058](#ops-058)、[OPS-059](#ops-059)、[PUB-002](#pub-002)、[PUB-003](#pub-003)、[PUB-006](#pub-006)、[PUB-031](#pub-031)、[PUB-038](#pub-038)、[PUB-051](#pub-051)、[PUB-463](#pub-463)、[PUB-466](#pub-466)、[PUB-467](#pub-467)、[PUB-472](#pub-472)、[PUB-526](#pub-526)、[PUB-535](#pub-535)、[QA-114](#qa-114)、[QA-136](#qa-136)、[QA-220](#qa-220)、[QA-238](#qa-238)、[QA-253](#qa-253)、[QA-284](#qa-284)、[QA-320](#qa-320)、[QA-532](#qa-532)、[QA-548](#qa-548)、[UI-230](#ui-230)、[UI-280](#ui-280)
- `doc`　[ACCESS-003](#access-003)、[ACCESS-004](#access-004)、[ACCESS-008](#access-008)、[ACCESS-009](#access-009)、[ACCESS-010](#access-010)、[ACCESS-011](#access-011)、[ACCESS-012](#access-012)、[ACCESS-014](#access-014)、[ACCESS-025](#access-025)、[ACCESS-027](#access-027)、[ACCESS-028](#access-028)、[ACCESS-029](#access-029)、[ACCESS-031](#access-031)、[ACCESS-040](#access-040)、[ACCESS-041](#access-041)、[ACCESS-042](#access-042)、[ACCESS-043](#access-043)、[ACCESS-044](#access-044)、[ACCESS-045](#access-045)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[ACCESS-048](#access-048)、[ACCESS-049](#access-049)、[ACCESS-051](#access-051)、[ACCESS-054](#access-054)、[KNOW-003](#know-003)、[KNOW-004](#know-004)、[KNOW-005](#know-005)、[KNOW-006](#know-006)、[KNOW-035](#know-035)、[KNOW-036](#know-036)、[KNOW-038](#know-038)、[KNOW-041](#know-041)、[OPS-009](#ops-009)、[OPS-016](#ops-016)、[OPS-018](#ops-018)、[OPS-030](#ops-030)、[OPS-042](#ops-042)、[OPS-045](#ops-045)、[OPS-050](#ops-050)、[OPS-051](#ops-051)、[OPS-053](#ops-053)、[OPS-058](#ops-058)、[OPS-059](#ops-059)、[OPS-063](#ops-063)、[PUB-001](#pub-001)、[PUB-002](#pub-002)、[PUB-003](#pub-003)、[PUB-005](#pub-005)、[PUB-006](#pub-006)、[PUB-007](#pub-007)、[PUB-031](#pub-031)、[PUB-032](#pub-032)、[PUB-034](#pub-034)、[PUB-035](#pub-035)、[PUB-036](#pub-036)、[PUB-037](#pub-037)、[PUB-038](#pub-038)、[PUB-039](#pub-039)、[PUB-040](#pub-040)、[PUB-041](#pub-041)、[PUB-042](#pub-042)、[PUB-045](#pub-045)、[PUB-046](#pub-046)、[PUB-047](#pub-047)、[PUB-049](#pub-049)、[PUB-050](#pub-050)、[PUB-051](#pub-051)、[PUB-052](#pub-052)、[PUB-187](#pub-187)、[PUB-188](#pub-188)、[PUB-189](#pub-189)、[PUB-190](#pub-190)、[PUB-194](#pub-194)、[PUB-455](#pub-455)、[PUB-456](#pub-456)、[PUB-457](#pub-457)、[PUB-458](#pub-458)、[PUB-459](#pub-459)、[PUB-460](#pub-460)、[PUB-461](#pub-461)、[PUB-462](#pub-462)、[PUB-463](#pub-463)、[PUB-464](#pub-464)、[PUB-466](#pub-466)、[PUB-467](#pub-467)、[PUB-470](#pub-470)、[PUB-471](#pub-471)、[PUB-472](#pub-472)、[PUB-473](#pub-473)、[PUB-474](#pub-474)、[PUB-475](#pub-475)、[PUB-476](#pub-476)、[PUB-477](#pub-477)、[PUB-478](#pub-478)、[PUB-479](#pub-479)、[PUB-480](#pub-480)、[PUB-481](#pub-481)、[PUB-482](#pub-482)、[PUB-483](#pub-483)、[PUB-484](#pub-484)、[PUB-485](#pub-485)、[PUB-486](#pub-486)、[PUB-487](#pub-487)、[PUB-488](#pub-488)、[PUB-489](#pub-489)、[PUB-490](#pub-490)、[PUB-491](#pub-491)、[PUB-492](#pub-492)、[PUB-493](#pub-493)、[PUB-494](#pub-494)、[PUB-495](#pub-495)、[PUB-496](#pub-496)、[PUB-497](#pub-497)、[PUB-498](#pub-498)、[PUB-499](#pub-499)、[PUB-500](#pub-500)、[PUB-501](#pub-501)、[PUB-502](#pub-502)、[PUB-503](#pub-503)、[PUB-504](#pub-504)、[PUB-505](#pub-505)、[PUB-506](#pub-506)、[PUB-507](#pub-507)、[PUB-508](#pub-508)、[PUB-509](#pub-509)、[PUB-510](#pub-510)、[PUB-511](#pub-511)、[PUB-512](#pub-512)、[PUB-513](#pub-513)、[PUB-514](#pub-514)、[PUB-515](#pub-515)、[PUB-516](#pub-516)、[PUB-517](#pub-517)、[PUB-518](#pub-518)、[PUB-519](#pub-519)、[PUB-520](#pub-520)、[PUB-521](#pub-521)、[PUB-522](#pub-522)、[PUB-523](#pub-523)、[PUB-524](#pub-524)、[PUB-525](#pub-525)、[PUB-526](#pub-526)、[PUB-527](#pub-527)、[PUB-528](#pub-528)、[PUB-529](#pub-529)、[PUB-530](#pub-530)、[PUB-531](#pub-531)、[PUB-532](#pub-532)、[PUB-533](#pub-533)、[PUB-534](#pub-534)、[PUB-535](#pub-535)、[PUB-536](#pub-536)、[PUB-537](#pub-537)、[PUB-538](#pub-538)、[QA-029](#qa-029)、[QA-047](#qa-047)、[QA-048](#qa-048)、[QA-072](#qa-072)、[QA-091](#qa-091)、[QA-093](#qa-093)、[QA-095](#qa-095)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-121](#qa-121)、[QA-122](#qa-122)、[QA-127](#qa-127)、[QA-136](#qa-136)、[QA-138](#qa-138)、[QA-139](#qa-139)、[QA-141](#qa-141)、[QA-148](#qa-148)、[QA-152](#qa-152)、[QA-154](#qa-154)、[QA-155](#qa-155)、[QA-156](#qa-156)、[QA-158](#qa-158)、[QA-161](#qa-161)、[QA-162](#qa-162)、[QA-165](#qa-165)、[QA-168](#qa-168)、[QA-169](#qa-169)、[QA-172](#qa-172)、[QA-173](#qa-173)、[QA-175](#qa-175)、[QA-176](#qa-176)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-187](#qa-187)、[QA-198](#qa-198)、[QA-200](#qa-200)、[QA-202](#qa-202)、[QA-203](#qa-203)、[QA-207](#qa-207)、[QA-209](#qa-209)、[QA-210](#qa-210)、[QA-212](#qa-212)、[QA-214](#qa-214)、[QA-216](#qa-216)、[QA-218](#qa-218)、[QA-220](#qa-220)、[QA-225](#qa-225)、[QA-230](#qa-230)、[QA-232](#qa-232)、[QA-238](#qa-238)、[QA-240](#qa-240)、[QA-244](#qa-244)、[QA-252](#qa-252)、[QA-253](#qa-253)、[QA-254](#qa-254)、[QA-262](#qa-262)、[QA-274](#qa-274)、[QA-284](#qa-284)、[QA-294](#qa-294)、[QA-296](#qa-296)、[QA-308](#qa-308)、[QA-314](#qa-314)、[QA-320](#qa-320)、[QA-322](#qa-322)、[QA-328](#qa-328)、[QA-340](#qa-340)、[QA-348](#qa-348)、[QA-350](#qa-350)、[QA-352](#qa-352)、[QA-364](#qa-364)、[QA-366](#qa-366)、[QA-374](#qa-374)、[QA-392](#qa-392)、[QA-413](#qa-413)、[QA-416](#qa-416)、[QA-516](#qa-516)、[QA-522](#qa-522)、[QA-523](#qa-523)、[QA-525](#qa-525)、[QA-532](#qa-532)、[QA-536](#qa-536)、[QA-537](#qa-537)、[QA-538](#qa-538)、[QA-548](#qa-548)、[QA-552](#qa-552)、[QA-553](#qa-553)、[QA-554](#qa-554)、[UI-054](#ui-054)、[UI-204](#ui-204)、[UI-209](#ui-209)、[UI-214](#ui-214)、[UI-221](#ui-221)、[UI-226](#ui-226)、[UI-229](#ui-229)、[UI-230](#ui-230)、[UI-231](#ui-231)、[UI-233](#ui-233)、[UI-235](#ui-235)、[UI-236](#ui-236)、[UI-237](#ui-237)、[UI-240](#ui-240)、[UI-248](#ui-248)、[UI-272](#ui-272)、[UI-280](#ui-280)
- `favorite`　[ACCESS-049](#access-049)、[ACCESS-051](#access-051)、[PUB-039](#pub-039)、[QA-114](#qa-114)、[QA-121](#qa-121)、[QA-136](#qa-136)、[QA-202](#qa-202)、[QA-308](#qa-308)
- `field`　[ACCESS-003](#access-003)、[ACCESS-004](#access-004)、[ACCESS-006](#access-006)、[ACCESS-007](#access-007)、[ACCESS-008](#access-008)、[ACCESS-009](#access-009)、[ACCESS-010](#access-010)、[ACCESS-011](#access-011)、[ACCESS-012](#access-012)、[ACCESS-013](#access-013)、[ACCESS-014](#access-014)、[ACCESS-024](#access-024)、[ACCESS-025](#access-025)、[ACCESS-027](#access-027)、[ACCESS-028](#access-028)、[ACCESS-029](#access-029)、[ACCESS-031](#access-031)、[ACCESS-040](#access-040)、[ACCESS-041](#access-041)、[ACCESS-042](#access-042)、[ACCESS-043](#access-043)、[ACCESS-044](#access-044)、[ACCESS-045](#access-045)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[ACCESS-048](#access-048)、[ACCESS-049](#access-049)、[ACCESS-051](#access-051)、[KNOW-003](#know-003)、[KNOW-004](#know-004)、[KNOW-005](#know-005)、[KNOW-006](#know-006)、[KNOW-035](#know-035)、[KNOW-038](#know-038)、[KNOW-039](#know-039)、[KNOW-041](#know-041)、[OPS-009](#ops-009)、[OPS-018](#ops-018)、[OPS-030](#ops-030)、[OPS-045](#ops-045)、[OPS-050](#ops-050)、[OPS-051](#ops-051)、[OPS-053](#ops-053)、[OPS-059](#ops-059)、[OPS-063](#ops-063)、[PUB-001](#pub-001)、[PUB-002](#pub-002)、[PUB-003](#pub-003)、[PUB-005](#pub-005)、[PUB-006](#pub-006)、[PUB-007](#pub-007)、[PUB-031](#pub-031)、[PUB-032](#pub-032)、[PUB-034](#pub-034)、[PUB-035](#pub-035)、[PUB-036](#pub-036)、[PUB-037](#pub-037)、[PUB-038](#pub-038)、[PUB-039](#pub-039)、[PUB-040](#pub-040)、[PUB-041](#pub-041)、[PUB-042](#pub-042)、[PUB-045](#pub-045)、[PUB-046](#pub-046)、[PUB-047](#pub-047)、[PUB-049](#pub-049)、[PUB-050](#pub-050)、[PUB-051](#pub-051)、[PUB-052](#pub-052)、[PUB-187](#pub-187)、[PUB-188](#pub-188)、[PUB-189](#pub-189)、[PUB-190](#pub-190)、[PUB-194](#pub-194)、[PUB-455](#pub-455)、[PUB-456](#pub-456)、[PUB-457](#pub-457)、[PUB-458](#pub-458)、[PUB-459](#pub-459)、[PUB-460](#pub-460)、[PUB-461](#pub-461)、[PUB-462](#pub-462)、[PUB-463](#pub-463)、[PUB-464](#pub-464)、[PUB-466](#pub-466)、[PUB-467](#pub-467)、[PUB-470](#pub-470)、[PUB-471](#pub-471)、[PUB-472](#pub-472)、[PUB-473](#pub-473)、[PUB-474](#pub-474)、[PUB-475](#pub-475)、[PUB-476](#pub-476)、[PUB-477](#pub-477)、[PUB-478](#pub-478)、[PUB-479](#pub-479)、[PUB-480](#pub-480)、[PUB-481](#pub-481)、[PUB-482](#pub-482)、[PUB-483](#pub-483)、[PUB-484](#pub-484)、[PUB-485](#pub-485)、[PUB-486](#pub-486)、[PUB-487](#pub-487)、[PUB-488](#pub-488)、[PUB-489](#pub-489)、[PUB-490](#pub-490)、[PUB-491](#pub-491)、[PUB-492](#pub-492)、[PUB-493](#pub-493)、[PUB-494](#pub-494)、[PUB-495](#pub-495)、[PUB-496](#pub-496)、[PUB-497](#pub-497)、[PUB-498](#pub-498)、[PUB-499](#pub-499)、[PUB-500](#pub-500)、[PUB-501](#pub-501)、[PUB-502](#pub-502)、[PUB-503](#pub-503)、[PUB-504](#pub-504)、[PUB-505](#pub-505)、[PUB-506](#pub-506)、[PUB-507](#pub-507)、[PUB-508](#pub-508)、[PUB-509](#pub-509)、[PUB-510](#pub-510)、[PUB-511](#pub-511)、[PUB-512](#pub-512)、[PUB-513](#pub-513)、[PUB-514](#pub-514)、[PUB-515](#pub-515)、[PUB-516](#pub-516)、[PUB-517](#pub-517)、[PUB-518](#pub-518)、[PUB-519](#pub-519)、[PUB-520](#pub-520)、[PUB-521](#pub-521)、[PUB-522](#pub-522)、[PUB-523](#pub-523)、[PUB-524](#pub-524)、[PUB-525](#pub-525)、[PUB-526](#pub-526)、[PUB-527](#pub-527)、[PUB-528](#pub-528)、[PUB-529](#pub-529)、[PUB-530](#pub-530)、[PUB-531](#pub-531)、[PUB-532](#pub-532)、[PUB-533](#pub-533)、[PUB-534](#pub-534)、[PUB-535](#pub-535)、[PUB-536](#pub-536)、[PUB-537](#pub-537)、[PUB-538](#pub-538)、[QA-029](#qa-029)、[QA-047](#qa-047)、[QA-072](#qa-072)、[QA-091](#qa-091)、[QA-093](#qa-093)、[QA-094](#qa-094)、[QA-095](#qa-095)、[QA-114](#qa-114)、[QA-121](#qa-121)、[QA-122](#qa-122)、[QA-127](#qa-127)、[QA-136](#qa-136)、[QA-138](#qa-138)、[QA-139](#qa-139)、[QA-141](#qa-141)、[QA-148](#qa-148)、[QA-154](#qa-154)、[QA-155](#qa-155)、[QA-156](#qa-156)、[QA-158](#qa-158)、[QA-161](#qa-161)、[QA-162](#qa-162)、[QA-165](#qa-165)、[QA-168](#qa-168)、[QA-169](#qa-169)、[QA-172](#qa-172)、[QA-173](#qa-173)、[QA-175](#qa-175)、[QA-176](#qa-176)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-187](#qa-187)、[QA-200](#qa-200)、[QA-202](#qa-202)、[QA-203](#qa-203)、[QA-210](#qa-210)、[QA-212](#qa-212)、[QA-214](#qa-214)、[QA-216](#qa-216)、[QA-218](#qa-218)、[QA-220](#qa-220)、[QA-230](#qa-230)、[QA-232](#qa-232)、[QA-240](#qa-240)、[QA-252](#qa-252)、[QA-253](#qa-253)、[QA-254](#qa-254)、[QA-262](#qa-262)、[QA-274](#qa-274)、[QA-284](#qa-284)、[QA-294](#qa-294)、[QA-296](#qa-296)、[QA-308](#qa-308)、[QA-320](#qa-320)、[QA-322](#qa-322)、[QA-328](#qa-328)、[QA-340](#qa-340)、[QA-348](#qa-348)、[QA-350](#qa-350)、[QA-352](#qa-352)、[QA-366](#qa-366)、[QA-374](#qa-374)、[QA-392](#qa-392)、[QA-413](#qa-413)、[QA-516](#qa-516)、[QA-532](#qa-532)、[QA-548](#qa-548)、[UI-054](#ui-054)、[UI-204](#ui-204)、[UI-209](#ui-209)、[UI-214](#ui-214)、[UI-221](#ui-221)、[UI-226](#ui-226)、[UI-229](#ui-229)、[UI-230](#ui-230)、[UI-231](#ui-231)、[UI-233](#ui-233)、[UI-235](#ui-235)、[UI-236](#ui-236)、[UI-237](#ui-237)、[UI-240](#ui-240)、[UI-248](#ui-248)、[UI-272](#ui-272)、[UI-280](#ui-280)
- `governance`　[ACCESS-002](#access-002)、[ACCESS-003](#access-003)、[ACCESS-004](#access-004)、[ACCESS-008](#access-008)、[ACCESS-009](#access-009)、[ACCESS-010](#access-010)、[ACCESS-011](#access-011)、[ACCESS-012](#access-012)、[ACCESS-014](#access-014)、[ACCESS-016](#access-016)、[ACCESS-024](#access-024)、[ACCESS-025](#access-025)、[ACCESS-027](#access-027)、[ACCESS-028](#access-028)、[ACCESS-029](#access-029)、[ACCESS-031](#access-031)、[ACCESS-040](#access-040)、[ACCESS-041](#access-041)、[ACCESS-042](#access-042)、[ACCESS-043](#access-043)、[ACCESS-044](#access-044)、[ACCESS-045](#access-045)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[ACCESS-048](#access-048)、[ACCESS-049](#access-049)、[ACCESS-051](#access-051)、[ACCESS-053](#access-053)、[ACCESS-054](#access-054)、[KNOW-003](#know-003)、[KNOW-004](#know-004)、[KNOW-005](#know-005)、[KNOW-006](#know-006)、[KNOW-035](#know-035)、[KNOW-036](#know-036)、[KNOW-038](#know-038)、[KNOW-041](#know-041)、[OPS-018](#ops-018)、[OPS-030](#ops-030)、[OPS-045](#ops-045)、[OPS-050](#ops-050)、[OPS-051](#ops-051)、[OPS-053](#ops-053)、[OPS-059](#ops-059)、[OPS-063](#ops-063)、[PUB-001](#pub-001)、[PUB-002](#pub-002)、[PUB-003](#pub-003)、[PUB-005](#pub-005)、[PUB-006](#pub-006)、[PUB-007](#pub-007)、[PUB-031](#pub-031)、[PUB-032](#pub-032)、[PUB-034](#pub-034)、[PUB-035](#pub-035)、[PUB-036](#pub-036)、[PUB-037](#pub-037)、[PUB-038](#pub-038)、[PUB-039](#pub-039)、[PUB-040](#pub-040)、[PUB-041](#pub-041)、[PUB-042](#pub-042)、[PUB-045](#pub-045)、[PUB-046](#pub-046)、[PUB-047](#pub-047)、[PUB-049](#pub-049)、[PUB-050](#pub-050)、[PUB-051](#pub-051)、[PUB-187](#pub-187)、[PUB-188](#pub-188)、[PUB-189](#pub-189)、[PUB-190](#pub-190)、[PUB-194](#pub-194)、[PUB-455](#pub-455)、[PUB-456](#pub-456)、[PUB-457](#pub-457)、[PUB-458](#pub-458)、[PUB-459](#pub-459)、[PUB-460](#pub-460)、[PUB-461](#pub-461)、[PUB-462](#pub-462)、[PUB-463](#pub-463)、[PUB-464](#pub-464)、[PUB-466](#pub-466)、[PUB-467](#pub-467)、[PUB-470](#pub-470)、[PUB-471](#pub-471)、[PUB-472](#pub-472)、[PUB-473](#pub-473)、[PUB-474](#pub-474)、[PUB-475](#pub-475)、[PUB-476](#pub-476)、[PUB-477](#pub-477)、[PUB-478](#pub-478)、[PUB-479](#pub-479)、[PUB-480](#pub-480)、[PUB-481](#pub-481)、[PUB-482](#pub-482)、[PUB-483](#pub-483)、[PUB-484](#pub-484)、[PUB-485](#pub-485)、[PUB-486](#pub-486)、[PUB-487](#pub-487)、[PUB-488](#pub-488)、[PUB-489](#pub-489)、[PUB-490](#pub-490)、[PUB-491](#pub-491)、[PUB-492](#pub-492)、[PUB-493](#pub-493)、[PUB-494](#pub-494)、[PUB-495](#pub-495)、[PUB-496](#pub-496)、[PUB-497](#pub-497)、[PUB-498](#pub-498)、[PUB-499](#pub-499)、[PUB-500](#pub-500)、[PUB-501](#pub-501)、[PUB-502](#pub-502)、[PUB-503](#pub-503)、[PUB-504](#pub-504)、[PUB-505](#pub-505)、[PUB-506](#pub-506)、[PUB-507](#pub-507)、[PUB-508](#pub-508)、[PUB-509](#pub-509)、[PUB-510](#pub-510)、[PUB-511](#pub-511)、[PUB-512](#pub-512)、[PUB-513](#pub-513)、[PUB-514](#pub-514)、[PUB-515](#pub-515)、[PUB-516](#pub-516)、[PUB-517](#pub-517)、[PUB-518](#pub-518)、[PUB-519](#pub-519)、[PUB-520](#pub-520)、[PUB-521](#pub-521)、[PUB-522](#pub-522)、[PUB-523](#pub-523)、[PUB-524](#pub-524)、[PUB-525](#pub-525)、[PUB-526](#pub-526)、[PUB-527](#pub-527)、[PUB-528](#pub-528)、[PUB-529](#pub-529)、[PUB-530](#pub-530)、[PUB-531](#pub-531)、[PUB-532](#pub-532)、[PUB-533](#pub-533)、[PUB-534](#pub-534)、[PUB-535](#pub-535)、[PUB-536](#pub-536)、[PUB-537](#pub-537)、[PUB-538](#pub-538)、[QA-029](#qa-029)、[QA-047](#qa-047)、[QA-048](#qa-048)、[QA-072](#qa-072)、[QA-091](#qa-091)、[QA-093](#qa-093)、[QA-094](#qa-094)、[QA-095](#qa-095)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-120](#qa-120)、[QA-121](#qa-121)、[QA-122](#qa-122)、[QA-127](#qa-127)、[QA-136](#qa-136)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-141](#qa-141)、[QA-148](#qa-148)、[QA-152](#qa-152)、[QA-154](#qa-154)、[QA-155](#qa-155)、[QA-156](#qa-156)、[QA-158](#qa-158)、[QA-161](#qa-161)、[QA-162](#qa-162)、[QA-165](#qa-165)、[QA-168](#qa-168)、[QA-169](#qa-169)、[QA-172](#qa-172)、[QA-173](#qa-173)、[QA-176](#qa-176)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-187](#qa-187)、[QA-198](#qa-198)、[QA-200](#qa-200)、[QA-202](#qa-202)、[QA-203](#qa-203)、[QA-210](#qa-210)、[QA-212](#qa-212)、[QA-214](#qa-214)、[QA-216](#qa-216)、[QA-218](#qa-218)、[QA-220](#qa-220)、[QA-224](#qa-224)、[QA-230](#qa-230)、[QA-232](#qa-232)、[QA-234](#qa-234)、[QA-238](#qa-238)、[QA-240](#qa-240)、[QA-252](#qa-252)、[QA-253](#qa-253)、[QA-254](#qa-254)、[QA-262](#qa-262)、[QA-274](#qa-274)、[QA-284](#qa-284)、[QA-294](#qa-294)、[QA-296](#qa-296)、[QA-308](#qa-308)、[QA-314](#qa-314)、[QA-320](#qa-320)、[QA-322](#qa-322)、[QA-328](#qa-328)、[QA-340](#qa-340)、[QA-348](#qa-348)、[QA-350](#qa-350)、[QA-352](#qa-352)、[QA-364](#qa-364)、[QA-366](#qa-366)、[QA-374](#qa-374)、[QA-376](#qa-376)、[QA-392](#qa-392)、[QA-413](#qa-413)、[QA-516](#qa-516)、[QA-518](#qa-518)、[QA-532](#qa-532)、[QA-536](#qa-536)、[QA-537](#qa-537)、[QA-538](#qa-538)、[QA-548](#qa-548)、[UI-054](#ui-054)、[UI-204](#ui-204)、[UI-209](#ui-209)、[UI-214](#ui-214)、[UI-221](#ui-221)、[UI-226](#ui-226)、[UI-229](#ui-229)、[UI-230](#ui-230)、[UI-231](#ui-231)、[UI-233](#ui-233)、[UI-235](#ui-235)、[UI-236](#ui-236)、[UI-237](#ui-237)、[UI-240](#ui-240)、[UI-248](#ui-248)、[UI-272](#ui-272)、[UI-280](#ui-280)
- `group`　[ACCESS-003](#access-003)、[ACCESS-004](#access-004)、[ACCESS-006](#access-006)、[ACCESS-007](#access-007)、[ACCESS-008](#access-008)、[ACCESS-009](#access-009)、[ACCESS-010](#access-010)、[ACCESS-011](#access-011)、[ACCESS-012](#access-012)、[ACCESS-013](#access-013)、[ACCESS-014](#access-014)、[ACCESS-024](#access-024)、[ACCESS-025](#access-025)、[ACCESS-027](#access-027)、[ACCESS-028](#access-028)、[ACCESS-029](#access-029)、[ACCESS-031](#access-031)、[ACCESS-040](#access-040)、[ACCESS-041](#access-041)、[ACCESS-042](#access-042)、[ACCESS-043](#access-043)、[ACCESS-044](#access-044)、[ACCESS-045](#access-045)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[ACCESS-048](#access-048)、[ACCESS-049](#access-049)、[ACCESS-051](#access-051)、[ACCESS-054](#access-054)、[KNOW-003](#know-003)、[KNOW-004](#know-004)、[KNOW-005](#know-005)、[KNOW-006](#know-006)、[KNOW-035](#know-035)、[KNOW-036](#know-036)、[KNOW-038](#know-038)、[KNOW-039](#know-039)、[KNOW-041](#know-041)、[OPS-009](#ops-009)、[OPS-016](#ops-016)、[OPS-018](#ops-018)、[OPS-030](#ops-030)、[OPS-042](#ops-042)、[OPS-045](#ops-045)、[OPS-050](#ops-050)、[OPS-051](#ops-051)、[OPS-053](#ops-053)、[OPS-058](#ops-058)、[OPS-059](#ops-059)、[OPS-063](#ops-063)、[PUB-001](#pub-001)、[PUB-002](#pub-002)、[PUB-003](#pub-003)、[PUB-005](#pub-005)、[PUB-006](#pub-006)、[PUB-007](#pub-007)、[PUB-031](#pub-031)、[PUB-032](#pub-032)、[PUB-034](#pub-034)、[PUB-035](#pub-035)、[PUB-036](#pub-036)、[PUB-037](#pub-037)、[PUB-038](#pub-038)、[PUB-039](#pub-039)、[PUB-040](#pub-040)、[PUB-041](#pub-041)、[PUB-042](#pub-042)、[PUB-045](#pub-045)、[PUB-046](#pub-046)、[PUB-047](#pub-047)、[PUB-049](#pub-049)、[PUB-050](#pub-050)、[PUB-051](#pub-051)、[PUB-052](#pub-052)、[PUB-187](#pub-187)、[PUB-188](#pub-188)、[PUB-189](#pub-189)、[PUB-190](#pub-190)、[PUB-194](#pub-194)、[PUB-455](#pub-455)、[PUB-456](#pub-456)、[PUB-457](#pub-457)、[PUB-458](#pub-458)、[PUB-459](#pub-459)、[PUB-460](#pub-460)、[PUB-461](#pub-461)、[PUB-462](#pub-462)、[PUB-463](#pub-463)、[PUB-464](#pub-464)、[PUB-466](#pub-466)、[PUB-467](#pub-467)、[PUB-470](#pub-470)、[PUB-471](#pub-471)、[PUB-472](#pub-472)、[PUB-473](#pub-473)、[PUB-474](#pub-474)、[PUB-475](#pub-475)、[PUB-476](#pub-476)、[PUB-477](#pub-477)、[PUB-478](#pub-478)、[PUB-479](#pub-479)、[PUB-480](#pub-480)、[PUB-481](#pub-481)、[PUB-482](#pub-482)、[PUB-483](#pub-483)、[PUB-484](#pub-484)、[PUB-485](#pub-485)、[PUB-486](#pub-486)、[PUB-487](#pub-487)、[PUB-488](#pub-488)、[PUB-489](#pub-489)、[PUB-490](#pub-490)、[PUB-491](#pub-491)、[PUB-492](#pub-492)、[PUB-493](#pub-493)、[PUB-494](#pub-494)、[PUB-495](#pub-495)、[PUB-496](#pub-496)、[PUB-497](#pub-497)、[PUB-498](#pub-498)、[PUB-499](#pub-499)、[PUB-500](#pub-500)、[PUB-501](#pub-501)、[PUB-502](#pub-502)、[PUB-503](#pub-503)、[PUB-504](#pub-504)、[PUB-505](#pub-505)、[PUB-506](#pub-506)、[PUB-507](#pub-507)、[PUB-508](#pub-508)、[PUB-509](#pub-509)、[PUB-510](#pub-510)、[PUB-511](#pub-511)、[PUB-512](#pub-512)、[PUB-513](#pub-513)、[PUB-514](#pub-514)、[PUB-515](#pub-515)、[PUB-516](#pub-516)、[PUB-517](#pub-517)、[PUB-518](#pub-518)、[PUB-519](#pub-519)、[PUB-520](#pub-520)、[PUB-521](#pub-521)、[PUB-522](#pub-522)、[PUB-523](#pub-523)、[PUB-524](#pub-524)、[PUB-525](#pub-525)、[PUB-526](#pub-526)、[PUB-527](#pub-527)、[PUB-528](#pub-528)、[PUB-529](#pub-529)、[PUB-530](#pub-530)、[PUB-531](#pub-531)、[PUB-532](#pub-532)、[PUB-533](#pub-533)、[PUB-534](#pub-534)、[PUB-535](#pub-535)、[PUB-536](#pub-536)、[PUB-537](#pub-537)、[PUB-538](#pub-538)、[QA-029](#qa-029)、[QA-047](#qa-047)、[QA-072](#qa-072)、[QA-091](#qa-091)、[QA-093](#qa-093)、[QA-095](#qa-095)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-121](#qa-121)、[QA-122](#qa-122)、[QA-127](#qa-127)、[QA-136](#qa-136)、[QA-138](#qa-138)、[QA-139](#qa-139)、[QA-141](#qa-141)、[QA-148](#qa-148)、[QA-152](#qa-152)、[QA-154](#qa-154)、[QA-155](#qa-155)、[QA-156](#qa-156)、[QA-158](#qa-158)、[QA-161](#qa-161)、[QA-162](#qa-162)、[QA-165](#qa-165)、[QA-168](#qa-168)、[QA-169](#qa-169)、[QA-172](#qa-172)、[QA-173](#qa-173)、[QA-175](#qa-175)、[QA-176](#qa-176)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-187](#qa-187)、[QA-198](#qa-198)、[QA-200](#qa-200)、[QA-202](#qa-202)、[QA-203](#qa-203)、[QA-210](#qa-210)、[QA-212](#qa-212)、[QA-214](#qa-214)、[QA-216](#qa-216)、[QA-218](#qa-218)、[QA-220](#qa-220)、[QA-225](#qa-225)、[QA-230](#qa-230)、[QA-232](#qa-232)、[QA-238](#qa-238)、[QA-240](#qa-240)、[QA-252](#qa-252)、[QA-253](#qa-253)、[QA-254](#qa-254)、[QA-262](#qa-262)、[QA-274](#qa-274)、[QA-284](#qa-284)、[QA-294](#qa-294)、[QA-296](#qa-296)、[QA-308](#qa-308)、[QA-314](#qa-314)、[QA-320](#qa-320)、[QA-322](#qa-322)、[QA-328](#qa-328)、[QA-340](#qa-340)、[QA-348](#qa-348)、[QA-350](#qa-350)、[QA-352](#qa-352)、[QA-364](#qa-364)、[QA-366](#qa-366)、[QA-374](#qa-374)、[QA-392](#qa-392)、[QA-413](#qa-413)、[QA-416](#qa-416)、[QA-516](#qa-516)、[QA-532](#qa-532)、[QA-536](#qa-536)、[QA-537](#qa-537)、[QA-538](#qa-538)、[QA-548](#qa-548)、[UI-054](#ui-054)、[UI-204](#ui-204)、[UI-209](#ui-209)、[UI-214](#ui-214)、[UI-221](#ui-221)、[UI-226](#ui-226)、[UI-229](#ui-229)、[UI-230](#ui-230)、[UI-231](#ui-231)、[UI-233](#ui-233)、[UI-235](#ui-235)、[UI-236](#ui-236)、[UI-237](#ui-237)、[UI-240](#ui-240)、[UI-248](#ui-248)、[UI-272](#ui-272)、[UI-280](#ui-280)
- `hidden-view`　[PUB-039](#pub-039)、[QA-114](#qa-114)、[QA-121](#qa-121)、[QA-136](#qa-136)、[QA-296](#qa-296)
- `index`　[ACCESS-003](#access-003)、[ACCESS-008](#access-008)、[ACCESS-031](#access-031)、[ACCESS-041](#access-041)、[KNOW-003](#know-003)、[KNOW-006](#know-006)、[KNOW-035](#know-035)、[KNOW-038](#know-038)、[KNOW-041](#know-041)、[OPS-016](#ops-016)、[OPS-042](#ops-042)、[OPS-050](#ops-050)、[OPS-051](#ops-051)、[OPS-053](#ops-053)、[PUB-035](#pub-035)、[PUB-037](#pub-037)、[PUB-038](#pub-038)、[PUB-042](#pub-042)、[PUB-050](#pub-050)、[PUB-189](#pub-189)、[PUB-463](#pub-463)、[PUB-535](#pub-535)、[QA-114](#qa-114)、[QA-121](#qa-121)、[QA-138](#qa-138)、[QA-156](#qa-156)、[QA-162](#qa-162)、[QA-212](#qa-212)、[QA-220](#qa-220)、[QA-225](#qa-225)、[QA-230](#qa-230)、[QA-240](#qa-240)、[QA-252](#qa-252)、[QA-253](#qa-253)、[QA-294](#qa-294)、[QA-296](#qa-296)、[QA-416](#qa-416)、[QA-536](#qa-536)、[QA-552](#qa-552)、[QA-553](#qa-553)、[QA-554](#qa-554)、[UI-054](#ui-054)、[UI-235](#ui-235)、[UI-236](#ui-236)、[UI-237](#ui-237)、[UI-280](#ui-280)
- `inquiry`　[ACCESS-012](#access-012)、[ACCESS-025](#access-025)、[ACCESS-031](#access-031)、[ACCESS-042](#access-042)、[ACCESS-043](#access-043)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[ACCESS-051](#access-051)、[ACCESS-054](#access-054)、[KNOW-036](#know-036)、[OPS-030](#ops-030)、[OPS-045](#ops-045)、[PUB-038](#pub-038)、[PUB-040](#pub-040)、[PUB-050](#pub-050)、[QA-072](#qa-072)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-136](#qa-136)、[QA-139](#qa-139)、[QA-161](#qa-161)、[QA-187](#qa-187)、[QA-198](#qa-198)、[QA-202](#qa-202)、[QA-240](#qa-240)、[QA-262](#qa-262)、[QA-314](#qa-314)、[QA-364](#qa-364)、[QA-374](#qa-374)、[QA-536](#qa-536)
- `inquiry-audit`　[ACCESS-031](#access-031)、[ACCESS-051](#access-051)、[KNOW-036](#know-036)、[OPS-030](#ops-030)、[OPS-045](#ops-045)、[QA-072](#qa-072)、[QA-114](#qa-114)、[QA-139](#qa-139)、[QA-187](#qa-187)
- `inquiry-notice`　[ACCESS-031](#access-031)、[OPS-045](#ops-045)、[QA-072](#qa-072)、[QA-114](#qa-114)、[QA-139](#qa-139)
- `notice`　[ACCESS-029](#access-029)、[ACCESS-042](#access-042)、[ACCESS-049](#access-049)、[ACCESS-051](#access-051)、[KNOW-006](#know-006)、[KNOW-041](#know-041)、[OPS-016](#ops-016)、[OPS-045](#ops-045)、[OPS-050](#ops-050)、[PUB-035](#pub-035)、[PUB-037](#pub-037)、[PUB-038](#pub-038)、[PUB-040](#pub-040)、[PUB-041](#pub-041)、[PUB-042](#pub-042)、[PUB-050](#pub-050)、[PUB-052](#pub-052)、[PUB-189](#pub-189)、[PUB-463](#pub-463)、[QA-114](#qa-114)、[QA-121](#qa-121)、[QA-136](#qa-136)、[QA-138](#qa-138)、[QA-139](#qa-139)、[QA-152](#qa-152)、[QA-156](#qa-156)、[QA-162](#qa-162)、[QA-202](#qa-202)、[QA-212](#qa-212)、[QA-220](#qa-220)、[QA-230](#qa-230)、[QA-252](#qa-252)、[QA-253](#qa-253)、[QA-262](#qa-262)、[QA-294](#qa-294)、[QA-296](#qa-296)、[QA-416](#qa-416)、[QA-536](#qa-536)、[UI-235](#ui-235)、[UI-236](#ui-236)
- `office-draft`　[ACCESS-051](#access-051)、[PUB-455](#pub-455)、[PUB-456](#pub-456)、[PUB-457](#pub-457)、[PUB-458](#pub-458)、[PUB-459](#pub-459)、[PUB-460](#pub-460)、[PUB-461](#pub-461)、[PUB-462](#pub-462)、[PUB-463](#pub-463)、[PUB-464](#pub-464)、[PUB-466](#pub-466)、[PUB-467](#pub-467)、[PUB-470](#pub-470)、[PUB-471](#pub-471)、[PUB-472](#pub-472)、[PUB-473](#pub-473)、[PUB-474](#pub-474)、[PUB-475](#pub-475)、[PUB-476](#pub-476)、[PUB-477](#pub-477)、[PUB-478](#pub-478)、[PUB-479](#pub-479)、[PUB-480](#pub-480)、[PUB-481](#pub-481)、[PUB-482](#pub-482)、[PUB-483](#pub-483)、[PUB-484](#pub-484)、[PUB-485](#pub-485)、[PUB-486](#pub-486)、[PUB-487](#pub-487)、[PUB-488](#pub-488)、[PUB-489](#pub-489)、[PUB-490](#pub-490)、[PUB-491](#pub-491)、[PUB-492](#pub-492)、[PUB-493](#pub-493)、[PUB-494](#pub-494)、[PUB-495](#pub-495)、[PUB-496](#pub-496)、[PUB-497](#pub-497)、[PUB-498](#pub-498)、[PUB-499](#pub-499)、[PUB-500](#pub-500)、[PUB-501](#pub-501)、[PUB-502](#pub-502)、[PUB-503](#pub-503)、[PUB-504](#pub-504)、[PUB-505](#pub-505)、[PUB-506](#pub-506)、[PUB-507](#pub-507)、[PUB-508](#pub-508)、[PUB-509](#pub-509)、[PUB-510](#pub-510)、[PUB-511](#pub-511)、[PUB-512](#pub-512)、[PUB-513](#pub-513)、[PUB-514](#pub-514)、[PUB-515](#pub-515)、[PUB-516](#pub-516)、[PUB-517](#pub-517)、[PUB-518](#pub-518)、[PUB-519](#pub-519)、[PUB-520](#pub-520)、[PUB-521](#pub-521)、[PUB-522](#pub-522)、[PUB-523](#pub-523)、[PUB-524](#pub-524)、[PUB-525](#pub-525)、[PUB-526](#pub-526)、[PUB-527](#pub-527)、[PUB-528](#pub-528)、[PUB-529](#pub-529)、[PUB-530](#pub-530)、[PUB-531](#pub-531)、[PUB-532](#pub-532)、[PUB-533](#pub-533)、[PUB-534](#pub-534)、[PUB-535](#pub-535)、[PUB-536](#pub-536)、[PUB-537](#pub-537)、[PUB-538](#pub-538)、[QA-114](#qa-114)
- `office-operation`　[PUB-457](#pub-457)、[PUB-460](#pub-460)、[PUB-461](#pub-461)、[PUB-462](#pub-462)、[PUB-463](#pub-463)、[PUB-466](#pub-466)、[PUB-467](#pub-467)、[PUB-470](#pub-470)、[PUB-471](#pub-471)、[PUB-472](#pub-472)、[PUB-473](#pub-473)、[PUB-474](#pub-474)、[PUB-475](#pub-475)、[PUB-476](#pub-476)、[PUB-477](#pub-477)、[PUB-478](#pub-478)、[PUB-479](#pub-479)、[PUB-480](#pub-480)、[PUB-481](#pub-481)、[PUB-482](#pub-482)、[PUB-483](#pub-483)、[PUB-484](#pub-484)、[PUB-485](#pub-485)、[PUB-486](#pub-486)、[PUB-487](#pub-487)、[PUB-488](#pub-488)、[PUB-489](#pub-489)、[PUB-490](#pub-490)、[PUB-491](#pub-491)、[PUB-492](#pub-492)、[PUB-493](#pub-493)、[PUB-494](#pub-494)、[PUB-495](#pub-495)、[PUB-496](#pub-496)、[PUB-498](#pub-498)、[PUB-499](#pub-499)、[PUB-500](#pub-500)、[PUB-501](#pub-501)、[PUB-502](#pub-502)、[PUB-503](#pub-503)、[PUB-504](#pub-504)、[PUB-505](#pub-505)、[PUB-506](#pub-506)、[PUB-507](#pub-507)、[PUB-508](#pub-508)、[PUB-509](#pub-509)、[PUB-510](#pub-510)、[PUB-511](#pub-511)、[PUB-512](#pub-512)、[PUB-513](#pub-513)、[PUB-514](#pub-514)、[PUB-515](#pub-515)、[PUB-516](#pub-516)、[PUB-517](#pub-517)、[PUB-518](#pub-518)、[PUB-519](#pub-519)、[PUB-520](#pub-520)、[PUB-521](#pub-521)、[PUB-522](#pub-522)、[PUB-523](#pub-523)、[PUB-524](#pub-524)、[PUB-525](#pub-525)、[PUB-526](#pub-526)、[PUB-527](#pub-527)、[PUB-528](#pub-528)、[PUB-529](#pub-529)、[PUB-530](#pub-530)、[PUB-531](#pub-531)、[PUB-532](#pub-532)、[PUB-533](#pub-533)、[PUB-534](#pub-534)、[PUB-535](#pub-535)、[PUB-536](#pub-536)、[PUB-537](#pub-537)、[PUB-538](#pub-538)、[QA-114](#qa-114)
- `office-presence`　[ACCESS-051](#access-051)、[PUB-470](#pub-470)、[PUB-472](#pub-472)、[QA-114](#qa-114)
- `org-audit`　[ACCESS-012](#access-012)、[ACCESS-025](#access-025)、[ACCESS-027](#access-027)、[ACCESS-028](#access-028)、[ACCESS-031](#access-031)、[ACCESS-043](#access-043)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[ACCESS-054](#access-054)、[PUB-051](#pub-051)、[QA-072](#qa-072)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-122](#qa-122)、[QA-139](#qa-139)、[QA-161](#qa-161)、[QA-198](#qa-198)、[QA-202](#qa-202)、[QA-314](#qa-314)、[QA-364](#qa-364)、[QA-516](#qa-516)、[QA-536](#qa-536)
- `outbox`　[ACCESS-003](#access-003)、[ACCESS-008](#access-008)、[ACCESS-009](#access-009)、[ACCESS-010](#access-010)、[ACCESS-011](#access-011)、[ACCESS-012](#access-012)、[ACCESS-014](#access-014)、[ACCESS-029](#access-029)、[ACCESS-031](#access-031)、[ACCESS-040](#access-040)、[ACCESS-041](#access-041)、[ACCESS-042](#access-042)、[ACCESS-044](#access-044)、[ACCESS-045](#access-045)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[ACCESS-048](#access-048)、[KNOW-003](#know-003)、[KNOW-004](#know-004)、[KNOW-005](#know-005)、[KNOW-006](#know-006)、[KNOW-035](#know-035)、[KNOW-038](#know-038)、[KNOW-041](#know-041)、[OPS-016](#ops-016)、[OPS-018](#ops-018)、[OPS-030](#ops-030)、[OPS-050](#ops-050)、[OPS-051](#ops-051)、[OPS-053](#ops-053)、[OPS-059](#ops-059)、[PUB-001](#pub-001)、[PUB-005](#pub-005)、[PUB-006](#pub-006)、[PUB-031](#pub-031)、[PUB-032](#pub-032)、[PUB-034](#pub-034)、[PUB-035](#pub-035)、[PUB-037](#pub-037)、[PUB-038](#pub-038)、[PUB-039](#pub-039)、[PUB-041](#pub-041)、[PUB-042](#pub-042)、[PUB-045](#pub-045)、[PUB-046](#pub-046)、[PUB-047](#pub-047)、[PUB-049](#pub-049)、[PUB-050](#pub-050)、[PUB-051](#pub-051)、[PUB-187](#pub-187)、[PUB-188](#pub-188)、[PUB-189](#pub-189)、[PUB-190](#pub-190)、[PUB-194](#pub-194)、[PUB-461](#pub-461)、[PUB-463](#pub-463)、[PUB-466](#pub-466)、[PUB-467](#pub-467)、[PUB-472](#pub-472)、[PUB-496](#pub-496)、[PUB-503](#pub-503)、[PUB-517](#pub-517)、[PUB-526](#pub-526)、[PUB-535](#pub-535)、[PUB-536](#pub-536)、[PUB-538](#pub-538)、[QA-047](#qa-047)、[QA-091](#qa-091)、[QA-093](#qa-093)、[QA-095](#qa-095)、[QA-114](#qa-114)、[QA-121](#qa-121)、[QA-122](#qa-122)、[QA-127](#qa-127)、[QA-136](#qa-136)、[QA-139](#qa-139)、[QA-141](#qa-141)、[QA-148](#qa-148)、[QA-155](#qa-155)、[QA-156](#qa-156)、[QA-158](#qa-158)、[QA-161](#qa-161)、[QA-162](#qa-162)、[QA-165](#qa-165)、[QA-168](#qa-168)、[QA-169](#qa-169)、[QA-172](#qa-172)、[QA-173](#qa-173)、[QA-176](#qa-176)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-187](#qa-187)、[QA-200](#qa-200)、[QA-202](#qa-202)、[QA-203](#qa-203)、[QA-210](#qa-210)、[QA-212](#qa-212)、[QA-214](#qa-214)、[QA-216](#qa-216)、[QA-218](#qa-218)、[QA-220](#qa-220)、[QA-230](#qa-230)、[QA-232](#qa-232)、[QA-240](#qa-240)、[QA-252](#qa-252)、[QA-253](#qa-253)、[QA-254](#qa-254)、[QA-262](#qa-262)、[QA-274](#qa-274)、[QA-284](#qa-284)、[QA-294](#qa-294)、[QA-296](#qa-296)、[QA-308](#qa-308)、[QA-320](#qa-320)、[QA-322](#qa-322)、[QA-328](#qa-328)、[QA-340](#qa-340)、[QA-348](#qa-348)、[QA-350](#qa-350)、[QA-352](#qa-352)、[QA-366](#qa-366)、[QA-392](#qa-392)、[QA-413](#qa-413)、[QA-416](#qa-416)、[QA-512](#qa-512)、[QA-516](#qa-516)、[QA-532](#qa-532)、[QA-536](#qa-536)、[QA-537](#qa-537)、[QA-538](#qa-538)、[QA-548](#qa-548)、[UI-054](#ui-054)、[UI-204](#ui-204)、[UI-209](#ui-209)、[UI-214](#ui-214)、[UI-221](#ui-221)、[UI-226](#ui-226)、[UI-229](#ui-229)、[UI-230](#ui-230)、[UI-231](#ui-231)、[UI-233](#ui-233)、[UI-235](#ui-235)、[UI-236](#ui-236)、[UI-237](#ui-237)、[UI-240](#ui-240)、[UI-248](#ui-248)、[UI-272](#ui-272)、[UI-280](#ui-280)
- `personal-draft`　[ACCESS-049](#access-049)、[ACCESS-051](#access-051)、[PUB-042](#pub-042)、[PUB-046](#pub-046)、[PUB-188](#pub-188)、[PUB-189](#pub-189)、[PUB-190](#pub-190)、[PUB-194](#pub-194)、[QA-093](#qa-093)、[QA-114](#qa-114)、[QA-127](#qa-127)、[QA-136](#qa-136)、[QA-152](#qa-152)、[QA-158](#qa-158)、[QA-162](#qa-162)、[QA-168](#qa-168)、[QA-176](#qa-176)、[QA-203](#qa-203)、[QA-212](#qa-212)、[QA-216](#qa-216)、[QA-232](#qa-232)、[QA-252](#qa-252)、[QA-274](#qa-274)、[QA-284](#qa-284)、[QA-328](#qa-328)、[QA-352](#qa-352)、[QA-366](#qa-366)、[UI-204](#ui-204)、[UI-209](#ui-209)、[UI-214](#ui-214)、[UI-221](#ui-221)、[UI-226](#ui-226)、[UI-229](#ui-229)、[UI-230](#ui-230)、[UI-233](#ui-233)、[UI-240](#ui-240)、[UI-248](#ui-248)、[UI-272](#ui-272)、[UI-280](#ui-280)
- `personal-draft-file`　[PUB-046](#pub-046)、[QA-093](#qa-093)、[QA-114](#qa-114)、[QA-136](#qa-136)、[QA-168](#qa-168)、[QA-176](#qa-176)、[QA-203](#qa-203)、[QA-212](#qa-212)、[QA-232](#qa-232)、[QA-274](#qa-274)
- `policy`　[ACCESS-003](#access-003)、[ACCESS-004](#access-004)、[ACCESS-008](#access-008)、[ACCESS-009](#access-009)、[ACCESS-010](#access-010)、[ACCESS-011](#access-011)、[ACCESS-012](#access-012)、[ACCESS-014](#access-014)、[ACCESS-025](#access-025)、[ACCESS-027](#access-027)、[ACCESS-028](#access-028)、[ACCESS-029](#access-029)、[ACCESS-031](#access-031)、[ACCESS-040](#access-040)、[ACCESS-041](#access-041)、[ACCESS-042](#access-042)、[ACCESS-043](#access-043)、[ACCESS-044](#access-044)、[ACCESS-045](#access-045)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[ACCESS-048](#access-048)、[ACCESS-049](#access-049)、[ACCESS-051](#access-051)、[ACCESS-054](#access-054)、[KNOW-003](#know-003)、[KNOW-004](#know-004)、[KNOW-005](#know-005)、[KNOW-006](#know-006)、[KNOW-035](#know-035)、[KNOW-038](#know-038)、[KNOW-041](#know-041)、[OPS-014](#ops-014)、[OPS-018](#ops-018)、[OPS-030](#ops-030)、[OPS-042](#ops-042)、[OPS-050](#ops-050)、[OPS-051](#ops-051)、[OPS-053](#ops-053)、[OPS-059](#ops-059)、[OPS-063](#ops-063)、[PUB-001](#pub-001)、[PUB-002](#pub-002)、[PUB-003](#pub-003)、[PUB-005](#pub-005)、[PUB-006](#pub-006)、[PUB-007](#pub-007)、[PUB-031](#pub-031)、[PUB-032](#pub-032)、[PUB-034](#pub-034)、[PUB-035](#pub-035)、[PUB-036](#pub-036)、[PUB-037](#pub-037)、[PUB-038](#pub-038)、[PUB-039](#pub-039)、[PUB-040](#pub-040)、[PUB-041](#pub-041)、[PUB-042](#pub-042)、[PUB-045](#pub-045)、[PUB-046](#pub-046)、[PUB-047](#pub-047)、[PUB-049](#pub-049)、[PUB-050](#pub-050)、[PUB-051](#pub-051)、[PUB-187](#pub-187)、[PUB-188](#pub-188)、[PUB-189](#pub-189)、[PUB-190](#pub-190)、[PUB-194](#pub-194)、[PUB-455](#pub-455)、[PUB-456](#pub-456)、[PUB-457](#pub-457)、[PUB-458](#pub-458)、[PUB-459](#pub-459)、[PUB-460](#pub-460)、[PUB-461](#pub-461)、[PUB-462](#pub-462)、[PUB-463](#pub-463)、[PUB-464](#pub-464)、[PUB-466](#pub-466)、[PUB-467](#pub-467)、[PUB-470](#pub-470)、[PUB-471](#pub-471)、[PUB-472](#pub-472)、[PUB-473](#pub-473)、[PUB-474](#pub-474)、[PUB-475](#pub-475)、[PUB-476](#pub-476)、[PUB-477](#pub-477)、[PUB-478](#pub-478)、[PUB-479](#pub-479)、[PUB-480](#pub-480)、[PUB-481](#pub-481)、[PUB-482](#pub-482)、[PUB-483](#pub-483)、[PUB-484](#pub-484)、[PUB-485](#pub-485)、[PUB-486](#pub-486)、[PUB-487](#pub-487)、[PUB-488](#pub-488)、[PUB-489](#pub-489)、[PUB-490](#pub-490)、[PUB-491](#pub-491)、[PUB-492](#pub-492)、[PUB-493](#pub-493)、[PUB-494](#pub-494)、[PUB-495](#pub-495)、[PUB-496](#pub-496)、[PUB-497](#pub-497)、[PUB-498](#pub-498)、[PUB-499](#pub-499)、[PUB-500](#pub-500)、[PUB-501](#pub-501)、[PUB-502](#pub-502)、[PUB-503](#pub-503)、[PUB-504](#pub-504)、[PUB-505](#pub-505)、[PUB-506](#pub-506)、[PUB-507](#pub-507)、[PUB-508](#pub-508)、[PUB-509](#pub-509)、[PUB-510](#pub-510)、[PUB-511](#pub-511)、[PUB-512](#pub-512)、[PUB-513](#pub-513)、[PUB-514](#pub-514)、[PUB-515](#pub-515)、[PUB-516](#pub-516)、[PUB-517](#pub-517)、[PUB-518](#pub-518)、[PUB-519](#pub-519)、[PUB-520](#pub-520)、[PUB-521](#pub-521)、[PUB-522](#pub-522)、[PUB-523](#pub-523)、[PUB-524](#pub-524)、[PUB-525](#pub-525)、[PUB-526](#pub-526)、[PUB-527](#pub-527)、[PUB-528](#pub-528)、[PUB-529](#pub-529)、[PUB-530](#pub-530)、[PUB-531](#pub-531)、[PUB-532](#pub-532)、[PUB-533](#pub-533)、[PUB-534](#pub-534)、[PUB-535](#pub-535)、[PUB-536](#pub-536)、[PUB-537](#pub-537)、[PUB-538](#pub-538)、[QA-029](#qa-029)、[QA-047](#qa-047)、[QA-072](#qa-072)、[QA-091](#qa-091)、[QA-093](#qa-093)、[QA-095](#qa-095)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-121](#qa-121)、[QA-122](#qa-122)、[QA-127](#qa-127)、[QA-136](#qa-136)、[QA-139](#qa-139)、[QA-141](#qa-141)、[QA-148](#qa-148)、[QA-155](#qa-155)、[QA-156](#qa-156)、[QA-158](#qa-158)、[QA-161](#qa-161)、[QA-162](#qa-162)、[QA-165](#qa-165)、[QA-168](#qa-168)、[QA-169](#qa-169)、[QA-172](#qa-172)、[QA-173](#qa-173)、[QA-176](#qa-176)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-187](#qa-187)、[QA-198](#qa-198)、[QA-200](#qa-200)、[QA-202](#qa-202)、[QA-203](#qa-203)、[QA-210](#qa-210)、[QA-212](#qa-212)、[QA-214](#qa-214)、[QA-216](#qa-216)、[QA-218](#qa-218)、[QA-220](#qa-220)、[QA-225](#qa-225)、[QA-230](#qa-230)、[QA-232](#qa-232)、[QA-240](#qa-240)、[QA-252](#qa-252)、[QA-253](#qa-253)、[QA-254](#qa-254)、[QA-262](#qa-262)、[QA-274](#qa-274)、[QA-284](#qa-284)、[QA-294](#qa-294)、[QA-296](#qa-296)、[QA-308](#qa-308)、[QA-314](#qa-314)、[QA-320](#qa-320)、[QA-322](#qa-322)、[QA-328](#qa-328)、[QA-340](#qa-340)、[QA-348](#qa-348)、[QA-350](#qa-350)、[QA-352](#qa-352)、[QA-364](#qa-364)、[QA-366](#qa-366)、[QA-392](#qa-392)、[QA-413](#qa-413)、[QA-516](#qa-516)、[QA-532](#qa-532)、[QA-536](#qa-536)、[QA-537](#qa-537)、[QA-548](#qa-548)、[UI-054](#ui-054)、[UI-204](#ui-204)、[UI-209](#ui-209)、[UI-214](#ui-214)、[UI-221](#ui-221)、[UI-226](#ui-226)、[UI-229](#ui-229)、[UI-230](#ui-230)、[UI-231](#ui-231)、[UI-233](#ui-233)、[UI-235](#ui-235)、[UI-236](#ui-236)、[UI-237](#ui-237)、[UI-240](#ui-240)、[UI-248](#ui-248)、[UI-272](#ui-272)、[UI-280](#ui-280)
- `profile`　[ACCESS-012](#access-012)、[ACCESS-024](#access-024)、[ACCESS-025](#access-025)、[ACCESS-028](#access-028)、[ACCESS-031](#access-031)、[ACCESS-043](#access-043)、[ACCESS-044](#access-044)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[ACCESS-049](#access-049)、[ACCESS-051](#access-051)、[ACCESS-053](#access-053)、[ACCESS-054](#access-054)、[OPS-051](#ops-051)、[OPS-053](#ops-053)、[PUB-040](#pub-040)、[PUB-041](#pub-041)、[PUB-051](#pub-051)、[PUB-052](#pub-052)、[QA-091](#qa-091)、[QA-114](#qa-114)、[QA-118](#qa-118)、[QA-121](#qa-121)、[QA-138](#qa-138)、[QA-139](#qa-139)、[QA-140](#qa-140)、[QA-161](#qa-161)、[QA-182](#qa-182)、[QA-198](#qa-198)、[QA-202](#qa-202)、[QA-210](#qa-210)、[QA-224](#qa-224)、[QA-234](#qa-234)、[QA-244](#qa-244)、[QA-254](#qa-254)、[QA-314](#qa-314)、[QA-322](#qa-322)、[QA-364](#qa-364)、[QA-366](#qa-366)、[QA-374](#qa-374)、[QA-512](#qa-512)、[QA-516](#qa-516)、[QA-518](#qa-518)、[QA-524](#qa-524)、[QA-526](#qa-526)、[QA-532](#qa-532)、[QA-536](#qa-536)、[QA-537](#qa-537)、[QA-538](#qa-538)、[QA-548](#qa-548)
- `read-receipt`　[ACCESS-042](#access-042)、[ACCESS-051](#access-051)、[OPS-045](#ops-045)、[PUB-038](#pub-038)、[PUB-040](#pub-040)、[PUB-050](#pub-050)、[QA-114](#qa-114)、[QA-136](#qa-136)、[QA-139](#qa-139)、[QA-202](#qa-202)、[QA-262](#qa-262)、[QA-296](#qa-296)
- `rev`　[ACCESS-003](#access-003)、[ACCESS-004](#access-004)、[ACCESS-008](#access-008)、[ACCESS-009](#access-009)、[ACCESS-010](#access-010)、[ACCESS-011](#access-011)、[ACCESS-012](#access-012)、[ACCESS-014](#access-014)、[ACCESS-029](#access-029)、[ACCESS-031](#access-031)、[ACCESS-040](#access-040)、[ACCESS-041](#access-041)、[ACCESS-042](#access-042)、[ACCESS-043](#access-043)、[ACCESS-044](#access-044)、[ACCESS-045](#access-045)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[ACCESS-048](#access-048)、[ACCESS-049](#access-049)、[ACCESS-051](#access-051)、[KNOW-003](#know-003)、[KNOW-004](#know-004)、[KNOW-005](#know-005)、[KNOW-006](#know-006)、[KNOW-035](#know-035)、[KNOW-038](#know-038)、[KNOW-041](#know-041)、[OPS-009](#ops-009)、[OPS-016](#ops-016)、[OPS-018](#ops-018)、[OPS-030](#ops-030)、[OPS-042](#ops-042)、[OPS-050](#ops-050)、[OPS-051](#ops-051)、[OPS-053](#ops-053)、[OPS-059](#ops-059)、[PUB-001](#pub-001)、[PUB-002](#pub-002)、[PUB-003](#pub-003)、[PUB-005](#pub-005)、[PUB-006](#pub-006)、[PUB-007](#pub-007)、[PUB-031](#pub-031)、[PUB-032](#pub-032)、[PUB-034](#pub-034)、[PUB-035](#pub-035)、[PUB-036](#pub-036)、[PUB-037](#pub-037)、[PUB-038](#pub-038)、[PUB-039](#pub-039)、[PUB-040](#pub-040)、[PUB-041](#pub-041)、[PUB-042](#pub-042)、[PUB-045](#pub-045)、[PUB-046](#pub-046)、[PUB-047](#pub-047)、[PUB-049](#pub-049)、[PUB-050](#pub-050)、[PUB-051](#pub-051)、[PUB-052](#pub-052)、[PUB-187](#pub-187)、[PUB-188](#pub-188)、[PUB-189](#pub-189)、[PUB-190](#pub-190)、[PUB-194](#pub-194)、[PUB-461](#pub-461)、[PUB-463](#pub-463)、[PUB-466](#pub-466)、[PUB-467](#pub-467)、[PUB-472](#pub-472)、[PUB-496](#pub-496)、[PUB-503](#pub-503)、[PUB-517](#pub-517)、[PUB-526](#pub-526)、[PUB-535](#pub-535)、[PUB-536](#pub-536)、[PUB-538](#pub-538)、[QA-029](#qa-029)、[QA-047](#qa-047)、[QA-091](#qa-091)、[QA-093](#qa-093)、[QA-095](#qa-095)、[QA-114](#qa-114)、[QA-121](#qa-121)、[QA-122](#qa-122)、[QA-127](#qa-127)、[QA-136](#qa-136)、[QA-138](#qa-138)、[QA-139](#qa-139)、[QA-141](#qa-141)、[QA-148](#qa-148)、[QA-152](#qa-152)、[QA-155](#qa-155)、[QA-156](#qa-156)、[QA-158](#qa-158)、[QA-161](#qa-161)、[QA-162](#qa-162)、[QA-165](#qa-165)、[QA-168](#qa-168)、[QA-169](#qa-169)、[QA-172](#qa-172)、[QA-173](#qa-173)、[QA-175](#qa-175)、[QA-176](#qa-176)、[QA-182](#qa-182)、[QA-185](#qa-185)、[QA-187](#qa-187)、[QA-200](#qa-200)、[QA-202](#qa-202)、[QA-203](#qa-203)、[QA-210](#qa-210)、[QA-212](#qa-212)、[QA-214](#qa-214)、[QA-216](#qa-216)、[QA-218](#qa-218)、[QA-220](#qa-220)、[QA-225](#qa-225)、[QA-230](#qa-230)、[QA-232](#qa-232)、[QA-240](#qa-240)、[QA-252](#qa-252)、[QA-253](#qa-253)、[QA-254](#qa-254)、[QA-262](#qa-262)、[QA-274](#qa-274)、[QA-284](#qa-284)、[QA-294](#qa-294)、[QA-296](#qa-296)、[QA-308](#qa-308)、[QA-320](#qa-320)、[QA-322](#qa-322)、[QA-328](#qa-328)、[QA-340](#qa-340)、[QA-348](#qa-348)、[QA-350](#qa-350)、[QA-352](#qa-352)、[QA-366](#qa-366)、[QA-392](#qa-392)、[QA-413](#qa-413)、[QA-416](#qa-416)、[QA-516](#qa-516)、[QA-532](#qa-532)、[QA-536](#qa-536)、[QA-537](#qa-537)、[QA-538](#qa-538)、[QA-548](#qa-548)、[UI-054](#ui-054)、[UI-204](#ui-204)、[UI-209](#ui-209)、[UI-214](#ui-214)、[UI-221](#ui-221)、[UI-226](#ui-226)、[UI-229](#ui-229)、[UI-230](#ui-230)、[UI-231](#ui-231)、[UI-233](#ui-233)、[UI-235](#ui-235)、[UI-236](#ui-236)、[UI-237](#ui-237)、[UI-240](#ui-240)、[UI-248](#ui-248)、[UI-272](#ui-272)、[UI-280](#ui-280)
- `review`　[ACCESS-051](#access-051)、[KNOW-004](#know-004)、[KNOW-005](#know-005)、[QA-114](#qa-114)、[QA-122](#qa-122)、[QA-139](#qa-139)、[QA-185](#qa-185)、[QA-322](#qa-322)、[QA-366](#qa-366)
- `rule`　[ACCESS-027](#access-027)、[ACCESS-028](#access-028)、[ACCESS-031](#access-031)、[ACCESS-047](#access-047)、[ACCESS-051](#access-051)、[KNOW-004](#know-004)、[KNOW-005](#know-005)、[KNOW-006](#know-006)、[PUB-051](#pub-051)、[QA-029](#qa-029)、[QA-072](#qa-072)、[QA-093](#qa-093)、[QA-114](#qa-114)、[QA-122](#qa-122)、[QA-139](#qa-139)、[QA-185](#qa-185)、[QA-322](#qa-322)、[QA-366](#qa-366)、[QA-536](#qa-536)

### ACCESS-001

ログイン元でコードを交換したときだけ画面専用Cookieを発行し、更新資格はブラウザーに返さない。

- 前提　本人と参照先の組織を識別できる　単体
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 入口　`packages.backend.src.browser_session.handler`
- 実測　検査式 9、実装位置 4、SQL 0
- [`tests/test_operations.py::test_browser_session_exchange`](items/tests-test_operations-py--test_browser_session_exchange-8cabb55e0c.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-002

接続元の検査と入力の検査は権限を変更しない。

- 前提　本人と参照先の組織を識別できる　HTTP結合
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 通信　`POST /api/documents/{key}/revisions`、`POST /api/rules`
- 論理種別　`governance`
- 実測　検査式 3、実装位置 26、SQL 1
- [`tests/test_api.py::test_validation`](items/tests-test_api-py--test_validation-4436555e95.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### ACCESS-003

閲覧権の取消が一覧・検索・添付・作業版に反映される。

- 前提　本人と参照先の組織を識別できる　状態遷移・実装再生
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`outbox`、`policy`、`rev`
- 実測　検査式 9、実装位置 76、SQL 23
- [`tests/test_publication.py::test_visibility`](items/tests-test_publication-py--test_visibility-e0d4cee9b6.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-004

上位方針の追加後は旧経路の承認を止め、現在の設定で再提出する。

- 前提　本人と参照先の組織を識別できる　状態遷移・実装再生
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`policy`、`rev`
- 実測　検査式 4、実装位置 53、SQL 17
- [`tests/test_publication.py::test_policy_changes`](items/tests-test_publication-py--test_policy_changes-1fb441cfa6.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-005

アクセス用トークンと監査グループの所属をAPI Gatewayのクレームから読む。

- 前提　本人と参照先の組織を識別できる　単体・認可結合
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 実測　検査式 5、実装位置 4、SQL 0
- [`tests/test_controls.py::test_claims`](items/tests-test_controls-py--test_claims-23a6ed1d1c.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-006

上位部署のリーダーとプロジェクト所属を照合し設定の競合を止める。

- 前提　本人と参照先の組織を識別できる　単体・認可結合
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 論理種別　`field`、`group`
- 実測　検査式 8、実装位置 20、SQL 5
- [`tests/test_controls.py::test_group_controls`](items/tests-test_controls-py--test_group_controls-10437c8a9a.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-007

管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

- 前提　本人と参照先の組織を識別できる　承認・認可結合
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 論理種別　`field`、`group`
- 実測　検査式 8、実装位置 19、SQL 5
- [`tests/test_governance.py::test_field_visibility`](items/tests-test_governance-py--test_field_visibility-781734ea48.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-008

閲覧申請者は進捗と差戻しを確認し、再申請して全段の承認を受けた後に本文と添付を読める。

- 前提　本人と参照先の組織を識別できる　承認・認可結合
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 論理種別　`access`、`access-history`、`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`index`、`outbox`、`policy`、`rev`
- 実測　検査式 15、実装位置 99、SQL 28
- [`tests/test_governance.py::test_access_route`](items/tests-test_governance-py--test_access_route-dc69bf977b.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-009

文書に付けた属性で公開一覧を絞り込み、非公開にした属性は一覧・本文・絞り込みから消える。

- 前提　本人と参照先の組織を識別できる　承認・認可結合
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 通信　`GET /api/access-requests`、`GET /api/approval-policy`、`GET /api/documents`、`GET /api/documents/{key}`、`GET /api/metadata`、`POST /api/access-requests/{key}/votes`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/approval-policy`、`PUT /api/metadata/{key}`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 16、実装位置 127、SQL 34
- [`tests/test_governance.py::test_governance_http`](items/tests-test_governance-py--test_governance_http-ec2621405f.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### ACCESS-010

承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

- 前提　本人と参照先の組織を識別できる　承認・認可結合
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 3、実装位置 88、SQL 21
- [`tests/test_governance.py::test_reassigned_reviewer`](items/tests-test_governance-py--test_reassigned_reviewer-5b008dcabf.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-011

文書を直接閲覧に設定しても、上位部署で必須にした閲覧承認と所属条件を引き継ぐ。

- 前提　本人と参照先の組織を識別できる　承認・認可結合
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 4、実装位置 86、SQL 23
- [`tests/test_governance.py::test_inherited_access_policy`](items/tests-test_governance-py--test_inherited_access_policy-28e2ac0d93.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-012

所属・役職による自動承認と部署への委任を設定し、上位の必須承認と所属変更を反映できる。

- 前提　本人と参照先の組織を識別できる　承認・認可結合
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`inquiry`、`org-audit`、`outbox`、`policy`、`profile`、`rev`
- 実測　検査式 13、実装位置 84、SQL 33
- [`tests/test_governance.py::test_conditional_approval`](items/tests-test_governance-py--test_conditional_approval-8db0f09da2.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-013

上位の属性値のリーダーは配下の所属を確認でき、公開値を参照する一般利用者には名簿を伏せる。

- 前提　本人と参照先の組織を識別できる　承認・認可結合
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 論理種別　`field`、`group`
- 実測　検査式 2、実装位置 19、SQL 7
- [`tests/test_governance.py::test_metadata_descendants`](items/tests-test_governance-py--test_metadata_descendants-24349de3f5.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-014

部署リーダーが既存の閲覧承認を取り消すと、本文・添付・検索へのアクセスが終了し、再度申請できる。

- 前提　本人と参照先の組織を識別できる　承認・認可結合
- 仮定　取消後の本文と添付の再取得、検索、再申請を同じ利用者と文書で検査する。
- 必須SQL　UPDATE access、UPDATE doc
- 通信　`GET /api/access-requests`、`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`POST /api/access-requests/{key}/revocation`、`POST /api/access-requests/{key}/votes`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`POST /api/search`
- 論理種別　`access`、`access-history`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 形式対応　`tests/formal/access.qnt`
- 検査対象の命題　`tests/formal/access.qnt safe staleRevokeTest access`
- 実測　検査式 9、実装位置 134、SQL 30
- [`tests/test_governance.py::test_revoke_document_access`](items/tests-test_governance-py--test_revoke_document_access-2a6c864fcf.md)
- 範囲外　この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### ACCESS-015

未ログインの利用者には、どのAPI操作でも本人確認を求める。

- 前提　本人と参照先の組織を識別できる　HTTP契約
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 通信　`GET /api/access-requests`、`GET /api/activity`、`GET /api/activity/{trace}`、`GET /api/approval-policy`、`GET /api/audit-records`、`GET /api/catalog`、`GET /api/documents`、`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`GET /api/documents/{key}/audit`、`GET /api/documents/{key}/metrics`、`GET /api/documents/{key}/personal-draft`、`GET /api/documents/{key}/versions`、`GET /api/documents/{key}/versions/{revision}`、`GET /api/groups`、`GET /api/groups/{key}/members`、`GET /api/inquiries`、`GET /api/inquiry-threads`、`GET /api/me`、`GET /api/messages`、`GET /api/metadata`、`GET /api/notices`、`GET /api/profile`、`GET /api/reviews/{key}`、`GET /api/rules`、`GET /api/shelf`、`GET /api/usage`、`POST /api/access-requests/{key}/revocation`、`POST /api/access-requests/{key}/votes`、`POST /api/access-requests/{key}/withdrawal`、`POST /api/activity/{trace}/inquiries`、`POST /api/answers`、`POST /api/audit-export`、`POST /api/bulletins`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/approval-preview`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/publication`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/documents/{key}/withdrawal`、`POST /api/groups`、`POST /api/inquiry-threads/{key}`、`POST /api/invitations`、`POST /api/organization-changes`、`POST /api/organization-changes/preview`、`POST /api/rules`、`POST /api/rules/{key}/approve`、`POST /api/rules/{key}/reviews`、`POST /api/search`、`PUT /api/approval-policy`、`PUT /api/documents/{key}/personal-draft`、`PUT /api/documents/{key}/settings`、`PUT /api/groups/{key}`、`PUT /api/messages/{key}/read`、`PUT /api/metadata/{key}`、`PUT /api/profile`、`PUT /api/shelf/{key}`
- 実測　検査式 2、実装位置 13、SQL 0
- [`tests/test_http_contracts.py::test_login_required[GET-/api/access-requests]`](items/tests-test_http_contracts-py--test_login_required-GET--api-access-requests--19362282fd.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/activity/{trace}]`](items/tests-test_http_contracts-py--test_login_required-GET--api-activity--trace---4b7b8ce8ac.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/activity]`](items/tests-test_http_contracts-py--test_login_required-GET--api-activity--d8abceb2ae.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/approval-policy]`](items/tests-test_http_contracts-py--test_login_required-GET--api-approval-policy--c4c077dfee.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/audit-records]`](items/tests-test_http_contracts-py--test_login_required-GET--api-audit-records--c4b515ecaa.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/catalog]`](items/tests-test_http_contracts-py--test_login_required-GET--api-catalog--123f474e1a.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/documents/{key}/attachments/{name}]`](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--key--attachments--name---c721322a44.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/documents/{key}/audit]`](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--key--audit--38e855209f.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/documents/{key}/metrics]`](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--key--metrics--800809bff5.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/documents/{key}/personal-draft]`](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--key--personal-draft--aad370879e.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/documents/{key}/versions/{revision}]`](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--key--versions--revision---25ce444885.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/documents/{key}/versions]`](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--key--versions--3e941ae1b8.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/documents/{key}]`](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--key---13c2905c89.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/documents]`](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--d3cf346fc5.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/groups/{key}/members]`](items/tests-test_http_contracts-py--test_login_required-GET--api-groups--key--members--5e1d4607c4.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/groups]`](items/tests-test_http_contracts-py--test_login_required-GET--api-groups--d7b31ebbbe.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/inquiries]`](items/tests-test_http_contracts-py--test_login_required-GET--api-inquiries--8f89a1d547.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/inquiry-threads]`](items/tests-test_http_contracts-py--test_login_required-GET--api-inquiry-threads--847927bf75.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/me]`](items/tests-test_http_contracts-py--test_login_required-GET--api-me--c56ae51781.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/messages]`](items/tests-test_http_contracts-py--test_login_required-GET--api-messages--48392cdc46.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/metadata]`](items/tests-test_http_contracts-py--test_login_required-GET--api-metadata--83ae15b4fc.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/notices]`](items/tests-test_http_contracts-py--test_login_required-GET--api-notices--a2863ad563.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/profile]`](items/tests-test_http_contracts-py--test_login_required-GET--api-profile--27aeca479a.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/reviews/{key}]`](items/tests-test_http_contracts-py--test_login_required-GET--api-reviews--key---1f8edafbe5.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/rules]`](items/tests-test_http_contracts-py--test_login_required-GET--api-rules--cd4d0ad040.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/shelf]`](items/tests-test_http_contracts-py--test_login_required-GET--api-shelf--77c1af33fd.md)
- [`tests/test_http_contracts.py::test_login_required[GET-/api/usage]`](items/tests-test_http_contracts-py--test_login_required-GET--api-usage--be8b5d61d8.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/access-requests/{key}/revocation]`](items/tests-test_http_contracts-py--test_login_required-POST--api-access-requests--key--revocation--2c024e6236.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/access-requests/{key}/votes]`](items/tests-test_http_contracts-py--test_login_required-POST--api-access-requests--key--votes--8f0e1ddb22.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/access-requests/{key}/withdrawal]`](items/tests-test_http_contracts-py--test_login_required-POST--api-access-requests--key--withdrawal--933213ab1b.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/activity/{trace}/inquiries]`](items/tests-test_http_contracts-py--test_login_required-POST--api-activity--trace--inquiries--0d6937947e.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/answers]`](items/tests-test_http_contracts-py--test_login_required-POST--api-answers--98d2bd7cd6.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/audit-export]`](items/tests-test_http_contracts-py--test_login_required-POST--api-audit-export--89ac534eb2.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/bulletins]`](items/tests-test_http_contracts-py--test_login_required-POST--api-bulletins--4d3f1c31f8.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/documents/{key}/access-requests]`](items/tests-test_http_contracts-py--test_login_required-POST--api-documents--key--access-requests--64e4a83879.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/documents/{key}/approval-preview]`](items/tests-test_http_contracts-py--test_login_required-POST--api-documents--key--approval-preview--1a6db6fb11.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/documents/{key}/office]`](items/tests-test_http_contracts-py--test_login_required-POST--api-documents--key--office--7bc9f1c293.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/documents/{key}/publication]`](items/tests-test_http_contracts-py--test_login_required-POST--api-documents--key--publication--cac7496f16.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/documents/{key}/revisions]`](items/tests-test_http_contracts-py--test_login_required-POST--api-documents--key--revisions--f225a9e123.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/documents/{key}/votes]`](items/tests-test_http_contracts-py--test_login_required-POST--api-documents--key--votes--c3413a6873.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/documents/{key}/withdrawal]`](items/tests-test_http_contracts-py--test_login_required-POST--api-documents--key--withdrawal--6be42ccd04.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/documents]`](items/tests-test_http_contracts-py--test_login_required-POST--api-documents--b153c23373.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/groups]`](items/tests-test_http_contracts-py--test_login_required-POST--api-groups--cc3c5d09b8.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/inquiry-threads/{key}]`](items/tests-test_http_contracts-py--test_login_required-POST--api-inquiry-threads--key---89d4089f91.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/invitations]`](items/tests-test_http_contracts-py--test_login_required-POST--api-invitations--9a4e52e8ca.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/organization-changes/preview]`](items/tests-test_http_contracts-py--test_login_required-POST--api-organization-changes-preview--5953f0275e.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/organization-changes]`](items/tests-test_http_contracts-py--test_login_required-POST--api-organization-changes--806f91b815.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/rules/{key}/approve]`](items/tests-test_http_contracts-py--test_login_required-POST--api-rules--key--approve--2430953079.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/rules/{key}/reviews]`](items/tests-test_http_contracts-py--test_login_required-POST--api-rules--key--reviews--82e5dad647.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/rules]`](items/tests-test_http_contracts-py--test_login_required-POST--api-rules--d2f9c7d526.md)
- [`tests/test_http_contracts.py::test_login_required[POST-/api/search]`](items/tests-test_http_contracts-py--test_login_required-POST--api-search--b4b593c828.md)
- [`tests/test_http_contracts.py::test_login_required[PUT-/api/approval-policy]`](items/tests-test_http_contracts-py--test_login_required-PUT--api-approval-policy--9538d5542a.md)
- [`tests/test_http_contracts.py::test_login_required[PUT-/api/documents/{key}/personal-draft]`](items/tests-test_http_contracts-py--test_login_required-PUT--api-documents--key--personal-draft--14bc937347.md)
- [`tests/test_http_contracts.py::test_login_required[PUT-/api/documents/{key}/settings]`](items/tests-test_http_contracts-py--test_login_required-PUT--api-documents--key--settings--9fa9923d3f.md)
- [`tests/test_http_contracts.py::test_login_required[PUT-/api/groups/{key}]`](items/tests-test_http_contracts-py--test_login_required-PUT--api-groups--key---9e95b8fb8a.md)
- [`tests/test_http_contracts.py::test_login_required[PUT-/api/messages/{key}/read]`](items/tests-test_http_contracts-py--test_login_required-PUT--api-messages--key--read--4a2f1c0ee9.md)
- [`tests/test_http_contracts.py::test_login_required[PUT-/api/metadata/{key}]`](items/tests-test_http_contracts-py--test_login_required-PUT--api-metadata--key---ca0e91e5e3.md)
- [`tests/test_http_contracts.py::test_login_required[PUT-/api/profile]`](items/tests-test_http_contracts-py--test_login_required-PUT--api-profile--bccb207894.md)
- [`tests/test_http_contracts.py::test_login_required[PUT-/api/shelf/{key}]`](items/tests-test_http_contracts-py--test_login_required-PUT--api-shelf--key---0405164bee.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### ACCESS-016

定義外の入力項目を送ると、どの更新操作でも項目名を含む検証エラーが返る。

- 前提　本人と参照先の組織を識別できる　HTTP契約
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 通信　`POST /api/access-requests/{key}/revocation`、`POST /api/access-requests/{key}/votes`、`POST /api/access-requests/{key}/withdrawal`、`POST /api/answers`、`POST /api/bulletins`、`POST /api/documents`、`POST /api/documents/{key}/approval-preview`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/publication`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/documents/{key}/withdrawal`、`POST /api/groups`、`POST /api/inquiry-threads/{key}`、`POST /api/invitations`、`POST /api/organization-changes`、`POST /api/organization-changes/preview`、`POST /api/rules`、`POST /api/rules/{key}/reviews`、`POST /api/search`、`PUT /api/approval-policy`、`PUT /api/documents/{key}/personal-draft`、`PUT /api/documents/{key}/settings`、`PUT /api/groups/{key}`、`PUT /api/metadata/{key}`、`PUT /api/profile`、`PUT /api/shelf/{key}`
- 論理種別　`governance`
- 実測　検査式 2、実装位置 21、SQL 1
- [`tests/test_http_contracts.py::test_invalid_body[POST-/api/access-requests/{key}/revocation]`](items/tests-test_http_contracts-py--test_invalid_body-POST--api-access-requests--key--revocation--6b1e3caa01.md)
- [`tests/test_http_contracts.py::test_invalid_body[POST-/api/access-requests/{key}/votes]`](items/tests-test_http_contracts-py--test_invalid_body-POST--api-access-requests--key--votes--b8da8ed281.md)
- [`tests/test_http_contracts.py::test_invalid_body[POST-/api/access-requests/{key}/withdrawal]`](items/tests-test_http_contracts-py--test_invalid_body-POST--api-access-requests--key--withdrawal--8f1c838739.md)
- [`tests/test_http_contracts.py::test_invalid_body[POST-/api/answers]`](items/tests-test_http_contracts-py--test_invalid_body-POST--api-answers--9cbf4e79a2.md)
- [`tests/test_http_contracts.py::test_invalid_body[POST-/api/bulletins]`](items/tests-test_http_contracts-py--test_invalid_body-POST--api-bulletins--3f5a5a1a49.md)
- [`tests/test_http_contracts.py::test_invalid_body[POST-/api/documents/{key}/approval-preview]`](items/tests-test_http_contracts-py--test_invalid_body-POST--api-documents--key--approval-preview--5e2a7b149f.md)
- [`tests/test_http_contracts.py::test_invalid_body[POST-/api/documents/{key}/office]`](items/tests-test_http_contracts-py--test_invalid_body-POST--api-documents--key--office--fbea64fe4a.md)
- [`tests/test_http_contracts.py::test_invalid_body[POST-/api/documents/{key}/publication]`](items/tests-test_http_contracts-py--test_invalid_body-POST--api-documents--key--publication--9449e10403.md)
- [`tests/test_http_contracts.py::test_invalid_body[POST-/api/documents/{key}/revisions]`](items/tests-test_http_contracts-py--test_invalid_body-POST--api-documents--key--revisions--bc60b25dba.md)
- [`tests/test_http_contracts.py::test_invalid_body[POST-/api/documents/{key}/votes]`](items/tests-test_http_contracts-py--test_invalid_body-POST--api-documents--key--votes--321a65146b.md)
- [`tests/test_http_contracts.py::test_invalid_body[POST-/api/documents/{key}/withdrawal]`](items/tests-test_http_contracts-py--test_invalid_body-POST--api-documents--key--withdrawal--49f69109f7.md)
- [`tests/test_http_contracts.py::test_invalid_body[POST-/api/documents]`](items/tests-test_http_contracts-py--test_invalid_body-POST--api-documents--754ae35268.md)
- [`tests/test_http_contracts.py::test_invalid_body[POST-/api/groups]`](items/tests-test_http_contracts-py--test_invalid_body-POST--api-groups--4a75606c90.md)
- [`tests/test_http_contracts.py::test_invalid_body[POST-/api/inquiry-threads/{key}]`](items/tests-test_http_contracts-py--test_invalid_body-POST--api-inquiry-threads--key---a1e7d0651d.md)
- [`tests/test_http_contracts.py::test_invalid_body[POST-/api/invitations]`](items/tests-test_http_contracts-py--test_invalid_body-POST--api-invitations--b3a3c88352.md)
- [`tests/test_http_contracts.py::test_invalid_body[POST-/api/organization-changes/preview]`](items/tests-test_http_contracts-py--test_invalid_body-POST--api-organization-changes-preview--c80ce4f8bc.md)
- [`tests/test_http_contracts.py::test_invalid_body[POST-/api/organization-changes]`](items/tests-test_http_contracts-py--test_invalid_body-POST--api-organization-changes--d54e516ef3.md)
- [`tests/test_http_contracts.py::test_invalid_body[POST-/api/rules/{key}/reviews]`](items/tests-test_http_contracts-py--test_invalid_body-POST--api-rules--key--reviews--cc51bc8147.md)
- [`tests/test_http_contracts.py::test_invalid_body[POST-/api/rules]`](items/tests-test_http_contracts-py--test_invalid_body-POST--api-rules--7a89688742.md)
- [`tests/test_http_contracts.py::test_invalid_body[POST-/api/search]`](items/tests-test_http_contracts-py--test_invalid_body-POST--api-search--14a0e41d4f.md)
- [`tests/test_http_contracts.py::test_invalid_body[PUT-/api/approval-policy]`](items/tests-test_http_contracts-py--test_invalid_body-PUT--api-approval-policy--c0dccb5fe7.md)
- [`tests/test_http_contracts.py::test_invalid_body[PUT-/api/documents/{key}/personal-draft]`](items/tests-test_http_contracts-py--test_invalid_body-PUT--api-documents--key--personal-draft--00d33e0c0b.md)
- [`tests/test_http_contracts.py::test_invalid_body[PUT-/api/documents/{key}/settings]`](items/tests-test_http_contracts-py--test_invalid_body-PUT--api-documents--key--settings--cc7da5b748.md)
- [`tests/test_http_contracts.py::test_invalid_body[PUT-/api/groups/{key}]`](items/tests-test_http_contracts-py--test_invalid_body-PUT--api-groups--key---1277de6f4a.md)
- [`tests/test_http_contracts.py::test_invalid_body[PUT-/api/metadata/{key}]`](items/tests-test_http_contracts-py--test_invalid_body-PUT--api-metadata--key---b9092ccb86.md)
- [`tests/test_http_contracts.py::test_invalid_body[PUT-/api/profile]`](items/tests-test_http_contracts-py--test_invalid_body-PUT--api-profile--c336604b66.md)
- [`tests/test_http_contracts.py::test_invalid_body[PUT-/api/shelf/{key}]`](items/tests-test_http_contracts-py--test_invalid_body-PUT--api-shelf--key---ee86423587.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### ACCESS-017

登録したすべてのHTTP操作は本人確認を通り、OpenAPIに一意に掲載される。

- 前提　本人と参照先の組織を識別できる　公開入口
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 実測　検査式 6、実装位置 2、SQL 0
- [`tests/architecture/test_api.py::test_api_routes`](items/tests-architecture-test_api-py--test_api_routes-ae9449f331.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-018

業務APIの全経路はJWT認証とopenidスコープを要求し、コード交換とログアウトだけを別経路に置く。

- 前提　本人と参照先の組織を識別できる　インフラ
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 実測　検査式 5、実装位置 0、SQL 0
- [`tests/architecture/test_infrastructure.py::test_http_routes_require_jwt`](items/tests-architecture-test_infrastructure-py--test_http_routes_require_jwt-5c9d4bf1da.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### ACCESS-019

CloudFrontは画面を非公開S3から配信し、APIは専用オリジンにHTTPSで転送する。

- 前提　本人と参照先の組織を識別できる　インフラ
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 実測　検査式 5、実装位置 0、SQL 0
- [`tests/architecture/test_infrastructure.py::test_portal_origins`](items/tests-architecture-test_infrastructure-py--test_portal_origins-bb2c32e68f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### ACCESS-020

環境に閉じた専用利用者を通知なしで作成し、この実行が作った本人だけを削除する。

- 前提　本人と参照先の組織を識別できる　インフラ
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 入口　`index.handler`
- 実測　検査式 5、実装位置 1、SQL 0
- [`tests/architecture/test_infrastructure.py::test_smoke_identities`](items/tests-architecture-test_infrastructure-py--test_smoke_identities-86c9ed4a74.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-021

未設定と本人確認失敗を区別し、本人確認成功後も初期描画を待ってから画面操作を許可する。

- 前提　本人と参照先の組織を識別できる　インフラ
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 実測　検査式 2、実装位置 0、SQL 0
- [`tests/architecture/test_infrastructure.py::test_smoke_authentication_wait`](items/tests-architecture-test_infrastructure-py--test_smoke_authentication_wait-2071f71656.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### ACCESS-022

認証の失敗時も一時利用者を片付け、実行情報や設定が欠けたときは利用者を作らない。

- 前提　本人と参照先の組織を識別できる　インフラ
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 実測　検査式 3、実装位置 3、SQL 0
- [`tests/architecture/test_infrastructure.py::test_smoke_cleanup`](items/tests-architecture-test_infrastructure-py--test_smoke_cleanup-d12d0d8dbe.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-023

本人確認時と異なるタブの認証状態で更新せず、以前の応答で新しいログインを消さない。

- 前提　本人と参照先の組織を識別できる　単体
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 実測　検査式 9、実装位置 7、SQL 0
- [`tests/test_operations.py::test_tab_session_binding`](items/tests-test_operations-py--test_tab_session_binding-f12fcf2b8b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-024

同名の利用者を別IDで扱い、部署の直接所属・配下の所属と氏名の開示を区別する。

- 前提　本人と参照先の組織を識別できる　承認・認可結合
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 論理種別　`field`、`governance`、`group`、`profile`
- 実測　検査式 8、実装位置 22、SQL 8
- [`tests/test_governance.py::test_directory_membership`](items/tests-test_governance-py--test_directory_membership-adbfa5969e.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-025

招待は管理者に限定し、氏名・表示名を持つ結果を同じ利用者IDに安全に再登録できる。

- 前提　本人と参照先の組織を識別できる　承認・認可結合
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 通信　`GET /api/groups/{key}/members`、`POST /api/groups`、`POST /api/invitations`
- 論理種別　`access`、`doc`、`field`、`governance`、`group`、`inquiry`、`org-audit`、`policy`、`profile`
- 実測　検査式 14、実装位置 57、SQL 23
- [`tests/test_governance.py::test_directory_invitation`](items/tests-test_governance-py--test_directory_invitation-4194404dd0.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### ACCESS-026

招待の再試行で同じCognitoアカウントを確認し、異なる氏名への置換や二重送信を防ぐ。

- 前提　本人と参照先の組織を識別できる　承認・認可結合
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 入口　`packages.backend.src.directory.provision`
- 実測　検査式 5、実装位置 2、SQL 0
- [`tests/test_governance.py::test_cognito_invitation_retry`](items/tests-test_governance-py--test_cognito_invitation_retry-c3021f1c8e.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-027

移管前に配下・文書・参照を確認し、古い承認を失効させ、再送・削除で監査を重複させない。

- 前提　本人と参照先の組織を識別できる　承認・認可結合
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 論理種別　`doc`、`field`、`governance`、`group`、`org-audit`、`policy`、`rule`
- 実測　検査式 12、実装位置 33、SQL 20
- [`tests/test_governance.py::test_move_and_remove_group`](items/tests-test_governance-py--test_move_and_remove_group-f0da98076b.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-028

管理権限の剥奪を次の要求で反映し、自己剥奪、古い確認結果と非権限者による再送を拒否する。

- 前提　本人と参照先の組織を識別できる　承認・認可結合
- 仮定　管理対象の権限を要求ごとに再取得する。確認結果だけでは権限を更新しない。
- 必須SQL　INSERT org-audit、UPDATE governance
- 通信　`GET /api/approval-policy`、`GET /api/me`、`POST /api/groups`、`POST /api/organization-changes`、`POST /api/organization-changes/preview`
- 論理種別　`doc`、`field`、`governance`、`group`、`org-audit`、`policy`、`profile`、`rule`
- 形式対応　`tests/formal/admin.qnt`
- 検査対象の命題　`tests/formal/admin.qnt safe staleTest governance`
- 実測　検査式 16、実装位置 52、SQL 18
- [`tests/test_governance.py::test_admin_role_change`](items/tests-test_governance-py--test_admin_role_change-f5796e4993.md)
- 範囲外　この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### ACCESS-029

公開通知には閲覧者が参照できる部署・プロジェクト名だけを表示する。

- 前提　本人と参照先の組織を識別できる　承認・認可結合
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 通信　`GET /api/notices`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`notice`、`outbox`、`policy`、`rev`
- 実測　検査式 6、実装位置 86、SQL 26
- [`tests/test_governance.py::test_notification_organizations`](items/tests-test_governance-py--test_notification_organizations-cc16b8e81d.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### ACCESS-030

要件に結び付けたQuintの全操作を、同一役割・同一承認段階の業務判定と照合する。

- 前提　本人と参照先の組織を識別できる　文書認可のモデル再生
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 形式対応　`packages/tools/testing/authorization_cases.py`、`tests/formal/document_authorization.qnt`
- 実測　検査式 1、実装位置 33、SQL 0
- [`tests/test_model_authorization.py::test_authorization_decisions[approver-draft]`](items/tests-test_model_authorization-py--test_authorization_decisions-approver-draft--55a988ab53.md)
- [`tests/test_model_authorization.py::test_authorization_decisions[approver-granted]`](items/tests-test_model_authorization-py--test_authorization_decisions-approver-granted--84f50ffc04.md)
- [`tests/test_model_authorization.py::test_authorization_decisions[approver-pending]`](items/tests-test_model_authorization-py--test_authorization_decisions-approver-pending--e1be916188.md)
- [`tests/test_model_authorization.py::test_authorization_decisions[approver-removed]`](items/tests-test_model_authorization-py--test_authorization_decisions-approver-removed--45afa7c775.md)
- [`tests/test_model_authorization.py::test_authorization_decisions[approver-revoked]`](items/tests-test_model_authorization-py--test_authorization_decisions-approver-revoked--17d612a82b.md)
- [`tests/test_model_authorization.py::test_authorization_decisions[outside-draft]`](items/tests-test_model_authorization-py--test_authorization_decisions-outside-draft--5566d6a039.md)
- [`tests/test_model_authorization.py::test_authorization_decisions[outside-granted]`](items/tests-test_model_authorization-py--test_authorization_decisions-outside-granted--1beaa6db33.md)
- [`tests/test_model_authorization.py::test_authorization_decisions[outside-pending]`](items/tests-test_model_authorization-py--test_authorization_decisions-outside-pending--aae29de8dd.md)
- [`tests/test_model_authorization.py::test_authorization_decisions[outside-removed]`](items/tests-test_model_authorization-py--test_authorization_decisions-outside-removed--46d0409244.md)
- [`tests/test_model_authorization.py::test_authorization_decisions[outside-revoked]`](items/tests-test_model_authorization-py--test_authorization_decisions-outside-revoked--98aa2c1a7c.md)
- [`tests/test_model_authorization.py::test_authorization_decisions[owner-draft]`](items/tests-test_model_authorization-py--test_authorization_decisions-owner-draft--d88d2b8a86.md)
- [`tests/test_model_authorization.py::test_authorization_decisions[owner-granted]`](items/tests-test_model_authorization-py--test_authorization_decisions-owner-granted--77585d62af.md)
- [`tests/test_model_authorization.py::test_authorization_decisions[owner-pending]`](items/tests-test_model_authorization-py--test_authorization_decisions-owner-pending--7b60952934.md)
- [`tests/test_model_authorization.py::test_authorization_decisions[owner-removed]`](items/tests-test_model_authorization-py--test_authorization_decisions-owner-removed--92f0f16565.md)
- [`tests/test_model_authorization.py::test_authorization_decisions[owner-revoked]`](items/tests-test_model_authorization-py--test_authorization_decisions-owner-revoked--a032d81422.md)
- [`tests/test_model_authorization.py::test_authorization_decisions[reader-draft]`](items/tests-test_model_authorization-py--test_authorization_decisions-reader-draft--c167eaef6e.md)
- [`tests/test_model_authorization.py::test_authorization_decisions[reader-granted]`](items/tests-test_model_authorization-py--test_authorization_decisions-reader-granted--8acc803357.md)
- [`tests/test_model_authorization.py::test_authorization_decisions[reader-pending]`](items/tests-test_model_authorization-py--test_authorization_decisions-reader-pending--2ea0462712.md)
- [`tests/test_model_authorization.py::test_authorization_decisions[reader-removed]`](items/tests-test_model_authorization-py--test_authorization_decisions-reader-removed--938bdad091.md)
- [`tests/test_model_authorization.py::test_authorization_decisions[reader-revoked]`](items/tests-test_model_authorization-py--test_authorization_decisions-reader-revoked--d822997f1c.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-031

同じ形式ケースをHTTPで再生し、拒否後の版・節・添付・索引・通知と外部処理回数が変わらないことを確認する。

- 前提　本人と参照先の組織を識別できる　文書認可のモデル再生
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`POST /api/access-requests/{key}/revocation`、`POST /api/access-requests/{key}/votes`、`POST /api/answers`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`POST /api/search`、`PUT /api/groups/{key}`
- 論理種別　`access`、`audit`、`audit-export`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`inquiry`、`inquiry-audit`、`inquiry-notice`、`org-audit`、`outbox`、`policy`、`profile`、`rev`、`rule`
- 形式対応　`packages/tools/testing/authorization_cases.py`、`tests/formal/document_authorization.qnt`
- 実測　検査式 8、実装位置 203、SQL 51
- [`tests/test_model_authorization.py::test_authorization_http_replay[approver-draft]`](items/tests-test_model_authorization-py--test_authorization_http_replay-approver-draft--b7ff8c9199.md)
- [`tests/test_model_authorization.py::test_authorization_http_replay[approver-granted]`](items/tests-test_model_authorization-py--test_authorization_http_replay-approver-granted--a3abf16c3b.md)
- [`tests/test_model_authorization.py::test_authorization_http_replay[approver-pending]`](items/tests-test_model_authorization-py--test_authorization_http_replay-approver-pending--23cba9435c.md)
- [`tests/test_model_authorization.py::test_authorization_http_replay[approver-removed]`](items/tests-test_model_authorization-py--test_authorization_http_replay-approver-removed--2f395deb6e.md)
- [`tests/test_model_authorization.py::test_authorization_http_replay[approver-revoked]`](items/tests-test_model_authorization-py--test_authorization_http_replay-approver-revoked--cdc77b7cfa.md)
- [`tests/test_model_authorization.py::test_authorization_http_replay[outside-draft]`](items/tests-test_model_authorization-py--test_authorization_http_replay-outside-draft--5b795530f4.md)
- [`tests/test_model_authorization.py::test_authorization_http_replay[outside-granted]`](items/tests-test_model_authorization-py--test_authorization_http_replay-outside-granted--6a6cd086b1.md)
- [`tests/test_model_authorization.py::test_authorization_http_replay[outside-pending]`](items/tests-test_model_authorization-py--test_authorization_http_replay-outside-pending--0064389227.md)
- [`tests/test_model_authorization.py::test_authorization_http_replay[outside-removed]`](items/tests-test_model_authorization-py--test_authorization_http_replay-outside-removed--3e3d2ee04b.md)
- [`tests/test_model_authorization.py::test_authorization_http_replay[outside-revoked]`](items/tests-test_model_authorization-py--test_authorization_http_replay-outside-revoked--b174f7a771.md)
- [`tests/test_model_authorization.py::test_authorization_http_replay[owner-draft]`](items/tests-test_model_authorization-py--test_authorization_http_replay-owner-draft--7ac5d164b7.md)
- [`tests/test_model_authorization.py::test_authorization_http_replay[owner-granted]`](items/tests-test_model_authorization-py--test_authorization_http_replay-owner-granted--156ecdc989.md)
- [`tests/test_model_authorization.py::test_authorization_http_replay[owner-pending]`](items/tests-test_model_authorization-py--test_authorization_http_replay-owner-pending--affbbad86b.md)
- [`tests/test_model_authorization.py::test_authorization_http_replay[owner-removed]`](items/tests-test_model_authorization-py--test_authorization_http_replay-owner-removed--17a1b62a2f.md)
- [`tests/test_model_authorization.py::test_authorization_http_replay[owner-revoked]`](items/tests-test_model_authorization-py--test_authorization_http_replay-owner-revoked--da102251fc.md)
- [`tests/test_model_authorization.py::test_authorization_http_replay[reader-draft]`](items/tests-test_model_authorization-py--test_authorization_http_replay-reader-draft--0cf7f64907.md)
- [`tests/test_model_authorization.py::test_authorization_http_replay[reader-granted]`](items/tests-test_model_authorization-py--test_authorization_http_replay-reader-granted--b5cc3c2dda.md)
- [`tests/test_model_authorization.py::test_authorization_http_replay[reader-pending]`](items/tests-test_model_authorization-py--test_authorization_http_replay-reader-pending--1cebd97b5e.md)
- [`tests/test_model_authorization.py::test_authorization_http_replay[reader-removed]`](items/tests-test_model_authorization-py--test_authorization_http_replay-reader-removed--47e6ad702d.md)
- [`tests/test_model_authorization.py::test_authorization_http_replay[reader-revoked]`](items/tests-test_model_authorization-py--test_authorization_http_replay-reader-revoked--32b738a7fb.md)
- 範囲外　この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### ACCESS-032

モデルの全役割・全段階の正負両方を実在する受入条件に対応付け、欠落・重複を検出する。

- 前提　本人と参照先の組織を識別できる　文書認可のモデル再生
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 実測　検査式 8、実装位置 7、SQL 0
- [`tests/test_model_authorization.py::test_model_case_coverage`](items/tests-test_model_authorization-py--test_model_case_coverage-08d4ad70c9.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-033

全公開操作に権限を必須とし、順序を変えても同じ一覧を生成し、定義の欠落を検出する。

- 前提　本人と参照先の組織を識別できる　公開入口
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 実測　検査式 4、実装位置 3、SQL 0
- [`tests/architecture/test_api.py::test_openapi_permission_inventory`](items/tests-architecture-test_api-py--test_openapi_permission_inventory-0546fda187.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-035

公開版・作業版・承認の旧新URLと件名を復元し、種類・長さが不正な識別子を拒否する。

- 前提　本人と参照先の組織を識別できる　画面と手順
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 実測　検査式 5、実装位置 4、SQL 0
- [`tests/architecture/test_portal.py::test_task_share_routes`](items/tests-architecture-test_portal-py--test_task_share_routes-13d703f0ee.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-040

非公開添付をキャッシュさせず、取消後の最初の取得で拒否し、機密URLを応答・ログに出さない。

- 前提　本人と参照先の組織を識別できる　文書認可のモデル再生
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 通信　`GET /api/documents/{key}/attachments/{name}`、`POST /api/access-requests/{key}/revocation`、`POST /api/access-requests/{key}/votes`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 変異　`取消後の添付拒否`
- 実測　検査式 6、実装位置 119、SQL 21
- [`tests/test_model_authorization.py::test_attachment_revocation_window`](items/tests-test_model_authorization-py--test_attachment_revocation_window-d650417cfd.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。

### ACCESS-041

別接続で確定した取消・所属変更・新版公開を返却前に反映し、変更がなければ閲覧できる。

- 前提　本人と参照先の組織を識別できる　文書認可のモデル再生
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`POST /api/access-requests/{key}/votes`、`POST /api/answers`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`POST /api/search`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`outbox`、`policy`、`rev`
- 実測　検査式 8、実装位置 147、SQL 25
- [`tests/test_model_authorization.py::test_revocation_during_read[replace-answers]`](items/tests-test_model_authorization-py--test_revocation_during_read-replace-answers--d7e337b110.md)
- [`tests/test_model_authorization.py::test_revocation_during_read[replace-attachment]`](items/tests-test_model_authorization-py--test_revocation_during_read-replace-attachment--2f118fabcb.md)
- [`tests/test_model_authorization.py::test_revocation_during_read[replace-document]`](items/tests-test_model_authorization-py--test_revocation_during_read-replace-document--71d693378a.md)
- [`tests/test_model_authorization.py::test_revocation_during_read[replace-search]`](items/tests-test_model_authorization-py--test_revocation_during_read-replace-search--7416a34527.md)
- [`tests/test_model_authorization.py::test_revocation_during_read[revoke-answers]`](items/tests-test_model_authorization-py--test_revocation_during_read-revoke-answers--d4df79ef4a.md)
- [`tests/test_model_authorization.py::test_revocation_during_read[revoke-attachment]`](items/tests-test_model_authorization-py--test_revocation_during_read-revoke-attachment--882d02dfa4.md)
- [`tests/test_model_authorization.py::test_revocation_during_read[revoke-document]`](items/tests-test_model_authorization-py--test_revocation_during_read-revoke-document--d8d7c55ec2.md)
- [`tests/test_model_authorization.py::test_revocation_during_read[revoke-search]`](items/tests-test_model_authorization-py--test_revocation_during_read-revoke-search--2c1b9ce923.md)
- [`tests/test_model_authorization.py::test_revocation_during_read[transfer-answers]`](items/tests-test_model_authorization-py--test_revocation_during_read-transfer-answers--747fd85317.md)
- [`tests/test_model_authorization.py::test_revocation_during_read[transfer-attachment]`](items/tests-test_model_authorization-py--test_revocation_during_read-transfer-attachment--fe630d7592.md)
- [`tests/test_model_authorization.py::test_revocation_during_read[transfer-document]`](items/tests-test_model_authorization-py--test_revocation_during_read-transfer-document--6335c08e4c.md)
- [`tests/test_model_authorization.py::test_revocation_during_read[transfer-search]`](items/tests-test_model_authorization-py--test_revocation_during_read-transfer-search--88e5b658f1.md)
- [`tests/test_model_authorization.py::test_revocation_during_read[unchanged-answers]`](items/tests-test_model_authorization-py--test_revocation_during_read-unchanged-answers--09f7f8d769.md)
- [`tests/test_model_authorization.py::test_revocation_during_read[unchanged-attachment]`](items/tests-test_model_authorization-py--test_revocation_during_read-unchanged-attachment--a699dc7484.md)
- [`tests/test_model_authorization.py::test_revocation_during_read[unchanged-document]`](items/tests-test_model_authorization-py--test_revocation_during_read-unchanged-document--f9acfbacd6.md)
- [`tests/test_model_authorization.py::test_revocation_during_read[unchanged-search]`](items/tests-test_model_authorization-py--test_revocation_during_read-unchanged-search--c597ce9f43.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### ACCESS-042

閲覧申請の取下げと差戻しの後に本人だけが理由を読め、前回の決裁を次の申請に使えない。

- 前提　本人と参照先の組織を識別できる　承認・認可結合
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 通信　`GET /api/access-requests`、`GET /api/groups`、`GET /api/messages`、`POST /api/access-requests/{key}/votes`、`POST /api/access-requests/{key}/withdrawal`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`PUT /api/groups/{key}`、`PUT /api/messages/{key}/read`
- 論理種別　`access`、`access-history`、`audit`、`audit-trace`、`bulletin`、`decision`、`doc`、`field`、`governance`、`group`、`inquiry`、`notice`、`outbox`、`policy`、`read-receipt`、`rev`
- 形式対応　`tests/formal/access.qnt`
- 実測　検査式 29、実装位置 139、SQL 46
- [`tests/test_governance.py::test_access_withdrawal`](items/tests-test_governance-py--test_access_withdrawal-b82b69dd45.md)
- 範囲外　この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### ACCESS-043

本人情報の同時更新と権限の混入を防ぎ、利用停止後は既存セッション・同名者・古い確認票を区別する。

- 前提　本人と参照先の組織を識別できる　承認・認可結合
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 通信　`GET /api/me`、`GET /api/profile`、`POST /api/groups`、`POST /api/organization-changes`、`POST /api/organization-changes/preview`、`PUT /api/profile`
- 論理種別　`access`、`doc`、`field`、`governance`、`group`、`inquiry`、`org-audit`、`policy`、`profile`、`rev`
- 実測　検査式 23、実装位置 63、SQL 22
- [`tests/test_governance.py::test_profile_suspension`](items/tests-test_governance-py--test_profile_suspension-0df5716528.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### ACCESS-044

文書管理者は未保存の条件で次回の公開・閲覧経路を試行し、旧申請と全保存行を変えずに確認できる。

- 前提　本人と参照先の組織を識別できる　承認経路試行・永続化境界
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/approval-preview`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/approval-policy`、`PUT /api/documents/{key}/settings`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`profile`、`rev`
- 変異　`[approval-preview-no-write] 試行は物理行と版を変えない`
- 実測　検査式 34、実装位置 106、SQL 20
- [`tests/test_approval_preview.py::test_approval_preview`](items/tests-test_approval_preview-py--test_approval_preview-647f759ad6.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。

### ACCESS-045

閲覧承認は並列段階と条件付き段階の全決定を待ち、担当資格の喪失・再送・別文書の干渉を拒む。

- 前提　本人と参照先の組織を識別できる　並列承認・条件・合流
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 通信　`GET /api/access-requests`、`GET /api/documents/{key}`、`POST /api/access-requests/{key}/votes`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/approval-policy`、`PUT /api/documents/{key}/settings`、`PUT /api/groups/{key}`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 形式対応　`tests/formal/approval_graph.qnt`
- 変異　`[graph-prior-eligibility] 承認済み担当者の資格喪失後は合流できない`
- 実測　検査式 12、実装位置 131、SQL 29
- [`tests/test_approval_graph.py::test_parallel_access_graph[a]`](items/tests-test_approval_graph-py--test_parallel_access_graph-a--deb420cedd.md)
- [`tests/test_approval_graph.py::test_parallel_access_graph[b]`](items/tests-test_approval_graph-py--test_parallel_access_graph-b--c8396affbe.md)

### ACCESS-046

停止前に所属外の審査・委任・既承認の影響を照合し、古い票と停止後の経路を拒否する。同名の別人と残る管理者の操作を保持する。

- 前提　本人と参照先の組織を識別できる　承認・認可結合
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 通信　`GET /api/access-requests`、`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`GET /api/groups/{key}/members`、`GET /api/me`、`POST /api/access-requests/{key}/votes`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/votes`、`POST /api/organization-changes`、`POST /api/organization-changes/preview`、`PUT /api/profile`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`inquiry`、`org-audit`、`outbox`、`policy`、`profile`、`rev`
- 実測　検査式 55、実装位置 135、SQL 40
- [`tests/test_governance.py::test_suspension_approval_impact`](items/tests-test_governance-py--test_suspension_approval_impact-445ed13368.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### ACCESS-047

順次とDAGの停止・移管後の既投票と未投票を照合し、残る担当者による正当な承認だけを認める。

- 前提　本人と参照先の組織を識別できる　並列承認・条件・合流
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 通信　`GET /api/access-requests`、`GET /api/documents/{key}`、`POST /api/access-requests/{key}/votes`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`POST /api/organization-changes`、`POST /api/organization-changes/preview`、`PUT /api/documents/{key}/settings`、`PUT /api/profile`
- 論理種別　`access`、`access-history`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`inquiry`、`org-audit`、`outbox`、`policy`、`profile`、`rev`、`rule`
- 形式対応　`tests/formal/admin.qnt`、`tests/formal/approval_graph.qnt`、`tests/formal/suspension.qnt`
- 実測　検査式 25、実装位置 152、SQL 39
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[move-positive-access-False]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-positive-access-False--51b6c69157.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[move-positive-access-True]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-positive-access-True--7c3633135b.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[move-positive-publication-False]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-positive-publication-Fals-b8914339cc.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[move-positive-publication-True]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-positive-publication-True-4052fb7459.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[move-unvoted-negative-access-False]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-unvoted-negative-access-F-009991871d.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[move-unvoted-negative-access-True]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-unvoted-negative-access-T-6181538bd5.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[move-unvoted-negative-publication-False]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-unvoted-negative-publicat-772f8d393b.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[move-unvoted-negative-publication-True]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-unvoted-negative-publicat-fa94b21e9f.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[move-voted-negative-access-False]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-voted-negative-access-Fal-a92c500a53.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[move-voted-negative-access-True]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-voted-negative-access-Tru-cfddde4d7b.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[move-voted-negative-publication-False]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-voted-negative-publicatio-efc16ca392.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[move-voted-negative-publication-True]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-voted-negative-publicatio-e114516e9d.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[stop-completed-access-False]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-completed-access-False--384c861fd4.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[stop-completed-access-True]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-completed-access-True--71cd1e3a25.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[stop-completed-publication-False]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-completed-publication-Fal-2d386deb9e.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[stop-completed-publication-True]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-completed-publication-Tru-28ba68f397.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[stop-unvoted-negative-access-False]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-unvoted-negative-access-F-c3d70cc527.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[stop-unvoted-negative-access-True]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-unvoted-negative-access-T-3c5a642a9c.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[stop-unvoted-negative-publication-False]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-unvoted-negative-publicat-a727d1c533.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[stop-unvoted-negative-publication-True]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-unvoted-negative-publicat-63ef887c0f.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[stop-unvoted-positive-access-False]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-unvoted-positive-access-F-58dd72f2d9.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[stop-unvoted-positive-access-True]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-unvoted-positive-access-T-b1cba58ccd.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[stop-unvoted-positive-publication-False]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-unvoted-positive-publicat-06354e9c07.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[stop-unvoted-positive-publication-True]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-unvoted-positive-publicat-c4dc91a28d.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[stop-voted-negative-access-False]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-voted-negative-access-Fal-72275b4eb6.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[stop-voted-negative-access-True]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-voted-negative-access-Tru-1ed4f127e0.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[stop-voted-negative-publication-False]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-voted-negative-publicatio-b6f90cb46d.md)
- [`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes[stop-voted-negative-publication-True]`](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-voted-negative-publicatio-97e4468672.md)
- 範囲外　この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### ACCESS-048

両機能を停止しても表付き公開版と承認中の原本を保持し、旧クライアントによる表の消失・段階の省略・権限の早期付与を拒む。

- 前提　本人と参照先の組織を識別できる　並列承認・条件・合流
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 通信　`GET /api/documents/{key}`、`GET /api/me`、`POST /api/access-requests/{key}/votes`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`PUT /api/documents/{key}/settings`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 変異　`[joint-old-client-native] 旧クライアントは表を消せない`
- 実測　検査式 31、実装位置 237、SQL 23
- [`tests/test_approval_graph.py::test_joint_graph_native_off_transition[a]`](items/tests-test_approval_graph-py--test_joint_graph_native_off_transition-a--0f4335acc3.md)
- [`tests/test_approval_graph.py::test_joint_graph_native_off_transition[b]`](items/tests-test_approval_graph-py--test_joint_graph_native_off_transition-b--3dd9de6585.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。

### ACCESS-049

最新の所属・旧属性・失効を、文書管理・個人下書き・閲覧取消・監査の独立期待値と実HTTP・確定行で照合する。

- 前提　本人と参照先の組織を識別できる　文書認可のモデル再生
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`favorite`、`field`、`governance`、`group`、`notice`、`personal-draft`、`policy`、`profile`、`rev`
- 実測　検査式 1、実装位置 130、SQL 42
- [`tests/test_model_authorization.py::test_extended_lifecycle96`](items/tests-test_model_authorization-py--test_extended_lifecycle96-7461d7a871.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-050

追加認可の全ケース・属性取得元・独立期待値と未比較のHTTP操作一覧を改変や欠落から守る。

- 前提　本人と参照先の組織を識別できる　文書認可のモデル再生
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 実測　検査式 8、実装位置 7、SQL 0
- [`tests/test_model_authorization.py::test_lifecycle96_inventory`](items/tests-test_model_authorization-py--test_lifecycle96_inventory-5969eee4ea.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-051

全HTTP操作の残りを本人・所属・通知受信者・引用の独立期待値と実入口・確定行・本文・外部呼出しで照合する。

- 前提　本人と参照先の組織を識別できる　文書認可のモデル再生
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 論理種別　`access`、`access-history`、`audit`、`audit-trace`、`bulletin`、`decision`、`doc`、`favorite`、`field`、`governance`、`group`、`inquiry`、`inquiry-audit`、`notice`、`office-draft`、`office-presence`、`personal-draft`、`policy`、`profile`、`read-receipt`、`rev`、`review`、`rule`
- 実測　検査式 1、実装位置 186、SQL 76
- [`tests/test_model_authorization.py::test_remaining_lifecycle96`](items/tests-test_model_authorization-py--test_remaining_lifecycle96-cb640d2925.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-052

現行の全HTTPルートを比較対象とし、残りの測定・権限属性・本文・外部呼出し記録の欠落や改変を拒否する。

- 前提　本人と参照先の組織を識別できる　文書認可のモデル再生
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 実測　検査式 9、実装位置 8、SQL 0
- [`tests/test_model_authorization.py::test_remaining_lifecycle96_inventory`](items/tests-test_model_authorization-py--test_remaining_lifecycle96_inventory-274191a8a6.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-053

本人が必要なときだけ確認済みの連絡先を照合し、未確認・別人・取得失敗を開示せず、同期で氏名や所属を上書きしない。

- 前提　本人と参照先の組織を識別できる　承認・認可結合
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 論理種別　`governance`、`profile`
- 変異　`[contact-verified-only] 確認されていない連絡先は返さない`
- 実測　検査式 10、実装位置 38、SQL 5
- [`tests/test_governance.py::test_verified_profile_contact`](items/tests-test_governance-py--test_verified_profile_contact-e6e159df54.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### ACCESS-054

利用停止前に発行された同じセッションでも、停止確定後の本人情報・委任・文書操作を拒み、連絡先照合中の停止も反映する。

- 前提　本人と参照先の組織を識別できる　承認・認可結合
- 仮定　合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。
- 論理種別　`access`、`doc`、`governance`、`group`、`inquiry`、`org-audit`、`policy`、`profile`
- 変異　`[contact-stop-recheck] 連絡先照合中に確定した停止を再評価`
- 実測　検査式 13、実装位置 53、SQL 16
- [`tests/test_governance.py::test_stopped_contact_session`](items/tests-test_governance-py--test_stopped_contact_session-87ca6fe768.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### KNOW-001

入力を分割し推論失敗・欠落を検出する。

- 前提　対象の文書または規程が存在する　単体
- 仮定　固定の入力と引用元を使用し、他の質問への一般化は仮定しない。
- 入口　`handler.handler`
- 実測　検査式 5、実装位置 3、SQL 0
- [`tests/test_embeddings.py::test_encoder`](items/tests-test_embeddings-py--test_encoder-900c5959e3.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### KNOW-002

語の異なる観点でも意味の近い公開節を提案し無関係な節を除く。

- 前提　対象の文書または規程が存在する　単体
- 仮定　固定の入力と引用元を使用し、他の質問への一般化は仮定しない。
- 実測　検査式 2、実装位置 6、SQL 0
- [`tests/test_embeddings.py::test_semantic_retrieval`](items/tests-test_embeddings-py--test_semantic_retrieval-7641c60511.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### KNOW-003

本文と質問が対応するときだけ版と節を付けて引用する。

- 前提　対象の文書または規程が存在する　状態遷移・実装再生
- 仮定　固定の入力と引用元を使用し、他の質問への一般化は仮定しない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`outbox`、`policy`、`rev`
- 実測　検査式 4、実装位置 68、SQL 19
- [`tests/test_publication.py::test_answer`](items/tests-test_publication-py--test_answer-b9f4eff7b8.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### KNOW-004

承認済み規程と版・節の引用から三値を再現し、失効した閲覧権を確認する。

- 前提　対象の文書または規程が存在する　状態遷移・実装再生
- 仮定　固定の入力と引用元を使用し、他の質問への一般化は仮定しない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`、`review`、`rule`
- 形式対応　`packages/tools/testing/compare_lean.py`、`tests/formal/Decision.lean`
- 変異　`不足時の判定`
- 実測　検査式 11、実装位置 56、SQL 21
- [`tests/test_publication.py::test_grounded_review`](items/tests-test_publication-py--test_grounded_review-a4b425798c.md)
- 範囲外　合成クライアントのHTTP操作を直接検査する条件ではない。

### KNOW-005

担当者が文書を承認し、公開した版の引用を根拠に規程の判定を再現できる。

- 前提　対象の文書または規程が存在する　HTTP契約
- 仮定　固定の入力と引用元を使用し、他の質問への一般化は仮定しない。
- 通信　`GET /api/reviews/{key}`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`POST /api/rules`、`POST /api/rules/{key}/approve`、`POST /api/rules/{key}/reviews`、`PUT /api/documents/{key}/settings`、`PUT /api/groups/{key}`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`、`review`、`rule`
- 実測　検査式 5、実装位置 111、SQL 23
- [`tests/test_http_contracts.py::test_approval_and_review_contract`](items/tests-test_http_contracts-py--test_approval_and_review_contract-9c3413c6f1.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### KNOW-006

通常のHTTP入口から公開・検索・回答・監査・通知を一巡する。

- 前提　対象の文書または規程が存在する　HTTP結合
- 仮定　固定の入力と引用元を使用し、他の質問への一般化は仮定しない。
- 通信　`GET /api/documents`、`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`GET /api/documents/{key}/audit`、`GET /api/documents/{key}/metrics`、`GET /api/groups`、`GET /api/me`、`GET /api/notices`、`GET /api/rules`、`POST /api/answers`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`POST /api/search`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`notice`、`outbox`、`policy`、`rev`、`rule`
- 実測　検査式 24、実装位置 147、SQL 36
- [`tests/test_api.py::test_portal_journey`](items/tests-test_api-py--test_portal_journey-3a81329485.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### KNOW-007

規程の確認者は根拠の真偽・不足・空の組合せから三値を一意に判断できる。

- 前提　対象の文書または規程が存在する　単体・認可結合
- 仮定　固定の入力と引用元を使用し、他の質問への一般化は仮定しない。
- 形式対応　`packages/tools/testing/compare_lean.py`、`tests/formal/Decision.lean`
- 実測　検査式 2、実装位置 1、SQL 0
- [`tests/test_controls.py::test_decision_table`](items/tests-test_controls-py--test_decision_table-1ddedf6192.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### KNOW-035

同じ検索語が公開・要申請文書にある場合の結果・節・引用・件数と直接取得を権限変更前後で照合する。

- 前提　対象の文書または規程が存在する　文書認可のモデル再生
- 仮定　固定の入力と引用元を使用し、他の質問への一般化は仮定しない。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`GET /api/documents/{key}/metrics`、`POST /api/access-requests/{key}/revocation`、`POST /api/access-requests/{key}/votes`、`POST /api/answers`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`POST /api/search`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`outbox`、`policy`、`rev`
- 実測　検査式 7、実装位置 151、SQL 25
- [`tests/test_model_authorization.py::test_search_revocation_projection`](items/tests-test_model_authorization-py--test_search_revocation_projection-787c0d7a5b.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### KNOW-036

根拠不足の問い合わせは明示操作時だけ生成され、質問・本文や他人の受付番号を引き継がない。

- 前提　対象の文書または規程が存在する　承認・認可結合
- 仮定　固定の入力と引用元を使用し、他の質問への一般化は仮定しない。
- 通信　`POST /api/activity/{trace}/inquiries`、`POST /api/answers`
- 論理種別　`audit`、`audit-trace`、`doc`、`governance`、`group`、`inquiry`、`inquiry-audit`
- 実測　検査式 12、実装位置 48、SQL 10
- [`tests/test_governance.py::test_answer_handoff_requires_owner`](items/tests-test_governance-py--test_answer_handoff_requires_owner-db8782cd00.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### KNOW-037

固定の公開節で推論障害・件数不一致・不正ベクトル時は語彙検索の根拠だけを使う。

- 前提　対象の文書または規程が存在する　単体
- 仮定　固定の入力と引用元を使用し、他の質問への一般化は仮定しない。
- 実測　検査式 4、実装位置 8、SQL 0
- [`tests/test_embeddings.py::test_model_failure_falls_back`](items/tests-test_embeddings-py--test_model_failure_falls_back-c6325b7b0b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### KNOW-038

候補が未許可の文書・別版を返しても本文を開示せず、権限のある正本だけを回答と監査に使う。

- 前提　対象の文書または規程が存在する　文書認可のモデル再生
- 仮定　固定の入力と引用元を使用し、他の質問への一般化は仮定しない。
- 通信　`POST /api/access-requests/{key}/votes`、`POST /api/answers`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`POST /api/search`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`outbox`、`policy`、`rev`
- 実測　検査式 6、実装位置 134、SQL 25
- [`tests/test_model_authorization.py::test_answer_candidate_boundary`](items/tests-test_model_authorization-py--test_answer_candidate_boundary-7e693a55db.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### KNOW-039

分類値の別名・判定語・除外語を表示範囲内で使い、同名の別分類や権限に影響させない。

- 前提　対象の文書または規程が存在する　承認・認可結合
- 仮定　固定の入力と引用元を使用し、他の質問への一般化は仮定しない。
- 論理種別　`field`、`group`
- 実測　検査式 7、実装位置 22、SQL 6
- [`tests/test_governance.py::test_dictionary_scope`](items/tests-test_governance-py--test_dictionary_scope-39d020f30d.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### KNOW-040

期限の質問には関連する見出しで一つに定まる原文を示し、候補が複数なら断定しない。

- 前提　対象の文書または規程が存在する　単体
- 仮定　固定の入力と引用元を使用し、他の質問への一般化は仮定しない。
- 実測　検査式 21、実装位置 12、SQL 0
- [`tests/test_embeddings.py::test_deadline_evidence`](items/tests-test_embeddings-py--test_deadline_evidence-5182d9c117.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### KNOW-041

実行版を持つ索引だけを同じ関数版の質問と比較し、旧索引・版変更・分割中の切替・障害で語彙検索を保つ。

- 前提　対象の文書または規程が存在する　単体
- 仮定　固定の入力と引用元を使用し、他の質問への一般化は仮定しない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`POST /api/search`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`notice`、`outbox`、`policy`、`rev`
- 変異　`[encoder-stale-index] 異なる版の密検索を拒む`
- 実測　検査式 16、実装位置 104、SQL 26
- [`tests/test_embeddings.py::test_versioned_search_indexes`](items/tests-test_embeddings-py--test_versioned_search_indexes-8a27b78bb8.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。

### KNOW-042

実配布モデルの順位・原本引用・異版の縮退を同一ソースの証跡で検査し、欠落や異なるモデルの未検証を拒む。

- 前提　対象の文書または規程が存在する　配布
- 仮定　固定の入力と引用元を使用し、他の質問への一般化は仮定しない。
- 実測　検査式 11、実装位置 6、SQL 0
- [`tests/architecture/test_distribution.py::test_encoder_journey_evidence_guard`](items/tests-architecture-test_distribution-py--test_encoder_journey_evidence_guard-6c80f4a084.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-001

索引処理を過去の版に固定しても、HTTP APIと推論は各自の最新公開版に追随する。

- 前提　対象環境または合成した検証環境がある　インフラ
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 3、実装位置 3、SQL 0
- [`tests/architecture/test_infrastructure.py::test_individual_rollback`](items/tests-architecture-test_infrastructure-py--test_individual_rollback-11f18c47b5.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-002

同じ認証セッションの操作を照合でき、ログにはトークンや認証クレーム原文が残らない。

- 前提　対象環境または合成した検証環境がある　単体
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 入口　`packages.backend.src.api.handler`
- 実測　検査式 5、実装位置 5、SQL 0
- [`tests/test_operations.py::test_api_trace`](items/tests-test_operations-py--test_api_trace-b0fdf09c60.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-003

障害通知からログを開ける。通知の対象はエラーの識別子と件数に限定する。

- 前提　対象環境または合成した検証環境がある　単体
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 5、実装位置 6、SQL 0
- [`tests/test_operations.py::test_error_notification`](items/tests-test_operations-py--test_error_notification-45674f210a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-004

同時更新や重複登録を拒否し途中の変更をロールバックする。

- 前提　対象環境または合成した検証環境がある　単体・DB結合
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 6、実装位置 9、SQL 0
- [`tests/test_storage.py::test_store_concurrency`](items/tests-test_storage-py--test_store_concurrency-56fb316d6c.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-005

本文・版キー・TLS接続・移行用と実行用の資格情報を確認する。

- 前提　対象環境または合成した検証環境がある　単体・DB結合
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 5、実装位置 8、SQL 0
- [`tests/test_storage.py::test_aws_adapters`](items/tests-test_storage-py--test_aws_adapters-dadf10e953.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-006

移行は許可した実行ロールだけに再実行可能な権限を付ける。

- 前提　対象環境または合成した検証環境がある　単体・DB結合
- 仮定　移行のSQL発行順と再入を検査する。実環境の割当や復元時間は測らない。
- 入口　`packages.backend.src.worker.migrate`
- 実測　検査式 7、実装位置 1、SQL 0
- [`tests/test_storage.py::test_migration`](items/tests-test_storage-py--test_migration-fd638ec2a6.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-007

索引に失敗したメッセージだけを再配信し、送信・確定版・再送の依存境界を独立に検証する。

- 前提　対象環境または合成した検証環境がある　単体・DB結合
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 入口　`packages.backend.src.worker.consume`、`packages.backend.src.worker.process`
- 実測　検査式 24、実装位置 122、SQL 0
- [`tests/test_storage.py::test_worker_retries`](items/tests-test_storage-py--test_worker_retries-e628116de4.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-008

旧形式と現形式の監査履歴を統合し、他文書の新しい履歴を索引で読み飛ばす。

- 前提　対象環境または合成した検証環境がある　単体・DB結合
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 論理種別　`audit`
- 実測　検査式 1、実装位置 4、SQL 3
- [`tests/test_storage.py::test_document_audit_scale`](items/tests-test_storage-py--test_document_audit_scale-f92875a940.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-009

800件を超える公開文書と閲覧申請を複数の一括照会で読み、文書数に比例する個別SQLを防ぐ。

- 前提　対象環境または合成した検証環境がある　単体・DB結合
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 論理種別　`access`、`doc`、`field`、`group`、`rev`
- 実測　検査式 3、実装位置 21、SQL 8
- [`tests/test_storage.py::test_document_listing_query_budget`](items/tests-test_storage-py--test_document_listing_query_budget-5abfb04234.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-010

API・索引・推論の公開版を個別に保持し、業務関数の障害だけを専用通知先へ転送する。

- 前提　対象環境または合成した検証環境がある　インフラ
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 9、実装位置 0、SQL 0
- [`tests/architecture/test_infrastructure.py::test_releases_and_errors`](items/tests-architecture-test_infrastructure-py--test_releases_and_errors-ce375cca0a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### OPS-011

文書とサイトのバケットを非公開かつ世代管理付きに保ち、削除時もデータを保持する。

- 前提　対象環境または合成した検証環境がある　インフラ
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 7、実装位置 0、SQL 0
- [`tests/architecture/test_infrastructure.py::test_durable_storage`](items/tests-architecture-test_infrastructure-py--test_durable_storage-868a98d643.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### OPS-012

業務Lambdaは実行する4パッケージの全モジュールを同じ階層で配布する。

- 前提　対象環境または合成した検証環境がある　配布
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 15、実装位置 2、SQL 0
- [`tests/architecture/test_distribution.py::test_lambda_sources`](items/tests-architecture-test_distribution-py--test_lambda_sources-7be4852141.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-013

エンコーダーは固定したリビジョンのモデルと語彙を配布し、重みのハッシュを照合できる。

- 前提　対象環境または合成した検証環境がある　配布
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 4、実装位置 0、SQL 0
- [`tests/architecture/test_distribution.py::test_encoder_assets`](items/tests-architecture-test_distribution-py--test_encoder_assets-8b132d4fe6.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### OPS-014

運用担当者は旧版・新版の監査を文書別に取得でき、削除したレコードのキャッシュを再利用しない。

- 前提　対象環境または合成した検証環境がある　単体・DB結合
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 論理種別　`audit`、`policy`
- 実測　検査式 5、実装位置 12、SQL 8
- [`tests/test_storage.py::test_store_records`](items/tests-test_storage-py--test_store_records-efbd68ab01.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-015

同じ接続依存から再現可能なLayerを生成し、CAが欠けた配布物を拒否する。

- 前提　対象環境または合成した検証環境がある　配布
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 6、実装位置 1、SQL 0
- [`tests/architecture/test_distribution.py::test_dsql_layer`](items/tests-architecture-test_distribution-py--test_dsql_layer-4c4516988f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-016

後片付けは全対象の実行名・所有者・閲覧範囲・版一覧を事前検証し、別組織・通常文書を保持する。

- 前提　対象環境または合成した検証環境がある　単体・DB結合
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 論理種別　`access`、`audit`、`doc`、`group`、`index`、`notice`、`outbox`、`rev`
- 実測　検査式 27、実装位置 11、SQL 18
- [`tests/test_storage.py::test_lifecycle_cleanup`](items/tests-test_storage-py--test_lifecycle_cleanup-4c6bc84923.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-017

本番のすべての文書操作が同じ統合SHAで完走した場合だけG6を通す。

- 前提　対象環境または合成した検証環境がある　単体・DB結合
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 2、実装位置 2、SQL 0
- [`tests/test_storage.py::test_lifecycle_verdict`](items/tests-test_storage-py--test_lifecycle_verdict-288e6d24b2.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-018

同一要求の公開・索引・障害通知を追跡し、別利用者、本文、添付、認証秘密をログに混ぜない。

- 前提　対象環境または合成した検証環境がある　単体
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 変異　`索引まで相関を維持`
- 実測　検査式 17、実装位置 52、SQL 16
- [`tests/test_operations.py::test_publication_log_chain`](items/tests-test_operations-py--test_publication_log_chain-b8cbdf6410.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-019

業務ログの全項目と列挙値を型から生成し、本番コードのログ出力を共通ロガーに限定する。

- 前提　対象環境または合成した検証環境がある　設計生成
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 4、実装位置 2、SQL 0
- [`tests/architecture/test_design_docs.py::test_log_dictionary_and_writers`](items/tests-architecture-test_design_docs-py--test_log_dictionary_and_writers-fe540b0acc.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-020

障害を処理・DB・タイムアウト・外部依存・非同期に分け、正常・不正形式と機密値を除外する。

- 前提　対象環境または合成した検証環境がある　単体
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 6、実装位置 3、SQL 0
- [`tests/test_operations.py::test_failure_categories`](items/tests-test_operations-py--test_failure_categories-c449641173.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-030

本人の履歴・所属監査・運営受付を分け、失効後の詳細と問い合わせを拒否し本文とトークンを保存しない。

- 前提　対象環境または合成した検証環境がある　承認・認可結合
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 通信　`GET /api/activity`、`GET /api/activity/{trace}`、`GET /api/documents/{key}`、`GET /api/documents/{key}/audit`、`GET /api/inquiries`、`POST /api/activity/{trace}/inquiries`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/groups/{key}`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`inquiry`、`inquiry-audit`、`outbox`、`policy`、`rev`
- 実測　検査式 23、実装位置 105、SQL 28
- [`tests/test_governance.py::test_activity_inquiry_access`](items/tests-test_governance-py--test_activity_inquiry_access-d10a89f9a5.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### OPS-039

関数別の保持版と配備元を結び、未知の旧版を区別し、誤った切戻し先・別SHAと機密値を拒否する。

- 前提　対象環境または合成した検証環境がある　単体
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 14、実装位置 7、SQL 0
- [`tests/test_operations.py::test_alias_source_history`](items/tests-test_operations-py--test_alias_source_history-f44a329b5b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-040

全バケットで用途・暗号化・TLSを検査し、公開入口・版・配備記録の権限混在を拒否する。

- 前提　対象環境または合成した検証環境がある　インフラ
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 1、実装位置 0、SQL 0
- [`tests/architecture/test_infrastructure.py::test_bucket_protection`](items/tests-architecture-test_infrastructure-py--test_bucket_protection-4c38ede33b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### OPS-041

実配備の最小記録を新規保存・再読込し、同じ版の再送を許しつつ異なる内容を拒否する。

- 前提　対象環境または合成した検証環境がある　単体
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 6、実装位置 3、SQL 0
- [`tests/test_operations.py::test_production_receipt`](items/tests-test_operations-py--test_production_receipt-d875f1c604.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-042

同じ条件で同じ版・権限・監査履歴を生成し、クエリの退行を検出する。

- 前提　対象環境または合成した検証環境がある　単体・DB結合
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 論理種別　`access`、`audit`、`doc`、`group`、`index`、`policy`、`rev`
- 実測　検査式 3、実装位置 37、SQL 11
- [`tests/test_storage.py::test_wiki_scale_distribution_and_budget`](items/tests-test_storage-py--test_wiki_scale_distribution_and_budget-ba002cd9bf.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-044

合成設定とソースを並べ替えても台帳が一致し、変更した方式を反映し未知の方式と秘密値を除外する。

- 前提　対象環境または合成した検証環境がある　インフラ
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 7、実装位置 6、SQL 0
- [`tests/architecture/test_infrastructure.py::test_crypto_inventory`](items/tests-architecture-test_infrastructure-py--test_crypto_inventory-020cf536da.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-045

問い合わせの担当交代後は旧担当の回答を拒み、回答の再送・完了の重複でも履歴と通知を増やさない。

- 前提　対象環境または合成した検証環境がある　承認・認可結合
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 通信　`GET /api/inquiries`、`GET /api/inquiry-threads`、`GET /api/messages`、`POST /api/activity/{trace}/inquiries`、`POST /api/answers`、`POST /api/inquiry-threads/{key}`
- 論理種別　`access`、`bulletin`、`doc`、`field`、`governance`、`group`、`inquiry`、`inquiry-audit`、`inquiry-notice`、`notice`、`read-receipt`
- 実測　検査式 21、実装位置 67、SQL 19
- [`tests/test_governance.py::test_inquiry_thread`](items/tests-test_governance-py--test_inquiry_thread-a4535b7471.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### OPS-046

配備失敗の実行URLを全状態で照合し、再実行では同じ障害を、別の実行では別の障害を追跡する。

- 前提　対象環境または合成した検証環境がある　単体
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 3、実装位置 1、SQL 0
- [`tests/test_operations.py::test_incident_tracking`](items/tests-test_operations-py--test_incident_tracking-92b7a32aeb.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-047

モデル呼出しを50節・3バッチに制限し、失敗と縮退を区別して送信文字数だけを記録する。

- 前提　対象環境または合成した検証環境がある　単体
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 8、実装位置 9、SQL 0
- [`tests/test_embeddings.py::test_inference_budget`](items/tests-test_embeddings-py--test_inference_budget-e598c6f5ec.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-048

入口での応答と円建て請求を対象月別に集計し、欠測・未確定・合成値を実績の合格に含めない。

- 前提　対象環境または合成した検証環境がある　単体
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 10、実装位置 1、SQL 0
- [`tests/test_operations.py::test_monthly_results`](items/tests-test_operations-py--test_monthly_results-c2fed8cc75.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-049

合成した全資源の用途と関数をたどり、割当の境界・超過・未取得を区別する。

- 前提　対象環境または合成した検証環境がある　インフラ
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 7、実装位置 12、SQL 0
- [`tests/architecture/test_infrastructure.py::test_stack_capacity`](items/tests-architecture-test_infrastructure-py--test_stack_capacity-914d25eeae.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-050

合成の隔離先・時点・費用を照合し、誤指定、古い復元点による権限復活、DBと原本不一致を拒否し、実HTTPとRPO/RTOの局所実測を確認する。

- 前提　対象環境または合成した検証環境がある　インフラ
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 論理種別　`access`、`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`index`、`notice`、`outbox`、`policy`、`rev`
- 実測　検査式 29、実装位置 146、SQL 32
- [`tests/architecture/test_infrastructure.py::test_isolated_recovery`](items/tests-architecture-test_infrastructure-py--test_isolated_recovery-5c963edacc.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-051

利用者と公開状態で集計範囲を絞り、所属監査の出力を要求IDと期間で限定する。

- 前提　対象環境または合成した検証環境がある　承認・認可結合
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 通信　`GET /api/documents`、`GET /api/documents/{key}`、`GET /api/usage`、`POST /api/access-requests/{key}/revocation`、`POST /api/access-requests/{key}/votes`、`POST /api/answers`、`POST /api/audit-export`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/publication`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`
- 論理種別　`access`、`audit`、`audit-export`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`outbox`、`policy`、`profile`、`rev`
- 変異　`[usage-no-paused] 掲載停止中の文書を集計候補に残さない`
- 実測　検査式 25、実装位置 170、SQL 44
- [`tests/test_governance.py::test_usage_and_audit_export`](items/tests-test_governance-py--test_usage_and_audit_export-00d9fcebe0.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。

### OPS-052

障害時の空応答やHTMLでもHTTP結果を保存し、本文や認証情報は証跡から除く。

- 前提　対象環境または合成した検証環境がある　単体
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 1、実装位置 0、SQL 0
- [`tests/test_operations.py::test_lifecycle_http_receipt`](items/tests-test_operations-py--test_lifecycle_http_receipt-bb41604c40.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### OPS-053

兼務は一人として集計し、異動で閲覧権がなくなった後も所属監査の履歴は保持する。

- 前提　対象環境または合成した検証環境がある　承認・認可結合
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/audit`、`GET /api/usage`、`POST /api/answers`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/groups/{key}`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`outbox`、`policy`、`profile`、`rev`
- 変異　`[usage-current-membership] 異動後は対象外の閲覧・検索・引用を表示しない`
- 実測　検査式 13、実装位置 127、SQL 26
- [`tests/test_governance.py::test_usage_after_membership_move`](items/tests-test_governance-py--test_usage_after_membership_move-533c00ae84.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。

### OPS-054

合成テンプレートの文字列置換から実資源の依存をたどり、エスケープと別名を依存に含めない。

- 前提　対象環境または合成した検証環境がある　インフラ
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 2、実装位置 10、SQL 0
- [`tests/architecture/test_infrastructure.py::test_capacity_substitution_dependencies`](items/tests-architecture-test_infrastructure-py--test_capacity_substitution_dependencies-aff1cd4308.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-055

通知を実行と相関IDで分け、一時障害後の再送では通知済みを飛ばして残りを届ける。

- 前提　対象環境または合成した検証環境がある　単体
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 入口　`packages.backend.src.operations.notify`
- 変異　`[incident-resume] 一時障害を配送成功にしない`
- 実測　検査式 9、実装位置 6、SQL 0
- [`tests/test_operations.py::test_failure_batch_resume`](items/tests-test_operations-py--test_failure_batch_resume-1e6b0d0248.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-056

APIの全操作と配備先のログ経路を照合し、通知漏れ・再帰と配備設定の転載を防ぐ。

- 前提　対象環境または合成した検証環境がある　インフラ
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 23、実装位置 27、SQL 0
- [`tests/architecture/test_infrastructure.py::test_log_inventory_routes`](items/tests-architecture-test_infrastructure-py--test_log_inventory_routes-3e22e94b5d.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-057

配備対象の判定だけを成功とせず、スタックの実行・出力と同じ版の本番確認がそろった時だけ完了にする。

- 前提　対象環境または合成した検証環境がある　CIと要求対応
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 10、実装位置 0、SQL 0
- [`tests/architecture/test_verification.py::test_deployed_output_requires_stack_result`](items/tests-architecture-test_verification-py--test_deployed_output_requires_stack_result-b4b3434f09.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### OPS-058

要求IDの新規索引と旧監査を統合し、他の新規監査の走査を避け、削除と失敗を原子的に反映する。

- 前提　対象環境または合成した検証環境がある　単体・DB結合
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 論理種別　`audit`、`audit-trace`、`decision`、`doc`、`group`
- 検査対象の命題　`tests/formal/storage_records.qnt safe auditAtomicTest audit-trace`
- 実測　検査式 26、実装位置 26、SQL 21
- [`tests/test_storage.py::test_audit_trace_lookup`](items/tests-test_storage-py--test_audit_trace_lookup-a403f50878.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-059

監査担当は要求ID・文書・日付・操作で実際の承認判断と版を照合し、許可された全頁と出力を同じ時点で読む。途中失効・遅延確定は取り直す。

- 前提　対象環境または合成した検証環境がある　承認・認可結合
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 通信　`GET /api/audit-records`、`POST /api/access-requests/{key}/votes`、`POST /api/audit-export`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`
- 論理種別　`access`、`audit`、`audit-export`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 43、実装位置 123、SQL 37
- [`tests/test_governance.py::test_audit_scope_snapshot`](items/tests-test_governance-py--test_audit_scope_snapshot-28580791d6.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### OPS-060

並列承認の対応版と本番証跡を先に固定し、床登録前の活性化・旧版への切戻し・証跡の流用を拒む。

- 前提　対象環境または合成した検証環境がある　単体
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 42、実装位置 29、SQL 0
- [`tests/test_operations.py::test_approval_graph_rollout_floor`](items/tests-test_operations-py--test_approval_graph_rollout_floor-40546d8a0d.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-061

同一実行の重複障害だけをまとめて調査時間帯と安全な絞り込み先を示し、別相関・長大入力・通知元外を混入させない。

- 前提　対象環境または合成した検証環境がある　単体
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 変異　`[incident-first-trace] 不正相関の先着で正規ログを失わない`、`[incident-same-trace] 異なる相関IDを混ぜない`
- 実測　検査式 16、実装位置 6、SQL 0
- [`tests/test_operations.py::test_incident_batch_summary`](items/tests-test_operations-py--test_incident_batch_summary-ae4df6caca.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-062

型・実装出力式・APIとCDKの受け口を照合し、運用台帳から出力箇所・条件・重要度・対応が漏れない。

- 前提　対象環境または合成した検証環境がある　インフラ
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 21、実装位置 22、SQL 0
- [`tests/architecture/test_infrastructure.py::test_log_writer_runbook`](items/tests-architecture-test_infrastructure-py--test_log_writer_runbook-b0707d1ac5.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-063

同じ要求IDでも本人・所属監査に許可された履歴だけを時刻順に投影し、他人・範囲外・失効後の調査を拒否する。

- 前提　対象環境または合成した検証環境がある　承認・認可結合
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 通信　`GET /api/activity/{trace}`、`POST /api/documents`、`POST /api/groups`、`PUT /api/groups/{key}`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`policy`
- 変異　`[activity-scope] 同じ要求の範囲外履歴を返さない`
- 実測　検査式 7、実装位置 52、SQL 15
- [`tests/test_governance.py::test_activity_trace_summary`](items/tests-test_governance-py--test_activity_trace_summary-586d8d1eeb.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。

### OPS-064

合成したAWSの入口・本文・索引・ロールを実際の参照と照合し、欠落・誤接続・古い証跡を拒む。

- 前提　対象環境または合成した検証環境がある　インフラ
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 12、実装位置 13、SQL 0
- [`tests/architecture/test_infrastructure.py::test_synthetic_lifecycle_plan`](items/tests-architecture-test_infrastructure-py--test_synthetic_lifecycle_plan-17b6cd559a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-070

合成した全資源の構築パス・用途と実管理タグを照合し、補助・タグ非対応、保持資源の論理IDを識別する。

- 前提　対象環境または合成した検証環境がある　インフラ
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 26、実装位置 29、SQL 0
- [`tests/architecture/test_infrastructure.py::test_resource_ownership_inventory`](items/tests-architecture-test_infrastructure-py--test_resource_ownership_inventory-0a0007a370.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-071

実配布フォルダとZIPの展開サイズをLambdaと付属レイヤーへ結び、未観測・版ずれ・未登録を合格扱いしない。

- 前提　対象環境または合成した検証環境がある　インフラ
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 11、実装位置 13、SQL 0
- [`tests/architecture/test_infrastructure.py::test_capacity_asset_manifest`](items/tests-architecture-test_infrastructure-py--test_capacity_asset_manifest-b6bf24ff2c.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-072

公式固定上限とアカウント固有割当を混同せず、境界値・超過・未取得・計測元不明を別々に扱う。

- 前提　対象環境または合成した検証環境がある　インフラ
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 8、実装位置 1、SQL 0
- [`tests/architecture/test_infrastructure.py::test_capacity_quota_boundaries`](items/tests-architecture-test_infrastructure-py--test_capacity_quota_boundaries-2689904506.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-187

両形式対応OFF、同一APIの共同床登録OFF、G6後の個別活性化資材の実配置照合、床へのOFF切戻しの順だけを許す。

- 前提　対象環境または合成した検証環境がある　共同互換性床・切戻し検査
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 32、実装位置 29、SQL 0
- [`tests/test_native_spreadsheet_floor.py::test_joint_native_floor_stages`](items/tests-test_native_spreadsheet_floor-py--test_joint_native_floor_stages-b8002da665.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-188

別々の床、早すぎる活性化、床の削除・置換・旧版pin、片機能ONの切戻しを拒否する。

- 前提　対象環境または合成した検証環境がある　共同互換性床・切戻し検査
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 15、実装位置 15、SQL 0
- [`tests/test_native_spreadsheet_floor.py::test_joint_native_floor_rejects_unsafe`](items/tests-test_native_spreadsheet_floor-py--test_joint_native_floor_rejects_unsafe-403b4ba282.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-189

成功していないG6、別の実行・試行・SHA、失効または不一致の成果物を採用しない。

- 前提　対象環境または合成した検証環境がある　共同互換性床・切戻し検査
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 8、実装位置 8、SQL 0
- [`tests/test_native_spreadsheet_floor.py::test_joint_native_floor_evidence_identity`](items/tests-test_native_spreadsheet_floor-py--test_joint_native_floor_evidence_identity-815f2e5b5b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### OPS-190

表計算の有効化・継続配備で、直前の関数版、同一試行の本番操作と片付け、登録後の初回許可を照合し、証跡の取り違えを拒否する。

- 前提　対象環境または合成した検証環境がある　共同互換性床・切戻し検査
- 仮定　試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。
- 実測　検査式 17、実装位置 29、SQL 0
- [`tests/test_native_spreadsheet_floor.py::test_native_release_and_continuation`](items/tests-test_native_spreadsheet_floor-py--test_native_release_and_continuation-e25a147091.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-001

自由編集は即時公開し、上位と文書の承認が揃うまで旧版を維持する。

- 前提　文書と公開範囲が設定済み　状態遷移・実装再生
- 仮定　申請版と承認を同一トランザクションで検査し、配信は確定した公開版から行う。
- 必須SQL　INSERT outbox、INSERT rev、UPDATE doc
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 形式対応　`packages/tools/testing/publication_replay.py`、`tests/formal/publication.qnt`
- 実測　検査式 6、実装位置 92、SQL 18
- [`tests/test_publication.py::test_publication`](items/tests-test_publication-py--test_publication-87bfdf4804.md)
- 範囲外　この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-002

改訂・差戻し・承認者変更で以前の署名を再利用できない。

- 前提　文書と公開範囲が設定済み　状態遷移・実装再生
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 論理種別　`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`policy`、`rev`
- 実測　検査式 4、実装位置 68、SQL 17
- [`tests/test_publication.py::test_revision_conflict`](items/tests-test_publication-py--test_revision_conflict-8e58e9bfee.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-003

編集者は公開済み・承認待ち・差戻しを区別でき、全体方針と所属部署の承認を順番に受ける。

- 前提　文書と公開範囲が設定済み　承認・認可結合
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 論理種別　`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`policy`、`rev`
- 実測　検査式 9、実装位置 88、SQL 21
- [`tests/test_governance.py::test_publication_roles_and_history`](items/tests-test_governance-py--test_publication_roles_and_history-7763b9a8a5.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-004

添付名の重複と本文・添付のサイズ超過を公開前に弾く。

- 前提　文書と公開範囲が設定済み　単体・認可結合
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 実測　検査式 6、実装位置 4、SQL 0
- [`tests/test_controls.py::test_revision_limits`](items/tests-test_controls-py--test_revision_limits-12f4ce43c1.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-005

公開版に対応する索引メッセージだけを遅延配信する。

- 前提　文書と公開範囲が設定済み　単体・認可結合
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 3、実装位置 48、SQL 16
- [`tests/test_controls.py::test_queue_publication`](items/tests-test_controls-py--test_queue_publication-780cee260b.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-006

執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

- 前提　文書と公開範囲が設定済み　状態遷移・実装再生
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 論理種別　`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 形式対応　`packages/tools/testing/publication_replay.py`、`tests/formal/publication.qnt`
- 検査対象の命題　`tests/formal/publication.qnt safe twoStagesTest rev`
- 変異　`公開前の草稿保持`
- 実測　検査式 4、実装位置 74、SQL 19
- [`tests/test_publication.py::test_model_publication_replay`](items/tests-test_publication-py--test_model_publication_replay-cf92b2d8f8.md)
- 範囲外　合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-007

二段階の公開承認で先行管理者を剥奪した場合は、最後の承認と公開を拒否する。

- 前提　文書と公開範囲が設定済み　承認・認可結合
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`policy`、`rev`
- 実測　検査式 4、実装位置 65、SQL 17
- [`tests/test_governance.py::test_revoked_publication_approver`](items/tests-test_governance-py--test_revoked_publication_approver-e4db2469bc.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-031

Quintの競合順を公開・閲覧のHTTPとDBで再生し、並列決定と再送の世代・監査を一意に保つ。

- 前提　文書と公開範囲が設定済み　文書認可のモデル再生
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/access-requests/{key}/votes`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`
- 論理種別　`access`、`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 12、実装位置 107、SQL 23
- [`tests/test_model_authorization.py::test_decision_replay[False-\u516c\u958b\u627f\u8a8d]`](items/tests-test_model_authorization-py--test_decision_replay-False--u516c-u958b-u627f-u8a8d--a28cf98131.md)
- [`tests/test_model_authorization.py::test_decision_replay[False-\u95b2\u89a7\u627f\u8a8d]`](items/tests-test_model_authorization-py--test_decision_replay-False--u95b2-u89a7-u627f-u8a8d--364f3716a9.md)
- [`tests/test_model_authorization.py::test_decision_replay[None-\u516c\u958b\u627f\u8a8d]`](items/tests-test_model_authorization-py--test_decision_replay-None--u516c-u958b-u627f-u8a8d--0eff6c4718.md)
- [`tests/test_model_authorization.py::test_decision_replay[None-\u95b2\u89a7\u627f\u8a8d]`](items/tests-test_model_authorization-py--test_decision_replay-None--u95b2-u89a7-u627f-u8a8d--7ee5f2d70f.md)
- [`tests/test_model_authorization.py::test_decision_replay[True-\u516c\u958b\u627f\u8a8d]`](items/tests-test_model_authorization-py--test_decision_replay-True--u516c-u958b-u627f-u8a8d--94514cbd88.md)
- [`tests/test_model_authorization.py::test_decision_replay[True-\u95b2\u89a7\u627f\u8a8d]`](items/tests-test_model_authorization-py--test_decision_replay-True--u95b2-u89a7-u627f-u8a8d--0bde9f63ba.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-032

世代を省略する旧クライアントの再送で同一担当者の二段目を確定させず、最新世代でだけ続行できる。

- 前提　文書と公開範囲が設定済み　状態遷移・実装再生
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 3、実装位置 70、SQL 18
- [`tests/test_publication.py::test_legacy_vote_replay`](items/tests-test_publication-py--test_legacy_vote_replay-c9fb3106a8.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-033

保存用の節と表示要素を分離し、見出し・タイトルの入力エラーとプレビューの無害な表示を確かめる。

- 前提　文書と公開範囲が設定済み　画面と手順
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 実測　検査式 5、実装位置 11、SQL 0
- [`tests/architecture/test_portal.py::test_editor_preview_contract`](items/tests-architecture-test_portal-py--test_editor_preview_contract-5f9bb5b445.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-034

添付や分類がなかった既存版を読み、改訂後も旧オブジェクトと版番号の連続性を保持する。

- 前提　文書と公開範囲が設定済み　状態遷移・実装再生
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 3、実装位置 62、SQL 18
- [`tests/test_publication.py::test_editor_old_revision`](items/tests-test_publication-py--test_editor_old_revision-fd846afd8a.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-035

未確定の本文を公開せず、送信失敗と重複配送の後も公開監査・索引・通知を一度だけ残す。

- 前提　文書と公開範囲が設定済み　単体・DB結合
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 入口　`packages.backend.src.outbox.dispatch`、`packages.backend.src.outbox.recover`
- 通信　`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`notice`、`outbox`、`policy`、`rev`
- 検査対象の命題　`tests/formal/publication.qnt safe interruptionTest outbox`、`tests/formal/storage_governance.qnt safe noticeTest notice`
- 変異　`確定版の通知`
- 実測　検査式 15、実装位置 118、SQL 44
- [`tests/test_storage.py::test_committed_outbox`](items/tests-test_storage-py--test_committed_outbox-259b4faff0.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。

### PUB-036

署名できる担当でも自己承認と置き換わった草稿への判断は確定できない。

- 前提　文書と公開範囲が設定済み　状態遷移・実装再生
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`policy`、`rev`
- 変異　`投票拒否-403`、`投票拒否-409`
- 実測　検査式 2、実装位置 60、SQL 15
- [`tests/test_publication.py::test_rejected_vote_state`](items/tests-test_publication-py--test_rejected_vote_state-4150171ee1.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-037

本文・版・決裁・送信・索引・通知の各中断後に別接続から確定版とキューを照合する。

- 前提　文書と公開範囲が設定済み　単体・DB結合
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`notice`、`outbox`、`policy`、`rev`
- 形式対応　`packages/tools/testing/interruptions.py`、`tests/formal/publication.qnt`
- 検査対象の命題　`tests/formal/publication.qnt safe interruptionTest doc`、`tests/formal/publication.qnt safe interruptionTest index`
- 実測　検査式 12、実装位置 89、SQL 30
- [`tests/test_storage.py::test_publication_interruptions`](items/tests-test_storage-py--test_publication_interruptions-6cab2b1cbe.md)
- 範囲外　この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-038

本人の公開取下げ後は古い承認を拒否し、差戻し理由を本人の作業画面だけに表示する。

- 前提　文書と公開範囲が設定済み　承認・認可結合
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`GET /api/documents/{key}`、`GET /api/messages`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/documents/{key}/withdrawal`、`POST /api/groups`
- 論理種別　`access`、`audit`、`audit-trace`、`bulletin`、`decision`、`doc`、`field`、`governance`、`group`、`index`、`inquiry`、`notice`、`outbox`、`policy`、`read-receipt`、`rev`
- 形式対応　`tests/formal/publication.qnt`
- 実測　検査式 18、実装位置 146、SQL 45
- [`tests/test_governance.py::test_publication_withdrawal`](items/tests-test_governance-py--test_publication_withdrawal-c470cc543e.md)
- 範囲外　この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-039

最近開いた文書とお気に入りを本人ごとに分け、削除後も監査を保持し、失効後は題名を隠す。

- 前提　文書と公開範囲が設定済み　承認・認可結合
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`GET /api/documents/{key}`、`GET /api/shelf`、`POST /api/access-requests/{key}/revocation`、`POST /api/access-requests/{key}/votes`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`PUT /api/shelf/{key}`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`favorite`、`field`、`governance`、`group`、`hidden-view`、`outbox`、`policy`、`rev`
- 実測　検査式 21、実装位置 132、SQL 41
- [`tests/test_governance.py::test_personal_shelf`](items/tests-test_governance-py--test_personal_shelf-d2ddc9154a.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-040

管理者の送信前確認と所属を照合し、再送・二人の既読・所属変更・未対応の承認を独立に管理する。

- 前提　文書と公開範囲が設定済み　承認・認可結合
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`GET /api/messages`、`POST /api/bulletins`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/groups/{key}`、`PUT /api/messages/{key}/read`
- 論理種別　`access`、`audit`、`audit-trace`、`bulletin`、`doc`、`field`、`governance`、`group`、`inquiry`、`notice`、`policy`、`profile`、`read-receipt`、`rev`
- 実測　検査式 22、実装位置 119、SQL 42
- [`tests/test_governance.py::test_personal_notices`](items/tests-test_governance-py--test_personal_notices-92e7e5f317.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-041

権限外の文書を除いて文書と公開通知をID順に区切り、名簿の取得範囲とページの境界を照合する。

- 前提　文書と公開範囲が設定済み　単体・DB結合
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`GET /api/documents`、`GET /api/groups/{key}/members`、`GET /api/notices`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`notice`、`outbox`、`policy`、`profile`、`rev`
- 実測　検査式 8、実装位置 81、SQL 29
- [`tests/test_storage.py::test_document_windows`](items/tests-test_storage-py--test_document_windows-4a55c21f3a.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-042

個人の作業保存は公開版と履歴に混ぜず、掲載停止で添付・引用・通知を隠し、再公開時は閲覧承認を取り直す。

- 前提　文書と公開範囲が設定済み　承認・認可結合
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`GET /api/documents`、`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`GET /api/documents/{key}/personal-draft`、`GET /api/documents/{key}/versions`、`GET /api/notices`、`POST /api/access-requests/{key}/votes`、`POST /api/answers`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/publication`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`PUT /api/documents/{key}/personal-draft`
- 論理種別　`access`、`access-history`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`notice`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 21、実装位置 165、SQL 43
- [`tests/test_governance.py::test_publication_control`](items/tests-test_governance-py--test_publication_control-b3306d9087.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-045

承認者は申請版と許可された現行版の差分を確認し、未承認の版や閲覧できない比較元を公開しない。

- 前提　文書と公開範囲が設定済み　状態遷移・実装再生
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 11、実装位置 93、SQL 18
- [`tests/test_publication.py::test_review_comparison`](items/tests-test_publication-py--test_review_comparison-8657d714b9.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-046

添付を含む個人下書きは本人が再取得でき、公開・他人の下書きからは参照できない。

- 前提　文書と公開範囲が設定済み　承認・認可結合
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/personal-draft`、`POST /api/access-requests/{key}/votes`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`PUT /api/documents/{key}/personal-draft`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`personal-draft-file`、`policy`、`rev`
- 実測　検査式 12、実装位置 129、SQL 27
- [`tests/test_governance.py::test_personal_draft_attachments`](items/tests-test_governance-py--test_personal_draft_attachments-4065749f39.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-047

文書のカバーは添付した版に固定し、不正なPNG・別版・権限外の読み出しを拒否する。

- 前提　文書と公開範囲が設定済み　HTTP結合
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`GET /api/documents/{key}/audit`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 16、実装位置 102、SQL 20
- [`tests/test_api.py::test_revision_cover_roundtrip`](items/tests-test_api-py--test_revision_cover_roundtrip-91cbd7f46e.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-048

受付停止と掲載停止、受付再開と再公開で、承認済みの閲覧に及ぶ違いを確定前に確認できる。掲載停止中は承認結果と公開履歴で停止対象の版を旧版と区別できる。通常の改訂では閲覧を続けられ、閲覧範囲の変更後は再承認で同じ版を読める。

- 前提　文書と公開範囲が設定済み　画面と手順
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 実測　検査式 14、実装位置 0、SQL 0
- [`tests/architecture/test_portal.py::test_publication_control_explains_each_effect`](items/tests-architecture-test_portal-py--test_publication_control_explains_each_effect-5065600195.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### PUB-049

読者には現行版の公開日を日本時間で示し、記録のない日付や旧版を推測せず、編集・審査用の改訂理由を渡さない。

- 前提　文書と公開範囲が設定済み　承認・認可結合
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/versions`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 12、実装位置 115、SQL 22
- [`tests/test_governance.py::test_reader_current_publication`](items/tests-test_governance-py--test_reader_current_publication-624543c249.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-050

同じ文書の通常改訂では閲覧権を維持し、範囲変更後は参照・添付・検索・引用・通知・所属監査に新しい権限を反映する。

- 前提　文書と公開範囲が設定済み　公開版・閲覧範囲の利用経路
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 論理種別　`access`、`access-history`、`audit`、`audit-export`、`audit-trace`、`bulletin`、`doc`、`field`、`governance`、`group`、`index`、`inquiry`、`notice`、`outbox`、`policy`、`read-receipt`、`rev`
- 実測　検査式 19、実装位置 178、SQL 53
- [`tests/test_publication_scope_journey.py::test_publication_scopes_and_versions_across_channels`](items/tests-test_publication_scope_journey-py--test_publication_scopes_and_versions_across_channels-8e56f0833d.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-051

公開承認は先行段階と適用条件を満たす担当者がどちらの順でも決定でき、合流まで公開版を切り替えない。

- 前提　文書と公開範囲が設定済み　並列承認・条件・合流
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`GET /api/documents/{key}`、`POST /api/documents`、`POST /api/documents/{key}/approval-preview`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`POST /api/organization-changes`、`POST /api/organization-changes/preview`、`PUT /api/approval-policy`、`PUT /api/documents/{key}/settings`、`PUT /api/groups/{key}`
- 論理種別　`access`、`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`org-audit`、`outbox`、`policy`、`profile`、`rev`、`rule`
- 形式対応　`tests/formal/approval_graph.qnt`
- 変異　`[graph-before-root] 上位承認より先に投票できない`、`[graph-prior-audience]`
- 実測　検査式 32、実装位置 147、SQL 26
- [`tests/test_approval_graph.py::test_parallel_publication_graph[a]`](items/tests-test_approval_graph-py--test_parallel_publication_graph-a--ab7c57af9b.md)
- [`tests/test_approval_graph.py::test_parallel_publication_graph[b]`](items/tests-test_approval_graph-py--test_parallel_publication_graph-b--19fe0f37ab.md)

### PUB-052

所属・停止・メタデータを適用した文書だけを件数とページに含め、版の読取と返却量をページに限定する。

- 前提　文書と公開範囲が設定済み　単体・DB結合
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`GET /api/catalog`、`GET /api/documents`、`GET /api/me`、`GET /api/notices`
- 論理種別　`doc`、`field`、`group`、`notice`、`profile`、`rev`
- 実測　検査式 33、実装位置 121、SQL 7
- [`tests/test_storage.py::test_catalog_pages`](items/tests-test_storage-py--test_catalog_pages-5440269fc5.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-187

表なしの文書を保ちつつ二つの同名表と本文を同一版として保存し、承認前後で読者へ正しい版を返す。

- 前提　文書と公開範囲が設定済み　表計算の版・認可・永続化
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 18、実装位置 217、SQL 21
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_revision_roundtrip`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_revision_roundtrip-22e24eb79f.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-188

不明な形式、重複したID、別文書、セルと範囲・集計の不正参照は公開・保存の前に拒否する。

- 前提　文書と公開範囲が設定済み　表計算の版・認可・永続化
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 6、実装位置 103、SQL 22
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[chart-two-sources]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-chart-two-sources--cf7dc7e483.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[duplicate-analytic]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-analytic--5338323aad.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[duplicate-cell]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-cell--33cbcc2472.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[duplicate-column]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-column--5019c040c5.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[duplicate-placement]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-placement--cc12b975d8.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[duplicate-row]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-row--7b6b90c63e.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[duplicate-sheet]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-sheet--d84e2f2689.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[duplicate-table]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-table--24c5ff9a8b.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[foreign-id]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-foreign-id--0e03975cd8.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[invalid-cell]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-cell--590b475657.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[invalid-chart]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-chart--5d25266be7.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[invalid-date]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-date--c991d5d3bd.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[invalid-formula]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-formula--e920b7d702.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[invalid-number]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-number--871f3981d9.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[invalid-pivot]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-pivot--734c385796.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[invalid-range]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-range--ffc9b26721.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[invalid-type]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-type--3191eabea9.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[overlap]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-overlap--c46e95658e.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[oversized-value]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-oversized-value--cc2f28afe4.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[oversized-workbook]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-oversized-workbook--d9970265fc.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[reverse-range]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-reverse-range--c82ee94a10.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[section]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-section--d0265f7c3f.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[unknown-placement]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-unknown-placement--314bc1378c.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[version-bool]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-version-bool--588966f1e9.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[version-float]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-version-float--54d2551098.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references[version]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-version--137a54ea34.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-189

本文・表のオブジェクト保存または版・文書の確定途中に停止しても、旧版を保持し再送で版を増やさない。

- 前提　文書と公開範囲が設定済み　表計算の版・認可・永続化
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`notice`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 13、実装位置 184、SQL 24
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_atomic_retry[doc]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_atomic_retry-doc--020e625b86.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_atomic_retry[object]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_atomic_retry-object--6dce801ba5.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_atomic_retry[rev]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_atomic_retry-rev--6c259f596e.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-190

本人の表付き下書きを世代で保護し、旧クライアント・無効化時・破損時の空表上書きを防ぐ。

- 前提　文書と公開範囲が設定済み　表計算の版・認可・永続化
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 20、実装位置 188、SQL 25
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_draft_and_recovery`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_draft_and_recovery-e419092965.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-194

共同床G6配布資材のないflag・異なる実行を拒み、隔離実HTTPで許可済み資材と旧クライアントの省略拒否を照合する。

- 前提　文書と公開範囲が設定済み　表計算の版・認可・永続化
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 30、実装位置 211、SQL 23
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_production_flag_denied`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_production_flag_denied-31f2c93665.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-455

形式、規格、部品、操作、実機の製品・ビルド・言語を区別し、合成試験だけや新しい部品は未検証と表示する。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`doc`、`field`、`governance`、`group`、`office-draft`、`policy`
- 変異　`[office-desktop] 代替ソフトだけで編集可能にしない`
- 実測　検査式 20、実装位置 127、SQL 11
- [`tests/test_office_package.py::test_office_455_1_evidence`](items/tests-test_office_package-py--test_office_455_1_evidence-561f3153ab.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。

### PUB-456

取込時に拡張子と実際の形式を照合し、通常形式・ひな形・旧形式・マクロ付き・他形式ごとに原本保管と変換の可否を確認できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`doc`、`field`、`governance`、`group`、`office-draft`、`policy`
- 実測　検査式 10、実装位置 141、SQL 11
- [`tests/test_office_package.py::test_office_455_2_format_detection`](items/tests-test_office_package-py--test_office_455_2_format_detection-303a7ff911.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-457

未検証の拡張がある部品と計算できないセルを件数・位置付きで検出し、無編集の再取得で原本と関連先を保ち、整合しない編集を止める。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 10、実装位置 183、SQL 17
- [`tests/test_office_package.py::test_office_455_3_preserved_extensions`](items/tests-test_office_package-py--test_office_455_3_preserved_extensions-665a485efa.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-458

部品名と型、関連元と参照先、展開量、件数、深さ、圧縮率と処理期限の検査で壊れた原本や上限超過の確定を防ぐ。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`doc`、`field`、`governance`、`group`、`office-draft`、`policy`
- 実測　検査式 15、実装位置 83、SQL 11
- [`tests/test_office_package.py::test_office_456_1_limits`](items/tests-test_office_package-py--test_office_456_1_limits-25b5e2f017.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-459

実行部品、署名、外部テンプレート、リンク画像、分割した外部フィールドとデータ接続を実行も取得もせずに拒否し、保護された原本を維持する。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`doc`、`field`、`governance`、`group`、`office-draft`、`policy`
- 実測　検査式 12、実装位置 140、SQL 11
- [`tests/test_office_package.py::test_office_456_2_nonexecution`](items/tests-test_office_package-py--test_office_456_2_nonexecution-6c087bc13d.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-460

確定前の検査と再試行でも外部参照や壊れた部品を拒否し、取消や失敗の後も原本と直前の下書きを取得できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 14、実装位置 202、SQL 18
- [`tests/test_office_versions.py::test_office_456_3_failed_import`](items/tests-test_office_versions-py--test_office_456_3_failed_import-7e367a2f2f.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-461

原本、編集用の出力と公開した配布物を区別し、読者が編集用の直リンクや過去の版を指定しても取得できない。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/revisions`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`outbox`、`policy`、`rev`
- 変異　`[office-original] 他の編集者へ全体を取得させない`、`[office-version] 指定した公開版以外は配布しない`
- 実測　検査式 10、実装位置 220、SQL 22
- [`tests/test_office_versions.py::test_office_download_permissions`](items/tests-test_office_versions-py--test_office_download_permissions-37dfa146b1.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。

### PUB-462

公開対象の可視セルと段落だけから配布ファイルを組み直し、隠し行列、コメント、編集前の文字、作成者、フィールドと未参照部品を残さない。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 13、実装位置 275、SQL 17
- [`tests/test_office_package.py::test_office_457_2_distribution`](items/tests-test_office_package-py--test_office_457_2_distribution-b7f36ebcea.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-463

承認待ち・差し戻し中は旧版だけを検索、引用、配布し、承認で申請時の値へ切り替え、失効後の取得を拒否し、旧版を復元できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/audit`、`POST /api/answers`、`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`POST /api/search`、`PUT /api/documents/{key}/settings`
- 論理種別　`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`index`、`notice`、`office-draft`、`office-operation`、`outbox`、`policy`、`rev`
- 形式対応　`tests/formal/publication.qnt`
- 検査対象の命題　`tests/formal/publication.qnt safe officeSnapshotTest office-draft`
- 実測　検査式 23、実装位置 286、SQL 34
- [`tests/test_office_versions.py::test_office_457_3_publication`](items/tests-test_office_versions-py--test_office_457_3_publication-e693cdae86.md)
- 範囲外　この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-464

Officeの取込・展開・保存、本文内の表、公開本文と添付の異なる上限を画面とAPIで確認し、上限ちょうどまで保存できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`doc`、`field`、`governance`、`group`、`office-draft`、`policy`
- 実測　検査式 16、実装位置 192、SQL 11
- [`tests/test_office_capacity.py::test_office_458_1_budgets`](items/tests-test_office_capacity-py--test_office_458_1_budgets-492361d23b.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-465

密な台帳・疎な台帳・長文の先頭を編集し、表示範囲の移動、再集計と全ページの再組版を、初回表示・保存・再読込と分けて比較できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 実測　検査式 15、実装位置 234、SQL 0
- [`tests/test_office_capacity.py::test_office_458_2_performance`](items/tests-test_office_capacity-py--test_office_458_2_performance-787f64121c.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-466

容量不足・時間切れ・保存中断・競合に遭っても原本と直前の下書きを失わず、読取専用への切替と再試行を挟んで同じ変更を一度だけ確定できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`GET /api/documents/{key}`、`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`outbox`、`policy`、`rev`
- 実測　検査式 27、実装位置 294、SQL 25
- [`tests/test_office_capacity.py::test_office_458_3_recovery`](items/tests-test_office_capacity-py--test_office_458_3_recovery-820c61da36.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-467

旅費台帳と規程を無編集で戻し、部分編集後の承認版と新規作成した版をExcel・Wordで再編集し、通常保存したファイルを取り込める。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`outbox`、`policy`、`rev`
- 実測　検査式 42、実装位置 404、SQL 25
- [`tests/test_office_evidence.py::test_office_459_1_business_journeys`](items/tests-test_office_evidence-py--test_office_459_1_business_journeys-4c34251754.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-468

式の値化、型・キャッシュ・図・参照先・番号・コメント・改ページの欠損を個別に位置まで判別できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 実測　検査式 47、実装位置 199、SQL 0
- [`tests/test_office_evidence.py::test_office_459_2_oracle`](items/tests-test_office_evidence-py--test_office_459_2_oracle-91e9816724.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-469

全84条件の実装・画面・操作と合否をたどり、対象版の実機検査が足りないときは未検証として完了を止める。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 実測　検査式 30、実装位置 140、SQL 0
- [`tests/test_office_evidence.py::test_office_459_3_scope`](items/tests-test_office_evidence-py--test_office_459_3_scope-1af882fac5.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### PUB-470

共同編集で作業中の位置を共有し、別のセルや段落の変更を採り入れ、同じ位置の変更と構造を変える操作の競合を検出する。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`office-presence`、`policy`
- 形式対応　`tests/formal/publication.qnt`
- 実測　検査式 11、実装位置 249、SQL 21
- [`tests/test_office_versions.py::test_office_460_1_concurrent_positions`](items/tests-test_office_versions-py--test_office_460_1_concurrent_positions-08fd291266.md)
- 範囲外　この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-471

別タブの再送で版を増やさず、他の編集者の確定を取り消せず、手元で再編集したファイルの基準版がずれた場合は再取込を止める。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 形式対応　`tests/formal/publication.qnt`
- 検査対象の命題　`tests/formal/publication.qnt safe officeRetryTest office-operation`
- 実測　検査式 10、実装位置 185、SQL 18
- [`tests/test_office_versions.py::test_office_460_2_resend`](items/tests-test_office_versions-py--test_office_460_2_resend-7b578c7cc1.md)
- 範囲外　この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-472

申請後に共同下書きを編集しても申請版は変わらず、担当者から外れると再同期、入力、プレビュー、原本と編集用の取得が止まる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`GET /api/documents/{key}`、`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`PUT /api/groups/{key}`
- 論理種別　`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`office-presence`、`outbox`、`policy`、`rev`
- 形式対応　`tests/formal/publication.qnt`
- 検査対象の命題　`tests/formal/publication.qnt safe officePresenceTest office-presence`
- 実測　検査式 8、実装位置 248、SQL 27
- [`tests/test_office_versions.py::test_office_460_3_revoked`](items/tests-test_office_versions-py--test_office_460_3_revoked-4b6d51b928.md)
- 範囲外　この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-473

範囲の配布とブック全体の編集を使い分け、シート順、表示状態、タブ色、固定位置、列幅、行高とアウトラインを保持できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 17、実装位置 239、SQL 17
- [`tests/test_office_workbook.py::test_office_461_1_whole_book`](items/tests-test_office_workbook-py--test_office_461_1_whole_book-58d4cef426.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-474

移動・改名・複製・削除前に参照元を確認し、空白や引用符を含む名前、内部リンクと、同名のブック定義・シート定義を区別できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 23、実装位置 217、SQL 17
- [`tests/test_office_workbook.py::test_office_461_2_references`](items/tests-test_office_workbook-py--test_office_461_2_references-fb9f097f48.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-475

共有文字列の部分書式・ふりがなと空白・書式だけのセルを残し、全シート取得の権限がない編集者には公開範囲の配布を案内する。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 9、実装位置 191、SQL 18
- [`tests/test_office_workbook.py::test_office_461_3_rich_cells`](items/tests-test_office_workbook-py--test_office_461_3_rich_cells-bb687d765d.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-476

Excelの演算順序、空欄と空文字、数値文字列、真偽値、有効桁、比較、丸めとエラーの伝播を同じ入力で照合できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 27、実装位置 213、SQL 17
- [`tests/test_office_formula.py::test_office_462_1_semantics`](items/tests-test_office_formula-py--test_office_462_1_semantics-e61199999a.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-477

1900年と1904年の方式、架空の日付を含む59〜61、時刻、経過時間、和暦と先頭ゼロを含む長い識別子を区別できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 19、実装位置 203、SQL 17
- [`tests/test_office_formula.py::test_office_462_2_dates`](items/tests-test_office_formula-py--test_office_462_2_dates-e44648a17f.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-478

手動計算・揮発性関数・循環・反復計算と保存値を区別し、古い計算結果の申請を防いで再計算を明示的に確定できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 14、実装位置 194、SQL 17
- [`tests/test_office_formula.py::test_office_462_3_calculation_lock`](items/tests-test_office_formula-py--test_office_462_3_calculation_lock-990c73900a.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-479

既存41関数と追加の積和・条件付き集計・検索・文字・日付・統計・財務関数を引数の省略・検索方向・重複・集計先の範囲とともに検査し、未検証の候補を区別できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 26、実装位置 249、SQL 17
- [`tests/test_office_formula.py::test_office_463_1_function_index`](items/tests-test_office_formula-py--test_office_463_1_function_index-494a102014.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-480

動的配列、配列定数、暗黙の交差、スピル参照と共有式を保持し、展開先の衝突を示して解消後に再展開できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 24、実装位置 226、SQL 17
- [`tests/test_office_formula.py::test_office_463_2_dynamic_arrays`](items/tests-test_office_formula-py--test_office_463_2_dynamic_arrays-70d48f849a.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-481

名前とLET・LAMBDAを展開し、未知の関数、未確定の外部式や再帰上限をゼロや空欄に置き換えず、編集前の式を残せる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 17、実装位置 204、SQL 17
- [`tests/test_office_formula.py::test_office_463_3_names_and_lambda`](items/tests-test_office_formula-py--test_office_463_3_names_and_lambda-544bea2faf.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-482

正負・ゼロ・文字の書式、通貨、和暦、分数、指数、テーマ色と濃淡、基準書式、斜線、結合、縦書き・折返し・縮小を選択範囲で変更できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 35、実装位置 234、SQL 17
- [`tests/test_office_rules.py::test_office_464_1_number_and_cell_styles`](items/tests-test_office_rules-py--test_office_464_1_number_and_cell_styles-a3e9e19022.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-483

入力時の案内、拒否・警告を編集し、範囲や名前を使う規則と、相対式・重複・上位・色尺度・バー・アイコンの優先順位と停止条件を再現できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 22、実装位置 251、SQL 17
- [`tests/test_office_rules.py::test_office_464_2_validation_and_conditions`](items/tests-test_office_rules-py--test_office_464_2_validation_and_conditions-f13fc99820.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-484

保護シートのロックされた合計と非表示の式を守り、許されたセル入力だけを反映し、ブック構造・操作制限と文継の認可を区別できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 11、実装位置 228、SQL 17
- [`tests/test_office_rules.py::test_office_464_3_protection`](items/tests-test_office_rules-py--test_office_464_3_protection-b53d95a5d7.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-485

テーブルの作成・改名・列名変更・明細の追記と削除で、集計行、計算列、当該行、見出し、データ、総計と別シートの参照を更新できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 30、実装位置 271、SQL 17
- [`tests/test_office_tables.py::test_office_465_1_structured_table`](items/tests-test_office_tables-py--test_office_465_1_structured_table-b56800d676.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-486

値・色・年月日・上位下位・空白で絞り、手動非表示との違いを守りながら、複数列の並べ替え、重複削除と区切り位置を確認できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 25、実装位置 266、SQL 17
- [`tests/test_office_tables.py::test_office_465_2_filters`](items/tests-test_office_tables-py--test_office_465_2_filters-82f5f1e984.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-487

Excelから文字・式・書式と結合を区別して貼り付け、演算・空白無視・転置・連続入力・候補と可視セル選択を使い、一括操作を取り消して再実行できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 26、実装位置 255、SQL 18
- [`tests/test_office_tables.py::test_office_465_3_clipboard`](items/tests-test_office_tables-py--test_office_465_3_clipboard-581720aeaf.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-488

同じテーブルを参照する二つの集計を一つのキャッシュで更新し、元範囲・行列・小計・総計・集計方法・並びと展開状態を編集できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 22、実装位置 262、SQL 17
- [`tests/test_office_pivot.py::test_office_466_1_pivots`](items/tests-test_office_pivot-py--test_office_466_1_pivots-eadc568438.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-489

年月と整数でグループ化し、比率・累計・式・表示形式・レポート抽出・スライサー・タイムラインと連動先を変更し、可視明細を確認できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 23、実装位置 283、SQL 17
- [`tests/test_office_pivot.py::test_office_466_2_pivot_filters`](items/tests-test_office_pivot-py--test_office_466_2_pivot_filters-f1be8541b8.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-490

明細の追記と削除で共有キャッシュを再構成し、再集計できない保存値を区別して、配布には選んだ集計値だけを残す。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 14、実装位置 289、SQL 17
- [`tests/test_office_pivot.py::test_office_466_3_cache`](items/tests-test_office_pivot-py--test_office_466_3_cache-0b5a6ffb98.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-491

縦横棒・積み上げ・折れ線・面・円・散布図・複合と第2軸・ドーナツ・バブル・ヒストグラム・ウォーターフォールを系列付きで作成し、スパークラインを編集できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 20、実装位置 230、SQL 17
- [`tests/test_office_charts.py::test_office_467_1_chart_kinds`](items/tests-test_office_charts-py--test_office_467_1_chart_kinds-2d53d758a5.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-492

タイトル・系列・色・軸と単位・凡例・空欄・ラベル・近似曲線・誤差範囲を編集し、明細の追記と再集計で参照式とキャッシュを更新してピボットとの接続を維持できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 17、実装位置 308、SQL 17
- [`tests/test_office_charts.py::test_office_467_2_chart_series`](items/tests-test_office_charts-py--test_office_467_2_chart_series-bde9d6f452.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-493

画像・図形とテキストボックスの重なり・移動・固定先・文字・代替テキストを保存し、未対応の図は変換前に確認できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 12、実装位置 237、SQL 18
- [`tests/test_office_charts.py::test_office_467_3_drawing`](items/tests-test_office_charts-py--test_office_467_3_drawing-04da94d73a.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-494

シート別に用紙・向き・余白・倍率とページ数・複数範囲・繰り返し見出し・改ページ・中央配置・枠線とページ番号を設定できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 17、実装位置 204、SQL 17
- [`tests/test_office_print.py::test_office_468_1_page_setup`](items/tests-test_office_print-py--test_office_468_1_page_setup-189b847ebd.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-495

メモ・スレッド・返信と解決状態を別に保ち、行と列の移動や内部リンクを追跡し、削除前に影響を知らせて外部リンクへの接続を拒否する。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 16、実装位置 252、SQL 17
- [`tests/test_office_print.py::test_office_468_2_notes`](items/tests-test_office_print-py--test_office_468_2_notes-191d5aa350.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-496

A4縦2ページと横1ページのプレビューとPDFで、改ページ・繰り返し見出し・全明細を確認し、権限を再確認して公開部分だけを取得できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/revisions`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`outbox`、`policy`、`rev`
- 実測　検査式 16、実装位置 315、SQL 22
- [`tests/test_office_print.py::test_office_468_3_print_pdf`](items/tests-test_office_print-py--test_office_468_3_print_pdf-0dd6621a32.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-497

接続を開かずに外部ブック・クエリ・モデルの関係とメジャー・外部集計・アドインの出力先と更新状態を調べ、資格情報を非表示にする。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`doc`、`field`、`governance`、`group`、`office-draft`、`policy`
- 実測　検査式 9、実装位置 99、SQL 11
- [`tests/test_office_data.py::test_office_469_1_dependencies`](items/tests-test_office_data-py--test_office_469_1_dependencies-6dcd5bd87f.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-498

接続付きの原本を保存せずに指定範囲内の可視の数値・真偽値だけを表示し、ローカル表の手動差し替えで式の実行やキャッシュの持ち込みを防ぐ。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 8、実装位置 160、SQL 12
- [`tests/test_office_data.py::test_office_469_2_cached_values`](items/tests-test_office_data-py--test_office_469_2_cached_values-2a1550c4fd.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-499

結合・追加・列選択・型変換・抽出・集計をプレビューして再適用し、更新時刻と影響範囲を照合して外部手順と変更後の古い確認を拒否する。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 13、実装位置 195、SQL 17
- [`tests/test_office_data.py::test_office_469_3_pipeline`](items/tests-test_office_data-py--test_office_469_3_pipeline-01969b4167.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-500

数量4で2,000円を求め、標準と増加のシナリオを往復して1変数・2変数の感度表で入力を維持し、無解・計算回数超過なら保存しない。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 14、実装位置 204、SQL 17
- [`tests/test_office_analysis.py::test_office_470_1_analysis`](items/tests-test_office_analysis-py--test_office_470_1_analysis-fcb2e4a57b.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-501

シートをまたいで数式表示、段階評価、参照元・先とウォッチを切り替え、循環・エラーを検出して解決するまで前の保存値を保つ。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 14、実装位置 211、SQL 17
- [`tests/test_office_analysis.py::test_office_470_2_formula_diagnostics`](items/tests-test_office_analysis-py--test_office_470_2_formula_diagnostics-f2cdd2e8b0.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-502

同じxltxから2文書に独立したブックを作り、名前・入力規則・保護・式・印刷設定と原本の不変性を照合する。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 8、実装位置 201、SQL 18
- [`tests/test_office_analysis.py::test_office_470_3_template`](items/tests-test_office_analysis-py--test_office_470_3_template-4a4d92323b.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-503

既存Markdownと添付を変更せずにWordを別の下書きで作成・取込し、節・表・画像・スタイル・番号・校閲と部品の関連先を確認できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/revisions`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`outbox`、`policy`、`rev`
- 実測　検査式 8、実装位置 236、SQL 22
- [`tests/test_office_document.py::test_office_471_1_document_structure`](items/tests-test_office_document-py--test_office_471_1_document_structure-7129779af2.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-504

見出し・太字・斜体・取消線を原文と整形表示で往復し、書き出し時の欠落を位置別に示して、表や画像の参照の移動・削除を拒否する。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 14、実装位置 234、SQL 18
- [`tests/test_office_document.py::test_office_471_2_markdown`](items/tests-test_office_document-py--test_office_471_2_markdown-0f36b9877b.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-505

原本と無変更の保存は同一で、単語の編集では本文以外の全部品を保ち、未知の依存や保存失敗の後も直前の版に戻せる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 10、実装位置 215、SQL 18
- [`tests/test_office_document.py::test_office_471_3_immutable_word_parts`](items/tests-test_office_document-py--test_office_471_3_immutable_word_parts-889c9b06f7.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-506

文字範囲に和欧フォント・サイズ・色・太字・斜体・下線・取り消し線・上下付き・マーカー・間隔・網掛け・罫線を設定し、混在を確認してコピー・解除できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 13、実装位置 208、SQL 17
- [`tests/test_office_typography.py::test_office_472_1_character_style`](items/tests-test_office_typography-py--test_office_472_1_character_style-f5ebd86c20.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-507

段落の配置・左右インデント・字下げとぶら下げ・前後間隔・固定と倍数の行間・タブとリーダーを指定し、本文を変えずに設定を再利用できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 10、実装位置 207、SQL 17
- [`tests/test_office_typography.py::test_office_472_2_paragraph_style`](items/tests-test_office_typography-py--test_office_472_2_paragraph_style-1a1205142d.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-508

標準と見出し1〜9を使い、基準と次のスタイル・テーマ・文字と段落の書式を継承して、一括変更・解除・取り消し後も直接指定を保つ。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 11、実装位置 208、SQL 18
- [`tests/test_office_typography.py::test_office_472_3_inherit_and_override`](items/tests-test_office_typography-py--test_office_472_3_inherit_and_override-efe69ff407.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-509

和欧と数字の間隔、禁則・ぶら下げ、英単語の途中の折返し、文字幅と字数・行数のグリッドを指定し、PDF代替書体と改行の差を確認できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 15、実装位置 236、SQL 17
- [`tests/test_office_japanese.py::test_office_473_1_japanese_layout`](items/tests-test_office_japanese-py--test_office_473_1_japanese_layout-0462500e3e.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-510

縦書きと横書き、縦中横・ルビ・圏点・組み文字をWordの部品に保ち、異体字・絵文字・結合文字を文字単位で処理する。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 16、実装位置 232、SQL 17
- [`tests/test_office_japanese.py::test_office_473_2_vertical_ruby`](items/tests-test_office_japanese-py--test_office_473_2_vertical_ruby-cdeccfc5b9.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-511

再変換で結合文字を置き換え、親文字とルビをまとめて更新し、取り消しと再実行で対応を復元できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 4、実装位置 213、SQL 18
- [`tests/test_office_japanese.py::test_office_473_3_reconversion`](items/tests-test_office_japanese-py--test_office_473_3_reconversion-d90c543226.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-512

ページ表示と連続表示に使う節別の用紙・縦横・余白・綴じ代・見開き・段組みと6種類の区切りを指定できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 16、実装位置 236、SQL 17
- [`tests/test_office_sections.py::test_office_474_1_sections`](items/tests-test_office_sections-py--test_office_474_1_sections-4704965005.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-513

奇偶・先頭別のヘッダーとフッターを連動・解除し、番号形式と開始・総数、行番号、透かしと罫線を切り替えられる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 15、実装位置 238、SQL 17
- [`tests/test_office_sections.py::test_office_474_2_headers`](items/tests-test_office_sections-py--test_office_474_2_headers-5e18238ea4.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-514

見出しと次段落、段落の分割禁止、孤立行を紙面に反映し、印刷プレビューと同一の範囲・位置・ページ数でPDFを取得できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 10、実装位置 254、SQL 17
- [`tests/test_office_sections.py::test_office_474_3_word_print`](items/tests-test_office_sections-py--test_office_474_3_word_print-0a8a491968.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-515

箇条書き、途中再開・継続と多段階番号を作成し、見出しと階層を変更しても第1章・第1条・(1)・アの対応を保つ。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 14、実装位置 273、SQL 17
- [`tests/test_office_outline.py::test_office_475_1_numbering`](items/tests-test_office_outline-py--test_office_475_1_numbering-b3078645d7.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-516

章を移動・複製し、見出し・ブックマーク・内部と外部のリンク、目次・図表番号と索引・相互参照の本文とページを更新できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 21、実装位置 274、SQL 17
- [`tests/test_office_outline.py::test_office_475_2_contents`](items/tests-test_office_outline-py--test_office_475_2_contents-6b320a347c.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-517

更新前に命令・ロック・参照切れと差分を確認し、同じ版だけに適用する。承認版を開いても日付・ページ・番号と対象段落が変わらない。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/revisions`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`outbox`、`policy`、`rev`
- 実測　検査式 16、実装位置 284、SQL 23
- [`tests/test_office_outline.py::test_office_475_3_field_preview`](items/tests-test_office_outline-py--test_office_475_3_field_preview-19c4ac3289.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-518

Word表の行列を挿入・移動・削除し、結合と分割、表の連結、入れ子と文字列への変換で失う書式・位置を事前に確かめられる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 17、実装位置 228、SQL 18
- [`tests/test_office_word_table.py::test_office_476_1_grid`](items/tests-test_office_word_table-py--test_office_476_1_grid-29b85c2f26.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-519

表スタイルと回り込み、固定・自動・均等な列幅、行高、セルの配置と余白・文字方向・辺別の線種、色、網掛けを個別に変更できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 14、実装位置 257、SQL 17
- [`tests/test_office_word_table.py::test_office_476_2_borders`](items/tests-test_office_word_table-py--test_office_476_2_borders-a9764286e7.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-520

見出し2行と縦横結合を3ページで繰り返し、行の分割可否、入れ子・段落、並べ替えと行追加後の計算フィールドを保持する。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 24、実装位置 319、SQL 17
- [`tests/test_office_word_table.py::test_office_476_3_repeated_headers`](items/tests-test_office_word_table-py--test_office_476_3_repeated_headers-04f8b22462.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-521

行内・四角・外周・上下・背面・前面で画像の差し替えとトリミング、縦横比、回転、説明を編集し、改ページ後のアンカーと固定位置を確認できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 22、実装位置 270、SQL 18
- [`tests/test_office_media.py::test_office_477_1_pictures`](items/tests-test_office_media-py--test_office_477_1_pictures-9c4b6b9a9c.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-522

図形・矢印を整列してグループ化し、接続先と図形内の文字書式、重なり順を変更し、SmartArt・WordArt・静的SVGの保持範囲を確認できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 22、実装位置 272、SQL 17
- [`tests/test_office_media.py::test_office_477_2_shapes`](items/tests-test_office_media-py--test_office_477_2_shapes-190ff7f0d5.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-523

Wordのグラフと埋め込み元を同じ版で更新し、内部ブックの権限を確認して静止画と編集用を選び、外部自動更新と配布先への流出を防ぐ。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 21、実装位置 319、SQL 18
- [`tests/test_office_media.py::test_office_477_3_chart_book`](items/tests-test_office_media-py--test_office_477_3_chart_book-9bad7226b6.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-524

範囲への指摘と返信を保ち、解決後も再開でき、対象を失ったコメントは別の段落に付け替えない。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 21、実装位置 207、SQL 17
- [`tests/test_office_review.py::test_office_478_1_comment_threads`](items/tests-test_office_review-py--test_office_478_1_comment_threads-cbb1b73014.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-525

挿入・削除・移動・書式・表の履歴を変更前・変更後・見え消しで確認し、作成者・種類と範囲で絞って一部を保留できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 27、実装位置 248、SQL 17
- [`tests/test_office_review.py::test_office_478_2_scope`](items/tests-test_office_review-py--test_office_478_2_scope-da196a57ee.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-526

複数人から受け取った版の差分を照合し、重なる提案と認証者を区別して統合し、未処理の指摘と変更を申請前に確認できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`outbox`、`policy`、`rev`
- 実測　検査式 19、実装位置 277、SQL 24
- [`tests/test_office_review.py::test_office_478_3_compare`](items/tests-test_office_review-py--test_office_478_3_compare-9625ba5e99.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-527

節ごとの脚注と文末脚注を移動・変換して番号と相互参照を更新し、連番、区切り線、注の本文と削除対象を確認できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 18、実装位置 218、SQL 17
- [`tests/test_office_sources.py::test_office_479_1_footnotes`](items/tests-test_office_sources-py--test_office_479_1_footnotes-9011c60c37.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-528

文書内の引用タグごとに著者・題名・出版年・引用ページを管理し、出典の更新・重複と解除を各引用と文献一覧に反映できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 18、実装位置 226、SQL 17
- [`tests/test_office_sources.py::test_office_479_2_bibliography`](items/tests-test_office_sources-py--test_office_479_2_bibliography-3cfec10a02.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-529

分数・上下付き・根号・総和・積分・行列・ギリシャ文字の数式を部品のまま編集し、画像化で失う再編集性と変換後の画像を事前に確認できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 18、実装位置 235、SQL 18
- [`tests/test_office_sources.py::test_office_479_3_equations`](items/tests-test_office_sources-py--test_office_479_3_equations-9749504620.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-530

本文・段落範囲で全半角、かな、英字大小、ワイルドカード、書式、タブや行と段落の区切りを指定し、一致件数を確認して一括置換と取り消しができる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 26、実装位置 224、SQL 18
- [`tests/test_office_editing.py::test_office_480_1_replace`](items/tests-test_office_editing-py--test_office_480_1_replace-8493eaf7dd.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-531

文字数・語数・ページ数と編集記号を確認し、本文を外部に送らず誤字・重複・表記ゆれ・用語辞書の候補を無視、個別修正、再確認できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 12、実装位置 263、SQL 18
- [`tests/test_office_editing.py::test_office_480_2_proofread`](items/tests-test_office_editing-py--test_office_480_2_proofread-bbdd4f525f.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-532

Wordの貼り付けを元書式・貼付先書式・文字のみから選び、キーとタッチで操作し、拡大・読み上げと見出し階層、代替テキスト、表見出しの点検ができる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 13、実装位置 244、SQL 17
- [`tests/test_office_editing.py::test_office_480_3_paste_accessibility`](items/tests-test_office_editing-py--test_office_480_3_paste_accessibility-e6baf26800.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-533

文継の申請書やDOTXの表紙、定型文、ヘッダー、スタイル、文書情報と版番号を引き継ぎ、記入値・画像・作成者・履歴を残さず新規文書を別々に作れる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 29、実装位置 277、SQL 18
- [`tests/test_office_form.py::test_office_481_1_template`](items/tests-test_office_form-py--test_office_481_1_template-1d78260c2b.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-534

テキスト、リッチテキスト、チェック、日付、選択、画像、繰り返しの入力欄を作成して、識別子、初期表示、候補、ロック、必須とエラーを確認できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 31、実装位置 253、SQL 17
- [`tests/test_office_form.py::test_office_481_2_controls`](items/tests-test_office_form-py--test_office_481_2_controls-67282f0752.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-535

記入・校閲・読み取りの制限と例外範囲を維持し、不明な制限の解除を拒み、記入後の差し戻しと再提出でも原本と旧公開版を再現できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`GET /api/documents/{key}`、`POST /api/answers`、`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`POST /api/search`、`PUT /api/documents/{key}/settings`
- 論理種別　`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`index`、`office-draft`、`office-operation`、`outbox`、`policy`、`rev`
- 実測　検査式 22、実装位置 370、SQL 28
- [`tests/test_office_form.py::test_office_481_3_restrictions`](items/tests-test_office_form-py--test_office_481_3_restrictions-c238225b8a.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-536

文継の表とExcelの公開版、手元のExcel・CSVから見える列を対応付け、抽出・整列・重複・空欄と郵便番号の先頭ゼロ、日付・金額の表示を確認できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/revisions`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`outbox`、`policy`、`rev`
- 実測　検査式 29、実装位置 326、SQL 22
- [`tests/test_office_merge.py::test_office_482_1_recipients`](items/tests-test_office_merge-py--test_office_482_1_recipients-b8a20bfbff.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-537

案内状・封筒・ラベルの配置、宛名・敬称・条件分岐を指定して、ひな形にはWordフィールドを残し、完成版から接続先・別の宛先・不要な列を除外できる。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`policy`
- 実測　検査式 29、実装位置 220、SQL 17
- [`tests/test_office_merge.py::test_office_482_2_fields`](items/tests-test_office_merge-py--test_office_482_2_fields-521bac1d5c.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### PUB-538

選択した3件の対象とページを確認し、DOCX・PDFを一括または個別に取得でき、再実行は重複せず、権限取消・途中失敗時は未完成の成果物を取得できない。

- 前提　文書と公開範囲が設定済み　Officeの編集・版・互換性
- 仮定　合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/revisions`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`office-draft`、`office-operation`、`outbox`、`policy`、`rev`
- 実測　検査式 19、実装位置 301、SQL 21
- [`tests/test_office_merge.py::test_office_482_3_delivery`](items/tests-test_office_merge-py--test_office_482_3_delivery-8832e04696.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-001

新しいパッケージを加えるときは依存できる相手を明示する。

- 前提　対象のコミットと検査方法を特定できる　依存境界
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 1、実装位置 0、SQL 0
- [`tests/architecture/test_dependencies.py::test_all_packages_have_dependency_rules`](items/tests-architecture-test_dependencies-py--test_all_packages_have_dependency_rules-4a305c8813.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### QA-002

各パッケージは許可された層だけに依存し、画面や永続化の責務を分離する。

- 前提　対象のコミットと検査方法を特定できる　依存境界
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 1、実装位置 0、SQL 0
- [`tests/architecture/test_dependencies.py::test_package_dependencies[agent]`](items/tests-architecture-test_dependencies-py--test_package_dependencies-agent--0151809403.md)
- [`tests/architecture/test_dependencies.py::test_package_dependencies[backend]`](items/tests-architecture-test_dependencies-py--test_package_dependencies-backend--4e12b09d33.md)
- [`tests/architecture/test_dependencies.py::test_package_dependencies[database]`](items/tests-architecture-test_dependencies-py--test_package_dependencies-database--7262b67e96.md)
- [`tests/architecture/test_dependencies.py::test_package_dependencies[frontend]`](items/tests-architecture-test_dependencies-py--test_package_dependencies-frontend--922e9dfb5c.md)
- [`tests/architecture/test_dependencies.py::test_package_dependencies[infra]`](items/tests-architecture-test_dependencies-py--test_package_dependencies-infra--b94fe01c86.md)
- [`tests/architecture/test_dependencies.py::test_package_dependencies[model]`](items/tests-architecture-test_dependencies-py--test_package_dependencies-model--522e26482a.md)
- [`tests/architecture/test_dependencies.py::test_package_dependencies[tools]`](items/tests-architecture-test_dependencies-py--test_package_dependencies-tools--d51f62acc1.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### QA-003

別名・相対・関数内のインポートでも、許可した参照と違反を区別できる。

- 前提　対象のコミットと検査方法を特定できる　依存境界
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 2、実装位置 0、SQL 0
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[agent/src/retrieval.py-from . import semantic-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-agent-src-retrieval-py-from---7073162d50.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[agent/src/search.py-from ...database.src import store-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-agent-src-search-py-from----d-468b2e94f2.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[backend/src/wiki.py-from ...database.src.store import uid-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-backend-src-wiki-py-from----d-9ed6683f4b.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[backend/src/wiki.py-from packages import agent, frontend-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-backend-src-wiki-py-from-pack-f6402dd9c5.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[backend/src/wiki.py-from packages.model.encoder import handler-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-backend-src-wiki-py-from-pack-a43fe58b90.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[database/src/store.py-def read():\n    import fastapi as api-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-database-src-store-py-def-rea-53b7b33ba1.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/actions/attachment_download.py-from pages.workspace import download-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-actions--9772f76081.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/actions/markdown_import.py-from .editor import unmasked_links-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-actions--4456b16917.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/actions/markdown_import.py-from editor import unmasked_links-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-actions--e7cf994ddd.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/actions/reader_ai.py-from pages.reader import remember_reader_position-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-actions--ac0631be15.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/actions/reader_ai.py-from runtime.reader_state import begin_reader_request-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-actions--6ea46cc918.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/app.py-from pages.workspace import content-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-app-py-f-02217bc76e.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/components/controls.py-from components.ui import state-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-componen-b1508e12cd.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/components/controls.py-from packages.database.src import store-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-componen-9b90599bcf.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/components/controls.py-from pages.reader import reader-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-componen-682fff1bb8.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/components/ui.py-from components.controls import operation-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-componen-632116580f.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/components/ui.py-from pages.workspace import content-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-componen-d9079c3338.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/editor.py-from .markdown_import import unmasked_links-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-editor-p-af693f5bd7.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/editor.py-from rich_editor import rich_controls-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-editor-p-6f831ff77c.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/native_format.py-from editor import markdown_emphasis_runs-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_f-bb1355f80c.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/native_format.py-from native_grid_ui import Editor-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_f-1b84670c2b.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/native_format.py-from packages.model.src.spreadsheet_display import MARKDOWN_EMPHASIS-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_f-84c0643c35.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/native_grid_ui.py-from native_grid import Grid-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_g-60e02b747c.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/native_grid_ui.py-from native_inline_ui import render-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_g-8c2a6f3c6e.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/native_inline_ui.py-from native_grid_ui import Editor-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_i-f6b917b1bc.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/native_inline_ui.py-from native_state import lookup, pending-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_i-1c2d01bddc.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/native_inline_ui.py-from native_table_ui import lookup-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_i-4db04c2838.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/native_state.py-from native_table_ui import controls-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_s-edd67e38e2.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/native_state.py-from native_tables import collect-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_s-10de34cf98.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/native_table_ui.py-from native_state import lookup-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_t-bf06278f8b.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/native_table_ui.py-from pages.workspace import save-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_t-2c6a5578e5.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/native_tables.py-from native_table_ui import controls-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-native_t-3ca4598f36.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/pages/manual.py-from runtime.articles import matches-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-pages-ma-b4b5a1098d.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/pages/reader.py-from actions.reader_ai import ask_reader-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-pages-re-461eface10.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/pages/review_ui.py-from .workspace import content-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-pages-re-17c47ba9d3.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/pages/workspace.py-from actions.attachment_download import transfer_attachment-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-pages-wo-416c94359b.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/pages/workspace.py-from rich_editor import rich_controls-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-pages-wo-eae04859b8.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/pages/workspace.py-from runtime.organization_inputs import eligible_parents-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-pages-wo-f016e7acb6.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/rich_editor.py-from editor import visual_blocks-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-rich_edi-1a8095e7de.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/rich_editor.py-from native_inline_ui import InlineEditor-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-rich_edi-8be6433ff6.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/rich_editor.py-from native_tables import MARKER-False]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-rich_edi-a21a65a0fd.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/rich_editor.py-from pages.workspace import content-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-rich_edi-3f3bafc067.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/runtime/articles.py-from pages.manual import guides-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-runtime--ed3b8c9627.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/runtime/organization_inputs.py-from pages.workspace import save_group-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-runtime--bfacb26499.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[frontend/src/web_app/runtime/reader_state.py-from actions.reader_ai import ask_reader-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-frontend-src-web_app-runtime--e3d4ccf979.md)
- [`tests/architecture/test_dependencies.py::test_dependency_rule_examples[model/src/decision.py-import onnxruntime-True]`](items/tests-architecture-test_dependencies-py--test_dependency_rule_examples-model-src-decision-py-import--1b3c6c0fe0.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### QA-004

レビュー担当者はHTTP検査と関連画面を往復でき、結果・画像・対応の欠落を検出できる。

- 前提　対象のコミットと検査方法を特定できる　受入証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 23、実装位置 24、SQL 0
- [`tests/architecture/test_item_evidence.py::test_item_evidence`](items/tests-architecture-test_item_evidence-py--test_item_evidence-ccb186b8a6.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-005

認証値を除いた実測値を証跡に残し、標準出力の原文は公開しない。

- 前提　対象のコミットと検査方法を特定できる　受入証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 1、実装位置 2、SQL 0
- [`tests/architecture/test_item_evidence.py::test_sanitized_observations`](items/tests-architecture-test_item_evidence-py--test_sanitized_observations-0af646c59c.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-006

仕様の変更がAPI詳細・スキーマ・DB定義・インフラ設定の各資料に反映される。

- 前提　対象のコミットと検査方法を特定できる　設計生成
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 46、実装位置 32、SQL 0
- [`tests/architecture/test_design_docs.py::test_generated_design`](items/tests-architecture-test_design_docs-py--test_generated_design-70ec1ecf77.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-007

レビュー担当者は日本語の対象業務と、Quintの不変条件・Leanの定理を検証対象のソースと照合できる。

- 前提　対象のコミットと検査方法を特定できる　設計生成
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 2、実装位置 2、SQL 0
- [`tests/architecture/test_design_docs.py::test_formal_docs`](items/tests-architecture-test_design_docs-py--test_formal_docs-dc913fdb09.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-008

マージ判定には品質・受入・Quint・Lean・配布の各検証結果がすべて届き、固定依存環境で最終判定する。

- 前提　対象のコミットと検査方法を特定できる　CIと要求対応
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 19、実装位置 0、SQL 0
- [`tests/architecture/test_verification.py::test_required_verification_jobs`](items/tests-architecture-test_verification-py--test_required_verification_jobs-184ce1e3a3.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### QA-009

仕様生成は登録済みAPIの契約とテストに記載した受入条件を出力する。

- 前提　対象のコミットと検査方法を特定できる　CIと要求対応
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 14、実装位置 104、SQL 0
- [`tests/architecture/test_verification.py::test_generated_contracts`](items/tests-architecture-test_verification-py--test_generated_contracts-5c426bca03.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-010

配布・受入・負荷・独立計測を並列で実行し、同じ実行の成果物だけを証跡に集約する。

- 前提　対象のコミットと検査方法を特定できる　CIと要求対応
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 57、実装位置 0、SQL 0
- [`tests/architecture/test_verification.py::test_evidence_fan_in`](items/tests-architecture-test_verification-py--test_evidence_fan_in-4e7a732bc8.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### QA-011

仕様の成功応答・未認証・入力エラーを照合し、本人の閲覧履歴は識別子を載せず件数と検査式を確認できる。

- 前提　対象のコミットと検査方法を特定できる　契約証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 16、実装位置 19、SQL 0
- [`tests/architecture/test_http_evidence.py::test_contract_evidence`](items/tests-architecture-test_http_evidence-py--test_contract_evidence-b010a11545.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-012

基準未満のパッケージを他で相殺せず、ファイル別に実行0件と分岐なしを区別する。

- 前提　対象のコミットと検査方法を特定できる　契約証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 22、実装位置 18、SQL 0
- [`tests/architecture/test_http_evidence.py::test_package_coverage_gate[backend-covered_branches]`](items/tests-architecture-test_http_evidence-py--test_package_coverage_gate-backend-covered_branches--5c45e1d3f2.md)
- [`tests/architecture/test_http_evidence.py::test_package_coverage_gate[backend-covered_lines]`](items/tests-architecture-test_http_evidence-py--test_package_coverage_gate-backend-covered_lines--2ec0d4a061.md)
- [`tests/architecture/test_http_evidence.py::test_package_coverage_gate[infra-covered_branches]`](items/tests-architecture-test_http_evidence-py--test_package_coverage_gate-infra-covered_branches--d9fbc1e4d6.md)
- [`tests/architecture/test_http_evidence.py::test_package_coverage_gate[infra-covered_lines]`](items/tests-architecture-test_http_evidence-py--test_package_coverage_gate-infra-covered_lines--08a3c39e51.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-013

すべての受入条件を利用者の要求に対応させ、孤立したケースや削除された検査を検出する。

- 前提　対象のコミットと検査方法を特定できる　CIと要求対応
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 3、実装位置 5、SQL 0
- [`tests/architecture/test_verification.py::test_objective_mapping`](items/tests-architecture-test_verification-py--test_objective_mapping-2dadf19abc.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-014

レビュー担当者の必須ゲートは失敗・中断・未実行・欠落のどれでも止まる。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 1、実装位置 1、SQL 0
- [`tests/architecture/test_quality_gates.py::test_gate_results[cancelled]`](items/tests-architecture-test_quality_gates-py--test_gate_results-cancelled--b590f14ace.md)
- [`tests/architecture/test_quality_gates.py::test_gate_results[failure]`](items/tests-architecture-test_quality_gates-py--test_gate_results-failure--645ff6950f.md)
- [`tests/architecture/test_quality_gates.py::test_gate_results[missing]`](items/tests-architecture-test_quality_gates-py--test_gate_results-missing--dfdeee7508.md)
- [`tests/architecture/test_quality_gates.py::test_gate_results[skipped]`](items/tests-architecture-test_quality_gates-py--test_gate_results-skipped--ec596c8d36.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-015

異なる版・PR・実行・リポジトリの証跡や改変した成果物は受け入れない。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 1、実装位置 3、SQL 0
- [`tests/architecture/test_quality_gates.py::test_evidence_identity[event]`](items/tests-architecture-test_quality_gates-py--test_evidence_identity-event--a310e728f8.md)
- [`tests/architecture/test_quality_gates.py::test_evidence_identity[file]`](items/tests-architecture-test_quality_gates-py--test_evidence_identity-file--af8b200ce5.md)
- [`tests/architecture/test_quality_gates.py::test_evidence_identity[pr]`](items/tests-architecture-test_quality_gates-py--test_evidence_identity-pr--1252cf5263.md)
- [`tests/architecture/test_quality_gates.py::test_evidence_identity[repository]`](items/tests-architecture-test_quality_gates-py--test_evidence_identity-repository--69ff5fb5cd.md)
- [`tests/architecture/test_quality_gates.py::test_evidence_identity[run]`](items/tests-architecture-test_quality_gates-py--test_evidence_identity-run--623d41a6d8.md)
- [`tests/architecture/test_quality_gates.py::test_evidence_identity[sha]`](items/tests-architecture-test_quality_gates-py--test_evidence_identity-sha--b1594b3f96.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-016

掲載版の手編集・欠落・余剰を、空の出力先から再生成した版との差分で特定する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 1、実装位置 3、SQL 0
- [`tests/architecture/test_quality_gates.py::test_reproducible_outputs[\u4f59\u5270]`](items/tests-architecture-test_quality_gates-py--test_reproducible_outputs--u4f59-u5270--483da71797.md)
- [`tests/architecture/test_quality_gates.py::test_reproducible_outputs[\u624b\u7de8\u96c6]`](items/tests-architecture-test_quality_gates-py--test_reproducible_outputs--u624b-u7de8-u96c6--08ae9adcd4.md)
- [`tests/architecture/test_quality_gates.py::test_reproducible_outputs[\u6b20\u843d]`](items/tests-architecture-test_quality_gates-py--test_reproducible_outputs--u6b20-u843d--88052e8b92.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-017

運用担当者はIDの再利用、公開操作の未対応、理由のない受入変更を検出できる。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 6、実装位置 7、SQL 0
- [`tests/architecture/test_quality_gates.py::test_requirement_changes`](items/tests-architecture-test_quality_gates-py--test_requirement_changes-697af22cd7.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-018

未登録のパッケージと規約外の配置をパス付きで拒否し、全追跡ファイルを検査する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 13、実装位置 7、SQL 0
- [`tests/architecture/test_quality_gates.py::test_source_placement`](items/tests-architecture-test_quality_gates-py--test_source_placement-3f2428793a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-019

試験配備の成功、異なる版の公開失敗、直前版への復旧をHTTP応答で確認する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 2、実装位置 2、SQL 0
- [`tests/architecture/test_quality_gates.py::test_release_selection`](items/tests-architecture-test_quality_gates-py--test_release_selection-b9e16297b4.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-020

全変更種別・不明なパスでも同じ版の必須検査が選ばれ、集約条件は実設定と一致する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 4、実装位置 2、SQL 0
- [`tests/architecture/test_quality_gates.py::test_gate_layout[README.md]`](items/tests-architecture-test_quality_gates-py--test_gate_layout-README-md--e1c9506858.md)
- [`tests/architecture/test_quality_gates.py::test_gate_layout[packages/infra/app.py]`](items/tests-architecture-test_quality_gates-py--test_gate_layout-packages-infra-app-py--44d093f62f.md)
- [`tests/architecture/test_quality_gates.py::test_gate_layout[tests/test_api.py]`](items/tests-architecture-test_quality_gates-py--test_gate_layout-tests-test_api-py--82d55d74a0.md)
- [`tests/architecture/test_quality_gates.py::test_gate_layout[unknown]`](items/tests-architecture-test_quality_gates-py--test_gate_layout-unknown--a561728e9f.md)
- [`tests/architecture/test_quality_gates.py::test_gate_layout[uv.lock]`](items/tests-architecture-test_quality_gates-py--test_gate_layout-uv-lock--551d78da2d.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-021

証跡公開は照合済みのチェックアウト・統合イベント・一件のマージ済みPRだけを受け入れる。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 11、実装位置 4、SQL 0
- [`tests/architecture/test_quality_gates.py::test_archive_lineage`](items/tests-architecture-test_quality_gates-py--test_archive_lineage-5f61ee7f68.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-022

運用担当者は条件ごとに未実行・部分実行・検査式未実行・不合格・対象外・成功を区別できる。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 4、実装位置 5、SQL 0
- [`tests/architecture/test_quality_gates.py::test_condition_results`](items/tests-architecture-test_quality_gates-py--test_condition_results-9d5d669a73.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-023

引き継ぎ表の17タスクは実在する正本を指し、定期検査と配備確認を追跡でき、同じmainの全検査成功を待ち、古い版は配備しない。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 3、実装位置 0、SQL 0
- [`tests/architecture/test_quality_gates.py::test_policy_provenance`](items/tests-architecture-test_quality_gates-py--test_policy_provenance-a28d18596b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### QA-024

公開境界の和名・入出力・副作用を生成資料に反映し、内部・第三者・生成ファイルを検査対象から除く。

- 前提　対象のコミットと検査方法を特定できる　設計生成
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 26、実装位置 14、SQL 0
- [`tests/architecture/test_design_docs.py::test_public_module_descriptions`](items/tests-architecture-test_design_docs-py--test_public_module_descriptions-d4f18dc568.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-025

最終判定は部分実行・別版・未達と、測定対象の欠落や実行明細と集計値の不一致を拒否する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 9、実装位置 25、SQL 0
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u30d5\u30a1\u30a4\u30eb\u91cd\u8907]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u30d5-u30a1-u30a4-u30eb-u91cd-u89-0cc44f3354.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u4e0b\u66f8\u304d\u518d\u9001\u8a3c\u8de1\u5168\u4f53\u6b20\u6e2c]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u4e0b-u66f8-u304d-u518d-u9001-u8a-3f3bcf3728.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u4e0b\u66f8\u304d\u518d\u9001\u8a3c\u8de1\u5358\u4f53\u6b20\u6e2c]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u4e0b-u66f8-u304d-u518d-u9001-u8a-11fbffe196.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u5168\u4f53\u3067\u5bfe\u8c61\u5916\u88dc\u586b]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5168-u4f53-u3067-u5bfe-u8c61-u59-5c0543f877.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u5168\u4f53\u306e\u884c\u8a73\u7d30\u4e0d\u4e00\u81f4]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5168-u4f53-u306e-u884c-u8a73-u7d-4ff1706f9e.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u5168\u4f53\u306e\u8a73\u7d30\u6b20\u843d]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5168-u4f53-u306e-u8a73-u7d30-u6b-338f98ed7d.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u5168\u4f53\u30d5\u30a1\u30a4\u30eb\u6b20\u843d]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5168-u4f53-u30d5-u30a1-u30a4-u30-efc994bc7e.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u5168\u4f53\u5206\u5c90\u6b20\u6e2c]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5168-u4f53-u5206-u5c90-u6b20-u6e-d90707f78d.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u5206\u5272\u64ae\u5f71\u5358\u4f53\u6b20\u6e2c]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5206-u5272-u64ae-u5f71-u5358-u4f-3339740f21.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u5206\u5c90\u4e0d\u8db3]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5206-u5c90-u4e0d-u8db3--d9b541cfb3.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u5225SHA]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5225SHA--b96cf5dc6b.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u5225\u5b9f\u6e2c\u5143]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5225-u5b9f-u6e2c-u5143--8b886ff05c.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u5358\u4f53\u3067\u5bfe\u8c61\u5916\u88dc\u586b]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5358-u4f53-u3067-u5bfe-u8c61-u59-cfa8e40468.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u5358\u4f53\u306e\u5206\u5c90\u8a73\u7d30\u91cd\u8907]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5358-u4f53-u306e-u5206-u5c90-u8a-29eda6c739.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u5358\u4f53\u30d5\u30a1\u30a4\u30eb\u6b20\u843d]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5358-u4f53-u30d5-u30a1-u30a4-u30-b87a77406d.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u5358\u4f53\u500b\u5225\u5206\u5c90\u4e0d\u8db3]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5358-u4f53-u500b-u5225-u5206-u5c-2464acefc9.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u5358\u4f53\u5206\u5c90\u6b20\u6e2c]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5358-u4f53-u5206-u5c90-u6b20-u6e-32e3b9416d.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u5bfe\u5fdc\u6761\u4ef6\u306a\u3057]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u5bfe-u5fdc-u6761-u4ef6-u306a-u30-3857da28a9.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u65b0\u898f\u500b\u5225\u5206\u5c90\u4e0d\u8db3]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u65b0-u898f-u500b-u5225-u5206-u5c-e2ef9b17d2.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u65b0\u898f\u5358\u4f53\u6b20\u6e2c]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u65b0-u898f-u5358-u4f53-u6b20-u6e-44ada08a0b.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u672a\u5b9f\u884c]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u672a-u5b9f-u884c--5283172346.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u672c\u756a\u7de8\u96c6\u8a31\u53ef\u6b20\u6e2c]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u672c-u756a-u7de8-u96c6-u8a31-u53-b54f06ab2c.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u6761\u4ef6\u6b20\u843d]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u6761-u4ef6-u6b20-u843d--5d8d976976.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u691c\u67fb\u5668\u5168\u4f53\u6b20\u6e2c]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u691c-u67fb-u5668-u5168-u4f53-u6b-27032614e7.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u691c\u67fb\u5668\u5168\u4f53\u884c\u4e0d\u8db3]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u691c-u67fb-u5668-u5168-u4f53-u88-10e0a9737b.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u691c\u67fb\u5668\u5358\u4f53\u6b20\u6e2c]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u691c-u67fb-u5668-u5358-u4f53-u6b-81bfaac0b5.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u691c\u67fb\u5668\u5358\u4f53\u884c\u4e0d\u8db3]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u691c-u67fb-u5668-u5358-u4f53-u88-cfdb1a02a4.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u691c\u67fb\u5f0f\u672a\u5b9f\u884c]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u691c-u67fb-u5f0f-u672a-u5b9f-u88-f00b2a6d6b.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u6a5f\u80fd\u8a3c\u8de1\u6b20\u6e2c]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u6a5f-u80fd-u8a3c-u8de1-u6b20-u6e-6cf3ff42be.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u6b63\u5e38]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u6b63-u5e38--aa7a437202.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u753b\u9762\u5168\u4f53\u5206\u5c90\u4e0d\u8db3]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u753b-u9762-u5168-u4f53-u5206-u5c-128beef100.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u753b\u9762\u5168\u4f53\u6b20\u6e2c]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u753b-u9762-u5168-u4f53-u6b20-u6e-9fb619ee5b.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u753b\u9762\u5358\u4f53\u5206\u5c90\u4e0d\u8db3]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u753b-u9762-u5358-u4f53-u5206-u5c-4ca1686e9b.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u753b\u9762\u5358\u4f53\u6b20\u6e2c]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u753b-u9762-u5358-u4f53-u6b20-u6e-8413e639a1.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u7a7a\u8a08\u753b]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u7a7a-u8a08-u753b--19664e1e64.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u884c\u4e0d\u8db3]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u884c-u4e0d-u8db3--26b334aabe.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u90e8\u5206\u5b9f\u884c]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u90e8-u5206-u5b9f-u884c--7bdfea34d5.md)
- [`tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u91cd\u8907\u8a08\u753b]`](items/tests-architecture-test_quality_gates-py--test_acceptance_verdict--u91cd-u8907-u8a08-u753b--9db0ad6fe6.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-026

一時Git履歴への保存・無変更の再実行・欠落だけの復旧を区別し、別版や破損証跡を拒否する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 63、実装位置 26、SQL 0
- [`tests/architecture/test_quality_gates.py::test_archive_recovery`](items/tests-architecture-test_quality_gates-py--test_archive_recovery-ab6412e0ba.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-027

通常PRは読み取り専用とし、証跡の書き込みを統合版またはmain環境で確認した復旧に限定する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 6、実装位置 0、SQL 0
- [`tests/architecture/test_quality_gates.py::test_evidence_write_permissions`](items/tests-architecture-test_quality_gates-py--test_evidence_write_permissions-e025fb3b32.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### QA-028

Lambda呼出しの正常例を通し、SDKの引数・戻り値の誤りを両検査器で検出して比較できる。

- 前提　対象のコミットと検査方法を特定できる　CIと要求対応
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 3、実装位置 1、SQL 0
- [`tests/architecture/test_verification.py::test_sdk_type_detection`](items/tests-architecture-test_verification-py--test_sdk_type_detection-4f7a4e4593.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-029

設定・組織・文書・承認の競合理由を操作ごとに応答と照合し、対象や監査を変えない。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/rules`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`POST /api/rules`、`POST /api/rules/{key}/approve`、`PUT /api/approval-policy`、`PUT /api/documents/{key}/settings`、`PUT /api/groups/{key}`、`PUT /api/metadata/{key}`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`policy`、`rev`、`rule`
- 実測　検査式 6、実装位置 86、SQL 24
- [`tests/test_http_contracts.py::test_concurrent_update_contract`](items/tests-test_http_contracts-py--test_concurrent_update_contract-5601aedcfb.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-030

JSON応答と添付のバイナリ契約を登録し、誤った成功応答と未登録の操作を拒否する。

- 前提　対象のコミットと検査方法を特定できる　公開入口
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 36、実装位置 8、SQL 0
- [`tests/architecture/test_api.py::test_response_schema_contract`](items/tests-architecture-test_api-py--test_response_schema_contract-b2da4163e5.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-031

依存の通常・セキュリティ更新を区別し、画像・JUnit・受入JSONの欠落や改変を検出する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 6、実装位置 3、SQL 0
- [`tests/architecture/test_quality_gates.py::test_dependency_artifacts`](items/tests-architecture-test_quality_gates-py--test_dependency_artifacts-d8ea946b99.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-032

差分で影響する検査を追跡し、全件計画に対するシャードの欠落・重複・途中失敗を拒否する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 13、実装位置 14、SQL 0
- [`tests/architecture/test_quality_gates.py::test_quint_shard_plan`](items/tests-architecture-test_quality_gates-py--test_quint_shard_plan-d468d94aff.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-033

変異を検出したと判定するのは同一ケースで指定した業務上の検査式が失敗した場合に限る。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 11、実装位置 4、SQL 0
- [`tests/architecture/test_quality_gates.py::test_mutation_judgement`](items/tests-architecture-test_quality_gates-py--test_mutation_judgement-be05c1b50a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-034

配布コードではSQL値を束縛し、未検証のHTML、動的実行とテスト専用の依存を拒否する。

- 前提　対象のコミットと検査方法を特定できる　依存境界
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 8、実装位置 12、SQL 0
- [`tests/architecture/test_dependencies.py::test_source_safety`](items/tests-architecture-test_dependencies-py--test_source_safety-f863256564.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-035

通常・浅い取得で部分ステージを検査し、mainの削除と履歴消失を送信前に拒否する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 6、実装位置 0、SQL 0
- [`tests/architecture/test_quality_gates.py::test_repository_hooks`](items/tests-architecture-test_quality_gates-py--test_repository_hooks-25f687b5cf.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### QA-036

失敗分だけを再実行しても各ジョブの成功した試行だけを採用し、失効・別版・重複・失敗を拒否する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 8、実装位置 4、SQL 0
- [`tests/architecture/test_quality_gates.py::test_retry_selection`](items/tests-architecture-test_quality_gates-py--test_retry_selection-8554c91615.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-037

配布物の不足・旧資材・内容差と準備済み依存の改変をオフラインで検出する。

- 前提　対象のコミットと検査方法を特定できる　配布
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 3、実装位置 3、SQL 0
- [`tests/architecture/test_distribution.py::test_offline_inventory`](items/tests-architecture-test_distribution-py--test_offline_inventory-e427928dbf.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-038

同じ障害例で修正前後の検査式と既存の正常例を照合し、誤合格・誤不合格・証跡を別々に集計する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 5、実装位置 4、SQL 0
- [`tests/architecture/test_quality_gates.py::test_regression_control`](items/tests-architecture-test_quality_gates-py--test_regression_control-9949ec2f78.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-039

固定依存の脆弱性と取得失敗を区別し、ブラウザーの一時的な取得障害だけを最大3回試す。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 2、実装位置 16、SQL 0
- [`tests/architecture/test_quality_gates.py::test_audit_outcomes`](items/tests-architecture-test_quality_gates-py--test_audit_outcomes-b918749ae8.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-040

配布対象の欠測と定数・自己比較・明らかに到達しない検査式を拒み、期待例外を区別する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 4、実装位置 9、SQL 0
- [`tests/architecture/test_quality_gates.py::test_coverage_inventory`](items/tests-architecture-test_quality_gates-py--test_coverage_inventory-9968a0b8c4.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-041

複数のHTTP応答を順序と検査式で照合し、添付のサイズと空の一覧と本文なしを区別する。拒否応答の本文や認証情報を掲載しない。

- 前提　対象のコミットと検査方法を特定できる　契約証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 16、実装位置 28、SQL 0
- [`tests/architecture/test_http_evidence.py::test_masked_http_trace`](items/tests-architecture-test_http_evidence-py--test_masked_http_trace-a60b8785bb.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-042

型付き要求から全条件を復元し、重複、複合、空の観測点と理由のない廃止を検出する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 9、実装位置 4、SQL 0
- [`tests/architecture/test_quality_gates.py::test_requirement_catalog`](items/tests-architecture-test_quality_gates-py--test_requirement_catalog-719ee40eca.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-043

開発規則の検査先と実行を確認し、規則番号や理由のない抑止、合格扱いの未実行を拒否する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 4、実装位置 2、SQL 0
- [`tests/architecture/test_quality_gates.py::test_rule_inventory`](items/tests-architecture-test_quality_gates-py--test_rule_inventory-2a7c7da4e3.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-044

各公開操作の中断・逆順・重複と、認可の未知操作、古い所属と権限拡大を検出する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 5、実装位置 2、SQL 0
- [`tests/architecture/test_quality_gates.py::test_replay_order`](items/tests-architecture-test_quality_gates-py--test_replay_order-0b9baf5660.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-045

第一親から形式仕様・DB移行・永続ストレージ配備・非掲載経路の検査先をたどり、履歴欠損と行移動を区別する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 7、実装位置 86、SQL 0
- [`tests/architecture/test_quality_gates.py::test_requirement_history`](items/tests-architecture-test_quality_gates-py--test_requirement_history-834b8fcc20.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-046

合成画面とSQLの対応では未登録の更新先、認可の欠落と主要な成功通信の欠測を拒否する。

- 前提　対象のコミットと検査方法を特定できる　設計生成
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 18、実装位置 19、SQL 0
- [`tests/architecture/test_design_docs.py::test_browser_contract`](items/tests-architecture-test_design_docs-py--test_browser_contract-9eba0ba122.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-047

OpenAPIの必須・長さ・添付形式と実際の受付を照合し、不正入力で版や監査を増やさない。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}/attachments/{name}`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 6、実装位置 89、SQL 19
- [`tests/test_http_contracts.py::test_openapi_boundaries`](items/tests-test_http_contracts-py--test_openapi_boundaries-ddd9d602a1.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-048

認証拒否・秘匿・入力拒否・内部障害の形式を検査し、OpenAPIとHTTPの対応漏れを検出する。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}`、`GET /api/inquiries`、`GET /api/me`
- 論理種別　`doc`、`governance`
- 実測　検査式 5、実装位置 29、SQL 2
- [`tests/test_http_contracts.py::test_openapi_error_shapes`](items/tests-test_http_contracts-py--test_openapi_error_shapes-35c9423e21.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-049

画面の短縮名と別名を解決し、移動では増えない孤立・相互再帰・循環・非公開参照を検出する。

- 前提　対象のコミットと検査方法を特定できる　依存境界
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 14、実装位置 23、SQL 0
- [`tests/architecture/test_dependencies.py::test_packaged_references`](items/tests-architecture-test_dependencies-py--test_packaged_references-4d5396672b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-050

合成した実テンプレートから固定版・配備元を確かめ、不正な指定では合成を拒否する。

- 前提　対象のコミットと検査方法を特定できる　インフラ
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 40、実装位置 24、SQL 0
- [`tests/architecture/test_infrastructure.py::test_infra_in_process`](items/tests-architecture-test_infrastructure-py--test_infra_in_process-c571a11121.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-051

配備と証跡生成は展開後の配布版を照合し、専用計測の未達や版・実行・内容の不一致を拒否する。

- 前提　対象のコミットと検査方法を特定できる　配布
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 12、実装位置 181、SQL 0
- [`tests/architecture/test_distribution.py::test_encoder_unit_guard`](items/tests-architecture-test_distribution-py--test_encoder_unit_guard-d0f9b1597a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-052

出典の版・視点が一致し、AIの操作証跡に欠落・混入・差し替えがあれば配布しない。

- 前提　対象のコミットと検査方法を特定できる　配布
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 7、実装位置 1、SQL 0
- [`tests/architecture/test_distribution.py::test_reader_panel_distribution_provenance`](items/tests-architecture-test_distribution-py--test_reader_panel_distribution_provenance-e7342bba7d.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-053

掲載画像がない場合や、対照の未検出、認証値やメールの写り込み、文字認識の失敗で配布前の検査を止める。

- 前提　対象のコミットと検査方法を特定できる　配布
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 19、実装位置 4、SQL 0
- [`tests/architecture/test_distribution.py::test_published_image_privacy[authorization]`](items/tests-architecture-test_distribution-py--test_published_image_privacy-authorization--4ea4677a07.md)
- [`tests/architecture/test_distribution.py::test_published_image_privacy[clean]`](items/tests-architecture-test_distribution-py--test_published_image_privacy-clean--3e88ebfaae.md)
- [`tests/architecture/test_distribution.py::test_published_image_privacy[control]`](items/tests-architecture-test_distribution-py--test_published_image_privacy-control--f3dab64339.md)
- [`tests/architecture/test_distribution.py::test_published_image_privacy[email]`](items/tests-architecture-test_distribution-py--test_published_image_privacy-email--5c1ab4169f.md)
- [`tests/architecture/test_distribution.py::test_published_image_privacy[fixture]`](items/tests-architecture-test_distribution-py--test_published_image_privacy-fixture--cdb39c3835.md)
- [`tests/architecture/test_distribution.py::test_published_image_privacy[jwt]`](items/tests-architecture-test_distribution-py--test_published_image_privacy-jwt--0eceb02c76.md)
- [`tests/architecture/test_distribution.py::test_published_image_privacy[legacy-python]`](items/tests-architecture-test_distribution-py--test_published_image_privacy-legacy-python--35ede81b92.md)
- [`tests/architecture/test_distribution.py::test_published_image_privacy[no-directory]`](items/tests-architecture-test_distribution-py--test_published_image_privacy-no-directory--ffb1d50a58.md)
- [`tests/architecture/test_distribution.py::test_published_image_privacy[no-images]`](items/tests-architecture-test_distribution-py--test_published_image_privacy-no-images--de3c7cb6f2.md)
- [`tests/architecture/test_distribution.py::test_published_image_privacy[ocr-error]`](items/tests-architecture-test_distribution-py--test_published_image_privacy-ocr-error--b0dc00069c.md)
- [`tests/architecture/test_distribution.py::test_published_image_privacy[ocr-timeout]`](items/tests-architecture-test_distribution-py--test_published_image_privacy-ocr-timeout--e2b91e4acb.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-054

ブラウザー試験は分割しても全工程を一度ずつ行い、画像の親工程を待ち、欠落・重複・別の実行を拒否する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 17、実装位置 7、SQL 0
- [`tests/architecture/test_quality_gates.py::test_browser_run_inventory`](items/tests-architecture-test_quality_gates-py--test_browser_run_inventory-6ea0fefedb.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-055

画面の計測は同じ版・全工程の実行明細だけを受け入れ、空や別版を拒否する。

- 前提　対象のコミットと検査方法を特定できる　画面Pythonの計測証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 3、実装位置 4、SQL 0
- [`tests/architecture/test_browser_python_trace.py::test_browser_python_trace_rejects_stale_or_incomplete_measurements`](items/tests-architecture-test_browser_python_trace-py--test_browser_python_trace_rejects_stale_or_incomple-693e8cc62e.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-056

4工程の計測を独立に記録し、生成物や空の計測を合格に混ぜない。

- 前提　対象のコミットと検査方法を特定できる　画面Pythonの計測証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 10、実装位置 9、SQL 0
- [`tests/architecture/test_browser_python_trace.py::test_browser_python_trace_keeps_source_and_runtime_separate`](items/tests-architecture-test_browser_python_trace-py--test_browser_python_trace_keeps_source_and_runtime_-1959bd20b2.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-057

Lambda配布生成は単体と固定ロックからの実ビルドを別々に判定し、未達・欠測・別の版を拒否する。

- 前提　対象のコミットと検査方法を特定できる　配布
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 12、実装位置 8、SQL 0
- [`tests/architecture/test_distribution.py::test_lambda_build_coverage_keeps_runtime_and_unit_separate`](items/tests-architecture-test_distribution-py--test_lambda_build_coverage_keeps_runtime_and_unit_separate-cbd23dc541.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-058

実pytestで未到達の直接検査を拒み、補助関数の同じ行や期待例外を混同しない。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 9、実装位置 5、SQL 0
- [`tests/architecture/test_quality_gates.py::test_assertion_execution[numbers0-missing0]`](items/tests-architecture-test_quality_gates-py--test_assertion_execution-numbers0-missing0--0c378f2686.md)
- [`tests/architecture/test_quality_gates.py::test_assertion_execution[numbers1-missing1]`](items/tests-architecture-test_quality_gates-py--test_assertion_execution-numbers1-missing1--b2bc42c6c7.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-059

二度実行した行や分岐を一度だけ数え、未計測ファイルと別局面の分母を保つ。

- 前提　対象のコミットと検査方法を特定できる　画面の行・分岐の集約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 6、実装位置 8、SQL 0
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_across_reload`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_across_reload-3ccee0bda7.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-060

件数が同じでも異なる位置は混ぜず、片方の局面や実行明細が欠けたら止める。

- 前提　対象のコミットと検査方法を特定できる　画面の行・分岐の集約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 1、実装位置 8、SQL 0
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records[\u30d5\u30a1\u30a4\u30eb\u6b20\u843d-\u7db2\u7f85\u7387\u30d5\u30a1\u30a4\u30eb\u6b20\u843d]`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-a40c09fc5b.md)
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records[\u5206\u5c90\u6570\u306e\u6c34\u5897\u3057-\u4ef6\u6570\u304c\u4e0d\u4e00\u81f4]`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-1ed7e76788.md)
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records[\u5408\u8a08\u304c\u7570\u306a\u308b-\u5408\u8a08\u3068\u660e\u7d30]`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-a6fce600ff.md)
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records[\u540c\u3058\u4ef6\u6570\u306e\u5225\u5206\u5c90-\u8a08\u6e2c\u3059\u308b\u4f4d\u7f6e\u3084\u9664\u5916]`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-6781138183.md)
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records[\u540c\u3058\u5c0e\u7dda-\u8a08\u6e2c\u304c\u91cd\u8907]`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-6bf7a04e5a.md)
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records[\u5b9f\u884c\u4f4d\u7f6e\u306e\u4e8c\u91cd-\u6b20\u843d\u307e\u305f\u306f\u91cd\u8907]`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-c7eeb8ecd5.md)
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records[\u5b9f\u884c\u74b0\u5883-\u8a08\u6e2c\u74b0\u5883]`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-5ee85057aa.md)
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records[\u5c0e\u7dda\u540d\u306a\u3057-\u8a08\u6e2c\u5c0e\u7dda]`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-b759c46865.md)
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records[\u5f79\u5272\u5225\u306e\u5c40\u9762\u6b20\u843d-\u5f79\u5272\u5225]`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-36d5b814e0.md)
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records[\u5fa9\u5143\u306a\u3057-\u4fdd\u5b58\u30fb\u5fa9\u5143]`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-f6eec1051e.md)
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records[\u672a\u8a08\u6e2c\u884c\u3092\u5408\u683c\u306b\u3059\u308b-\u672a\u8a08\u6e2c\u30d5\u30a1\u30a4\u30eb\u306b\u5b9f\u884c\u4f4d\u7f6e]`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-42cfc21bdc.md)
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records[\u7248-\u7570\u306a\u308b\u7248]`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-9c2f68d06e.md)
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records[\u8a08\u6e2c\u5bfe\u8c61\u306e\u91cd\u8907-\u5b9f\u884c\u3055\u308c\u305f\u30d5\u30a1\u30a4\u30eb]`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-ec55831009.md)
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records[\u914d\u5e03\u306e\u5909\u66f4-\u914d\u5e03\u30d5\u30a1\u30a4\u30eb\u304c\u4e0d\u6b63]`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-1b48212620.md)
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records[\u914d\u5e03\u5916\u306e\u30d1\u30b9-\u8a08\u6e2c\u5bfe\u8c61\u306e\u30d1\u30b9]`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_rejects_inconsisten-2e4585a0bd.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-061

実行結果がないか、全ファイルの分岐分母が空の場合は、比率を出さない。

- 前提　対象のコミットと検査方法を特定できる　画面の行・分岐の集約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 2、実装位置 8、SQL 0
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_refuses_empty_measurements`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_union_refuses_empty_measu-345927411d.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-062

集計結果に実行した局面を記録し、すでにある結果を上書きしない。

- 前提　対象のコミットと検査方法を特定できる　画面の行・分岐の集約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 3、実装位置 3、SQL 0
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_report_cli_keeps_existing_result`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_report_cli_keeps_existing-16bc3024ef.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-063

どの局面も同じファイルを欠かした場合や、同名の異なるソースを使った場合を拒む。

- 前提　対象のコミットと検査方法を特定できる　画面の行・分岐の集約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 1、実装位置 9、SQL 0
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_report_checks_committed_inventory[options0-\u78ba\u5b9a\u30b3\u30df\u30c3\u30c8\u306e\u914d\u5e03Python]`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_report_checks_committed_i-650b5b4ccb.md)
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_report_checks_committed_inventory[options1-\u5bfe\u8c61\u306e\u30cf\u30c3\u30b7\u30e5]`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_report_checks_committed_i-b741b41334.md)
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_report_checks_committed_inventory[options2-\u53d6\u5f97\u3067\u304d\u307e\u305b\u3093]`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_report_checks_committed_i-0fae052687.md)
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_report_checks_committed_inventory[options3-\u4f59\u5206]`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_report_checks_committed_i-aff0b76779.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-064

規程の提案・承認・判定・再現がそろうときだけ、実行位置の和集合を集計する。

- 前提　対象のコミットと検査方法を特定できる　画面の行・分岐の集約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 4、実装位置 8、SQL 0
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_rule_review_counts_distinct_stages`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_rule_review_counts_distin-97d6d44107.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-065

閉じた証跡に既存と追加導線の実行局面をそろえ、配布元と異なる記録や加算した集計を拒む。

- 前提　対象のコミットと検査方法を特定できる　画面の行・分岐の集約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 18、実装位置 13、SQL 0
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_archive_binds_workflows_to_distribution`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_archive_binds_workflows_t-f0fc400076.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-066

計測に必要な資材だけを固定URL・ハッシュで取得し、内容やパスが異なる資材を拒む。

- 前提　対象のコミットと検査方法を特定できる　画面の行・分岐の集約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 10、実装位置 1、SQL 0
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_wheels_are_pinned`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_wheels_are_pinned-7e469b703b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-067

通常版・計測版の利用集計は別々のDBとポートで走り、終了時に両方停止する。

- 前提　対象のコミットと検査方法を特定できる　画面の行・分岐の集約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 3、実装位置 1、SQL 0
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_usage_has_independent_fixtures`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_usage_has_independent_fix-34ad2951d5.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-068

境界検査の拒否内容は掲載せず、実行した式と経路が違う応答を拒否する。

- 前提　対象のコミットと検査方法を特定できる　契約証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 8、実装位置 10、SQL 0
- [`tests/architecture/test_http_evidence.py::test_boundary_receipt_requires_same_response[test_invalid_body-422]`](items/tests-architecture-test_http_evidence-py--test_boundary_receipt_requires_same_response-test_invalid_-55ad385bd3.md)
- [`tests/architecture/test_http_evidence.py::test_boundary_receipt_requires_same_response[test_login_required-401]`](items/tests-architecture-test_http_evidence-py--test_boundary_receipt_requires_same_response-test_login_re-4886558396.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-069

デモの9場面を3つの幅で比べ、切り抜きや誤った版・差し替え画像を証跡に載せない。

- 前提　対象のコミットと検査方法を特定できる　配布
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 9、実装位置 4、SQL 0
- [`tests/architecture/test_distribution.py::test_demo_distribution_requires_viewport_and_image`](items/tests-architecture-test_distribution-py--test_demo_distribution_requires_viewport_and_image-c0e6f03e04.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-070

同じ409を観測しただけでは合格にせず、同じ見た目の別経路と実行していない検査式を拒む。

- 前提　対象のコミットと検査方法を特定できる　契約証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 7、実装位置 21、SQL 0
- [`tests/architecture/test_http_evidence.py::test_conflict_receipts_require_each_operation`](items/tests-architecture-test_http_evidence-py--test_conflict_receipts_require_each_operation-ca7b2e7ec3.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-071

同名の画面モジュールも配布・実行観測・網羅率で別々の相対パスを使う。

- 前提　対象のコミットと検査方法を特定できる　画面Pythonの計測証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 11、実装位置 6、SQL 0
- [`tests/architecture/test_browser_python_trace.py::test_browser_python_sources_keep_distinct_relative_paths`](items/tests-architecture-test_browser_python_trace-py--test_browser_python_sources_keep_distinct_relative_-0c7ee59a59.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-072

移管先と回答本文を必要な操作だけで受け付け、組合せの契約と実際の応答を一致させる。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`POST /api/activity/{trace}/inquiries`、`POST /api/answers`、`POST /api/groups`、`POST /api/inquiry-threads/{key}`、`POST /api/organization-changes`、`POST /api/organization-changes/preview`
- 論理種別　`doc`、`field`、`governance`、`group`、`inquiry`、`inquiry-audit`、`inquiry-notice`、`org-audit`、`policy`、`rule`
- 実測　検査式 20、実装位置 72、SQL 23
- [`tests/test_http_contracts.py::test_openapi_conditional_inputs`](items/tests-test_http_contracts-py--test_openapi_conditional_inputs-45bedf95aa.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-073

本番の確認に使うChromiumをAWS認証前に起動し、準備失敗時は配備を始めない。

- 前提　対象のコミットと検査方法を特定できる　CIと要求対応
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 10、実装位置 0、SQL 0
- [`tests/architecture/test_verification.py::test_deploy_browser_preflight`](items/tests-architecture-test_verification-py--test_deploy_browser_preflight-8b95e62510.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### QA-074

配布・公開証跡の照合だけを測り、同じ下限で行・分岐の未達と測定漏れを拒否する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 10、実装位置 4、SQL 0
- [`tests/architecture/test_quality_gates.py::test_provenance_coverage_gate`](items/tests-architecture-test_quality_gates-py--test_provenance_coverage_gate-f3e9f1fbfb.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-075

独立計測の保存前に元データ・変更版・試行を再照合し、違う結果を証跡に入れない。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 37、実装位置 13、SQL 0
- [`tests/architecture/test_quality_gates.py::test_provenance_coverage_archive_rechecks_receipt`](items/tests-architecture-test_quality_gates-py--test_provenance_coverage_archive_rechecks_receipt-b0684928f5.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-076

同じパッケージが合格しても、規程判定・文書取込み・網羅率検査器の単体計測が下限未満・未取得なら拒否する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 13、実装位置 8、SQL 0
- [`tests/architecture/test_quality_gates.py::test_independent_unit_coverage_cannot_be_offset[backend-packages/backend/src/reviews.py-branch-84]`](items/tests-architecture-test_quality_gates-py--test_independent_unit_coverage_cannot_be_offset-backend-pa-4aec46e8b2.md)
- [`tests/architecture/test_quality_gates.py::test_independent_unit_coverage_cannot_be_offset[backend-packages/backend/src/reviews.py-line-89]`](items/tests-architecture-test_quality_gates-py--test_independent_unit_coverage_cannot_be_offset-backend-pa-937767fe7f.md)
- [`tests/architecture/test_quality_gates.py::test_independent_unit_coverage_cannot_be_offset[frontend-packages/frontend/src/web_app/actions/markdown_import.py-branch-84]`](items/tests-architecture-test_quality_gates-py--test_independent_unit_coverage_cannot_be_offset-frontend-p-4b76ce644a.md)
- [`tests/architecture/test_quality_gates.py::test_independent_unit_coverage_cannot_be_offset[frontend-packages/frontend/src/web_app/actions/markdown_import.py-line-89]`](items/tests-architecture-test_quality_gates-py--test_independent_unit_coverage_cannot_be_offset-frontend-p-de1ea2d823.md)
- [`tests/architecture/test_quality_gates.py::test_independent_unit_coverage_cannot_be_offset[tools-packages/tools/testing/coverage_gate.py-branch-84]`](items/tests-architecture-test_quality_gates-py--test_independent_unit_coverage_cannot_be_offset-tools-pack-b743feba2b.md)
- [`tests/architecture/test_quality_gates.py::test_independent_unit_coverage_cannot_be_offset[tools-packages/tools/testing/coverage_gate.py-line-89]`](items/tests-architecture-test_quality_gates-py--test_independent_unit_coverage_cannot_be_offset-tools-pack-7dade3738c.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-077

実CLIの各局面の文脈・実行位置・同版を独立照合し、別領域での相殺や子プロセスの欠測を拒否する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 20、実装位置 12、SQL 0
- [`tests/architecture/test_quality_gates.py::test_tools_cli_coverage_receipt`](items/tests-architecture-test_quality_gates-py--test_tools_cli_coverage_receipt-2bfc5ef8a7.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-078

実配布・再生成・不正資材拒否の各局面を同版の生成物と照合し、CLIの欠測や異なる分母を拒否する。

- 前提　対象のコミットと検査方法を特定できる　配布
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 12、実装位置 9、SQL 0
- [`tests/architecture/test_distribution.py::test_frontend_build_coverage_guard`](items/tests-architecture-test_distribution-py--test_frontend_build_coverage_guard-77d319f68d.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-091

OpenAPIに制約を持つURL入力の正常・最小最大・不正境界を照合し、拒否時のJSONと全保存行の不変を確認する。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/activity`、`GET /api/activity/{trace}`、`GET /api/audit-records`、`GET /api/catalog`、`GET /api/documents`、`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`GET /api/documents/{key}/audit`、`GET /api/documents/{key}/metrics`、`GET /api/documents/{key}/versions/{revision}`、`GET /api/groups/{key}/members`、`GET /api/me`、`GET /api/notices`、`GET /api/profile`、`GET /api/shelf`、`GET /api/usage`、`POST /api/activity/{trace}/inquiries`、`POST /api/audit-export`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/metadata/{key}`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`profile`、`rev`
- 実測　検査式 8、実装位置 114、SQL 29
- [`tests/test_http_contracts.py::test_openapi_parameters`](items/tests-test_http_contracts-py--test_openapi_parameters-17fb934db6.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-092

OpenAPIのURL制約変更、拒否・競合・依存先障害の応答掲載漏れ・検査未実行を独立に検出する。

- 前提　対象のコミットと検査方法を特定できる　契約証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 29、実装位置 24、SQL 0
- [`tests/architecture/test_http_evidence.py::test_negative_http_receipts_are_independent`](items/tests-architecture-test_http_evidence-py--test_negative_http_receipts_are_independent-1e80a85834.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-093

下書きのUTF-8サイズ・添付合計・名前重複と規程観点の個数・重複を実HTTPとOpenAPIで照合する。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/personal-draft`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`POST /api/rules`、`PUT /api/documents/{key}/personal-draft`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`personal-draft-file`、`policy`、`rev`、`rule`
- 実測　検査式 9、実装位置 102、SQL 22
- [`tests/test_http_contracts.py::test_openapi_body_business_constraints`](items/tests-test_http_contracts-py--test_openapi_body_business_constraints-a4f9834da1.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-094

内部障害が実HTTPの500になり、部分更新を残さず、再実行で初めて確定する。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`PUT /api/metadata/{key}`
- 論理種別　`field`、`governance`
- 実測　検査式 6、実装位置 30、SQL 3
- [`tests/test_http_contracts.py::test_openapi_internal_failure`](items/tests-test_http_contracts-py--test_openapi_internal_failure-1d69627f14.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-095

実在する非公開文書と不存在文書は同じ404を返し、権限外の操作は403で、添付・識別子・変更を残さない。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/documents/{key}/settings`、`PUT /api/metadata/{key}`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 変異　`[private-document-existence] 非公開文書と不存在の区別を公開しない`
- 実測　検査式 3、実装位置 82、SQL 16
- [`tests/test_http_contracts.py::test_openapi_private_errors`](items/tests-test_http_contracts-py--test_openapi_private_errors-0c29b55068.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。

### QA-096

同じ全導線を1・2並列で一度ずつ実行し、時間・独立ポート・依存の記録の欠落や改変を拒む。

- 前提　対象のコミットと検査方法を特定できる　画面の行・分岐の集約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 10、実装位置 5、SQL 0
- [`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_parallel_receipts`](items/tests-architecture-test_frontend_coverage_report-py--test_browser_coverage_parallel_receipts-bf3d88ba37.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-097

成功・限定再試行・OS依存・恒久障害・終了コード不一致・時間切れを診断に保存し、失敗を成功と扱わない。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 29、実装位置 6、SQL 0
- [`tests/architecture/test_quality_gates.py::test_browser_download_diagnostics`](items/tests-architecture-test_quality_gates-py--test_browser_download_diagnostics-efb90373f4.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-098

キャッシュは固定資材の取得だけを省き、再取得・改変拒否・同じ配布・全検査を保つ。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 19、実装位置 1、SQL 0
- [`tests/architecture/test_quality_gates.py::test_browser_fixed_asset_cache`](items/tests-architecture-test_quality_gates-py--test_browser_fixed_asset_cache-40935da046.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-099

相対・別名・短縮importを解決し、実際の登録以外を入口として扱わない。

- 前提　対象のコミットと検査方法を特定できる　コード・配布資材の参照と差分証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 9、実装位置 16、SQL 0
- [`tests/architecture/test_reachability.py::test_packaged_aliases_and_registrations`](items/tests-architecture-test_reachability-py--test_packaged_aliases_and_registrations-925ddf91f4.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-100

CI・Gitフック・HTML/CSS・Nodeの参照を追い、入口を外した資材と未利用画像を検出する。

- 前提　対象のコミットと検査方法を特定できる　コード・配布資材の参照と差分証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 4、実装位置 13、SQL 0
- [`tests/architecture/test_reachability.py::test_asset_entry_references`](items/tests-architecture-test_reachability-py--test_asset_entry_references-bea880f2e1.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-101

同一SHAの比較結果と失敗根拠を保存し、未比較の棚卸しを差分合格と混同しない。

- 前提　対象のコミットと検査方法を特定できる　コード・配布資材の参照と差分証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 11、実装位置 32、SQL 0
- [`tests/architecture/test_reachability.py::test_reachability_same_source_report`](items/tests-architecture-test_reachability-py--test_reachability_same_source_report-8f71c2269b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-102

間接実装・fixture・資材・操作登録から当時の受入IDへ逆引きし、根拠のない影響・変更理由を確定扱いしない。

- 前提　対象のコミットと検査方法を特定できる　要件・実装変更履歴
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 20、実装位置 82、SQL 0
- [`tests/architecture/test_history_impact.py::test_implementation_requirement_reverse_history`](items/tests-architecture-test_history_impact-py--test_implementation_requirement_reverse_history-5b643e7123.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-103

機能追加・変更を要件・検査先に結び付け、影響なしの根拠欠落や受入IDの付け漏れを拒否する。

- 前提　対象のコミットと検査方法を特定できる　要件・実装変更履歴
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 17、実装位置 53、SQL 0
- [`tests/architecture/test_history_impact.py::test_pr_impact_declaration`](items/tests-architecture-test_history_impact-py--test_pr_impact_declaration-97aa8d96c2.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-104

追加導線では実測と通常版を別DBで動かし、並列承認の明示機能有効化をその導線だけに限定する。

- 前提　対象のコミットと検査方法を特定できる　画面の行・分岐の集約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 3、実装位置 1、SQL 0
- [`tests/architecture/test_frontend_coverage_report.py::test_extended_browser_fixtures_are_isolated`](items/tests-architecture-test_frontend_coverage_report-py--test_extended_browser_fixtures_are_isolated-421a5b2fb2.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-110

OpenAPIの経路を画面起点または明示された非画面用途に分類し、実通信未観測を区別する。

- 前提　対象のコミットと検査方法を特定できる　画面経路・実通信・確定行の証跡照合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 31、実装位置 47、SQL 0
- [`tests/architecture/test_screen_routes99.py::test_screen_route_inventory`](items/tests-architecture-test_screen_routes99-py--test_screen_route_inventory-f50bbfa469.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-111

同名添付の公開切替前後・古い画面・再読込・承認取消で、取得版、応答本文、実SQLと確定行を照合する。

- 前提　対象のコミットと検査方法を特定できる　画面経路・実通信・確定行の証跡照合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 6、実装位置 3、SQL 0
- [`tests/architecture/test_screen_routes99.py::test_reader_action_receipt`](items/tests-architecture-test_screen_routes99-py--test_reader_action_receipt-41e03f00ef.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-112

管理・公開・通知の実通信と確定物理行、原本、外部境界を照合し、欠測・余分な更新・取消後の送信を拒否する。

- 前提　対象のコミットと検査方法を特定できる　画面経路・実通信・確定行の証跡照合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 10、実装位置 3、SQL 0
- [`tests/architecture/test_screen_routes99.py::test_admin_action_receipt`](items/tests-architecture-test_screen_routes99-py--test_admin_action_receipt-3a469dd535.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-113

CDK appの実在する兄弟モジュールを両起動経路からたどり、任意のスクリプト名や不一致の別名を入口にしない。

- 前提　対象のコミットと検査方法を特定できる　依存境界
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 8、実装位置 15、SQL 0
- [`tests/architecture/test_dependencies.py::test_cdk_script_import_resolution`](items/tests-architecture-test_dependencies-py--test_cdk_script_import_resolution-e853620b3b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-114

全業務HTTP入口を合成SQLiteで実行し、許可対象の物理行・確定版・拒否時の副作用と未実測の箇所を照合する。

- 前提　対象のコミットと検査方法を特定できる　単体・DB結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/access-requests`、`GET /api/activity`、`GET /api/activity/{trace}`、`GET /api/approval-policy`、`GET /api/audit-records`、`GET /api/catalog`、`GET /api/documents`、`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`GET /api/documents/{key}/audit`、`GET /api/documents/{key}/metrics`、`GET /api/documents/{key}/personal-draft`、`GET /api/documents/{key}/versions`、`GET /api/documents/{key}/versions/{revision}`、`GET /api/groups`、`GET /api/groups/{key}/members`、`GET /api/inquiries`、`GET /api/inquiry-threads`、`GET /api/me`、`GET /api/messages`、`GET /api/metadata`、`GET /api/notices`、`GET /api/profile`、`GET /api/reviews/{key}`、`GET /api/rules`、`GET /api/shelf`、`GET /api/usage`、`POST /api/access-requests/{key}/revocation`、`POST /api/access-requests/{key}/votes`、`POST /api/access-requests/{key}/withdrawal`、`POST /api/activity/{trace}/inquiries`、`POST /api/answers`、`POST /api/audit-export`、`POST /api/bulletins`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/approval-preview`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/publication`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/documents/{key}/withdrawal`、`POST /api/groups`、`POST /api/inquiry-threads/{key}`、`POST /api/invitations`、`POST /api/organization-changes`、`POST /api/organization-changes/preview`、`POST /api/rules`、`POST /api/rules/{key}/approve`、`POST /api/rules/{key}/reviews`、`POST /api/search`、`PUT /api/approval-policy`、`PUT /api/documents/{key}/personal-draft`、`PUT /api/documents/{key}/settings`、`PUT /api/groups/{key}`、`PUT /api/messages/{key}/read`、`PUT /api/metadata/{key}`、`PUT /api/profile`、`PUT /api/shelf/{key}`
- 論理種別　`access`、`access-history`、`audit`、`audit-export`、`audit-trace`、`bulletin`、`decision`、`doc`、`favorite`、`field`、`governance`、`group`、`hidden-view`、`index`、`inquiry`、`inquiry-audit`、`inquiry-notice`、`notice`、`office-draft`、`office-operation`、`office-presence`、`org-audit`、`outbox`、`personal-draft`、`personal-draft-file`、`policy`、`profile`、`read-receipt`、`rev`、`review`、`rule`
- 変異　`[crud-target] 対象の文書だけを更新する`
- 実測　検査式 3、実装位置 610、SQL 81
- [`tests/test_storage.py::test_storage_route_journey`](items/tests-test_storage-py--test_storage_route_journey-865bc1b68b.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。

### QA-115

既知種別の未登録更新・別行の確定・拒否後の書込み・証跡欠落を許さない。

- 前提　対象のコミットと検査方法を特定できる　単体・DB結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 18、実装位置 20、SQL 0
- [`tests/test_storage.py::test_storage_route_guard`](items/tests-test_storage-py--test_storage_route_guard-f6e43404fb.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-116

閲覧資格と版を照合し、共有先・分類・添付・表操作の正常値と境界で誤った情報を保持しない。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 84、実装位置 88、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_expanded_pure_unit_boundaries`](items/tests-architecture-test_expanded_unit88-py--test_expanded_pure_unit_boundaries-93abd2da69.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-117

並列承認の設定から実行順を解決し、偽の承認履歴と不正PNGを拒否し、権限エラーの状態を区別する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 39、実装位置 21、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_expanded_backend_unit_boundaries`](items/tests-architecture-test_expanded_unit88-py--test_expanded_backend_unit_boundaries-a616cedf53.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-118

利用停止確定後の全公開操作を実HTTPで拒否し、本人・管理者を問わず保存行が変化しないことを確認する。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/access-requests`、`GET /api/activity`、`GET /api/activity/{trace}`、`GET /api/approval-policy`、`GET /api/audit-records`、`GET /api/catalog`、`GET /api/documents`、`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`GET /api/documents/{key}/audit`、`GET /api/documents/{key}/metrics`、`GET /api/documents/{key}/personal-draft`、`GET /api/documents/{key}/versions`、`GET /api/documents/{key}/versions/{revision}`、`GET /api/groups`、`GET /api/groups/{key}/members`、`GET /api/inquiries`、`GET /api/inquiry-threads`、`GET /api/me`、`GET /api/messages`、`GET /api/metadata`、`GET /api/notices`、`GET /api/profile`、`GET /api/reviews/{key}`、`GET /api/rules`、`GET /api/shelf`、`GET /api/usage`、`POST /api/access-requests/{key}/revocation`、`POST /api/access-requests/{key}/votes`、`POST /api/access-requests/{key}/withdrawal`、`POST /api/activity/{trace}/inquiries`、`POST /api/answers`、`POST /api/audit-export`、`POST /api/bulletins`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/approval-preview`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/publication`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/documents/{key}/withdrawal`、`POST /api/groups`、`POST /api/inquiry-threads/{key}`、`POST /api/invitations`、`POST /api/organization-changes`、`POST /api/organization-changes/preview`、`POST /api/rules`、`POST /api/rules/{key}/approve`、`POST /api/rules/{key}/reviews`、`POST /api/search`、`PUT /api/approval-policy`、`PUT /api/documents/{key}/personal-draft`、`PUT /api/documents/{key}/settings`、`PUT /api/groups/{key}`、`PUT /api/messages/{key}/read`、`PUT /api/metadata/{key}`、`PUT /api/profile`、`PUT /api/shelf/{key}`
- 論理種別　`access`、`doc`、`governance`、`group`、`inquiry`、`org-audit`、`policy`、`profile`
- 実測　検査式 6、実装位置 53、SQL 14
- [`tests/test_http_contracts.py::test_openapi_all_stopped`](items/tests-test_http_contracts-py--test_openapi_all_stopped-c9a03ec795.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-119

全公開操作が共通DB開始障害時に内部情報を隠した500応答を返し、永続状態を変更しない。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/access-requests`、`GET /api/activity`、`GET /api/activity/{trace}`、`GET /api/approval-policy`、`GET /api/audit-records`、`GET /api/catalog`、`GET /api/documents`、`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`GET /api/documents/{key}/audit`、`GET /api/documents/{key}/metrics`、`GET /api/documents/{key}/personal-draft`、`GET /api/documents/{key}/versions`、`GET /api/documents/{key}/versions/{revision}`、`GET /api/groups`、`GET /api/groups/{key}/members`、`GET /api/inquiries`、`GET /api/inquiry-threads`、`GET /api/me`、`GET /api/messages`、`GET /api/metadata`、`GET /api/notices`、`GET /api/profile`、`GET /api/reviews/{key}`、`GET /api/rules`、`GET /api/shelf`、`GET /api/usage`、`POST /api/access-requests/{key}/revocation`、`POST /api/access-requests/{key}/votes`、`POST /api/access-requests/{key}/withdrawal`、`POST /api/activity/{trace}/inquiries`、`POST /api/answers`、`POST /api/audit-export`、`POST /api/bulletins`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/approval-preview`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/publication`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/documents/{key}/withdrawal`、`POST /api/groups`、`POST /api/inquiry-threads/{key}`、`POST /api/invitations`、`POST /api/organization-changes`、`POST /api/organization-changes/preview`、`POST /api/rules`、`POST /api/rules/{key}/approve`、`POST /api/rules/{key}/reviews`、`POST /api/search`、`PUT /api/approval-policy`、`PUT /api/documents/{key}/personal-draft`、`PUT /api/documents/{key}/settings`、`PUT /api/groups/{key}`、`PUT /api/messages/{key}/read`、`PUT /api/metadata/{key}`、`PUT /api/profile`、`PUT /api/shelf/{key}`
- 実測　検査式 3、実装位置 30、SQL 0
- [`tests/test_http_contracts.py::test_openapi_all_failure`](items/tests-test_http_contracts-py--test_openapi_all_failure-9556700d7f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-120

固定した全本文入力モデルの必須・長さ・型・列挙・入れ子の不正境界を各HTTP操作で拒否し、保存行を変更しない。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`POST /api/access-requests/{key}/revocation`、`POST /api/access-requests/{key}/votes`、`POST /api/access-requests/{key}/withdrawal`、`POST /api/answers`、`POST /api/bulletins`、`POST /api/documents`、`POST /api/documents/{key}/approval-preview`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/publication`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/documents/{key}/withdrawal`、`POST /api/groups`、`POST /api/inquiry-threads/{key}`、`POST /api/invitations`、`POST /api/organization-changes`、`POST /api/organization-changes/preview`、`POST /api/rules`、`POST /api/rules/{key}/reviews`、`POST /api/search`、`PUT /api/approval-policy`、`PUT /api/documents/{key}/personal-draft`、`PUT /api/documents/{key}/settings`、`PUT /api/groups/{key}`、`PUT /api/metadata/{key}`、`PUT /api/profile`、`PUT /api/shelf/{key}`
- 論理種別　`governance`
- 実測　検査式 2、実装位置 31、SQL 1
- [`tests/test_http_contracts.py::test_openapi_all_body_fields`](items/tests-test_http_contracts-py--test_openapi_all_body_fields-ef5a640954.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-121

正常な最大値・旧入力互換性と連絡先取得の明示条件・依存先障害を実HTTPの応答・ヘッダー・副作用で照合する。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/catalog`、`GET /api/documents`、`GET /api/documents/{key}`、`GET /api/me`、`GET /api/notices`、`GET /api/profile`、`GET /api/shelf`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`POST /api/search`、`PUT /api/profile`
- 論理種別　`audit`、`audit-trace`、`doc`、`favorite`、`field`、`governance`、`group`、`hidden-view`、`index`、`notice`、`outbox`、`policy`、`profile`、`rev`
- 実測　検査式 17、実装位置 144、SQL 42
- [`tests/test_http_contracts.py::test_openapi_positive_and_contact`](items/tests-test_http_contracts-py--test_openapi_positive_and_contact-12dbd2e598.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-122

不存在の対象・参照先の404と古い世代の承認試行409を全保存行の不変・訂正後の正常な応答まで照合する。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}/audit`、`GET /api/documents/{key}/metrics`、`GET /api/documents/{key}/personal-draft`、`GET /api/documents/{key}/versions`、`GET /api/reviews/{key}`、`POST /api/access-requests/{key}/revocation`、`POST /api/access-requests/{key}/withdrawal`、`POST /api/bulletins`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/approval-preview`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/publication`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/documents/{key}/withdrawal`、`POST /api/groups`、`POST /api/organization-changes`、`POST /api/organization-changes/preview`、`POST /api/rules`、`POST /api/rules/{key}/approve`、`POST /api/rules/{key}/reviews`、`PUT /api/documents/{key}/personal-draft`、`PUT /api/documents/{key}/settings`、`PUT /api/groups/{key}`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`org-audit`、`outbox`、`policy`、`rev`、`review`、`rule`
- 実測　検査式 6、実装位置 128、SQL 21
- [`tests/test_http_contracts.py::test_openapi_missing_target_and_preview`](items/tests-test_http_contracts-py--test_openapi_missing_target_and_preview-4c50fece8c.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-123

検査元と実行された直接検査を照合し、不正な元・重複・未実行を拒否して、URL入力の制約欠落を検出する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 29、実装位置 11、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_expanded_validator_unit_boundaries`](items/tests-architecture-test_expanded_unit88-py--test_expanded_validator_unit_boundaries-f45108d82e.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-124

閲覧申請の実通信と認可担当、確定世代、再申請履歴、理由、監査索引を照合して欠測・誤更新・古い承認を拒否する。

- 前提　対象のコミットと検査方法を特定できる　画面経路・実通信・確定行の証跡照合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 6、実装位置 4、SQL 0
- [`tests/architecture/test_screen_routes99.py::test_access_action_receipt`](items/tests-architecture-test_screen_routes99-py--test_access_action_receipt-1928b4bacc.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-125

検索・本文・質問引用・個人棚の全通信と版・確定行を照合し、古い引用の取得や別対象の更新を拒否する。

- 前提　対象のコミットと検査方法を特定できる　画面経路・実通信・確定行の証跡照合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 11、実装位置 7、SQL 0
- [`tests/architecture/test_screen_routes99.py::test_reader_journey_receipt`](items/tests-architecture-test_screen_routes99-py--test_reader_journey_receipt-b83107e62b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-126

実行元・再試行・要件変更・再生成・公開証跡を独立期待値で照合し、欠測や改変を拒む。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 34、実装位置 28、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_expanded_provenance_unit_boundaries`](items/tests-architecture-test_expanded_unit88-py--test_expanded_provenance_unit_boundaries-eb73ca92c2.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-127

表計算の型付き値・書式・正規化容量の正負境界を公開と本人下書きの両HTTPで照合する。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/personal-draft`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/documents/{key}/personal-draft`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 14、実装位置 124、SQL 20
- [`tests/test_http_contracts.py::test_native_workbook_http_boundaries`](items/tests-test_http_contracts-py--test_native_workbook_http_boundaries-6c151eb05f.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-128

必須ゲート・画面工程・証跡復旧の実際の入口で、欠落・失敗・別版・意図しない上書きを拒む。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 76、実装位置 131、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_expanded_orchestration_unit_boundaries`](items/tests-architecture-test_expanded_unit88-py--test_expanded_orchestration_unit_boundaries-09b817e01b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-129

個人下書き復元・属性付き申請・差戻し・取下げ・受付・最終承認の実通信と新版・確定行を照合する。

- 前提　対象のコミットと検査方法を特定できる　画面経路・実通信・確定行の証跡照合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 12、実装位置 6、SQL 0
- [`tests/architecture/test_screen_routes99.py::test_writer_journey_receipt`](items/tests-architecture-test_screen_routes99-py--test_writer_journey_receipt-e71ce11a4e.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-130

公開HTTP全経路の独立入力台帳、拒否の対応先、未実測応答の表示を別々に照合する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 72、実装位置 44、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_expanded_http_contract_unit_boundaries`](items/tests-architecture-test_expanded_unit88-py--test_expanded_http_contract_unit_boundaries-99d4f262f7.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-131

組織・全体設定の名簿範囲、設定世代と業務確定行、削除確認を実通信と照合し、欠測・誤更新を拒否する。

- 前提　対象のコミットと検査方法を特定できる　画面経路・実通信・確定行の証跡照合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 13、実装位置 5、SQL 0
- [`tests/architecture/test_screen_routes99.py::test_settings_action_receipt`](items/tests-architecture-test_screen_routes99-py--test_settings_action_receipt-1a594e1930.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-132

同一の配布版で表計算有効の全局面と無効版を別に記録し、欠落・別実行・水増しを拒む。

- 前提　対象のコミットと検査方法を特定できる　画面の行・分岐の集約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 147、実装位置 108、SQL 0
- [`tests/architecture/test_frontend_coverage_report.py::test_native_coverage_requires_distinct_on_measurements`](items/tests-architecture-test_frontend_coverage_report-py--test_native_coverage_requires_distinct_on_measu-961faf4a42.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-133

編集の見出し・リスト・表の追加行と未対応原文を損なわず、PCと狭幅のIME取消・再保存をブラウザーで実行する。

- 前提　対象のコミットと検査方法を特定できる　画面と手順
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 12、実装位置 11、SQL 0
- [`tests/architecture/test_portal.py::test_editor_structure_contract`](items/tests-architecture-test_portal-py--test_editor_structure_contract-95bd45d340.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-134

作成確定後の取得失敗で新たな作成要求を出さず、同条件だけで作成済み文書を開く。

- 前提　対象のコミットと検査方法を特定できる　画面と手順
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 14、実装位置 0、SQL 0
- [`tests/architecture/test_portal.py::test_document_create_recovery_contract`](items/tests-architecture-test_portal-py--test_document_create_recovery_contract-812d172c11.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### QA-135

保存形式v1が同じでも、新型を読める実配布資材とG6の共同契約が一致しなければ床登録・活性化・切戻しを拒否する。

- 前提　対象のコミットと検査方法を特定できる　共同互換性床・切戻し検査
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 16、実装位置 18、SQL 0
- [`tests/test_native_spreadsheet_floor.py::test_reader_contract_floor_rejects_legacy`](items/tests-test_native_spreadsheet_floor-py--test_reader_contract_floor_rejects_legacy-17009cf4ff.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-136

有限保存モデルの再申請履歴・決定理由・二人の個人領域を実HTTPと確定したSQLite行で対応させる。

- 前提　対象のコミットと検査方法を特定できる　単体・DB結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}/personal-draft`、`GET /api/messages`、`POST /api/access-requests/{key}/votes`、`POST /api/access-requests/{key}/withdrawal`、`POST /api/bulletins`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/documents/{key}/personal-draft`、`PUT /api/messages/{key}/read`、`PUT /api/shelf/{key}`
- 論理種別　`access`、`access-history`、`audit`、`audit-trace`、`bulletin`、`decision`、`doc`、`favorite`、`field`、`governance`、`group`、`hidden-view`、`inquiry`、`notice`、`outbox`、`personal-draft`、`personal-draft-file`、`policy`、`read-receipt`、`rev`
- 形式対応　`tests/formal/storage_records.qnt`
- 検査対象の命題　`tests/formal/storage_records.qnt safe draftIsolationTest personal-draft`、`tests/formal/storage_records.qnt safe draftIsolationTest personal-draft-file`、`tests/formal/storage_records.qnt safe favoriteIsolationTest favorite`、`tests/formal/storage_records.qnt safe hiddenIsolationTest hidden-view`、`tests/formal/storage_records.qnt safe historyReapplyTest access-history`、`tests/formal/storage_records.qnt safe linkedDecisionTest audit`、`tests/formal/storage_records.qnt safe linkedDecisionTest decision`、`tests/formal/storage_records.qnt safe receiptIsolationTest read-receipt`
- 実測　検査式 40、実装位置 151、SQL 49
- [`tests/test_storage.py::test_storage_record_model_replay`](items/tests-test_storage-py--test_storage_record_model_replay-3d44c0ed32.md)
- 範囲外　この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-137

入力の矩形数、貼付UTF-8容量、編集容量、正規化した保存容量は別の境界。

- 前提　対象のコミットと検査方法を特定できる　表計算のセル選択・行列・寸法
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 14、実装位置 40、SQL 0
- [`tests/test_native_grid.py::test_native_grid_paste_limits`](items/tests-test_native_grid-py--test_native_grid_paste_limits-52c990b185.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-138

権限で先に候補を絞り、文書・通知・検索の旧応答同値と名簿の各ページの実SQL・読取量を保証する。

- 前提　対象のコミットと検査方法を特定できる　単体・DB結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/catalog`、`GET /api/documents`、`GET /api/groups/{key}/members`、`GET /api/notices`、`POST /api/search`
- 論理種別　`doc`、`field`、`group`、`index`、`notice`、`profile`、`rev`
- 実測　検査式 4、実装位置 93、SQL 7
- [`tests/test_storage.py::test_paged_candidates_remaining`](items/tests-test_storage-py--test_paged_candidates_remaining-94c0eaa08c.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-139

設定世代・組織確認票・周知・問い合わせ・規程評価・監査出力の確定記録を実HTTPで照合し拒否時の副作用を防ぐ。

- 前提　対象のコミットと検査方法を特定できる　単体・DB結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/messages`、`GET /api/reviews/{key}`、`POST /api/activity/{trace}/inquiries`、`POST /api/answers`、`POST /api/audit-export`、`POST /api/bulletins`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`POST /api/inquiry-threads/{key}`、`POST /api/organization-changes`、`POST /api/organization-changes/preview`、`POST /api/rules`、`POST /api/rules/{key}/approve`、`POST /api/rules/{key}/reviews`、`PUT /api/approval-policy`、`PUT /api/groups/{key}`、`PUT /api/metadata/{key}`、`PUT /api/profile`
- 論理種別　`access`、`audit`、`audit-export`、`audit-trace`、`bulletin`、`doc`、`field`、`governance`、`group`、`inquiry`、`inquiry-audit`、`inquiry-notice`、`notice`、`org-audit`、`outbox`、`policy`、`profile`、`read-receipt`、`rev`、`review`、`rule`
- 形式対応　`tests/formal/storage_governance.qnt`
- 検査対象の命題　`tests/formal/storage_governance.qnt safe auditExportTest audit-export`、`tests/formal/storage_governance.qnt safe bulletinTest bulletin`、`tests/formal/storage_governance.qnt safe groupOrgTest group`、`tests/formal/storage_governance.qnt safe groupOrgTest org-audit`、`tests/formal/storage_governance.qnt safe inquiryTest inquiry`、`tests/formal/storage_governance.qnt safe inquiryTest inquiry-audit`、`tests/formal/storage_governance.qnt safe inquiryTest inquiry-notice`、`tests/formal/storage_governance.qnt safe profileTest profile`、`tests/formal/storage_governance.qnt safe reviewTest review`、`tests/formal/storage_governance.qnt safe reviewTest rule`、`tests/formal/storage_governance.qnt safe settingsTest field`、`tests/formal/storage_governance.qnt safe settingsTest policy`
- 実測　検査式 58、実装位置 164、SQL 40
- [`tests/test_storage.py::test_storage_governance_model_replay`](items/tests-test_storage-py--test_storage_governance_model_replay-18f2a44988.md)
- 範囲外　この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-140

同じ合成本人の認証クレームでも、ブラウザー証明不足・別トークンの証明は全操作で拒否する。

Gatewayが検証済みとする合成クレームだけをASGI入口に設定し、製品のprincipalを差し替えない。
CognitoによるJWT署名そのものの検証をこの試験で行ったとはみなさない。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/access-requests`、`GET /api/activity`、`GET /api/activity/{trace}`、`GET /api/approval-policy`、`GET /api/audit-records`、`GET /api/catalog`、`GET /api/documents`、`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`GET /api/documents/{key}/audit`、`GET /api/documents/{key}/metrics`、`GET /api/documents/{key}/personal-draft`、`GET /api/documents/{key}/versions`、`GET /api/documents/{key}/versions/{revision}`、`GET /api/groups`、`GET /api/groups/{key}/members`、`GET /api/inquiries`、`GET /api/inquiry-threads`、`GET /api/me`、`GET /api/messages`、`GET /api/metadata`、`GET /api/notices`、`GET /api/profile`、`GET /api/reviews/{key}`、`GET /api/rules`、`GET /api/shelf`、`GET /api/usage`、`POST /api/access-requests/{key}/revocation`、`POST /api/access-requests/{key}/votes`、`POST /api/access-requests/{key}/withdrawal`、`POST /api/activity/{trace}/inquiries`、`POST /api/answers`、`POST /api/audit-export`、`POST /api/bulletins`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/approval-preview`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/publication`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/documents/{key}/withdrawal`、`POST /api/groups`、`POST /api/inquiry-threads/{key}`、`POST /api/invitations`、`POST /api/organization-changes`、`POST /api/organization-changes/preview`、`POST /api/rules`、`POST /api/rules/{key}/approve`、`POST /api/rules/{key}/reviews`、`POST /api/search`、`PUT /api/approval-policy`、`PUT /api/documents/{key}/personal-draft`、`PUT /api/documents/{key}/settings`、`PUT /api/groups/{key}`、`PUT /api/messages/{key}/read`、`PUT /api/metadata/{key}`、`PUT /api/profile`、`PUT /api/shelf/{key}`
- 論理種別　`governance`、`profile`
- 実測　検査式 5、実装位置 45、SQL 5
- [`tests/test_http_contracts.py::test_openapi_browser_proof_boundaries`](items/tests-test_http_contracts-py--test_openapi_browser_proof_boundaries-48d2d155ba.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-141

編集・承認と閲覧状況は現在の権限で絞って件数・順序を維持し、ページの応答だけを返す。

- 前提　対象のコミットと検査方法を特定できる　単体・DB結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/catalog`、`GET /api/documents`、`GET /api/me`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 26、実装位置 107、SQL 30
- [`tests/test_storage.py::test_workspace_metrics_pages`](items/tests-test_storage-py--test_workspace_metrics_pages-077109f4b2.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-142

一覧の旧API利用者・新API利用者の契約を、生成OpenAPIから独立した期待値と照合する。

- 前提　対象のコミットと検査方法を特定できる　契約証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 10、実装位置 22、SQL 0
- [`tests/architecture/test_http_evidence.py::test_catalog_view_compatibility_contract`](items/tests-architecture-test_http_evidence-py--test_catalog_view_compatibility_contract-07c1f26426.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-143

正規のAPI・公開・索引ログだけを配信条件に沿ってまとめ、不正相関の順序・壊れた一行・再送で通知を失わない。

- 前提　対象のコミットと検査方法を特定できる　単体
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 16、実装位置 9、SQL 0
- [`tests/test_operations.py::test_incident_source_and_order`](items/tests-test_operations-py--test_incident_source_and_order-7a5632629a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-144

独立Wasm純処理は全配布分母と実行fixtureを照合し、別環境・欠測・品質未達を拒む。

- 前提　対象のコミットと検査方法を特定できる　画面の行・分岐の集約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 37、実装位置 26、SQL 0
- [`tests/architecture/test_frontend_coverage_report.py::test_native_pyodide_unit_rejects_missing_or_mixed_measurement`](items/tests-architecture-test_frontend_coverage_report-py--test_native_pyodide_unit_rejects_missing_or_mix-78689ce551.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-145

公開時も実モデルの識別子と順位・誤案内・回答保留を別の指標として照合し、不足や改変を拒む。

- 前提　対象のコミットと検査方法を特定できる　配布
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 7、実装位置 6、SQL 0
- [`tests/architecture/test_distribution.py::test_encoder_journey_archive_guard`](items/tests-architecture-test_distribution-py--test_encoder_journey_archive_guard-f1d7c2ea0c.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-146

合成の本文保護・キュー再受信の実測が欠けたり旧版関数を指したりした場合を拒否し、本番G6を代用しない。

- 前提　対象のコミットと検査方法を特定できる　インフラ
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 19、実装位置 13、SQL 0
- [`tests/architecture/test_infrastructure.py::test_synthetic_redelivery_contract`](items/tests-architecture-test_infrastructure-py--test_synthetic_redelivery_contract-0c6a8703ec.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-147

作業版・閲覧状況のページ、作成復帰、整形原文の各業務案内と実追試の同時欠落や誤リンクを拒む。

- 前提　対象のコミットと検査方法を特定できる　画面と手順
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 8、実装位置 6、SQL 0
- [`tests/architecture/test_portal.py::test_recent_product_guide_guard`](items/tests-architecture-test_portal-py--test_recent_product_guide_guard-7bf9b058ed.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-148

公開履歴の旧版読取と監査確定の間で編集資格が失効した場合に、原本を返さず監査を増やさない。

- 前提　対象のコミットと検査方法を特定できる　単体・DB結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 変異　`[archive-refresh] 読み取った版の権限を再確認する`
- 実測　検査式 18、実装位置 102、SQL 26
- [`tests/test_storage.py::test_archived_document_revoked_during_read`](items/tests-test_storage-py--test_archived_document_revoked_during_read-f9620ab77f.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-149

転送の中断・転送後の不一致・復元点自身への上書きを拒否し、同じ復元点から実DBと原本を再復元できる。

- 前提　対象のコミットと検査方法を特定できる　隔離復旧・再試行
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`access`
- 変異　`[recovery-copy-cleanup] 中断した隔離先を残さない`
- 実測　検査式 16、実装位置 12、SQL 3
- [`tests/test_recovery.py::test_recovery_copy_retry`](items/tests-test_recovery-py--test_recovery_copy_retry-d5a2b60610.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-150

artifactのraw入力契約と台帳を独立照合し、正式生成前の欠測・余剰・誤分類を拒否する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 35、実装位置 14、SQL 0
- [`tests/architecture/test_quality_gates.py::test_raw_evidence_inputs_match_verified_producers`](items/tests-architecture-test_quality_gates-py--test_raw_evidence_inputs_match_verified_producers-e858a0c25a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-151

実ZIPの展開量と関数当たりのレイヤー数を分け、用途タグ欠落・重複、境界超過と破損ZIPを拒否する。

- 前提　対象のコミットと検査方法を特定できる　合成資源の上限・配布資材
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 変異　`[capacity-layer-limit] 一関数への六個の付属レイヤーを拒否する`
- 実測　検査式 14、実装位置 17、SQL 0
- [`tests/test_capacity.py::test_capacity_layer_and_tag_guard`](items/tests-test_capacity-py--test_capacity_layer_and_tag_guard-4ea13317a0.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-152

固定公開履歴の役割・失効・公開事実・版所有を独立期待と実HTTP/監査行・不変原本で照合する。

- 前提　対象のコミットと検査方法を特定できる　文書認可のモデル再生
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`governance`、`group`、`notice`、`personal-draft`、`rev`
- 実測　検査式 5、実装位置 53、SQL 18
- [`tests/test_model_authorization.py::test_archive96`](items/tests-test_model_authorization-py--test_archive96-7c6fcf53d3.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-154

同一要求IDにまたがる多数の文書を現在の所属で一括照合し、旧形式・同時刻・遅延確定・失効の全頁と出力を実HTTPで確認する。

- 前提　対象のコミットと検査方法を特定できる　単体・DB結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/activity/{trace}`、`GET /api/audit-records`、`POST /api/audit-export`、`POST /api/groups`、`PUT /api/groups/{key}`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`
- 実測　検査式 44、実装位置 57、SQL 9
- [`tests/test_storage.py::test_audit_multidocument_boundary`](items/tests-test_storage-py--test_audit_multidocument_boundary-8e32eca5e2.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-155

編集者の固定公開履歴と拒否時の確定行・版資材を照合し、派生証跡を再取得時にも確認する。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/versions/{revision}`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 19、実装位置 226、SQL 23
- [`tests/test_http_contracts.py::test_archive_http_boundaries`](items/tests-test_http_contracts-py--test_archive_http_boundaries-508469676a.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-156

旧本文のキー集合を変えず、表の固定版の引用位置・監査・失効時の不変性を確認する。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`POST /api/answers`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`POST /api/search`、`PUT /api/documents/{key}/settings`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`notice`、`outbox`、`policy`、`rev`
- 実測　検査式 13、実装位置 240、SQL 26
- [`tests/test_http_contracts.py::test_native_citation_response_contract`](items/tests-test_http_contracts-py--test_native_citation_response_contract-3bc6f40782.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-157

引用原文を見出し・箇条書き・表・コード・添付の表示位置へ一意に対応させ、曖昧な引用は節だけを示す。

- 前提　対象のコミットと検査方法を特定できる　画面と手順
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 23、実装位置 19、SQL 0
- [`tests/architecture/test_portal.py::test_structured_quote_projection`](items/tests-architecture-test_portal-py--test_structured_quote_projection-e4e47fac56.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-158

公開・個人下書きの入力規則・条件書式・保護範囲の偏りのない負例と最大値を実測する。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/personal-draft`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/documents/{key}/personal-draft`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 15、実装位置 157、SQL 19
- [`tests/test_http_contracts.py::test_native_rule_http_boundaries`](items/tests-test_http_contracts-py--test_native_rule_http_boundaries-28a30ebda0.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-159

明示型・validator・DOM操作から当時の条件を逆引きし、無関係な型・普通のメソッド・コメントを候補にしない。

- 前提　対象のコミットと検査方法を特定できる　要件・実装変更履歴
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 7、実装位置 53、SQL 0
- [`tests/architecture/test_history_impact.py::test_typed_and_browser_history_candidates`](items/tests-architecture-test_history_impact-py--test_typed_and_browser_history_candidates-da7920078b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-160

編集時の安全なHTTPリンクだけを原文と対応づけて表示し、認証情報・危険形式・コード・画像は文字として保つ。

- 前提　対象のコミットと検査方法を特定できる　画面と手順
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 9、実装位置 7、SQL 0
- [`tests/architecture/test_portal.py::test_reader_external_link_contract`](items/tests-architecture-test_portal-py--test_reader_external_link_contract-771e6a2d42.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-161

同名者の招待再送、本人訂正の別タブ、連絡先の同期失敗、停止と新しい主体での再参加を実セッションと確定行で照合する。

- 前提　対象のコミットと検査方法を特定できる　承認・認可結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`inquiry`、`org-audit`、`outbox`、`policy`、`profile`、`rev`
- 実測　検査式 42、実装位置 98、SQL 28
- [`tests/test_governance.py::test_invitation_profile_rejoin_boundary`](items/tests-test_governance-py--test_invitation_profile_rejoin_boundary-eb964bf6ee.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-162

配置の入力境界、旧形式の保護、可視性と権限を公開・本人下書きの実HTTPで照合する。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/personal-draft`、`GET /api/documents/{key}/versions/{revision}`、`POST /api/answers`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`POST /api/search`、`PUT /api/documents/{key}/personal-draft`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`notice`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 61、実装位置 257、SQL 28
- [`tests/test_http_contracts.py::test_native_layout_http_boundaries`](items/tests-test_http_contracts-py--test_native_layout_http_boundaries-8968d7c62e.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-163

通知の出力先は設定されたロググループとLambdaが生成する形式に限定し、異常な短い名前とクエリを転記しない。

- 前提　対象のコミットと検査方法を特定できる　単体
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 11、実装位置 6、SQL 0
- [`tests/test_operations.py::test_incident_stream_metadata_boundary`](items/tests-test_operations-py--test_incident_stream_metadata_boundary-134f842e69.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-165

執筆・審査と利用状況の先頭・中間・末尾で認可済み候補だけをSQLで取得し、旧順序、必須索引、読取行と返却量を検査する。

- 前提　対象のコミットと検査方法を特定できる　単体・DB結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/catalog`、`GET /api/documents`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 36、実装位置 100、SQL 16
- [`tests/test_storage.py::test_workspace_metrics_sql_boundaries`](items/tests-test_storage-py--test_workspace_metrics_sql_boundaries-79bac8f16b.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-166

安全リンクを実際の執筆操作から同じ公開版へ保存し、案内の画面・役割・試験の欠落を拒否する。

- 前提　対象のコミットと検査方法を特定できる　画面と手順
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 6、実装位置 6、SQL 0
- [`tests/architecture/test_portal.py::test_writer_external_link_guide_contract`](items/tests-architecture-test_portal-py--test_writer_external_link_guide_contract-7c1cea52e1.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-167

書込み・SQLの未登録別名や動的呼出しを静的台帳から消さず、既存の実参照と正規API定義を維持する。

- 前提　対象のコミットと検査方法を特定できる　単体・DB結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 4、実装位置 12、SQL 0
- [`tests/test_storage.py::test_storage_write_call_shapes`](items/tests-test_storage-py--test_storage_write_call_shapes-249fc879ee.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-168

取込正本のファイル型・安全上限・値変換同意と旧添付の不変性を独立に照合する。

- 前提　対象のコミットと検査方法を特定できる　表ファイルの形式・容量・型変換・原本と版の保全
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`GET /api/documents/{key}/personal-draft`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/documents/{key}/personal-draft`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`personal-draft-file`、`policy`、`rev`
- 実測　検査式 124、実装位置 194、SQL 22
- [`tests/test_tabular_import_contract.py::test_tabular_import_contract`](items/tests-test_tabular_import_contract-py--test_tabular_import_contract-72c0228309.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-169

同じ世代の二つの並列段階を同時送信しても一票だけが確定し、再試行と別文書を分離して全段階後だけ公開・閲覧を許可する。

- 前提　対象のコミットと検査方法を特定できる　並列承認・条件・合流
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/documents/{key}/settings`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 29、実装位置 132、SQL 24
- [`tests/test_approval_graph.py::test_parallel_same_generation_requests[access]`](items/tests-test_approval_graph-py--test_parallel_same_generation_requests-access--c02ef403b2.md)
- [`tests/test_approval_graph.py::test_parallel_same_generation_requests[publication]`](items/tests-test_approval_graph-py--test_parallel_same_generation_requests-publication--2a9461c72a.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-170

条件固有の観測点と指定役割の入口を維持し、原画・赤枠・実画面の欠測や形式・寸法不一致を拒否する。

- 前提　対象のコミットと検査方法を特定できる　画面と手順
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 16、実装位置 9、SQL 0
- [`tests/architecture/test_portal.py::test_guide_report_image_and_role_entry_contract`](items/tests-architecture-test_portal-py--test_guide_report_image_and_role_entry_contract-0f193737e1.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-171

互換性床は保存段階の型・派生版証跡・新しい表計算正本と内部依存を実配布資材で特定し、欠落や動的依存で登録できない。

- 前提　対象のコミットと検査方法を特定できる　共同互換性床・切戻し検査
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 15、実装位置 4、SQL 0
- [`tests/test_native_spreadsheet_floor.py::test_reader_contract_dependency_closure`](items/tests-test_native_spreadsheet_floor-py--test_reader_contract_dependency_closure-ff01aac095.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-172

指定版の再取得で公開範囲と版を照合し、許可された範囲のみ安全に書き出す。

- 前提　対象のコミットと検査方法を特定できる　公開表の選択範囲・秘匿・出力/印刷・版再確認
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/documents/{key}/settings`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 102、実装位置 269、SQL 17
- [`tests/test_tabular_export_contract.py::test_tabular_export_contract`](items/tests-test_tabular_export_contract-py--test_tabular_export_contract-58125ff629.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-173

複数シートの新形式を両機能停止後も読み、版・式・集計・グラフ・非表示・権限を保ち暗黙の変更を拒む。

- 前提　対象のコミットと検査方法を特定できる　並列承認・条件・合流
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/versions/{revision}`、`GET /api/me`、`POST /api/access-requests/{key}/votes`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`PUT /api/documents/{key}/settings`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 15、実装位置 314、SQL 24
- [`tests/test_approval_graph.py::test_joint_off_native_layout_reader`](items/tests-test_approval_graph-py--test_joint_off_native_layout_reader-ce07071388.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-175

認可済み候補・版別メタデータ・作業と監査のページを独立した権限境界の単体で照合する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`doc`、`field`、`group`、`rev`
- 実測　検査式 41、実装位置 92、SQL 8
- [`tests/architecture/test_expanded_unit88.py::test_catalog_independent_unit88`](items/tests-architecture-test_expanded_unit88-py--test_catalog_independent_unit88-33298cc289.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-176

応答消失後の同一再送は一度の確定だけを返し、変更入力・権限・版・競合の副作用を独立に検査する。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}/personal-draft`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/documents/{key}/personal-draft`、`PUT /api/groups/{key}`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`personal-draft-file`、`policy`、`rev`
- 実測　検査式 62、実装位置 151、SQL 23
- [`tests/test_http_contracts.py::test_personal_draft_retry_http`](items/tests-test_http_contracts-py--test_personal_draft_retry_http-b37dc3b9a5.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-177

明示登録した分岐なし正本だけを実Coverage.pyと静的解析で照合し、C0不足・偽の0分岐・欠落を拒む。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 20、実装位置 12、SQL 0
- [`tests/architecture/test_quality_gates.py::test_registered_branchless_unit`](items/tests-architecture-test_quality_gates-py--test_registered_branchless_unit-33e3c62d3a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-178

本物のNodeで案内の観測点を計測し、未実行分岐・重複の一部・未読込・別ソースを成功範囲から区別する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 13、実装位置 27、SQL 0
- [`tests/architecture/test_quality_gates.py::test_guide_range_probe`](items/tests-architecture-test_quality_gates-py--test_guide_range_probe-d363c311b1.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-179

旧版と新版それぞれの集計・グラフの証跡、承認差分と旧比較元の現在権限を照合し、未公開・欠損・改変を拒む。

- 前提　対象のコミットと検査方法を特定できる　表計算の公開差分・未計算拒否・固定版
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 37、実装位置 143、SQL 0
- [`tests/test_native_review.py::test_native_review_independent_boundaries`](items/tests-test_native_review-py--test_native_review_independent_boundaries-a9e7e4a00a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-180

性能の達成・未達と測定対象を分離し、欠測や偽p95、秘匿対象入りの実測票を受理しない。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 31、実装位置 50、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_native_perf_receipt_boundaries`](items/tests-architecture-test_expanded_unit88-py--test_native_perf_receipt_boundaries-9ed50603b0.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-181

表示用の表根拠と保存入力を、固定原本・非表示・破損・上限・型の独立単体で検証する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 43、実装位置 125、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_native_evidence_and_input_unit`](items/tests-architecture-test_expanded_unit88-py--test_native_evidence_and_input_unit-ed42a19835.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-182

各HTTP操作の認証と本文外形の不正を区別し、拒否で確定行・物体・応答ヘッダーを変更しない。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/access-requests`、`GET /api/activity`、`GET /api/activity/{trace}`、`GET /api/approval-policy`、`GET /api/audit-records`、`GET /api/catalog`、`GET /api/documents`、`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`GET /api/documents/{key}/audit`、`GET /api/documents/{key}/metrics`、`GET /api/documents/{key}/personal-draft`、`GET /api/documents/{key}/versions`、`GET /api/documents/{key}/versions/{revision}`、`GET /api/groups`、`GET /api/groups/{key}/members`、`GET /api/inquiries`、`GET /api/inquiry-threads`、`GET /api/me`、`GET /api/messages`、`GET /api/metadata`、`GET /api/notices`、`GET /api/profile`、`GET /api/reviews/{key}`、`GET /api/rules`、`GET /api/shelf`、`GET /api/usage`、`POST /api/access-requests/{key}/revocation`、`POST /api/access-requests/{key}/votes`、`POST /api/access-requests/{key}/withdrawal`、`POST /api/activity/{trace}/inquiries`、`POST /api/answers`、`POST /api/audit-export`、`POST /api/bulletins`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/approval-preview`、`POST /api/documents/{key}/office`、`POST /api/documents/{key}/publication`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/documents/{key}/withdrawal`、`POST /api/groups`、`POST /api/inquiry-threads/{key}`、`POST /api/invitations`、`POST /api/organization-changes`、`POST /api/organization-changes/preview`、`POST /api/rules`、`POST /api/rules/{key}/approve`、`POST /api/rules/{key}/reviews`、`POST /api/search`、`PUT /api/approval-policy`、`PUT /api/documents/{key}/personal-draft`、`PUT /api/documents/{key}/settings`、`PUT /api/groups/{key}`、`PUT /api/messages/{key}/read`、`PUT /api/metadata/{key}`、`PUT /api/profile`、`PUT /api/shelf/{key}`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`profile`、`rev`
- 実測　検査式 12、実装位置 98、SQL 21
- [`tests/test_http_contracts.py::test_http_envelope_contract`](items/tests-test_http_contracts-py--test_http_envelope_contract-8676ad8e70.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-183

通知・問い合わせ・名簿・本人連絡先・監査・組織変更は現在の権限、正確な範囲、世代を照合する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 57、実装位置 55、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_governance_services_independent_units`](items/tests-architecture-test_expanded_unit88-py--test_governance_services_independent_units-153f8a6172.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-184

明細名の実Grid境界とバックエンド保存契約をCPythonで照合する。

- 前提　対象のコミットと検査方法を特定できる　明細範囲・型付き並べ替え・絞り込み
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 4、実装位置 81、SQL 0
- [`tests/test_spreadsheet_data_table.py::test_native_named_table_name_contract`](items/tests-test_spreadsheet_data_table-py--test_native_named_table_name_contract-b848fe9786.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-185

同じ有効対象への主体別拒否を停止アカウントの共通拒否と区別し、秘匿応答と保存原本を確認する。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/approval-policy`、`GET /api/documents/{key}`、`GET /api/groups/{key}/members`、`GET /api/reviews/{key}`、`POST /api/documents`、`POST /api/documents/{key}/approval-preview`、`POST /api/documents/{key}/publication`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`POST /api/rules`、`POST /api/rules/{key}/approve`、`POST /api/rules/{key}/reviews`、`PUT /api/approval-policy`、`PUT /api/documents/{key}/settings`、`PUT /api/groups/{key}`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`、`review`、`rule`
- 実測　検査式 10、実装位置 130、SQL 22
- [`tests/test_http_contracts.py::test_sensitive_role_boundaries`](items/tests-test_http_contracts-py--test_sensitive_role_boundaries-2340766208.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-186

表計算原本と版の対応、保存前検証、旧形式の消失防止、承認試行と実決定を独立に照合する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 50、実装位置 250、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_spreadsheet_storage_contract_unit`](items/tests-architecture-test_expanded_unit88-py--test_spreadsheet_storage_contract_unit-151651ee68.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-187

実在要求・作業版・承認条件の公開範囲を正負HTTPと確定行で独立に照合する。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/activity`、`GET /api/activity/{trace}`、`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`POST /api/activity/{trace}/inquiries`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/groups/{key}`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`inquiry`、`inquiry-audit`、`outbox`、`policy`、`rev`
- 実測　検査式 28、実装位置 131、SQL 30
- [`tests/test_http_contracts.py::test_scope_and_visibility_contract`](items/tests-test_http_contracts-py--test_scope_and_visibility_contract-afdb307433.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-188

公開・個人下書き・認可・監査の実業務をI/OとHTTP配送から独立して再生する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 148、実装位置 324、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_api_wiki_independent_lifecycle`](items/tests-architecture-test_expanded_unit88-py--test_api_wiki_independent_lifecycle-be7cdef50f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-189

全Python正本を単体・専用・未登録に重複なく分類し、同じソースと測定証跡の作成元を照合する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 26、実装位置 12、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_full_source_scope_inventory`](items/tests-architecture-test_expanded_unit88-py--test_full_source_scope_inventory-860c0b9ebf.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-191

配備障害の起票再試行・受入条件の重複と欠落・掲載画像の機密検査を独立した外部境界で確認する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 18、実装位置 11、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_incident_objective_independent_unit`](items/tests-architecture-test_expanded_unit88-py--test_incident_objective_independent_unit-cd956e2674.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-192

既定数値だけ一行にし、元の書式・値・明示折返し・縦書きは変更しない。

- 前提　対象のコミットと検査方法を特定できる　旅費業務の独立期待と版・描画・証跡検証
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 2、実装位置 1、SQL 0
- [`tests/test_native_travel_journey.py::test_reader_numeric_default_wrap_is_typed_and_nonmutating`](items/tests-test_native_travel_journey-py--test_reader_numeric_default_wrap_is_typed_and_nonmutating-484b4b1abd.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-193

配布版の再確認・月次実績の未確定・隔離印刷の漏えい・検証利用者の限定削除を独立単体で拒否する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 32、実装位置 5、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_release_monthly_evidence_unit`](items/tests-architecture-test_expanded_unit88-py--test_release_monthly_evidence_unit-4267024bf5.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-194

明細名のUnicode境界と空白を純Gridと共有正本で照合し、拒否後の原本を保持する。

- 前提　対象のコミットと検査方法を特定できる　明細範囲・型付き並べ替え・絞り込み
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 5、実装位置 75、SQL 0
- [`tests/test_spreadsheet_data_table.py::test_native_named_table_name_pure_contract`](items/tests-test_spreadsheet_data_table-py--test_native_named_table_name_pure_contract-4dc9f7e723.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-195

開発規則・配備画像・隔離復元の証跡を実ファイル、同版の指紋と独立した欠測・改変例で検査する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 31、実装位置 15、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_assurance_image_recovery_independent_unit`](items/tests-architecture-test_expanded_unit88-py--test_assurance_image_recovery_independent_unit-5c89e86907.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-196

リンクのラベルに太字・マーカーを付けても原文・整形・引用・安全なリンク先の対応を失わない。

- 前提　対象のコミットと検査方法を特定できる　画面と手順
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 40、実装位置 19、SQL 0
- [`tests/architecture/test_portal.py::test_formatted_link196`](items/tests-architecture-test_portal-py--test_formatted_link196-f2fec0aeba.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-197

規程の判定照合・競合結果・公開再生・認可モデルの入出力境界で、欠落・誤判定・変異の見逃しを拒否する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 24、実装位置 12、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_formal_adapter_independent_units`](items/tests-architecture-test_expanded_unit88-py--test_formal_adapter_independent_units-7439c9d004.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-198

別セッションの相互停止・剥奪と本人訂正の競合を実通信と確定行で照合し、最後の管理者を維持する。

- 前提　対象のコミットと検査方法を特定できる　承認・認可結合
- 仮定　外部トークンから管理人数を推定せず、別接続で管理対象の確定行を読む。
- 必須SQL　UPDATE governance
- 論理種別　`access`、`doc`、`governance`、`group`、`inquiry`、`org-audit`、`policy`、`profile`
- 実測　検査式 51、実装位置 50、SQL 17
- [`tests/test_governance.py::test_concurrent_profile_and_administrator_retirement`](items/tests-test_governance-py--test_concurrent_profile_and_administrator_retirement-94c685d03c.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-199

配備前後の公開版・切戻し床と検証利用者の一時作成・削除を隔離したSDKとHTTP境界で検査する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 34、実装位置 22、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_alias_auth_lifecycle_unit`](items/tests-architecture-test_expanded_unit88-py--test_alias_auth_lifecycle_unit-879c54e46f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-200

監査の読取中に別HTTP要求が確定しても同じ検索時点で整列し、遅着・所属失効後の全頁と出力を拒否する。

- 前提　対象のコミットと検査方法を特定できる　単体・DB結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/activity/{trace}`、`GET /api/audit-records`、`GET /api/documents/{key}`、`POST /api/audit-export`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/groups/{key}`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 41、実装位置 102、SQL 16
- [`tests/test_storage.py::test_audit_parallel_commit_boundary`](items/tests-test_storage-py--test_audit_parallel_commit_boundary-8b7a9c69f0.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-201

ブラウザー取得の限定再試行と案内観測範囲の実計測で、別資材・不正通信・未観測を成功から除く。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 18、実装位置 9、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_guide_and_download_source_unit`](items/tests-architecture-test_expanded_unit88-py--test_guide_and_download_source_unit-581089462a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-202

ページ取得中の掲載停止・所属取消を最新境界で反映し、再構成中の再競合は全一覧経路で拒否する。

- 前提　対象のコミットと検査方法を特定できる　単体・DB結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/access-requests`、`GET /api/catalog`、`GET /api/documents`、`GET /api/groups`、`GET /api/groups/{key}/members`、`GET /api/messages`、`GET /api/notices`、`GET /api/profile`、`GET /api/shelf`
- 論理種別　`access`、`audit`、`audit-trace`、`bulletin`、`doc`、`favorite`、`field`、`governance`、`group`、`inquiry`、`notice`、`org-audit`、`outbox`、`policy`、`profile`、`read-receipt`、`rev`
- 実測　検査式 24、実装位置 133、SQL 52
- [`tests/test_storage.py::test_catalog_concurrent_snapshot_probe`](items/tests-test_storage-py--test_catalog_concurrent_snapshot_probe-25cac7f336.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-203

画面操作の独立受領検査が区間の欠落・重複、別画面の照会条件と認可正本の欠損を成功扱いしない。

- 前提　対象のコミットと検査方法を特定できる　画面経路・実通信・確定行の証跡照合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`personal-draft-file`、`policy`、`rev`
- 実測　検査式 5、実装位置 109、SQL 22
- [`tests/architecture/test_screen_routes99.py::test_screen_receipt_unit_exclusions`](items/tests-architecture-test_screen_routes99-py--test_screen_receipt_unit_exclusions-02e014b56d.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-204

実合成の購読・起動・SNS配送権限を一続きで確認し、複数障害の再送と秘密の非転載を検証する。

- 前提　対象のコミットと検査方法を特定できる　インフラ
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 16、実装位置 28、SQL 0
- [`tests/architecture/test_infrastructure.py::test_incident_delivery_binding`](items/tests-architecture-test_infrastructure-py--test_incident_delivery_binding-d5c7368323.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-205

Cedarとの比較用の全役割・段階・公開履歴のJUnit受領で属性欠落・拒否時更新・別版・二重計測を拒否する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 11、実装位置 25、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_cedar_receipt_independent_units`](items/tests-architecture-test_expanded_unit88-py--test_cedar_receipt_independent_units-25b83bcde8.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-206

合成の混在バッチと隔離キューの実測を欠測にせず、本文・キューのTLS限定参照が崩れた構成を拒否する。

- 前提　対象のコミットと検査方法を特定できる　インフラ
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 13、実装位置 13、SQL 0
- [`tests/architecture/test_infrastructure.py::test_synthetic_partial_batch_contract`](items/tests-architecture-test_infrastructure-py--test_synthetic_partial_batch_contract-7957d05e35.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-207

保存先の実SQLite単体観測とページ計測の証跡受領で、未確定更新・物理版・未登録SQL・別条件と不足を拒否する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`access`、`audit`、`audit-trace`、`doc`
- 実測　検査式 61、実装位置 64、SQL 11
- [`tests/architecture/test_expanded_unit88.py::test_storage_and_paging_receipt_unit`](items/tests-architecture-test_expanded_unit88-py--test_storage_and_paging_receipt_unit-15361c1806.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-208

実CDK合成の関数・レイヤー資材をバケットとキーで照合し、保持用途・設定予約数と実アカウント割当を区別する。

- 前提　対象のコミットと検査方法を特定できる　インフラ
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 15、実装位置 26、SQL 0
- [`tests/architecture/test_infrastructure.py::test_capacity_asset_bucket_scope`](items/tests-architecture-test_infrastructure-py--test_capacity_asset_bucket_scope-3bd639485d.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-209

画面操作のSQL観測・証跡の集約・配布版切戻しを独立したASGIと局所ファイルから検証し、未知の記録・誤公開を拒否する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`doc`
- 実測　検査式 24、実装位置 80、SQL 2
- [`tests/architecture/test_expanded_unit88.py::test_browser_observer_release_independent_unit`](items/tests-architecture-test_expanded_unit88-py--test_browser_observer_release_independent_unit-c367bca6a6.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-210

複数先行の条件外段階と全段階を省略した層でも合流を早めず、所属変更後は旧申請を保存したまま新経路で再申請できる。

- 前提　対象のコミットと検査方法を特定できる　並列承認・条件・合流
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}`、`POST /api/access-requests/{key}/votes`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/approval-preview`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/documents/{key}/withdrawal`、`POST /api/groups`、`PUT /api/approval-policy`、`PUT /api/documents/{key}/settings`、`PUT /api/groups/{key}`
- 論理種別　`access`、`access-history`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`profile`、`rev`
- 形式対応　`tests/formal/approval_graph_layers.qnt`
- 変異　`[graph-empty-layer-barrier] 全段階省略の中間層でも上位の全終端を保つ`、`[graph-skipped-parents] 条件外の合流段階の両先行を保つ`
- 実測　検査式 17、実装位置 134、SQL 26
- [`tests/test_approval_graph.py::test_layered_skipped_join_and_changed_applicant[access]`](items/tests-test_approval_graph-py--test_layered_skipped_join_and_changed_applicant-access--51435e6ed8.md)
- [`tests/test_approval_graph.py::test_layered_skipped_join_and_changed_applicant[publication]`](items/tests-test_approval_graph-py--test_layered_skipped_join_and_changed_applicant-publication--198088215c.md)

### QA-211

通常版と隔離版の製品資材・同一試行・案内画像・撮影登録を欠測や異版・複製・機密境界の誤表示から守る。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 47、実装位置 21、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_native_distribution_guide_unit`](items/tests-architecture-test_expanded_unit88-py--test_native_distribution_guide_unit-785939e403.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-212

表計算の下書き再送・拒否と索引異常・中断・再配送の実SQLを公開版・確定行・原本から独立に照合する。

- 前提　対象のコミットと検査方法を特定できる　単体・DB結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/documents/{key}/personal-draft`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`notice`、`outbox`、`personal-draft`、`personal-draft-file`、`policy`、`rev`
- 実測　検査式 19、実装位置 221、SQL 32
- [`tests/test_storage.py::test_native_storage_replay_boundaries`](items/tests-test_storage-py--test_native_storage_replay_boundaries-f9891d2f8a.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-213

本番検証の同版・失敗時片付け、引継ぎ案内、型検査の誤検出や起動失敗を独立境界で検査する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 22、実装位置 14、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_lifecycle_rollout_types_unit`](items/tests-architecture-test_expanded_unit88-py--test_lifecycle_rollout_types_unit-ace5285b1f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-214

並列公開・閲覧の段階選択を独立許可表、最新所属、先行票、実HTTPと確定行から双方向に照合する。

- 前提　対象のコミットと検査方法を特定できる　文書認可のモデル再生
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`POST /api/access-requests/{key}/votes`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`PUT /api/documents/{key}/settings`、`PUT /api/groups/{key}`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 6、実装位置 118、SQL 23
- [`tests/test_model_authorization.py::test_parallel_cedar96`](items/tests-test_model_authorization-py--test_parallel_cedar96-f2a2f5249b.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-215

全形式シャード・実装観測の版固定、固定依存監査の入力と取得失敗の拒否を独立した実ファイルと実行境界で検査する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 17、実装位置 18、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_quint_and_dependency_execution_unit`](items/tests-architecture-test_expanded_unit88-py--test_quint_and_dependency_execution_unit-e99e704786.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-216

同一版を二つの独立HTTP入口で編集しても本文・二表・参照位置が混ざらず、競合・旧形式・破損時に原本と確定値を保持する。

- 前提　対象のコミットと検査方法を特定できる　表計算の版・認可・永続化
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`rev`
- 変異　`[native-draft-corrupt-reference] 保存済みの異なる参照を空表として読まない`、`[native-draft-reference-binding] 明示された別文書の表を下書きに保存しない`
- 実測　検査式 50、実装位置 204、SQL 23
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_two_tab_binding_and_recovery[personal]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_two_tab_binding_and_recovery-personal--01b3113702.md)
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_two_tab_binding_and_recovery[publication]`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_two_tab_binding_and_recovery-publication--7b113a9130.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-217

検索モデルの配布を固定ロック・取得元とバイト指紋で照合し、誤取得やサイズ超過を独立した資材で拒否する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 6、実装位置 1、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_encoder_builder_unit`](items/tests-architecture-test_expanded_unit88-py--test_encoder_builder_unit-2f2fb1ce3a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-218

Native旧新版と添付の固定版を別主体・現権限・実HTTP・監査行および不変原本から照合する。

- 前提　対象のコミットと検査方法を特定できる　文書認可のモデル再生
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`GET /api/documents/{key}/versions/{revision}`、`POST /api/access-requests/{key}/revocation`、`POST /api/access-requests/{key}/votes`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`PUT /api/groups/{key}`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 12、実装位置 225、SQL 24
- [`tests/test_model_authorization.py::test_native_cedar96`](items/tests-test_model_authorization-py--test_native_cedar96-5409df9d26.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-219

Gitの実CLI正常・拒否・局面別測定の受領と画面配布の再生成、異なるソースの誤採用を独立単体で検査する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 20、実装位置 22、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_cli_build_receipt_orchestration_unit`](items/tests-architecture-test_expanded_unit88-py--test_cli_build_receipt_orchestration_unit-15fa8a5ed9.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-220

同じ合成業務の判断票・取消・失敗再試行を実復元で確認し、隔離外の親リンクとRPO/RTO・未実行記録の改変を拒否する。

- 前提　対象のコミットと検査方法を特定できる　インフラ
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`access`、`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`index`、`notice`、`outbox`、`policy`、`rev`
- 実測　検査式 14、実装位置 143、SQL 32
- [`tests/architecture/test_infrastructure.py::test_recovery_checkpoint_integrity`](items/tests-architecture-test_infrastructure-py--test_recovery_checkpoint_integrity-66ca584739.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-221

Lambda生成計測のGit正本・単体・再生成・出力指紋を分離し、余剰資材・誤った版・失敗ケース・上書きを拒否する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 23、実装位置 15、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_lambda_builder_receipt_unit`](items/tests-architecture-test_expanded_unit88-py--test_lambda_builder_receipt_unit-00cfc927ae.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-222

通常撮影の全バイト・実行試行・生成元を照合し、実OCRの未完了や配布原本の変更を拒否する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 41、実装位置 38、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_core_capture_independent_unit`](items/tests-architecture-test_expanded_unit88-py--test_core_capture_independent_unit-c4316078fb.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-223

CDK用途・保持タグ・実ZIP展開量と資源上限を独立した合成資材で照合し、未取得実績と偽の余裕を区別する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 38、実装位置 24、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_capacity_inventory_independent_unit`](items/tests-architecture-test_expanded_unit88-py--test_capacity_inventory_independent_unit-ab4e69f7cb.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-224

外部確認の不正形と実障害を503と区別し、本人の確認済み連絡先だけを公開し招待の誤確定を防ぐ。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/profile`、`POST /api/invitations`、`PUT /api/profile`
- 論理種別　`governance`、`profile`
- 実測　検査式 16、実装位置 63、SQL 5
- [`tests/test_http_contracts.py::test_directory_dependency_boundary`](items/tests-test_http_contracts-py--test_directory_dependency_boundary-a7925cfaa1.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-225

SQLiteの合成件数・索引・検索順序・権限・ページ・予算とCLIの失敗境界を独立照合する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`access`、`audit`、`doc`、`group`、`index`、`policy`、`rev`
- 実測　検査式 25、実装位置 58、SQL 11
- [`tests/architecture/test_expanded_unit88.py::test_scale_and_log_inventory_independent_unit`](items/tests-architecture-test_expanded_unit88-py--test_scale_and_log_inventory_independent_unit-875e21b47e.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-226

初回登録から廃止・復元不能版をまたぐ固定IDの再利用を拒否し、同名検査や重複IDの誤帰属を防ぐ。

- 前提　対象のコミットと検査方法を特定できる　要件・実装変更履歴
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 16、実装位置 54、SQL 0
- [`tests/architecture/test_history_impact.py::test_history_condition_identity_lifetime`](items/tests-architecture-test_history_impact-py--test_history_condition_identity_lifetime-9b7f5682e8.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-227

専用ブラウザー計測器は隔離起動・固定資材・全導線の証跡を拒否条件込みで一件ずつ処理する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 24、実装位置 23、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_browser_coverage_orchestration_unit`](items/tests-architecture-test_expanded_unit88-py--test_browser_coverage_orchestration_unit-dc2a8d250e.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-228

Markdown書出しは実表示と同じ値を出し、通貨・ゼロ表示・式エラー・縦棒と逆斜線でも原本と書式を変更しない。

- 前提　対象のコミットと検査方法を特定できる　表計算の選択変換・参照
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 29、実装位置 27、SQL 0
- [`tests/test_native_table_editor.py::test_native_table_export_display_contract`](items/tests-test_native_table_editor-py--test_native_table_export_display_contract-bf8514a56a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-229

表計算専用計測のすべての分割・局面・幅・試行の配送と、別観測の取り違え拒否を照合する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 14、実装位置 5、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_native_coverage_collection_unit`](items/tests-architecture-test_expanded_unit88-py--test_native_coverage_collection_unit-bca5cfe611.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-230

推論の分割ごとの件数と次元を照合し、壊れた対応の索引を根拠に使わない。

- 前提　対象のコミットと検査方法を特定できる　単体
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}`、`POST /api/answers`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`POST /api/search`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`notice`、`outbox`、`policy`、`rev`
- 実測　検査式 22、実装位置 118、SQL 27
- [`tests/test_embeddings.py::test_encoder_batch_alignment`](items/tests-test_embeddings-py--test_encoder_batch_alignment-b765aa8e70.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-231

隔離表計算の全工程、各幅、共同OFF、配布指紋と失敗時の証跡拒否を単体で独立照合する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 26、実装位置 52、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_native_browser_runner_independent_unit`](items/tests-architecture-test_expanded_unit88-py--test_native_browser_runner_independent_unit-ba8267048b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-232

添付・属性・カバー・表の送信内容と実HTTPの保存結果を照合し、不一致を保存完了と扱わない。

- 前提　対象のコミットと検査方法を特定できる　表計算の容量・性能母集団・保存再送
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`personal-draft-file`、`policy`、`rev`
- 実測　検査式 20、実装位置 179、SQL 25
- [`tests/test_native_capacity.py::test_personal_draft_response_consistency`](items/tests-test_native_capacity-py--test_personal_draft_response_consistency-212d8e4ed9.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-233

受入項目の全収集・正しい対応・同じSHAの目次を、別版・余分・不正画像・CLIでも拒否確認する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 15、実装位置 24、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_item_evidence_cli_independent_unit`](items/tests-architecture-test_expanded_unit88-py--test_item_evidence_cli_independent_unit-35d82b0237.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-234

外部本人照合が無効・曖昧・通信欠損なら招待と連絡先返却を確定しない。

- 前提　対象のコミットと検査方法を特定できる　承認・認可結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`governance`、`profile`
- 実測　検査式 19、実装位置 40、SQL 5
- [`tests/test_governance.py::test_external_directory_identity_boundary`](items/tests-test_governance-py--test_external_directory_identity_boundary-5814ba32d0.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-235

変異実行器は新しい隔離コピーの正常→指定assert失敗を実pytestで観測し、別失敗・欠測を拒否する。

- 前提　対象のコミットと検査方法を特定できる　変異の実pytest実行・観測点の判定
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 16、実装位置 11、SQL 0
- [`tests/architecture/test_mutation_runner_unit.py::test_mutation_runner_independent_unit`](items/tests-architecture-test_mutation_runner_unit-py--test_mutation_runner_independent_unit-5b08e56a48.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-236

並列・表計算の認可証跡受領器の実ソースを独立単体へ明示し、未登録の分類と区別する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 10、実装位置 9、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_cedar_policy_unit_registration`](items/tests-architecture-test_expanded_unit88-py--test_cedar_policy_unit_registration-980cbe404b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-237

実Gitの同版資材・型import分離・配布源・欠落と改変の拒否を照合する。

- 前提　対象のコミットと検査方法を特定できる　配布入口・資材・実Git到達性の独立検査
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 26、実装位置 33、SQL 0
- [`tests/architecture/test_reachability_unit.py::test_reachability_inventory_independent_unit`](items/tests-architecture-test_reachability_unit-py--test_reachability_inventory_independent_unit-899e3e8d92.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-238

要求ID索引と原本の矛盾や旧判断の別版混線を拒み、正しい旧形式を保持する。

- 前提　対象のコミットと検査方法を特定できる　単体・DB結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`audit`、`audit-export`、`audit-trace`、`decision`、`doc`、`governance`、`group`
- 実測　検査式 30、実装位置 53、SQL 22
- [`tests/test_storage.py::test_audit_index_and_legacy_binding`](items/tests-test_storage-py--test_audit_index_and_legacy_binding-d8aadd329b.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-239

純fixtureの変換・例外・復元・実行在庫と記録器の境界を照合し、実Wasm合格とは分離する。

- 前提　対象のコミットと検査方法を特定できる　Wasm純処理ランナーの独立変換・位置証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 50、実装位置 21、SQL 0
- [`tests/architecture/test_pyodide_runner_unit.py::test_pyodide_runner_independent_unit`](items/tests-architecture-test_pyodide_runner_unit-py--test_pyodide_runner_independent_unit-be3d8618e9.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-240

実API・SQL・物理行から画面通信を区別し、異型・非正規・偽造した証跡を集約時に拒否する。

- 前提　対象のコミットと検査方法を特定できる　画面経路・実通信・確定行の証跡照合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`inquiry`、`outbox`、`policy`、`rev`
- 実測　検査式 33、実装位置 128、SQL 32
- [`tests/architecture/test_screen_routes99.py::test_browser_matrix_receipt_contract`](items/tests-architecture-test_screen_routes99-py--test_browser_matrix_receipt_contract-b6daa1fd15.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-241

正常の配布一覧と実位置正規化、別位置・欠測・再開finallyをCPython host境界で確認する。

- 前提　対象のコミットと検査方法を特定できる　ブラウザー計測位置と再開の独立単体
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 16、実装位置 3、SQL 0
- [`tests/architecture/test_browser_boot_unit.py::test_frontend_coverage_boot_independent_unit`](items/tests-architecture-test_browser_boot_unit-py--test_frontend_coverage_boot_independent_unit-e5c312322f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-242

変換した文字列だけの部分強調を表示片にし、原本・数式・引用用文字列・再書出しを変えない。

- 前提　対象のコミットと検査方法を特定できる　表計算の選択変換・参照
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 26、実装位置 53、SQL 0
- [`tests/test_native_table_editor.py::test_native_markdown_emphasis_contract`](items/tests-test_native_table_editor-py--test_native_markdown_emphasis_contract-db8e89e9ec.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-243

専用source3本の分母・SHA・実モデル原本と別実行・欠測・水増しを拒否する。

- 前提　対象のコミットと検査方法を特定できる　実検索モデル検査器の独立証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 7、実装位置 8、SQL 0
- [`tests/architecture/test_encoder_tools_guard.py::test_encoder_tools_receipt_guard`](items/tests-architecture-test_encoder_tools_guard-py--test_encoder_tools_receipt_guard-54d6371900.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-244

実行SQL全体と固定のSQL・DDLを照合し、未登録の結合・別種別・直接更新を拒否する。

- 前提　対象のコミットと検査方法を特定できる　単体・DB結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`audit`、`audit-trace`、`doc`、`profile`
- 実測　検査式 19、実装位置 32、SQL 7
- [`tests/test_storage.py::test_storage_sql_full_statement_boundaries`](items/tests-test_storage-py--test_storage_sql_full_statement_boundaries-82ff219da1.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-245

履歴の実親不一致・当時の不明定義・明示対応の誤帰属を成功扱いしない。

- 前提　対象のコミットと検査方法を特定できる　第一親履歴・静的影響と欠測拒否
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 16、実装位置 21、SQL 0
- [`tests/architecture/test_history_invariants_unit.py::test_history_and_impact_independent_unit`](items/tests-architecture-test_history_invariants_unit-py--test_history_and_impact_independent_unit-0c4094e81d.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-246

全入力台帳の実ソース箇所を部品・入力・イベントの抽出表と照合し、欠落した補助入力を拒否する。

- 前提　対象のコミットと検査方法を特定できる　画面経路・実通信・確定行の証跡照合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 28、実装位置 23、SQL 0
- [`tests/architecture/test_screen_routes99.py::test_screen_source_input_controls`](items/tests-architecture-test_screen_routes99-py--test_screen_source_input_controls-657816eb2a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-247

画像・受入ID・案内の別目的を混同せず、重複・不明条件・未登録画像を拒否する。

- 前提　対象のコミットと検査方法を特定できる　操作案内・画像と受入条件の独立対応
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 11、実装位置 7、SQL 0
- [`tests/architecture/test_guide_associations_unit.py::test_guide_associations_independent_unit`](items/tests-architecture-test_guide_associations_unit-py--test_guide_associations_independent_unit-7eb0249d42.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-248

受入条件の直接検査は正本と実観測位置へ接続し、例外観測を迂回した条件や直接検査なしを拒否する。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 6、実装位置 5、SQL 0
- [`tests/architecture/test_quality_gates.py::test_registered_exception_observation_inventory`](items/tests-architecture-test_quality_gates-py--test_registered_exception_observation_inventory-7386551234.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-249

合成の既知位置・原本で同一実行と共同床の登録・活性前の実Git互換を照合する。

- 前提　対象のコミットと検査方法を特定できる　旧版・新版の実互換検査器の独立証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 49、実装位置 18、SQL 0
- [`tests/architecture/test_compatibility_tools_guard.py::test_compatibility_tools_receipt_guard`](items/tests-architecture-test_compatibility_tools_guard-py--test_compatibility_tools_receipt_guard-2c37d47b2b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-250

選択・キー・寸法・本文位置の実ブラウザー観測を登録し、軸と値の取消・未確定入力による行列操作の拒否を照合する。

- 前提　対象のコミットと検査方法を特定できる　表計算のセル選択・行列・寸法
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 3、実装位置 46、SQL 0
- [`tests/test_native_grid.py::test_native_grid189_keyboard_axis_acceptance`](items/tests-test_native_grid-py--test_native_grid189_keyboard_axis_acceptance-e80e9fcd53.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-251

HTTP証跡の掲載範囲と業務観測の型を、実アプリから独立した入力で検査する。

- 前提　対象のコミットと検査方法を特定できる　契約証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 15、実装位置 9、SQL 0
- [`tests/architecture/test_http_evidence.py::test_http_trace_independent_scope`](items/tests-architecture-test_http_evidence-py--test_http_trace_independent_scope-5814449f94.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-252

部分強調の明示表示書式だけを保存し、公開版・引用・CSV/XLSXの型と原本を保持し、式や旧UIで誤解釈しない。

- 前提　対象のコミットと検査方法を特定できる　表計算の版・認可・永続化
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`notice`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 36、実装位置 266、SQL 29
- [`tests/test_native_spreadsheets.py::test_native_markdown_emphasis_http_contract`](items/tests-test_native_spreadsheets-py--test_native_markdown_emphasis_http_contract-9524e2864b.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-253

合成復元の実行CLIは確定した隔離先と同じソースの実測だけをファイルに封印する。

- 前提　対象のコミットと検査方法を特定できる　インフラ
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`access`、`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`index`、`notice`、`outbox`、`policy`、`rev`
- 実測　検査式 7、実装位置 144、SQL 32
- [`tests/architecture/test_infrastructure.py::test_recovery_cli_independent_record`](items/tests-architecture-test_infrastructure-py--test_recovery_cli_independent_record-4daf280adc.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-254

未指定の閲覧条件を保持した試行が実保存と一致し、進行中の公開・閲覧承認と別文書を混同しない。

- 前提　対象のコミットと検査方法を特定できる　並列承認・条件・合流
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}`、`POST /api/access-requests/{key}/votes`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/approval-preview`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`PUT /api/documents/{key}/settings`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`profile`、`rev`
- 実測　検査式 43、実装位置 141、SQL 38
- [`tests/test_approval_graph.py::test_graph_partial_settings_preview_matches_save`](items/tests-test_approval_graph-py--test_graph_partial_settings_preview_matches_save-cb52d79492.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-255

架空の位置明細は検査器の単体期待値。実Motoの実測合格を表さない。

- 前提　対象のコミットと検査方法を特定できる　実Moto合成経路の独立計測と封印
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 9、実装位置 7、SQL 0
- [`tests/architecture/test_synthetic_tools_guard.py::test_synthetic_tool_coverage_guard`](items/tests-architecture-test_synthetic_tools_guard-py--test_synthetic_tool_coverage_guard-d2faf4e407.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-256

全受入条件から案内・撮影元・操作名・実行計画・結果原本への対応を照合し、誤結合と未実行を拒否する。

- 前提　対象のコミットと検査方法を特定できる　操作案内・画像と受入条件の独立対応
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 20、実装位置 19、SQL 0
- [`tests/architecture/test_guide_associations_unit.py::test_full_guide_operation_and_result_binding`](items/tests-architecture-test_guide_associations_unit-py--test_full_guide_operation_and_result_binding-896f86985f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-257

設計生成の配布・直接依存・保護・容量を独立の既知入力と実正本の双方で確認する。

- 前提　対象のコミットと検査方法を特定できる　設計生成
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 12、実装位置 29、SQL 0
- [`tests/architecture/test_design_docs.py::test_design_source_independent_boundaries`](items/tests-architecture-test_design_docs-py--test_design_source_independent_boundaries-86f3b6c73e.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-258

共通Markdown・引用の原文対応、安全リンク、下書き保存応答の純境界を実表示文字と独立期待値で照合する。

- 前提　対象のコミットと検査方法を特定できる　表計算の選択変換・参照
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 62、実装位置 28、SQL 0
- [`tests/test_native_table_editor.py::test_editor_pure_render_and_response_contract`](items/tests-test_native_table_editor-py--test_editor_pure_render_and_response_contract-34b7b9a626.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-259

公開生成器の独立境界試験。各別検査器は既知入力に対する結果を返し、本物のG5成功とは区別する。

- 前提　対象のコミットと検査方法を特定できる　CIと要求対応
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 24、実装位置 25、SQL 0
- [`tests/architecture/test_verification.py::test_verify_orchestration_independent_inputs`](items/tests-architecture-test_verification-py--test_verify_orchestration_independent_inputs-6710f39a72.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-260

全方向の辺・色見本・連続描画・承認版の検査を登録し、保存辺の一意性と取消を独立に照合する。

- 前提　対象のコミットと検査方法を特定できる　表計算のセル選択・行列・寸法
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 2、実装位置 37、SQL 0
- [`tests/test_native_grid.py::test_native_border190_complete_edge_acceptance`](items/tests-test_native_grid-py--test_native_border190_complete_edge_acceptance-3c5ed034d5.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-261

フィルターの取り違え・通知実測欠損・実メールの混同・別版を拒否する。

- 前提　対象のコミットと検査方法を特定できる　合成障害配信検査器の独立証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 24、実装位置 13、SQL 0
- [`tests/architecture/test_failure_tools_guard.py::test_failure_tool_coverage_guard`](items/tests-architecture-test_failure_tools_guard-py--test_failure_tool_coverage_guard-574e009b14.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-262

閲覧権取消が頁・引用候補・本人通知の読取り中に確定した場合も最新の許可範囲に絞る。

- 前提　対象のコミットと検査方法を特定できる　単体・DB結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`access`、`access-history`、`audit`、`audit-trace`、`bulletin`、`doc`、`field`、`governance`、`group`、`inquiry`、`notice`、`outbox`、`policy`、`read-receipt`、`rev`
- 実測　検査式 21、実装位置 152、SQL 46
- [`tests/test_storage.py::test_grant_revocation_paged_and_message_handoff`](items/tests-test_storage-py--test_grant_revocation_paged_and_message_handoff-fcf7edeab0.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-264

正式の全体計測は独立単体・専用の未登録を拒否し、全生産元・成果物を必須検証へ接続する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 15、実装位置 18、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_registered_coverage_scope_is_required`](items/tests-architecture-test_expanded_unit88-py--test_registered_coverage_scope_is_required-ae97bde464.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-266

合成経路の入口権限・配備資材・索引起動を正本から照合し、実モック成功とは別に構成不一致を拒否する。

- 前提　対象のコミットと検査方法を特定できる　インフラ
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 10、実装位置 13、SQL 0
- [`tests/architecture/test_infrastructure.py::test_synthetic_entry_worker_binding`](items/tests-architecture-test_infrastructure-py--test_synthetic_entry_worker_binding-1dda5ab570.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-268

二幅の部分強調・同版・値と実PDFの照合、旧案内分母を保った独立stageを欠測・偽観測から守る。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 12、実装位置 2、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_native_emphasis_required_receipt`](items/tests-architecture-test_expanded_unit88-py--test_native_emphasis_required_receipt-becae43ab5.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-270

実出力ログの行ID・外側実行ID・時刻が対立した場合は別実行に結び付けず、正規原本・通知の再送識別子を維持する。

- 前提　対象のコミットと検査方法を特定できる　単体
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 17、実装位置 8、SQL 0
- [`tests/test_operations.py::test_incident_conflicting_origin_and_timestamp`](items/tests-test_operations-py--test_incident_conflicting_origin_and_timestamp-85b01fe026.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-272

実CPythonのパッケージimportと実行環境固有の分岐を同一正本で計測し、Wasmとは合算しない。

- 前提　対象のコミットと検査方法を特定できる　Wasm純処理ランナーの独立変換・位置証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 25、実装位置 0、SQL 0
- [`tests/architecture/test_pyodide_runner_unit.py::test_native_data_model_package_import_contract`](items/tests-architecture-test_pyodide_runner_unit-py--test_native_data_model_package_import_contract-8294cf837c.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### QA-274

Excelの宣言された値と書式部品だけを取り込み、部品不整合と不正保存で下書き・原本・公開版を変えない。

- 前提　対象のコミットと検査方法を特定できる　表ファイルの形式・容量・型変換・原本と版の保全
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`GET /api/documents/{key}/personal-draft`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/documents/{key}/personal-draft`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`personal-draft-file`、`policy`、`rev`
- 実測　検査式 25、実装位置 187、SQL 23
- [`tests/test_tabular_import_contract.py::test_tabular_import_declared_parts_and_preservation`](items/tests-test_tabular_import_contract-py--test_tabular_import_declared_parts_and_preservation-6ab1bc0d90.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-276

同じ版・試行でも別撮影の案内を混ぜず、producerダイジェスト表記差とHTTP断片の欠損を拒む。

- 前提　対象のコミットと検査方法を特定できる　画面Pythonの計測証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 10、実装位置 11、SQL 0
- [`tests/architecture/test_browser_python_trace.py::test_guide_capture_producer_boundary`](items/tests-architecture-test_browser_python_trace-py--test_guide_capture_producer_boundary-b0e4c30c6a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-278

出力不能の文字を事前に形式別に知らせ、他形式と修正後の正規値・原本を保つ。

- 前提　対象のコミットと検査方法を特定できる　公開表の出力・範囲・式・印刷と画像
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 18、実装位置 138、SQL 0
- [`tests/test_spreadsheet_export.py::test_spreadsheet_export_preflight_independent_formats`](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_preflight_independent_formats-b767920ae1.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-280

管理数式の明示取消・再計算と参照先を同じ正本で照合し、実ブラウザーの結合観測を登録する。

- 前提　対象のコミットと検査方法を特定できる　表計算のセル選択・行列・寸法
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 1、実装位置 155、SQL 0
- [`tests/test_native_grid.py::test_native_merge191_managed_formula`](items/tests-test_native_grid-py--test_native_merge191_managed_formula-999067bcb9.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-282

構築パスの独立記録・資源種別・実参照・厳密な計測分母を照合し、既定枠を実アカウント残量に置き換えない。

- 前提　対象のコミットと検査方法を特定できる　合成資源の上限・配布資材
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 39、実装位置 20、SQL 0
- [`tests/test_capacity.py::test_capacity_construct_reference_and_quota_binding`](items/tests-test_capacity-py--test_capacity_construct_reference_and_quota_binding-c7710f7a2d.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-284

中間と最終の承認票で同じ申請原本・派生証跡を検証し、破損時の票・公開・下書きを確定させない。

- 前提　対象のコミットと検査方法を特定できる　表計算の版・認可・永続化
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 26、実装位置 224、SQL 24
- [`tests/test_native_spreadsheets.py::test_native_each_approval_checks_fixed_submission[final]`](items/tests-test_native_spreadsheets-py--test_native_each_approval_checks_fixed_submission-final--2c038036d1.md)
- [`tests/test_native_spreadsheets.py::test_native_each_approval_checks_fixed_submission[intermediate]`](items/tests-test_native_spreadsheets-py--test_native_each_approval_checks_fixed_submission-intermediate--c2fcaed806.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-288

案内と撮影を別工程で実行しても、全HTTP・全遷移・全5工程を同じ版・試行・撮影原本からだけ結合する。

- 前提　対象のコミットと検査方法を特定できる　画面Pythonの計測証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 15、実装位置 44、SQL 0
- [`tests/architecture/test_browser_python_trace.py::test_guide_capture_rejoins_same_source`](items/tests-architecture-test_browser_python_trace-py--test_guide_capture_rejoins_same_source-bafd390dd5.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-292

紙面の実測高から手動・自動改ページ、結合・見出し・グラフを一つの計画で欠落なく確定する。

- 前提　対象のコミットと検査方法を特定できる　公開表の出力・範囲・式・印刷と画像
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 8、実装位置 3、SQL 0
- [`tests/test_spreadsheet_export.py::test_spreadsheet_export_physical_page_partition`](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_physical_page_partition-c10608fb17.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-294

現在の公開ポインタと版の所属・公開状態を照合し、異版と未承認の根拠を検索・回答・索引に混ぜない。

- 前提　対象のコミットと検査方法を特定できる　表計算の公開引用・索引・版と権限
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`notice`、`outbox`、`policy`、`rev`
- 実測　検査式 17、実装位置 238、SQL 30
- [`tests/test_native_evidence.py::test_native_citation_publication_binding`](items/tests-test_native_evidence-py--test_native_citation_publication_binding-ca0ebff676.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-296

文書一覧の他文書版混入と索引由来の本文偽引用を拒み、原本照合後の失効も確認する。

- 前提　対象のコミットと検査方法を特定できる　単体・DB結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/catalog`、`GET /api/documents`、`GET /api/documents/{key}`、`GET /api/messages`、`GET /api/notices`、`GET /api/shelf`、`POST /api/answers`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`POST /api/search`、`PUT /api/documents/{key}/settings`
- 論理種別　`audit`、`audit-trace`、`bulletin`、`doc`、`field`、`governance`、`group`、`hidden-view`、`index`、`notice`、`outbox`、`policy`、`read-receipt`、`rev`
- 実測　検査式 26、実装位置 140、SQL 43
- [`tests/test_storage.py::test_public_reference_and_indexed_citation_binding[index]`](items/tests-test_storage-py--test_public_reference_and_indexed_citation_binding-index--17368505e1.md)
- [`tests/test_storage.py::test_public_reference_and_indexed_citation_binding[listing]`](items/tests-test_storage-py--test_public_reference_and_indexed_citation_binding-listing--fca4632bf5.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-298

表・グラフ・ファイル取込だけで使う必須項目は本文の保存契約を変えず、誤入力を保持し該当欄へ戻す。

- 前提　対象のコミットと検査方法を特定できる　入力宣言・HTTP契約・試験根拠の台帳
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 16、実装位置 0、SQL 0
- [`tests/architecture/test_input_inventory.py::test_native_optional_tool_required_fields`](items/tests-architecture-test_input_inventory-py--test_native_optional_tool_required_fields-50741ebc3d.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### QA-302

全画面APIを応答項目・区間実通信・別保存先契約に結び付け、未実測を合格へ流用しない。

- 前提　対象のコミットと検査方法を特定できる　画面経路・実通信・確定行の証跡照合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 21、実装位置 20、SQL 0
- [`tests/architecture/test_screen_routes99.py::test_screen_route_complete_index`](items/tests-architecture-test_screen_routes99-py--test_screen_route_complete_index-f0b37915f9.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-304

全案内の登録観測点を実Nodeの分割工程で計測し、未実行範囲・別版・欠測・改変を区別する。

- 前提　対象のコミットと検査方法を特定できる　操作案内・画像と受入条件の独立対応
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 9、実装位置 31、SQL 0
- [`tests/architecture/test_guide_associations_unit.py::test_split_guide_range_evidence`](items/tests-architecture-test_guide_associations_unit-py--test_split_guide_range_evidence-a4adfcd126.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-306

表計算の条件付き入力と関数候補は操作に必要な項目を明示し、正本が拒む値を保持して該当項目へ戻す。

- 前提　対象のコミットと検査方法を特定できる　入力宣言・HTTP契約・試験根拠の台帳
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 29、実装位置 14、SQL 0
- [`tests/architecture/test_input_inventory.py::test_native_conditional_action_inputs`](items/tests-architecture-test_input_inventory-py--test_native_conditional_action_inputs-f83eb6c2f1.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-308

お気に入りと承認タスクの取得後に別要求で権限が失われた場合も旧主体への投影を返さない。

- 前提　対象のコミットと検査方法を特定できる　文書認可のモデル再生
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/access-requests`、`GET /api/shelf`、`POST /api/access-requests/{key}/revocation`、`POST /api/access-requests/{key}/votes`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/groups/{key}`、`PUT /api/shelf/{key}`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`favorite`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 13、実装位置 116、SQL 34
- [`tests/test_model_authorization.py::test_approval_and_shelf_current_authority_handoff[access-tasks]`](items/tests-test_model_authorization-py--test_approval_and_shelf_current_authority_handoff-access-tasks--1d805fdde0.md)
- [`tests/test_model_authorization.py::test_approval_and_shelf_current_authority_handoff[shelf]`](items/tests-test_model_authorization-py--test_approval_and_shelf_current_authority_handoff-shelf--bac9d0caa8.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-310

検査の相対・関数内importとfixtureの間接変更をPRに対応付け、歴史的未追跡を現況と混同しない。

- 前提　対象のコミットと検査方法を特定できる　要件・実装変更履歴
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 17、実装位置 19、SQL 0
- [`tests/architecture/test_history_impact.py::test_pr_dependency_change_and_current_history_scope`](items/tests-architecture-test_history_impact-py--test_pr_dependency_change_and_current_history_scope-b32cf600cf.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-312

タブを非表示にして消去した会話は遅れて届いた回答で復活せず、表示に戻ると操作終了後に再確認する。

- 前提　対象のコミットと検査方法を特定できる　画面と手順
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 3、実装位置 6、SQL 0
- [`tests/architecture/test_portal.py::test_reader_visibility_request_boundary`](items/tests-architecture-test_portal-py--test_reader_visibility_request_boundary-bf080e6884.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-314

本人情報の読取中停止、同じ世代の訂正、招待再送と訂正・停止の競合を確定行で区別する。

- 前提　対象のコミットと検査方法を特定できる　承認・認可結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`access`、`doc`、`governance`、`group`、`inquiry`、`org-audit`、`policy`、`profile`
- 実測　検査式 19、実装位置 50、SQL 16
- [`tests/test_governance.py::test_profile_read_and_parallel_invitation_boundary[edit-edit]`](items/tests-test_governance-py--test_profile_read_and_parallel_invitation_boundary-edit-edit--825615ab2e.md)
- [`tests/test_governance.py::test_profile_read_and_parallel_invitation_boundary[edit-invite]`](items/tests-test_governance-py--test_profile_read_and_parallel_invitation_boundary-edit-invite--c8d7ec4535.md)
- [`tests/test_governance.py::test_profile_read_and_parallel_invitation_boundary[invite-edit]`](items/tests-test_governance-py--test_profile_read_and_parallel_invitation_boundary-invite-edit--45aaece7ff.md)
- [`tests/test_governance.py::test_profile_read_and_parallel_invitation_boundary[invite-stop]`](items/tests-test_governance-py--test_profile_read_and_parallel_invitation_boundary-invite-stop--4104c93caf.md)
- [`tests/test_governance.py::test_profile_read_and_parallel_invitation_boundary[read-create]`](items/tests-test_governance-py--test_profile_read_and_parallel_invitation_boundary-read-create--30d809c1ab.md)
- [`tests/test_governance.py::test_profile_read_and_parallel_invitation_boundary[read-edit]`](items/tests-test_governance-py--test_profile_read_and_parallel_invitation_boundary-read-edit--e6285f33d7.md)
- [`tests/test_governance.py::test_profile_read_and_parallel_invitation_boundary[read-stop]`](items/tests-test_governance-py--test_profile_read_and_parallel_invitation_boundary-read-stop--498b5516b0.md)
- [`tests/test_governance.py::test_profile_read_and_parallel_invitation_boundary[stop-invite]`](items/tests-test_governance-py--test_profile_read_and_parallel_invitation_boundary-stop-invite--e1e6352b64.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-316

数式・検索・連続入力・別シート参照と損失同意は、実行時だけ必須にし、訂正する欄と入力原本を保持する。

- 前提　対象のコミットと検査方法を特定できる　入力宣言・HTTP契約・試験根拠の台帳
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 31、実装位置 6、SQL 0
- [`tests/architecture/test_input_inventory.py::test_native_grid_action_and_loss_inputs`](items/tests-architecture-test_input_inventory-py--test_native_grid_action_and_loss_inputs-cb1408d677.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-318

レビュー規程の承認・引用拒否/確定・同版判定再現・資格拒否の区間と確定行を欠測や誤更新から守る。

- 前提　対象のコミットと検査方法を特定できる　画面経路・実通信・確定行の証跡照合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 9、実装位置 4、SQL 0
- [`tests/architecture/test_screen_routes99.py::test_review_action_receipt`](items/tests-architecture-test_screen_routes99-py--test_review_action_receipt-865f0f3fdf.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-320

公開・閲覧の確定判断にはJSON真偽値だけを許し、型外の値で旧公開版・申請・監査を変更しない。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}`、`POST /api/access-requests/{key}/votes`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`PUT /api/documents/{key}/settings`
- 論理種別　`access`、`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 22、実装位置 123、SQL 22
- [`tests/test_http_contracts.py::test_decision_boolean_input_contract[approve-access]`](items/tests-test_http_contracts-py--test_decision_boolean_input_contract-approve-access--0e6bc69545.md)
- [`tests/test_http_contracts.py::test_decision_boolean_input_contract[approve-publication]`](items/tests-test_http_contracts-py--test_decision_boolean_input_contract-approve-publication--18eca81481.md)
- [`tests/test_http_contracts.py::test_decision_boolean_input_contract[return-access]`](items/tests-test_http_contracts-py--test_decision_boolean_input_contract-return-access--5cd8efc4d0.md)
- [`tests/test_http_contracts.py::test_decision_boolean_input_contract[return-publication]`](items/tests-test_http_contracts-py--test_decision_boolean_input_contract-return-publication--c7b75febc2.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-322

閲覧方式と規程への適合判定をJSON真偽値に限定し、誤入力で公開範囲や検査結果を変更しない。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}`、`GET /api/reviews/{key}`、`POST /api/documents`、`POST /api/documents/{key}/approval-preview`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`POST /api/rules`、`POST /api/rules/{key}/approve`、`POST /api/rules/{key}/reviews`、`PUT /api/documents/{key}/settings`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`profile`、`rev`、`review`、`rule`
- 実測　検査式 25、実装位置 112、SQL 24
- [`tests/test_http_contracts.py::test_reading_policy_and_fact_boolean_contract[create]`](items/tests-test_http_contracts-py--test_reading_policy_and_fact_boolean_contract-create--032e08fc3f.md)
- [`tests/test_http_contracts.py::test_reading_policy_and_fact_boolean_contract[preview]`](items/tests-test_http_contracts-py--test_reading_policy_and_fact_boolean_contract-preview--98d1746185.md)
- [`tests/test_http_contracts.py::test_reading_policy_and_fact_boolean_contract[review]`](items/tests-test_http_contracts-py--test_reading_policy_and_fact_boolean_contract-review--d320433f6e.md)
- [`tests/test_http_contracts.py::test_reading_policy_and_fact_boolean_contract[settings]`](items/tests-test_http_contracts-py--test_reading_policy_and_fact_boolean_contract-settings--c93ba53d13.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-326

表計算の支援技術・編集確定・列削除取消・実横移動を三幅ブラウザーの実導線へ固定する。

- 前提　対象のコミットと検査方法を特定できる　表計算のセル選択・行列・寸法
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 5、実装位置 0、SQL 0
- [`tests/test_native_grid.py::test_native_grid189_accessibility_scroll_acceptance`](items/tests-test_native_grid-py--test_native_grid189_accessibility_scroll_acceptance-a40d38a551.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### QA-328

直前版の原本・識別・派生証跡を失ったときは、本文だけの再編集で表を消失させず復旧後にのみ保存できる。

- 前提　対象のコミットと検査方法を特定できる　表計算の版・認可・永続化
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 21、実装位置 216、SQL 21
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[changed-derivation-pending-personal]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-changed-derivatio-8466c641ec.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[changed-derivation-pending-revision]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-changed-derivatio-b414e388b6.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[changed-derivation-published-personal]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-changed-derivatio-7ced1a5939.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[changed-derivation-published-revision]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-changed-derivatio-340b057e3d.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[empty-body-without-marker-pending-personal]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-empty-body-withou-0584eb04cb.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[empty-body-without-marker-pending-revision]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-empty-body-withou-45862f2e0f.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[empty-body-without-marker-published-personal]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-empty-body-withou-7224d9ea36.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[empty-body-without-marker-published-revision]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-empty-body-withou-c0496c2448.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[missing-markers-pending-personal]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-markers-p-091b5dc10c.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[missing-markers-pending-revision]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-markers-p-4a08d0969b.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[missing-markers-published-personal]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-markers-p-aeb36dd627.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[missing-markers-published-revision]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-markers-p-c2799bf2b2.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[missing-object-without-marker-pending-personal]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-object-wi-6ffedf83c5.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[missing-object-without-marker-pending-revision]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-object-wi-0cbb406163.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[missing-object-without-marker-published-personal]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-object-wi-514d936b5f.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[missing-object-without-marker-published-revision]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-object-wi-16b3c56d6f.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[missing-row-pending-personal]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-row-pendi-efacd515b5.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[missing-row-pending-revision]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-row-pendi-79605c7eb2.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[missing-row-published-personal]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-row-publi-75ceab622a.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[missing-row-published-revision]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-row-publi-26fffda3e6.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[missing-workbook-with-reference-pending-personal]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-workbook--f379bbdb40.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[missing-workbook-with-reference-pending-revision]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-workbook--d6cd2d60f1.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[missing-workbook-with-reference-published-personal]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-workbook--9c644fe7f1.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[missing-workbook-with-reference-published-revision]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-missing-workbook--39d67a6ce9.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[wrong-document-pending-personal]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-wrong-document-pe-aa2c2d5be5.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[wrong-document-pending-revision]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-wrong-document-pe-d17de84435.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[wrong-document-published-personal]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-wrong-document-pu-2d981acbcf.md)
- [`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary[wrong-document-published-revision]`](items/tests-test_native_spreadsheets-py--test_native_previous_revision_recovery_boundary-wrong-document-pu-a5ec013b89.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-330

シート名と行列数は操作別の項目へ誤りを戻し、未保存の表の取消を確認しない限り原本と編集中内容を保持する。

- 前提　対象のコミットと検査方法を特定できる　入力宣言・HTTP契約・試験根拠の台帳
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 21、実装位置 2、SQL 0
- [`tests/architecture/test_input_inventory.py::test_native_axis_sheet_and_discard_action_contract`](items/tests-architecture-test_input_inventory-py--test_native_axis_sheet_and_discard_action_contract-3bbec65c9a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-332

本人履歴から受付・再送・競合拒否・引継・回答・本人確認の区間と確定物理行を欠測や誤更新から守る。

- 前提　対象のコミットと検査方法を特定できる　画面経路・実通信・確定行の証跡照合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 11、実装位置 4、SQL 0
- [`tests/architecture/test_screen_routes99.py::test_inquiry_action_receipt`](items/tests-architecture-test_screen_routes99-py--test_inquiry_action_receipt-96cac1727f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-334

組織作成と入力拒否、閲覧集計・所属失効拒否、監査・公開通知を確定行と全通信の欠測から守る。

- 前提　対象のコミットと検査方法を特定できる　画面経路・実通信・確定行の証跡照合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 11、実装位置 4、SQL 0
- [`tests/architecture/test_screen_routes99.py::test_dashboard_action_receipt`](items/tests-architecture-test_screen_routes99-py--test_dashboard_action_receipt-767440e1a7.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-336

保存値と抽出・並べ替えの誤入力を業務拒否から区別し、既存正本で拒否した値と元版を保持する。

- 前提　対象のコミットと検査方法を特定できる　入力宣言・HTTP契約・試験根拠の台帳
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 34、実装位置 95、SQL 0
- [`tests/architecture/test_input_inventory.py::test_native_value_filter_and_sort_action_inputs`](items/tests-architecture-test_input_inventory-py--test_native_value_filter_and_sort_action_inputs-00f7542490.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-338

全画面APIの成功区間を正式集約で必須とし、契約と証跡の同時欠落・未タグの成功を拒否する。

- 前提　対象のコミットと検査方法を特定できる　画面経路・実通信・確定行の証跡照合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 8、実装位置 20、SQL 0
- [`tests/architecture/test_screen_routes99.py::test_screen_complete_gate`](items/tests-architecture-test_screen_routes99-py--test_screen_complete_gate-e4bfedb675.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-340

表や添付の原本だけが残った不完全な版は、本文・作業比較・履歴・添付とも部分返却せず復旧を求める。

- 前提　対象のコミットと検査方法を特定できる　表計算の版・認可・永続化
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`GET /api/documents/{key}/versions/{revision}`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/documents/{key}/settings`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 12、実装位置 221、SQL 18
- [`tests/test_native_spreadsheets.py::test_native_incomplete_revision_read_boundary[missing-heading]`](items/tests-test_native_spreadsheets-py--test_native_incomplete_revision_read_boundary-missing-heading--1f8eb30918.md)
- [`tests/test_native_spreadsheets.py::test_native_incomplete_revision_read_boundary[missing-sections]`](items/tests-test_native_spreadsheets-py--test_native_incomplete_revision_read_boundary-missing-sections--bb53051937.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-342

回答待ちに読み進めた原文の位置と次の質問を保ち、PCでは引用した文と回答を並べて読める。

- 前提　対象のコミットと検査方法を特定できる　画面と手順
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 7、実装位置 5、SQL 0
- [`tests/architecture/test_portal.py::test_reader_answer_preserves_reading_position`](items/tests-architecture-test_portal-py--test_reader_answer_preserves_reading_position-483801a604.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-344

実行環境の実import先で値・抽出・計算・集計・表示・拒否を同じ業務入力から独立観測する。

- 前提　対象のコミットと検査方法を特定できる　表計算の容量・性能母集団・保存再送
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 25、実装位置 129、SQL 0
- [`tests/test_native_capacity.py::test_native_data_model_business_routes`](items/tests-test_native_capacity-py--test_native_data_model_business_routes-6ba0cb4c82.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-346

旧168認可ケースの実属性取得元・物理行版・拒否時差分を受領し、欠落・付替え・過剰変更を拒否する。

- 前提　対象のコミットと検査方法を特定できる　純粋な業務規則と画面処理の境界・個別単体網羅率
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 3、実装位置 6、SQL 0
- [`tests/architecture/test_expanded_unit88.py::test_operations96_receipt_facts`](items/tests-architecture-test_expanded_unit88-py--test_operations96_receipt_facts-9a0d0fd479.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-348

全体・部署・プロジェクトの未知担当設定を公開・閲覧の両経路で拒否し、既存の進行中申請と原本を保持する。

- 前提　対象のコミットと検査方法を特定できる　並列承認・条件・合流
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}`、`POST /api/access-requests/{key}/votes`、`POST /api/documents`、`POST /api/documents/{key}/access-requests`、`POST /api/documents/{key}/revisions`、`POST /api/documents/{key}/votes`、`POST /api/groups`、`PUT /api/approval-policy`、`PUT /api/documents/{key}/settings`、`PUT /api/groups/{key}`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 20、実装位置 139、SQL 39
- [`tests/test_approval_graph.py::test_layered_unknown_assignee_preserves_pending[access_steps-department]`](items/tests-test_approval_graph-py--test_layered_unknown_assignee_preserves_pending-access_steps-departmen-2c47f6b833.md)
- [`tests/test_approval_graph.py::test_layered_unknown_assignee_preserves_pending[access_steps-policy]`](items/tests-test_approval_graph-py--test_layered_unknown_assignee_preserves_pending-access_steps-policy--e34c9832c2.md)
- [`tests/test_approval_graph.py::test_layered_unknown_assignee_preserves_pending[access_steps-project]`](items/tests-test_approval_graph-py--test_layered_unknown_assignee_preserves_pending-access_steps-project--bd857ccfcc.md)
- [`tests/test_approval_graph.py::test_layered_unknown_assignee_preserves_pending[steps-department]`](items/tests-test_approval_graph-py--test_layered_unknown_assignee_preserves_pending-steps-department--7ac85365ad.md)
- [`tests/test_approval_graph.py::test_layered_unknown_assignee_preserves_pending[steps-policy]`](items/tests-test_approval_graph-py--test_layered_unknown_assignee_preserves_pending-steps-policy--f910009abe.md)
- [`tests/test_approval_graph.py::test_layered_unknown_assignee_preserves_pending[steps-project]`](items/tests-test_approval_graph-py--test_layered_unknown_assignee_preserves_pending-steps-project--d29a45fb42.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-350

実保存した表のセル内改行・表示値・縦棒を同じMarkdown列に書き出し、旧版・未変換表・閲覧取消を維持する。

- 前提　対象のコミットと検査方法を特定できる　表計算の版・認可・永続化
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 31、実装位置 212、SQL 21
- [`tests/test_native_spreadsheets.py::test_native_spreadsheet_markdown_line_break_roundtrip`](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_markdown_line_break_roundtrip-3553b676e1.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-352

管理表の確認済削除だけを版に残し、他表・旧版・参照中グラフ・再試行・未許可操作を保護する。

- 前提　対象のコミットと検査方法を特定できる　表計算の版・認可・永続化
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 36、実装位置 270、SQL 21
- [`tests/test_native_spreadsheets.py::test_native_managed_table_explicit_removal[personal]`](items/tests-test_native_spreadsheets-py--test_native_managed_table_explicit_removal-personal--f10694e4cd.md)
- [`tests/test_native_spreadsheets.py::test_native_managed_table_explicit_removal[publication]`](items/tests-test_native_spreadsheets-py--test_native_managed_table_explicit_removal-publication--e87e7d9232.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-356

再質問で閲覧できなくなった引用を消し、表示中の文書への質問に別の版で回答しない。

- 前提　対象のコミットと検査方法を特定できる　画面と手順
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 4、実装位置 7、SQL 0
- [`tests/architecture/test_portal.py::test_reader_citation_reauthorization`](items/tests-architecture-test_portal-py--test_reader_citation_reauthorization-c384c7371e.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-358

罫線・色・集計・グラフ・印刷の入力誤りを対象欄に結び付け、訂正前の元値と公開版を変更しない。

- 前提　対象のコミットと検査方法を特定できる　入力宣言・HTTP契約・試験根拠の台帳
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 24、実装位置 171、SQL 0
- [`tests/architecture/test_input_inventory.py::test_native_style_chart_print_action_inputs`](items/tests-architecture-test_input_inventory-py--test_native_style_chart_print_action_inputs-4ca3125366.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-360

全変異の原本位置は実ソースで一意とし、複数の欠測や重複を全件報告して実行前に拒否する。

- 前提　対象のコミットと検査方法を特定できる　変異の実pytest実行・観測点の判定
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 11、実装位置 2、SQL 0
- [`tests/architecture/test_mutation_runner_unit.py::test_mutation_anchor_preflight`](items/tests-architecture-test_mutation_runner_unit-py--test_mutation_anchor_preflight-bbe16fbe9f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-362

製品の16msタイマーを実CPython loopで実行し、取消・順序・例外をWasm実UIとは独立に観測する。

- 前提　対象のコミットと検査方法を特定できる　Wasm純処理ランナーの独立変換・位置証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 4、実装位置 100、SQL 0
- [`tests/architecture/test_pyodide_runner_unit.py::test_native_cell_calculation_timer_contract`](items/tests-architecture-test_pyodide_runner_unit-py--test_native_cell_calculation_timer_contract-cf3fbe9a87.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-364

確認済み連絡先の外部照合後に本人行を読む途中で停止・訂正が確定しても、古い情報を返さない。

- 前提　対象のコミットと検査方法を特定できる　承認・認可結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`access`、`doc`、`governance`、`group`、`inquiry`、`org-audit`、`policy`、`profile`
- 実測　検査式 24、実装位置 49、SQL 16
- [`tests/test_governance.py::test_contact_profile_final_snapshot[edit]`](items/tests-test_governance-py--test_contact_profile_final_snapshot-edit--5fcd0b1044.md)
- [`tests/test_governance.py::test_contact_profile_final_snapshot[repeat-edit]`](items/tests-test_governance-py--test_contact_profile_final_snapshot-repeat-edit--27b5fc463f.md)
- [`tests/test_governance.py::test_contact_profile_final_snapshot[stop]`](items/tests-test_governance-py--test_contact_profile_final_snapshot-stop--5c4d7f50e1.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-366

JSON数値の整数だけで世代・版・引用節を指定でき、型違いの指定で確定行と原本を変えない。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}`、`GET /api/groups`、`GET /api/profile`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`POST /api/rules`、`POST /api/rules/{key}/approve`、`POST /api/rules/{key}/reviews`、`PUT /api/documents/{key}/personal-draft`、`PUT /api/groups/{key}`、`PUT /api/profile`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`profile`、`rev`、`review`、`rule`
- 実測　検査式 14、実装位置 115、SQL 30
- [`tests/test_http_contracts.py::test_integer_body_contract`](items/tests-test_http_contracts-py--test_integer_body_contract-d5f9bfdac3.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-368

全明暗の案内原画・赤枠は対象の外周に新たな不透明赤画素がある場合だけ採用し、別部位の変化・既存赤色・透明色・寸法不一致を拒否する。管理数式結合の4操作も両幅の実画像定義に結ぶ。

- 前提　対象のコミットと検査方法を特定できる　画面と手順
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 2、実装位置 4、SQL 0
- [`tests/architecture/test_portal.py::test_guide_target_red_pixels`](items/tests-architecture-test_portal-py--test_guide_target_red_pixels-b4c0eb9a85.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-370

同一行の二重更新と同じSQL文の追加実行を、既存登録への重複吸収として見逃さない。

- 前提　対象のコミットと検査方法を特定できる　単体・DB結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 8、実装位置 13、SQL 0
- [`tests/test_storage.py::test_storage_duplicate_call_sites`](items/tests-test_storage-py--test_storage_duplicate_call_sites-772c961bd8.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-372

障害の要求IDと業務相関IDを記録の有無で分け、旧配送識別子・調査時刻を維持し、出力条件の変更を検査する。

- 前提　対象のコミットと検査方法を特定できる　単体
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 18、実装位置 18、SQL 0
- [`tests/test_operations.py::test_incident_recorded_identifiers_only`](items/tests-test_operations-py--test_incident_recorded_identifiers_only-cada04e67f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-374

メニュー取得中の所属・管理権限・利用資格の取消を確定した後に旧属性を返さない。

- 前提　対象のコミットと検査方法を特定できる　単体・DB結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`access`、`doc`、`field`、`governance`、`group`、`inquiry`、`profile`
- 実測　検査式 18、実装位置 58、SQL 14
- [`tests/test_storage.py::test_group_menu_read_current_authorization[administrator]`](items/tests-test_storage-py--test_group_menu_read_current_authorization-administrator--7b04e5813c.md)
- [`tests/test_storage.py::test_group_menu_read_current_authorization[disabled]`](items/tests-test_storage-py--test_group_menu_read_current_authorization-disabled--b2ec853333.md)
- [`tests/test_storage.py::test_group_menu_read_current_authorization[membership]`](items/tests-test_storage-py--test_group_menu_read_current_authorization-membership--d63fbc13de.md)
- [`tests/test_storage.py::test_group_menu_read_current_authorization[visibility]`](items/tests-test_storage-py--test_group_menu_read_current_authorization-visibility--4969b8b410.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-376

入口の生成秘密値への参照と、設定不良時も認証入口で拒否する実HTTP境界を独立照合する。

- 前提　対象のコミットと検査方法を特定できる　インフラ
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`governance`
- 実測　検査式 22、実装位置 39、SQL 1
- [`tests/architecture/test_infrastructure.py::test_synthetic_origin_secret_binding`](items/tests-architecture-test_infrastructure-py--test_synthetic_origin_secret_binding-622ce1bc76.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-378

実資源種別ごとのタグ構造・項目を区別し、不正な形状やタグ非対応資源を管理済みとしない。

- 前提　対象のコミットと検査方法を特定できる　合成資源の上限・配布資材
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 10、実装位置 14、SQL 0
- [`tests/test_capacity.py::test_capacity_tag_shape`](items/tests-test_capacity-py--test_capacity_tag_shape-9b764094a3.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-382

長い日本語の横棒項目名を描画領域に収め、完全値・元明細・系列色を保持する。

- 前提　対象のコミットと検査方法を特定できる　グラフの系列・範囲・描画・版保存
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 12、実装位置 140、SQL 0
- [`tests/test_spreadsheet_chart.py::test_horizontal_chart_long_category_layout_and_export`](items/tests-test_spreadsheet_chart-py--test_horizontal_chart_long_category_layout_and_export-77908cd541.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-384

既存リンクは入れ子にせず、変更・拒否・取消・履歴・保存と公開同一性を実際の編集導線で照合する。

- 前提　対象のコミットと検査方法を特定できる　画面と手順
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 12、実装位置 5、SQL 0
- [`tests/architecture/test_portal.py::test_existing_writer_link_edit_contract`](items/tests-architecture-test_portal-py--test_existing_writer_link_edit_contract-1f574e9953.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-388

ページ取得の旧新比較と作業版・利用状況の同版証跡を必須化し、原標本・p95・計測漏れ・退行を拒否する。

- 前提　対象のコミットと検査方法を特定できる　設計生成
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 15、実装位置 8、SQL 0
- [`tests/architecture/test_design_docs.py::test_paging_receipts_are_required`](items/tests-architecture-test_design_docs-py--test_paging_receipts_are_required-3ccf27f342.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-390

配備対象の直接ログを拒み、型付き出力とツール・テスト・通常のファイル処理を区別する。

- 前提　対象のコミットと検査方法を特定できる　単体
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 12、実装位置 12、SQL 0
- [`tests/test_operations.py::test_lambda_untyped_log_source_boundary`](items/tests-test_operations-py--test_lambda_untyped_log_source_boundary-41294b02e5.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-392

旧添付とUnicode名の実取得・必須ヘッダー、版指定・閲覧失効時の原本不変を照合する。

- 前提　対象のコミットと検査方法を特定できる　HTTP契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 通信　`GET /api/documents/{key}/attachments/{name}`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`、`PUT /api/documents/{key}/settings`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 10、実装位置 107、SQL 17
- [`tests/test_http_contracts.py::test_openapi_attachment_header_contract`](items/tests-test_http_contracts-py--test_openapi_attachment_header_contract-c73eda92ef.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### QA-394

実公開OpenAPIの認証契約と入力訂正の実関数を独立観測し、要件影響の明示候補を保つ。

- 前提　対象のコミットと検査方法を特定できる　要件・実装変更履歴
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 12、実装位置 3、SQL 0
- [`tests/architecture/test_history_impact.py::test_observed_session_and_field_history_boundaries`](items/tests-architecture-test_history_impact-py--test_observed_session_and_field_history_boundaries-d53c8928d3.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-408

固定版の全OS依存を独立照合し、未導入の署名済み導入と実Chromium起動を必須にする。未知・欠落は成功にしない。

- 前提　対象のコミットと検査方法を特定できる　品質ゲート
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 34、実装位置 11、SQL 0
- [`tests/architecture/test_quality_gates.py::test_browser_dependency_preflight`](items/tests-architecture-test_quality_gates-py--test_browser_dependency_preflight-a548a341c9.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-409

既存表の実削除に必要な案内・撮影・保存結果を削除や誤リンクから守る。

- 前提　対象のコミットと検査方法を特定できる　操作案内・画像と受入条件の独立対応
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 3、実装位置 3、SQL 0
- [`tests/architecture/test_guide_associations_unit.py::test_managed_removal_guide_unit`](items/tests-architecture-test_guide_associations_unit-py--test_managed_removal_guide_unit-a27567c2ca.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-411

数値の連続変更と取り消しで、式・参照先・集計・グラフが全件計算に一致し、保護と計算上限を守る。

- 前提　対象のコミットと検査方法を特定できる　表計算の容量・性能母集団・保存再送
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 25、実装位置 121、SQL 0
- [`tests/test_native_capacity.py::test_native_capacity_incremental_edits`](items/tests-test_native_capacity-py--test_native_capacity_incremental_edits-96e11f7385.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-413

並列承認・表計算の独立合成HTTP観測を版・試行・利用者・実結果に拘束し、旧証跡や本番への転用を拒否する。

- 前提　対象のコミットと検査方法を特定できる　並列承認・表計算の合成機能別証跡契約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 8、実装位置 241、SQL 24
- [`tests/architecture/test_feature_receipt_contract.py::test_feature_receipt_contract[False-False]`](items/tests-architecture-test_feature_receipt_contract-py--test_feature_receipt_contract-False-False--b4fde952ba.md)
- [`tests/architecture/test_feature_receipt_contract.py::test_feature_receipt_contract[False-True]`](items/tests-architecture-test_feature_receipt_contract-py--test_feature_receipt_contract-False-True--0cfc9a7f32.md)
- [`tests/architecture/test_feature_receipt_contract.py::test_feature_receipt_contract[True-False]`](items/tests-architecture-test_feature_receipt_contract-py--test_feature_receipt_contract-True-False--75fad97eef.md)
- [`tests/architecture/test_feature_receipt_contract.py::test_feature_receipt_contract[True-True]`](items/tests-architecture-test_feature_receipt_contract-py--test_feature_receipt_contract-True-True--34415896cb.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-416

片付け対象全件の不整合・版一覧異常・DB操作失敗は外部削除0、部分削除とcommit失敗は未完として残し、同一主体の再実行で残分だけを消す。

- 前提　対象のコミットと検査方法を特定できる　単体・DB結合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 入口　`packages.backend.src.verification_cleanup.handler`
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`group`、`index`、`notice`、`outbox`、`rev`
- 実測　検査式 40、実装位置 17、SQL 37
- [`tests/test_storage.py::test_cleanup_preflight_and_restart`](items/tests-test_storage-py--test_cleanup_preflight_and_restart-469888f799.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-428

開発者は分割した全導線の通信・原画・赤枠と実行範囲を同じ版と試行で漏れなく照合できる。

- 前提　対象のコミットと検査方法を特定できる　分割撮影の全量照合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 37、実装位置 24、SQL 0
- [`tests/architecture/test_portal_shards.py::test_portal_shards`](items/tests-architecture-test_portal_shards-py--test_portal_shards-4e11fbcb3e.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-511

検証担当者は主張から検査式・実通信・SQL・移行・変異・モデルを逆引きし、古い試行や未実行を拒否できる。

- 前提　対象のコミットと検査方法を特定できる　主張と検証義務の対応
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 29、実装位置 20、SQL 0
- [`tests/architecture/test_obligations.py::test_obligation_graph`](items/tests-architecture-test_obligations-py--test_obligation_graph-10ae3c9602.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-512

検証担当者はテスト本体の関数・SQL発行と保存操作をケース単位で観測し、引数や別ケースの混入を防げる。

- 前提　対象のコミットと検査方法を特定できる　主張と検証義務の対応
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`audit`、`outbox`、`profile`
- 実測　検査式 28、実装位置 30、SQL 6
- [`tests/architecture/test_obligations.py::test_obligation_runtime`](items/tests-architecture-test_obligations-py--test_obligation_runtime-ce295931cb.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-513

開発者は全入口、物理スキーマと収集ケースから主張の適用範囲を照合し、仮定のすり替えや検査式の削除を検出できる。

- 前提　対象のコミットと検査方法を特定できる　主張と検証義務の対応
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 36、実装位置 40、SQL 0
- [`tests/architecture/test_obligations.py::test_obligation_scope`](items/tests-architecture-test_obligations-py--test_obligation_scope-e3f1feb8ec.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-514

設計者は承認・取消・所属・版の有限領域で許可と拒否の証人、矛盾、未分類、空虚な規則を区別できる。

- 前提　対象のコミットと検査方法を特定できる　判定表・業務例の独立性
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 15、実装位置 8、SQL 0
- [`tests/architecture/test_decision_space.py::test_decision_space`](items/tests-architecture-test_decision_space-py--test_decision_space-dbe5ef1f3e.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-515

検証者は共通の誤りと片側だけの誤りを判別し、実測の転記・副作用確認の削除・常成功への置換を拒否できる。

- 前提　対象のコミットと検査方法を特定できる　判定表・業務例の独立性
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 17、実装位置 14、SQL 0
- [`tests/architecture/test_decision_space.py::test_decision_examples`](items/tests-architecture-test_decision_space-py--test_decision_examples-fdfdfaa3f0.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-516

検証者は許可と拒否の全有限入力について実際の承認、取消、版と保存結果・送信待ちを独立の業務例と照合できる。

- 前提　対象のコミットと検査方法を特定できる　業務例と実装の再生
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`org-audit`、`outbox`、`policy`、`profile`、`rev`
- 実測　検査式 8、実装位置 105、SQL 26
- [`tests/test_business_decisions.py::test_business_decisions[grant]`](items/tests-test_business_decisions-py--test_business_decisions-grant--3984619ed9.md)
- [`tests/test_business_decisions.py::test_business_decisions[publish]`](items/tests-test_business_decisions-py--test_business_decisions-publish--0a2d9e9b78.md)
- [`tests/test_business_decisions.py::test_business_decisions[read]`](items/tests-test_business_decisions-py--test_business_decisions-read--753bdf86ce.md)
- [`tests/test_business_decisions.py::test_business_decisions[retire]`](items/tests-test_business_decisions-py--test_business_decisions-retire--2b89d8f6da.md)
- [`tests/test_business_decisions.py::test_business_decisions[revise]`](items/tests-test_business_decisions-py--test_business_decisions-revise--1c59e8f796.md)
- [`tests/test_business_decisions.py::test_business_decisions[revoke]`](items/tests-test_business_decisions-py--test_business_decisions-revoke--d73db2feee.md)
- [`tests/test_business_decisions.py::test_business_decisions[sheet]`](items/tests-test_business_decisions-py--test_business_decisions-sheet--0537daf37c.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-517

検証者はIDと版の所属、必須項目と型、NULL、参照先、削除済み添付枠への書き戻しを検査できる。

- 前提　対象のコミットと検査方法を特定できる　保存項目と操作別CRUD
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 10、実装位置 4、SQL 0
- [`tests/architecture/test_operation_contract.py::test_record_fields`](items/tests-architecture-test_operation_contract-py--test_record_fields-cdc3aba0c4.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-518

検証者は実SQLiteの読取列と保存内容、返却の過剰や欠落、別経路の代用、禁止された同値更新を検出できる。

- 前提　対象のコミットと検査方法を特定できる　保存項目と操作別CRUD
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`governance`、`profile`
- 実測　検査式 18、実装位置 28、SQL 4
- [`tests/architecture/test_operation_contract.py::test_operation_contract`](items/tests-architecture-test_operation_contract-py--test_operation_contract-7321c6d34f.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-519

受入担当者はHTTP・キュー・再送と全配備入口に必須・許可・禁止を割り当て、欠測や余分な読書きを区別できる。

- 前提　対象のコミットと検査方法を特定できる　保存項目と操作別CRUD
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 14、実装位置 9、SQL 0
- [`tests/architecture/test_operation_contract.py::test_operation_report`](items/tests-architecture-test_operation_contract-py--test_operation_report-c40364d7d8.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-520

永続化担当者は同じ種別とIDを重複登録できず、別種別の同一IDを維持する。

- 前提　対象のコミットと検査方法を特定できる　SQL・移行の単独欠陥
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 変異　`[sql-primary-key] 同じ種別とIDの重複を拒否する`
- 実測　検査式 1、実装位置 3、SQL 0
- [`tests/test_sql_defects.py::test_sql_primary_key`](items/tests-test_sql_defects-py--test_sql_primary_key-f85bf7a195.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-521

永続化担当者は内容がNULLの行を確定できない。

- 前提　対象のコミットと検査方法を特定できる　SQL・移行の単独欠陥
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 変異　`[sql-not-null] 内容のNULLを拒否する`
- 実測　検査式 1、実装位置 3、SQL 0
- [`tests/test_sql_defects.py::test_sql_payload_not_null`](items/tests-test_sql_defects-py--test_sql_payload_not_null-c00a288635.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-522

同じ物理版を読んだ後発の接続は先発の確定行を上書きできない。

- 前提　対象のコミットと検査方法を特定できる　SQL・移行の単独欠陥
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`doc`
- 変異　`[sql-stale] 旧物理版の上書きを拒否する`
- 実測　検査式 1、実装位置 7、SQL 2
- [`tests/test_sql_defects.py::test_sql_stale_version`](items/tests-test_sql_defects-py--test_sql_stale_version-f0b5bbce12.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-523

保存者は内容更新と同時に対象行の物理版だけを一つ進める。

- 前提　対象のコミットと検査方法を特定できる　SQL・移行の単独欠陥
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`doc`
- 変異　`[sql-version] 更新した行の物理版を進める`
- 実測　検査式 1、実装位置 7、SQL 2
- [`tests/test_sql_defects.py::test_sql_next_version`](items/tests-test_sql_defects-py--test_sql_next_version-65145c8c36.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-524

利用者は同じIDの文書と個人情報を取り違えない。

- 前提　対象のコミットと検査方法を特定できる　SQL・移行の単独欠陥
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`profile`
- 変異　`[sql-kind] 種別の違う同一IDを返さない`
- 実測　検査式 1、実装位置 6、SQL 1
- [`tests/test_sql_defects.py::test_sql_record_kind`](items/tests-test_sql_defects-py--test_sql_record_kind-f9a809ec70.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-525

一覧を読む人は現在所属しない公開先の文書をページに含めない。

- 前提　対象のコミットと検査方法を特定できる　SQL・移行の単独欠陥
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`doc`
- 変異　`[sql-audience] 未所属の文書を一覧から除く`
- 実測　検査式 1、実装位置 5、SQL 1
- [`tests/test_sql_defects.py::test_sql_audience`](items/tests-test_sql_defects-py--test_sql_audience-6774b69c37.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-526

処理が途中で止まれば削除済みの行も他の接続から元のまま見える。

- 前提　対象のコミットと検査方法を特定できる　SQL・移行の単独欠陥
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`profile`
- 変異　`[sql-rollback] 未確定の削除を取り消す`
- 実測　検査式 1、実装位置 5、SQL 1
- [`tests/test_sql_defects.py::test_sql_rollback`](items/tests-test_sql_defects-py--test_sql_rollback-ec52bb3417.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-527

移行担当者は閲覧世代補填の直後に停止しても旧形式のまま再開できる。

- 前提　対象のコミットと検査方法を特定できる　SQL・移行の単独欠陥
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 変異　`[sql-partial] 移行途中の補填を確定しない`
- 実測　検査式 1、実装位置 1、SQL 0
- [`tests/test_sql_defects.py::test_sql_migration_rollback`](items/tests-test_sql_defects-py--test_sql_migration_rollback-0d8571badb.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-528

旧文書の閲覧世代だけを既存の読み取り規則の初期値で補う。

- 前提　対象のコミットと検査方法を特定できる　SQL・移行の単独欠陥
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 変異　`[sql-default] 不在の閲覧世代をゼロに補う`
- 実測　検査式 1、実装位置 1、SQL 0
- [`tests/test_sql_defects.py::test_sql_epoch_default`](items/tests-test_sql_defects-py--test_sql_epoch_default-33256c6215.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-529

移行担当者は既存の閲覧世代と文書以外の行を一切書き換えない。

- 前提　対象のコミットと検査方法を特定できる　SQL・移行の単独欠陥
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 変異　`[sql-overwrite] 既存の閲覧世代を上書きしない`
- 実測　検査式 1、実装位置 1、SQL 0
- [`tests/test_sql_defects.py::test_sql_epoch_preserved`](items/tests-test_sql_defects-py--test_sql_epoch_preserved-6e3a924e20.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-530

検証担当者はSQLの単独欠陥を狙った検査式と確定行で判定し、別の失敗や未判定を除く。

- 前提　対象のコミットと検査方法を特定できる　SQLの変異と補填実験
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 22、実装位置 9、SQL 0
- [`tests/architecture/test_sql_mutations.py::test_sql_mutation_evidence`](items/tests-architecture-test_sql_mutations-py--test_sql_mutation_evidence-7983e3e362.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-531

検証担当者は補填と版記録の前後を観測し、未知の読取形式には更新をかけない。

- 前提　対象のコミットと検査方法を特定できる　SQLの変異と補填実験
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 8、実装位置 1、SQL 0
- [`tests/architecture/test_sql_mutations.py::test_migration_lab`](items/tests-architecture-test_sql_mutations-py--test_migration_lab-e76caa4797.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-532

検証者は到達できるすべての連続二遷移を最短の初期化列で再生し、各段階の確定行と照合できる。

- 前提　対象のコミットと検査方法を特定できる　到達遷移と生成した回帰
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`access`、`access-history`、`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`profile`、`rev`
- 実測　検査式 2、実装位置 91、SQL 26
- [`tests/test_spec_paths.py::test_transition_pairs`](items/tests-test_spec_paths-py--test_transition_pairs-530f744912.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-533

開発者は判定の境界と取消の列を欠測させ、同じ入力から生成した二つの回帰を実際に実行できる。

- 前提　対象のコミットと検査方法を特定できる　到達遷移と生成した回帰
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 7、実装位置 16、SQL 0
- [`tests/test_spec_paths.py::test_generated_regressions`](items/tests-test_spec_paths-py--test_generated_regressions-d672667c74.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-534

開発者は正常系の水増しや境界の一致、独立条件、連続二遷移、検査式の欠測を拒否できる。

- 前提　対象のコミットと検査方法を特定できる　仕様の網羅と反例の縮退
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 23、実装位置 23、SQL 0
- [`tests/architecture/test_spec_coverage.py::test_spec_coverage`](items/tests-architecture-test_spec_coverage-py--test_spec_coverage-3cf8af526b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-535

検証者は違反の種類を保つ最小入力と最短の操作部分列を求め、再現不能・未決・変異を区別する。

- 前提　対象のコミットと検査方法を特定できる　仕様の網羅と反例の縮退
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 8、実装位置 4、SQL 0
- [`tests/architecture/test_spec_coverage.py::test_counterexample_reduction`](items/tests-architecture-test_spec_coverage-py--test_counterexample_reduction-26cb679735.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-536

業務担当者は双方の確定順で管理者、承認、失効、返却、再配信の同期点と対象外データの不変を確認できる。

- 前提　対象のコミットと検査方法を特定できる　競合順と再送・応答消失
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`governance`、`group`、`index`、`inquiry`、`notice`、`org-audit`、`outbox`、`policy`、`profile`、`rev`、`rule`
- 実測　検査式 3、実装位置 119、SQL 38
- [`tests/test_conflict_schedules.py::test_conflict_orders[admin-0]`](items/tests-test_conflict_schedules-py--test_conflict_orders-admin-0--156c826a01.md)
- [`tests/test_conflict_schedules.py::test_conflict_orders[admin-1]`](items/tests-test_conflict_schedules-py--test_conflict_orders-admin-1--ff41fc3728.md)
- [`tests/test_conflict_schedules.py::test_conflict_orders[epoch-0]`](items/tests-test_conflict_schedules-py--test_conflict_orders-epoch-0--c2d7b34e47.md)
- [`tests/test_conflict_schedules.py::test_conflict_orders[epoch-1]`](items/tests-test_conflict_schedules-py--test_conflict_orders-epoch-1--1aba0fbeca.md)
- [`tests/test_conflict_schedules.py::test_conflict_orders[grant-0]`](items/tests-test_conflict_schedules-py--test_conflict_orders-grant-0--d953a0503c.md)
- [`tests/test_conflict_schedules.py::test_conflict_orders[grant-1]`](items/tests-test_conflict_schedules-py--test_conflict_orders-grant-1--af19a05427.md)
- [`tests/test_conflict_schedules.py::test_conflict_orders[move-0]`](items/tests-test_conflict_schedules-py--test_conflict_orders-move-0--dd74eed035.md)
- [`tests/test_conflict_schedules.py::test_conflict_orders[move-1]`](items/tests-test_conflict_schedules-py--test_conflict_orders-move-1--7afa6bbc7f.md)
- [`tests/test_conflict_schedules.py::test_conflict_orders[publish-0]`](items/tests-test_conflict_schedules-py--test_conflict_orders-publish-0--6a139b90c0.md)
- [`tests/test_conflict_schedules.py::test_conflict_orders[publish-1]`](items/tests-test_conflict_schedules-py--test_conflict_orders-publish-1--54d187d199.md)
- [`tests/test_conflict_schedules.py::test_conflict_orders[quote-0]`](items/tests-test_conflict_schedules-py--test_conflict_orders-quote-0--c190dab707.md)
- [`tests/test_conflict_schedules.py::test_conflict_orders[quote-1]`](items/tests-test_conflict_schedules-py--test_conflict_orders-quote-1--b9b4ee93f6.md)
- [`tests/test_conflict_schedules.py::test_conflict_orders[search-0]`](items/tests-test_conflict_schedules-py--test_conflict_orders-search-0--4860fc3b0a.md)
- [`tests/test_conflict_schedules.py::test_conflict_orders[search-1]`](items/tests-test_conflict_schedules-py--test_conflict_orders-search-1--c7a7dd8a13.md)
- [`tests/test_conflict_schedules.py::test_conflict_orders[worker-0]`](items/tests-test_conflict_schedules-py--test_conflict_orders-worker-0--a1c84e8de4.md)
- [`tests/test_conflict_schedules.py::test_conflict_orders[worker-1]`](items/tests-test_conflict_schedules-py--test_conflict_orders-worker-1--0f616c047d.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-537

決定者は承認確定後に応答が届かなくても同じ内容の再送で監査・通知・世代を増やさない。

- 前提　対象のコミットと検査方法を特定できる　競合順と再送・応答消失
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`access`、`audit`、`audit-trace`、`doc`、`governance`、`group`、`outbox`、`policy`、`profile`、`rev`
- 実測　検査式 4、実装位置 71、SQL 20
- [`tests/test_conflict_schedules.py::test_response_loss[grant]`](items/tests-test_conflict_schedules-py--test_response_loss-grant--0cb9c41f0b.md)
- [`tests/test_conflict_schedules.py::test_response_loss[publish]`](items/tests-test_conflict_schedules-py--test_response_loss-publish--939b602da6.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-538

運用者は模擬SQLSTATE競合の取消と、送信後の応答消失で重複し得る外部配送を区別できる。

- 前提　対象のコミットと検査方法を特定できる　競合順と再送・応答消失
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`access`、`doc`、`governance`、`group`、`outbox`、`profile`、`rev`
- 実測　検査式 6、実装位置 17、SQL 10
- [`tests/test_conflict_schedules.py::test_external_boundary`](items/tests-test_conflict_schedules-py--test_external_boundary-00d767a130.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-539

検証担当者は古い判定による許可、競合成功、二重履歴、同期点の欠測、過剰再送と応答消失の誤分類を拒否する。

- 前提　対象のコミットと検査方法を特定できる　競合実験の証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 20、実装位置 9、SQL 0
- [`tests/architecture/test_conflict_schedule.py::test_schedule_integrity`](items/tests-architecture-test_conflict_schedule-py--test_schedule_integrity-a5c0443d34.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-540

管理担当者は現行のDDLと権限文の前後で停止しても別接続で再開し、元の全行と権限を保持できる。

- 前提　対象のコミットと検査方法を特定できる　停止再開と旧新アプリ
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 8、実装位置 1、SQL 0
- [`tests/test_migration_resumption.py::test_ddl_resumption`](items/tests-test_migration_resumption-py--test_ddl_resumption-0eddafeb20.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-541

二重起動で先発と後発が利用ロール未作成を観測しても、重複を失敗として再実行し、補填も一度に保つ。

- 前提　対象のコミットと検査方法を特定できる　停止再開と旧新アプリ
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 8、実装位置 2、SQL 0
- [`tests/test_migration_resumption.py::test_double_migration`](items/tests-test_migration_resumption-py--test_double_migration-d60debd7e0.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-542

移行担当者は未補填だけを更新し、全停止位置で補填と版が同時に確定するか旧形式に戻ることを確認できる。

- 前提　対象のコミットと検査方法を特定できる　停止再開と旧新アプリ
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 10、実装位置 1、SQL 0
- [`tests/test_migration_resumption.py::test_format_resumption`](items/tests-test_migration_resumption-py--test_format_resumption-036a35a3bd.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-543

利用者は共同読取床と現行版で移行前後の本文と添付を読み、旧画面の再送、権限外の読取を拒否される。

- 前提　対象のコミットと検査方法を特定できる　停止再開と旧新アプリ
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 13、実装位置 6、SQL 0
- [`tests/test_migration_resumption.py::test_app_format_matrix`](items/tests-test_migration_resumption-py--test_app_format_matrix-d668fc6eda.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-544

運用担当者は停止・補填・再適用・旧画面再送・権限・共同床の欠落や差替えを検出し、実環境の未測定を区別できる。

- 前提　対象のコミットと検査方法を特定できる　移行実験の証跡
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 9、実装位置 6、SQL 0
- [`tests/architecture/test_migration_report.py::test_migration_report`](items/tests-architecture-test_migration_report-py--test_migration_report-01dcee8200.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-545

検証者は全モデルの到達数と探索完了を区別し、未登録・除外・未完走・不正な反例を拒否できる。

- 前提　対象のコミットと検査方法を特定できる　有限モデルの探索完了・実行原本
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 形式対応　`tests/formal/access.qnt`、`tests/formal/admin.qnt`、`tests/formal/approval_graph.qnt`、`tests/formal/approval_graph_layers.qnt`、`tests/formal/decision_race.qnt`、`tests/formal/document_authorization.qnt`、`tests/formal/publication.qnt`、`tests/formal/storage_governance.qnt`、`tests/formal/storage_records.qnt`、`tests/formal/suspension.qnt`
- 実測　検査式 11、実装位置 3、SQL 0
- [`tests/architecture/test_finite_check.py::test_finite_inventory`](items/tests-architecture-test_finite_check-py--test_finite_inventory-20e71bca83.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-546

利用者は生成途中のITFによる期待値の改変、名前や操作の入替え、状態欠落を検出できる。

- 前提　対象のコミットと検査方法を特定できる　有限モデルの探索完了・実行原本
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 7、実装位置 5、SQL 0
- [`tests/architecture/test_finite_check.py::test_finite_named_traces`](items/tests-architecture-test_finite_check-py--test_finite_named_traces-18e9895737.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-547

検証者は実行版、試行、コマンド、型検査、ログ、名前付き実行と実装の確定順を再照合できる。

- 前提　対象のコミットと検査方法を特定できる　有限モデルの探索完了・実行原本
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 10、実装位置 21、SQL 0
- [`tests/architecture/test_finite_check.py::test_finite_producer`](items/tests-architecture-test_finite_check-py--test_finite_producer-70c29b5c0a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-548

検証者は名前付きの閲覧、公開、競合操作を別DBで確定し、Quintの各段階と独立例に照合できる。

- 前提　対象のコミットと検査方法を特定できる　名前付きモデル実行と確定行
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`access`、`access-history`、`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`profile`、`rev`
- 形式対応　`packages/tools/ci/finite_traces.py`、`tests/formal/access.qnt`、`tests/formal/decision_race.qnt`、`tests/formal/publication.qnt`
- 実測　検査式 3、実装位置 92、SQL 25
- [`tests/test_finite_replay.py::test_quint_trace_replay`](items/tests-test_finite_replay-py--test_quint_trace_replay-cc61489e44.md)
- 範囲外　この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-549

審査者は比較元の型や遷移の差替え、結論を前提にする改変、証明の省略を拒否できる。

- 前提　対象のコミットと検査方法を特定できる　業務定理の信頼基点と独立再検査
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 形式対応　`tests/formal/proofs/Contracts.lean`、`tests/formal/proofs/SqlSpec.lean`
- 実測　検査式 9、実装位置 4、SQL 0
- [`tests/architecture/test_lean_proofs.py::test_lean_floor`](items/tests-architecture-test_lean_proofs-py--test_lean_floor-67590334ce.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-550

検証者は公理、依存版、独立カーネル、型の負例の欠落・取違え・実行失敗を検出できる。

- 前提　対象のコミットと検査方法を特定できる　業務定理の信頼基点と独立再検査
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 形式対応　`tests/formal/proofs/Audit.lean`、`tests/formal/proofs/Proofs.lean`
- 実測　検査式 8、実装位置 11、SQL 0
- [`tests/architecture/test_lean_proofs.py::test_kernel_replay`](items/tests-architecture-test_lean_proofs-py--test_kernel_replay-4df8c9a9dd.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-551

審査者は同一SHAの命題・依存ログと実装照合を公開し、旧原本、異なる試行や未実測を拒否できる。

- 前提　対象のコミットと検査方法を特定できる　業務定理の信頼基点と独立再検査
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 形式対応　`packages/tools/ci/lean_proofs.py`
- 実測　検査式 5、実装位置 14、SQL 0
- [`tests/architecture/test_lean_proofs.py::test_proof_receipt`](items/tests-architecture-test_lean_proofs-py--test_proof_receipt-74673ae7d4.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-552

検証者は実SQLの物理キー、NULL、所属候補、重複、競合と拒否後の全行を独立例と照合できる。

- 前提　対象のコミットと検査方法を特定できる　SQLの抽象意味と実DB
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`doc`、`index`
- 形式対応　`packages/tools/testing/sql_replay.py`、`tests/formal/proofs/SqlSpec.lean`
- 実測　検査式 14、実装位置 28、SQL 9
- [`tests/architecture/test_sql_meaning.py::test_sql_projection`](items/tests-architecture-test_sql_meaning-py--test_sql_projection-3f5fc1193f.md)
- 範囲外　この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-553

検証者は実装だけ・変換器だけの条件削除、バインドの取違え、未知構文、旧スキーマを拒否できる。

- 前提　対象のコミットと検査方法を特定できる　SQLの抽象意味と実DB
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`doc`、`index`
- 形式対応　`packages/tools/testing/sql_meaning.py`、`tests/formal/proofs/SqlSpec.lean`
- 実測　検査式 12、実装位置 26、SQL 9
- [`tests/architecture/test_sql_meaning.py::test_sql_model_errors`](items/tests-architecture-test_sql_meaning-py--test_sql_model_errors-ccc41ed403.md)
- 範囲外　この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-554

審査者は証明した発行位置と未証明を区別し、旧SHA、誤った命題、未検査のSQLを公開前に拒否できる。

- 前提　対象のコミットと検査方法を特定できる　SQLの抽象意味と実DB
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 論理種別　`doc`、`index`
- 形式対応　`packages/tools/ci/sql_proofs.py`、`tests/formal/proofs/SqlSpec.lean`
- 実測　検査式 19、実装位置 48、SQL 9
- [`tests/architecture/test_sql_meaning.py::test_sql_proof_receipt`](items/tests-architecture-test_sql_meaning-py--test_sql_proof_receipt-b79439f971.md)
- 範囲外　この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-555

撮影担当者は隔離した新規合成環境でのみ素材を作成でき、禁止入力や異常の後に素材が残らない。

- 前提　対象のコミットと検査方法を特定できる　合成動画の素材・版と配布原本
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 24、実装位置 16、SQL 0
- [`tests/architecture/test_tutorial.py::test_tutorial_privacy`](items/tests-architecture-test_tutorial-py--test_tutorial_privacy-edbbd4d8a0.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-556

検証者は全手順の時刻、位置、原本、役割と同じ文書・申請世代・公開結果を独立して照合できる。

- 前提　対象のコミットと検査方法を特定できる　合成動画の素材・版と配布原本
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 11、実装位置 10、SQL 0
- [`tests/architecture/test_tutorial.py::test_tutorial_manifest`](items/tests-architecture-test_tutorial-py--test_tutorial_manifest-98fa23b3a3.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-557

閲覧者は同じ版で照合した二分岐の動画を取得でき、字幕のずれ・復号異常・別原本を検出できる。

- 前提　対象のコミットと検査方法を特定できる　合成動画の素材・版と配布原本
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 14、実装位置 24、SQL 0
- [`tests/architecture/test_tutorial.py::test_tutorial_decode`](items/tests-architecture-test_tutorial-py--test_tutorial_decode-39b236a36c.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-558

開発者は比較元の全規則と採否を確認し、適用規則の削除や理由・担当の置換を検出できる。

- 前提　対象のコミットと検査方法を特定できる　開発規則の適用範囲・実行・採否
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 12、実装位置 4、SQL 0
- [`tests/architecture/test_development.py::test_development_registry`](items/tests-architecture-test_development-py--test_development_registry-01ab132b9c.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-559

検査担当者は必須工程・追跡ファイルをたどり、実行の迂回や理由のない抑止を拒否できる。

- 前提　対象のコミットと検査方法を特定できる　開発規則の適用範囲・実行・採否
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 8、実装位置 11、SQL 0
- [`tests/architecture/test_development.py::test_development_scope`](items/tests-architecture-test_development-py--test_development_scope-a81776522e.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-560

検査担当者は規則と全開発検査・到達位置を相互にたどり、欠測や再生成との差異を検出できる。

- 前提　対象のコミットと検査方法を特定できる　開発規則の適用範囲・実行・採否
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 13、実装位置 55、SQL 0
- [`tests/architecture/test_development.py::test_development_evidence`](items/tests-architecture-test_development-py--test_development_evidence-65016838ef.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-561

開発者は配布する関数・モジュールの規模上限と旧実装の限定範囲を確認し、上限の緩和を拒否できる。

- 前提　対象のコミットと検査方法を特定できる　配布Pythonの規模・同期IO・例外・命名
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 10、実装位置 3、SQL 0
- [`tests/architecture/test_python_policy.py::test_delivery_limits`](items/tests-architecture-test_python_policy-py--test_delivery_limits-78313bca66.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-562

開発者は規約に合うHTTP処理と例外の報告を保ち、同期入出力・期限なし通信・空の例外処理・曖昧な命名を防げる。

- 前提　対象のコミットと検査方法を特定できる　配布Pythonの規模・同期IO・例外・命名
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 4、実装位置 12、SQL 0
- [`tests/architecture/test_python_policy.py::test_delivery_handlers`](items/tests-architecture-test_python_policy-py--test_delivery_handlers-924cbc815d.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-563

開発者は実際のビルド対象から規模を再測定し、配布漏れや理由を失った例外と読取契約の変更を検出できる。

- 前提　対象のコミットと検査方法を特定できる　配布Pythonの規模・同期IO・例外・命名
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 15、実装位置 24、SQL 0
- [`tests/architecture/test_python_policy.py::test_delivery_measurements`](items/tests-architecture-test_python_policy-py--test_delivery_measurements-ed365beba4.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-564

配布と開発の各領域を両方の型検査と追加規則で調べ、例外の追加とSDKの不一致を拒否する。

- 前提　対象のコミットと検査方法を特定できる　配布・開発の静的検査
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 29、実装位置 6、SQL 0
- [`tests/architecture/test_static_checks.py::test_static_areas`](items/tests-architecture-test_static_checks-py--test_static_areas-b4842ca8b9.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-565

検査器の実出力と診断位置を照合し、正常例の誤検出・対照の見逃し・対象欠落を拒否する。

- 前提　対象のコミットと検査方法を特定できる　配布・開発の静的検査
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 16、実装位置 10、SQL 0
- [`tests/architecture/test_static_checks.py::test_static_diagnostics`](items/tests-architecture-test_static_checks-py--test_static_diagnostics-80d642cdc0.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-566

同一実行・同一依存の診断だけを採用し、総数が同じ別欠陥や旧試行の差替えを拒否する。

- 前提　対象のコミットと検査方法を特定できる　配布・開発の静的検査
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 30、実装位置 24、SQL 0
- [`tests/architecture/test_static_checks.py::test_static_record`](items/tests-architecture-test_static_checks-py--test_static_record-5a9b338b94.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-567

並列承認と表計算の設定ごとに変更前と同じHTTP操作、認証拒否、公開・承認と本人・他部署の文書・添付の結果を維持する。

- 前提　対象のコミットと検査方法を特定できる　業務別受付と認可の境界
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 21、実装位置 2、SQL 0
- [`tests/architecture/layout/test_boundaries.py::test_layout_http[False-False]`](items/tests-architecture-layout-test_boundaries-py--test_layout_http-False-False--b89fad3d7d.md)
- [`tests/architecture/layout/test_boundaries.py::test_layout_http[False-True]`](items/tests-architecture-layout-test_boundaries-py--test_layout_http-False-True--61ea6c84df.md)
- [`tests/architecture/layout/test_boundaries.py::test_layout_http[True-False]`](items/tests-architecture-layout-test_boundaries-py--test_layout_http-True-False--361c4b5185.md)
- [`tests/architecture/layout/test_boundaries.py::test_layout_http[True-True]`](items/tests-architecture-layout-test_boundaries-py--test_layout_http-True-True--3c7a678227.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-568

全HTTP登録を実入口・依存・履歴と突合し、未追跡の登録や受付内のファイル同期操作を見逃さない。

- 前提　対象のコミットと検査方法を特定できる　業務別受付と認可の境界
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 9、実装位置 32、SQL 0
- [`tests/architecture/layout/test_boundaries.py::test_layout_routes`](items/tests-architecture-layout-test_boundaries-py--test_layout_routes-1282916819.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-569

検索候補を返す前に版と節の内容を照合し、再読込後の失効や索引の別版混入を除く。

- 前提　対象のコミットと検査方法を特定できる　業務別受付と認可の境界
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 10、実装位置 4、SQL 0
- [`tests/architecture/layout/test_boundaries.py::test_indexed_citations`](items/tests-architecture-layout-test_boundaries-py--test_indexed_citations-4c37e391b0.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-570

実配布先と同じ階層で全画面の読込みを照合し、旧配置・不足・逆依存・循環・非公開名への越境を拒否する。

- 前提　対象のコミットと検査方法を特定できる　業務別受付と認可の境界
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 12、実装位置 17、SQL 0
- [`tests/architecture/layout/test_boundaries.py::test_layout_browser`](items/tests-architecture-layout-test_boundaries-py--test_layout_browser-100a0681bb.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-571

閲覧許可を失った引用が一つあれば回答全体を外し、許可が続く別回答と新しい要求を残す。

- 前提　対象のコミットと検査方法を特定できる　閲覧資格の変更と回答の表示状態
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 7、実装位置 5、SQL 0
- [`packages/frontend/tests/test_reader_state.py::test_reader_state_scope`](items/packages-frontend-tests-test_reader_state-py--test_reader_state_scope-0fb326c8b5.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-572

開発者は目的・名前のないボタン、危険操作の誤分類と、編集専用の例外を汎用画面に追加する変更を検出できる。

- 前提　対象のコミットと検査方法を特定できる　共通部品の操作目的とデザイン制約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 9、実装位置 9、SQL 0
- [`tests/architecture/test_ui_controls.py::test_ui_control_contract`](items/tests-architecture-test_ui_controls-py--test_ui_control_contract-3dd471b730.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-573

開発者は共通の一覧、余白、フォーカス、危険操作の適用漏れと、重ね順や色を直接指定した画面を拒否できる。

- 前提　対象のコミットと検査方法を特定できる　共通部品の操作目的とデザイン制約
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 5、実装位置 2、SQL 0
- [`tests/architecture/test_ui_controls.py::test_ui_control_styles`](items/tests-architecture-test_ui_controls-py--test_ui_control_styles-e53ba2918e.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-574

閲覧・実行・危険な変更は名前と役割を失わず、許可された選択肢だけを本来のボタンとして描画する。

- 前提　対象のコミットと検査方法を特定できる　操作意図と描画属性
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 12、実装位置 10、SQL 0
- [`packages/frontend/tests/test_controls.py::test_control_attributes`](items/packages-frontend-tests-test_controls-py--test_control_attributes-7d134985a3.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-575

各受入から実画面と記事へ往復でき、追加画面の未掲載、廃止、誤権限、操作文と条件の誤参照を拒否する。

- 前提　対象のコミットと検査方法を特定できる　操作案内の生成と配布版の同一性
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 13、実装位置 9、SQL 0
- [`tests/architecture/test_manual_catalog.py::test_manual_catalog`](items/tests-architecture-test_manual_catalog-py--test_manual_catalog-3e0057e5d6.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-576

配備した画面の操作案内を再生成し、古い手順、違う配布物とHTMLへのフォールバックを拒否する。

- 前提　対象のコミットと検査方法を特定できる　操作案内の生成と配布版の同一性
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 9、実装位置 14、SQL 0
- [`tests/architecture/test_manual_catalog.py::test_manual_public`](items/tests-architecture-test_manual_catalog-py--test_manual_public-4bc47615ee.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-577

許可が変わると案内、開始手順と検索結果から対象の画面を取り除き、別の条件で操作できる手順を残す。

- 前提　対象のコミットと検査方法を特定できる　操作記事の絞り込み
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 18、実装位置 7、SQL 0
- [`packages/frontend/tests/test_articles.py::test_article_permissions`](items/packages-frontend-tests-test_articles-py--test_article_permissions-0a9379775d.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-578

実部品の座標・文言番号だけを許可し、操作不能な明暗の例に対象と隣を残して、危険属性や不可視の部品を拒否する。

- 前提　対象のコミットと検査方法を特定できる　閲覧専用の実画面と掲載元
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 16、実装位置 7、SQL 0
- [`tests/architecture/test_guide_pages.py::test_guide_components`](items/tests-architecture-test_guide_pages-py--test_guide_components-8726ddc38e.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-579

通常ガイドの撮影元、テーマ、SHA、試行、原画・赤枠の対を拘束し、旧画面や欠測、秘密値の持ち込みを拒否する。

- 前提　対象のコミットと検査方法を特定できる　閲覧専用の実画面と掲載元
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 6、実装位置 6、SQL 0
- [`tests/architecture/test_guide_pages.py::test_guide_page_sources`](items/tests-architecture-test_guide_pages-py--test_guide_page_sources-d975c3c0a5.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-580

配布したHTMLを全件読み戻し、旧SHA、別の画像、危険な要素の追記、異なる形式と余分なページを拒否する。

- 前提　対象のコミットと検査方法を特定できる　閲覧専用の実画面と掲載元
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 8、実装位置 12、SQL 0
- [`tests/architecture/test_guide_pages.py::test_guide_page_release`](items/tests-architecture-test_guide_pages-py--test_guide_page_release-f779045f53.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-581

比較版の固定証跡と最新実行を照合し、欠測、実行中、失敗、別版・古い試行・原本改変時は全件を実行する。

- 前提　対象のコミットと検査方法を特定できる　変更と実測からの実行分割とPR本文照合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 8、実装位置 6、SQL 0
- [`tests/architecture/test_difference.py::test_difference_source`](items/tests-architecture-test_difference-py--test_difference_source-0c962b557f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-582

実装の依存・共有ソースの実呼出・文書を優先し、不明な差分と定期実行で全件を新規測定する。

- 前提　対象のコミットと検査方法を特定できる　変更と実測からの実行分割とPR本文照合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 22、実装位置 8、SQL 0
- [`tests/architecture/test_difference.py::test_difference_selection`](items/tests-architecture-test_difference-py--test_difference_selection-5c8178e0b5.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-583

二つの担当を全件収集・受入と再照合し、未実行、分母の増減・二重実行、計測と合成テンプレートの改変を拒否する。

- 前提　対象のコミットと検査方法を特定できる　変更と実測からの実行分割とPR本文照合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 23、実装位置 13、SQL 0
- [`tests/architecture/test_difference.py::test_difference_execution`](items/tests-architecture-test_difference-py--test_difference_execution-1375ad8d00.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-584

本文編集は元のコード検査を打ち切らず、最新の正文と同じPR・同じ版の成功した原本だけを照合する。

- 前提　対象のコミットと検査方法を特定できる　変更と実測からの実行分割とPR本文照合
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 16、実装位置 11、SQL 0
- [`tests/architecture/test_difference.py::test_edited_review`](items/tests-architecture-test_difference-py--test_edited_review-00dcb24962.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-585

全受入条件の個別実行とCIの実入口を生成し、古い手順や書換え・登録漏れを拒否する。

- 前提　対象のコミットと検査方法を特定できる　起動と検証手順の原本
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 22、実装位置 21、SQL 0
- [`tests/architecture/test_entrypoints.py::test_developer_procedures`](items/tests-architecture-test_entrypoints-py--test_developer_procedures-01e0fc934e.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-586

手順の壊れた相対リンク、削除タスクや循環、存在しない実行先と引数を拒否する。

- 前提　対象のコミットと検査方法を特定できる　起動と検証手順の原本
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 9、実装位置 11、SQL 0
- [`tests/architecture/test_entrypoints.py::test_procedure_targets`](items/tests-architecture-test_entrypoints-py--test_procedure_targets-0d5cc7080b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-587

環境変数と秘密情報は名前だけを列挙し、認証値の直書きや配備先の変更を拒否する。

- 前提　対象のコミットと検査方法を特定できる　起動と検証手順の原本
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 6、実装位置 6、SQL 0
- [`tests/architecture/test_entrypoints.py::test_procedure_secrecy`](items/tests-architecture-test_entrypoints-py--test_procedure_secrecy-be85f588ec.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-588

ローカル起動で合成用サーバーに認証値と外部の保存先を渡さず、終了時に一時データを消去する。

- 前提　対象のコミットと検査方法を特定できる　起動と検証手順の原本
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 4、実装位置 1、SQL 0
- [`tests/architecture/test_entrypoints.py::test_local_portal_isolation`](items/tests-architecture-test_entrypoints-py--test_local_portal_isolation-f40c4c05f2.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-589

配布した容量記録と合成結果を同じ統合版に固定し、予約同時実行の残量ゼロと超過を分ける。

- 前提　対象のコミットと検査方法を特定できる　実割当と合成見込み
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 12、実装位置 17、SQL 0
- [`tests/architecture/test_account_capacity.py::test_capacity_account_source`](items/tests-architecture-test_account_capacity-py--test_capacity_account_source-991ff4714f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-590

公式SDKの合成応答で対象アカウントとリージョンを照合し、未予約枠を実行中の関数数と取り違えない。

- 前提　対象のコミットと検査方法を特定できる　実割当と合成見込み
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 6、実装位置 3、SQL 0
- [`tests/architecture/test_account_capacity.py::test_capacity_account_observation`](items/tests-architecture-test_account_capacity-py--test_capacity_account_observation-cb44fa969c.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-591

明示的な照会だけで非公開の割当記録を保存し、失敗時は前回の残量・認証情報・生のエラーを残さない。

- 前提　対象のコミットと検査方法を特定できる　実割当と合成見込み
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 11、実装位置 21、SQL 0
- [`tests/architecture/test_account_capacity.py::test_capacity_account_local_record`](items/tests-architecture-test_account_capacity-py--test_capacity_account_local_record-00cf058df4.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-592

案内の対象とする全操作に正しい画面・役割・操作名・検査区間を結び、別操作へのすり替えを拒む。

- 前提　対象のコミットと検査方法を特定できる　操作別案内の検証
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 15、実装位置 7、SQL 0
- [`tests/architecture/test_manual_actions.py::test_operation_guide_source`](items/tests-architecture-test_manual_actions-py--test_operation_guide_source-9ddcf6457a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-593

手動更新の実行結果を自動読込や他の同一API、別画面、拒否、確定状態未検査で代用させない。

- 前提　対象のコミットと検査方法を特定できる　操作別案内の検証
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 6、実装位置 3、SQL 0
- [`tests/architecture/test_manual_actions.py::test_operation_guide_intervals`](items/tests-architecture-test_manual_actions-py--test_operation_guide_intervals-d4ea298219.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-594

入力台帳を通常・隔離の実行範囲と合格した全ケースに結び未接続・未到達・別版を拒否する。

- 前提　対象のコミットと検査方法を特定できる　画面入力の実行範囲と合否
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 17、実装位置 18、SQL 0
- [`tests/architecture/test_input_observations.py::test_input_observations`](items/tests-architecture-test_input_observations-py--test_input_observations-920b78e808.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-595

全ての通常入力検査が本来のブラウザー工程から一意に到達可能で表計算と混在しない。

- 前提　対象のコミットと検査方法を特定できる　画面入力の実行範囲と合否
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 4、実装位置 9、SQL 0
- [`tests/architecture/test_input_observations.py::test_input_inventory_reachable`](items/tests-architecture-test_input_observations-py--test_input_inventory_reachable-71dadcf05b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-596

本文と添付を版ごとに一度だけ書き、既存の原本を守り読込エラーでも応答を閉じる。

- 前提　対象のコミットと検査方法を特定できる　版別の本文と添付の保存
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 8、実装位置 5、SQL 0
- [`packages/database/tests/test_objects.py::test_revision_objects`](items/packages-database-tests-test_objects-py--test_revision_objects-1eb3233822.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### QA-597

合成結果の公開割当との差を対象ごとの最大数で算出し、条件分岐や不明な参照先は未判定にする。

- 前提　対象のコミットと検査方法を特定できる　実割当と合成見込み
- 仮定　登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。
- 実測　検査式 20、実装位置 11、SQL 0
- [`tests/architecture/test_account_capacity.py::test_capacity_service_estimates`](items/tests-architecture-test_account_capacity-py--test_capacity_service_estimates-f1b3121ee9.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-001

文書・組織・規程の必須入力を共通部品に表示し、文書名が空白だけなら修正案内を残し、修正後の確定は一度だけ保存する。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 14、実装位置 3、SQL 0
- [`tests/architecture/test_portal.py::test_required_fields_match_models`](items/tests-architecture-test_portal-py--test_required_fields_match_models-ea8ed53e0e.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-002

各役割の操作案内には、ブラウザーで確認する画面と手順ごとの画像がある。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 8、実装位置 2、SQL 0
- [`tests/architecture/test_portal.py::test_guide_steps_have_browser_evidence`](items/tests-architecture-test_portal-py--test_guide_steps_have_browser_evidence-0950609b37.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-003

プロフィールは氏名欄から入力でき、未編集ならすぐに、編集後は破棄確認を経て保存せずに中止し、起点に戻る。狭幅の目的別ナビは Escape で画面を変えずに閉じてメニューボタンに戻る。許可された画面だけを表示し、一覧の先頭・近傍・節目・最後に移動できる。一覧に戻ると検索条件・ページ・位置・焦点を復元し、共有URLを維持する。検索解除で表示範囲を変えない。最後のページが消えたら条件を保って戻る。閲覧失効後に棚を再取得すると古い題名や件数を残さない。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 28、実装位置 3、SQL 0
- [`tests/architecture/test_portal.py::test_purpose_menu_matches_permissions_and_addresses`](items/tests-architecture-test_portal-py--test_purpose_menu_matches_permissions_and_addresses-913357f4eb.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-034

手順ごとのテーマ・操作例の欠落、異種画像の重複、不正な形式を配布前に拒否する。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 33、実装位置 17、SQL 0
- [`tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`](items/tests-architecture-test_portal-py--test_guide_assets_reject_missing_or_duplicate_images-10364f033d.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-035

表のセルと原文を保ち、不正な区切りや列数のずれ、HTMLは文字として表示する。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 6、実装位置 11、SQL 0
- [`tests/architecture/test_portal.py::test_editor_table_contract`](items/tests-architecture-test_portal-py--test_editor_table_contract-23f811473b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-036

兼務者のタスク件数と最終ページが一致し、失効した閲覧承認に操作画面を出さない。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 8、実装位置 4、SQL 0
- [`tests/architecture/test_portal.py::test_task_board`](items/tests-architecture-test_portal-py--test_task_board-69fe6ee60a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-037

閲覧可能な一覧の文書だけをスペースで絞り込み、同名の所属や非表示の上位組織と混同しない。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 7、実装位置 4、SQL 0
- [`tests/architecture/test_portal.py::test_space_navigation_preserves_visible_scope`](items/tests-architecture-test_portal-py--test_space_navigation_preserves_visible_scope-0f50ef55e3.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-052

取り込み先を確認してMarkdownと添付を選び、保存前に文書名・節・同梱した添付と同名を含むファイルごとのエラーを確認できる。

- 前提　画面または表示部品を読み込める　文書取り込みの入力制約
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 32、実装位置 24、SQL 0
- [`tests/architecture/test_markdown_intake.py::test_markdown_intake`](items/tests-architecture-test_markdown_intake-py--test_markdown_intake-ee08f9c289.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-053

空の節から書き始めても、見出し・リスト・表・強調・対応外の記法と相対リンクを原文に残す。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 14、実装位置 15、SQL 0
- [`tests/architecture/test_portal.py::test_rich_editor_roundtrip_contract`](items/tests-architecture-test_portal-py--test_rich_editor_roundtrip_contract-72c5c22dbe.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-054

開いている文書だけを質問でき、引用と添付は別の版へ差し替わらない。

- 前提　画面または表示部品を読み込める　HTTP結合
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 通信　`GET /api/documents/{key}`、`GET /api/documents/{key}/attachments/{name}`、`POST /api/answers`、`POST /api/documents`、`POST /api/documents/{key}/revisions`、`POST /api/groups`
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`outbox`、`policy`、`rev`
- 実測　検査式 12、実装位置 115、SQL 19
- [`tests/test_api.py::test_reader_citation_scope_and_revision`](items/tests-test_api-py--test_reader_citation_scope_and_revision-ee615e80b3.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。

### UI-055

本文と添付欄で結果を共有する。一時障害は同じ版で再試行し、権限失効や古い版では一覧を開き直す。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 8、実装位置 4、SQL 0
- [`tests/architecture/test_portal.py::test_attachment_failure_then_retry_uses_same_revision`](items/tests-architecture-test_portal-py--test_attachment_failure_then_retry_uses_same_revision-a75a5b006b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-056

日本語確定前のキーで画面遷移せず、確定した語だけで横断検索してから通常のEnterで選ぶ。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 4、実装位置 0、SQL 0
- [`tests/architecture/test_portal.py::test_header_search_uses_committed_text`](items/tests-architecture-test_portal-py--test_header_search_uses_committed_text-da230f4820.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### UI-057

共通の入力検査は、未入力欄と修正案内を結び、正しい値に戻ると既存のガイドを残して解除する。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 7、実装位置 0、SQL 0
- [`tests/architecture/test_portal.py::test_field_validation_accessible_description`](items/tests-architecture-test_portal-py--test_field_validation_accessible_description-538f308a82.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### UI-058

役割ごとの案内を対応する画面・受入条件と照合し、案内を削除しても検査対象から外さない。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 43、実装位置 56、SQL 0
- [`tests/architecture/test_portal.py::test_guide_followups_match_registered_steps_and_conditions`](items/tests-architecture-test_portal-py--test_guide_followups_match_registered_steps_and_conditions-9ea320702d.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-059

移管先は移管のときだけ必須とし、未入力と中止では組織を変えない。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 7、実装位置 0、SQL 0
- [`tests/architecture/test_portal.py::test_admin_move_destination_follows_action`](items/tests-architecture-test_portal-py--test_admin_move_destination_follows_action-316185b77c.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### UI-060

管理者だけが移管の影響範囲と取り消しの案内を読み、対応する実画面の証拠を開ける。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 5、実装位置 0、SQL 0
- [`tests/architecture/test_portal.py::test_organization_move_guide_matches_preview`](items/tests-architecture-test_portal-py--test_organization_move_guide_matches_preview-3baaa2cdbe.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### UI-061

通知画面を開くと未読と要対応が別に見え、取得できない場合は件数を出さず再試行できる。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 6、実装位置 0、SQL 0
- [`tests/architecture/test_portal.py::test_notice_feed_is_visible_on_entry`](items/tests-architecture-test_portal-py--test_notice_feed_is_visible_on_entry-166f83e32a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### UI-062

同じ本人の別タブに既読を反映し、要対応と別利用者の未読・閲覧範囲を変えない。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 7、実装位置 0、SQL 0
- [`tests/architecture/test_portal.py::test_notice_tabs_share_receipts_only_for_same_reader`](items/tests-architecture-test_portal-py--test_notice_tabs_share_receipts_only_for_same_reader-d296563fd7.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### UI-063

招待の形式を送信前に検査し、中止や形式違反では送信せず、失敗後は同じ入力で一度だけ再試行できる。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 8、実装位置 3、SQL 0
- [`tests/architecture/test_portal.py::test_invitation_input_contract`](items/tests-architecture-test_portal-py--test_invitation_input_contract-e4fd32b61f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-064

不足した添付はファイル選択を案内し、同じ名前へのあいまいな参照はMarkdownの行で知らせる。

- 前提　画面または表示部品を読み込める　文書取り込みの入力制約
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 6、実装位置 9、SQL 0
- [`tests/architecture/test_markdown_intake.py::test_intake_missing_attachment_recovery`](items/tests-architecture-test_markdown_intake-py--test_intake_missing_attachment_recovery-5b72d2b99a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-065

保存前のプレビューは引継ぎ・取込み・追加から選んだ添付にだけMarkdownのリンクを結び付ける。

- 前提　画面または表示部品を読み込める　文書取り込みの入力制約
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 4、実装位置 9、SQL 0
- [`tests/architecture/test_markdown_intake.py::test_intake_preview_attachment_names`](items/tests-architecture-test_markdown_intake-py--test_intake_preview_attachment_names-66cafe770f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-066

文書の質問で回答待ちと時間切れが操作位置から見え、同じ入力を保って再試行できる。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 3、実装位置 0、SQL 0
- [`tests/architecture/test_portal.py::test_reader_deadline_feedback`](items/tests-architecture-test_portal-py--test_reader_deadline_feedback-ebe5d58b8e.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### UI-067

狭い画面の質問パネルで待機と時間切れを読み、閉じても入力と本文の位置を保つ。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 4、実装位置 0、SQL 0
- [`tests/architecture/test_portal.py::test_drawer_deadline_feedback`](items/tests-architecture-test_portal-py--test_drawer_deadline_feedback-713adc0825.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### UI-068

周知の対象と内容だけを入力欄に結び付け、必須・文字数はAPI定義に従う。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 6、実装位置 3、SQL 0
- [`tests/architecture/test_portal.py::test_bulletin_inputs_use_the_api_contract`](items/tests-architecture-test_portal-py--test_bulletin_inputs_use_the_api_contract-f2cadcbb85.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-069

氏名と表示名だけを更新入力に結び、必須・文字数はAPI定義に従う。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 7、実装位置 3、SQL 0
- [`tests/architecture/test_portal.py::test_profile_inputs_use_the_api_contract`](items/tests-architecture-test_portal-py--test_profile_inputs_use_the_api_contract-a9e41b3940.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-070

回答時だけ本文を必須とし、回答の文字数をAPI定義から取り出す。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 7、実装位置 3、SQL 0
- [`tests/architecture/test_portal.py::test_inquiry_answer_uses_conditional_api_contract`](items/tests-architecture-test_portal-py--test_inquiry_answer_uses_conditional_api_contract-e17726ee6f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-071

改訂理由を任意とし、下書きと改訂申請の共通の長さに従う。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 5、実装位置 3、SQL 0
- [`tests/architecture/test_portal.py::test_revision_reason_uses_optional_api_contract`](items/tests-architecture-test_portal-py--test_revision_reason_uses_optional_api_contract-aeaf2186e7.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-072

管理者が新規属性のキーを切り詰めずに検証し、編集では既存キーの公開範囲を更新できる。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 12、実装位置 5、SQL 0
- [`tests/architecture/test_portal.py::test_metadata_inputs_use_the_api_contract`](items/tests-architecture-test_portal-py--test_metadata_inputs_use_the_api_contract-769cb3c5df.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-073

執筆者は所属先と承認順を指定でき、作成を拒否されても入力を保ってやり直せる。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 13、実装位置 3、SQL 0
- [`tests/architecture/test_portal.py::test_document_creation_requires_member_project`](items/tests-architecture-test_portal-py--test_document_creation_requires_member_project-00ec96a63e.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-074

規程の提案では未保存の入力を確認し、破棄するまでは入力を保ち、破棄しても送信しない。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 4、実装位置 0、SQL 0
- [`tests/architecture/test_portal.py::test_rule_proposal_can_discard_without_submitting`](items/tests-architecture-test_portal-py--test_rule_proposal_can_discard_without_submitting-8272d54c19.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### UI-075

規程の観点が件数・1行の上限を超えるか重複するとき、修正欄を示し、送信せず入力を保つ。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 11、実装位置 4、SQL 0
- [`tests/architecture/test_portal.py::test_rule_checks_follow_list_size_contract`](items/tests-architecture-test_portal-py--test_rule_checks_follow_list_size_contract-bfd84206e9.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-076

管理者が項目名を直す間、入力と公開範囲を保ち、修正前は送信しない。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 5、実装位置 3、SQL 0
- [`tests/architecture/test_portal.py::test_metadata_label_keeps_over_limit_value_for_correction`](items/tests-architecture-test_portal-py--test_metadata_label_keeps_over_limit_value_for_correction-2342c3d448.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-077

管理者が承認順を修正する間は入力を保ち、修正前は送信せず、保存の連続操作でも一度だけ反映する。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 10、実装位置 3、SQL 0
- [`tests/architecture/test_portal.py::test_approval_policy_orders_use_the_route_contract`](items/tests-architecture-test_portal-py--test_approval_policy_orders_use_the_route_contract-ce59d231d0.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-078

差戻し理由の上限はVoteから読み、承認では理由の入力を要求しない。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 6、実装位置 3、SQL 0
- [`tests/architecture/test_portal.py::test_review_return_uses_vote_reason_length`](items/tests-architecture-test_portal-py--test_review_return_uses_vote_reason_length-27aa115655.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-079

閲覧差戻し理由は任意のまま、文字数はAccessVoteの定義に従う。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 4、実装位置 4、SQL 0
- [`tests/architecture/test_portal.py::test_access_return_reason_uses_optional_api_contract`](items/tests-architecture-test_portal-py--test_access_return_reason_uses_optional_api_contract-835d2651db.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-080

公開文書への質問が上限を超えたら入力を保って送信せず、修正した質問だけを一度送る。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 5、実装位置 3、SQL 0
- [`tests/architecture/test_portal.py::test_public_question_preserves_over_limit_input`](items/tests-architecture-test_portal-py--test_public_question_preserves_over_limit_input-1752c7c1a8.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-081

文書内の質問が上限を超えたら入力と会話を保持し、修正後は同じ文書に一度だけ質問する。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 5、実装位置 3、SQL 0
- [`tests/architecture/test_portal.py::test_document_question_preserves_over_limit_input`](items/tests-architecture-test_portal-py--test_document_question_preserves_over_limit_input-0959bbed3a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-082

保存前の組織編集を破棄するか確認し、中止しても更新せず一覧から元の値を開ける。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 3、実装位置 0、SQL 0
- [`tests/architecture/test_portal.py::test_group_cancel_preserves_saved_settings`](items/tests-architecture-test_portal-py--test_group_cancel_preserves_saved_settings-6f9371586f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### UI-083

個人下書きの本文が上限を超えたら入力を保って通信せず、修正後は一度だけ保存する。

- 前提　画面または表示部品を読み込める　画面と手順
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 4、実装位置 5、SQL 0
- [`tests/architecture/test_portal.py::test_personal_draft_body_bytes_before_request`](items/tests-architecture-test_portal-py--test_personal_draft_body_bytes_before_request-2c36626a51.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-084

2つの検索欄は空欄のまま使え、200文字を超えた入力は保持して通信せず、取得失敗の後も一覧位置を保って再試行できる。

- 前提　画面または表示部品を読み込める　検索入力の送信契約
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 20、実装位置 3、SQL 0
- [`tests/architecture/test_search_inputs.py::test_search_input_contract`](items/tests-architecture-test_search_inputs-py--test_search_input_contract-572f060a5a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-085

適合・不適合を選んだ観点だけ出典と引用を必須にし、未入力や1500文字超過の引用を送信しない。

- 前提　画面または表示部品を読み込める　規程レビューの条件付き入力契約
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 18、実装位置 4、SQL 0
- [`tests/architecture/test_review_inputs.py::test_review_fact_conditional_contract`](items/tests-architecture-test_review_inputs-py--test_review_fact_conditional_contract-38e2c53ee0.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-086

閲覧先・承認省略・文書メタデータの上限を選択前に保ち、新規・変更・下書きで訂正後だけ反映する。

- 前提　画面または表示部品を読み込める　複数選択と複数行の入力契約
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 28、実装位置 4、SQL 0
- [`tests/architecture/test_collection_inputs.py::test_collection_input_limits`](items/tests-architecture-test_collection_inputs-py--test_collection_input_limits-1d706304fe.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-087

公開用の節・本文と共通添付の上限を保存前に照合し、節構造の未完成な個人下書きは保存できる。

- 前提　画面または表示部品を読み込める　直接編集と添付の入力契約
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 21、実装位置 18、SQL 0
- [`tests/architecture/test_editor_limits.py::test_direct_editor_input_contract`](items/tests-architecture-test_editor_limits-py--test_direct_editor_input_contract-a1c7a64c1f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-088

任意の期間・要求IDを狭めずに検証し、訂正後は実際の集計・出力を行う。

- 前提　画面または表示部品を読み込める　集計・監査の期間と要求ID入力
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 11、実装位置 1、SQL 0
- [`tests/architecture/test_dashboard_inputs.py::test_dashboard_input_contract`](items/tests-architecture-test_dashboard_inputs-py--test_dashboard_input_contract-7d398070a1.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-089

種別と管理権限に一致する候補だけを表示し、非管理者は自分をリーダーに含める。

- 前提　画面または表示部品を読み込める　組織の上位候補とリーダー入力
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 11、実装位置 2、SQL 0
- [`tests/architecture/test_organization_inputs.py::test_organization_input_contract`](items/tests-architecture-test_organization_inputs-py--test_organization_input_contract-039e146fad.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-090

入力宣言と台帳を双方向に照合し、実試験の根拠と未検証事項を区別する。

- 前提　画面または表示部品を読み込める　入力宣言・HTTP契約・試験根拠の台帳
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 23、実装位置 5、SQL 0
- [`tests/architecture/test_input_inventory.py::test_input_inventory_matches_declarations`](items/tests-architecture-test_input_inventory-py--test_input_inventory_matches_declarations-a6b55c3862.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-091

規程判定の不一致引用や存在しない判定IDを送信したとき、原因を案内し入力を保持して修正する。

- 前提　画面または表示部品を読み込める　規程レビューの条件付き入力契約
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 3、実装位置 0、SQL 0
- [`tests/architecture/test_review_inputs.py::test_review_error_input_retention`](items/tests-architecture-test_review_inputs-py--test_review_error_input_retention-5ce7a5e5b8.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### UI-092

規程名201文字は送信せず、規程提案・属性更新の失敗後も入力を保持する。

- 前提　画面または表示部品を読み込める　規程提案・属性編集の入力保持
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 5、実装位置 3、SQL 0
- [`tests/architecture/test_form_retry.py::test_form_retry_preserves_input`](items/tests-architecture-test_form_retry-py--test_form_retry_preserves_input-6bafab3d25.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-093

認可・公開版の不一致で拒否された根拠は表示を消し、入力を残して現在の候補を取得する。

- 前提　画面または表示部品を読み込める　規程レビューの条件付き入力契約
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 5、実装位置 0、SQL 0
- [`tests/architecture/test_review_inputs.py::test_review_authority_loss_removes_proof`](items/tests-architecture-test_review_inputs-py--test_review_authority_loss_removes_proof-4bb4740513.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。 検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。

### UI-187

選択した表だけを変換し、列揃え、文字列001・式に見える文字、強調、空欄とエスケープを保つ。

- 前提　画面または表示部品を読み込める　表計算の選択変換・参照
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 14、実装位置 25、SQL 0
- [`tests/test_native_table_editor.py::test_native_table_conversion`](items/tests-test_native_table_editor-py--test_native_table_conversion-d40a2257be.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-188

表の移動・複製・削除は個別のIDを操作し、複製した表の編集が元表に影響しない。

- 前提　画面または表示部品を読み込める　表計算の選択変換・参照
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 6、実装位置 9、SQL 0
- [`tests/test_native_table_editor.py::test_native_table_placement_operations`](items/tests-test_native_table_editor-py--test_native_table_placement_operations-e452043eba.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-189

コードブロック・壊れた表・異文書・不明な参照と表名・行列の範囲外入力を拒否する。

- 前提　画面または表示部品を読み込める　表計算の選択変換・参照
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 31、実装位置 19、SQL 0
- [`tests/test_native_table_editor.py::test_native_table_conversion_guards`](items/tests-test_native_table_editor-py--test_native_table_conversion_guards-3c555f6a30.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-190

数式は表示値としてMarkdownに書き出し、ネイティブ表のデータは変更しない。

- 前提　画面または表示部品を読み込める　表計算の選択変換・参照
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 2、実装位置 19、SQL 0
- [`tests/test_native_table_editor.py::test_native_table_export_preserves_original`](items/tests-test_native_table_editor-py--test_native_table_export_preserves_original-d5f8371bc0.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-191

選択範囲を拡張し、文字列と数値の入力境界・型を維持し、消去を元に戻せる。

- 前提　画面または表示部品を読み込める　表計算のセル選択・行列・寸法
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 19、実装位置 47、SQL 0
- [`tests/test_native_grid.py::test_native_grid_selection_and_values`](items/tests-test_native_grid-py--test_native_grid_selection_and_values-0607bb77ba.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-192

行列を挿入・移動・削除し、値と寸法・固定の正当な境界を維持する。

- 前提　画面または表示部品を読み込める　表計算のセル選択・行列・寸法
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 28、実装位置 62、SQL 0
- [`tests/test_native_grid.py::test_native_grid_axis_and_dimensions`](items/tests-test_native_grid-py--test_native_grid_axis_and_dimensions-6202614d8f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-193

未対応の数式や結合がある行列を壊さず、旧形式と追加表示属性を厳格に検証する。

- 前提　画面または表示部品を読み込める　表計算のセル選択・行列・寸法
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 3、実装位置 48、SQL 0
- [`tests/test_native_grid.py::test_native_grid_protects_references_and_format`](items/tests-test_native_grid-py--test_native_grid_protects_references_and_format-08901c1bfc.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-195

共有辺を一本に確定し、隣接辺から消去しても復活せず、範囲外の値・背景と原本を保持する。

- 前提　画面または表示部品を読み込める　表計算のセル選択・行列・寸法
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 16、実装位置 53、SQL 0
- [`tests/test_native_grid.py::test_native_borders_single_edges`](items/tests-test_native_grid-py--test_native_borders_single_edges-4bd19bb91d.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-196

線種・RGB・線幅、二方向斜線を同じ型付き版に保存し、旧幅や数式入力は暗黙に変更しない。

- 前提　画面または表示部品を読み込める　表計算のセル選択・行列・寸法
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 1、実装位置 62、SQL 0
- [`tests/test_native_grid.py::test_native_borders_render_and_rollback`](items/tests-test_native_grid-py--test_native_borders_render_and_rollback-ebd41cde6b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-197

長方形・行・列の結合で重複と値の消失を拒否し、明示確定・取消・解除・罫線復帰・参照の一意性を検査する。

- 前提　画面または表示部品を読み込める　表計算のセル選択・行列・寸法
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 37、実装位置 84、SQL 0
- [`tests/test_native_grid.py::test_native_merge_preserves_boundaries_and_values`](items/tests-test_native_grid-py--test_native_merge_preserves_boundaries_and_values-a6e8980e7e.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-198

丸め・文字書式・混在・コピー・解除と型付き値が独立し、未知書式や旧版データを維持する。

- 前提　画面または表示部品を読み込める　表計算のセル選択・行列・寸法
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 1、実装位置 62、SQL 0
- [`tests/test_native_grid.py::test_native_format_preserves_typed_values`](items/tests-test_native_grid-py--test_native_format_preserves_typed_values-7727c23fd4.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-199

型・書式・共有辺・TSVの一括更新、転置、連続入力、移動失敗と履歴の独立性。

- 前提　画面または表示部品を読み込める　表計算のセル選択・行列・寸法
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 35、実装位置 110、SQL 0
- [`tests/test_native_grid.py::test_native_batch_tsv_copy_cut_fill_atomic`](items/tests-test_native_grid-py--test_native_batch_tsv_copy_cut_fill_atomic-cf166d077f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-200

置換対象・型・競合状態を独立確認し、無効な一括更新を原子的に拒否する。

- 前提　画面または表示部品を読み込める　表計算のセル選択・行列・寸法
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 23、実装位置 72、SQL 0
- [`tests/test_native_grid.py::test_native_batch_search_replace_clear_history`](items/tests-test_native_grid-py--test_native_batch_search_replace_clear_history-b6b861347f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-201

許可演算・型・独立エラー・構文・資源上限・結合参照の評価を確認する。

- 前提　画面または表示部品を読み込める　数式の許可演算・依存関係・参照・資源上限
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 11、実装位置 90、SQL 0
- [`tests/test_spreadsheet_formula.py::test_formula_evaluation_types_errors_resources`](items/tests-test_spreadsheet_formula-py--test_formula_evaluation_types_errors_resources-5319882d9c.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-202

循環経路、値追従、打ち直し、絶対相対参照・コピー・切取・軸の変更を分離する。

- 前提　画面または表示部品を読み込める　数式の許可演算・依存関係・参照・資源上限
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 27、実装位置 112、SQL 0
- [`tests/test_spreadsheet_formula.py::test_formula_dependencies_and_reference_operations`](items/tests-test_spreadsheet_formula-py--test_formula_dependencies_and_reference_operations-4b6dce2d4e.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-203

時間・演算・参照・依存・式数の上限で確定停止し、計算前の結果と入力を保持する。

- 前提　画面または表示部品を読み込める　数式の許可演算・依存関係・参照・資源上限
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 21、実装位置 89、SQL 0
- [`tests/test_spreadsheet_formula.py::test_formula_resource_and_boundary_limits`](items/tests-test_spreadsheet_formula-py--test_formula_resource_and_boundary_limits-7e5a0e98dc.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-204

同じ式正本で再計算し、虚偽結果・時間切れ・遅延結果・旧形式への降格をHTTPと確定行で拒否する。

- 前提　画面または表示部品を読み込める　表計算の版・認可・永続化
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 11、実装位置 138、SQL 22
- [`tests/test_native_spreadsheets.py::test_native_managed_formula_authoritative_http`](items/tests-test_native_spreadsheets-py--test_native_managed_formula_authoritative_http-735ab3c659.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-205

APIとブラウザーで単一の副作用なし数式正本を使い、偽の同名コピーを拒否する。

- 前提　画面または表示部品を読み込める　画面Pythonの計測証跡
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 27、実装位置 3、SQL 0
- [`tests/architecture/test_browser_python_trace.py::test_browser_formula_uses_exact_shared_source`](items/tests-architecture-test_browser_python_trace-py--test_browser_formula_uses_exact_shared_source-77a6a18928.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-206

41件それぞれの正常・境界・異常を独立の期待値で照合する。

- 前提　画面または表示部品を読み込める　41関数の正常境界異常・計算時点正本
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 3、実装位置 81、SQL 0
- [`tests/test_spreadsheet_functions.py::test_function_catalog_complete_normal_boundary_invalid`](items/tests-test_spreadsheet_functions-py--test_function_catalog_complete_normal_boundary_invalid-03a7350795.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-207

照合方式、行列形状、ワイルドカード、型・小計・計算時点を追加検査する。

- 前提　画面または表示部品を読み込める　41関数の正常境界異常・計算時点正本
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 9、実装位置 81、SQL 0
- [`tests/test_spreadsheet_functions.py::test_function_extended_lookup_comparisons_subtotal_limits`](items/tests-test_spreadsheet_functions-py--test_function_extended_lookup_comparisons_subtotal_limits-e6e6d1fa0d.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-208

計算時点は変更操作で採番し、読み取り・再計算照合では固定する。

- 前提　画面または表示部品を読み込める　41関数の正常境界異常・計算時点正本
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 9、実装位置 68、SQL 0
- [`tests/test_spreadsheet_functions.py::test_function_clock_and_cycle_are_fixed_at_revision`](items/tests-test_spreadsheet_functions-py--test_function_clock_and_cycle_are_fixed_at_revision-3ed915597f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-209

計算時点・時刻帯を公開版に固定し、欠落・未来・偽結果を実HTTPで拒否する。

- 前提　画面または表示部品を読み込める　表計算の版・認可・永続化
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 5、実装位置 137、SQL 22
- [`tests/test_native_spreadsheets.py::test_native_clock_formula_revision_snapshot_http`](items/tests-test_native_spreadsheets-py--test_native_clock_formula_revision_snapshot_http-44870b55b1.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-210

値のkind別の制約と正規化後UTF8容量をOpenAPI正本に露出し、型契約を維持する。

- 前提　画面または表示部品を読み込める　表計算の版・認可・永続化
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 13、実装位置 1、SQL 0
- [`tests/test_native_spreadsheets.py::test_native_value_schema_contract`](items/tests-test_native_spreadsheets-py--test_native_value_schema_contract-4fbd495604.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-211

型別複数キーの安定順序、行ID/全列/式、全件と抽出小計を検証する。

- 前提　画面または表示部品を読み込める　明細範囲・型付き並べ替え・絞り込み
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 24、実装位置 104、SQL 0
- [`tests/test_spreadsheet_data_table.py::test_named_table_sort_filters_and_subtotal`](items/tests-test_spreadsheet_data_table-py--test_named_table_sort_filters_and_subtotal-d1a7fd9e39.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-212

追記時の列式・書式、列名/結合/型/範囲の拒否と履歴を検証する。

- 前提　画面または表示部品を読み込める　明細範囲・型付き並べ替え・絞り込み
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 35、実装位置 134、SQL 0
- [`tests/test_spreadsheet_data_table.py::test_named_table_append_and_atomic_guards`](items/tests-test_spreadsheet_data_table-py--test_named_table_append_and_atomic_guards-de0cfb8045.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-213

読者操作は公開版・時刻・原本を変更せず、型付き条件と定義異常を拒む。

- 前提　画面または表示部品を読み込める　明細範囲・型付き並べ替え・絞り込み
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 6、実装位置 96、SQL 0
- [`tests/test_spreadsheet_data_table.py::test_reader_named_view_is_temporary_and_typed`](items/tests-test_spreadsheet_data_table-py--test_reader_named_view_is_temporary_and_typed-8b742b5d18.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-214

明細の範囲・条件・式を正本の版と一体で保存し、偽cache・不正見出し・定義降格を拒否する。

- 前提　画面または表示部品を読み込める　表計算の版・認可・永続化
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 9、実装位置 199、SQL 22
- [`tests/test_native_spreadsheets.py::test_native_named_data_table_http`](items/tests-test_native_spreadsheets-py--test_native_named_data_table_http-cf37a3cb74.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-215

独立モデルへの不正構造・型・選択外操作、時刻型と空欄の安定順序を検査する。

- 前提　画面または表示部品を読み込める　明細範囲・型付き並べ替え・絞り込み
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 11、実装位置 113、SQL 0
- [`tests/test_spreadsheet_data_table.py::test_named_table_model_rejects_invalid_layout_and_types`](items/tests-test_spreadsheet_data_table-py--test_named_table_model_rejects_invalid_layout_and_types-d79d9fdab7.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-216

ピボットの型付き階層別集計値・根拠明細・総計比と原本不変を照合する。

- 前提　画面または表示部品を読み込める　ピボット集計の型・根拠・再計算・範囲保全
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 14、実装位置 95、SQL 0
- [`tests/test_spreadsheet_pivot.py::test_pivot_typed_hierarchy_totals_and_ratios`](items/tests-test_spreadsheet_pivot-py--test_pivot_typed_hierarchy_totals_and_ratios-b122af8264.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-217

表示行だけの集計と該当なし、明細追記後の再集計を確認する。

- 前提　画面または表示部品を読み込める　ピボット集計の型・根拠・再計算・範囲保全
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 7、実装位置 134、SQL 0
- [`tests/test_spreadsheet_pivot.py::test_pivot_visible_scope_updates_and_zero_rows`](items/tests-test_spreadsheet_pivot-py--test_pivot_visible_scope_updates_and_zero_rows-8322e34052.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-218

出力位置の衝突や直接編集を拒否し、既存値と集計定義を保持する。

- 前提　画面または表示部品を読み込める　ピボット集計の型・根拠・再計算・範囲保全
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 15、実装位置 108、SQL 0
- [`tests/test_spreadsheet_pivot.py::test_pivot_collision_refusal_and_immutable_cells`](items/tests-test_spreadsheet_pivot-py--test_pivot_collision_refusal_and_immutable_cells-811338350f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-219

独立集計モデルの不正定義、参照境界、計算資源上限を拒否する。

- 前提　画面または表示部品を読み込める　ピボット集計の型・根拠・再計算・範囲保全
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 15、実装位置 106、SQL 0
- [`tests/test_spreadsheet_pivot.py::test_pivot_validation_resource_and_reference_boundaries`](items/tests-test_spreadsheet_pivot-py--test_pivot_validation_resource_and_reference_boundaries-5d874d4517.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-220

集計元の削除後も定義を保持して失敗を示し、異なる型のグループを混同しない。

- 前提　画面または表示部品を読み込める　ピボット集計の型・根拠・再計算・範囲保全
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 3、実装位置 116、SQL 0
- [`tests/test_spreadsheet_pivot.py::test_pivot_preserves_deleted_source_and_typed_group_distinctions`](items/tests-test_spreadsheet_pivot-py--test_pivot_preserves_deleted_source_and_typed_group_distinctions-983eef9944.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-221

同じ原本・版・権限下の集計定義、出力衝突、旧形式、改変をHTTPで検証する。

- 前提　画面または表示部品を読み込める　表計算の版・認可・永続化
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 8、実装位置 208、SQL 22
- [`tests/test_native_spreadsheets.py::test_native_pivot_revision_http`](items/tests-test_native_spreadsheets-py--test_native_pivot_revision_http-6be33a147c.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-222

部署別の棒は3,500円・3,000円から4,000円・3,000円に更新される。部署名をそのまま表示し、保存済みの系列も開ける。

- 前提　画面または表示部品を読み込める　グラフの系列・範囲・描画・版保存
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 10、実装位置 125、SQL 0
- [`tests/test_spreadsheet_chart.py::test_chart_pivot_filter_updates_exact_series_and_drawn_points`](items/tests-test_spreadsheet_chart-py--test_chart_pivot_filter_updates_exact_series_and_drawn_points-5c0f081c7f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-223

七種の幾何図形、散布図のX/Y、複数系列、空欄と零、円グラフの負値を独立に照合する。

- 前提　画面または表示部品を読み込める　グラフの系列・範囲・描画・版保存
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 8、実装位置 122、SQL 0
- [`tests/test_spreadsheet_chart.py::test_chart_seven_kinds_and_missing_not_zero`](items/tests-test_spreadsheet_chart-py--test_chart_seven_kinds_and_missing_not_zero-ac13d385ce.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-224

グラフだけを本文で移動・複製・削除し、表の参照・元セル・コードブロックを保持する。

- 前提　画面または表示部品を読み込める　グラフの系列・範囲・描画・版保存
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 8、実装位置 114、SQL 0
- [`tests/test_spreadsheet_chart.py::test_chart_body_reference_move_duplicate_delete_preserves_table`](items/tests-test_spreadsheet_chart-py--test_chart_body_reference_move_duplicate_delete_preserves_table-491ac3ec55.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-225

色・軸・サイズ・参照・系列数・データなしを検証し、誤った値を図形として表示しない。

- 前提　画面または表示部品を読み込める　グラフの系列・範囲・描画・版保存
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 7、実装位置 114、SQL 0
- [`tests/test_spreadsheet_chart.py::test_chart_settings_and_invalid_resources`](items/tests-test_spreadsheet_chart-py--test_chart_settings_and_invalid_resources-aa13ff64d1.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-226

本文・グラフの同一版、本文移動、欠損・旧形式拒否、明示削除を実HTTPとDBで確認する。

- 前提　画面または表示部品を読み込める　表計算の版・認可・永続化
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 15、実装位置 227、SQL 22
- [`tests/test_native_spreadsheets.py::test_native_chart_version_and_placement_http`](items/tests-test_native_spreadsheets-py--test_native_chart_version_and_placement_http-050e434255.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-227

散布図の欠測X・ゼロ円・単一円・軸外・集計失敗とマーカー形の違いを確認する。

- 前提　画面または表示部品を読み込める　グラフの系列・範囲・描画・版保存
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 10、実装位置 123、SQL 0
- [`tests/test_spreadsheet_chart.py::test_chart_sparse_axis_and_invalid_pivot_output`](items/tests-test_spreadsheet_chart-py--test_chart_sparse_axis_and_invalid_pivot_output-acb722c82d.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-228

同額の式だけの変更、セルの罫線、版配置、ピボット設定とグラフ系列変化を列挙する。

- 前提　画面または表示部品を読み込める　表計算の公開差分・未計算拒否・固定版
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 6、実装位置 93、SQL 0
- [`tests/test_native_review.py::test_native_review_cell_formula_style_and_graph_diff`](items/tests-test_native_review-py--test_native_review_cell_formula_style_and_graph_diff-86eb1549ad.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-229

計算エラーと未計算を新規公開で拒否する一方、同じ下書きと確定版・保存行を保持する。

- 前提　画面または表示部品を読み込める　表計算の版・認可・永続化
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 9、実装位置 191、SQL 24
- [`tests/test_native_spreadsheets.py::test_native_publish_blocks_unmanaged_errors_and_draft_kept`](items/tests-test_native_spreadsheets-py--test_native_publish_blocks_unmanaged_errors_and_draft_kept-1e1ebc8e12.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-230

同額の式変更、差戻し、再承認、固定履歴、現在の権限と読取監査を実HTTPで照合する。

- 前提　画面または表示部品を読み込める　表計算の版・認可・永続化
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 論理種別　`access`、`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 27、実装位置 234、SQL 32
- [`tests/test_native_spreadsheets.py::test_native_review_same_amount_approval_rejection_and_archive`](items/tests-test_native_spreadsheets-py--test_native_review_same_amount_approval_rejection_and_archive-d88d922121.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-231

配備済み旧版をそのまま読み、旧式の虚偽結果を新規公開として再利用しない。

- 前提　画面または表示部品を読み込める　表計算の版・認可・永続化
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`policy`、`rev`
- 実測　検査式 6、実装位置 109、SQL 19
- [`tests/test_native_spreadsheets.py::test_native_legacy_publication_read_is_not_recomputed`](items/tests-test_native_spreadsheets-py--test_native_legacy_publication_read_is_not_recomputed-61adbff703.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-232

固定版の旧式・セルエラー・集計エラー・グラフ参照切れを公開前だけ拒否する。

- 前提　画面または表示部品を読み込める　表計算の公開差分・未計算拒否・固定版
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 9、実装位置 92、SQL 0
- [`tests/test_native_review.py::test_native_review_publish_boundary_and_missing_cells`](items/tests-test_native_review-py--test_native_review_publish_boundary_and_missing_cells-13d0359870.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-233

新規公開の派生方式・結果指紋を固定し、改変や未知計算方式と旧版互換を区別する。

- 前提　画面または表示部品を読み込める　表計算の版・認可・永続化
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 16、実装位置 201、SQL 24
- [`tests/test_native_spreadsheets.py::test_native_derivation_digest_fixed_and_tamper_rejected`](items/tests-test_native_spreadsheets-py--test_native_derivation_digest_fixed_and_tamper_rejected-174a0ac67e.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-234

表の見える値・型・位置、集計結果、チャート系列のみを返し、非表示・内部式を根拠へ流さない。

- 前提　画面または表示部品を読み込める　表計算の公開引用・索引・版と権限
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 10、実装位置 99、SQL 0
- [`tests/test_native_evidence.py::test_native_evidence_exact_display_and_hidden`](items/tests-test_native_evidence-py--test_native_evidence_exact_display_and_hidden-8f7174f867.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-235

同名二文書と承認待ち・新版・旧版・権限取消を実HTTPと索引の確定状態で照合する。

- 前提　画面または表示部品を読み込める　表計算の公開引用・索引・版と権限
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`notice`、`outbox`、`policy`、`rev`
- 実測　検査式 25、実装位置 238、SQL 26
- [`tests/test_native_evidence.py::test_native_evidence_http_current_revision_scope`](items/tests-test_native_evidence-py--test_native_evidence_http_current_revision_scope-0a61b5178a.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-236

候補選択後の別接続の公開版指紋変更と破損した索引を返却前に拒否する。

- 前提　画面または表示部品を読み込める　表計算の公開引用・索引・版と権限
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`notice`、`outbox`、`policy`、`rev`
- 実測　検査式 6、実装位置 232、SQL 27
- [`tests/test_native_evidence.py::test_native_evidence_handoff_and_index_tamper[answers-replace]`](items/tests-test_native_evidence-py--test_native_evidence_handoff_and_index_tamper-answers-replace--09331ae707.md)
- [`tests/test_native_evidence.py::test_native_evidence_handoff_and_index_tamper[answers-revoke]`](items/tests-test_native_evidence-py--test_native_evidence_handoff_and_index_tamper-answers-revoke--4ad060e862.md)
- [`tests/test_native_evidence.py::test_native_evidence_handoff_and_index_tamper[answers-tamper]`](items/tests-test_native_evidence-py--test_native_evidence_handoff_and_index_tamper-answers-tamper--929c605e79.md)
- [`tests/test_native_evidence.py::test_native_evidence_handoff_and_index_tamper[answers-unchanged]`](items/tests-test_native_evidence-py--test_native_evidence_handoff_and_index_tamper-answers-unchanged--ddbde17132.md)
- [`tests/test_native_evidence.py::test_native_evidence_handoff_and_index_tamper[search-replace]`](items/tests-test_native_evidence-py--test_native_evidence_handoff_and_index_tamper-search-replace--5e646a7021.md)
- [`tests/test_native_evidence.py::test_native_evidence_handoff_and_index_tamper[search-revoke]`](items/tests-test_native_evidence-py--test_native_evidence_handoff_and_index_tamper-search-revoke--74e7f2fc38.md)
- [`tests/test_native_evidence.py::test_native_evidence_handoff_and_index_tamper[search-tamper]`](items/tests-test_native_evidence-py--test_native_evidence_handoff_and_index_tamper-search-tamper--0c8d7ea87b.md)
- [`tests/test_native_evidence.py::test_native_evidence_handoff_and_index_tamper[search-unchanged]`](items/tests-test_native_evidence-py--test_native_evidence_handoff_and_index_tamper-search-unchanged--afeec0f9be.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-237

明細名・結合の固定範囲、可視グラフの欠測と非公開旧計算を区別する。

- 前提　画面または表示部品を読み込める　表計算の公開引用・索引・版と権限
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`index`、`outbox`、`policy`、`rev`
- 実測　検査式 13、実装位置 218、SQL 21
- [`tests/test_native_evidence.py::test_native_evidence_named_merge_missing_and_legacy`](items/tests-test_native_evidence-py--test_native_evidence_named_merge_missing_and_legacy-00c60e20cd.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-238

上下限0/1/99/100・小数・空欄・貼付違反を拒否し、修正・警告・型別規則を独立に扱う。

- 前提　画面または表示部品を読み込める　表計算の入力規則・条件書式・保護と版保存
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 20、実装位置 113、SQL 0
- [`tests/test_native_rules.py::test_native_validation_boundaries_and_atomicity`](items/tests-test_native_rules-py--test_native_validation_boundaries_and_atomicity-e93ccbeb92.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-239

値・重複・空欄・式の表示上書き、データバーと保護解除、消去・貼付を原子拒否する。

- 前提　画面または表示部品を読み込める　表計算の入力規則・条件書式・保護と版保存
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 16、実装位置 113、SQL 0
- [`tests/test_native_rules.py::test_native_conditional_format_order_and_protection`](items/tests-test_native_rules-py--test_native_conditional_format_order_and_protection-c601352db6.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-240

サーバーでも未解除の式改変・規則欠落・範囲違反を拒否し、編集権限による解除と警告の新版を保存する。

- 前提　画面または表示部品を読み込める　表計算の入力規則・条件書式・保護と版保存
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 6、実装位置 201、SQL 24
- [`tests/test_native_rules.py::test_native_rules_http_reject_warn_and_explicit_unlock`](items/tests-test_native_rules-py--test_native_rules_http_reject_warn_and_explicit_unlock-22f90d53c7.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-241

型の排他・境界、無効式と時刻依存、範囲・ID・結合の欠陥を明示拒否する。

- 前提　画面または表示部品を読み込める　表計算の入力規則・条件書式・保護と版保存
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 14、実装位置 81、SQL 0
- [`tests/test_native_rules.py::test_native_rule_invalid_combinations_and_formula_fail_closed`](items/tests-test_native_rules-py--test_native_rule_invalid_combinations_and_formula_fail_closed-fbe22a15cd.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-242

日付等の型を比較し、範囲移動・保護変更・旧解除履歴消失の負例と依存式の入力拒否を検証する。

- 前提　画面または表示部品を読み込める　表計算の入力規則・条件書式・保護と版保存
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 16、実装位置 79、SQL 0
- [`tests/test_native_rules.py::test_native_rule_scope_comparison_and_transition_boundaries`](items/tests-test_native_rules-py--test_native_rule_scope_comparison_and_transition_boundaries-4d9ce82dcd.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-243

型付き規則・保護・解除のHTTP正本を旧版の空欄省略と同じ版に保存する。

- 前提　画面または表示部品を読み込める　表計算の入力規則・条件書式・保護と版保存
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 4、実装位置 54、SQL 0
- [`tests/test_native_rules.py::test_native_rule_workbook_schema_roundtrip`](items/tests-test_native_rules-py--test_native_rule_workbook_schema_roundtrip-0c9ee9d1d4.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-244

追加・複製・改名・並替・表示・先頭変更・削除確認前後のIDと選択を保持する。

- 前提　画面または表示部品を読み込める　複数シート・数式依存・版保存
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 34、実装位置 151、SQL 0
- [`tests/test_native_sheets.py::test_native_sheet_layout_stable_selection`](items/tests-test_native_sheets-py--test_native_sheet_layout_stable_selection-4b1e2abb15.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-245

日本語・空白・引用符付き名、範囲参照、参照元改名・書換・複製・削除を独立期待値で確認する。

- 前提　画面または表示部品を読み込める　複数シート・数式依存・版保存
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 22、実装位置 145、SQL 0
- [`tests/test_native_sheets.py::test_native_sheet_formula_cross_references`](items/tests-test_native_sheets-py--test_native_sheet_formula_cross_references-81ac48c3f3.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-246

相互循環と他文書相当・未知範囲をエラーとし旧形式の同じ保存値は再解釈しない。

- 前提　画面または表示部品を読み込める　複数シート・数式依存・版保存
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 7、実装位置 101、SQL 0
- [`tests/test_native_sheets.py::test_native_sheet_formula_cross_cycles_and_old_format`](items/tests-test_native_sheets-py--test_native_sheet_formula_cross_cycles_and_old_format-9da1b0021b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-247

グラフ・索引の実元と非表示元の索引拒否を確認する。

- 前提　画面または表示部品を読み込める　複数シート・数式依存・版保存
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 4、実装位置 161、SQL 0
- [`tests/test_native_sheets.py::test_native_sheet_cross_pivot_chart_and_hidden_evidence`](items/tests-test_native_sheets-py--test_native_sheet_cross_pivot_chart_and_hidden_evidence-f263eff0c7.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-248

実保存・承認では同じ版の全シートを保持し、古いクライアント・キャッシュ改変・権限を拒否する。

- 前提　画面または表示部品を読み込める　複数シート・数式依存・版保存
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 論理種別　`audit`、`audit-trace`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 12、実装位置 216、SQL 23
- [`tests/test_native_sheets.py::test_native_sheet_http_version_and_refusal`](items/tests-test_native_sheets-py--test_native_sheet_http_version_and_refusal-3f9980ec90.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-249

配置形式・初期可視ID・重複ID・削除履歴・旧クライアントの喪失を拒否する。

- 前提　画面または表示部品を読み込める　複数シート・数式依存・版保存
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 10、実装位置 22、SQL 0
- [`tests/test_native_sheets.py::test_native_sheet_layout_contract_negatives`](items/tests-test_native_sheets-py--test_native_sheet_layout_contract_negatives-9ed2b7ea79.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-250

絶対・相対・範囲・名前付きの参照を別シートの行移動やコピーで正しく保持し、範囲外はREFにする。

- 前提　画面または表示部品を読み込める　複数シート・数式依存・版保存
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 15、実装位置 114、SQL 0
- [`tests/test_native_sheets.py::test_native_sheet_relative_cut_and_structural_references`](items/tests-test_native_sheets-py--test_native_sheet_relative_cut_and_structural_references-d395142199.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-251

表全体で式数・深さ・計算量を上限拒否し、未検証旧式の参照を拒否する。

- 前提　画面または表示部品を読み込める　複数シート・数式依存・版保存
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 4、実装位置 96、SQL 0
- [`tests/test_native_sheets.py::test_native_sheet_calculation_limits_and_unmanaged`](items/tests-test_native_sheets-py--test_native_sheet_calculation_limits_and_unmanaged-2083999fb9.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-252

別シートの明細集計・グラフ実値と参照元消失拒否を共通正本で照合する。

- 前提　画面または表示部品を読み込める　複数シート・数式依存・版保存
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 8、実装位置 143、SQL 0
- [`tests/test_native_sheets.py::test_native_sheet_cross_pivot_chart`](items/tests-test_native_sheets-py--test_native_sheet_cross_pivot_chart-052e04bf5a.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-253

UTF-8 BOMとCP932で同じ値を保ち、式に見える文字を評価せず、デコード不一致と構文不正を区別する。

- 前提　画面または表示部品を読み込める　Excel・CSVの型変換・容量・実行しないパーサー
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 17、実装位置 14、SQL 0
- [`tests/test_spreadsheet_import.py::test_spreadsheet_import_csv_encodings_typed_literals`](items/tests-test_spreadsheet_import-py--test_spreadsheet_import_csv_encodings_typed_literals-a90c71ebde.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-254

実xlsxのシート選択・範囲、値・日付・書式・結合・罫線・寸法と対応式を復元し、未対応は明示する。

- 前提　画面または表示部品を読み込める　Excel・CSVの型変換・容量・実行しないパーサー
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 26、実装位置 68、SQL 0
- [`tests/test_spreadsheet_import.py::test_spreadsheet_import_xlsx_styles_formula_and_loss`](items/tests-test_spreadsheet_import-py--test_spreadsheet_import_xlsx_styles_formula_and_loss-1f1559208b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-255

破損・マクロ・悪意のあるZIP/XML、範囲超過・不明計算値を拒否して一切確定しない。

- 前提　画面または表示部品を読み込める　Excel・CSVの型変換・容量・実行しないパーサー
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 13、実装位置 47、SQL 0
- [`tests/test_spreadsheet_import.py::test_spreadsheet_import_security_bounds_and_no_unknown_cache`](items/tests-test_spreadsheet_import-py--test_spreadsheet_import_security_bounds_and_no_unknown_cache-560d73505e.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-256

CSVの全型・文字数・区切り・空欄と、Excelの構成・共有文字・XML・未対応書式の境界を照合する。

- 前提　画面または表示部品を読み込める　Excel・CSVの型変換・容量・実行しないパーサー
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 25、実装位置 30、SQL 0
- [`tests/test_spreadsheet_import.py::test_spreadsheet_import_typed_and_package_boundaries`](items/tests-test_spreadsheet_import-py--test_spreadsheet_import_typed_and_package_boundaries-b33e07c76d.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-257

カスタム表示、色・配置・対角線、1904日付と参照範囲、未対応オブジェクトの位置を確認する。

- 前提　画面または表示部品を読み込める　Excel・CSVの型変換・容量・実行しないパーサー
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 17、実装位置 65、SQL 0
- [`tests/test_spreadsheet_import.py::test_spreadsheet_import_styles_dates_objects_and_formula_boundaries`](items/tests-test_spreadsheet_import-py--test_spreadsheet_import_styles_dates_objects_and_formula_boundarie-bde3f72a0f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-258

ブラウザーのxlsx/CSV原本が単体検査で使う同じ合成バイトであることを確認する。

- 前提　画面または表示部品を読み込める　Excel・CSVの型変換・容量・実行しないパーサー
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 4、実装位置 2、SQL 0
- [`tests/test_spreadsheet_import.py::test_spreadsheet_import_fixture_exact`](items/tests-test_spreadsheet_import-py--test_spreadsheet_import_fixture_exact-65fe7860bd.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-259

非表示・範囲外・他表を除外し、内参照式だけ再配置、外参照は既表示値に固定する。

- 前提　画面または表示部品を読み込める　公開表の出力・範囲・式・印刷と画像
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 12、実装位置 130、SQL 0
- [`tests/test_spreadsheet_export.py::test_spreadsheet_export_visible_projection_and_formula_scope`](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_visible_projection_and_formula_scope-11efd10443.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-260

xlsxの値・対応式・型・色・罫線・結合・寸法を実再読込しCSVの文字注入だけを防ぐ。

- 前提　画面または表示部品を読み込める　公開表の出力・範囲・式・印刷と画像
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 22、実装位置 168、SQL 0
- [`tests/test_spreadsheet_export.py::test_spreadsheet_export_excel_roundtrip_csv_injection`](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_excel_roundtrip_csv_injection-4ba6e9a20f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-261

集計・画像を実データから生成し、選択外や非表示参照のデータを含めない。

- 前提　画面または表示部品を読み込める　公開表の出力・範囲・式・印刷と画像
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 9、実装位置 135、SQL 0
- [`tests/test_spreadsheet_export.py::test_spreadsheet_export_pivot_chart_scope_and_image`](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_pivot_chart_scope_and_image-ef540ce4e7.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-262

用紙実寸・余白・見出しの繰り返し・結合分断拒否と表示値を保持する。

- 前提　画面または表示部品を読み込める　公開表の出力・範囲・式・印刷と画像
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 8、実装位置 134、SQL 0
- [`tests/test_spreadsheet_export.py::test_spreadsheet_export_print_plan_and_errors`](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_print_plan_and_errors-dcb49485db.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-263

全表示型・日付時刻・罫線線種・配置の書式を実Excelで保持し、非対応の損失を明示する。

- 前提　画面または表示部品を読み込める　公開表の出力・範囲・式・印刷と画像
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 18、実装位置 163、SQL 0
- [`tests/test_spreadsheet_export.py::test_spreadsheet_export_styles_values_and_boundaries`](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_styles_values_and_boundaries-d3a4eecda5.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-264

明細型・指定範囲の画像、未対応/失効元/別シート集計の拒否を確認する。

- 前提　画面または表示部品を読み込める　公開表の出力・範囲・式・印刷と画像
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 6、実装位置 128、SQL 0
- [`tests/test_spreadsheet_export.py::test_spreadsheet_export_chart_scope_boundaries`](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_chart_scope_boundaries-eebb83c20b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-265

ブラウザーの日本語PDF・式・秘密行/列・画像原本が純fixtureと同じ構造・値であることを確認する。

- 前提　画面または表示部品を読み込める　公開表の出力・範囲・式・印刷と画像
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 1、実装位置 152、SQL 0
- [`tests/test_spreadsheet_export.py::test_spreadsheet_export_browser_fixture_exact`](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_browser_fixture_exact-83fe7e4fdf.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-266

式・集計・グラフ・取込・UIの同一定数と、1,000行×20列に行ごとの式を置けることを確かめる。

- 前提　画面または表示部品を読み込める　表計算の容量・性能母集団・保存再送
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 10、実装位置 39、SQL 0
- [`tests/test_native_capacity.py::test_native_capacity_shared_contract_and_candidate`](items/tests-test_native_capacity-py--test_native_capacity_shared_contract_and_candidate-aab4d7568f.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-267

1,000行の表と集計・グラフは保存でき、追加の入力で正規化後500 KBを超えれば拒否する。

- 前提　画面または表示部品を読み込める　表計算の容量・性能母集団・保存再送
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 5、実装位置 75、SQL 0
- [`tests/test_native_capacity.py::test_native_capacity_backend_schema_and_storage`](items/tests-test_native_capacity-py--test_native_capacity_backend_schema_and_storage-da4df5a6d0.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-268

セル数、Unicode文字、式文字/トークン/参照/計算量の直前・一致・超過を実検査する。

- 前提　画面または表示部品を読み込める　表計算の容量・性能母集団・保存再送
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 11、実装位置 9、SQL 0
- [`tests/test_native_capacity.py::test_native_capacity_cells_text_and_formula_boundaries`](items/tests-test_native_capacity-py--test_native_capacity_cells_text_and_formula_boundaries-93ad867733.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-269

APIへ保存するセル数・Unicode文字数の直前/一致/超過を拒否境界で検査する。

- 前提　画面または表示部品を読み込める　表計算の容量・性能母集団・保存再送
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 4、実装位置 7、SQL 0
- [`tests/test_native_capacity.py::test_native_capacity_backend_cells_unicode_limit`](items/tests-test_native_capacity-py--test_native_capacity_backend_cells_unicode_limit-4f5ea490be.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-270

集計・グラフ・ZIP展開を同じ上限で拒否し、正規化保存容量の近傍を独立に確認する。

- 前提　画面または表示部品を読み込める　表計算の容量・性能母集団・保存再送
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 9、実装位置 47、SQL 0
- [`tests/test_native_capacity.py::test_native_capacity_pivot_chart_and_import_boundaries`](items/tests-test_native_capacity-py--test_native_capacity_pivot_chart_and_import_boundaries-d591fe5650.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-271

ブラウザーの測定母集団と純粋な合成原本が同じ内容であることを確認する。

- 前提　画面または表示部品を読み込める　表計算の容量・性能母集団・保存再送
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 2、実装位置 37、SQL 0
- [`tests/test_native_capacity.py::test_native_capacity_browser_fixture_exact`](items/tests-test_native_capacity-py--test_native_capacity_browser_fixture_exact-0d2085cfb2.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-272

応答消失後の同一ID・同一内容を読取で再送し、確定行/世代不変、別要求・旧版を拒否する。

- 前提　画面または表示部品を読み込める　表計算の容量・性能母集団・保存再送
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 論理種別　`audit`、`doc`、`field`、`governance`、`group`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 10、実装位置 142、SQL 20
- [`tests/test_native_capacity.py::test_native_capacity_idempotent_personal_retry`](items/tests-test_native_capacity-py--test_native_capacity_idempotent_personal_retry-e41d70bed0.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-273

参照5,000・実集計5,000・実点数1,000の直前・一致・超過を数え、上限を縮小しない。

- 前提　画面または表示部品を読み込める　表計算の容量・性能母集団・保存再送
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 6、実装位置 41、SQL 0
- [`tests/test_native_capacity.py::test_native_capacity_real_reference_pivot_chart_limits`](items/tests-test_native_capacity-py--test_native_capacity_real_reference_pivot_chart_limits-be6606b7fc.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-274

構文と限定四則式の再利用は変更入力・依存・上限を隠さず、各編集の完全再計算に一致する。

- 前提　画面または表示部品を読み込める　表計算の容量・性能母集団・保存再送
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 57、実装位置 120、SQL 0
- [`tests/test_native_capacity.py::test_native_capacity_syntax_cache_equivalence`](items/tests-test_native_capacity-py--test_native_capacity_syntax_cache_equivalence-92dfcad77e.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-275

親の旅費明細6,500→7,000と別明細8,100→9,900を製品コードなしで独立算出する。

- 前提　画面または表示部品を読み込める　旅費業務の独立期待と版・描画・証跡検証
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 9、実装位置 1、SQL 0
- [`tests/test_native_travel_journey.py::test_native_travel_independent_expectations`](items/tests-test_native_travel_journey-py--test_native_travel_independent_expectations-b464c7e1fd.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-276

式参照のずれ、古い集計、失われた罫線、誤った版と総計の参照ずれを、それぞれ証跡検査で拒否する。

- 前提　画面または表示部品を読み込める　旅費業務の独立期待と版・描画・証跡検証
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 3、実装位置 7、SQL 0
- [`tests/test_native_travel_journey.py::test_native_travel_receipt_mutants`](items/tests-test_native_travel_journey-py--test_native_travel_receipt_mutants-5d2f389428.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-277

二つの異なる旅費・幅を固定し、場面未実行・重複・偽の実機・狭幅スクロール欠落を拒否する。

- 前提　画面または表示部品を読み込める　旅費業務の独立期待と版・描画・証跡検証
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 5、実装位置 7、SQL 0
- [`tests/test_native_travel_journey.py::test_native_travel_receipt_missing_and_device`](items/tests-test_native_travel_journey-py--test_native_travel_receipt_missing_and_device-1300f174ee.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-278

実際の編集モデルで表変換・結合・罫線・式の複製・月別部署別集計・グラフの再計算が独立期待に一致する。

- 前提　画面または表示部品を読み込める　旅費業務の独立期待と版・描画・証跡検証
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 5、実装位置 157、SQL 0
- [`tests/test_native_travel_journey.py::test_native_travel_real_grid_and_derived`](items/tests-test_native_travel_journey-py--test_native_travel_real_grid_and_derived-242997b23c.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-279

実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。

- 前提　画面または表示部品を読み込める　旅費業務の独立期待と版・描画・証跡検証
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 3、実装位置 153、SQL 0
- [`tests/test_native_travel_journey.py::test_native_travel_actual_defect_observation`](items/tests-test_native_travel_journey-py--test_native_travel_actual_defect_observation-4be0e7203b.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-280

確定旅費の旧版と新版を区別し、営業の部署計と総計を検索・引用できる。添付と誤った計算の拒否も検証する。

- 前提　画面または表示部品を読み込める　旅費業務の独立期待と版・描画・証跡検証
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 論理種別　`audit`、`audit-trace`、`decision`、`doc`、`field`、`governance`、`group`、`index`、`outbox`、`personal-draft`、`policy`、`rev`
- 実測　検査式 25、実装位置 325、SQL 28
- [`tests/test_native_travel_journey.py::test_native_travel_http_version_and_citation`](items/tests-test_native_travel_journey-py--test_native_travel_http_version_and_citation-c278393211.md)
- 範囲外　この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

### UI-281

表の先頭・前後・末尾へ移動し、非表示行を除き結合範囲を同じページで読める。

- 前提　画面または表示部品を読み込める　表計算の容量・性能母集団・保存再送
- 仮定　登録された画面と入力を対象にする。実端末全機種の保証は含めない。
- 実測　検査式 12、実装位置 41、SQL 0
- [`tests/test_native_capacity.py::test_native_capacity_page_selection`](items/tests-test_native_capacity-py--test_native_capacity_page_selection-ed8122bbd4.md)
- 範囲外　テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。 この主張の独立命題を登録していないため、形式証明の対象外。 この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。 合成クライアントのHTTP操作を直接検査する条件ではない。

