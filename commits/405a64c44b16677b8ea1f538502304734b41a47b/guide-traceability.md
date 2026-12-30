# 受入条件と役割別の操作ガイド・画面追試

全769条件：利用者向け266、画面操作対象外503。
通常画面の登録 201/201条件。通常ガイド手順 199条件、公開ログイン手順 2条件。
隔離画面の登録 65/65条件。手順と撮影結果は表計算の専用索引に掲載します。
条件別の画面対応は全条件の操作・保存・権限境界の合格を意味しません。
画像のない条件を合格扱いせず、実行工程の成功と個別の画面・検査結果を区別します。
通常画面の個別ブラウザー観測点：201/201条件。
個別ブラウザー観測点未登録：0条件。画像・受入試験だけでは条件ごとの表示・保存・権限境界の全実測を保証しません。
[表計算の操作と受入条件・証跡（#186）](native-guide-traceability.md)（通常案内の件数に含めない）。
案内・画面の登録網羅：登録完了（操作別の意味的な保証は別途確認）。
検証元: `405a64c44b16677b8ea1f538502304734b41a47b`／実行ID: `52724018785`。全ブラウザー工程成功。


## 同一実行の条件別案内観測点

[Node実行範囲の明細](guide-node-ranges.json)
Nodeの実行範囲。assert式の評価結果や業務条件の合否、ブラウザー内部、物理端末の保証とは区別します。
登録観測点 536件／通常案内 201条件。次の表は実行範囲だけの集計です。
| 工程 | 全範囲 | 一部範囲 | 未実行範囲 | 未計測 |
| --- | ---: | ---: | ---: | ---: |
| demo | 2 | 0 | 0 | 0 |
| guides | 3 | 0 | 0 | 0 |
| intake | 18 | 0 | 0 | 0 |
| lifecycle | 2 | 0 | 0 | 0 |
| portal | 511 | 0 | 0 | 0 |

条件別内訳：全実行範囲あり 201件、一部実行範囲あり 0件、未実行範囲 0件、未計測 0件

実行範囲に未確認を含む通常条件：0件（実行範囲だけで合否・業務保証を判定しない）。

## 役割別の全画面索引

### 未ログイン

| 入口 | 受入条件 |
| --- | --- |
| ログイン（`/`） | [ACCESS-001](#access-001)、[ACCESS-015](#access-015) |

### 閲覧する人

| 入口 | 受入条件 |
| --- | --- |
| 操作履歴（`#/activity-history`） | [OPS-030](#ops-030)、[OPS-045](#ops-045)、[UI-036](#ui-036) |
| 文書（`#/documents`） | [ACCESS-003](#access-003)、[ACCESS-008](#access-008)、[ACCESS-009](#access-009)、[ACCESS-014](#access-014)、[ACCESS-023](#access-023)、[ACCESS-035](#access-035)、[ACCESS-040](#access-040)、[ACCESS-041](#access-041)、[ACCESS-046](#access-046)、[ACCESS-048](#access-048)、[KNOW-002](#know-002)、[KNOW-006](#know-006)、[KNOW-035](#know-035)、[KNOW-039](#know-039)、[KNOW-040](#know-040)、[PUB-001](#pub-001)、[PUB-039](#pub-039)、[PUB-041](#pub-041)、[PUB-042](#pub-042)、[PUB-046](#pub-046)、[PUB-047](#pub-047)、[PUB-048](#pub-048)、[PUB-049](#pub-049)、[PUB-050](#pub-050)、[PUB-052](#pub-052)、[PUB-187](#pub-187)、[PUB-189](#pub-189)、[QA-047](#qa-047)、[UI-003](#ui-003)、[UI-037](#ui-037)、[UI-054](#ui-054)、[UI-055](#ui-055)、[UI-056](#ui-056)、[UI-066](#ui-066)、[UI-067](#ui-067)、[UI-081](#ui-081)、[UI-084](#ui-084)、[UI-196](#ui-196)、[UI-197](#ui-197)、[UI-198](#ui-198)、[UI-199](#ui-199)、[UI-200](#ui-200)、[UI-204](#ui-204)、[UI-209](#ui-209)、[UI-213](#ui-213)、[UI-214](#ui-214)、[UI-221](#ui-221)、[UI-222](#ui-222)、[UI-226](#ui-226)、[UI-234](#ui-234)、[UI-235](#ui-235)、[UI-240](#ui-240)、[UI-248](#ui-248)、[UI-254](#ui-254)、[UI-259](#ui-259)、[UI-260](#ui-260)、[UI-261](#ui-261)、[UI-262](#ui-262)、[UI-280](#ui-280)、[UI-281](#ui-281) |
| 操作ガイド（`#/guide`） | [UI-002](#ui-002) |
| 公開通知（`#/notices`） | [ACCESS-029](#access-029)、[KNOW-006](#know-006)、[OPS-045](#ops-045)、[PUB-040](#pub-040)、[PUB-041](#pub-041)、[PUB-042](#pub-042)、[PUB-050](#pub-050)、[UI-061](#ui-061)、[UI-062](#ui-062) |
| 組織（`#/organization`） | [ACCESS-013](#access-013)、[ACCESS-043](#access-043)、[ACCESS-053](#access-053)、[ACCESS-054](#access-054)、[UI-003](#ui-003)、[UI-069](#ui-069) |
| 質問（`#/questions`） | [ACCESS-003](#access-003)、[KNOW-003](#know-003)、[KNOW-006](#know-006)、[KNOW-035](#know-035)、[KNOW-036](#know-036)、[KNOW-037](#know-037)、[KNOW-038](#know-038)、[KNOW-040](#know-040)、[PUB-042](#pub-042)、[PUB-050](#pub-050)、[UI-057](#ui-057)、[UI-080](#ui-080) |
| 閲覧申請（`#/requests`） | [ACCESS-008](#access-008)、[ACCESS-011](#access-011)、[ACCESS-014](#access-014)、[ACCESS-042](#access-042) |

### 執筆する人

| 入口 | 受入条件 |
| --- | --- |
| 閲覧状況（`#/activity`） | [OPS-051](#ops-051) |
| 操作履歴（`#/activity-history`） | 対象条件の個別登録なし |
| 文書（`#/documents`） | 対象条件の個別登録なし |
| 操作ガイド（`#/guide`） | 対象条件の個別登録なし |
| 公開通知（`#/notices`） | [PUB-040](#pub-040) |
| 組織（`#/organization`） | [UI-089](#ui-089) |
| 質問（`#/questions`） | 対象条件の個別登録なし |
| 閲覧申請（`#/requests`） | 対象条件の個別登録なし |
| レビュー（`#/reviews`） | [UI-092](#ui-092) |
| 編集・承認（`#/workspace`） | [ACCESS-004](#access-004)、[ACCESS-011](#access-011)、[ACCESS-012](#access-012)、[ACCESS-035](#access-035)、[ACCESS-044](#access-044)、[ACCESS-048](#access-048)、[KNOW-006](#know-006)、[KNOW-039](#know-039)、[PUB-001](#pub-001)、[PUB-002](#pub-002)、[PUB-003](#pub-003)、[PUB-004](#pub-004)、[PUB-033](#pub-033)、[PUB-034](#pub-034)、[PUB-036](#pub-036)、[PUB-038](#pub-038)、[PUB-042](#pub-042)、[PUB-046](#pub-046)、[PUB-047](#pub-047)、[PUB-048](#pub-048)、[PUB-050](#pub-050)、[PUB-051](#pub-051)、[PUB-187](#pub-187)、[PUB-188](#pub-188)、[PUB-189](#pub-189)、[PUB-190](#pub-190)、[PUB-455](#pub-455)、[PUB-456](#pub-456)、[PUB-457](#pub-457)、[PUB-458](#pub-458)、[PUB-459](#pub-459)、[PUB-460](#pub-460)、[PUB-461](#pub-461)、[PUB-462](#pub-462)、[PUB-463](#pub-463)、[PUB-464](#pub-464)、[PUB-466](#pub-466)、[PUB-470](#pub-470)、[PUB-471](#pub-471)、[PUB-472](#pub-472)、[PUB-473](#pub-473)、[PUB-474](#pub-474)、[PUB-475](#pub-475)、[PUB-476](#pub-476)、[PUB-477](#pub-477)、[PUB-478](#pub-478)、[PUB-479](#pub-479)、[PUB-480](#pub-480)、[PUB-481](#pub-481)、[PUB-482](#pub-482)、[PUB-483](#pub-483)、[PUB-484](#pub-484)、[PUB-485](#pub-485)、[PUB-486](#pub-486)、[PUB-487](#pub-487)、[PUB-488](#pub-488)、[PUB-489](#pub-489)、[PUB-490](#pub-490)、[PUB-491](#pub-491)、[PUB-492](#pub-492)、[PUB-493](#pub-493)、[PUB-494](#pub-494)、[PUB-495](#pub-495)、[PUB-496](#pub-496)、[PUB-497](#pub-497)、[PUB-498](#pub-498)、[PUB-499](#pub-499)、[PUB-500](#pub-500)、[PUB-501](#pub-501)、[PUB-502](#pub-502)、[PUB-503](#pub-503)、[PUB-504](#pub-504)、[PUB-505](#pub-505)、[PUB-506](#pub-506)、[PUB-507](#pub-507)、[PUB-508](#pub-508)、[PUB-509](#pub-509)、[PUB-510](#pub-510)、[PUB-511](#pub-511)、[PUB-512](#pub-512)、[PUB-513](#pub-513)、[PUB-514](#pub-514)、[PUB-515](#pub-515)、[PUB-516](#pub-516)、[PUB-517](#pub-517)、[PUB-518](#pub-518)、[PUB-519](#pub-519)、[PUB-520](#pub-520)、[PUB-521](#pub-521)、[PUB-522](#pub-522)、[PUB-523](#pub-523)、[PUB-524](#pub-524)、[PUB-525](#pub-525)、[PUB-526](#pub-526)、[PUB-527](#pub-527)、[PUB-528](#pub-528)、[PUB-529](#pub-529)、[PUB-530](#pub-530)、[PUB-531](#pub-531)、[PUB-532](#pub-532)、[PUB-533](#pub-533)、[PUB-534](#pub-534)、[PUB-535](#pub-535)、[PUB-536](#pub-536)、[PUB-537](#pub-537)、[PUB-538](#pub-538)、[QA-047](#qa-047)、[QA-133](#qa-133)、[QA-134](#qa-134)、[QA-141](#qa-141)、[UI-001](#ui-001)、[UI-003](#ui-003)、[UI-035](#ui-035)、[UI-052](#ui-052)、[UI-053](#ui-053)、[UI-057](#ui-057)、[UI-064](#ui-064)、[UI-065](#ui-065)、[UI-071](#ui-071)、[UI-073](#ui-073)、[UI-083](#ui-083)、[UI-086](#ui-086)、[UI-087](#ui-087)、[UI-187](#ui-187)、[UI-188](#ui-188)、[UI-189](#ui-189)、[UI-190](#ui-190)、[UI-191](#ui-191)、[UI-192](#ui-192)、[UI-193](#ui-193)、[UI-195](#ui-195)、[UI-196](#ui-196)、[UI-197](#ui-197)、[UI-198](#ui-198)、[UI-199](#ui-199)、[UI-200](#ui-200)、[UI-201](#ui-201)、[UI-202](#ui-202)、[UI-203](#ui-203)、[UI-204](#ui-204)、[UI-206](#ui-206)、[UI-207](#ui-207)、[UI-208](#ui-208)、[UI-209](#ui-209)、[UI-211](#ui-211)、[UI-212](#ui-212)、[UI-214](#ui-214)、[UI-216](#ui-216)、[UI-217](#ui-217)、[UI-218](#ui-218)、[UI-220](#ui-220)、[UI-221](#ui-221)、[UI-222](#ui-222)、[UI-223](#ui-223)、[UI-224](#ui-224)、[UI-225](#ui-225)、[UI-226](#ui-226)、[UI-227](#ui-227)、[UI-229](#ui-229)、[UI-230](#ui-230)、[UI-238](#ui-238)、[UI-239](#ui-239)、[UI-240](#ui-240)、[UI-244](#ui-244)、[UI-245](#ui-245)、[UI-247](#ui-247)、[UI-253](#ui-253)、[UI-254](#ui-254)、[UI-255](#ui-255)、[UI-266](#ui-266)、[UI-272](#ui-272)、[UI-278](#ui-278)、[UI-280](#ui-280)、[UI-281](#ui-281) |

### 承認する人

| 入口 | 受入条件 |
| --- | --- |
| 閲覧状況（`#/activity`） | 対象条件の個別登録なし |
| 操作履歴（`#/activity-history`） | [UI-036](#ui-036) |
| 文書（`#/documents`） | 対象条件の個別登録なし |
| 操作ガイド（`#/guide`） | 対象条件の個別登録なし |
| 公開通知（`#/notices`） | 対象条件の個別登録なし |
| 組織（`#/organization`） | [ACCESS-007](#access-007) |
| 質問（`#/questions`） | 対象条件の個別登録なし |
| 閲覧申請（`#/requests`） | [ACCESS-008](#access-008)、[ACCESS-010](#access-010)、[ACCESS-014](#access-014)、[ACCESS-035](#access-035)、[ACCESS-042](#access-042)、[ACCESS-045](#access-045)、[ACCESS-047](#access-047)、[ACCESS-048](#access-048)、[UI-003](#ui-003)、[UI-079](#ui-079) |
| レビュー（`#/reviews`） | [KNOW-004](#know-004)、[KNOW-005](#know-005)、[KNOW-007](#know-007)、[UI-001](#ui-001)、[UI-074](#ui-074)、[UI-075](#ui-075)、[UI-085](#ui-085)、[UI-091](#ui-091)、[UI-093](#ui-093) |
| 編集・承認（`#/workspace`） | [ACCESS-003](#access-003)、[ACCESS-010](#access-010)、[ACCESS-035](#access-035)、[ACCESS-047](#access-047)、[KNOW-005](#know-005)、[PUB-001](#pub-001)、[PUB-002](#pub-002)、[PUB-003](#pub-003)、[PUB-007](#pub-007)、[PUB-036](#pub-036)、[PUB-038](#pub-038)、[PUB-045](#pub-045)、[PUB-051](#pub-051)、[QA-029](#qa-029)、[QA-141](#qa-141)、[UI-078](#ui-078)、[UI-228](#ui-228)、[UI-230](#ui-230)、[UI-280](#ui-280) |

### 管理者

| 入口 | 受入条件 |
| --- | --- |
| 操作履歴（`#/activity-history`） | [OPS-045](#ops-045)、[OPS-063](#ops-063)、[QA-072](#qa-072)、[UI-036](#ui-036)、[UI-070](#ui-070) |
| 文書（`#/documents`） | 対象条件の個別登録なし |
| 操作ガイド（`#/guide`） | 対象条件の個別登録なし |
| 公開通知（`#/notices`） | [PUB-040](#pub-040)、[UI-068](#ui-068) |
| 組織（`#/organization`） | [ACCESS-006](#access-006)、[ACCESS-010](#access-010)、[ACCESS-013](#access-013)、[ACCESS-024](#access-024)、[ACCESS-025](#access-025)、[ACCESS-027](#access-027)、[ACCESS-028](#access-028)、[ACCESS-043](#access-043)、[ACCESS-046](#access-046)、[ACCESS-047](#access-047)、[ACCESS-054](#access-054)、[KNOW-039](#know-039)、[PUB-007](#pub-007)、[PUB-041](#pub-041)、[QA-072](#qa-072)、[UI-001](#ui-001)、[UI-057](#ui-057)、[UI-059](#ui-059)、[UI-060](#ui-060)、[UI-063](#ui-063)、[UI-082](#ui-082)、[UI-089](#ui-089) |
| 質問（`#/questions`） | 対象条件の個別登録なし |
| 閲覧申請（`#/requests`） | 対象条件の個別登録なし |
| メタデータ・承認設定（`#/settings`） | [ACCESS-004](#access-004)、[ACCESS-007](#access-007)、[ACCESS-009](#access-009)、[ACCESS-011](#access-011)、[ACCESS-012](#access-012)、[ACCESS-028](#access-028)、[UI-003](#ui-003)、[UI-072](#ui-072)、[UI-076](#ui-076)、[UI-077](#ui-077)、[UI-092](#ui-092) |

### 監査担当

| 入口 | 受入条件 |
| --- | --- |
| 閲覧状況（`#/activity`） | [KNOW-006](#know-006)、[OPS-030](#ops-030)、[OPS-051](#ops-051)、[OPS-053](#ops-053)、[OPS-059](#ops-059)、[PUB-050](#pub-050)、[QA-141](#qa-141)、[UI-003](#ui-003)、[UI-088](#ui-088) |
| 操作履歴（`#/activity-history`） | [OPS-063](#ops-063) |
| 文書（`#/documents`） | 対象条件の個別登録なし |
| 操作ガイド（`#/guide`） | 対象条件の個別登録なし |
| 公開通知（`#/notices`） | 対象条件の個別登録なし |
| 組織（`#/organization`） | 対象条件の個別登録なし |
| 質問（`#/questions`） | 対象条件の個別登録なし |
| 閲覧申請（`#/requests`） | 対象条件の個別登録なし |

## 条件別の操作案内と期待結果

### ACCESS-001
ログイン元でコードを交換したときだけ画面専用Cookieを発行し、更新資格はブラウザーに返さない。

受入テスト：`tests/test_operations.py::test_browser_session_exchange`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 未ログイン | ログイン | 社内アカウントでログインする |
- 受入テスト結果：合格（[実測1](items/tests-test_operations-py--test_browser_session_exchange-8cabb55e0c.md)）
- 公開ログイン手順：社内アカウントでログインを押して本人確認を行います。ログインが成功すると、最初に開こうとした画面へ進みます。
  - light：[実画面](screenshots/guide-images/100-login-light-original.png)・[操作箇所](screenshots/guide-images/100-login-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-login-dark-original.png)・[操作箇所](screenshots/guide-images/100-login-dark-marked.png)
- 画面：[ACCESS-001：社内アカウントでログインを押して本人確認を行います。ログインが成功すると、最初に開こうとした画面へ進みます。](screenshots/100-login.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.ok(signedCookie && signedCookie.httpOnly && signedCookie.secure)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 補足：ログイン前のため認証済み操作ガイドではなく公開手順として案内します。

### ACCESS-003
閲覧権の取消が一覧・検索・添付・作業版に反映される。

受入テスト：`tests/test_publication.py::test_visibility`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 閲覧権を失った文書と添付を開き直す |
| 閲覧する人 | 質問 | 検索と回答を確認する |
| 承認する人 | 編集・承認 | 作業版を開き直す |
- 受入テスト結果：合格（[実測1](items/tests-test_publication-py--test_visibility-e0d4cee9b6.md)）
- ガイド：閲覧する人／文書：引用した版への閲覧権を取り消された場合、以前の引用を開き直しても取得できません。文書一覧に戻り、閲覧できる文書を選びます。（100-revoked-citation）
  - light：[実画面](screenshots/guide-images/100-revoked-citation-light-original.png)・[操作箇所](screenshots/guide-images/100-revoked-citation-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-revoked-citation-dark-original.png)・[操作箇所](screenshots/guide-images/100-revoked-citation-dark-marked.png)
- 画面：[ACCESS-003：引用した版への閲覧権を取り消された場合、以前の引用を開き直しても取得できません。文書一覧に戻り、閲覧できる文書を選びます。](screenshots/100-revoked-citation.png)
- 追試観測点：工程 `lifecycle`、`tests/e2e/flows/revocation145.cjs`、`[revoked-attachment-guidance]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-004
上位方針の追加後は旧経路の承認を止め、現在の設定で再提出する。

受入テスト：`tests/test_publication.py::test_policy_changes`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | メタデータ・承認設定 | 全体の承認経路を設定する |
| 執筆する人 | 編集・承認 | 最新経路で再提出する |
- 受入テスト結果：合格（[実測1](items/tests-test_publication-py--test_policy_changes-1fb441cfa6.md)）
- ガイド：管理者／メタデータ・承認設定：項目ごとの公開範囲と全体の承認経路を設定します。（metadata）
  - light：[実画面](screenshots/guide-images/metadata-light-original.png)・[操作箇所](screenshots/guide-images/metadata-light-marked.png)
  - dark：[実画面](screenshots/guide-images/metadata-dark-original.png)・[操作箇所](screenshots/guide-images/metadata-dark-marked.png)
- 画面：[管理者が業務分類の公開範囲を保存すると設定一覧に反映される。](screenshots/metadata.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`[policy-limit-no-write]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`[policy-single-write]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.equal(actual.generation,oldPolicy.generation+1)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/settings_trace99.cjs`、`assert.equal(d[0].key,"policy/workflow")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/settings_trace99.cjs`、`assert.deepEqual(await api("approval-policy"),saved)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-006
上位部署のリーダーとプロジェクト所属を照合し設定の競合を止める。

受入テスト：`tests/test_controls.py::test_group_controls`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 組織 | 部署・プロジェクトと所属を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_controls-py--test_group_controls-10437c8a9a.md)）
- ガイド：管理者／組織：部署・プロジェクトを選び、所属とリーダーを確認します。（group）
  - light：[実画面](screenshots/guide-images/group-light-original.png)・[操作箇所](screenshots/guide-images/group-light-marked.png)
  - dark：[実画面](screenshots/guide-images/group-dark-original.png)・[操作箇所](screenshots/guide-images/group-dark-marked.png)
- 画面：[組織を保存すると一覧にプロジェクト名が表示される。](screenshots/group.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.equal(groupCreates.length, 0)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.deepEqual(groupCreates.map(payload => payload.members), [["writer"]])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.deepEqual(groupCreates.map(payload => payload.leaders), [["browser-user", "reviewer"]])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/admin_trace99.cjs`、`assert.deepEqual(next,{...prev,generation:prev.generation+1,name:"照合99確定組織"})`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-007
管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

受入テスト：`tests/test_governance.py::test_field_visibility`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | メタデータ・承認設定 | 項目の公開範囲を設定する |
| 承認する人 | 組織 | 所属員のプロジェクトを確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_field_visibility-781734ea48.md)）
- ガイド：承認する人／組織：上長は組織から所属員のプロジェクトを確認できます。所属者だけに公開される分類は、上長であっても該当の所属がなければ表示されません。（100-field-visibility）
  - light：[実画面](screenshots/guide-images/100-field-visibility-light-original.png)・[操作箇所](screenshots/guide-images/100-field-visibility-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-field-visibility-dark-original.png)・[操作箇所](screenshots/guide-images/100-field-visibility-dark-marked.png)
- 画面：[ACCESS-007：上長は組織から所属員のプロジェクトを確認できます。所属者だけに公開される分類は、上長であっても該当の所属がなければ表示されません。](screenshots/100-field-visibility.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`assert.ok(supervisor.some(g=>g.id===reportProject.id))`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`assert.ok(!supervisor.some(g=>g.id===restricted.id))`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`assert.equal(await row(managerPage,restricted.name).count(),0)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-008
閲覧申請者は進捗と差戻しを確認し、再申請して全段の承認を受けた後に本文と添付を読める。

受入テスト：`tests/test_governance.py::test_access_route`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 閲覧申請 | 進捗と差戻しを確認し再申請する |
| 承認する人 | 閲覧申請 | 担当段階を承認する |
| 閲覧する人 | 文書 | 本文・添付を読む |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_access_route-dc69bf977b.md)）
- ガイド：閲覧する人／閲覧申請：文書の一覧で閲覧を申請した後、現在の担当者と承認状況を確認します。（access-pending）
  - light：[実画面](screenshots/guide-images/access-pending-light-original.png)・[操作箇所](screenshots/guide-images/access-pending-light-marked.png)
  - dark：[実画面](screenshots/guide-images/access-pending-dark-original.png)・[操作箇所](screenshots/guide-images/access-pending-dark-marked.png)
- ガイド：承認する人／閲覧申請：申請者と承認経路を確認し、担当の段階で承認または差し戻します。（access-vote）
  - light：[実画面](screenshots/guide-images/access-vote-light-original.png)・[操作箇所](screenshots/guide-images/access-vote-light-marked.png)
  - dark：[実画面](screenshots/guide-images/access-vote-dark-original.png)・[操作箇所](screenshots/guide-images/access-vote-dark-marked.png)
- 画面：[承認後の閲覧申請には承認担当と処理者が表示される。](screenshots/access-approved.png)
- 画面：[閲覧申請者は中間承認後に次の担当と前段の処理者を確認できる。](screenshots/access-intermediate.png)
- 画面：[閲覧申請者は承認待ちの段階と担当を確認できる。](screenshots/access-pending.png)
- 画面：[担当する閲覧申請を開き、承認操作を確認できる。](screenshots/access-vote.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`await capture("access-intermediate")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.equal(await page.getByText(/承認待ち（/).count(),0)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`await page.getByText("復旧には手順書を使います。",{exact:true}).waitFor()`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-009
文書に付けた属性で公開一覧を絞り込み、非公開にした属性は一覧・本文・絞り込みから消える。

受入テスト：`tests/test_governance.py::test_governance_http`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 属性で絞り込む |
| 管理者 | メタデータ・承認設定 | 属性の公開範囲を変更する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_governance_http-ec2621405f.md)）
- ガイド：閲覧する人／文書：文書一覧の検索条件で表示を許可された分類を選び、「検索」を押します。アクセスできない属性や文書は結果に表示されません。（100-metadata-filter）
  - light：[実画面](screenshots/guide-images/100-metadata-filter-light-original.png)・[操作箇所](screenshots/guide-images/100-metadata-filter-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-metadata-filter-dark-original.png)・[操作箇所](screenshots/guide-images/100-metadata-filter-dark-marked.png)
- 画面：[ACCESS-009：許可された分類を選んで文書検索すると、選択した属性の結果を確認できる。](screenshots/100-metadata-filter.png)
- 画面：[閲覧申請者は承認待ちの段階と担当を確認できる。](screenshots/access-pending.png)
- 画面：[管理者が業務分類の公開範囲を保存すると設定一覧に反映される。](screenshots/metadata.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.equal((await changedMetadata).status(),200)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`await page.waitForURL(/tag=/)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.equal(await page.locator("#metadata-filter option:checked").innerText(),"運用")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/settings_trace99.cjs`、`assert.deepEqual(b.rows[fieldKey],[(a.rows[fieldKey]?.[0]??0)+1,result])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/settings_trace99.cjs`、`assert.deepEqual(readback,result)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-010
承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

受入テスト：`tests/test_governance.py::test_reassigned_reviewer`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 組織 | 承認担当者を変更する |
| 承認する人 | 編集・承認 | 作業版を開き直す |
| 承認する人 | 閲覧申請 | 申請一覧を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_reassigned_reviewer-5b008dcabf.md)）
- ガイド：承認する人／閲覧申請：担当者が変更された後は閲覧申請を開き直します。以前の担当者には対象申請や作業版が表示されず、承認できません。（100-reassigned-reviewer）
  - light：[実画面](screenshots/guide-images/100-reassigned-reviewer-light-original.png)・[操作箇所](screenshots/guide-images/100-reassigned-reviewer-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-reassigned-reviewer-dark-original.png)・[操作箇所](screenshots/guide-images/100-reassigned-reviewer-dark-marked.png)
- 画面：[ACCESS-010：担当者が変更された後は閲覧申請を開き直します。以前の担当者には対象申請や作業版が表示されず、承認できません。](screenshots/100-reassigned-reviewer.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`assert.equal(before.progress.can_vote,true)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`await call("lead",path(base)+"?workspace=true",403)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`assert.equal(await reviewPage.getByRole("heading",{name:title,exact:true}).count(),0)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-011
文書を直接閲覧に設定しても、上位部署で必須にした閲覧承認と所属条件を引き継ぐ。

受入テスト：`tests/test_governance.py::test_inherited_access_policy`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | メタデータ・承認設定 | 上位部署の閲覧承認を設定する |
| 執筆する人 | 編集・承認 | 文書の閲覧条件を設定する |
| 閲覧する人 | 閲覧申請 | 閲覧申請の経路を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_inherited_access_policy-28e2ac0d93.md)）
- ガイド：閲覧する人／閲覧申請：文書が直接閲覧の設定でも、上位部署の必須承認を引き継ぐ場合は閲覧申請が必要です。承認の担当と状況を確認し、承認後に文書を開きます。（100-inherited-approval）
  - light：[実画面](screenshots/guide-images/100-inherited-approval-light-original.png)・[操作箇所](screenshots/guide-images/100-inherited-approval-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-inherited-approval-dark-original.png)・[操作箇所](screenshots/guide-images/100-inherited-approval-dark-marked.png)
- 画面：[ACCESS-011：文書が直接閲覧の設定でも、上位部署の必須承認を引き継ぐ場合は閲覧申請が必要です。承認の担当と状況を確認し、承認後に文書を開きます。](screenshots/100-inherited-approval.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`assert.deepEqual(inheritedRequest.steps,["project_leader"])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`assert.ok((await table.innerText()).includes("承認待ち"))`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`assert.equal((await call("reader",path(inherited),200)).id,inherited.published)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`assert.ok(!(await call("reader","documents",200)).some(r=>r.id===inherited.id))`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-012
所属・役職による自動承認と部署への委任を設定し、上位の必須承認と所属変更を反映できる。

受入テスト：`tests/test_governance.py::test_conditional_approval`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | メタデータ・承認設定 | 承認条件と委任を設定する |
| 執筆する人 | 編集・承認 | 閲覧承認を省略する所属・役職を設定する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_conditional_approval-8db0f09da2.md)）
- ガイド：執筆する人／編集・承認：文書の公開条件・閲覧範囲から閲覧承認の担当と省略する役職・所属を設定します。上位の必須承認は省略されません。（100-conditional-approval）
  - light：[実画面](screenshots/guide-images/100-conditional-approval-light-original.png)・[操作箇所](screenshots/guide-images/100-conditional-approval-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-conditional-approval-dark-original.png)・[操作箇所](screenshots/guide-images/100-conditional-approval-dark-marked.png)
- 画面：[ACCESS-012：文書の公開条件・閲覧範囲から閲覧承認の担当と省略する役職・所属を設定します。上位の必須承認は省略されません。](screenshots/100-conditional-approval.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`assert.deepEqual(directorReq.steps,["admin"])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`assert.deepEqual(staffReq.steps,["admin",delegate.id])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`assert.deepEqual(selectedRoleIds,[director.id],"[conditional-auto-values-selected]")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`await call("lead",path(conditional),404)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`[conditional-settings-put]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`[conditional-settings-payload]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`[conditional-settings-once]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`[conditional-settings-readback]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-013
上位の属性値のリーダーは配下の所属を確認でき、公開値を参照する一般利用者には名簿を伏せる。

受入テスト：`tests/test_governance.py::test_metadata_descendants`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 組織 | 配下の所属を確認する |
| 閲覧する人 | 組織 | 閲覧可能な項目だけを確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_metadata_descendants-24349de3f5.md)）
- ガイド：閲覧する人／組織：公開された地域などの分類値は組織から確認できます。分類値を参照できるだけでは所属員の名簿は表示できません。（100-descendant-visibility）
  - light：[実画面](screenshots/guide-images/100-descendant-visibility-light-original.png)・[操作箇所](screenshots/guide-images/100-descendant-visibility-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-descendant-visibility-dark-original.png)・[操作箇所](screenshots/guide-images/100-descendant-visibility-dark-marked.png)
- 画面：[ACCESS-013：公開された地域などの分類値は組織から確認できます。分類値を参照できるだけでは所属員の名簿は表示できません。](screenshots/100-descendant-visibility.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`assert.ok(visible && !Object.hasOwn(visible,"members"))`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`assert.equal(await childRow.getByRole("button",{name:"所属一覧",exact:true}).count(),0)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/authorization_gap100.cjs`、`assert.ok(!(await childRow.innerText()).includes("writer"))`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-014
部署リーダーが既存の閲覧承認を取り消すと、本文・添付・検索へのアクセスが終了し、再度申請できる。

受入テスト：`tests/test_governance.py::test_revoke_document_access`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 承認する人 | 閲覧申請 | 既存の閲覧承認を取り消す |
| 閲覧する人 | 文書 | 本文・添付を再度開く |
| 閲覧する人 | 閲覧申請 | 再申請する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_revoke_document_access-2a6c864fcf.md)）
- ガイド：承認する人／閲覧申請：承認済みの閲覧申請を取り消す前に対象を確認して「取消を確定」を押します。取り消された利用者はその版を開き直せなくなり、必要な場合は改めて閲覧申請します。（100-access-revoked）
  - light：[実画面](screenshots/guide-images/100-access-revoked-light-original.png)・[操作箇所](screenshots/guide-images/100-access-revoked-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-access-revoked-dark-original.png)・[操作箇所](screenshots/guide-images/100-access-revoked-dark-marked.png)
- 画面：[ACCESS-014：既存の閲覧承認を取り消し、完了の案内と処理結果を確認する。](screenshots/100-access-revoked.png)
- 画面：[UI-036：取消済みの閲覧承認は状態と文書名を残し、承認リンクを表示しない。](screenshots/108-access-revoked-board.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`await capture("100-access-revoked"`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`await taskPage.getByText("この承認タスクを開けません。"`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/board_expired_access108.cjs`、`[board-expired-link]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-015
未ログインの利用者には、どのAPI操作でも本人確認を求める。

受入テスト：`tests/test_http_contracts.py::test_login_required`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 未ログイン | ログイン | 本人確認なしで業務画面へ進もうとする |
- 受入テスト結果：合格（[実測1](items/tests-test_http_contracts-py--test_login_required-GET--api-access-requests--19362282fd.md)、[実測2](items/tests-test_http_contracts-py--test_login_required-GET--api-activity--trace---4b7b8ce8ac.md)、[実測3](items/tests-test_http_contracts-py--test_login_required-GET--api-activity--d8abceb2ae.md)、[実測4](items/tests-test_http_contracts-py--test_login_required-GET--api-approval-policy--c4c077dfee.md)、[実測5](items/tests-test_http_contracts-py--test_login_required-GET--api-audit-records--c4b515ecaa.md)、[実測6](items/tests-test_http_contracts-py--test_login_required-GET--api-catalog--123f474e1a.md)、[実測7](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--key--attachments--name---c721322a44.md)、[実測8](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--key--audit--38e855209f.md)、[実測9](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--key--metrics--800809bff5.md)、[実測10](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--key--personal-draft--aad370879e.md)、[実測11](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--key--versions--revision---25ce444885.md)、[実測12](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--key--versions--3e941ae1b8.md)、[実測13](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--key---13c2905c89.md)、[実測14](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--d3cf346fc5.md)、[実測15](items/tests-test_http_contracts-py--test_login_required-GET--api-groups--key--members--5e1d4607c4.md)、[実測16](items/tests-test_http_contracts-py--test_login_required-GET--api-groups--d7b31ebbbe.md)、[実測17](items/tests-test_http_contracts-py--test_login_required-GET--api-inquiries--8f89a1d547.md)、[実測18](items/tests-test_http_contracts-py--test_login_required-GET--api-inquiry-threads--847927bf75.md)、[実測19](items/tests-test_http_contracts-py--test_login_required-GET--api-me--c56ae51781.md)、[実測20](items/tests-test_http_contracts-py--test_login_required-GET--api-messages--48392cdc46.md)、[実測21](items/tests-test_http_contracts-py--test_login_required-GET--api-metadata--83ae15b4fc.md)、[実測22](items/tests-test_http_contracts-py--test_login_required-GET--api-notices--a2863ad563.md)、[実測23](items/tests-test_http_contracts-py--test_login_required-GET--api-profile--27aeca479a.md)、[実測24](items/tests-test_http_contracts-py--test_login_required-GET--api-reviews--key---1f8edafbe5.md)、[実測25](items/tests-test_http_contracts-py--test_login_required-GET--api-rules--cd4d0ad040.md)、[実測26](items/tests-test_http_contracts-py--test_login_required-GET--api-shelf--77c1af33fd.md)、[実測27](items/tests-test_http_contracts-py--test_login_required-GET--api-usage--be8b5d61d8.md)、[実測28](items/tests-test_http_contracts-py--test_login_required-POST--api-access-requests--key--revocation--2c024e6236.md)、[実測29](items/tests-test_http_contracts-py--test_login_required-POST--api-access-requests--key--votes--8f0e1ddb22.md)、[実測30](items/tests-test_http_contracts-py--test_login_required-POST--api-access-requests--key--withdrawal--933213ab1b.md)、[実測31](items/tests-test_http_contracts-py--test_login_required-POST--api-activity--trace--inquiries--0d6937947e.md)、[実測32](items/tests-test_http_contracts-py--test_login_required-POST--api-answers--98d2bd7cd6.md)、[実測33](items/tests-test_http_contracts-py--test_login_required-POST--api-audit-export--89ac534eb2.md)、[実測34](items/tests-test_http_contracts-py--test_login_required-POST--api-bulletins--4d3f1c31f8.md)、[実測35](items/tests-test_http_contracts-py--test_login_required-POST--api-documents--key--access-requests--64e4a83879.md)、[実測36](items/tests-test_http_contracts-py--test_login_required-POST--api-documents--key--approval-preview--1a6db6fb11.md)、[実測37](items/tests-test_http_contracts-py--test_login_required-POST--api-documents--key--office--7bc9f1c293.md)、[実測38](items/tests-test_http_contracts-py--test_login_required-POST--api-documents--key--publication--cac7496f16.md)、[実測39](items/tests-test_http_contracts-py--test_login_required-POST--api-documents--key--revisions--f225a9e123.md)、[実測40](items/tests-test_http_contracts-py--test_login_required-POST--api-documents--key--votes--c3413a6873.md)、[実測41](items/tests-test_http_contracts-py--test_login_required-POST--api-documents--key--withdrawal--6be42ccd04.md)、[実測42](items/tests-test_http_contracts-py--test_login_required-POST--api-documents--b153c23373.md)、[実測43](items/tests-test_http_contracts-py--test_login_required-POST--api-groups--cc3c5d09b8.md)、[実測44](items/tests-test_http_contracts-py--test_login_required-POST--api-inquiry-threads--key---89d4089f91.md)、[実測45](items/tests-test_http_contracts-py--test_login_required-POST--api-invitations--9a4e52e8ca.md)、[実測46](items/tests-test_http_contracts-py--test_login_required-POST--api-organization-changes-preview--5953f0275e.md)、[実測47](items/tests-test_http_contracts-py--test_login_required-POST--api-organization-changes--806f91b815.md)、[実測48](items/tests-test_http_contracts-py--test_login_required-POST--api-rules--key--approve--2430953079.md)、[実測49](items/tests-test_http_contracts-py--test_login_required-POST--api-rules--key--reviews--82e5dad647.md)、[実測50](items/tests-test_http_contracts-py--test_login_required-POST--api-rules--d2f9c7d526.md)、[実測51](items/tests-test_http_contracts-py--test_login_required-POST--api-search--b4b593c828.md)、[実測52](items/tests-test_http_contracts-py--test_login_required-PUT--api-approval-policy--9538d5542a.md)、[実測53](items/tests-test_http_contracts-py--test_login_required-PUT--api-documents--key--personal-draft--14bc937347.md)、[実測54](items/tests-test_http_contracts-py--test_login_required-PUT--api-documents--key--settings--9fa9923d3f.md)、[実測55](items/tests-test_http_contracts-py--test_login_required-PUT--api-groups--key---9e95b8fb8a.md)、[実測56](items/tests-test_http_contracts-py--test_login_required-PUT--api-messages--key--read--4a2f1c0ee9.md)、[実測57](items/tests-test_http_contracts-py--test_login_required-PUT--api-metadata--key---ca0e91e5e3.md)、[実測58](items/tests-test_http_contracts-py--test_login_required-PUT--api-profile--bccb207894.md)、[実測59](items/tests-test_http_contracts-py--test_login_required-PUT--api-shelf--key---0405164bee.md)）
- 公開ログイン手順：ログインしていないときは、業務画面のURLを直接開いてもログイン画面が表示されます。社内アカウントで本人確認してから進みます。
  - light：[実画面](screenshots/guide-images/100-login-required-light-original.png)・[操作箇所](screenshots/guide-images/100-login-required-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-login-required-dark-original.png)・[操作箇所](screenshots/guide-images/100-login-required-dark-marked.png)
- 画面：[ACCESS-015：ログインしていないときは、業務画面のURLを直接開いてもログイン画面が表示されます。社内アカウントで本人確認してから進みます。](screenshots/100-login-required.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`await separate.getByRole("heading",{name:"文継にログイン"}).waitFor()`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 補足：ログイン前のため認証済み操作ガイドではなく公開手順として案内します。

### ACCESS-023
本人確認時と異なるタブの認証状態で更新せず、以前の応答で新しいログインを消さない。

受入テスト：`tests/test_operations.py::test_tab_session_binding`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 別タブでログイン・ログアウトし画面を更新する |
- 受入テスト結果：合格（[実測1](items/tests-test_operations-py--test_tab_session_binding-f12fcf2b8b.md)）
- ガイド：閲覧する人／文書：同じブラウザーの別タブでログイン・ログアウトすると、他のタブにも切り替えが反映されます。画面上部の利用者名が切り替わったことを確認します。（100-account-switch）
  - light：[実画面](screenshots/guide-images/100-account-switch-light-original.png)・[操作箇所](screenshots/guide-images/100-account-switch-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-account-switch-dark-original.png)・[操作箇所](screenshots/guide-images/100-account-switch-dark-marked.png)
- 画面：[ACCESS-023：同じブラウザーの別タブでログイン・ログアウトすると、他のタブにも切り替えが反映されます。画面上部の利用者名が切り替わったことを確認します。](screenshots/100-account-switch.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.equal(who,"second-reader")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-024
同名の利用者を別IDで扱い、部署の直接所属・配下の所属と氏名の開示を区別する。

受入テスト：`tests/test_governance.py::test_directory_membership`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 組織 | 所属一覧と氏名・表示名を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_directory_membership-adbfa5969e.md)）
- ガイド：管理者／組織：組織の所属一覧を開くと、所属区分・所属先・氏名・表示名・利用者ID・役割・利用状態を別々に確認できます。氏名だけで利用者を判断せず、利用者IDと利用状態を確認します。（100-roster-identity）
  - light：[実画面](screenshots/guide-images/100-roster-identity-light-original.png)・[操作箇所](screenshots/guide-images/100-roster-identity-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-roster-identity-dark-original.png)・[操作箇所](screenshots/guide-images/100-roster-identity-dark-marked.png)
- 画面：[ACCESS-024：組織の所属一覧を開くと、所属区分・所属先・氏名・表示名・利用者ID・役割・利用状態を別々に確認できます。氏名だけで利用者を判断せず、利用者IDと利用状態を確認します。](screenshots/100-roster-identity.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.deepEqual([directCells[0],directCells[1],directCells[4],directCells[5],directCells[6]],["直接","開発","writer","メンバー","有効"])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/suspension111.cjs`、`assert.equal(roster.find(row=>row.subject===target).status,"利用停止")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/suspension111.cjs`、`assert.equal(roster.find(row=>row.subject===peer).status,"有効")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/suspension111.cjs`、`assert.deepEqual(await row.getByRole("cell").allTextContents(),["直接",delegated.name,names.name,names.display_name,subject,role,status])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-025
招待は管理者に限定し、氏名・表示名を持つ結果を同じ利用者IDに安全に再登録できる。

受入テスト：`tests/test_governance.py::test_directory_invitation`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 組織 | 利用者を招待する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_directory_invitation-4194404dd0.md)）
- ガイド：管理者／組織：組織の「利用者を招待」を開き、メールアドレス、氏名、表示名を入力します。「招待を送る」を押して受付の表示を確認します。（94-invite-accepted）
  - light：[実画面](screenshots/guide-images/94-invite-accepted-light-original.png)・[操作箇所](screenshots/guide-images/94-invite-accepted-light-marked.png)
  - dark：[実画面](screenshots/guide-images/94-invite-accepted-dark-original.png)・[操作箇所](screenshots/guide-images/94-invite-accepted-dark-marked.png)
- 画面：[UI-063：招待のメールアドレス形式の誤りを入力欄で知らせ、修正先にフォーカスを戻す。](screenshots/115-invite-invalid.png)
- 画面：[ACCESS-025：再試行で合成の201応答を受けた後に招待の完了を表示する。実際の送信や配達を示すものではない。](screenshots/94-invite-accepted.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/invitation115.cjs`、`[invite-boundary-once]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/invitation115.cjs`、`assert.deepEqual(await result.json(),accepted)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/admin_trace99.cjs`、`assert.deepEqual(d[0].after[1],{id:"trace99-invite-subject",name:inviteBody.name,display_name:inviteBody.display_name})`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/admin_trace99.cjs`、`await api("invitations","POST",inviteBody,403,ordinary)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-027
移管前に配下・文書・参照を確認し、古い承認を失効させ、再送・削除で監査を重複させない。

受入テスト：`tests/test_governance.py::test_move_and_remove_group`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 組織 | 組織の移管・削除前に影響を確認して確定する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_move_and_remove_group-f0da98076b.md)）
- ガイド：管理者／組織：「組織と管理権限の変更」で「移管」を選び、対象の組織IDと移管先部署を指定します。「影響範囲を確認」で配下組織・文書・参照を確認します。内容に問題がなければ「変更を確定」、保存しない場合は「変更を取り消す」を押します。（org-transfer）
  - light：[実画面](screenshots/guide-images/org-transfer-light-original.png)・[操作箇所](screenshots/guide-images/org-transfer-light-marked.png)
  - dark：[実画面](screenshots/guide-images/org-transfer-dark-original.png)・[操作箇所](screenshots/guide-images/org-transfer-dark-marked.png)
- 画面：[UI-060：組織の移管先と影響範囲を確定前に確認し、取り消せる。](screenshots/org-transfer.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`[org-transfer-no-mutation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_evidence94.cjs`、`assert.deepEqual([audit.command,audit.actor,audit.id,audit.impact.receipt]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_evidence94.cjs`、`assert.equal(await parent.inputValue(),department.id)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-028
管理権限の剥奪を次の要求で反映し、自己剥奪、古い確認結果と非権限者による再送を拒否する。

受入テスト：`tests/test_governance.py::test_admin_role_change`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 組織 | 管理権限を変更する |
| 管理者 | メタデータ・承認設定 | 設定を開き直す |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_admin_role_change-f5796e4993.md)）
- ガイド：管理者／組織：管理権限を変更する際は対象者と影響範囲を確認します。管理権限を失った本人は設定画面を開き直しても管理操作を行えません。（94-role-revoked）
  - light：[実画面](screenshots/guide-images/94-role-revoked-light-original.png)・[操作箇所](screenshots/guide-images/94-role-revoked-light-marked.png)
  - dark：[実画面](screenshots/guide-images/94-role-revoked-dark-original.png)・[操作箇所](screenshots/guide-images/94-role-revoked-dark-marked.png)
- 画面：[ACCESS-028：管理権限を失った本人が設定画面を再読み込みすると、権限がないことを案内して管理操作を表示しない。](screenshots/94-role-revoked.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`await rolePreview("付与")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`await rolePreview("剥奪")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.equal(afterRevoke.status(),200)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.equal(await roleTab.getByRole("button",{name:"メタデータ項目を追加"}).count(),0)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-029
公開通知には閲覧者が参照できる部署・プロジェクト名だけを表示する。

受入テスト：`tests/test_governance.py::test_notification_organizations`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 公開通知 | 通知に表示される部署・プロジェクトを確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_notification_organizations-cc16b8e81d.md)）
- ガイド：閲覧する人／公開通知：公開通知で文書名と所属の表示を確認します。参照できないプロジェクトの名称は表示されません。通知の表示だけで他の所属の権限が付与されるわけではありません。（94-notice-outsider）
  - light：[実画面](screenshots/guide-images/94-notice-outsider-light-original.png)・[操作箇所](screenshots/guide-images/94-notice-outsider-light-marked.png)
  - dark：[実画面](screenshots/guide-images/94-notice-outsider-dark-original.png)・[操作箇所](screenshots/guide-images/94-notice-outsider-dark-marked.png)
- 画面：[ACCESS-029：所属する責任者には公開通知に部署とプロジェクトの両方を表示する。](screenshots/94-notice-member.png)
- 画面：[ACCESS-029：所属していない閲覧者には同じ公開通知で部署名だけを表示する。](screenshots/94-notice-outsider.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`assert.deepEqual(row.organizations,names)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`if(!member)assert.ok(!JSON.stringify(row).includes(privateName))`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`if(!member)assert.ok(!(await browserPage.locator("body").innerText()).includes(privateName))`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-035
公開版・作業版・承認の旧新URLと件名を復元し、種類・長さが不正な識別子を拒否する。

受入テスト：`tests/architecture/test_portal.py::test_task_share_routes`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 共有URLで本文を開く |
| 執筆する人 | 編集・承認 | 作業版への共有URLを開く |
| 承認する人 | 閲覧申請 | 閲覧承認への共有URLを開く |
| 承認する人 | 編集・承認 | 共有された申請版のURLから担当する公開承認を開く |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_task_share_routes-13d703f0ee.md)）
- ガイド：閲覧する人／文書：公開文書を開いて「文書名とリンクをコピー」を押します。共有先の利用者がURLを開くと、許可される文書と版だけを表示します。承認タスクの共有も現在の権限に従います。（100-share-link）
  - light：[実画面](screenshots/guide-images/100-share-link-light-original.png)・[操作箇所](screenshots/guide-images/100-share-link-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-share-link-dark-original.png)・[操作箇所](screenshots/guide-images/100-share-link-dark-marked.png)
- ガイド：承認する人／編集・承認：「公開承認の件名とリンクをコピー」して共有します。担当者はURLから指定された申請版と担当状況を確認します。閲覧権や承認資格を持たない人は承認できません。（100-share-publication-task）
  - light：[実画面](screenshots/guide-images/100-share-publication-task-light-original.png)・[操作箇所](screenshots/guide-images/100-share-publication-task-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-share-publication-task-dark-original.png)・[操作箇所](screenshots/guide-images/100-share-publication-task-dark-marked.png)
- ガイド：承認する人／閲覧申請：「閲覧承認の件名とリンクをコピー」して共有します。担当者はURLから指定された閲覧申請、申請者と承認状況を確認します。許可されていない人はタスクを開けません。（100-share-access-task）
  - light：[実画面](screenshots/guide-images/100-share-access-task-light-original.png)・[操作箇所](screenshots/guide-images/100-share-access-task-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-share-access-task-dark-original.png)・[操作箇所](screenshots/guide-images/100-share-access-task-dark-marked.png)
- 画面：[ACCESS-035：公開文書の件名とリンクをコピーし、許可された現行公開版を開く。](screenshots/100-share-link.png)
- 画面：[ACCESS-035：「公開承認の件名とリンクをコピー」して共有します。担当者はURLから指定された申請版と担当状況を確認します。閲覧権や承認資格を持たない人は承認できません。](screenshots/100-share-publication-task.png)
- 画面：[ACCESS-035：「閲覧承認の件名とリンクをコピー」して共有します。担当者はURLから指定された閲覧申請、申請者と承認状況を確認します。許可されていない人はタスクを開けません。](screenshots/100-share-access-task.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.match(publicationLink`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/share_task100.cjs`、`[share-publication-pinned-revision]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/share_task100.cjs`、`[share-access-task-pinned-id]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/share_task100.cjs`、`[share-access-other-actor-excluded]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/share_task100.cjs`、`[share-links-no-write]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/share_task100.cjs`、`[share-links-business-rows-unchanged]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/share_task100.cjs`、`[share-publication-other-actor-denied]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/share_task100.cjs`、`[share-links-originals-unchanged]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/share_task100.cjs`、`[share-publication-denied-no-side-effects]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/share_task100.cjs`、`[share-access-denied-no-side-effects]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-040
非公開添付をキャッシュさせず、取消後の最初の取得で拒否し、機密URLを応答・ログに出さない。

受入テスト：`tests/test_model_authorization.py::test_attachment_revocation_window`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 取消直後に同じ版の添付を開く |
- 受入テスト結果：合格（[実測1](items/tests-test_model_authorization-py--test_attachment_revocation_window-d650417cfd.md)）
- ガイド：閲覧する人／文書：添付ファイルを取得するときに閲覧権を失っていたら、一覧から文書を開き直します。権限がなくなった版や添付は取得できません。（94-reader-revoked）
  - light：[実画面](screenshots/guide-images/94-reader-revoked-light-original.png)・[操作箇所](screenshots/guide-images/94-reader-revoked-light-marked.png)
  - dark：[実画面](screenshots/guide-images/94-reader-revoked-dark-original.png)・[操作箇所](screenshots/guide-images/94-reader-revoked-dark-marked.png)
- 画面：[ACCESS-040：閲覧承認の取消直後、同じ版の添付を取得できず、文書一覧からの開き直しを案内する。](screenshots/94-reader-revoked.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`assert.equal(file.status(),200)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`assert.equal(denied.status(),404)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`assert.ok(!(await denied.body()).includes(Buffer.from("abc")))`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`assert.equal(downloads,0)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-041
別接続で確定した取消・所属変更・新版公開を返却前に反映し、変更がなければ閲覧できる。

受入テスト：`tests/test_model_authorization.py::test_revocation_during_read`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 閲覧中に別接続の取消・改訂後を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_model_authorization-py--test_revocation_during_read-replace-answers--d7e337b110.md)、[実測2](items/tests-test_model_authorization-py--test_revocation_during_read-replace-attachment--2f118fabcb.md)、[実測3](items/tests-test_model_authorization-py--test_revocation_during_read-replace-document--71d693378a.md)、[実測4](items/tests-test_model_authorization-py--test_revocation_during_read-replace-search--7416a34527.md)、[実測5](items/tests-test_model_authorization-py--test_revocation_during_read-revoke-answers--d4df79ef4a.md)、[実測6](items/tests-test_model_authorization-py--test_revocation_during_read-revoke-attachment--882d02dfa4.md)、[実測7](items/tests-test_model_authorization-py--test_revocation_during_read-revoke-document--d8d7c55ec2.md)、[実測8](items/tests-test_model_authorization-py--test_revocation_during_read-revoke-search--2c1b9ce923.md)、[実測9](items/tests-test_model_authorization-py--test_revocation_during_read-transfer-answers--747fd85317.md)、[実測10](items/tests-test_model_authorization-py--test_revocation_during_read-transfer-attachment--fe630d7592.md)、[実測11](items/tests-test_model_authorization-py--test_revocation_during_read-transfer-document--6335c08e4c.md)、[実測12](items/tests-test_model_authorization-py--test_revocation_during_read-transfer-search--88e5b658f1.md)、[実測13](items/tests-test_model_authorization-py--test_revocation_during_read-unchanged-answers--09f7f8d769.md)、[実測14](items/tests-test_model_authorization-py--test_revocation_during_read-unchanged-attachment--a699dc7484.md)、[実測15](items/tests-test_model_authorization-py--test_revocation_during_read-unchanged-document--f9acfbacd6.md)、[実測16](items/tests-test_model_authorization-py--test_revocation_during_read-unchanged-search--c597ce9f43.md)）
- ガイド：閲覧する人／文書：文書を開いたまま別の利用者に閲覧権を取り消された場合、同じ版の添付を取得できません。文書一覧から開き直します。（100-revoked-midread）
  - light：[実画面](screenshots/guide-images/100-revoked-midread-light-original.png)・[操作箇所](screenshots/guide-images/100-revoked-midread-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-revoked-midread-dark-original.png)・[操作箇所](screenshots/guide-images/100-revoked-midread-dark-marked.png)
- 画面：[ACCESS-041：文書を開いたまま別の利用者に閲覧権を取り消された場合、同じ版の添付を取得できません。文書一覧から開き直します。](screenshots/100-revoked-midread.png)
- 追試観測点：工程 `lifecycle`、`tests/e2e/flows/revocation145.cjs`、`[shelf-access-current]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-042
閲覧申請の取下げと差戻しの後に本人だけが理由を読め、前回の決裁を次の申請に使えない。

受入テスト：`tests/test_governance.py::test_access_withdrawal`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 閲覧申請 | 閲覧申請を取り下げ、理由と再申請を確認する |
| 承認する人 | 閲覧申請 | 申請を差し戻す |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_access_withdrawal-b82b69dd45.md)）
- ガイド：閲覧する人／閲覧申請：承認待ちの自分の申請で「閲覧申請を取り下げる」を押します。取り下げの完了を確認し、再び必要になったら「再申請」を押して新しい承認状況を確認します。（94-access-withdrawn）
  - light：[実画面](screenshots/guide-images/94-access-withdrawn-light-original.png)・[操作箇所](screenshots/guide-images/94-access-withdrawn-light-marked.png)
  - dark：[実画面](screenshots/guide-images/94-access-withdrawn-dark-original.png)・[操作箇所](screenshots/guide-images/94-access-withdrawn-dark-marked.png)
- 画面：[ACCESS-042：申請者が自分の閲覧申請を取り下げると、完了の案内と再申請の操作が表示される。](screenshots/94-access-withdrawn.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`await capture("94-access-withdrawn"`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`await button("再申請").click()`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`await page.getByText("承認待ち（1/2段階・管理者）"`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-043
本人情報の同時更新と権限の混入を防ぎ、利用停止後は既存セッション・同名者・古い確認票を区別する。

受入テスト：`tests/test_governance.py::test_profile_suspension`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 組織 | 本人のプロフィールを保存する |
| 管理者 | 組織 | 利用停止を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_profile_suspension-0df5716528.md)）
- ガイド：閲覧する人／組織：「自分のプロフィールを確認」を押し、氏名と表示名を入力して「プロフィールを保存」を押します。更新後にもう一度開き、保存した表示名を確認します。（94-profile-saved）
  - light：[実画面](screenshots/guide-images/94-profile-saved-light-original.png)・[操作箇所](screenshots/guide-images/94-profile-saved-light-marked.png)
  - dark：[実画面](screenshots/guide-images/94-profile-saved-dark-original.png)・[操作箇所](screenshots/guide-images/94-profile-saved-dark-marked.png)
- 画面：[ACCESS-043：本人のプロフィールを保存し、開き直すと更新した表示名が入力欄にある。](screenshots/94-profile-saved.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/profile_conflict111.cjs`、`[profile-conflict-no-overwrite]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/suspension111.cjs`、`assert.equal(denied.detail,"このアカウントの利用は停止されています。")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/suspension111.cjs`、`assert.equal((await api(peerToken,"profile",200)).display_name,names.display_name)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/suspension111.cjs`、`assert.equal(roster.find(row=>row.subject===target).status,"利用停止")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-044
文書管理者は未保存の条件で次回の公開・閲覧経路を試行し、旧申請と全保存行を変えずに確認できる。

受入テスト：`tests/test_approval_preview.py::test_approval_preview`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 未保存の条件で次回の公開・閲覧経路を試行する |
- 受入テスト結果：合格（[実測1](items/tests-test_approval_preview-py--test_approval_preview-647f759ad6.md)）
- ガイド：執筆する人／編集・承認：文書の承認条件を編集し、「承認経路の試行」を開いて申請者を指定します。「保存せず承認経路を試行」で次回の条件と進行中の旧申請の経路を見比べます。試行だけでは保存されません。（105-route-trial-1280）
  - light：[実画面](screenshots/guide-images/105-route-trial-1280-light-original.png)・[操作箇所](screenshots/guide-images/105-route-trial-1280-light-marked.png)
  - dark：[実画面](screenshots/guide-images/105-route-trial-1280-dark-original.png)・[操作箇所](screenshots/guide-images/105-route-trial-1280-dark-marked.png)
- 画面：[ACCESS-044：全体・部署・順次の継承経路の試行と旧申請の再申請案内（1280px）。](screenshots/105-graph-layer-trial-1280.png)
- 画面：[ACCESS-044：全体・部署・順次の継承経路の試行と旧申請の再申請案内（390px）。](screenshots/105-graph-layer-trial-390.png)
- 画面：[ACCESS-044：未保存の条件で次回経路を試行し、申請中の経路と比較する（1280px）。](screenshots/105-route-trial-1280.png)
- 画面：[ACCESS-044：未保存の条件で次回経路を試行し、申請中の経路と比較する（390px）。](screenshots/105-route-trial-390.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/approval_preview105.cjs`、`assert.deepEqual(shown.saved.publication,saved)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/approval_preview105.cjs`、`assert.deepEqual(shown.candidate.publication,candidate)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/approval_preview105.cjs`、`[approval-preview-invalidated-on-edit]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/approval_preview105.cjs`、`assert.equal(persisted.settings.sequence,submitted.sequence)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-045
閲覧承認は並列段階と条件付き段階の全決定を待ち、担当資格の喪失・再送・別文書の干渉を拒む。

受入テスト：`tests/test_approval_graph.py::test_parallel_access_graph`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 承認する人 | 閲覧申請 | 並列段階を選択し閲覧承認する |
- 受入テスト結果：合格（[実測1](items/tests-test_approval_graph-py--test_parallel_access_graph-a--deb420cedd.md)、[実測2](items/tests-test_approval_graph-py--test_parallel_access_graph-b--c8396affbe.md)）
- ガイド：承認する人／閲覧申請：並列承認が有効な環境では、閲覧申請の図に自分が判断できる段階が表示されます。対象段階を選択し承認すると、残りの段階が終わるまで閲覧権は付与されません。（105-graph-access-1280）
  - light：[実画面](screenshots/guide-images/105-graph-access-1280-light-original.png)・[操作箇所](screenshots/guide-images/105-graph-access-1280-light-marked.png)
  - dark：[実画面](screenshots/guide-images/105-graph-access-1280-dark-original.png)・[操作箇所](screenshots/guide-images/105-graph-access-1280-dark-marked.png)
- 画面：[ACCESS-045：閲覧承認で自分が判断できる並列段階を表示する（1280px）。](screenshots/105-graph-access-1280.png)
- 画面：[ACCESS-045：閲覧承認で自分が判断できる並列段階を表示する（390px）。](screenshots/105-graph-access-390.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/approval_graph105.cjs`、`assert.equal((await verified.json()).status,stage==="s1"?"承認済み":"承認待ち")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/approval_graph105.cjs`、`assert.equal((await api(path,"GET",undefined,reader)).id,proposal.draft)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/approval_graph_layers105.cjs`、`assert.deepEqual(routeIds(access.steps.map(decoded)),routeIds(trial.candidate.access_graph))`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/approval_graph_layers105.cjs`、`assert.equal(voted.status,stage===dept.id+"/s1"?"承認済み":"承認待ち")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-046
停止前に所属外の審査・委任・既承認の影響を照合し、古い票と停止後の経路を拒否する。同名の別人と残る管理者の操作を保持する。

受入テスト：`tests/test_governance.py::test_suspension_approval_impact`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 組織 | 利用停止の影響を確認して確定する |
| 閲覧する人 | 文書 | 別タブで利用停止後の状態を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_suspension_approval_impact-445ed13368.md)）
- ガイド：管理者／組織：利用停止の影響範囲で所属外の審査、委任された申請、承認済みの閲覧権を照合します。確認中に内容が変わった場合は最新の影響範囲を取り直します。（100-suspension-impact）
  - light：[実画面](screenshots/guide-images/100-suspension-impact-light-original.png)・[操作箇所](screenshots/guide-images/100-suspension-impact-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-suspension-impact-dark-original.png)・[操作箇所](screenshots/guide-images/100-suspension-impact-dark-marked.png)
- 画面：[ACCESS-046：利用停止の影響範囲で所属外の審査、委任された申請、承認済みの閲覧権を照合します。確認中に内容が変わった場合は最新の影響範囲を取り直します。](screenshots/100-suspension-impact.png)
- 画面：[ACCESS-046：停止対象の所属外公開審査・委任申請・承認済み閲覧権と操作中の管理者を確認する。](screenshots/111-suspension-impact.png)
- 画面：[ACCESS-046：同一の既存セッションを保持していた別タブも閉じ、停止後に旧操作を送らない。](screenshots/111-suspension-other-tab.png)
- 画面：[ACCESS-046：利用停止後の既存タブから保存を試みると拒否され、プロフィール編集を閉じてログイン画面に戻る。](screenshots/111-suspension-session.png)
- 画面：[ACCESS-046：確認中に審査が進んだ旧影響票を拒否し、最新の影響範囲を明示して再確認する。](screenshots/111-suspension-stale-impact.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/suspension111.cjs`、`[suspension-direct-impact]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/suspension111.cjs`、`[suspension-delegated-impact]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/suspension111.cjs`、`[suspension-grant-impact]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/suspension111.cjs`、`assert.deepEqual(applied.impact,after)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/suspension111.cjs`、`assert.equal((await staleDecision).status(),409)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-047
順次とDAGの停止・移管後の既投票と未投票を照合し、残る担当者による正当な承認だけを認める。

受入テスト：`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 組織 | 停止・移管後の承認資格を確認する |
| 承認する人 | 編集・承認 | 順次・並列の残る段階を承認する |
| 承認する人 | 閲覧申請 | 順次・並列の閲覧承認を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-positive-access-False--51b6c69157.md)、[実測2](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-positive-access-True--7c3633135b.md)、[実測3](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-positive-publication-Fals-b8914339cc.md)、[実測4](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-positive-publication-True-4052fb7459.md)、[実測5](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-unvoted-negative-access-F-009991871d.md)、[実測6](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-unvoted-negative-access-T-6181538bd5.md)、[実測7](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-unvoted-negative-publicat-772f8d393b.md)、[実測8](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-unvoted-negative-publicat-fa94b21e9f.md)、[実測9](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-voted-negative-access-Fal-a92c500a53.md)、[実測10](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-voted-negative-access-Tru-cfddde4d7b.md)、[実測11](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-voted-negative-publicatio-efc16ca392.md)、[実測12](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-move-voted-negative-publicatio-e114516e9d.md)、[実測13](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-completed-access-False--384c861fd4.md)、[実測14](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-completed-access-True--71cd1e3a25.md)、[実測15](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-completed-publication-Fal-2d386deb9e.md)、[実測16](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-completed-publication-Tru-28ba68f397.md)、[実測17](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-unvoted-negative-access-F-c3d70cc527.md)、[実測18](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-unvoted-negative-access-T-3c5a642a9c.md)、[実測19](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-unvoted-negative-publicat-a727d1c533.md)、[実測20](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-unvoted-negative-publicat-63ef887c0f.md)、[実測21](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-unvoted-positive-access-F-58dd72f2d9.md)、[実測22](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-unvoted-positive-access-T-b1cba58ccd.md)、[実測23](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-unvoted-positive-publicat-06354e9c07.md)、[実測24](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-unvoted-positive-publicat-c4dc91a28d.md)、[実測25](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-voted-negative-access-Fal-72275b4eb6.md)、[実測26](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-voted-negative-access-Tru-1ed4f127e0.md)、[実測27](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-voted-negative-publicatio-b6f90cb46d.md)、[実測28](items/tests-test_approval_graph-py--test_suspension_graph_and_legacy_routes-stop-voted-negative-publicatio-97e4468672.md)）
- ガイド：承認する人／編集・承認：順次・並列承認で担当グループの一人が利用停止されても有効な担当者が残っている未承認段階は処理できます。停止前に担当者が投じた無効な票を利用して公開や閲覧承認を確定することはできません。（100-graph-remaining-approver）
  - light：[実画面](screenshots/guide-images/100-graph-remaining-approver-light-original.png)・[操作箇所](screenshots/guide-images/100-graph-remaining-approver-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-graph-remaining-approver-dark-original.png)・[操作箇所](screenshots/guide-images/100-graph-remaining-approver-dark-marked.png)
- 画面：[ACCESS-047：順次・並列承認で担当グループの一人が利用停止されても有効な担当者が残っている未承認段階は処理できます。停止前に担当者が投じた無効な票を利用して公開や閲覧承認を確定することはできません。](screenshots/100-graph-remaining-approver.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/suspension111.cjs`、`shared unvoted stage remains eligible`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-048
両機能を停止しても表付き公開版と承認中の原本を保持し、旧クライアントによる表の消失・段階の省略・権限の早期付与を拒む。

受入テスト：`tests/test_approval_graph.py::test_joint_graph_native_off_transition`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 表付き公開版を機能停止後も読む |
| 執筆する人 | 編集・承認 | 機能停止後の表付き原本を保つ |
| 承認する人 | 閲覧申請 | 並列承認を省略できないことを確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_approval_graph-py--test_joint_graph_native_off_transition-a--0f4335acc3.md)、[実測2](items/tests-test_approval_graph-py--test_joint_graph_native_off_transition-b--3dd9de6585.md)）
- 隔離範囲：両機能を停止した隔離環境で旧版を読み取る。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#access-048)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### ACCESS-053
本人が必要なときだけ確認済みの連絡先を照合し、未確認・別人・取得失敗を開示せず、同期で氏名や所属を上書きしない。

受入テスト：`tests/test_governance.py::test_verified_profile_contact`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 組織 | 自分のプロフィールで必要なときだけ連絡先を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_verified_profile_contact-e6e159df54.md)）
- ガイド：閲覧する人／組織：組織で自分のプロフィールを開き、「確認済みの連絡先を確認」を押します。本人の現在の確認済み情報だけを表示し、プロフィールの保存値は変更しません。（100-profile-contact-open）
  - light：[実画面](screenshots/guide-images/100-profile-contact-open-light-original.png)・[操作箇所](screenshots/guide-images/100-profile-contact-open-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-profile-contact-open-dark-original.png)・[操作箇所](screenshots/guide-images/100-profile-contact-open-dark-marked.png)
- ガイド：閲覧する人／組織：連絡先の取得に失敗したときは未確認と表示します。以前の確認値を現在の情報として残しません。必要なら再度照合してください。（100-profile-contact-unconfirmed）
  - light：[実画面](screenshots/guide-images/100-profile-contact-unconfirmed-light-original.png)・[操作箇所](screenshots/guide-images/100-profile-contact-unconfirmed-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-profile-contact-unconfirmed-dark-original.png)・[操作箇所](screenshots/guide-images/100-profile-contact-unconfirmed-dark-marked.png)
- 画面：[ACCESS-053：確認済みの連絡先を照合する前の入口、明示操作と既存氏名の維持を確認する。](screenshots/100-profile-contact-open.png)
- 画面：[ACCESS-053：再取得が失敗したときに以前の連絡先を画面や保存値に残さない。](screenshots/100-profile-contact-unconfirmed.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/profile_conflict111.cjs`、`[profile-contact-keeps-dirty]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/profile_conflict111.cjs`、`assert.equal(contact.headers()["cache-control"],"private, no-store")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/profile_conflict111.cjs`、`[profile-contact-read-only]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/profile_conflict111.cjs`、`assert.equal(await second.getByText("連絡先：browser-contact@example.invalid",{exact:true}).count(),0)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### ACCESS-054
利用停止前に発行された同じセッションでも、停止確定後の本人情報・委任・文書操作を拒み、連絡先照合中の停止も反映する。

受入テスト：`tests/test_governance.py::test_stopped_contact_session`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 組織 | 停止前に表示していたプロフィールを更新する |
| 管理者 | 組織 | 利用停止を確定し旧セッションを失効させる |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_stopped_contact_session-87ca6fe768.md)）
- ガイド：閲覧する人／組織：アカウントが利用停止になると、以前にログインしたタブでも操作が拒否されます。ログイン画面に戻り、古い入力からの操作は続けられません。（100-stopped-session）
  - light：[実画面](screenshots/guide-images/100-stopped-session-light-original.png)・[操作箇所](screenshots/guide-images/100-stopped-session-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-stopped-session-dark-original.png)・[操作箇所](screenshots/guide-images/100-stopped-session-dark-marked.png)
- 画面：[ACCESS-054：利用停止前のタブが実403でログイン画面に戻り、他のタブの操作も失効する。](screenshots/100-stopped-session.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/suspension111.cjs`、`[suspension-shared-token-removed]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/suspension111.cjs`、`[suspension-token-not-restored]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/suspension111.cjs`、`assert.equal(await second.page.getByRole("button",{name:"プロフィールを保存",exact:true}).count(),0)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### KNOW-002
語の異なる観点でも意味の近い公開節を提案し無関係な節を除く。

受入テスト：`tests/test_embeddings.py::test_semantic_retrieval`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 意味の近い公開文書を検索する |
- 受入テスト結果：合格（[実測1](items/tests-test_embeddings-py--test_semantic_retrieval-7641c60511.md)）
- ガイド：閲覧する人／文書：文書一覧で本文とは別の言い方で検索できます。意味の近い公開文書が候補として表示されます。参照できる文書から関連する内容を確認します。（100-semantic-search）
  - light：[実画面](screenshots/guide-images/100-semantic-search-light-original.png)・[操作箇所](screenshots/guide-images/100-semantic-search-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-semantic-search-dark-original.png)・[操作箇所](screenshots/guide-images/100-semantic-search-dark-marked.png)
- 画面：[KNOW-002：文書一覧で本文とは別の言い方で検索できます。意味の近い公開文書が候補として表示されます。参照できる文書から関連する内容を確認します。](screenshots/100-semantic-search.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`assert.ok(hits.some(h=>h.document===relevant.id&&h.revision===relevant.published&&h.section===1))`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`assert.ok(!hits.some(h=>h.document===unrelated.id))`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`assert.equal(await search.locator("article strong").filter({hasText:/^食事手順（合成）$/}).count(),0)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`[manual-semantic-search-status]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`[manual-semantic-search-query]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`[manual-semantic-search-shown]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### KNOW-003
本文と質問が対応するときだけ版と節を付けて引用する。

受入テスト：`tests/test_publication.py::test_answer`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 質問 | 根拠を調べる |
- 受入テスト結果：合格（[実測1](items/tests-test_publication-py--test_answer-b9f4eff7b8.md)）
- ガイド：閲覧する人／質問：質問を入力し、「根拠を調べる」で公開文書の引用を確認します。（question）
  - light：[実画面](screenshots/guide-images/question-light-original.png)・[操作箇所](screenshots/guide-images/question-light-marked.png)
  - dark：[実画面](screenshots/guide-images/question-dark-original.png)・[操作箇所](screenshots/guide-images/question-dark-marked.png)
- 画面：[質問を入力して引用付きの回答を求められる。](screenshots/question.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`assert.equal(reply.answer,answer)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`assert.deepEqual(reply.citations.map(c=>[c.document,c.revision,c.section]),[[guide.id,current.published,1]])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`assert.deepEqual([missing.status,missing.citations],["根拠不足",[]])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.match(grounded,/revision=[a-f0-9]{32}&section=1/)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### KNOW-004
承認済み規程と版・節の引用から三値を再現し、失効した閲覧権を確認する。

受入テスト：`tests/test_publication.py::test_grounded_review`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 承認する人 | レビュー | 承認済み規程と根拠で判定する |
- 受入テスト結果：合格（[実測1](items/tests-test_publication-py--test_grounded_review-a4b425798c.md)）
- ガイド：承認する人／レビュー：承認済み規程の判断では、参照する節と原文の引用を指定します。過去の判定の再現にレビューIDを入力すると、同じ版の根拠と結果を確認できます。（100-replayed-grounding）
  - light：[実画面](screenshots/guide-images/100-replayed-grounding-light-original.png)・[操作箇所](screenshots/guide-images/100-replayed-grounding-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-replayed-grounding-dark-original.png)・[操作箇所](screenshots/guide-images/100-replayed-grounding-dark-marked.png)
- 画面：[KNOW-004：承認済み規程の判断では、参照する節と原文の引用を指定します。過去の判定の再現にレビューIDを入力すると、同じ版の根拠と結果を確認できます。](screenshots/100-replayed-grounding.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`[fact-corrected-write-once]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`[replay-corrected-once]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`assert.equal(await proof.innerText(),initialProof)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### KNOW-005
担当者が文書を承認し、公開した版の引用を根拠に規程の判定を再現できる。

受入テスト：`tests/test_http_contracts.py::test_approval_and_review_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 承認する人 | レビュー | 承認した規程の判定・再現を確認する |
| 承認する人 | 編集・承認 | 文書を承認する |
- 受入テスト結果：合格（[実測1](items/tests-test_http_contracts-py--test_approval_and_review_contract-9c3413c6f1.md)）
- ガイド：承認する人／レビュー：承認済みの規程を選び、「観点を確認」を押します。入力した事実に対する判定と引用元を確認します。同じ版の記録から判定を再現します。（94-rule-approved）
  - light：[実画面](screenshots/guide-images/94-rule-approved-light-original.png)・[操作箇所](screenshots/guide-images/94-rule-approved-light-marked.png)
  - dark：[実画面](screenshots/guide-images/94-rule-approved-dark-original.png)・[操作箇所](screenshots/guide-images/94-rule-approved-dark-marked.png)
- 画面：[KNOW-005：承認された規程から観点の確認へ進める。](screenshots/94-rule-approved.png)
- 画面：[KNOW-005：承認した規程で判定を確定し、OKの根拠を確認する。](screenshots/94-rule-evaluated.png)
- 画面：[KNOW-005：保存した判定を開き直し、同じレビューIDと根拠を確認する。](screenshots/94-rule-replayed.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`[fact-corrected-write-once]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`assert.ok(writesForFact[1].facts[0].document && writesForFact[1].facts[0].revision)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`[replay-backend-rejected]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`assert.equal(await proof.innerText(),initialProof)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### KNOW-006
通常のHTTP入口から公開・検索・回答・監査・通知を一巡する。

受入テスト：`tests/test_api.py::test_portal_journey`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 文書を検索し公開版を読む |
| 閲覧する人 | 質問 | 回答と引用を確認する |
| 執筆する人 | 編集・承認 | 文書を公開する |
| 監査担当 | 閲覧状況 | 集計を確認する |
| 閲覧する人 | 公開通知 | 通知を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_api-py--test_portal_journey-3a81329485.md)）
- ガイド：閲覧する人／文書：文書名か本文の語句を入力し、「検索」を押します。（search）
  - light：[実画面](screenshots/guide-images/search-light-original.png)・[操作箇所](screenshots/guide-images/search-light-marked.png)
  - dark：[実画面](screenshots/guide-images/search-dark-original.png)・[操作箇所](screenshots/guide-images/search-dark-marked.png)
- 画面：[KNOW-006：二段目で差し戻した後、読者の文書内AIは旧公開版の提出期日を引用し、旧版の該当箇所を強調する（1280px）。](screenshots/145-returned-citation-1280.png)
- 画面：[KNOW-006：二段目で差し戻した後、読者の文書内AIは旧公開版の提出期日を引用し、旧版の該当箇所を強調する（390px）。](screenshots/145-returned-citation-390.png)
- 画面：[質問に対して公開文書の該当箇所が回答に表示される。](screenshots/answer.png)
- 画面：[組織を保存すると一覧にプロジェクト名が表示される。](screenshots/group.png)
- 画面：[閲覧数・閲覧者数・引用数に操作の結果が反映される。](screenshots/metrics.png)
- 画面：[文書の検索欄を確認できる。](screenshots/search.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_journey99.cjs`、`assert.deepEqual(rows.map(r=>[r.document,r.revision]),[[doc.id,old]])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_journey99.cjs`、`assert.deepEqual(result.citations.map(c=>[c.document,c.revision,c.section]),[[doc.id,revision,1]])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_journey99.cjs`、`assert.equal(published.published,newer)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_journey99.cjs`、`assert.equal(await page.getByText(oldText,{exact:true}).count(),0)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### KNOW-007
規程の確認者は根拠の真偽・不足・空の組合せから三値を一意に判断できる。

受入テスト：`tests/test_controls.py::test_decision_table`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 承認する人 | レビュー | 規程の観点を判定する |
- 受入テスト結果：合格（[実測1](items/tests-test_controls-py--test_decision_table-1ddedf6192.md)）
- ガイド：承認する人／レビュー：規程の観点ごとに適合・不適合・根拠不足を判断して確定します。必要な観点が適合ならOK、不適合があればNG、根拠を確認できない場合は根拠不足と表示されます。（100-three-valued）
  - light：[実画面](screenshots/guide-images/100-three-valued-light-original.png)・[操作箇所](screenshots/guide-images/100-three-valued-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-three-valued-dark-original.png)・[操作箇所](screenshots/guide-images/100-three-valued-dark-marked.png)
- 画面：[KNOW-007：規程の観点ごとに適合・不適合・根拠不足を判断して確定します。必要な観点が適合ならOK、不適合があればNG、根拠を確認できない場合は根拠不足と表示されます。](screenshots/100-three-valued.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`assert.equal(persisted.verdict,expected)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`assert.equal(response.request().postDataJSON().facts[0].holds,false)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`assert.deepEqual(response.request().postDataJSON().facts,[])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### KNOW-035
同じ検索語が公開・要申請文書にある場合の結果・節・引用・件数と直接取得を権限変更前後で照合する。

受入テスト：`tests/test_model_authorization.py::test_search_revocation_projection`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 権限変更前後に文書を検索する |
| 閲覧する人 | 質問 | 回答の引用を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_model_authorization-py--test_search_revocation_projection-787c0d7a5b.md)）
- ガイド：閲覧する人／文書：文書一覧で語句を入力して検索します。閲覧承認が取り消された文書は、再検索しても表示されません。閲覧可能な文書の結果を確認します。（94-after-revocation）
  - light：[実画面](screenshots/guide-images/94-after-revocation-light-original.png)・[操作箇所](screenshots/guide-images/94-after-revocation-light-marked.png)
  - dark：[実画面](screenshots/guide-images/94-after-revocation-dark-original.png)・[操作箇所](screenshots/guide-images/94-after-revocation-dark-marked.png)
- 画面：[KNOW-035：同じ検索語を含む2件から、閲覧承認の取消後は一般公開の1件だけが残る。](screenshots/94-after-revocation.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`assert.equal(revoked.status,"取消済み")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`assert.deepEqual(ids(await hits.json()),visible)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`assert.ok(!(await view.locator("article").innerText()).includes(limited))`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### KNOW-036
根拠不足の問い合わせは明示操作時だけ生成され、質問・本文や他人の受付番号を引き継がない。

受入テスト：`tests/test_governance.py::test_answer_handoff_requires_owner`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 質問 | 根拠不足の回答から問い合わせる |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_answer_handoff_requires_owner-db8782cd00.md)）
- ガイド：閲覧する人／質問：回答に根拠不足と表示された場合は、「この回答について運営に問い合わせる」を押します。要求IDで受け付けた案内を確認します。ボタンを押すだけで回答が確定するわけではありません。（100-answer-insufficient）
  - light：[実画面](screenshots/guide-images/100-answer-insufficient-light-original.png)・[操作箇所](screenshots/guide-images/100-answer-insufficient-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-answer-insufficient-dark-original.png)・[操作箇所](screenshots/guide-images/100-answer-insufficient-dark-marked.png)
- 画面：[KNOW-036：閲覧者が根拠不足の状態から問い合わせボタンを押す前に、本人が選べる操作を表示する。](screenshots/100-answer-insufficient.png)
- 画面：[KNOW-036：根拠不足の回答から、本人が問い合わせボタンを押した後に受付を案内する。](screenshots/94-answer-ticket.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`assert.deepEqual([missing.status,missing.citations],["根拠不足",[]])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`assert.equal(handoffs,0)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`assert.ok(inquiry.reporter==="reader"&&inquiry.trace===missing.request_id&&inquiry.status==="受付")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`assert.equal(handoffs,1)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### KNOW-037
固定の公開節で推論障害・件数不一致・不正ベクトル時は語彙検索の根拠だけを使う。

受入テスト：`tests/test_embeddings.py::test_model_failure_falls_back`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 質問 | 推論障害時の回答と根拠を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_embeddings-py--test_model_failure_falls_back-c6325b7b0b.md)）
- ガイド：閲覧する人／質問：推論の一部が利用できない場合でも、公開文書の語句から根拠を確認できれば引用を表示します。根拠が見つからなければ根拠不足と表示します。（100-fallback-grounding）
  - light：[実画面](screenshots/guide-images/100-fallback-grounding-light-original.png)・[操作箇所](screenshots/guide-images/100-fallback-grounding-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-fallback-grounding-dark-original.png)・[操作箇所](screenshots/guide-images/100-fallback-grounding-dark-marked.png)
- 画面：[KNOW-037：推論の一部が利用できない場合でも、公開文書の語句から根拠を確認できれば引用を表示します。根拠が見つからなければ根拠不足と表示します。](screenshots/100-fallback-grounding.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`assert.deepEqual(rescued.citations.map(h=>[h.document,h.revision,h.section]),[[fallback.id,fallback.published,1]])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`assert.equal(missing.status,"根拠不足")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`assert.deepEqual(missing.citations,[])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`[manual-question-fallback-shown]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### KNOW-038
候補が未許可の文書・別版を返しても本文を開示せず、権限のある正本だけを回答と監査に使う。

受入テスト：`tests/test_model_authorization.py::test_answer_candidate_boundary`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 質問 | 許可された版・節だけが引用されることを確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_model_authorization-py--test_answer_candidate_boundary-7e693a55db.md)）
- ガイド：閲覧する人／質問：公開文書への質問で、閲覧を許可された版と節だけが回答の引用に表示されます。引用先を開いて根拠の版と節を確認します。（100-candidate-boundary）
  - light：[実画面](screenshots/guide-images/100-candidate-boundary-light-original.png)・[操作箇所](screenshots/guide-images/100-candidate-boundary-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-candidate-boundary-dark-original.png)・[操作箇所](screenshots/guide-images/100-candidate-boundary-dark-marked.png)
- 画面：[KNOW-038：公開文書への質問で、閲覧を許可された版と節だけが回答の引用に表示されます。引用先を開いて根拠の版と節を確認します。](screenshots/100-candidate-boundary.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`assert.deepEqual(answer.citations.map(h=>[h.document,h.revision,h.section]),[[boundary.id,boundary.published,1]])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`assert.ok(!JSON.stringify(answer).includes(hidden.id))`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`assert.equal(await source.count(),1)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### KNOW-039
分類値の別名・判定語・除外語を表示範囲内で使い、同名の別分類や権限に影響させない。

受入テスト：`tests/test_governance.py::test_dictionary_scope`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 組織 | 分類候補の辞書を設定する |
| 閲覧する人 | 文書 | 分類値を検索する |
| 執筆する人 | 編集・承認 | 本文から対象分類だけを提案する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_dictionary_scope-39d020f30d.md)）
- ガイド：執筆する人／編集・承認：本文から分類候補を選択すると、自分が参照できる分類の別名や判定語から候補を表示します。除外語が含まれる分類は候補になりません。（100-dictionary-scope）
  - light：[実画面](screenshots/guide-images/100-dictionary-scope-light-original.png)・[操作箇所](screenshots/guide-images/100-dictionary-scope-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-dictionary-scope-dark-original.png)・[操作箇所](screenshots/guide-images/100-dictionary-scope-dark-marked.png)
- 画面：[KNOW-039：本文から分類候補を選択すると、自分が参照できる分類の別名や判定語から候補を表示します。除外語が含まれる分類は候補になりません。](screenshots/100-dictionary-scope.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`assert.ok(visible.some(g=>g.id===first.id)&&!visible.some(g=>g.id===second.id))`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`assert.deepEqual(excludedIds,[],"[dictionary-excluded-selection]")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`assert.deepEqual(suggestedIds,[first.id],"[dictionary-allowed-selection]")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`assert.equal(await picker.locator("option[value='"+second.id+"']").count(),0)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`[dictionary-publish-status]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`[dictionary-publish-metadata]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`[dictionary-publish-once]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`[dictionary-publish-readback]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`[dictionary-filter-hidden-option]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`[dictionary-filter-result]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`[dictionary-filter-selection]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`[dictionary-filter-control-absent]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/dictionary_edit115.cjs`、`[dictionary-edit-corrected-once]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/dictionary_edit115.cjs`、`[dictionary-edit-saved-readback]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### KNOW-040
期限の質問には関連する見出しで一つに定まる原文を示し、候補が複数なら断定しない。

受入テスト：`tests/test_embeddings.py::test_deadline_evidence`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 質問 | 期限について質問する |
| 閲覧する人 | 文書 | 文書内で期限について質問する |
- 受入テスト結果：合格（[実測1](items/tests-test_embeddings-py--test_deadline_evidence-5182d9c117.md)）
- ガイド：閲覧する人／質問：期限の質問では公開文書の根拠を確認します。期限を一つに特定できない場合は、根拠不足となり断定しません。（100-deadline-ambiguity）
  - light：[実画面](screenshots/guide-images/100-deadline-ambiguity-light-original.png)・[操作箇所](screenshots/guide-images/100-deadline-ambiguity-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-deadline-ambiguity-dark-original.png)・[操作箇所](screenshots/guide-images/100-deadline-ambiguity-dark-marked.png)
- 画面：[KNOW-040：期限の質問では公開文書の根拠を確認します。期限を一つに特定できない場合は、根拠不足となり断定しません。](screenshots/100-deadline-ambiguity.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`assert.equal(definite.answer,"5営業日以内。")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`assert.deepEqual(definite.citations.map(h=>[h.document,h.revision]),[[deadline.id,deadline.published]])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/knowledge_gap100.cjs`、`assert.equal(ambiguous.status,"根拠不足")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### OPS-030
本人の履歴・所属監査・運営受付を分け、失効後の詳細と問い合わせを拒否し本文とトークンを保存しない。

受入テスト：`tests/test_governance.py::test_activity_inquiry_access`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 操作履歴 | 操作の詳細を開き要求IDで問い合わせる |
| 監査担当 | 閲覧状況 | 所属の監査を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_activity_inquiry_access-d10a89f9a5.md)）
- ガイド：閲覧する人／操作履歴：「操作の詳細」で対象の操作を開き、「この要求IDで運営に問い合わせる」を押します。（inquiry）
  - light：[実画面](screenshots/guide-images/inquiry-light-original.png)・[操作箇所](screenshots/guide-images/inquiry-light-marked.png)
  - dark：[実画面](screenshots/guide-images/inquiry-dark-original.png)・[操作箇所](screenshots/guide-images/inquiry-dark-marked.png)
- 画面：[OPS-030：自分の操作の詳細から、要求IDに対応する問い合わせを始められる。](screenshots/inquiry.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.equal(await docLink("所属組織の監査").count(),0)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`await capture("inquiry"`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### OPS-045
問い合わせの担当交代後は旧担当の回答を拒み、回答の再送・完了の重複でも履歴と通知を増やさない。

受入テスト：`tests/test_governance.py::test_inquiry_thread`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 操作履歴 | 問い合わせに回答して完了する |
| 閲覧する人 | 公開通知 | 回答の通知を確認する |
| 閲覧する人 | 操作履歴 | 回答の内容を確認して完了する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_inquiry_thread-a4535b7471.md)）
- ガイド：管理者／操作履歴：「自分のタスクを開く」で受付中の問い合わせを探し、「担当する」を押します。回答を入力して「回答を送る」を押し、入力した回答が記録されたことを確認します。（100-inquiry-response）
  - light：[実画面](screenshots/guide-images/100-inquiry-response-light-original.png)・[操作箇所](screenshots/guide-images/100-inquiry-response-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-inquiry-response-dark-original.png)・[操作箇所](screenshots/guide-images/100-inquiry-response-dark-marked.png)
- ガイド：閲覧する人／公開通知：「公開通知」で問い合わせ回答を確認します。既読にしても要対応は残ります。「対応する」を押して自分のタスクを開きます。（100-inquiry-reader-notice）
  - light：[実画面](screenshots/guide-images/100-inquiry-reader-notice-light-original.png)・[操作箇所](screenshots/guide-images/100-inquiry-reader-notice-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-inquiry-reader-notice-dark-original.png)・[操作箇所](screenshots/guide-images/100-inquiry-reader-notice-dark-marked.png)
- ガイド：閲覧する人／操作履歴：自分の問い合わせの回答内容を確認し、問題がなければ「回答を確認して完了」を押します。完了すると要対応の通知から消えます。（100-inquiry-reader-complete）
  - light：[実画面](screenshots/guide-images/100-inquiry-reader-complete-light-original.png)・[操作箇所](screenshots/guide-images/100-inquiry-reader-complete-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-inquiry-reader-complete-dark-original.png)・[操作箇所](screenshots/guide-images/100-inquiry-reader-complete-dark-marked.png)
- 画面：[OPS-045：担当を引き受けた管理者が回答内容を入力し、送信する操作を確認する。](screenshots/100-inquiry-response.png)
- 画面：[UI-036：スマートフォン幅で受付済みの回答にフォーカスが戻り、再送する操作は表示しない。](screenshots/108-inquiry-acknowledged.png)
- 画面：[UI-001 / OPS-045：運営担当の問い合わせ回答（1280px・ダーク）。回答が空または空白のみなら送信せず、項目の直下に案内し、同じ欄に焦点を戻す。](screenshots/115-inquiry-empty-1280-dark.png)
- 画面：[UI-001 / OPS-045：運営担当の問い合わせ回答（1280px・ライト）。回答が空または空白のみなら送信せず、項目の直下に案内し、同じ欄に焦点を戻す。](screenshots/115-inquiry-empty-1280-light.png)
- 画面：[UI-001 / OPS-045：運営担当の問い合わせ回答（390px・ダーク）。回答が空または空白のみなら送信せず、項目の直下に案内し、同じ欄に焦点を戻す。](screenshots/115-inquiry-empty-390-dark.png)
- 画面：[UI-001 / OPS-045：運営担当の問い合わせ回答（390px・ライト）。回答が空または空白のみなら送信せず、項目の直下に案内し、同じ欄に焦点を戻す。](screenshots/115-inquiry-empty-390-light.png)
- 画面：[OPS-045：本人の問い合わせ回答は既読後も要対応として残り、対応するから開ける。](screenshots/100-inquiry-reader-notice.png)
- 画面：[OPS-045：本人が回答本文を確認して完了でき、要対応通知がなくなる。](screenshots/100-inquiry-reader-complete.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/inquiry_reply108.cjs`、`[inquiry-answer-length-no-write]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/inquiry_reply108.cjs`、`[inquiry-answer-single-post]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/inquiry_reply108.cjs`、`[inquiry-answer-single-notice]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/inquiry_race108.cjs`、`[inquiry-race-single-commit]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/inquiry_trace99.cjs`、`[inquiry-notice-readonly]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/inquiry_trace99.cjs`、`[inquiry-notice-other-actor-denied]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/inquiry_trace99.cjs`、`[inquiry-notice-read-still-pending]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/inquiry_trace99.cjs`、`[inquiry-notice-complete-removes-task]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### OPS-051
利用者と公開状態で集計範囲を絞り、所属監査の出力を要求IDと期間で限定する。

受入テスト：`tests/test_governance.py::test_usage_and_audit_export`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 閲覧状況 | 文書横断で集計する |
| 監査担当 | 閲覧状況 | 閲覧明細と所属監査を確認して出力する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_usage_and_audit_export-00d9fcebe0.md)）
- ガイド：監査担当／閲覧状況：開始日と終了日を指定して「文書横断で集計」を押します。監査記録は「所属組織の監査を出力」を開き、監査用の開始日・終了日と文書IDなどを指定して「監査記録を検索」を押します。検索結果を確認して「監査記録を出力」を押します。取得したaudit.jsonには同じ検索時点の許可範囲の全記録だけが含まれます。（100-audit-export）
  - light：[実画面](screenshots/guide-images/100-audit-export-light-original.png)・[操作箇所](screenshots/guide-images/100-audit-export-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-audit-export-dark-original.png)・[操作箇所](screenshots/guide-images/100-audit-export-dark-marked.png)
- 画面：[OPS-051：監査担当が対象文書と監査期間の検索結果を確認し、同じ検索票で全記録を出力する操作。](screenshots/100-audit-export.png)
- 画面：[OPS-051 / UI-003：閲覧状況（390px・ライト）。作成者が文書を横断集計し、表の列見出しと合成2文書の各セルを確認する。文字のコントラストは4.5:1以上。](screenshots/usage-counts.png)
- 画面：[OPS-051 / UI-003：閲覧状況（1280px・ダーク）。作成者が文書を横断集計し、表の列見出しと合成2文書の各セルを確認する。文字のコントラストは4.5:1以上。](screenshots/usage-counts-1280-dark.png)
- 画面：[OPS-051 / UI-003：閲覧状況（1280px・ライト）。作成者が文書を横断集計し、表の列見出しと合成2文書の各セルを確認する。文字のコントラストは4.5:1以上。](screenshots/usage-counts-1280-light.png)
- 画面：[OPS-051 / UI-003：閲覧状況（390px・ダーク）。作成者が文書を横断集計し、表の列見出しと合成2文書の各セルを確認する。文字のコントラストは4.5:1以上。](screenshots/usage-counts-390-dark.png)
- 画面：[OPS-051 / UI-003：担当部署の名簿を扱う監査担当の閲覧状況（320px・ライト）。監査出力欄をキーボードで閉じた後も、180字の合成所属名が表内で折り返され、監査の操作に重ならない。](screenshots/usage-group-closed-narrow.png)
- 画面：[OPS-051 / UI-003：担当部署の名簿を扱う監査担当の閲覧状況（320px・ライト）。監査出力欄をキーボードで開いた後も、180字の合成所属名が表内で折り返され、監査の操作に重ならない。](screenshots/usage-group-open-narrow.png)
- 画面：[OPS-051 / UI-003：閲覧状況（390px・ライト）。作成者が文書を横断集計し、集計失敗時に以前の表を消し、エラー案内と再集計ボタンを確認する。文字のコントラストは4.5:1以上。](screenshots/usage-retry.png)
- 画面：[OPS-051 / UI-003：閲覧状況（1280px・ダーク）。作成者が文書を横断集計し、集計失敗時に以前の表を消し、エラー案内と再集計ボタンを確認する。文字のコントラストは4.5:1以上。](screenshots/usage-retry-1280-dark.png)
- 画面：[OPS-051 / UI-003：閲覧状況（1280px・ライト）。作成者が文書を横断集計し、集計失敗時に以前の表を消し、エラー案内と再集計ボタンを確認する。文字のコントラストは4.5:1以上。](screenshots/usage-retry-1280-light.png)
- 画面：[OPS-051 / UI-003：閲覧状況（390px・ダーク）。作成者が文書を横断集計し、集計失敗時に以前の表を消し、エラー案内と再集計ボタンを確認する。文字のコントラストは4.5:1以上。](screenshots/usage-retry-390-dark.png)
- 画面：[OPS-051：監査担当には現在の所属で参照できる文書の集計と明細だけを表示する。](screenshots/usage-scope.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/usage126.cjs`、`[usage-audit-search-required]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/usage126.cjs`、`[usage-audit-export-snapshot]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/usage126.cjs`、`[usage-audit-export-all-pages]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/usage126.cjs`、`[usage-audit-export-file]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### OPS-053
兼務は一人として集計し、異動で閲覧権がなくなった後も所属監査の履歴は保持する。

受入テスト：`tests/test_governance.py::test_usage_after_membership_move`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 監査担当 | 閲覧状況 | 異動後の集計範囲と所属監査履歴を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_usage_after_membership_move-533c00ae84.md)）
- ガイド：監査担当／閲覧状況：「文書横断で集計」で現在の名簿に基づく利用状況を確認します。兼務者は一人として数えます。異動で閲覧範囲外になった人の利用数は集計には含めませんが、正当な監査担当が開く閲覧明細には過去の履歴が残ります。（100-usage-after-move）
  - light：[実画面](screenshots/guide-images/100-usage-after-move-light-original.png)・[操作箇所](screenshots/guide-images/100-usage-after-move-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-usage-after-move-dark-original.png)・[操作箇所](screenshots/guide-images/100-usage-after-move-dark-marked.png)
- 画面：[OPS-053：兼務を一人と数え、異動後に集計数から対象者を除いても過去の閲覧明細を保持する。](screenshots/100-usage-after-move.png)
- 画面：[OPS-051：監査担当には現在の所属で参照できる文書の集計と明細だけを表示する。](screenshots/usage-scope.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/usage126.cjs`、`[usage-single-affiliation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/usage126.cjs`、`[usage-membership-move]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/usage126.cjs`、`[usage-membership-history]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/usage126.cjs`、`[usage-membership-history-screen]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### OPS-059
監査担当は要求ID・文書・日付・操作で実際の承認判断と版を照合し、許可された全頁と出力を同じ時点で読む。途中失効・遅延確定は取り直す。

受入テスト：`tests/test_governance.py::test_audit_scope_snapshot`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 監査担当 | 閲覧状況 | 検索時点・条件別の監査記録と全ページを出力する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_audit_scope_snapshot-28580791d6.md)）
- ガイド：監査担当／閲覧状況：監査記録を要求ID・文書・期間・操作で絞ります。同じ検索時点の各ページを確認し、検索結果と同じ全記録を出力できます。権限を失った場合は検索し直します。（100-audit-snapshot）
  - light：[実画面](screenshots/guide-images/100-audit-snapshot-light-original.png)・[操作箇所](screenshots/guide-images/100-audit-snapshot-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-audit-snapshot-dark-original.png)・[操作箇所](screenshots/guide-images/100-audit-snapshot-dark-marked.png)
- 画面：[OPS-059：監査記録を要求ID・文書・期間・操作で絞ります。同じ検索時点の各ページを確認し、検索結果と同じ全記録を出力できます。権限を失った場合は検索し直します。](screenshots/100-audit-snapshot.png)
- 画面：[OPS-059：スマホ幅で検索時点と監査記録の全件数・第1頁を確認する。](screenshots/114-audit-first-mobile.png)
- 画面：[OPS-059：所属から外された後の出力を拒否し、再検索で許可範囲だけを表示する。](screenshots/114-audit-revoked-desktop.png)
- 画面：[OPS-059：同じ検索時点の第2頁を開き、全頁と同じ記録を保存できる。](screenshots/114-audit-second-desktop.png)
- 画面：[OPS-059：同じ文書・操作に要求IDを追加して、該当記録だけを照合する。](screenshots/114-audit-trace-desktop.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/audit114.cjs`、`assert.deepEqual(cells.map(row=>row[1]),data.rows.map(row=>row.trace))`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/audit114.cjs`、`assert.deepEqual(exported,[...first.rows,...second.rows])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/audit114.cjs`、`assert.equal(downloads,0)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/audit114.cjs`、`assert.deepEqual(current.rows,[])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### OPS-063
同じ要求IDでも本人・所属監査に許可された履歴だけを時刻順に投影し、他人・範囲外・失効後の調査を拒否する。

受入テスト：`tests/test_governance.py::test_activity_trace_summary`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 操作履歴 | 自分の操作の要求IDから詳細を確認する |
| 監査担当 | 操作履歴 | 所属組織の監査で参照可能な要求IDを確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_activity_trace_summary-586d8d1eeb.md)）
- ガイド：管理者／操作履歴：操作履歴の「操作の詳細」を押すと、同じ要求IDで参照可能な操作だけの件数と時間帯を表示します。必要ならこの要求IDで運営に問い合わせます。（100-activity-self）
  - light：[実画面](screenshots/guide-images/100-activity-self-light-original.png)・[操作箇所](screenshots/guide-images/100-activity-self-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-activity-self-dark-original.png)・[操作箇所](screenshots/guide-images/100-activity-self-dark-marked.png)
- ガイド：監査担当／操作履歴：所属組織の監査から操作の詳細を開くと、参照権限のある範囲の記録だけを同じ要求IDでまとめます。件数と操作時間帯を確認できます。（100-activity-org）
  - light：[実画面](screenshots/guide-images/100-activity-org-light-original.png)・[操作箇所](screenshots/guide-images/100-activity-org-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-activity-org-dark-original.png)・[操作箇所](screenshots/guide-images/100-activity-org-dark-marked.png)
- ガイド：監査担当／操作履歴：所属監査の権限を失った後は、以前の要求IDの明細を取得できません。現在参照できる操作履歴を確認します。（100-activity-revoked）
  - light：[実画面](screenshots/guide-images/100-activity-revoked-light-original.png)・[操作箇所](screenshots/guide-images/100-activity-revoked-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-activity-revoked-dark-original.png)・[操作箇所](screenshots/guide-images/100-activity-revoked-dark-marked.png)
- 画面：[OPS-063：自分の操作の詳細を開き、要求ID・件数・時刻帯・本文非開示を照合する。](screenshots/100-activity-self.png)
- 画面：[OPS-063：所属組織の監査で、実際の要求IDの詳細・許された履歴だけ表示する。](screenshots/100-activity-org.png)
- 画面：[OPS-063：所属を失った監査担当に古い要求IDや時刻帯が表示されない。](screenshots/100-activity-revoked.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/activity119.cjs`、`assert.deepEqual(await response.json(),detail)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/activity119.cjs`、`assert.equal(await page.locator("#activity-count").textContent()`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/activity119.cjs`、`assert.equal(await page.locator("#activity-window").textContent()`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/activity119.cjs`、`assert.equal(await revoked.page.locator("#activity-window").count(),0)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-001
自由編集は即時公開し、上位と文書の承認が揃うまで旧版を維持する。

受入テスト：`tests/test_publication.py::test_publication`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 版を保存して公開申請する |
| 承認する人 | 編集・承認 | 承認して公開する |
| 閲覧する人 | 文書 | 旧版・新版を読む |
- 受入テスト結果：合格（[実測1](items/tests-test_publication-py--test_publication-87bfdf4804.md)）
- ガイド：執筆する人／編集・承認：文書の公開内容と承認条件を確認してから公開の確定操作を行います。自由編集は即時公開され、承認を必要とする場合は全段階が終わるまで旧版を公開します。（100-publish-confirm）
  - light：[実画面](screenshots/guide-images/100-publish-confirm-light-original.png)・[操作箇所](screenshots/guide-images/100-publish-confirm-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-publish-confirm-dark-original.png)・[操作箇所](screenshots/guide-images/100-publish-confirm-dark-marked.png)
- 画面：[PUB-001：文書の即時公開前に公開の確認を示す。](screenshots/100-publish-confirm.png)
- 画面：[公開した文書を一覧から開き、見出しと本文を読める。](screenshots/document.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`[publish-once]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/writer_journey99.cjs`、`assert.equal(after.published,ready.draft)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/writer_journey99.cjs`、`assert.equal(rev.status,"公開済み")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/writer_journey99.cjs`、`assert.equal(outbox.id,ready.draft)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-002
改訂・差戻し・承認者変更で以前の署名を再利用できない。

受入テスト：`tests/test_publication.py::test_revision_conflict`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 改訂する |
| 承認する人 | 編集・承認 | 古い審査対象を開いて判断する |
- 受入テスト結果：合格（[実測1](items/tests-test_publication-py--test_revision_conflict-8e58e9bfee.md)）
- ガイド：承認する人／編集・承認：承認途中で新版が提出されると、以前の版に対する承認は受け付けられません。最新の承認状況を確認し、改めて新しい申請版を判断します。（100-revision-conflict）
  - light：[実画面](screenshots/guide-images/100-revision-conflict-light-original.png)・[操作箇所](screenshots/guide-images/100-revision-conflict-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-revision-conflict-dark-original.png)・[操作箇所](screenshots/guide-images/100-revision-conflict-dark-marked.png)
- 画面：[PUB-002：承認途中で新版が提出されると、以前の版に対する承認は受け付けられません。最新の承認状況を確認し、改めて新しい申請版を判断します。](screenshots/100-revision-conflict.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_integrity100.cjs`、`assert.equal(result.status(),409)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_integrity100.cjs`、`assert.equal(result.request().postDataJSON().revision,previous)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_integrity100.cjs`、`assert.equal(after.id,replacement.draft)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_integrity100.cjs`、`assert.equal(after.settings.sequence,replacement.sequence)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_integrity100.cjs`、`[demo145-approval-link-race-denied]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_integrity100.cjs`、`[demo145-approval-link-race-pinned]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-003
編集者は公開済み・承認待ち・差戻しを区別でき、全体方針と所属部署の承認を順番に受ける。

受入テスト：`tests/test_governance.py::test_publication_roles_and_history`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 編集一覧で承認段階を確認する |
| 承認する人 | 編集・承認 | 担当の版を開いて判断する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_publication_roles_and_history-7763b9a8a5.md)）
- ガイド：承認する人／編集・承認：担当する文書の作業版を開き、内容を確認して承認または差し戻します。（approval）
  - light：[実画面](screenshots/guide-images/approval-light-original.png)・[操作箇所](screenshots/guide-images/approval-light-marked.png)
  - dark：[実画面](screenshots/guide-images/approval-dark-original.png)・[操作箇所](screenshots/guide-images/approval-dark-marked.png)
- 画面：[改訂版について現在の承認段階と担当を確認できる。](screenshots/approval.png)
- 画面：[執筆者は編集一覧で改訂版の承認段階数と現在の担当を確認できる。](screenshots/publication-list.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/writer_journey99.cjs`、`assert.equal(await button("この版を承認",page).count(),0)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/writer_journey99.cjs`、`assert.deepEqual(rev.votes,["reviewer"])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/writer_journey99.cjs`、`assert.equal(before.published,old)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_control110.cjs`、`assert.deepEqual(history.map(row=>[row.id,row.current]),[[versions[1],true],[versions[0],false]])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `intake`、`tests/e2e/flows/same_document145.cjs`、`[demo145-owner-progress-api]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `intake`、`tests/e2e/flows/same_document145.cjs`、`[demo145-owner-stage-screen]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-004
添付名の重複と本文・添付のサイズ超過を公開前に弾く。

受入テスト：`tests/test_controls.py::test_revision_limits`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 本文・添付を入力し修正する |
- 受入テスト結果：合格（[実測1](items/tests-test_controls-py--test_revision_limits-12f4ce43c1.md)）
- ガイド：執筆する人／編集・承認：本文は50 KB以内です。公開前に上限の案内を確認して修正します。修正中も公開済みの版は変わりません。（100-revision-body-limit）
  - light：[実画面](screenshots/guide-images/100-revision-body-limit-light-original.png)・[操作箇所](screenshots/guide-images/100-revision-body-limit-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-revision-body-limit-dark-original.png)・[操作箇所](screenshots/guide-images/100-revision-body-limit-dark-marked.png)
- 画面：[PUB-004：本文は50 KB以内です。公開前に上限の案内を確認して修正します。修正中も公開済みの版は変わりません。](screenshots/100-revision-body-limit.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_integrity100.cjs`、`assert.deepEqual(writes,[],"公開前の上限違反は通信しない")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_integrity100.cjs`、`assert.equal((await api(writer,resource(base),200)).id,published.published)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_integrity100.cjs`、`assert.equal(current.sections[0].text,"新しい本文")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_integrity100.cjs`、`assert.equal(hash("verify"),original`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-007
二段階の公開承認で先行管理者を剥奪した場合は、最後の承認と公開を拒否する。

受入テスト：`tests/test_governance.py::test_revoked_publication_approver`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 組織 | 管理権限を変更する |
| 承認する人 | 編集・承認 | 残り段階を承認する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_revoked_publication_approver-e4db2469bc.md)）
- ガイド：承認する人／編集・承認：途中で先行承認者の権限がなくなると、現在の担当者が承認しても公開されません。最新の承認状況を確認し、申請をやり直します。（100-removed-approver）
  - light：[実画面](screenshots/guide-images/100-removed-approver-light-original.png)・[操作箇所](screenshots/guide-images/100-removed-approver-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-removed-approver-dark-original.png)・[操作箇所](screenshots/guide-images/100-removed-approver-dark-marked.png)
- 画面：[PUB-007：途中で先行承認者の権限がなくなると、現在の担当者が承認しても公開されません。最新の承認状況を確認し、申請をやり直します。](screenshots/100-removed-approver.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_integrity100.cjs`、`assert.match((await result.json()).detail,/承認者が変更/)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_integrity100.cjs`、`assert.equal(state.settings.published,null)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_integrity100.cjs`、`assert.equal(state.settings.sequence,voted.sequence)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-033
保存用の節と表示要素を分離し、見出し・タイトルの入力エラーとプレビューの無害な表示を確かめる。

受入テスト：`tests/architecture/test_portal.py::test_editor_preview_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 入力エラーを直して保存前プレビューを確認する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_editor_preview_contract-5f9bb5b445.md)）
- ガイド：執筆する人／編集・承認：保存前のプレビューで見出しと本文を確認します。承認なしの文書は「公開へ」を押し、「即時公開する」で確定します。承認が必要な文書は公開申請へ進みます。（preview）
  - light：[実画面](screenshots/guide-images/preview-light-original.png)・[操作箇所](screenshots/guide-images/preview-light-marked.png)
  - dark：[実画面](screenshots/guide-images/preview-dark-original.png)・[操作箇所](screenshots/guide-images/preview-dark-marked.png)
- 画面：[公開内容を確定する前に見出しと本文を確認できる。](screenshots/preview.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.deepEqual(await page.locator("#preview-content th").allTextContents(),["作業","担当"])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`await page.locator("#preview-content").getByText("復旧には手順書を使います。").waitFor()`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.equal(await page.locator("#body").inputValue(),authored)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-034
添付や分類がなかった既存版を読み、改訂後も旧オブジェクトと版番号の連続性を保持する。

受入テスト：`tests/test_publication.py::test_editor_old_revision`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 既存版を開いて改訂履歴を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_publication-py--test_editor_old_revision-fd846afd8a.md)）
- ガイド：執筆する人／編集・承認：添付や分類が未登録の旧形式の文書も編集画面で本文を確認できます。新たに改訂して公開しても旧版の本文と版番号は維持されます。（100-legacy-revision）
  - light：[実画面](screenshots/guide-images/100-legacy-revision-light-original.png)・[操作箇所](screenshots/guide-images/100-legacy-revision-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-legacy-revision-dark-original.png)・[操作箇所](screenshots/guide-images/100-legacy-revision-dark-marked.png)
- 画面：[PUB-034：添付や分類が未登録の旧形式の文書も編集画面で本文を確認できます。新たに改訂して公開しても旧版の本文と版番号は維持されます。](screenshots/100-legacy-revision.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_control110.cjs`、`assert.deepEqual(history.map(row=>[row.id,row.current])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-036
署名できる担当でも自己承認と置き換わった草稿への判断は確定できない。

受入テスト：`tests/test_publication.py::test_rejected_vote_state`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 承認する人 | 編集・承認 | 担当の版を承認するか差し戻す |
| 執筆する人 | 編集・承認 | 自分の承認待ちの版を開いて操作できないことを確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_publication-py--test_rejected_vote_state-4150171ee1.md)）
- ガイド：執筆する人／編集・承認：自分が申請した版の承認待ち状況は確認できますが、自分自身では公開承認できません。別の担当者が判断した後の古い承認操作も受け付けられません。（100-self-approval-blocked）
  - light：[実画面](screenshots/guide-images/100-self-approval-blocked-light-original.png)・[操作箇所](screenshots/guide-images/100-self-approval-blocked-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-self-approval-blocked-dark-original.png)・[操作箇所](screenshots/guide-images/100-self-approval-blocked-dark-marked.png)
- 画面：[PUB-036：作成者本人には自分の承認待ちの版への承認操作を表示しない。](screenshots/100-self-approval-blocked.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/writer_journey99.cjs`、`assert.equal(selected(b,"rev",submitted.draft).status,"差戻し")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/writer_journey99.cjs`、`assert.equal(selected(b,"rev",submitted.draft).rejected_by,"reviewer")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/writer_journey99.cjs`、`assert.equal(outcome.published,old)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.equal(await button("この版を承認").count(),0)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-038
本人の公開取下げ後は古い承認を拒否し、差戻し理由を本人の作業画面だけに表示する。

受入テスト：`tests/test_governance.py::test_publication_withdrawal`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 公開申請を取り下げ、差戻し理由を確認する |
| 承認する人 | 編集・承認 | 古い申請を判断する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_publication_withdrawal-c470cc543e.md)）
- ガイド：執筆する人／編集・承認：公開申請した本人が作業版から「公開申請を取り下げる」を押します。取下げの完了を確認し、その申請に対する古い承認操作ができなくなったことを確認します。（94-first-withdrawn）
  - light：[実画面](screenshots/guide-images/94-first-withdrawn-light-original.png)・[操作箇所](screenshots/guide-images/94-first-withdrawn-light-marked.png)
  - dark：[実画面](screenshots/guide-images/94-first-withdrawn-dark-original.png)・[操作箇所](screenshots/guide-images/94-first-withdrawn-dark-marked.png)
- 画面：[UI-036 / PUB-038：公開差戻し（1280px・ダーク）。理由が空なら送信せず、入力欄の直下に案内して焦点を戻す。](screenshots/115-publication-return-empty-1280-dark.png)
- 画面：[UI-036 / PUB-038：公開差戻し（1280px・ライト）。理由が空なら送信せず、入力欄の直下に案内して焦点を戻す。](screenshots/115-publication-return-empty-1280-light.png)
- 画面：[UI-036 / PUB-038：公開差戻し（390px・ダーク）。理由が空なら送信せず、入力欄の直下に案内して焦点を戻す。](screenshots/115-publication-return-empty-390-dark.png)
- 画面：[UI-036 / PUB-038：公開差戻し（390px・ライト）。理由が空なら送信せず、入力欄の直下に案内して焦点を戻す。](screenshots/115-publication-return-empty-390-light.png)
- 画面：[PUB-038：初回の公開申請を本人が取り下げ、完了の案内を確認する。](screenshots/94-first-withdrawn.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_evidence94.cjs`、`assert.deepEqual([saved.draft,saved.published,saved.sequence],[null,null,draft.sequence+1])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/writer_journey99.cjs`、`assert.equal(selected(b,"rev",resubmitted.draft).status,"取下げ")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/writer_journey99.cjs`、`assert.deepEqual(reply.request().postDataJSON(),{expected:resubmitted.sequence})`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-039
最近開いた文書とお気に入りを本人ごとに分け、削除後も監査を保持し、失効後は題名を隠す。

受入テスト：`tests/test_governance.py::test_personal_shelf`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | お気に入りと最近見た文書を確認し解除する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_personal_shelf-d2ddc9154a.md)）
- ガイド：閲覧する人／文書：文書を開き、「お気に入りに追加」を押します。文書一覧でお気に入りを開き、保存した文書を確認します。不要になったら「解除」を押します。最近開いた履歴から削除しても、お気に入りは消えません。（94-favorites）
  - light：[実画面](screenshots/guide-images/94-favorites-light-original.png)・[操作箇所](screenshots/guide-images/94-favorites-light-marked.png)
  - dark：[実画面](screenshots/guide-images/94-favorites-dark-original.png)・[操作箇所](screenshots/guide-images/94-favorites-dark-marked.png)
- 画面：[PUB-039：自分のお気に入りに追加した文書が、最近開いた文書の履歴から削除した後もお気に入りに残る。](screenshots/94-favorites.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_journey99.cjs`、`assert.equal(Boolean(after.favorites[favoriteKey]),add)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_journey99.cjs`、`assert.deepEqual(reply.request().postDataJSON(),{revision:newer,action:"解除"})`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_journey99.cjs`、`assert.equal(await page.getByRole("link",{name:newTitle,exact:true}).count(),0)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-040
管理者の送信前確認と所属を照合し、再送・二人の既読・所属変更・未対応の承認を独立に管理する。

受入テスト：`tests/test_governance.py::test_personal_notices`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 公開通知 | 通知対象を確認して送信する |
| 閲覧する人 | 公開通知 | 未読と要対応を確認する |
| 執筆する人 | 公開通知 | 公開された版を開いて内容を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_personal_notices-92e7e5f317.md)）
- ガイド：執筆する人／公開通知：公開された版を開いて内容を確認します。（notices）
  - light：[実画面](screenshots/guide-images/notices-light-original.png)・[操作箇所](screenshots/guide-images/notices-light-marked.png)
  - dark：[実画面](screenshots/guide-images/notices-dark-original.png)・[操作箇所](screenshots/guide-images/notices-dark-marked.png)
- 画面：[UI-062：同じ利用者が別タブに戻っても既読が反映され、要対応は残る。](screenshots/109-notice-tab-read.png)
- 画面：[公開通知の一覧を開ける。](screenshots/notices.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/notice_tabs109.cjs`、`[notice-tab-same-user]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/notice_tabs109.cjs`、`[notice-tab-other-user]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/notice_tabs109.cjs`、`[notice-tab-refetch]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/admin_trace99.cjs`、`assert.deepEqual(d[0].after[1],{id:row.id,owner:"reader"})`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-041
権限外の文書を除いて文書と公開通知をID順に区切り、名簿の取得範囲とページの境界を照合する。

受入テスト：`tests/test_storage.py::test_document_windows`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 文書一覧の範囲とページを確認する |
| 閲覧する人 | 公開通知 | 通知一覧を確認する |
| 管理者 | 組織 | 名簿を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_storage-py--test_document_windows-4a55c21f3a.md)）
- ガイド：閲覧する人／文書：文書一覧のページ送りでは節目のページから最後まで移動できます。最後のページでは次へ、先頭のページでは前へが表示されません。（100-pagination-last）
  - light：[実画面](screenshots/guide-images/100-pagination-last-light-original.png)・[操作箇所](screenshots/guide-images/100-pagination-last-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-pagination-last-dark-original.png)・[操作箇所](screenshots/guide-images/100-pagination-last-dark-marked.png)
- 画面：[PUB-041：文書一覧のページ送りでは節目のページから最後まで移動できます。最後のページでは次へ、先頭のページでは前へが表示されません。](screenshots/100-pagination-last.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/list_return112.cjs`、`assert.deepEqual([first.total,first.rows.length,first.rows.every(row=>row.project===deepScope.id)],[111,10,true])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/list_return112.cjs`、`assert.deepEqual([data.total,data.number,data.rows.length],[111,to,rows])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/list_return112.cjs`、`assert.equal(await page.locator("article .entry").count(),rows)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/list_return112.cjs`、`assert.deepEqual(legacyLoads,[],"ページ遷移で全件取得に戻らない")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-042
個人の作業保存は公開版と履歴に混ぜず、掲載停止で添付・引用・通知を隠し、再公開時は閲覧承認を取り直す。

受入テスト：`tests/test_governance.py::test_publication_control`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 個人下書きを保存し掲載停止・再公開する |
| 閲覧する人 | 文書 | 公開版と添付を確認する |
| 閲覧する人 | 質問 | 引用を確認する |
| 閲覧する人 | 公開通知 | 通知を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_publication_control-b3306d9087.md)）
- ガイド：執筆する人／編集・承認：「受付停止」は新規申請だけを止め、承認済みの閲覧は続きます。「掲載停止」は閲覧も止めます。確定前の影響範囲を確認し、受付再開と再公開を使い分けます。（110-publication-controls）
  - light：[実画面](screenshots/guide-images/110-publication-controls-light-original.png)・[操作箇所](screenshots/guide-images/110-publication-controls-light-marked.png)
  - dark：[実画面](screenshots/guide-images/110-publication-controls-dark-original.png)・[操作箇所](screenshots/guide-images/110-publication-controls-dark-marked.png)
- ガイド：執筆する人／編集・承認：「掲載停止」で公開版を非公開にします。添付・引用・通知からも参照できなくなります。「再公開」しても以前の個別閲覧承認は戻らないため、必要な閲覧承認を取り直します。（110-publication-paused）
  - light：[実画面](screenshots/guide-images/110-publication-paused-light-original.png)・[操作箇所](screenshots/guide-images/110-publication-paused-light-marked.png)
  - dark：[実画面](screenshots/guide-images/110-publication-paused-dark-original.png)・[操作箇所](screenshots/guide-images/110-publication-paused-dark-marked.png)
- ガイド：執筆する人／編集・承認：文書の本文と添付を選び、「下書きを保存」を押します。開き直したときは「自分の作業を読み込む」を押し、添付と編集内容が戻ることを確認します。（94-personal-files）
  - light：[実画面](screenshots/guide-images/94-personal-files-light-original.png)・[操作箇所](screenshots/guide-images/94-personal-files-light-marked.png)
  - dark：[実画面](screenshots/guide-images/94-personal-files-dark-original.png)・[操作箇所](screenshots/guide-images/94-personal-files-dark-marked.png)
- 画面：[PUB-048：受付停止と掲載停止を別々に表示し、現行版・公開履歴・改訂理由を確認できる。](screenshots/110-publication-controls.png)
- 画面：[PUB-048：掲載停止中の公開版と旧版を区別し、個人下書きを公開履歴に含めない。](screenshots/110-publication-paused.png)
- 画面：[PUB-048：即時公開した改訂版と旧版の理由、通常改訂と閲覧範囲変更での再承認の違いを確認できる。](screenshots/110-revision-grant.png)
- 画面：[PUB-046 / PUB-042：作成者が個人下書きを読み込み直すと、保存した3バイトの添付が選択されている。](screenshots/94-personal-files.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_control110.cjs`、`[publication-cancel]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_control110.cjs`、`[publication-paused-badge]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_control110.cjs`、`assert.deepEqual(writes,["受付停止","掲載停止","再公開","受付再開"])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/writer_journey99.cjs`、`assert.equal(document(b).access_epoch,document(a).access_epoch)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/writer_journey99.cjs`、`assert.equal(selected(snapshot(),"access",grant.id).generation,grant.generation)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-045
承認者は申請版と許可された現行版の差分を確認し、未承認の版や閲覧できない比較元を公開しない。

受入テスト：`tests/test_publication.py::test_review_comparison`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 承認する人 | 編集・承認 | 申請版と公開版の差分を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_publication-py--test_review_comparison-8657d714b9.md)）
- ガイド：承認する人／編集・承認：担当する公開承認を開き、公開承認の差分で現行版と申請版の削除・追加を見比べます。閲覧できない版や未承認版は閲覧者に公開されません。（100-review-diff）
  - light：[実画面](screenshots/guide-images/100-review-diff-light-original.png)・[操作箇所](screenshots/guide-images/100-review-diff-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-review-diff-dark-original.png)・[操作箇所](screenshots/guide-images/100-review-diff-dark-marked.png)
- 画面：[PUB-045：担当者が申請版と公開版の差分を開き、公開版がまだ切り替わらないことを確認する。](screenshots/100-review-diff.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/review_diff145.cjs`、`assert.deepEqual([proposalView.publication_comparison.base,proposalView.publication_comparison.proposed]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-046
添付を含む個人下書きは本人が再取得でき、公開・他人の下書きからは参照できない。

受入テスト：`tests/test_governance.py::test_personal_draft_attachments`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 添付付き個人下書きを保存して読み直す |
| 閲覧する人 | 文書 | 公開版を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_personal_draft_attachments-4065749f39.md)）
- ガイド：執筆する人／編集・承認：文書の本文と添付を選び、「下書きを保存」を押します。開き直したときは「自分の作業を読み込む」を押し、添付と編集内容が戻ることを確認します。（94-personal-files）
  - light：[実画面](screenshots/guide-images/94-personal-files-light-original.png)・[操作箇所](screenshots/guide-images/94-personal-files-light-marked.png)
  - dark：[実画面](screenshots/guide-images/94-personal-files-dark-original.png)・[操作箇所](screenshots/guide-images/94-personal-files-dark-marked.png)
- 画面：[PUB-046 / PUB-042：作成者が個人下書きを読み込み直すと、保存した3バイトの添付が選択されている。](screenshots/94-personal-files.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`assert.deepEqual((await saved.json()).attachments,[attachment])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`assert.equal(personal.generation,1)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`assert.deepEqual(personal.attachments,[attachment])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_reader94.cjs`、`assert.equal(await editor.locator("#title").inputValue(),"非公開案")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-047
文書のカバーは添付した版に固定し、不正なPNG・別版・権限外の読み出しを拒否する。

受入テスト：`tests/test_api.py::test_revision_cover_roundtrip`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 添付からカバーを指定する |
| 閲覧する人 | 文書 | 版とカバーを確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_api-py--test_revision_cover_roundtrip-91cbd7f46e.md)）
- ガイド：閲覧する人／文書：文書を開くと公開版に指定されたカバー画像を確認できます。閲覧可能な版の添付からのみ表示されます。画像が取得できない場合でも別の版のカバーに差し替わりません。（145-cover-desktop）
  - light：[実画面](screenshots/guide-images/145-cover-desktop-light-original.png)・[操作箇所](screenshots/guide-images/145-cover-desktop-light-marked.png)
  - dark：[実画面](screenshots/guide-images/145-cover-desktop-dark-original.png)・[操作箇所](screenshots/guide-images/145-cover-desktop-dark-marked.png)
- ガイド：閲覧する人／文書：閲覧する人が文書を開くと、現行の公開版と同じ版のカバー画像が表示されます。本文・版番号・画像を確認します。（100-cover-reader-pin）
  - light：[実画面](screenshots/guide-images/100-cover-reader-pin-light-original.png)・[操作箇所](screenshots/guide-images/100-cover-reader-pin-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-cover-reader-pin-dark-original.png)・[操作箇所](screenshots/guide-images/100-cover-reader-pin-dark-marked.png)
- ガイド：閲覧する人／文書：文書を開いた直後に公開版が更新され、旧版のカバーを取得できなかった場合は「カバー画像を表示できません。」と表示されます。文書を開き直して新しい版を確認します。（100-cover-reader-obsolete）
  - light：[実画面](screenshots/guide-images/100-cover-reader-obsolete-light-original.png)・[操作箇所](screenshots/guide-images/100-cover-reader-obsolete-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-cover-reader-obsolete-dark-original.png)・[操作箇所](screenshots/guide-images/100-cover-reader-obsolete-dark-marked.png)
- 画面：[デモ0:03〜0:08。添付の中から指定したカバーを同じ版の本文と確認できる。](screenshots/145-cover-desktop.png)
- 画面：[スマートフォン幅でも版に対応するカバーと文書名が横にはみ出さない。](screenshots/145-cover-mobile.png)
- 画面：[PUB-047：閲覧する人が文書を開くと、現行の公開版と同じ版のカバー画像が表示されます。本文・版番号・画像を確認します。](screenshots/100-cover-reader-pin.png)
- 画面：[PUB-047：文書を開いた直後に公開版が更新され、旧版のカバーを取得できなかった場合は「カバー画像を表示できません。」と表示されます。文書を開き直して新しい版を確認します。](screenshots/100-cover-reader-obsolete.png)
- 追試観測点：工程 `portal`、`tests/e2e/cover_reader.cjs`、`assert.equal(submitted.postDataJSON().cover_attachment,name)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/cover_reader.cjs`、`assert.equal(saved.status(),201,"[cover-publish-current-route]")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/cover_reader.cjs`、`assert.deepEqual(sentCover,{name,data:sample})`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/cover_reader.cjs`、`assert.equal(publicationWrites.length,1,"[cover-publish-once]")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/cover_reader.cjs`、`assert.equal(pin,publishedRevision)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/cover_reader.cjs`、`assert.equal(await page.getByLabel("カバー画像",{exact:true}).inputValue(),name)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/cover_reader.cjs`、`assert.equal(pin,(await current.json()).id)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/cover_reader.cjs`、`assert.deepEqual(await response.body(),Buffer.from(sample,"base64"))`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/cover_reader.cjs`、`assert.equal(await page.locator(".reader-cover").count(),0)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/cover_reader.cjs`、`[cover-reader-real-pin]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/cover_reader.cjs`、`[cover-reader-real-obsolete]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/cover_reader.cjs`、`[cover-reader-refusal-no-audit]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/cover_reader.cjs`、`[cover-reader-cleared-attachment]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/cover_reader.cjs`、`[cover-reader-nonmutating]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-048
受付停止と掲載停止、受付再開と再公開で、承認済みの閲覧に及ぶ違いを確定前に確認できる。掲載停止中は承認結果と公開履歴で停止対象の版を旧版と区別できる。通常の改訂では閲覧を続けられ、閲覧範囲の変更後は再承認で同じ版を読める。

受入テスト：`tests/architecture/test_portal.py::test_publication_control_explains_each_effect`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 公開履歴と受付停止・掲載停止・再公開を確認する |
| 閲覧する人 | 文書 | 閲覧承認によるアクセスを確認する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_publication_control_explains_each_effect-5065600195.md)）
- ガイド：執筆する人／編集・承認：「受付停止」は新規申請だけを止め、承認済みの閲覧は続きます。「掲載停止」は閲覧も止めます。確定前の影響範囲を確認し、受付再開と再公開を使い分けます。（110-publication-controls）
  - light：[実画面](screenshots/guide-images/110-publication-controls-light-original.png)・[操作箇所](screenshots/guide-images/110-publication-controls-light-marked.png)
  - dark：[実画面](screenshots/guide-images/110-publication-controls-dark-original.png)・[操作箇所](screenshots/guide-images/110-publication-controls-dark-marked.png)
- ガイド：執筆する人／編集・承認：「掲載停止」で公開版を非公開にします。添付・引用・通知からも参照できなくなります。「再公開」しても以前の個別閲覧承認は戻らないため、必要な閲覧承認を取り直します。（110-publication-paused）
  - light：[実画面](screenshots/guide-images/110-publication-paused-light-original.png)・[操作箇所](screenshots/guide-images/110-publication-paused-light-marked.png)
  - dark：[実画面](screenshots/guide-images/110-publication-paused-dark-original.png)・[操作箇所](screenshots/guide-images/110-publication-paused-dark-marked.png)
- 画面：[PUB-048：受付停止と掲載停止を別々に表示し、現行版・公開履歴・改訂理由を確認できる。](screenshots/110-publication-controls.png)
- 画面：[PUB-048：掲載停止中の公開版と旧版を区別し、個人下書きを公開履歴に含めない。](screenshots/110-publication-paused.png)
- 画面：[PUB-048：即時公開した改訂版と旧版の理由、通常改訂と閲覧範囲変更での再承認の違いを確認できる。](screenshots/110-revision-grant.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_control110.cjs`、`[publication-stop-no-write]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_control110.cjs`、`[publication-cancel]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_control110.cjs`、`[publication-paused-badge]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_control110.cjs`、`assert.ok(message.startsWith(action+"を確定しますか？")&&impacts[action].every(phrase=>message.includes(phrase))`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-049
読者には現行版の公開日を日本時間で示し、記録のない日付や旧版を推測せず、編集・審査用の改訂理由を渡さない。

受入テスト：`tests/test_governance.py::test_reader_current_publication`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 現行版の公開日を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_governance-py--test_reader_current_publication-624543c249.md)）
- ガイド：閲覧する人／文書：現在公開されている文書を開き、版番号と公開日を確認します。作業中の改訂理由や旧版の日付は表示されません。（110-reader-current）
  - light：[実画面](screenshots/guide-images/110-reader-current-light-original.png)・[操作箇所](screenshots/guide-images/110-reader-current-light-marked.png)
  - dark：[実画面](screenshots/guide-images/110-reader-current-dark-original.png)・[操作箇所](screenshots/guide-images/110-reader-current-dark-marked.png)
- 画面：[PUB-049：一般の読者には現行の版と公開日を表示し、編集や審査の理由を含めない。](screenshots/110-reader-current.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_publication110.cjs`、`[reader-public-fields]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_publication110.cjs`、`assert.equal(await badge.innerText(),"第"+result.number+"版 · 現行 · 公開日 "+result.published_on+"（日本時間）")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_publication110.cjs`、`assert.equal(file.status(),expected ? 200 : 404)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_publication110.cjs`、`assert.equal((await api(resource+"?workspace=true",reviewer,200)).reason,reason)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-050
同じ文書の通常改訂では閲覧権を維持し、範囲変更後は参照・添付・検索・引用・通知・所属監査に新しい権限を反映する。

受入テスト：`tests/test_publication_scope_journey.py::test_publication_scopes_and_versions_across_channels`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 通常改訂と閲覧範囲変更を行う |
| 閲覧する人 | 文書 | 閲覧権と添付を確認する |
| 閲覧する人 | 質問 | 検索と回答を確認する |
| 閲覧する人 | 公開通知 | 通知を確認する |
| 監査担当 | 閲覧状況 | 所属監査を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_publication_scope_journey-py--test_publication_scopes_and_versions_across_channels-8e56f0833d.md)）
- ガイド：執筆する人／編集・承認：文書の公開条件・閲覧範囲を開いて設定を更新します。公開版は変わりませんが、閲覧範囲を変更すると対象の利用者も改めて閲覧承認を受けます。（100-changed-scope）
  - light：[実画面](screenshots/guide-images/100-changed-scope-light-original.png)・[操作箇所](screenshots/guide-images/100-changed-scope-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-changed-scope-dark-original.png)・[操作箇所](screenshots/guide-images/100-changed-scope-dark-marked.png)
- 画面：[PUB-050：文書の公開条件・閲覧範囲を開いて設定を更新します。公開版は変わりませんが、閲覧範囲を変更すると対象の利用者も改めて閲覧承認を受けます。](screenshots/100-changed-scope.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_control110.cjs`、`assert.deepEqual(configured.viewers,[narrow.id])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_control110.cjs`、`assert.equal(configured.published,current.published)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_control110.cjs`、`assert.equal(again.status,"承認待ち"`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_journey99.cjs`、`assert.equal(body.id,newer);assert.equal(body.sections[0].text,newText)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_journey99.cjs`、`assert.deepEqual(after.objects,before.objects)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-051
公開承認は先行段階と適用条件を満たす担当者がどちらの順でも決定でき、合流まで公開版を切り替えない。

受入テスト：`tests/test_approval_graph.py::test_parallel_publication_graph`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 並列・条件分岐と合流を編集する |
| 承認する人 | 編集・承認 | 自分の担当段階を個別に承認する |
- 受入テスト結果：合格（[実測1](items/tests-test_approval_graph-py--test_parallel_publication_graph-a--ab7c57af9b.md)、[実測2](items/tests-test_approval_graph-py--test_parallel_publication_graph-b--19fe0f37ab.md)）
- ガイド：執筆する人／編集・承認：並列承認が有効な環境では、公開条件の承認経路を図で編集し、先行段階と適用条件を指定します。保存前に次回の承認経路を試行し、既存申請と区別します。（105-graph-edit-1280）
  - light：[実画面](screenshots/guide-images/105-graph-edit-1280-light-original.png)・[操作箇所](screenshots/guide-images/105-graph-edit-1280-light-marked.png)
  - dark：[実画面](screenshots/guide-images/105-graph-edit-1280-dark-original.png)・[操作箇所](screenshots/guide-images/105-graph-edit-1280-dark-marked.png)
- ガイド：承認する人／編集・承認：並列承認が有効な環境で公開申請を開くと、担当と先行段階を図で確認できます。自分が担当する有効な段階を選び、合流までの承認状況を確認します。（105-graph-progress-1280）
  - light：[実画面](screenshots/guide-images/105-graph-progress-1280-light-original.png)・[操作箇所](screenshots/guide-images/105-graph-progress-1280-light-marked.png)
  - dark：[実画面](screenshots/guide-images/105-graph-progress-1280-dark-original.png)・[操作箇所](screenshots/guide-images/105-graph-progress-1280-dark-marked.png)
- 画面：[PUB-051：並列段階・条件・合流を図から編集する（1280px）。](screenshots/105-graph-edit-1280.png)
- 画面：[PUB-051：並列段階・条件・合流を図から編集する（390px）。](screenshots/105-graph-edit-390.png)
- 画面：[PUB-051：上位部署の並列承認設定を保存し再表示した図（1280px）。](screenshots/105-graph-group-1280.png)
- 画面：[PUB-051：上位部署の並列承認設定を保存し再表示した図（390px）。](screenshots/105-graph-group-390.png)
- 画面：[PUB-051：全体の並列・条件分岐を保存し再表示した図（1280px）。](screenshots/105-graph-policy-1280.png)
- 画面：[PUB-051：全体の並列・条件分岐を保存し再表示した図（390px）。](screenshots/105-graph-policy-390.png)
- 画面：[PUB-051：並列承認の担当と先行段階を表示する（1280px）。](screenshots/105-graph-progress-1280.png)
- 画面：[PUB-051：並列承認の担当と先行段階を表示する（390px）。](screenshots/105-graph-progress-390.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/approval_graph105.cjs`、`assert.deepEqual(readback.settings.steps,configured.steps)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/approval_graph105.cjs`、`assert.equal((await verified.json()).published,index===2?proposal.draft:base.published)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/approval_graph_layers105.cjs`、`[graph-group-cycle-no-write]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/approval_graph_layers105.cjs`、`assert.equal(voted.published,stage===project.id+"/0"?next.draft:published.published)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-052
所属・停止・メタデータを適用した文書だけを件数とページに含め、版の読取と返却量をページに限定する。

受入テスト：`tests/test_storage.py::test_catalog_pages`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 所属・停止・メタデータを反映した文書一覧と件数を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_storage-py--test_catalog_pages-5440269fc5.md)）
- ガイド：閲覧する人／文書：文書一覧で所属先やメタデータを選ぶと、参照可能な文書だけが件数とページに含まれます。表示された件数とページを確認し、目的の文書を開きます。（100-catalog-page-bounded）
  - light：[実画面](screenshots/guide-images/100-catalog-page-bounded-light-original.png)・[操作箇所](screenshots/guide-images/100-catalog-page-bounded-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-catalog-page-bounded-dark-original.png)・[操作箇所](screenshots/guide-images/100-catalog-page-bounded-dark-marked.png)
- 画面：[PUB-052：文書一覧で所属先やメタデータを選ぶと、参照可能な文書だけが件数とページに含まれます。表示された件数とページを確認し、目的の文書を開きます。](screenshots/100-catalog-page-bounded.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/list_return112.cjs`、`ページ遷移で全件取得に戻らない`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-187
表なしの文書を保ちつつ二つの同名表と本文を同一版として保存し、承認前後で読者へ正しい版を返す。

受入テスト：`tests/test_native_spreadsheets.py::test_native_spreadsheet_revision_roundtrip`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 表付き本文を保存し承認を申請する |
| 閲覧する人 | 文書 | 表を含む同じ公開版を読む |
- 受入テスト結果：合格（[実測1](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_revision_roundtrip-22e24eb79f.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#pub-187)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### PUB-188
不明な形式、重複したID、別文書、セルと範囲・集計の不正参照は公開・保存の前に拒否する。

受入テスト：`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 不正な表参照を修正する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-chart-two-sources--cf7dc7e483.md)、[実測2](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-analytic--5338323aad.md)、[実測3](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-cell--33cbcc2472.md)、[実測4](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-column--5019c040c5.md)、[実測5](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-placement--cc12b975d8.md)、[実測6](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-row--7b6b90c63e.md)、[実測7](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-sheet--d84e2f2689.md)、[実測8](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-duplicate-table--24c5ff9a8b.md)、[実測9](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-foreign-id--0e03975cd8.md)、[実測10](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-cell--590b475657.md)、[実測11](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-chart--5d25266be7.md)、[実測12](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-date--c991d5d3bd.md)、[実測13](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-formula--e920b7d702.md)、[実測14](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-number--871f3981d9.md)、[実測15](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-pivot--734c385796.md)、[実測16](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-range--ffc9b26721.md)、[実測17](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-invalid-type--3191eabea9.md)、[実測18](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-overlap--c46e95658e.md)、[実測19](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-oversized-value--cc2f28afe4.md)、[実測20](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-oversized-workbook--d9970265fc.md)、[実測21](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-reverse-range--c82ee94a10.md)、[実測22](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-section--d0265f7c3f.md)、[実測23](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-unknown-placement--314bc1378c.md)、[実測24](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-version-bool--588966f1e9.md)、[実測25](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-version-float--54d2551098.md)、[実測26](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_invalid_references-version--137a54ea34.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#pub-188)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### PUB-189
本文・表のオブジェクト保存または版・文書の確定途中に停止しても、旧版を保持し再送で版を増やさない。

受入テスト：`tests/test_native_spreadsheets.py::test_native_spreadsheet_atomic_retry`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 部分保存の失敗後に入力を保持し再試行する |
| 閲覧する人 | 文書 | 旧公開版を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_atomic_retry-doc--020e625b86.md)、[実測2](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_atomic_retry-object--6dce801ba5.md)、[実測3](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_atomic_retry-rev--6c259f596e.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#pub-189)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### PUB-190
本人の表付き下書きを世代で保護し、旧クライアント・無効化時・破損時の空表上書きを防ぐ。

受入テスト：`tests/test_native_spreadsheets.py::test_native_spreadsheet_draft_and_recovery`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 本人の表付き下書きを保存・復元し競合を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_spreadsheets-py--test_native_spreadsheet_draft_and_recovery-e419092965.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#pub-190)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### PUB-455
形式、規格、部品、操作、実機の製品・ビルド・言語を区別し、合成試験だけや新しい部品は未検証と表示する。

受入テスト：`tests/test_office_package.py::test_office_455_1_evidence`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 形式、規格、部品、操作、実機の製品・ビルド・言語を区別し、合成試験だけや新しい部品は未検証と表示する |
- 受入テスト結果：合格（[実測1](items/tests-test_office_package-py--test_office_455_1_evidence-561f3153ab.md)）
- ガイド：執筆する人／編集・承認：「形式と差分を確認」を押し、除外内容を確認します。（454-office-import）
  - light：[実画面](screenshots/guide-images/454-office-import-light-original.png)・[操作箇所](screenshots/guide-images/454-office-import-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-import-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-import-dark-marked.png)
- 画面：[PUB-456：取り込む前に形式と保持できない部品を確認する。](screenshots/454-office-import.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-inspection]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-456
取込時に拡張子と実際の形式を照合し、通常形式・ひな形・旧形式・マクロ付き・他形式ごとに原本保管と変換の可否を確認できる。

受入テスト：`tests/test_office_package.py::test_office_455_2_format_detection`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 取り込む前に形式と保持できない部品を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_office_package-py--test_office_455_2_format_detection-303a7ff911.md)）
- ガイド：執筆する人／編集・承認：「形式と差分を確認」を押し、除外内容を確認します。（454-office-import）
  - light：[実画面](screenshots/guide-images/454-office-import-light-original.png)・[操作箇所](screenshots/guide-images/454-office-import-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-import-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-import-dark-marked.png)
- 画面：[PUB-456：取り込む前に形式と保持できない部品を確認する。](screenshots/454-office-import.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-inspection]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-457
未検証の拡張がある部品と計算できないセルを件数・位置付きで検出し、無編集の再取得で原本と関連先を保ち、整合しない編集を止める。

受入テスト：`tests/test_office_package.py::test_office_455_3_preserved_extensions`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 未検証の拡張がある部品と計算できないセルを件数・位置付きで検出し、無編集の再取得で原本と関連先を保ち、整合しない編集を止める |
- 受入テスト結果：合格（[実測1](items/tests-test_office_package-py--test_office_455_3_preserved_extensions-665a485efa.md)）
- ガイド：執筆する人／編集・承認：「形式と差分を確認」を押し、除外内容を確認します。（454-office-import）
  - light：[実画面](screenshots/guide-images/454-office-import-light-original.png)・[操作箇所](screenshots/guide-images/454-office-import-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-import-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-import-dark-marked.png)
- 画面：[PUB-456：取り込む前に形式と保持できない部品を確認する。](screenshots/454-office-import.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-inspection]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-458
部品名と型、関連元と参照先、展開量、件数、深さ、圧縮率と処理期限の検査で壊れた原本や上限超過の確定を防ぐ。

受入テスト：`tests/test_office_package.py::test_office_456_1_limits`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 部品名と型、関連元と参照先、展開量、件数、深さ、圧縮率と処理期限の検査で壊れた原本や上限超過の確定を防ぐ |
- 受入テスト結果：合格（[実測1](items/tests-test_office_package-py--test_office_456_1_limits-25b5e2f017.md)）
- ガイド：執筆する人／編集・承認：「形式と差分を確認」を押し、除外内容を確認します。（454-office-import）
  - light：[実画面](screenshots/guide-images/454-office-import-light-original.png)・[操作箇所](screenshots/guide-images/454-office-import-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-import-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-import-dark-marked.png)
- 画面：[PUB-456：取り込む前に形式と保持できない部品を確認する。](screenshots/454-office-import.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-inspection]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-459
実行部品、署名、外部テンプレート、リンク画像、分割した外部フィールドとデータ接続を実行も取得もせずに拒否し、保護された原本を維持する。

受入テスト：`tests/test_office_package.py::test_office_456_2_nonexecution`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 実行部品、署名、外部テンプレート、リンク画像、分割した外部フィールドとデータ接続を実行も取得もせずに拒否し、保護された原本を維持する |
- 受入テスト結果：合格（[実測1](items/tests-test_office_package-py--test_office_456_2_nonexecution-6c087bc13d.md)）
- ガイド：執筆する人／編集・承認：「形式と差分を確認」を押し、除外内容を確認します。（454-office-import）
  - light：[実画面](screenshots/guide-images/454-office-import-light-original.png)・[操作箇所](screenshots/guide-images/454-office-import-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-import-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-import-dark-marked.png)
- 画面：[PUB-456：取り込む前に形式と保持できない部品を確認する。](screenshots/454-office-import.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-inspection]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-460
確定前の検査と再試行でも外部参照や壊れた部品を拒否し、取消や失敗の後も原本と直前の下書きを取得できる。

受入テスト：`tests/test_office_versions.py::test_office_456_3_failed_import`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 確定前の検査と再試行でも外部参照や壊れた部品を拒否し、取消や失敗の後も原本と直前の下書きを取得できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_versions-py--test_office_456_3_failed_import-7e367a2f2f.md)）
- ガイド：執筆する人／編集・承認：「形式と差分を確認」を押し、除外内容を確認します。（454-office-import）
  - light：[実画面](screenshots/guide-images/454-office-import-light-original.png)・[操作箇所](screenshots/guide-images/454-office-import-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-import-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-import-dark-marked.png)
- 画面：[PUB-456：取り込む前に形式と保持できない部品を確認する。](screenshots/454-office-import.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-inspection]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-461
原本、編集用の出力と公開した配布物を区別し、読者が編集用の直リンクや過去の版を指定しても取得できない。

受入テスト：`tests/test_office_versions.py::test_office_download_permissions`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 原本、編集用の出力と公開した配布物を区別し、読者が編集用の直リンクや過去の版を指定しても取得できない |
- 受入テスト結果：合格（[実測1](items/tests-test_office_versions-py--test_office_download_permissions-37dfa146b1.md)）
- ガイド：執筆する人／編集・承認：「配布内容を確認」を押し、公開範囲を確認します。（454-office-preview）
  - light：[実画面](screenshots/guide-images/454-office-preview-light-original.png)・[操作箇所](screenshots/guide-images/454-office-preview-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-preview-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-preview-dark-marked.png)
- 画面：[PUB-462：選択範囲の抜粋から申請版と配布物を作る。](screenshots/454-office-preview.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-published]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-462
公開対象の可視セルと段落だけから配布ファイルを組み直し、隠し行列、コメント、編集前の文字、作成者、フィールドと未参照部品を残さない。

受入テスト：`tests/test_office_package.py::test_office_457_2_distribution`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 選択範囲の抜粋から申請版と配布物を作る |
- 受入テスト結果：合格（[実測1](items/tests-test_office_package-py--test_office_457_2_distribution-b7f36ebcea.md)）
- ガイド：執筆する人／編集・承認：「配布内容を確認」を押し、公開範囲を確認します。（454-office-preview）
  - light：[実画面](screenshots/guide-images/454-office-preview-light-original.png)・[操作箇所](screenshots/guide-images/454-office-preview-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-preview-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-preview-dark-marked.png)
- 画面：[PUB-462：選択範囲の抜粋から申請版と配布物を作る。](screenshots/454-office-preview.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-visible-only]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-463
承認待ち・差し戻し中は旧版だけを検索、引用、配布し、承認で申請時の値へ切り替え、失効後の取得を拒否し、旧版を復元できる。

受入テスト：`tests/test_office_versions.py::test_office_457_3_publication`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 承認待ち・差し戻し中は旧版だけを検索、引用、配布し、承認で申請時の値へ切り替え、失効後の取得を拒否し、旧版を復元できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_versions-py--test_office_457_3_publication-e693cdae86.md)）
- ガイド：執筆する人／編集・承認：「配布内容を確認」を押し、公開範囲を確認します。（454-office-preview）
  - light：[実画面](screenshots/guide-images/454-office-preview-light-original.png)・[操作箇所](screenshots/guide-images/454-office-preview-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-preview-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-preview-dark-marked.png)
- 画面：[PUB-462：選択範囲の抜粋から申請版と配布物を作る。](screenshots/454-office-preview.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-published]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-464
Officeの取込・展開・保存、本文内の表、公開本文と添付の異なる上限を画面とAPIで確認し、上限ちょうどまで保存できる。

受入テスト：`tests/test_office_capacity.py::test_office_458_1_budgets`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | Officeの取込・展開・保存、本文内の表、公開本文と添付の異なる上限を画面とAPIで確認し、上限ちょうどまで保存できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_capacity-py--test_office_458_1_budgets-492361d23b.md)）
- ガイド：執筆する人／編集・承認：「形式と差分を確認」を押し、除外内容を確認します。（454-office-import）
  - light：[実画面](screenshots/guide-images/454-office-import-light-original.png)・[操作箇所](screenshots/guide-images/454-office-import-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-import-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-import-dark-marked.png)
- 画面：[PUB-456：取り込む前に形式と保持できない部品を確認する。](screenshots/454-office-import.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-inspection]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-466
容量不足・時間切れ・保存中断・競合に遭っても原本と直前の下書きを失わず、読取専用への切替と再試行を挟んで同じ変更を一度だけ確定できる。

受入テスト：`tests/test_office_capacity.py::test_office_458_3_recovery`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 容量不足・時間切れ・保存中断・競合に遭っても原本と直前の下書きを失わず、読取専用への切替と再試行を挟んで同じ変更を一度だけ確定できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_capacity-py--test_office_458_3_recovery-820c61da36.md)）
- ガイド：執筆する人／編集・承認：双方の値を比較してから「変更を保存」を押します。（454-office-conflict）
  - light：[実画面](screenshots/guide-images/454-office-conflict-light-original.png)・[操作箇所](screenshots/guide-images/454-office-conflict-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-conflict-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-conflict-dark-marked.png)
- 画面：[PUB-470：競合を解消して手元の値を保存する。](screenshots/454-office-conflict.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-conflict]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-470
共同編集で作業中の位置を共有し、別のセルや段落の変更を採り入れ、同じ位置の変更と構造を変える操作の競合を検出する。

受入テスト：`tests/test_office_versions.py::test_office_460_1_concurrent_positions`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 競合を解消して手元の値を保存する |
- 受入テスト結果：合格（[実測1](items/tests-test_office_versions-py--test_office_460_1_concurrent_positions-08fd291266.md)）
- ガイド：執筆する人／編集・承認：双方の値を比較してから「変更を保存」を押します。（454-office-conflict）
  - light：[実画面](screenshots/guide-images/454-office-conflict-light-original.png)・[操作箇所](screenshots/guide-images/454-office-conflict-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-conflict-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-conflict-dark-marked.png)
- 画面：[PUB-470：競合を解消して手元の値を保存する。](screenshots/454-office-conflict.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-conflict]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-471
別タブの再送で版を増やさず、他の編集者の確定を取り消せず、手元で再編集したファイルの基準版がずれた場合は再取込を止める。

受入テスト：`tests/test_office_versions.py::test_office_460_2_resend`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 別タブの再送で版を増やさず、他の編集者の確定を取り消せず、手元で再編集したファイルの基準版がずれた場合は再取込を止める |
- 受入テスト結果：合格（[実測1](items/tests-test_office_versions-py--test_office_460_2_resend-7b578c7cc1.md)）
- ガイド：執筆する人／編集・承認：双方の値を比較してから「変更を保存」を押します。（454-office-conflict）
  - light：[実画面](screenshots/guide-images/454-office-conflict-light-original.png)・[操作箇所](screenshots/guide-images/454-office-conflict-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-conflict-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-conflict-dark-marked.png)
- 画面：[PUB-470：競合を解消して手元の値を保存する。](screenshots/454-office-conflict.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-retry-once]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-472
申請後に共同下書きを編集しても申請版は変わらず、担当者から外れると再同期、入力、プレビュー、原本と編集用の取得が止まる。

受入テスト：`tests/test_office_versions.py::test_office_460_3_revoked`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 申請後に共同下書きを編集しても申請版は変わらず、担当者から外れると再同期、入力、プレビュー、原本と編集用の取得が止まる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_versions-py--test_office_460_3_revoked-4b6d51b928.md)）
- ガイド：執筆する人／編集・承認：双方の値を比較してから「変更を保存」を押します。（454-office-conflict）
  - light：[実画面](screenshots/guide-images/454-office-conflict-light-original.png)・[操作箇所](screenshots/guide-images/454-office-conflict-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-conflict-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-conflict-dark-marked.png)
- 画面：[PUB-470：競合を解消して手元の値を保存する。](screenshots/454-office-conflict.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-conflict]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-473
範囲の配布とブック全体の編集を使い分け、シート順、表示状態、タブ色、固定位置、列幅、行高とアウトラインを保持できる。

受入テスト：`tests/test_office_workbook.py::test_office_461_1_whole_book`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | セルに数式を入力して再計算する |
- 受入テスト結果：合格（[実測1](items/tests-test_office_workbook-py--test_office_461_1_whole_book-58d4cef426.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-474
移動・改名・複製・削除前に参照元を確認し、空白や引用符を含む名前、内部リンクと、同名のブック定義・シート定義を区別できる。

受入テスト：`tests/test_office_workbook.py::test_office_461_2_references`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 移動・改名・複製・削除前に参照元を確認し、空白や引用符を含む名前、内部リンクと、同名のブック定義・シート定義を区別できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_workbook-py--test_office_461_2_references-fb9f097f48.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-475
共有文字列の部分書式・ふりがなと空白・書式だけのセルを残し、全シート取得の権限がない編集者には公開範囲の配布を案内する。

受入テスト：`tests/test_office_workbook.py::test_office_461_3_rich_cells`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 共有文字列の部分書式・ふりがなと空白・書式だけのセルを残し、全シート取得の権限がない編集者には公開範囲の配布を案内する |
- 受入テスト結果：合格（[実測1](items/tests-test_office_workbook-py--test_office_461_3_rich_cells-bb687d765d.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-476
Excelの演算順序、空欄と空文字、数値文字列、真偽値、有効桁、比較、丸めとエラーの伝播を同じ入力で照合できる。

受入テスト：`tests/test_office_formula.py::test_office_462_1_semantics`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | Excelの演算順序、空欄と空文字、数値文字列、真偽値、有効桁、比較、丸めとエラーの伝播を同じ入力で照合できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_formula-py--test_office_462_1_semantics-e61199999a.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-477
1900年と1904年の方式、架空の日付を含む59〜61、時刻、経過時間、和暦と先頭ゼロを含む長い識別子を区別できる。

受入テスト：`tests/test_office_formula.py::test_office_462_2_dates`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 1900年と1904年の方式、架空の日付を含む59〜61、時刻、経過時間、和暦と先頭ゼロを含む長い識別子を区別できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_formula-py--test_office_462_2_dates-e44648a17f.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-478
手動計算・揮発性関数・循環・反復計算と保存値を区別し、古い計算結果の申請を防いで再計算を明示的に確定できる。

受入テスト：`tests/test_office_formula.py::test_office_462_3_calculation_lock`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 手動計算・揮発性関数・循環・反復計算と保存値を区別し、古い計算結果の申請を防いで再計算を明示的に確定できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_formula-py--test_office_462_3_calculation_lock-990c73900a.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-479
既存41関数と追加の積和・条件付き集計・検索・文字・日付・統計・財務関数を引数の省略・検索方向・重複・集計先の範囲とともに検査し、未検証の候補を区別できる。

受入テスト：`tests/test_office_formula.py::test_office_463_1_function_index`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 既存41関数と追加の積和・条件付き集計・検索・文字・日付・統計・財務関数を引数数や検索方向とともに検査し、未検証の候補を区別できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_formula-py--test_office_463_1_function_index-494a102014.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-480
動的配列、配列定数、暗黙の交差、スピル参照と共有式を保持し、展開先の衝突を示して解消後に再展開できる。

受入テスト：`tests/test_office_formula.py::test_office_463_2_dynamic_arrays`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 動的配列、配列定数、暗黙の交差、スピル参照と共有式を保持し、展開先の衝突を示して解消後に再展開できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_formula-py--test_office_463_2_dynamic_arrays-70d48f849a.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-481
名前とLET・LAMBDAを展開し、未知の関数、未確定の外部式や再帰上限をゼロや空欄に置き換えず、編集前の式を残せる。

受入テスト：`tests/test_office_formula.py::test_office_463_3_names_and_lambda`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 名前とLET・LAMBDAを展開し、未知の関数、未確定の外部式や再帰上限をゼロや空欄に置き換えず、編集前の式を残せる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_formula-py--test_office_463_3_names_and_lambda-544bea2faf.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-482
正負・ゼロ・文字の書式、通貨、和暦、分数、指数、テーマ色と濃淡、基準書式、斜線、結合、縦書き・折返し・縮小を選択範囲で変更できる。

受入テスト：`tests/test_office_rules.py::test_office_464_1_number_and_cell_styles`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 正負・ゼロ・文字の書式、通貨、和暦、分数、指数、テーマ色と濃淡、基準書式、斜線、結合、縦書き・折返し・縮小を選択範囲で変更できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_rules-py--test_office_464_1_number_and_cell_styles-a3e9e19022.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-483
入力時の案内、拒否・警告を編集し、範囲や名前を使う規則と、相対式・重複・上位・色尺度・バー・アイコンの優先順位と停止条件を再現できる。

受入テスト：`tests/test_office_rules.py::test_office_464_2_validation_and_conditions`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 入力時の案内、拒否・警告を編集し、範囲や名前を使う規則と、相対式・重複・上位・色尺度・バー・アイコンの優先順位と停止条件を再現できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_rules-py--test_office_464_2_validation_and_conditions-f13fc99820.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-484
保護シートのロックされた合計と非表示の式を守り、許されたセル入力だけを反映し、ブック構造・操作制限と文継の認可を区別できる。

受入テスト：`tests/test_office_rules.py::test_office_464_3_protection`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 保護シートのロックされた合計と非表示の式を守り、許されたセル入力だけを反映し、ブック構造・操作制限と文継の認可を区別できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_rules-py--test_office_464_3_protection-b53d95a5d7.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-485
テーブルの作成・改名・列名変更・明細の追記と削除で、集計行、計算列、当該行、見出し、データ、総計と別シートの参照を更新できる。

受入テスト：`tests/test_office_tables.py::test_office_465_1_structured_table`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | テーブルの作成・改名・列名変更・明細の追記と削除で、集計行、計算列、当該行、見出し、データ、総計と別シートの参照を更新できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_tables-py--test_office_465_1_structured_table-b56800d676.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-486
値・色・年月日・上位下位・空白で絞り、手動非表示との違いを守りながら、複数列の並べ替え、重複削除と区切り位置を確認できる。

受入テスト：`tests/test_office_tables.py::test_office_465_2_filters`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 値・色・年月日・上位下位・空白で絞り、手動非表示との違いを守りながら、複数列の並べ替え、重複削除と区切り位置を確認できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_tables-py--test_office_465_2_filters-82f5f1e984.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-487
Excelから文字・式・書式と結合を区別して貼り付け、演算・空白無視・転置・連続入力・候補と可視セル選択を使い、一括操作を取り消して再実行できる。

受入テスト：`tests/test_office_tables.py::test_office_465_3_clipboard`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | Excelから文字・式・書式と結合を区別して貼り付け、演算・空白無視・転置・連続入力・候補と可視セル選択を使い、一括操作を取り消して再実行できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_tables-py--test_office_465_3_clipboard-581720aeaf.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-488
同じテーブルを参照する二つの集計を一つのキャッシュで更新し、元範囲・行列・小計・総計・集計方法・並びと展開状態を編集できる。

受入テスト：`tests/test_office_pivot.py::test_office_466_1_pivots`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 同じテーブルを参照する二つの集計を一つのキャッシュで更新し、元範囲・行列・小計・総計・集計方法・並びと展開状態を編集できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_pivot-py--test_office_466_1_pivots-eadc568438.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-489
年月と整数でグループ化し、比率・累計・式・表示形式・レポート抽出・スライサー・タイムラインと連動先を変更し、可視明細を確認できる。

受入テスト：`tests/test_office_pivot.py::test_office_466_2_pivot_filters`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 年月と整数でグループ化し、比率・累計・式・表示形式・レポート抽出・スライサー・タイムラインと連動先を変更し、可視明細を確認できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_pivot-py--test_office_466_2_pivot_filters-f1be8541b8.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-490
明細の追記と削除で共有キャッシュを再構成し、再集計できない保存値を区別して、配布には選んだ集計値だけを残す。

受入テスト：`tests/test_office_pivot.py::test_office_466_3_cache`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 明細の追記と削除で共有キャッシュを再構成し、再集計できない保存値を区別して、配布には選んだ集計値だけを残す |
- 受入テスト結果：合格（[実測1](items/tests-test_office_pivot-py--test_office_466_3_cache-0b5a6ffb98.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-491
縦横棒・積み上げ・折れ線・面・円・散布図・複合と第2軸・ドーナツ・バブル・ヒストグラム・ウォーターフォールを系列付きで作成し、スパークラインを編集できる。

受入テスト：`tests/test_office_charts.py::test_office_467_1_chart_kinds`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 縦横棒・積み上げ・折れ線・面・円・散布図・複合と第2軸・ドーナツ・バブル・ヒストグラム・ウォーターフォールを系列付きで作成し、スパークラインを編集できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_charts-py--test_office_467_1_chart_kinds-2d53d758a5.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-492
タイトル・系列・色・軸と単位・凡例・空欄・ラベル・近似曲線・誤差範囲を編集し、明細の追記と再集計で参照式とキャッシュを更新してピボットとの接続を維持できる。

受入テスト：`tests/test_office_charts.py::test_office_467_2_chart_series`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | タイトル・系列・色・軸と単位・凡例・空欄・ラベル・近似曲線・誤差範囲を編集し、明細の追記と再集計で参照式とキャッシュを更新してピボットとの接続を維持できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_charts-py--test_office_467_2_chart_series-bde9d6f452.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-493
画像・図形とテキストボックスの重なり・移動・固定先・文字・代替テキストを保存し、未対応の図は変換前に確認できる。

受入テスト：`tests/test_office_charts.py::test_office_467_3_drawing`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 画像・図形とテキストボックスの重なり・移動・固定先・文字・代替テキストを保存し、未対応の図は変換前に確認できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_charts-py--test_office_467_3_drawing-04da94d73a.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-494
シート別に用紙・向き・余白・倍率とページ数・複数範囲・繰り返し見出し・改ページ・中央配置・枠線とページ番号を設定できる。

受入テスト：`tests/test_office_print.py::test_office_468_1_page_setup`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | シート別に用紙・向き・余白・倍率とページ数・複数範囲・繰り返し見出し・改ページ・中央配置・枠線とページ番号を設定できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_print-py--test_office_468_1_page_setup-189b847ebd.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-495
メモ・スレッド・返信と解決状態を別に保ち、行と列の移動や内部リンクを追跡し、削除前に影響を知らせて外部リンクへの接続を拒否する。

受入テスト：`tests/test_office_print.py::test_office_468_2_notes`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | メモ・スレッド・返信と解決状態を別に保ち、行と列の移動や内部リンクを追跡し、削除前に影響を知らせて外部リンクへの接続を拒否する |
- 受入テスト結果：合格（[実測1](items/tests-test_office_print-py--test_office_468_2_notes-191d5aa350.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-496
A4縦2ページと横1ページのプレビューとPDFで、改ページ・繰り返し見出し・全明細を確認し、権限を再確認して公開部分だけを取得できる。

受入テスト：`tests/test_office_print.py::test_office_468_3_print_pdf`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | A4縦2ページと横1ページのプレビューとPDFで、改ページ・繰り返し見出し・全明細を確認し、権限を再確認して公開部分だけを取得できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_print-py--test_office_468_3_print_pdf-0dd6621a32.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-497
接続を開かずに外部ブック・クエリ・モデルの関係とメジャー・外部集計・アドインの出力先と更新状態を調べ、資格情報を非表示にする。

受入テスト：`tests/test_office_data.py::test_office_469_1_dependencies`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 接続を開かずに外部ブック・クエリ・モデルの関係とメジャー・外部集計・アドインの出力先と更新状態を調べ、資格情報を非表示にする |
- 受入テスト結果：合格（[実測1](items/tests-test_office_data-py--test_office_469_1_dependencies-6dcd5bd87f.md)）
- ガイド：執筆する人／編集・承認：「形式と差分を確認」を押し、除外内容を確認します。（454-office-import）
  - light：[実画面](screenshots/guide-images/454-office-import-light-original.png)・[操作箇所](screenshots/guide-images/454-office-import-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-import-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-import-dark-marked.png)
- 画面：[PUB-456：取り込む前に形式と保持できない部品を確認する。](screenshots/454-office-import.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-inspection]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-498
接続付きの原本を保存せずに指定範囲内の可視の数値・真偽値だけを表示し、ローカル表の手動差し替えで式の実行やキャッシュの持ち込みを防ぐ。

受入テスト：`tests/test_office_data.py::test_office_469_2_cached_values`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 接続付きの原本を保存せずに指定範囲内の可視の数値・真偽値だけを表示し、ローカル表の手動差し替えで式の実行やキャッシュの持ち込みを防ぐ |
- 受入テスト結果：合格（[実測1](items/tests-test_office_data-py--test_office_469_2_cached_values-2a1550c4fd.md)）
- ガイド：執筆する人／編集・承認：「形式と差分を確認」を押し、除外内容を確認します。（454-office-import）
  - light：[実画面](screenshots/guide-images/454-office-import-light-original.png)・[操作箇所](screenshots/guide-images/454-office-import-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-import-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-import-dark-marked.png)
- 画面：[PUB-456：取り込む前に形式と保持できない部品を確認する。](screenshots/454-office-import.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-inspection]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-499
結合・追加・列選択・型変換・抽出・集計をプレビューして再適用し、更新時刻と影響範囲を照合して外部手順と変更後の古い確認を拒否する。

受入テスト：`tests/test_office_data.py::test_office_469_3_pipeline`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 結合・追加・列選択・型変換・抽出・集計をプレビューして再適用し、更新時刻と影響範囲を照合して外部手順と変更後の古い確認を拒否する |
- 受入テスト結果：合格（[実測1](items/tests-test_office_data-py--test_office_469_3_pipeline-01969b4167.md)）
- ガイド：執筆する人／編集・承認：「形式と差分を確認」を押し、除外内容を確認します。（454-office-import）
  - light：[実画面](screenshots/guide-images/454-office-import-light-original.png)・[操作箇所](screenshots/guide-images/454-office-import-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-import-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-import-dark-marked.png)
- 画面：[PUB-456：取り込む前に形式と保持できない部品を確認する。](screenshots/454-office-import.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-inspection]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-500
数量4で2,000円を求め、標準と増加のシナリオを往復して1変数・2変数の感度表で入力を維持し、無解・計算回数超過なら保存しない。

受入テスト：`tests/test_office_analysis.py::test_office_470_1_analysis`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 数量4で2,000円を求め、標準と増加のシナリオを往復して1変数・2変数の感度表で入力を維持し、無解・計算回数超過なら保存しない |
- 受入テスト結果：合格（[実測1](items/tests-test_office_analysis-py--test_office_470_1_analysis-fcb2e4a57b.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-501
シートをまたいで数式表示、段階評価、参照元・先とウォッチを切り替え、循環・エラーを検出して解決するまで前の保存値を保つ。

受入テスト：`tests/test_office_analysis.py::test_office_470_2_formula_diagnostics`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | シートをまたいで数式表示、段階評価、参照元・先とウォッチを切り替え、循環・エラーを検出して解決するまで前の保存値を保つ |
- 受入テスト結果：合格（[実測1](items/tests-test_office_analysis-py--test_office_470_2_formula_diagnostics-f2cdd2e8b0.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-502
同じxltxから2文書に独立したブックを作り、名前・入力規則・保護・式・印刷設定と原本の不変性を照合する。

受入テスト：`tests/test_office_analysis.py::test_office_470_3_template`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 同じxltxから2文書に独立したブックを作り、名前・入力規則・保護・式・印刷設定と原本の不変性を照合する |
- 受入テスト結果：合格（[実測1](items/tests-test_office_analysis-py--test_office_470_3_template-4a4d92323b.md)）
- ガイド：執筆する人／編集・承認：「新規作成」を押し、セルを選んで入力します。（454-office-book）
  - light：[実画面](screenshots/guide-images/454-office-book-light-original.png)・[操作箇所](screenshots/guide-images/454-office-book-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-book-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-book-dark-marked.png)
- 画面：[PUB-473：セルに数式を入力して再計算する。](screenshots/454-office-book.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-calculation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-503
既存Markdownと添付を変更せずにWordを別の下書きで作成・取込し、節・表・画像・スタイル・番号・校閲と部品の関連先を確認できる。

受入テスト：`tests/test_office_document.py::test_office_471_1_document_structure`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 既存Markdownと添付を変更せずにWordを別の下書きで作成・取込し、節・表・画像・スタイル・番号・校閲と部品の関連先を確認できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_document-py--test_office_471_1_document_structure-7129779af2.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-504
見出し・太字・斜体・取消線を原文と整形表示で往復し、書き出し時の欠落を位置別に示して、表や画像の参照の移動・削除を拒否する。

受入テスト：`tests/test_office_document.py::test_office_471_2_markdown`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 見出し・太字・斜体・取消線を原文と整形表示で往復し、書き出し時の欠落を位置別に示して、表や画像の参照の移動・削除を拒否する |
- 受入テスト結果：合格（[実測1](items/tests-test_office_document-py--test_office_471_2_markdown-0f36b9877b.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-505
原本と無変更の保存は同一で、単語の編集では本文以外の全部品を保ち、未知の依存や保存失敗の後も直前の版に戻せる。

受入テスト：`tests/test_office_document.py::test_office_471_3_immutable_word_parts`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 原本と無変更の保存は同一で、単語の編集では本文以外の全部品を保ち、未知の依存や保存失敗の後も直前の版に戻せる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_document-py--test_office_471_3_immutable_word_parts-889c9b06f7.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-506
文字範囲に和欧フォント・サイズ・色・太字・斜体・下線・取り消し線・上下付き・マーカー・間隔・網掛け・罫線を設定し、混在を確認してコピー・解除できる。

受入テスト：`tests/test_office_typography.py::test_office_472_1_character_style`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 文字範囲に和欧フォント・サイズ・色・太字・斜体・下線・取り消し線・上下付き・マーカー・間隔・網掛け・罫線を設定し、混在を確認してコピー・解除できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_typography-py--test_office_472_1_character_style-f5ebd86c20.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-507
段落の配置・左右インデント・字下げとぶら下げ・前後間隔・固定と倍数の行間・タブとリーダーを指定し、本文を変えずに設定を再利用できる。

受入テスト：`tests/test_office_typography.py::test_office_472_2_paragraph_style`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 段落の配置・左右インデント・字下げとぶら下げ・前後間隔・固定と倍数の行間・タブとリーダーを指定し、本文を変えずに設定を再利用できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_typography-py--test_office_472_2_paragraph_style-1a1205142d.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-508
標準と見出し1〜9を使い、基準と次のスタイル・テーマ・文字と段落の書式を継承して、一括変更・解除・取り消し後も直接指定を保つ。

受入テスト：`tests/test_office_typography.py::test_office_472_3_inherit_and_override`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 標準と見出し1〜9を使い、基準と次のスタイル・テーマ・文字と段落の書式を継承して、一括変更・解除・取り消し後も直接指定を保つ |
- 受入テスト結果：合格（[実測1](items/tests-test_office_typography-py--test_office_472_3_inherit_and_override-efe69ff407.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-509
和欧と数字の間隔、禁則・ぶら下げ、英単語の途中の折返し、文字幅と字数・行数のグリッドを指定し、PDF代替書体と改行の差を確認できる。

受入テスト：`tests/test_office_japanese.py::test_office_473_1_japanese_layout`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 和欧と数字の間隔、禁則・ぶら下げ、英単語の途中の折返し、文字幅と字数・行数のグリッドを指定し、PDF代替書体と改行の差を確認できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_japanese-py--test_office_473_1_japanese_layout-0462500e3e.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-510
縦書きと横書き、縦中横・ルビ・圏点・組み文字をWordの部品に保ち、異体字・絵文字・結合文字を文字単位で処理する。

受入テスト：`tests/test_office_japanese.py::test_office_473_2_vertical_ruby`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 縦書きと横書き、縦中横・ルビ・圏点・組み文字をWordの部品に保ち、異体字・絵文字・結合文字を文字単位で処理する |
- 受入テスト結果：合格（[実測1](items/tests-test_office_japanese-py--test_office_473_2_vertical_ruby-cdeccfc5b9.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-511
再変換で結合文字を置き換え、親文字とルビをまとめて更新し、取り消しと再実行で対応を復元できる。

受入テスト：`tests/test_office_japanese.py::test_office_473_3_reconversion`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 再変換で結合文字を置き換え、親文字とルビをまとめて更新し、取り消しと再実行で対応を復元できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_japanese-py--test_office_473_3_reconversion-d90c543226.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-512
ページ表示と連続表示に使う節別の用紙・縦横・余白・綴じ代・見開き・段組みと6種類の区切りを指定できる。

受入テスト：`tests/test_office_sections.py::test_office_474_1_sections`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | ページ表示と連続表示に使う節別の用紙・縦横・余白・綴じ代・見開き・段組みと6種類の区切りを指定できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_sections-py--test_office_474_1_sections-4704965005.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-513
奇偶・先頭別のヘッダーとフッターを連動・解除し、番号形式と開始・総数、行番号、透かしと罫線を切り替えられる。

受入テスト：`tests/test_office_sections.py::test_office_474_2_headers`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 奇偶・先頭別のヘッダーとフッターを連動・解除し、番号形式と開始・総数、行番号、透かしと罫線を切り替えられる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_sections-py--test_office_474_2_headers-5e18238ea4.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-514
見出しと次段落、段落の分割禁止、孤立行を紙面に反映し、印刷プレビューと同一の範囲・位置・ページ数でPDFを取得できる。

受入テスト：`tests/test_office_sections.py::test_office_474_3_word_print`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 見出しと次段落、段落の分割禁止、孤立行を紙面に反映し、印刷プレビューと同一の範囲・位置・ページ数でPDFを取得できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_sections-py--test_office_474_3_word_print-0a8a491968.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-515
箇条書き、途中再開・継続と多段階番号を作成し、見出しと階層を変更しても第1章・第1条・(1)・アの対応を保つ。

受入テスト：`tests/test_office_outline.py::test_office_475_1_numbering`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 箇条書き、途中再開・継続と多段階番号を作成し、見出しと階層を変更しても第1章・第1条・(1)・アの対応を保つ |
- 受入テスト結果：合格（[実測1](items/tests-test_office_outline-py--test_office_475_1_numbering-b3078645d7.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-516
章を移動・複製し、見出し・ブックマーク・内部と外部のリンク、目次・図表番号と索引・相互参照の本文とページを更新できる。

受入テスト：`tests/test_office_outline.py::test_office_475_2_contents`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 章を移動・複製し、見出し・ブックマーク・内部と外部のリンク、目次・図表番号と索引・相互参照の本文とページを更新できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_outline-py--test_office_475_2_contents-6b320a347c.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-517
更新前に命令・ロック・参照切れと差分を確認し、同じ版だけに適用する。承認版を開いても日付・ページ・番号と対象段落が変わらない。

受入テスト：`tests/test_office_outline.py::test_office_475_3_field_preview`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 更新前に命令・ロック・参照切れと差分を確認し、同じ版だけに適用する。承認版を開いても日付・ページ・番号と対象段落が変わらない |
- 受入テスト結果：合格（[実測1](items/tests-test_office_outline-py--test_office_475_3_field_preview-19c4ac3289.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-518
Word表の行列を挿入・移動・削除し、結合と分割、表の連結、入れ子と文字列への変換で失う書式・位置を事前に確かめられる。

受入テスト：`tests/test_office_word_table.py::test_office_476_1_grid`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | Word表の行列を挿入・移動・削除し、結合と分割、表の連結、入れ子と文字列への変換で失う書式・位置を事前に確かめられる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_word_table-py--test_office_476_1_grid-29b85c2f26.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-519
表スタイルと回り込み、固定・自動・均等な列幅、行高、セルの配置と余白・文字方向・辺別の線種、色、網掛けを個別に変更できる。

受入テスト：`tests/test_office_word_table.py::test_office_476_2_borders`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 表スタイルと回り込み、固定・自動・均等な列幅、行高、セルの配置と余白・文字方向・辺別の線種、色、網掛けを個別に変更できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_word_table-py--test_office_476_2_borders-a9764286e7.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-520
見出し2行と縦横結合を3ページで繰り返し、行の分割可否、入れ子・段落、並べ替えと行追加後の計算フィールドを保持する。

受入テスト：`tests/test_office_word_table.py::test_office_476_3_repeated_headers`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 見出し2行と縦横結合を3ページで繰り返し、行の分割可否、入れ子・段落、並べ替えと行追加後の計算フィールドを保持する |
- 受入テスト結果：合格（[実測1](items/tests-test_office_word_table-py--test_office_476_3_repeated_headers-04f8b22462.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-521
行内・四角・外周・上下・背面・前面で画像の差し替えとトリミング、縦横比、回転、説明を編集し、改ページ後のアンカーと固定位置を確認できる。

受入テスト：`tests/test_office_media.py::test_office_477_1_pictures`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 行内・四角・外周・上下・背面・前面で画像の差し替えとトリミング、縦横比、回転、説明を編集し、改ページ後のアンカーと固定位置を確認できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_media-py--test_office_477_1_pictures-9c4b6b9a9c.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-522
図形・矢印を整列してグループ化し、接続先と図形内の文字書式、重なり順を変更し、SmartArt・WordArt・静的SVGの保持範囲を確認できる。

受入テスト：`tests/test_office_media.py::test_office_477_2_shapes`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 図形・矢印を整列してグループ化し、接続先と図形内の文字書式、重なり順を変更し、SmartArt・WordArt・静的SVGの保持範囲を確認できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_media-py--test_office_477_2_shapes-190ff7f0d5.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-523
Wordのグラフと埋め込み元を同じ版で更新し、内部ブックの権限を確認して静止画と編集用を選び、外部自動更新と配布先への流出を防ぐ。

受入テスト：`tests/test_office_media.py::test_office_477_3_chart_book`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | Wordのグラフと埋め込み元を同じ版で更新し、内部ブックの権限を確認して静止画と編集用を選び、外部自動更新と配布先への流出を防ぐ |
- 受入テスト結果：合格（[実測1](items/tests-test_office_media-py--test_office_477_3_chart_book-9bad7226b6.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-524
範囲への指摘と返信を保ち、解決後も再開でき、対象を失ったコメントは別の段落に付け替えない。

受入テスト：`tests/test_office_review.py::test_office_478_1_comment_threads`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | コメントに返信し、変更を確認して採用する |
- 受入テスト結果：合格（[実測1](items/tests-test_office_review-py--test_office_478_1_comment_threads-cbb1b73014.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-525
挿入・削除・移動・書式・表の履歴を変更前・変更後・見え消しで確認し、作成者・種類と範囲で絞って一部を保留できる。

受入テスト：`tests/test_office_review.py::test_office_478_2_scope`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 挿入・削除・移動・書式・表の履歴を変更前・変更後・見え消しで確認し、作成者・種類と範囲で絞って一部を保留できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_review-py--test_office_478_2_scope-da196a57ee.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-526
複数人から受け取った版の差分を照合し、重なる提案と認証者を区別して統合し、未処理の指摘と変更を申請前に確認できる。

受入テスト：`tests/test_office_review.py::test_office_478_3_compare`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 複数人から受け取った版の差分を照合し、重なる提案と認証者を区別して統合し、未処理の指摘と変更を申請前に確認できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_review-py--test_office_478_3_compare-9625ba5e99.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-527
節ごとの脚注と文末脚注を移動・変換して番号と相互参照を更新し、連番、区切り線、注の本文と削除対象を確認できる。

受入テスト：`tests/test_office_sources.py::test_office_479_1_footnotes`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 節ごとの脚注と文末脚注を移動・変換して番号と相互参照を更新し、連番、区切り線、注の本文と削除対象を確認できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_sources-py--test_office_479_1_footnotes-9011c60c37.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-528
文書内の引用タグごとに著者・題名・出版年・引用ページを管理し、出典の更新・重複と解除を各引用と文献一覧に反映できる。

受入テスト：`tests/test_office_sources.py::test_office_479_2_bibliography`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 文書内の引用タグごとに著者・題名・出版年・引用ページを管理し、出典の更新・重複と解除を各引用と文献一覧に反映できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_sources-py--test_office_479_2_bibliography-3cfec10a02.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-529
分数・上下付き・根号・総和・積分・行列・ギリシャ文字の数式を部品のまま編集し、画像化で失う再編集性と変換後の画像を事前に確認できる。

受入テスト：`tests/test_office_sources.py::test_office_479_3_equations`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 分数・上下付き・根号・総和・積分・行列・ギリシャ文字の数式を部品のまま編集し、画像化で失う再編集性と変換後の画像を事前に確認できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_sources-py--test_office_479_3_equations-9749504620.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-530
本文・段落範囲で全半角、かな、英字大小、ワイルドカード、書式、タブや行と段落の区切りを指定し、一致件数を確認して一括置換と取り消しができる。

受入テスト：`tests/test_office_editing.py::test_office_480_1_replace`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 本文・段落範囲で全半角、かな、英字大小、ワイルドカード、書式、タブや行と段落の区切りを指定し、一致件数を確認して一括置換と取り消しができる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_editing-py--test_office_480_1_replace-8493eaf7dd.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-531
文字数・語数・ページ数と編集記号を確認し、本文を外部に送らず誤字・重複・表記ゆれ・用語辞書の候補を無視、個別修正、再確認できる。

受入テスト：`tests/test_office_editing.py::test_office_480_2_proofread`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 文字数・語数・ページ数と編集記号を確認し、本文を外部に送らず誤字・重複・表記ゆれ・用語辞書の候補を無視、個別修正、再確認できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_editing-py--test_office_480_2_proofread-bbdd4f525f.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-532
Wordの貼り付けを元書式・貼付先書式・文字のみから選び、キーとタッチで操作し、拡大・読み上げと見出し階層、代替テキスト、表見出しの点検ができる。

受入テスト：`tests/test_office_editing.py::test_office_480_3_paste_accessibility`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | Wordの貼り付けを元書式・貼付先書式・文字のみから選び、キーとタッチで操作し、拡大・読み上げと見出し階層、代替テキスト、表見出しの点検ができる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_editing-py--test_office_480_3_paste_accessibility-e6baf26800.md)）
- ガイド：執筆する人／編集・承認：返信と変更前後を確認し、採用する番号を選びます。（454-office-review）
  - light：[実画面](screenshots/guide-images/454-office-review-light-original.png)・[操作箇所](screenshots/guide-images/454-office-review-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-review-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-review-dark-marked.png)
- 画面：[PUB-524：コメントに返信し、変更を確認して採用する。](screenshots/454-office-review.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-accepted]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-533
文継の申請書やDOTXの表紙、定型文、ヘッダー、スタイル、文書情報と版番号を引き継ぎ、記入値・画像・作成者・履歴を残さず新規文書を別々に作れる。

受入テスト：`tests/test_office_form.py::test_office_481_1_template`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 文継の申請書やDOTXの表紙、定型文、ヘッダー、スタイル、文書情報と版番号を引き継ぎ、記入値・画像・作成者・履歴を残さず新規文書を別々に作れる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_form-py--test_office_481_1_template-1d78260c2b.md)）
- ガイド：執筆する人／編集・承認：「形式と差分を確認」を押し、除外内容を確認します。（454-office-import）
  - light：[実画面](screenshots/guide-images/454-office-import-light-original.png)・[操作箇所](screenshots/guide-images/454-office-import-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-import-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-import-dark-marked.png)
- 画面：[PUB-456：取り込む前に形式と保持できない部品を確認する。](screenshots/454-office-import.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-inspection]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-534
テキスト、リッチテキスト、チェック、日付、選択、画像、繰り返しの入力欄を作成して、識別子、初期表示、候補、ロック、必須とエラーを確認できる。

受入テスト：`tests/test_office_form.py::test_office_481_2_controls`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | テキスト、リッチテキスト、チェック、日付、選択、画像、繰り返しの入力欄を作成して、識別子、初期表示、候補、ロック、必須とエラーを確認できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_form-py--test_office_481_2_controls-67282f0752.md)）
- ガイド：執筆する人／編集・承認：「形式と差分を確認」を押し、除外内容を確認します。（454-office-import）
  - light：[実画面](screenshots/guide-images/454-office-import-light-original.png)・[操作箇所](screenshots/guide-images/454-office-import-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-import-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-import-dark-marked.png)
- 画面：[PUB-456：取り込む前に形式と保持できない部品を確認する。](screenshots/454-office-import.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-inspection]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-535
記入・校閲・読み取りの制限と例外範囲を維持し、不明な制限の解除を拒み、記入後の差し戻しと再提出でも原本と旧公開版を再現できる。

受入テスト：`tests/test_office_form.py::test_office_481_3_restrictions`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 記入・校閲・読み取りの制限と例外範囲を維持し、不明な制限の解除を拒み、記入後の差し戻しと再提出でも原本と旧公開版を再現できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_form-py--test_office_481_3_restrictions-c238225b8a.md)）
- ガイド：執筆する人／編集・承認：「形式と差分を確認」を押し、除外内容を確認します。（454-office-import）
  - light：[実画面](screenshots/guide-images/454-office-import-light-original.png)・[操作箇所](screenshots/guide-images/454-office-import-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-import-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-import-dark-marked.png)
- 画面：[PUB-456：取り込む前に形式と保持できない部品を確認する。](screenshots/454-office-import.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-inspection]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-536
文継の表とExcelの公開版、手元のExcel・CSVから見える列を対応付け、抽出・整列・重複・空欄と郵便番号の先頭ゼロ、日付・金額の表示を確認できる。

受入テスト：`tests/test_office_merge.py::test_office_482_1_recipients`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 文継の表とExcelの公開版、手元のExcel・CSVから見える列を対応付け、抽出・整列・重複・空欄と郵便番号の先頭ゼロ、日付・金額の表示を確認できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_merge-py--test_office_482_1_recipients-b8a20bfbff.md)）
- ガイド：執筆する人／編集・承認：「配布内容を確認」を押し、公開範囲を確認します。（454-office-preview）
  - light：[実画面](screenshots/guide-images/454-office-preview-light-original.png)・[操作箇所](screenshots/guide-images/454-office-preview-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-preview-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-preview-dark-marked.png)
- 画面：[PUB-462：選択範囲の抜粋から申請版と配布物を作る。](screenshots/454-office-preview.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-published]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-537
案内状・封筒・ラベルの配置、宛名・敬称・条件分岐を指定して、ひな形にはWordフィールドを残し、完成版から接続先・別の宛先・不要な列を除外できる。

受入テスト：`tests/test_office_merge.py::test_office_482_2_fields`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 案内状・封筒・ラベルの配置、宛名・敬称・条件分岐を指定して、ひな形にはWordフィールドを残し、完成版から接続先・別の宛先・不要な列を除外できる |
- 受入テスト結果：合格（[実測1](items/tests-test_office_merge-py--test_office_482_2_fields-521bac1d5c.md)）
- ガイド：執筆する人／編集・承認：「配布内容を確認」を押し、公開範囲を確認します。（454-office-preview）
  - light：[実画面](screenshots/guide-images/454-office-preview-light-original.png)・[操作箇所](screenshots/guide-images/454-office-preview-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-preview-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-preview-dark-marked.png)
- 画面：[PUB-462：選択範囲の抜粋から申請版と配布物を作る。](screenshots/454-office-preview.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-published]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### PUB-538
選択した3件の対象とページを確認し、DOCX・PDFを一括または個別に取得でき、再実行は重複せず、権限取消・途中失敗時は未完成の成果物を取得できない。

受入テスト：`tests/test_office_merge.py::test_office_482_3_delivery`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 選択した3件の対象とページを確認し、DOCX・PDFを一括または個別に取得でき、再実行は重複せず、権限取消・途中失敗時は未完成の成果物を取得できない |
- 受入テスト結果：合格（[実測1](items/tests-test_office_merge-py--test_office_482_3_delivery-8832e04696.md)）
- ガイド：執筆する人／編集・承認：「配布内容を確認」を押し、公開範囲を確認します。（454-office-preview）
  - light：[実画面](screenshots/guide-images/454-office-preview-light-original.png)・[操作箇所](screenshots/guide-images/454-office-preview-light-marked.png)
  - dark：[実画面](screenshots/guide-images/454-office-preview-dark-original.png)・[操作箇所](screenshots/guide-images/454-office-preview-dark-marked.png)
- 画面：[PUB-462：選択範囲の抜粋から申請版と配布物を作る。](screenshots/454-office-preview.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/office454.cjs`、`[office-published]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### QA-029
設定・組織・文書・承認の競合理由を操作ごとに応答と照合し、対象や監査を変えない。

受入テスト：`tests/test_http_contracts.py::test_concurrent_update_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 承認する人 | 編集・承認 | 同じ版に二つのタブから判断して結果を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_http_contracts-py--test_concurrent_update_contract-5601aedcfb.md)）
- ガイド：承認する人／編集・承認：同じ申請を開いた別タブで判断が先に確定した場合、古い操作は受け付けられません。表示された最新の承認状況を読み直して、同じ操作を繰り返さないようにします。（94-leader-conflict）
  - light：[実画面](screenshots/guide-images/94-leader-conflict-light-original.png)・[操作箇所](screenshots/guide-images/94-leader-conflict-light-marked.png)
  - dark：[実画面](screenshots/guide-images/94-leader-conflict-dark-original.png)・[操作箇所](screenshots/guide-images/94-leader-conflict-dark-marked.png)
- 画面：[QA-029：管理者ではないプロジェクトリーダーが、別タブですでに承認した版を承認しようとすると、最新の状態に更新される。](screenshots/94-leader-conflict.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_edges94.cjs`、`assert.equal(conflict.status(),409)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_edges94.cjs`、`assert.deepEqual([request.revision,request.expected,request.accept],[draft.draft,draft.sequence,true])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_edges94.cjs`、`assert.equal(fingerprint(),before,"競合した承認で保存行・監査が変化した")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### QA-047
OpenAPIの必須・長さ・添付形式と実際の受付を照合し、不正入力で版や監査を増やさない。

受入テスト：`tests/test_http_contracts.py::test_openapi_boundaries`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 上限の入力と添付を使って公開する |
| 閲覧する人 | 文書 | 添付を取得する |
- 受入テスト結果：合格（[実測1](items/tests-test_http_contracts-py--test_openapi_boundaries-ddd9d602a1.md)）
- ガイド：執筆する人／編集・承認：文書名は200文字以内で入力し、本文と添付を選びます。公開の確認を経て、公開完了の表示を確認します。公開版を開き直して添付を取得できます。（94-owner-published）
  - light：[実画面](screenshots/guide-images/94-owner-published-light-original.png)・[操作箇所](screenshots/guide-images/94-owner-published-light-marked.png)
  - dark：[実画面](screenshots/guide-images/94-owner-published-dark-original.png)・[操作箇所](screenshots/guide-images/94-owner-published-dark-marked.png)
- 画面：[QA-047：作成者本人が同じ公開版のa.txtを取得し、ダウンロード開始の案内を確認する。](screenshots/94-owner-downloaded.png)
- 画面：[QA-047：作成者本人が200文字の題名と3バイトの添付を含む文書を公開する。](screenshots/94-owner-published.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_edges94.cjs`、`assert.equal(result.status(),201)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_edges94.cjs`、`assert.deepEqual(input.sections,[{heading:"題",text:"本文"}])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_edges94.cjs`、`assert.deepEqual(await downloaded.body(),bytes)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_edges94.cjs`、`assert.deepEqual(await fs.readFile(await file.path()),bytes)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### QA-072
移管先と回答本文を必要な操作だけで受け付け、組合せの契約と実際の応答を一致させる。

受入テスト：`tests/test_http_contracts.py::test_openapi_conditional_inputs`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 組織 | 移管先の必須入力を確認する |
| 管理者 | 操作履歴 | 問い合わせの回答本文を修正する |
- 受入テスト結果：合格（[実測1](items/tests-test_http_contracts-py--test_openapi_conditional_inputs-45bedf95aa.md)）
- ガイド：管理者／組織：組織の変更で移管先の入力が不足していたら修正してから「影響範囲を確認」を押します。確定後に組織の設定を開き直し、上位組織が変更されていることを確認します。（94-transfer-saved）
  - light：[実画面](screenshots/guide-images/94-transfer-saved-light-original.png)・[操作箇所](screenshots/guide-images/94-transfer-saved-light-marked.png)
  - dark：[実画面](screenshots/guide-images/94-transfer-saved-dark-original.png)・[操作箇所](screenshots/guide-images/94-transfer-saved-dark-marked.png)
- 画面：[QA-072：管理者がプロジェクトの移管を確定し、設定を開くと移管先の部署が選択されている。](screenshots/94-transfer-saved.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`[org-transfer-required]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.deepEqual(observedChanges,[])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.equal(await destinationField.isDisabled(),true)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_evidence94.cjs`、`assert.deepEqual([audit.command,audit.actor,audit.id,audit.impact.receipt],[command,"browser-user",receipt,receipt])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_evidence94.cjs`、`assert.equal(await parent.inputValue(),department.id)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### QA-133
編集の見出し・リスト・表の追加行と未対応原文を損なわず、PCと狭幅のIME取消・再保存をブラウザーで実行する。

受入テスト：`tests/architecture/test_portal.py::test_editor_structure_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 日本語変換の取り消しと履歴を確認する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_editor_structure_contract-95bd45d340.md)）
- ガイド：執筆する人／編集・承認：整形編集で文字を選び、日本語入力の変換を取り消します。変換前の文字と選択範囲が戻ります。変換を確定した後は「元に戻す」「やり直す」で編集履歴を操作できます。（100-rich-ime-cancel）
  - light：[実画面](screenshots/guide-images/100-rich-ime-cancel-light-original.png)・[操作箇所](screenshots/guide-images/100-rich-ime-cancel-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-rich-ime-cancel-dark-original.png)・[操作箇所](screenshots/guide-images/100-rich-ime-cancel-dark-marked.png)
- ガイド：執筆する人／編集・承認：整形編集で本文の行を選びます。「小見出し」「箇条書き」「番号付きリスト」などで行の書式を変更します。通常の本文へ戻すときは「標準」を押します。（100-rich-structure-tools）
  - light：[実画面](screenshots/guide-images/100-rich-structure-tools-light-original.png)・[操作箇所](screenshots/guide-images/100-rich-structure-tools-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-rich-structure-tools-dark-original.png)・[操作箇所](screenshots/guide-images/100-rich-structure-tools-dark-marked.png)
- ガイド：執筆する人／編集・承認：本文の行を選び、「表を挿入」を押します。表のセルを選び、「表の行を追加」で増やしたセルに値を入力します。セルの日本語変換を取り消しても元の値が残ります。（100-rich-table-row）
  - light：[実画面](screenshots/guide-images/100-rich-table-row-light-original.png)・[操作箇所](screenshots/guide-images/100-rich-table-row-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-rich-table-row-dark-original.png)・[操作箇所](screenshots/guide-images/100-rich-table-row-dark-marked.png)
- ガイド：執筆する人／編集・承認：整形編集が対応しないコードブロックなどは原文のまま残します。「Markdown原文」で確認し、「下書きを保存」を押します。再度開いて「自分の作業を読み込む」と、原文と編集内容が戻ります。 外部リンクの原文は[表示名](https://example.test/案内)の形式で記述します。リンクは公開版で参照先を確認し、明示的に開きます。危険な形式や認証情報を含むURLは文字のまま表示されます。（100-rich-raw-preserved）
  - light：[実画面](screenshots/guide-images/100-rich-raw-preserved-light-original.png)・[操作箇所](screenshots/guide-images/100-rich-raw-preserved-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-rich-raw-preserved-dark-original.png)・[操作箇所](screenshots/guide-images/100-rich-raw-preserved-dark-marked.png)
- 画面：[QA-133 UI-053：整形編集で文字を選び、日本語入力の変換を取り消します。変換前の文字と選択範囲が戻ります。変換を確定した後は「元に戻す」「やり直す」で編集履歴を操作できます。](screenshots/100-rich-ime-cancel.png)
- 画面：[QA-133 UI-053：整形編集で本文の行を選びます。「小見出し」「箇条書き」「番号付きリスト」などで行の書式を変更します。通常の本文へ戻すときは「標準」を押します。](screenshots/100-rich-structure-tools.png)
- 画面：[QA-133 UI-053 UI-035：本文の行を選び、「表を挿入」を押します。表のセルを選び、「表の行を追加」で増やしたセルに値を入力します。セルの日本語変換を取り消しても元の値が残ります。](screenshots/100-rich-table-row.png)
- 画面：[QA-133 UI-053：整形編集が対応しないコードブロックなどは原文のまま残します。「Markdown原文」で確認し、「下書きを保存」を押します。再度開いて「自分の作業を読み込む」と、原文と編集内容が戻ります。](screenshots/100-rich-raw-preserved.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_structure145.cjs`、`[rich-ime-cancel-preserves]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_structure145.cjs`、`[rich-structure-controls]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_structure145.cjs`、`[rich-table-row]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_structure145.cjs`、`[rich-fence-save]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### QA-134
作成確定後の取得失敗で新たな作成要求を出さず、同条件だけで作成済み文書を開く。

受入テスト：`tests/architecture/test_portal.py::test_document_create_recovery_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 文書作成結果が不明なとき重複を確認する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_document_create_recovery_contract-812d172c11.md)）
- ガイド：執筆する人／編集・承認：文書作成の結果を確認できないと表示されたら、作業版一覧に同じ文書がないか確認します。判断できない間は再作成しません。「執筆を始める」で再実行する場合は、確認画面で中止することもできます。（100-create-uncertain）
  - light：[実画面](screenshots/guide-images/100-create-uncertain-light-original.png)・[操作箇所](screenshots/guide-images/100-create-uncertain-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-create-uncertain-dark-original.png)・[操作箇所](screenshots/guide-images/100-create-uncertain-dark-marked.png)
- ガイド：執筆する人／編集・承認：文書は作成済みとの案内が出たら、作成時の条件をそのままにして「執筆を始める」を押します。同じ文書を開き直し、新しい文書は作成しません。条件の変更は文書を開いてから行います。（100-create-known-retry）
  - light：[実画面](screenshots/guide-images/100-create-known-retry-light-original.png)・[操作箇所](screenshots/guide-images/100-create-known-retry-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-create-known-retry-dark-original.png)・[操作箇所](screenshots/guide-images/100-create-known-retry-dark-marked.png)
- ガイド：執筆する人／編集・承認：作成済みの文書を開けないと表示された場合は、所属と閲覧範囲を確認します。文書が作成済みの場合があるため、別の文書として再作成しません。必要なら所属先の管理者に確認してください。（100-create-recovery-denied）
  - light：[実画面](screenshots/guide-images/100-create-recovery-denied-light-original.png)・[操作箇所](screenshots/guide-images/100-create-recovery-denied-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-create-recovery-denied-dark-original.png)・[操作箇所](screenshots/guide-images/100-create-recovery-denied-dark-marked.png)
- 画面：[QA-134：文書作成の結果を確認できないと表示されたら、作業版一覧に同じ文書がないか確認します。判断できない間は再作成しません。「執筆を始める」で再実行する場合は、確認画面で中止することもできます。](screenshots/100-create-uncertain.png)
- 画面：[QA-134：文書は作成済みとの案内が出たら、作成時の条件をそのままにして「執筆を始める」を押します。同じ文書を開き直し、新しい文書は作成しません。条件の変更は文書を開いてから行います。](screenshots/100-create-known-retry.png)
- 画面：[QA-134：作成済みの文書を開けないと表示された場合は、所属と閲覧範囲を確認します。文書が作成済みの場合があるため、別の文書として再作成しません。必要なら所属先の管理者に確認してください。](screenshots/100-create-recovery-denied.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/document_guard115.cjs`、`[create-uncertain-retry-cancel-no-post]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/document_guard115.cjs`、`[create-known-commit-retry-no-post]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/document_guard115.cjs`、`[create-access-lost-no-repeat]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### QA-141
編集・承認と閲覧状況は現在の権限で絞って件数・順序を維持し、ページの応答だけを返す。

受入テスト：`tests/test_storage.py::test_workspace_metrics_pages`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 作業版の件数とページを確認する |
| 承認する人 | 編集・承認 | 担当する公開承認を一覧の先頭から確認する |
| 監査担当 | 閲覧状況 | 閲覧状況の集計対象をページで確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_storage-py--test_workspace_metrics_pages-077109f4b2.md)）
- ガイド：執筆する人／編集・承認：編集・承認では、担当する公開承認が先に表示されます。10件ずつ表示するので、件数と現在のページを確認します。目的の文書がなければ「次へ」を押します。（100-workspace-page-bounded）
  - light：[実画面](screenshots/guide-images/100-workspace-page-bounded-light-original.png)・[操作箇所](screenshots/guide-images/100-workspace-page-bounded-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-workspace-page-bounded-dark-original.png)・[操作箇所](screenshots/guide-images/100-workspace-page-bounded-dark-marked.png)
- ガイド：執筆する人／編集・承認：一覧から文書の作業版を開きます。「作業版一覧へ戻る」を押すと、開いたときと同じページへ戻ります。権限や件数が変わった場合は、現在利用できるページに移ります。（100-workspace-page-return）
  - light：[実画面](screenshots/guide-images/100-workspace-page-return-light-original.png)・[操作箇所](screenshots/guide-images/100-workspace-page-return-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-workspace-page-return-dark-original.png)・[操作箇所](screenshots/guide-images/100-workspace-page-return-dark-marked.png)
- ガイド：承認する人／編集・承認：編集・承認の先頭に、自分が判断できる公開承認が表示されます。見出しの件数は担当する承認の合計です。文書を選び、判断時点の承認状況を確認します。（100-workspace-pending-first）
  - light：[実画面](screenshots/guide-images/100-workspace-pending-first-light-original.png)・[操作箇所](screenshots/guide-images/100-workspace-pending-first-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-workspace-pending-first-dark-original.png)・[操作箇所](screenshots/guide-images/100-workspace-pending-first-dark-marked.png)
- ガイド：監査担当／閲覧状況：閲覧状況には、現在の権限で集計できる公開文書が表示されます。件数とページを確認し、「次へ」で別の文書を探します。文書を選んで集計や閲覧明細を確認します。（100-metrics-page-bounded）
  - light：[実画面](screenshots/guide-images/100-metrics-page-bounded-light-original.png)・[操作箇所](screenshots/guide-images/100-metrics-page-bounded-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-metrics-page-bounded-dark-original.png)・[操作箇所](screenshots/guide-images/100-metrics-page-bounded-dark-marked.png)
- 画面：[QA-141：編集・承認では、担当する公開承認が先に表示されます。10件ずつ表示するので、件数と現在のページを確認します。目的の文書がなければ「次へ」を押します。](screenshots/100-workspace-page-bounded.png)
- 画面：[QA-141：一覧から文書の作業版を開きます。「作業版一覧へ戻る」を押すと、開いたときと同じページへ戻ります。権限や件数が変わった場合は、現在利用できるページに移ります。](screenshots/100-workspace-page-return.png)
- 画面：[QA-141：編集・承認の先頭に、自分が判断できる公開承認が表示されます。見出しの件数は担当する承認の合計です。文書を選び、判断時点の承認状況を確認します。](screenshots/100-workspace-pending-first.png)
- 画面：[QA-141：閲覧状況には、現在の権限で集計できる公開文書が表示されます。件数とページを確認し、「次へ」で別の文書を探します。文書を選んで集計や閲覧明細を確認します。](screenshots/100-metrics-page-bounded.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/catalog_views141.cjs`、`[workspace-paged-count]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/catalog_views141.cjs`、`[workspace-paged-return]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/catalog_views141.cjs`、`[workspace-paged-pending-first]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/catalog_views141.cjs`、`[metrics-paged-count]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-001
文書・組織・規程の必須入力を共通部品に表示し、文書名が空白だけなら修正案内を残し、修正後の確定は一度だけ保存する。

受入テスト：`tests/architecture/test_portal.py::test_required_fields_match_models`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 文書名・本文の必須入力を修正する |
| 管理者 | 組織 | 組織の必須入力を修正する |
| 承認する人 | レビュー | 規程の入力を修正する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_required_fields_match_models-ea8ed53e0e.md)）
- ガイド：執筆する人／編集・承認：文書を開き、文書名と節ごとの本文を入力します。（title）
  - light：[実画面](screenshots/guide-images/title-light-original.png)・[操作箇所](screenshots/guide-images/title-light-marked.png)
  - dark：[実画面](screenshots/guide-images/title-dark-original.png)・[操作箇所](screenshots/guide-images/title-dark-marked.png)
- 画面：[UI-001 / OPS-045：運営担当の問い合わせ回答（1280px・ダーク）。回答が空または空白のみなら送信せず、項目の直下に案内し、同じ欄に焦点を戻す。](screenshots/115-inquiry-empty-1280-dark.png)
- 画面：[UI-001 / OPS-045：運営担当の問い合わせ回答（1280px・ライト）。回答が空または空白のみなら送信せず、項目の直下に案内し、同じ欄に焦点を戻す。](screenshots/115-inquiry-empty-1280-light.png)
- 画面：[UI-001 / OPS-045：運営担当の問い合わせ回答（390px・ダーク）。回答が空または空白のみなら送信せず、項目の直下に案内し、同じ欄に焦点を戻す。](screenshots/115-inquiry-empty-390-dark.png)
- 画面：[UI-001 / OPS-045：運営担当の問い合わせ回答（390px・ライト）。回答が空または空白のみなら送信せず、項目の直下に案内し、同じ欄に焦点を戻す。](screenshots/115-inquiry-empty-390-light.png)
- 画面：[文書名と本文の必須欄を確認できる。](screenshots/title.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.equal(titleRequired,true,"[title-required-dom]")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.deepEqual(invalidWrites,[])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`[schema-pattern-normal-title]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`[publish-once]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/group115.cjs`、`[group-name-required]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/group115.cjs`、`[group-name-empty-invalid]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/group115.cjs`、`[group-name-empty-no-write]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/group115.cjs`、`[group-name-corrected-once]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`[rule-required]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`[rule-no-mutation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`[fact-required-before-request]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`[fact-corrected-write-once]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-002
各役割の操作案内には、ブラウザーで確認する画面と手順ごとの画像がある。

受入テスト：`tests/architecture/test_portal.py::test_guide_steps_have_browser_evidence`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 操作ガイド | 操作案内を開く |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_guide_steps_have_browser_evidence-0950609b37.md)）
- ガイド：閲覧する人／操作ガイド：操作ガイドを開いて、自分の役割の一覧を選びます。案内の図と実際の操作箇所、対象画面への入口を確認できます。（100-guide-index）
  - light：[実画面](screenshots/guide-images/100-guide-index-light-original.png)・[操作箇所](screenshots/guide-images/100-guide-index-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-guide-index-dark-original.png)・[操作箇所](screenshots/guide-images/100-guide-index-dark-marked.png)
- 画面：[UI-002：操作ガイドを開いて、自分の役割の一覧を選びます。案内の図と実際の操作箇所、対象画面への入口を確認できます。](screenshots/100-guide-index.png)
- 追試観測点：工程 `guides`、`tests/e2e/guide_check.cjs`、`[guide-role-routes-all]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `guides`、`tests/e2e/guide_check.cjs`、`[guide-role-images-all]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `guides`、`tests/e2e/guide_check.cjs`、`assert.equal(await step.locator("p").innerText(),guideInstructions[id],id)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-003
プロフィールは氏名欄から入力でき、未編集ならすぐに、編集後は破棄確認を経て保存せずに中止し、起点に戻る。狭幅の目的別ナビは Escape で画面を変えずに閉じてメニューボタンに戻る。許可された画面だけを表示し、一覧の先頭・近傍・節目・最後に移動できる。一覧に戻ると検索条件・ページ・位置・焦点を復元し、共有URLを維持する。検索解除で表示範囲を変えない。最後のページが消えたら条件を保って戻る。閲覧失効後に棚を再取得すると古い題名や件数を残さない。

受入テスト：`tests/architecture/test_portal.py::test_purpose_menu_matches_permissions_and_addresses`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 目的別ナビと一覧の復帰を確認する |
| 閲覧する人 | 組織 | プロフィールを編集して中止する |
| 執筆する人 | 編集・承認 | 目的別ナビを開閉する |
| 承認する人 | 閲覧申請 | 現在の申請を確認する |
| 管理者 | メタデータ・承認設定 | 設定画面の現在位置を確認する |
| 監査担当 | 閲覧状況 | 閲覧状況の現在位置を確認する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_purpose_menu_matches_permissions_and_addresses-913357f4eb.md)）
- ガイド：閲覧する人／文書：狭い画面ではナビゲーションを開き、目的別のメニューから対象を選びます。画面が切り替わったら現在位置を示す選択状態を確認します。（100-nav-current）
  - light：[実画面](screenshots/guide-images/100-nav-current-light-original.png)・[操作箇所](screenshots/guide-images/100-nav-current-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-nav-current-dark-original.png)・[操作箇所](screenshots/guide-images/100-nav-current-dark-marked.png)
- 画面：[UI-003：狭幅のナビゲーションで現在位置を確認する。](screenshots/100-nav-current.png)
- 画面：[UI-003：管理者・監査担当を兼務する利用者の文書一覧（320px・ダーク）。長い表示名と所属を用い、「利用者・所属」を閉じた後、Tab でログアウトに移っても枠が隠れない。](screenshots/116-account-320-closed-dark.png)
- 画面：[UI-003：管理者・監査担当を兼務する利用者の文書一覧（320px・ライト）。長い表示名と所属を用い、「利用者・所属」を閉じた後、Tab でログアウトに移っても枠が隠れない。](screenshots/116-account-320-closed-light.png)
- 画面：[UI-003：管理者・監査担当を兼務する利用者の文書一覧（320px・ダーク）。長い表示名と所属を用い、「利用者・所属」を開いた後、Tab でログアウトに移っても枠が隠れない。](screenshots/116-account-320-open-dark.png)
- 画面：[UI-003：管理者・監査担当を兼務する利用者の文書一覧（320px・ライト）。長い表示名と所属を用い、「利用者・所属」を開いた後、Tab でログアウトに移っても枠が隠れない。](screenshots/116-account-320-open-light.png)
- 画面：[UI-003：管理者・監査担当を兼務する利用者の文書一覧（390px・ダーク）。長い表示名と所属を用い、「利用者・所属」を閉じた後、Tab でログアウトに移っても枠が隠れない。](screenshots/116-account-390-closed-dark.png)
- 画面：[UI-003：管理者・監査担当を兼務する利用者の文書一覧（390px・ライト）。長い表示名と所属を用い、「利用者・所属」を閉じた後、Tab でログアウトに移っても枠が隠れない。](screenshots/116-account-390-closed-light.png)
- 画面：[UI-003：管理者・監査担当を兼務する利用者の文書一覧（390px・ダーク）。長い表示名と所属を用い、「利用者・所属」を開いた後、Tab でログアウトに移っても枠が隠れない。](screenshots/116-account-390-open-dark.png)
- 画面：[UI-003：管理者・監査担当を兼務する利用者の文書一覧（390px・ライト）。長い表示名と所属を用い、「利用者・所属」を開いた後、Tab でログアウトに移っても枠が隠れない。](screenshots/116-account-390-open-light.png)
- 画面：[UI-003：管理者・監査担当を兼務する利用者の文書一覧（781px・ダーク）。長い表示名と所属を用い、「利用者・所属」を閉じた後、Tab でログアウトに移っても枠が隠れない。](screenshots/116-account-781-closed-dark.png)
- 画面：[UI-003：管理者・監査担当を兼務する利用者の文書一覧（781px・ライト）。長い表示名と所属を用い、「利用者・所属」を閉じた後、Tab でログアウトに移っても枠が隠れない。](screenshots/116-account-781-closed-light.png)
- 画面：[UI-003：管理者・監査担当を兼務する利用者の文書一覧（781px・ダーク）。長い表示名と所属を用い、「利用者・所属」を開いた後、Tab でログアウトに移っても枠が隠れない。](screenshots/116-account-781-open-dark.png)
- 画面：[UI-003：管理者・監査担当を兼務する利用者の文書一覧（781px・ライト）。長い表示名と所属を用い、「利用者・所属」を開いた後、Tab でログアウトに移っても枠が隠れない。](screenshots/116-account-781-open-light.png)
- 画面：[UI-003：管理者・監査担当を兼務する利用者の文書一覧（900px・ダーク）。長い表示名と所属を用い、「利用者・所属」を閉じた後、Tab でログアウトに移っても枠が隠れない。](screenshots/116-account-900-closed-dark.png)
- 画面：[UI-003：管理者・監査担当を兼務する利用者の文書一覧（900px・ライト）。長い表示名と所属を用い、「利用者・所属」を閉じた後、Tab でログアウトに移っても枠が隠れない。](screenshots/116-account-900-closed-light.png)
- 画面：[UI-003：管理者・監査担当を兼務する利用者の文書一覧（900px・ダーク）。長い表示名と所属を用い、「利用者・所属」を開いた後、Tab でログアウトに移っても枠が隠れない。](screenshots/116-account-900-open-dark.png)
- 画面：[UI-003：管理者・監査担当を兼務する利用者の文書一覧（900px・ライト）。長い表示名と所属を用い、「利用者・所属」を開いた後、Tab でログアウトに移っても枠が隠れない。](screenshots/116-account-900-open-light.png)
- 画面：[UI-003：監査担当のみ（管理者ではない）の文書一覧（320px・ダーク）。長い日本語の表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-auditor-320-closed-dark.png)
- 画面：[UI-003：監査担当のみ（管理者ではない）の文書一覧（320px・ライト）。長い日本語の表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-auditor-320-closed-light.png)
- 画面：[UI-003：監査担当のみ（管理者ではない）の文書一覧（320px・ダーク）。長い日本語の表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-auditor-320-open-dark.png)
- 画面：[UI-003：監査担当のみ（管理者ではない）の文書一覧（320px・ライト）。長い日本語の表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-auditor-320-open-light.png)
- 画面：[UI-003：監査担当のみ（管理者ではない）の文書一覧（390px・ダーク）。長い日本語の表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-auditor-390-closed-dark.png)
- 画面：[UI-003：監査担当のみ（管理者ではない）の文書一覧（390px・ライト）。長い日本語の表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-auditor-390-closed-light.png)
- 画面：[UI-003：監査担当のみ（管理者ではない）の文書一覧（390px・ダーク）。長い日本語の表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-auditor-390-open-dark.png)
- 画面：[UI-003：監査担当のみ（管理者ではない）の文書一覧（390px・ライト）。長い日本語の表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-auditor-390-open-light.png)
- 画面：[UI-003：監査担当のみ（管理者ではない）の文書一覧（781px・ダーク）。長い日本語の表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-auditor-781-closed-dark.png)
- 画面：[UI-003：監査担当のみ（管理者ではない）の文書一覧（781px・ライト）。長い日本語の表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-auditor-781-closed-light.png)
- 画面：[UI-003：監査担当のみ（管理者ではない）の文書一覧（781px・ダーク）。長い日本語の表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-auditor-781-open-dark.png)
- 画面：[UI-003：監査担当のみ（管理者ではない）の文書一覧（781px・ライト）。長い日本語の表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-auditor-781-open-light.png)
- 画面：[UI-003：監査担当のみ（管理者ではない）の文書一覧（900px・ダーク）。長い日本語の表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-auditor-900-closed-dark.png)
- 画面：[UI-003：監査担当のみ（管理者ではない）の文書一覧（900px・ライト）。長い日本語の表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-auditor-900-closed-light.png)
- 画面：[UI-003：監査担当のみ（管理者ではない）の文書一覧（900px・ダーク）。長い日本語の表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-auditor-900-open-dark.png)
- 画面：[UI-003：監査担当のみ（管理者ではない）の文書一覧（900px・ライト）。長い日本語の表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-auditor-900-open-light.png)
- 画面：[UI-003：一般閲覧者の文書一覧（320px・ダーク）。長い日本語の表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reader-320-closed-dark.png)
- 画面：[UI-003：一般閲覧者の文書一覧（320px・ライト）。長い日本語の表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reader-320-closed-light.png)
- 画面：[UI-003：一般閲覧者の文書一覧（320px・ダーク）。長い日本語の表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reader-320-open-dark.png)
- 画面：[UI-003：一般閲覧者の文書一覧（320px・ライト）。長い日本語の表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reader-320-open-light.png)
- 画面：[UI-003：一般閲覧者の文書一覧（390px・ダーク）。長い日本語の表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reader-390-closed-dark.png)
- 画面：[UI-003：一般閲覧者の文書一覧（390px・ライト）。長い日本語の表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reader-390-closed-light.png)
- 画面：[UI-003：一般閲覧者の文書一覧（390px・ダーク）。長い日本語の表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reader-390-open-dark.png)
- 画面：[UI-003：一般閲覧者の文書一覧（390px・ライト）。長い日本語の表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reader-390-open-light.png)
- 画面：[UI-003：一般閲覧者の文書一覧（781px・ダーク）。長い日本語の表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reader-781-closed-dark.png)
- 画面：[UI-003：一般閲覧者の文書一覧（781px・ライト）。長い日本語の表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reader-781-closed-light.png)
- 画面：[UI-003：一般閲覧者の文書一覧（781px・ダーク）。長い日本語の表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reader-781-open-dark.png)
- 画面：[UI-003：一般閲覧者の文書一覧（781px・ライト）。長い日本語の表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reader-781-open-light.png)
- 画面：[UI-003：一般閲覧者の文書一覧（900px・ダーク）。長い日本語の表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reader-900-closed-dark.png)
- 画面：[UI-003：一般閲覧者の文書一覧（900px・ライト）。長い日本語の表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reader-900-closed-light.png)
- 画面：[UI-003：一般閲覧者の文書一覧（900px・ダーク）。長い日本語の表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reader-900-open-dark.png)
- 画面：[UI-003：一般閲覧者の文書一覧（900px・ライト）。長い日本語の表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reader-900-open-light.png)
- 画面：[UI-003：審査担当（管理者・非監査）の閲覧申請（320px・ダーク）。長い合成表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reviewer-320-closed-dark.png)
- 画面：[UI-003：審査担当（管理者・非監査）の閲覧申請（320px・ライト）。長い合成表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reviewer-320-closed-light.png)
- 画面：[UI-003：審査担当（管理者・非監査）の閲覧申請（320px・ダーク）。長い合成表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reviewer-320-open-dark.png)
- 画面：[UI-003：審査担当（管理者・非監査）の閲覧申請（320px・ライト）。長い合成表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reviewer-320-open-light.png)
- 画面：[UI-003：審査担当（管理者・非監査）の閲覧申請（390px・ダーク）。長い合成表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reviewer-390-closed-dark.png)
- 画面：[UI-003：審査担当（管理者・非監査）の閲覧申請（390px・ライト）。長い合成表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reviewer-390-closed-light.png)
- 画面：[UI-003：審査担当（管理者・非監査）の閲覧申請（390px・ダーク）。長い合成表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reviewer-390-open-dark.png)
- 画面：[UI-003：審査担当（管理者・非監査）の閲覧申請（390px・ライト）。長い合成表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-reviewer-390-open-light.png)
- 画面：[UI-003：執筆者の編集・承認（320px・ダーク）。長い合成表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-writer-320-closed-dark.png)
- 画面：[UI-003：執筆者の編集・承認（320px・ライト）。長い合成表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-writer-320-closed-light.png)
- 画面：[UI-003：執筆者の編集・承認（320px・ダーク）。長い合成表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-writer-320-open-dark.png)
- 画面：[UI-003：執筆者の編集・承認（320px・ライト）。長い合成表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-writer-320-open-light.png)
- 画面：[UI-003：執筆者の編集・承認（390px・ダーク）。長い合成表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-writer-390-closed-dark.png)
- 画面：[UI-003：執筆者の編集・承認（390px・ライト）。長い合成表示名と所属を用い、「利用者・所属」を閉じた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-writer-390-closed-light.png)
- 画面：[UI-003：執筆者の編集・承認（390px・ダーク）。長い合成表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-writer-390-open-dark.png)
- 画面：[UI-003：執筆者の編集・承認（390px・ライト）。長い合成表示名と所属を用い、「利用者・所属」を開いた後にTabでログアウトへ移る。表示名の省略は許容し、焦点枠は隠れない。](screenshots/116-account-writer-390-open-light.png)
- 画面：[UI-003：管理者・監査担当を兼務する利用者の文書一覧（390px）。ダーク表示で Escape を押すとナビが閉じ、メニューボタンに戻る。](screenshots/116-nav-closed-dark.png)
- 画面：[UI-003：管理者・監査担当を兼務する利用者の文書一覧（390px）。ライト表示で Escape を押すとナビが閉じ、メニューボタンに戻る。](screenshots/116-nav-closed-light.png)
- 画面：[UI-003：管理者・監査担当を兼務する利用者の文書一覧（390px）。ダーク表示で目的別ナビを開き、現在の文書一覧にフォーカスする。](screenshots/116-nav-open-dark.png)
- 画面：[UI-003：管理者・監査担当を兼務する利用者の文書一覧（390px）。ライト表示で目的別ナビを開き、現在の文書一覧にフォーカスする。](screenshots/116-nav-open-light.png)
- 画面：[UI-003：管理者のメタデータ・承認設定（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。](screenshots/116-role-nav-admin-closed-dark.png)
- 画面：[UI-003：管理者のメタデータ・承認設定（390px・ライト）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。](screenshots/116-role-nav-admin-closed-light.png)
- 画面：[UI-003：管理者のメタデータ・承認設定（390px・ダーク）。目的別ナビを開いてTabで現在位置に移動する。](screenshots/116-role-nav-admin-open-dark.png)
- 画面：[UI-003：管理者のメタデータ・承認設定（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。](screenshots/116-role-nav-admin-open-light.png)
- 画面：[UI-003：監査担当の閲覧状況（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。](screenshots/116-role-nav-auditor-closed-dark.png)
- 画面：[UI-003：監査担当の閲覧状況（390px・ライト）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。](screenshots/116-role-nav-auditor-closed-light.png)
- 画面：[UI-003：監査担当の閲覧状況（390px・ダーク）。目的別ナビを開いてTabで現在位置に移動する。](screenshots/116-role-nav-auditor-open-dark.png)
- 画面：[UI-003：監査担当の閲覧状況（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。](screenshots/116-role-nav-auditor-open-light.png)
- 画面：[UI-003：非管理者のプロジェクト責任者のレビュー（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。](screenshots/116-role-nav-leader-closed-dark.png)
- 画面：[UI-003：非管理者のプロジェクト責任者のレビュー（390px・ライト）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。](screenshots/116-role-nav-leader-closed-light.png)
- 画面：[UI-003：非管理者のプロジェクト責任者のレビュー（390px・ダーク）。目的別ナビを開いてTabで現在位置に移動する。](screenshots/116-role-nav-leader-open-dark.png)
- 画面：[UI-003：非管理者のプロジェクト責任者のレビュー（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。](screenshots/116-role-nav-leader-open-light.png)
- 画面：[UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。](screenshots/116-role-nav-reader-closed-dark.png)
- 画面：[UI-003：閲覧者の文書一覧（390px・ライト）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。](screenshots/116-role-nav-reader-closed-light.png)
- 画面：[UI-003：閲覧者の文書一覧（390px・ダーク）。目的別ナビを開いてTabで現在位置に移動する。](screenshots/116-role-nav-reader-open-dark.png)
- 画面：[UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。](screenshots/116-role-nav-reader-open-light.png)
- 画面：[UI-003：審査担当の閲覧申請（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。](screenshots/116-role-nav-reviewer-closed-dark.png)
- 画面：[UI-003：審査担当の閲覧申請（390px・ライト）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。](screenshots/116-role-nav-reviewer-closed-light.png)
- 画面：[UI-003：審査担当の閲覧申請（390px・ダーク）。目的別ナビを開いてTabで現在位置に移動する。](screenshots/116-role-nav-reviewer-open-dark.png)
- 画面：[UI-003：審査担当の閲覧申請（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。](screenshots/116-role-nav-reviewer-open-light.png)
- 画面：[UI-003：執筆者の編集・承認（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。](screenshots/116-role-nav-writer-closed-dark.png)
- 画面：[UI-003：執筆者の編集・承認（390px・ライト）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。](screenshots/116-role-nav-writer-closed-light.png)
- 画面：[UI-003：執筆者の編集・承認（390px・ダーク）。目的別ナビを開いてTabで現在位置に移動する。](screenshots/116-role-nav-writer-open-dark.png)
- 画面：[UI-003：執筆者の編集・承認（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。](screenshots/116-role-nav-writer-open-light.png)
- 画面：[OPS-051 / UI-003：閲覧状況（390px・ライト）。作成者が文書を横断集計し、表の列見出しと合成2文書の各セルを確認する。文字のコントラストは4.5:1以上。](screenshots/usage-counts.png)
- 画面：[OPS-051 / UI-003：閲覧状況（1280px・ダーク）。作成者が文書を横断集計し、表の列見出しと合成2文書の各セルを確認する。文字のコントラストは4.5:1以上。](screenshots/usage-counts-1280-dark.png)
- 画面：[OPS-051 / UI-003：閲覧状況（1280px・ライト）。作成者が文書を横断集計し、表の列見出しと合成2文書の各セルを確認する。文字のコントラストは4.5:1以上。](screenshots/usage-counts-1280-light.png)
- 画面：[OPS-051 / UI-003：閲覧状況（390px・ダーク）。作成者が文書を横断集計し、表の列見出しと合成2文書の各セルを確認する。文字のコントラストは4.5:1以上。](screenshots/usage-counts-390-dark.png)
- 画面：[OPS-051 / UI-003：担当部署の名簿を扱う監査担当の閲覧状況（320px・ライト）。監査出力欄をキーボードで閉じた後も、180字の合成所属名が表内で折り返され、監査の操作に重ならない。](screenshots/usage-group-closed-narrow.png)
- 画面：[OPS-051 / UI-003：担当部署の名簿を扱う監査担当の閲覧状況（320px・ライト）。監査出力欄をキーボードで開いた後も、180字の合成所属名が表内で折り返され、監査の操作に重ならない。](screenshots/usage-group-open-narrow.png)
- 画面：[OPS-051 / UI-003：閲覧状況（390px・ライト）。作成者が文書を横断集計し、集計失敗時に以前の表を消し、エラー案内と再集計ボタンを確認する。文字のコントラストは4.5:1以上。](screenshots/usage-retry.png)
- 画面：[OPS-051 / UI-003：閲覧状況（1280px・ダーク）。作成者が文書を横断集計し、集計失敗時に以前の表を消し、エラー案内と再集計ボタンを確認する。文字のコントラストは4.5:1以上。](screenshots/usage-retry-1280-dark.png)
- 画面：[OPS-051 / UI-003：閲覧状況（1280px・ライト）。作成者が文書を横断集計し、集計失敗時に以前の表を消し、エラー案内と再集計ボタンを確認する。文字のコントラストは4.5:1以上。](screenshots/usage-retry-1280-light.png)
- 画面：[OPS-051 / UI-003：閲覧状況（390px・ダーク）。作成者が文書を横断集計し、集計失敗時に以前の表を消し、エラー案内と再集計ボタンを確認する。文字のコントラストは4.5:1以上。](screenshots/usage-retry-390-dark.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/navigation116.cjs`、`assert.deepEqual(await sub.allTextContents(),[heading],label)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/navigation116.cjs`、`assert.equal(await sub.getAttribute("href"),"#/"+path,label)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/navigation116.cjs`、`[activity-current]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/navigation116.cjs`、`[purpose-current-text-contrast]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-035
表のセルと原文を保ち、不正な区切りや列数のずれ、HTMLは文字として表示する。

受入テスト：`tests/architecture/test_portal.py::test_editor_table_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 整形編集でMarkdown表を編集する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_editor_table_contract-23f811473b.md)）
- ガイド：執筆する人／編集・承認：整形編集の表でセルを選んで入力します。「Markdown原文」を開くと変更した表の内容を確認できます。公開時も編集した値を保持します。（100-rich-table-change）
  - light：[実画面](screenshots/guide-images/100-rich-table-change-light-original.png)・[操作箇所](screenshots/guide-images/100-rich-table-change-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-rich-table-change-dark-original.png)・[操作箇所](screenshots/guide-images/100-rich-table-change-dark-marked.png)
- ガイド：執筆する人／編集・承認：本文の行を選び、「表を挿入」を押します。表のセルを選び、「表の行を追加」で増やしたセルに値を入力します。セルの日本語変換を取り消しても元の値が残ります。（100-rich-table-row）
  - light：[実画面](screenshots/guide-images/100-rich-table-row-light-original.png)・[操作箇所](screenshots/guide-images/100-rich-table-row-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-rich-table-row-dark-original.png)・[操作箇所](screenshots/guide-images/100-rich-table-row-dark-marked.png)
- 画面：[UI-035：表セル編集前の値と操作位置を確認し、原文と保存した値を照合する。](screenshots/100-rich-table-change.png)
- 画面：[QA-133 UI-053 UI-035：本文の行を選び、「表を挿入」を押します。表のセルを選び、「表の行を追加」で増やしたセルに値を入力します。セルの日本語変換を取り消しても元の値が残ります。](screenshots/100-rich-table-row.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_structure145.cjs`、`[rich-table-row]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-036
兼務者のタスク件数と最終ページが一致し、失効した閲覧承認に操作画面を出さない。

受入テスト：`tests/architecture/test_portal.py::test_task_board`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 操作履歴 | 操作履歴のタスクを確認する |
| 承認する人 | 操作履歴 | 審査カードへ戻る |
| 管理者 | 操作履歴 | 問い合わせに回答する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_task_board-69fe6ee60a.md)）
- ガイド：承認する人／操作履歴：操作履歴から「自分のタスクを開く」を押し、申請や問い合わせを種別で絞り込みます。対象を開いて現在の担当や状態を確認し、更新後は最新のカードに戻ります。（100-task-board）
  - light：[実画面](screenshots/guide-images/100-task-board-light-original.png)・[操作箇所](screenshots/guide-images/100-task-board-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-task-board-dark-original.png)・[操作箇所](screenshots/guide-images/100-task-board-dark-marked.png)
- 画面：[UI-036：担当者が自分のタスクを開いて種別ごとのカードの状態を確認する。](screenshots/100-task-board.png)
- 画面：[UI-036：承認経路が変わった閲覧申請は再申請が必要と表示し、古い承認リンクを残さない。](screenshots/108-access-review-changed-board.png)
- 画面：[UI-036：取消済みの閲覧承認は状態と文書名を残し、承認リンクを表示しない。](screenshots/108-access-revoked-board.png)
- 画面：[UI-036：PC幅で再取得失敗時にも古い閲覧承認操作を残さず、取得し直した一覧から該当カードが消える。](screenshots/108-access-role-lost-1280.png)
- 画面：[UI-036：スマホ幅で承認担当を外された人の閲覧承認操作を拒否し、該当カードが元の一覧から消える。](screenshots/108-access-role-lost-390.png)
- 画面：[UI-036：PC幅でタスクの絞り込みと2ページ目を保ち、開いた審査カードに戻る。](screenshots/108-board-return-desktop.png)
- 画面：[UI-036：スマートフォン幅で承認待ちの2ページ目に戻り、開いた審査カードにフォーカスが戻る。](screenshots/108-board-return-mobile.png)
- 画面：[UI-036：スマートフォン幅で受付済みの回答にフォーカスが戻り、再送する操作は表示しない。](screenshots/108-inquiry-acknowledged.png)
- 画面：[UI-036：PC幅で同じ世代の担当引受けが競合した後、旧操作を除き現在の担当に更新する。](screenshots/108-inquiry-conflict-1280.png)
- 画面：[UI-036：スマホ幅で同じ世代の担当引受けが競合した後、旧操作を除き現在の担当に更新する。](screenshots/108-inquiry-conflict-390.png)
- 画面：[UI-036：PC幅で回答と担当交代の逆の到達順を検証し、確定した回答を表示する。](screenshots/108-inquiry-race-1280.png)
- 画面：[UI-036：スマホ幅で回答と担当交代が競合しても、一方だけを反映し確定した回答を表示する。](screenshots/108-inquiry-race-390.png)
- 画面：[UI-036：問い合わせへの回答を送れなかったときは、入力を残して回答欄へ戻る。](screenshots/108-inquiry-reply-kept.png)
- 画面：[UI-036：PC幅で一覧の再取得に失敗しても、成功済みの回答の状態にフォーカスが戻る。](screenshots/108-inquiry-result-focus-desktop.png)
- 画面：[UI-036：PC幅で再取得失敗時にも古い公開承認操作を残さず、取得し直した一覧で現在の担当を確認できる。](screenshots/108-publication-role-lost-1280.png)
- 画面：[UI-036：スマホ幅で承認担当を外された人の公開承認操作を拒否し、元の一覧から現在の担当を確認できる。](screenshots/108-publication-role-lost-390.png)
- 画面：[UI-036：別担当の閲覧承認取消が先に確定した後の古い取消を拒否し、再取得失敗でも古い操作を残さず一覧から消えたことを確認する。](screenshots/108-stale-access-revoke.png)
- 画面：[UI-036：閲覧承認が先に確定した後の古い閲覧取下げを拒否し、元の承認待ち一覧に戻る。](screenshots/108-stale-access-withdraw.png)
- 画面：[UI-036：別担当の公開承認が先に確定した後の古い公開取下げを拒否し、元の承認待ち一覧に戻る。](screenshots/108-stale-publication-withdraw.png)
- 画面：[UI-036 / PUB-038：公開差戻し（1280px・ダーク）。理由が空なら送信せず、入力欄の直下に案内して焦点を戻す。](screenshots/115-publication-return-empty-1280-dark.png)
- 画面：[UI-036 / PUB-038：公開差戻し（1280px・ライト）。理由が空なら送信せず、入力欄の直下に案内して焦点を戻す。](screenshots/115-publication-return-empty-1280-light.png)
- 画面：[UI-036 / PUB-038：公開差戻し（390px・ダーク）。理由が空なら送信せず、入力欄の直下に案内して焦点を戻す。](screenshots/115-publication-return-empty-390-dark.png)
- 画面：[UI-036 / PUB-038：公開差戻し（390px・ライト）。理由が空なら送信せず、入力欄の直下に案内して焦点を戻す。](screenshots/115-publication-return-empty-390-light.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/task_board_return108.cjs`、`[board-return-focus]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/task_board_return108.cjs`、`assert.equal(await sameTask.count(),0,"処理済みのカードを承認待ち一覧に残さない")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/task_board_return108.cjs`、`[board-dirty-cancel-no-write]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/task_board_return108.cjs`、`[board-dirty-cancel-stored]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-037
閲覧可能な一覧の文書だけをスペースで絞り込み、同名の所属や非表示の上位組織と混同しない。

受入テスト：`tests/architecture/test_portal.py::test_space_navigation_preserves_visible_scope`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | スペースから文書を探し、表示範囲を確認する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_space_navigation_preserves_visible_scope-0f50ef55e3.md)）
- ガイド：閲覧する人／文書：左側のスペースから閲覧可能な部署やプロジェクトを開きます。スペース名と絞り込まれた文書一覧を確認し、対象の文書を開きます。（100-space-filter）
  - light：[実画面](screenshots/guide-images/100-space-filter-light-original.png)・[操作箇所](screenshots/guide-images/100-space-filter-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-space-filter-dark-original.png)・[操作箇所](screenshots/guide-images/100-space-filter-dark-marked.png)
- 画面：[UI-037：閲覧できるスペースを開き、所属名と文書一覧の範囲が一致する。](screenshots/100-space-filter.png)
- 画面：[広い画面で版・公開状態・作成者と目次を表示し、原文表示から同じ文書のプレビューに戻れる。](screenshots/145-reader-desktop.png)
- 画面：[狭い画面でも本文が横にはみ出さず、文書と開閉できる目次を読める。](screenshots/145-reader-mobile.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`await page.getByText("スペース： 開発",{exact:true}).waitFor()`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.equal(page.url(),filteredUrl)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.equal(await page.locator("#metadata-filter option:checked").innerText(),"運用")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-052
取り込み先を確認してMarkdownと添付を選び、保存前に文書名・節・同梱した添付と同名を含むファイルごとのエラーを確認できる。

受入テスト：`tests/architecture/test_markdown_intake.py::test_markdown_intake`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | Markdownと添付を一括取り込みする |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_markdown_intake-py--test_markdown_intake-ee08f9c289.md)）
- ガイド：執筆する人／編集・承認：Markdownと添付を取り込みます。同名の添付が重複すると後から追加した添付だけに確認の案内が出ます。重複を外してから取り込みます。（100-intake-duplicate）
  - light：[実画面](screenshots/guide-images/100-intake-duplicate-light-original.png)・[操作箇所](screenshots/guide-images/100-intake-duplicate-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-intake-duplicate-dark-original.png)・[操作箇所](screenshots/guide-images/100-intake-duplicate-dark-marked.png)
- 画面：[UI-052：Markdownと添付を取り込みます。同名の添付が重複すると後から追加した添付だけに確認の案内が出ます。重複を外してから取り込みます。](screenshots/100-intake-duplicate.png)
- 追試観測点：工程 `intake`、`tests/e2e/markdown-intake.cjs`、`[intake-duplicate-no-write]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-053
空の節から書き始めても、見出し・リスト・表・強調・対応外の記法と相対リンクを原文に残す。

受入テスト：`tests/architecture/test_portal.py::test_rich_editor_roundtrip_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 整形編集と原文を読み直して保存する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_rich_editor_roundtrip_contract-72c5c22dbe.md)）
- ガイド：執筆する人／編集・承認：文書を整形編集で開き、見出しや文字の強調、表セルを編集します。「Markdown原文」で原文を確認し、整形編集に戻して保存します。（demo-rich-edit-pc）
  - light：[実画面](screenshots/guide-images/demo-rich-edit-pc-light-original.png)・[操作箇所](screenshots/guide-images/demo-rich-edit-pc-light-marked.png)
  - dark：[実画面](screenshots/guide-images/demo-rich-edit-pc-dark-original.png)・[操作箇所](screenshots/guide-images/demo-rich-edit-pc-dark-marked.png)
- ガイド：執筆する人／編集・承認：整形編集で文字を選び、日本語入力の変換を取り消します。変換前の文字と選択範囲が戻ります。変換を確定した後は「元に戻す」「やり直す」で編集履歴を操作できます。（100-rich-ime-cancel）
  - light：[実画面](screenshots/guide-images/100-rich-ime-cancel-light-original.png)・[操作箇所](screenshots/guide-images/100-rich-ime-cancel-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-rich-ime-cancel-dark-original.png)・[操作箇所](screenshots/guide-images/100-rich-ime-cancel-dark-marked.png)
- ガイド：執筆する人／編集・承認：整形編集で本文の行を選びます。「小見出し」「箇条書き」「番号付きリスト」などで行の書式を変更します。通常の本文へ戻すときは「標準」を押します。（100-rich-structure-tools）
  - light：[実画面](screenshots/guide-images/100-rich-structure-tools-light-original.png)・[操作箇所](screenshots/guide-images/100-rich-structure-tools-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-rich-structure-tools-dark-original.png)・[操作箇所](screenshots/guide-images/100-rich-structure-tools-dark-marked.png)
- ガイド：執筆する人／編集・承認：本文の行を選び、「表を挿入」を押します。表のセルを選び、「表の行を追加」で増やしたセルに値を入力します。セルの日本語変換を取り消しても元の値が残ります。（100-rich-table-row）
  - light：[実画面](screenshots/guide-images/100-rich-table-row-light-original.png)・[操作箇所](screenshots/guide-images/100-rich-table-row-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-rich-table-row-dark-original.png)・[操作箇所](screenshots/guide-images/100-rich-table-row-dark-marked.png)
- ガイド：執筆する人／編集・承認：整形編集が対応しないコードブロックなどは原文のまま残します。「Markdown原文」で確認し、「下書きを保存」を押します。再度開いて「自分の作業を読み込む」と、原文と編集内容が戻ります。 外部リンクの原文は[表示名](https://example.test/案内)の形式で記述します。リンクは公開版で参照先を確認し、明示的に開きます。危険な形式や認証情報を含むURLは文字のまま表示されます。（100-rich-raw-preserved）
  - light：[実画面](screenshots/guide-images/100-rich-raw-preserved-light-original.png)・[操作箇所](screenshots/guide-images/100-rich-raw-preserved-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-rich-raw-preserved-dark-original.png)・[操作箇所](screenshots/guide-images/100-rich-raw-preserved-dark-marked.png)
- ガイド：執筆する人／編集・承認：整形編集で文字を選び、「リンク」を押して安全なHTTP・HTTPSのリンク先を指定します。既存リンクの中で「リンク」を押すと、リンク先全体を変更できます。別のリンクや本文をまたぐ範囲は変更できません。「下書きを保存」し、「自分の作業を読み込む」で再度開いてリンクと原文が保持されることを確認できます。（PC）（166-writer-link-reloaded-pc）
  - light：[実画面](screenshots/guide-images/166-writer-link-reloaded-pc-light-original.png)・[操作箇所](screenshots/guide-images/166-writer-link-reloaded-pc-light-marked.png)
  - dark：[実画面](screenshots/guide-images/166-writer-link-reloaded-pc-dark-original.png)・[操作箇所](screenshots/guide-images/166-writer-link-reloaded-pc-dark-marked.png)
- ガイド：執筆する人／編集・承認：整形編集で文字を選び、「リンク」を押して安全なHTTP・HTTPSのリンク先を指定します。既存リンクの中で「リンク」を押すと、リンク先全体を変更できます。別のリンクや本文をまたぐ範囲は変更できません。「下書きを保存」し、「自分の作業を読み込む」で再度開いてリンクと原文が保持されることを確認できます。（スマートフォン）（166-writer-link-reloaded-mobile）
  - light：[実画面](screenshots/guide-images/166-writer-link-reloaded-mobile-light-original.png)・[操作箇所](screenshots/guide-images/166-writer-link-reloaded-mobile-light-marked.png)
  - dark：[実画面](screenshots/guide-images/166-writer-link-reloaded-mobile-dark-original.png)・[操作箇所](screenshots/guide-images/166-writer-link-reloaded-mobile-dark-marked.png)
- ガイド：執筆する人／編集・承認：整形編集でリンクの文字を選び、「太字」と「マーカー」を押します。「下書きを保存」し、読み直しても書式とリンク先が残ります。（PC）（196-formatted-link-writer-pc）
  - light：[実画面](screenshots/guide-images/196-formatted-link-writer-pc-light-original.png)・[操作箇所](screenshots/guide-images/196-formatted-link-writer-pc-light-marked.png)
  - dark：[実画面](screenshots/guide-images/196-formatted-link-writer-pc-dark-original.png)・[操作箇所](screenshots/guide-images/196-formatted-link-writer-pc-dark-marked.png)
- ガイド：執筆する人／編集・承認：整形編集でリンクの文字を選び、「太字」と「マーカー」を押します。「下書きを保存」し、読み直しても書式とリンク先が残ります。（スマートフォン）（196-formatted-link-writer-mobile）
  - light：[実画面](screenshots/guide-images/196-formatted-link-writer-mobile-light-original.png)・[操作箇所](screenshots/guide-images/196-formatted-link-writer-mobile-light-marked.png)
  - dark：[実画面](screenshots/guide-images/196-formatted-link-writer-mobile-dark-original.png)・[操作箇所](screenshots/guide-images/196-formatted-link-writer-mobile-dark-marked.png)
- 画面：[空の新規文書に整形編集だけで見出しと本文を入れ、個人下書きを保存して読み戻せる。](screenshots/demo-rich-edit-empty-draft.png)
- 画面：[デモ0:08〜0:16。スマートフォン幅でも整形編集から原文を確認し、保存できる。](screenshots/demo-rich-edit-mobile.png)
- 画面：[デモ0:08〜0:16。PCで整形済み本文を編集し、太字・マーカーと表を原文に残せる。](screenshots/demo-rich-edit-pc.png)
- 画面：[デモ0:08〜0:16。タブレット幅でも本文と整形の操作を表示する。](screenshots/demo-rich-edit-tablet.png)
- 画面：[QA-133 UI-053：整形編集で文字を選び、日本語入力の変換を取り消します。変換前の文字と選択範囲が戻ります。変換を確定した後は「元に戻す」「やり直す」で編集履歴を操作できます。](screenshots/100-rich-ime-cancel.png)
- 画面：[QA-133 UI-053：整形編集で本文の行を選びます。「小見出し」「箇条書き」「番号付きリスト」などで行の書式を変更します。通常の本文へ戻すときは「標準」を押します。](screenshots/100-rich-structure-tools.png)
- 画面：[QA-133 UI-053 UI-035：本文の行を選び、「表を挿入」を押します。表のセルを選び、「表の行を追加」で増やしたセルに値を入力します。セルの日本語変換を取り消しても元の値が残ります。](screenshots/100-rich-table-row.png)
- 画面：[QA-133 UI-053：整形編集が対応しないコードブロックなどは原文のまま残します。「Markdown原文」で確認し、「下書きを保存」を押します。再度開いて「自分の作業を読み込む」と、原文と編集内容が戻ります。](screenshots/100-rich-raw-preserved.png)
- 画面：[UI-053：整形編集でリンクにする文字を選び、「リンク」を押します。安全なHTTP・HTTPSのリンク先を指定して「下書きを保存」します。「自分の作業を読み込む」で再度開き、リンクの表示と原文が保持されることを確認できます。（PC）](screenshots/166-writer-link-reloaded-pc.png)
- 画面：[UI-053：整形編集でリンクにする文字を選び、「リンク」を押します。安全なHTTP・HTTPSのリンク先を指定して「下書きを保存」します。「自分の作業を読み込む」で再度開き、リンクの表示と原文が保持されることを確認できます。（スマートフォン）](screenshots/166-writer-link-reloaded-mobile.png)
- 画面：[UI-053：整形編集でリンクの文字を選び、「太字」と「マーカー」を押します。「下書きを保存」し、読み直しても書式とリンク先が残ります。（PC）](screenshots/196-formatted-link-writer-pc.png)
- 画面：[UI-053：整形編集でリンクの文字を選び、「太字」と「マーカー」を押します。「下書きを保存」し、読み直しても書式とリンク先が残ります。（スマートフォン）](screenshots/196-formatted-link-writer-mobile.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_structure145.cjs`、`[rich-ime-cancel-preserves]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_structure145.cjs`、`[rich-structure-controls]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_structure145.cjs`、`[rich-table-row]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_structure145.cjs`、`[rich-fence-save]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_external_link166.cjs`、`[writer-link-reloaded]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_external_link166.cjs`、`[writer-existing-link-updated]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_external_link166.cjs`、`[writer-existing-link-boundary]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_external_link166.cjs`、`[writer-existing-link-two]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_external_link166.cjs`、`[writer-existing-link-history]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_external_link166.cjs`、`[writer-existing-link-no-write]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_external_link166.cjs`、`[guide-166-writer-link-reloaded-mobile]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_external_link166.cjs`、`[guide-166-writer-link-reloaded-pc]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/formatted_link196.cjs`、`[formatted-link-draft-roundtrip]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/formatted_link196.cjs`、`[formatted-link-publication]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-054
開いている文書だけを質問でき、引用と添付は別の版へ差し替わらない。

受入テスト：`tests/test_api.py::test_reader_citation_scope_and_revision`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 文書内AIで公開版と引用箇所を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_api-py--test_reader_citation_scope_and_revision-ee615e80b3.md)）
- ガイド：閲覧する人／文書：文書を開き、文書の質問欄から「質問する」を押します。「引用した版と節を開く」を押すと回答で参照した版の節に移り、強調された本文を確認できます。（94-current-citation）
  - light：[実画面](screenshots/guide-images/94-current-citation-light-original.png)・[操作箇所](screenshots/guide-images/94-current-citation-light-marked.png)
  - dark：[実画面](screenshots/guide-images/94-current-citation-dark-original.png)・[操作箇所](screenshots/guide-images/94-current-citation-dark-marked.png)
- ガイド：閲覧する人／文書：箇条書きの引用を開くと、選択された同じ版・節の箇条書き項目に移り、引用に一致する太字の本文を確認できます。（PC）（157-quote-list-pc）
  - light：[実画面](screenshots/guide-images/157-quote-list-pc-light-original.png)・[操作箇所](screenshots/guide-images/157-quote-list-pc-light-marked.png)
  - dark：[実画面](screenshots/guide-images/157-quote-list-pc-dark-original.png)・[操作箇所](screenshots/guide-images/157-quote-list-pc-dark-marked.png)
- ガイド：閲覧する人／文書：箇条書きの引用を開くと、選択された同じ版・節の箇条書き項目に移り、引用に一致する太字の本文を確認できます。（スマートフォン）（157-quote-list-mobile）
  - light：[実画面](screenshots/guide-images/157-quote-list-mobile-light-original.png)・[操作箇所](screenshots/guide-images/157-quote-list-mobile-light-marked.png)
  - dark：[実画面](screenshots/guide-images/157-quote-list-mobile-dark-original.png)・[操作箇所](screenshots/guide-images/157-quote-list-mobile-dark-marked.png)
- ガイド：閲覧する人／文書：表を引用した回答から「引用した版と節を開く」を押すと、同じ版の表の対応する行とセルが強調されます。（PC）（157-quote-table-pc）
  - light：[実画面](screenshots/guide-images/157-quote-table-pc-light-original.png)・[操作箇所](screenshots/guide-images/157-quote-table-pc-light-marked.png)
  - dark：[実画面](screenshots/guide-images/157-quote-table-pc-dark-original.png)・[操作箇所](screenshots/guide-images/157-quote-table-pc-dark-marked.png)
- ガイド：閲覧する人／文書：表を引用した回答から「引用した版と節を開く」を押すと、同じ版の表の対応する行とセルが強調されます。（スマートフォン）（157-quote-table-mobile）
  - light：[実画面](screenshots/guide-images/157-quote-table-mobile-light-original.png)・[操作箇所](screenshots/guide-images/157-quote-table-mobile-light-marked.png)
  - dark：[実画面](screenshots/guide-images/157-quote-table-mobile-dark-original.png)・[操作箇所](screenshots/guide-images/157-quote-table-mobile-dark-marked.png)
- ガイド：閲覧する人／文書：同一文が複数あるなど、引用箇所を一意に決められない場合は節だけを示します。どの文か推測して強調することはありません。（PC）（157-quote-ambiguous-pc）
  - light：[実画面](screenshots/guide-images/157-quote-ambiguous-pc-light-original.png)・[操作箇所](screenshots/guide-images/157-quote-ambiguous-pc-light-marked.png)
  - dark：[実画面](screenshots/guide-images/157-quote-ambiguous-pc-dark-original.png)・[操作箇所](screenshots/guide-images/157-quote-ambiguous-pc-dark-marked.png)
- ガイド：閲覧する人／文書：同一文が複数あるなど、引用箇所を一意に決められない場合は節だけを示します。どの文か推測して強調することはありません。（スマートフォン）（157-quote-ambiguous-mobile）
  - light：[実画面](screenshots/guide-images/157-quote-ambiguous-mobile-light-original.png)・[操作箇所](screenshots/guide-images/157-quote-ambiguous-mobile-light-marked.png)
  - dark：[実画面](screenshots/guide-images/157-quote-ambiguous-mobile-dark-original.png)・[操作箇所](screenshots/guide-images/157-quote-ambiguous-mobile-dark-marked.png)
- ガイド：閲覧する人／文書：コードの引用を開くと、整形前の記号を含むコードブロックの該当する内容が強調されます。（PC）（157-quote-code-pc）
  - light：[実画面](screenshots/guide-images/157-quote-code-pc-light-original.png)・[操作箇所](screenshots/guide-images/157-quote-code-pc-light-marked.png)
  - dark：[実画面](screenshots/guide-images/157-quote-code-pc-dark-original.png)・[操作箇所](screenshots/guide-images/157-quote-code-pc-dark-marked.png)
- ガイド：閲覧する人／文書：コードの引用を開くと、整形前の記号を含むコードブロックの該当する内容が強調されます。（スマートフォン）（157-quote-code-mobile）
  - light：[実画面](screenshots/guide-images/157-quote-code-mobile-light-original.png)・[操作箇所](screenshots/guide-images/157-quote-code-mobile-light-marked.png)
  - dark：[実画面](screenshots/guide-images/157-quote-code-mobile-dark-original.png)・[操作箇所](screenshots/guide-images/157-quote-code-mobile-dark-marked.png)
- ガイド：閲覧する人／文書：引用記号のある本文を質問した場合も、公開された節の元の表示内で該当部分を確認できます。（PC）（157-quote-blockquote-pc）
  - light：[実画面](screenshots/guide-images/157-quote-blockquote-pc-light-original.png)・[操作箇所](screenshots/guide-images/157-quote-blockquote-pc-light-marked.png)
  - dark：[実画面](screenshots/guide-images/157-quote-blockquote-pc-dark-original.png)・[操作箇所](screenshots/guide-images/157-quote-blockquote-pc-dark-marked.png)
- ガイド：閲覧する人／文書：引用記号のある本文を質問した場合も、公開された節の元の表示内で該当部分を確認できます。（スマートフォン）（157-quote-blockquote-mobile）
  - light：[実画面](screenshots/guide-images/157-quote-blockquote-mobile-light-original.png)・[操作箇所](screenshots/guide-images/157-quote-blockquote-mobile-light-marked.png)
  - dark：[実画面](screenshots/guide-images/157-quote-blockquote-mobile-dark-original.png)・[操作箇所](screenshots/guide-images/157-quote-blockquote-mobile-dark-marked.png)
- ガイド：閲覧する人／文書：外部案内の引用を開くと、安全なHTTP・HTTPSリンクを参照先として表示します。リンクを明示的に押したときだけ別タブで開き、引用元の文書はそのまま残ります。画像の自動読込や危険な形式への移動は行いません。（PC）（160-external-citation-pc）
  - light：[実画面](screenshots/guide-images/160-external-citation-pc-light-original.png)・[操作箇所](screenshots/guide-images/160-external-citation-pc-light-marked.png)
  - dark：[実画面](screenshots/guide-images/160-external-citation-pc-dark-original.png)・[操作箇所](screenshots/guide-images/160-external-citation-pc-dark-marked.png)
- ガイド：閲覧する人／文書：外部案内の引用を開くと、安全なHTTP・HTTPSリンクを参照先として表示します。リンクを明示的に押したときだけ別タブで開き、引用元の文書はそのまま残ります。画像の自動読込や危険な形式への移動は行いません。（スマートフォン）（160-external-citation-mobile）
  - light：[実画面](screenshots/guide-images/160-external-citation-mobile-light-original.png)・[操作箇所](screenshots/guide-images/160-external-citation-mobile-light-marked.png)
  - dark：[実画面](screenshots/guide-images/160-external-citation-mobile-dark-original.png)・[操作箇所](screenshots/guide-images/160-external-citation-mobile-dark-marked.png)
- ガイド：閲覧する人／文書：文書から質問し、「引用した版と節を開く」を押します。リンクの太字やマーカーを確認し、同じ公開版の添付を取得できます。（PC）（196-formatted-link-reader-pc）
  - light：[実画面](screenshots/guide-images/196-formatted-link-reader-pc-light-original.png)・[操作箇所](screenshots/guide-images/196-formatted-link-reader-pc-light-marked.png)
  - dark：[実画面](screenshots/guide-images/196-formatted-link-reader-pc-dark-original.png)・[操作箇所](screenshots/guide-images/196-formatted-link-reader-pc-dark-marked.png)
- ガイド：閲覧する人／文書：文書から質問し、「引用した版と節を開く」を押します。リンクの太字やマーカーを確認し、同じ公開版の添付を取得できます。（スマートフォン）（196-formatted-link-reader-mobile）
  - light：[実画面](screenshots/guide-images/196-formatted-link-reader-mobile-light-original.png)・[操作箇所](screenshots/guide-images/196-formatted-link-reader-mobile-light-marked.png)
  - dark：[実画面](screenshots/guide-images/196-formatted-link-reader-mobile-dark-original.png)・[操作箇所](screenshots/guide-images/196-formatted-link-reader-mobile-dark-marked.png)
- 画面：[UI-054：デモ0:36〜0:38。PCで長い節の末尾に移動し、右側の回答と引用した文を同時に確認できる。](screenshots/145-answer-beside-quote.png)
- 画面：[UI-054：スマートフォン幅で会話を開き直し、質問を直して送信しても以前の回答と引用先を保持する。](screenshots/145-followup-mobile.png)
- 画面：[UI-054：同じ語句の別冊ではなく改訂後の版と第1節を引用し、本文で同じ期限を確認できる。](screenshots/94-current-citation.png)
- 画面：[UI-054：箇条書きの引用を開くと、選択された同じ版・節の箇条書き項目に移り、引用に一致する太字の本文を確認できます。（PC）](screenshots/157-quote-list-pc.png)
- 画面：[UI-054：箇条書きの引用を開くと、選択された同じ版・節の箇条書き項目に移り、引用に一致する太字の本文を確認できます。（スマートフォン）](screenshots/157-quote-list-mobile.png)
- 画面：[UI-054：表を引用した回答から「引用した版と節を開く」を押すと、同じ版の表の対応する行とセルが強調されます。（PC）](screenshots/157-quote-table-pc.png)
- 画面：[UI-054：表を引用した回答から「引用した版と節を開く」を押すと、同じ版の表の対応する行とセルが強調されます。（スマートフォン）](screenshots/157-quote-table-mobile.png)
- 画面：[UI-054：同一文が複数あるなど、引用箇所を一意に決められない場合は節だけを示します。どの文か推測して強調することはありません。（PC）](screenshots/157-quote-ambiguous-pc.png)
- 画面：[UI-054：同一文が複数あるなど、引用箇所を一意に決められない場合は節だけを示します。どの文か推測して強調することはありません。（スマートフォン）](screenshots/157-quote-ambiguous-mobile.png)
- 画面：[UI-054：コードの引用を開くと、整形前の記号を含むコードブロックの該当する内容が強調されます。（PC）](screenshots/157-quote-code-pc.png)
- 画面：[UI-054：コードの引用を開くと、整形前の記号を含むコードブロックの該当する内容が強調されます。（スマートフォン）](screenshots/157-quote-code-mobile.png)
- 画面：[UI-054：引用記号のある本文を質問した場合も、公開された節の元の表示内で該当部分を確認できます。（PC）](screenshots/157-quote-blockquote-pc.png)
- 画面：[UI-054：引用記号のある本文を質問した場合も、公開された節の元の表示内で該当部分を確認できます。（スマートフォン）](screenshots/157-quote-blockquote-mobile.png)
- 画面：[UI-054：外部案内の引用を開くと、安全なHTTP・HTTPSリンクを参照先として表示します。リンクを明示的に押したときだけ別タブで開き、引用元の文書はそのまま残ります。画像の自動読込や危険な形式への移動は行いません。（PC）](screenshots/160-external-citation-pc.png)
- 画面：[UI-054：外部案内の引用を開くと、安全なHTTP・HTTPSリンクを参照先として表示します。リンクを明示的に押したときだけ別タブで開き、引用元の文書はそのまま残ります。画像の自動読込や危険な形式への移動は行いません。（スマートフォン）](screenshots/160-external-citation-mobile.png)
- 画面：[UI-054・UI-055：文書から質問し、「引用した版と節を開く」を押します。リンクの太字やマーカーを確認し、同じ公開版の添付を取得できます。（PC）](screenshots/196-formatted-link-reader-pc.png)
- 画面：[UI-054・UI-055：文書から質問し、「引用した版と節を開く」を押します。リンクの太字やマーカーを確認し、同じ公開版の添付を取得できます。（スマートフォン）](screenshots/196-formatted-link-reader-mobile.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_structured_quote157.cjs`、`[structured-quote-exact]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_structured_quote157.cjs`、`[structured-quote-ambiguous]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_external_link160.cjs`、`[external-link-explicit-popup]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_structured_quote157.cjs`、`[guide-157-quote-list-mobile]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_structured_quote157.cjs`、`[guide-157-quote-list-pc]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_structured_quote157.cjs`、`[guide-157-quote-table-mobile]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_structured_quote157.cjs`、`[guide-157-quote-table-pc]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_structured_quote157.cjs`、`[guide-157-quote-ambiguous-mobile]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_structured_quote157.cjs`、`[guide-157-quote-ambiguous-pc]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_structured_quote157.cjs`、`[guide-157-quote-code-mobile]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_structured_quote157.cjs`、`[guide-157-quote-code-pc]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_structured_quote157.cjs`、`[guide-157-quote-blockquote-mobile]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_structured_quote157.cjs`、`[guide-157-quote-blockquote-pc]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_external_link160.cjs`、`[guide-160-external-citation-mobile]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_external_link160.cjs`、`[guide-160-external-citation-pc]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `intake`、`tests/e2e/flows/same_document145.cjs`、`[demo145-citation-metadata-api]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `intake`、`tests/e2e/flows/same_document145.cjs`、`[demo145-trusted-touch]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/formatted_link196.cjs`、`[formatted-link-quote]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/formatted_link196.cjs`、`[formatted-link-safety]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_structured_quote157.cjs`、`[manual-reader-question-doc-scope]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_structured_quote157.cjs`、`[manual-citation-version-read]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-055
本文と添付欄で結果を共有する。一時障害は同じ版で再試行し、権限失効や古い版では一覧を開き直す。

受入テスト：`tests/architecture/test_portal.py::test_attachment_failure_then_retry_uses_same_revision`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 添付を取得し失敗時に同じ版で再試行する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_attachment_failure_then_retry_uses_same_revision-a75a5b006b.md)）
- ガイド：閲覧する人／文書：添付の取得が一時的に失敗した場合は同じボタンから再試行します。閲覧権を失って取得できない場合は文書一覧から開き直し、別の版の添付を取得しないようにします。（145-attachment-unavailable）
  - light：[実画面](screenshots/guide-images/145-attachment-unavailable-light-original.png)・[操作箇所](screenshots/guide-images/145-attachment-unavailable-light-marked.png)
  - dark：[実画面](screenshots/guide-images/145-attachment-unavailable-dark-original.png)・[操作箇所](screenshots/guide-images/145-attachment-unavailable-dark-marked.png)
- ガイド：閲覧する人／文書：添付のある節を引用した回答から該当節を開き、添付名を押すとその引用と同じ公開版の添付を取得できます。別版の添付は取得しません。（PC）（157-quote-attachment-pc）
  - light：[実画面](screenshots/guide-images/157-quote-attachment-pc-light-original.png)・[操作箇所](screenshots/guide-images/157-quote-attachment-pc-light-marked.png)
  - dark：[実画面](screenshots/guide-images/157-quote-attachment-pc-dark-original.png)・[操作箇所](screenshots/guide-images/157-quote-attachment-pc-dark-marked.png)
- ガイド：閲覧する人／文書：添付のある節を引用した回答から該当節を開き、添付名を押すとその引用と同じ公開版の添付を取得できます。別版の添付は取得しません。（スマートフォン）（157-quote-attachment-mobile）
  - light：[実画面](screenshots/guide-images/157-quote-attachment-mobile-light-original.png)・[操作箇所](screenshots/guide-images/157-quote-attachment-mobile-light-marked.png)
  - dark：[実画面](screenshots/guide-images/157-quote-attachment-mobile-dark-original.png)・[操作箇所](screenshots/guide-images/157-quote-attachment-mobile-dark-marked.png)
- ガイド：閲覧する人／文書：文書から質問し、「引用した版と節を開く」を押します。リンクの太字やマーカーを確認し、同じ公開版の添付を取得できます。（PC）（196-formatted-link-reader-pc）
  - light：[実画面](screenshots/guide-images/196-formatted-link-reader-pc-light-original.png)・[操作箇所](screenshots/guide-images/196-formatted-link-reader-pc-light-marked.png)
  - dark：[実画面](screenshots/guide-images/196-formatted-link-reader-pc-dark-original.png)・[操作箇所](screenshots/guide-images/196-formatted-link-reader-pc-dark-marked.png)
- ガイド：閲覧する人／文書：文書から質問し、「引用した版と節を開く」を押します。リンクの太字やマーカーを確認し、同じ公開版の添付を取得できます。（スマートフォン）（196-formatted-link-reader-mobile）
  - light：[実画面](screenshots/guide-images/196-formatted-link-reader-mobile-light-original.png)・[操作箇所](screenshots/guide-images/196-formatted-link-reader-mobile-light-marked.png)
  - dark：[実画面](screenshots/guide-images/196-formatted-link-reader-mobile-dark-original.png)・[操作箇所](screenshots/guide-images/196-formatted-link-reader-mobile-dark-marked.png)
- 画面：[UI-055：添付を開いている間に閲覧権限が失効したらファイルを渡さず、文書一覧から開き直す案内を添付のそばに表示する。](screenshots/145-attachment-unavailable.png)
- 画面：[UI-055：添付のある節を引用した回答から該当節を開き、添付名を押すとその引用と同じ公開版の添付を取得できます。別版の添付は取得しません。（PC）](screenshots/157-quote-attachment-pc.png)
- 画面：[UI-055：添付のある節を引用した回答から該当節を開き、添付名を押すとその引用と同じ公開版の添付を取得できます。別版の添付は取得しません。（スマートフォン）](screenshots/157-quote-attachment-mobile.png)
- 画面：[UI-054・UI-055：文書から質問し、「引用した版と節を開く」を押します。リンクの太字やマーカーを確認し、同じ公開版の添付を取得できます。（PC）](screenshots/196-formatted-link-reader-pc.png)
- 画面：[UI-054・UI-055：文書から質問し、「引用した版と節を開く」を押します。リンクの太字やマーカーを確認し、同じ公開版の添付を取得できます。（スマートフォン）](screenshots/196-formatted-link-reader-mobile.png)
- 画面：[UI-055：閲覧権限失効後は書式付き添付ボタンからも取得を拒否する。（PC）](screenshots/196-formatted-link-denied-pc.png)
- 画面：[UI-055：閲覧権限失効後は書式付き添付ボタンからも取得を拒否する。（スマートフォン）](screenshots/196-formatted-link-denied-mobile.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_structured_quote157.cjs`、`[structured-quote-attachment]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_structured_quote157.cjs`、`[guide-157-quote-attachment-mobile]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_structured_quote157.cjs`、`[guide-157-quote-attachment-pc]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `intake`、`tests/e2e/flows/same_document145.cjs`、`[demo145-file-metadata-api]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `intake`、`tests/e2e/flows/same_document145.cjs`、`[demo145-touch-after-download-version]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/formatted_link196.cjs`、`[formatted-link-same-file]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/formatted_link196.cjs`、`[formatted-link-revoked]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-056
日本語確定前のキーで画面遷移せず、確定した語だけで横断検索してから通常のEnterで選ぶ。

受入テスト：`tests/architecture/test_portal.py::test_header_search_uses_committed_text`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | ヘッダー検索に確定した文字を入力する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_header_search_uses_committed_text-da230f4820.md)）
- ガイド：閲覧する人／文書：上部の検索欄に日本語を入力して変換を確定します。変換中のEnterでは画面が移動しません。候補が表示された後にEnterで選択します。（145-header-search-ime）
  - light：[実画面](screenshots/guide-images/145-header-search-ime-light-original.png)・[操作箇所](screenshots/guide-images/145-header-search-ime-light-marked.png)
  - dark：[実画面](screenshots/guide-images/145-header-search-ime-dark-original.png)・[操作箇所](screenshots/guide-images/145-header-search-ime-dark-marked.png)
- 画面：[UI-056：スマートフォン幅で日本語の変換確定後にだけ横断検索の候補が表示される。](screenshots/145-header-search-ime.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/header_search_ime145.cjs`、`assert.deepEqual(queries,[final],"未確定の読みを送らず、確定後に一度だけ検索する")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/header_search_ime145.cjs`、`assert.deepEqual(nativeKeys,[true,true,true],"変換中のキー操作はIMEに渡す")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/header_search_ime145.cjs`、`assert.equal(acceptedLegacyKey,true`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-057
共通の入力検査は、未入力欄と修正案内を結び、正しい値に戻ると既存のガイドを残して解除する。

受入テスト：`tests/architecture/test_portal.py::test_field_validation_accessible_description`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 質問 | 入力エラーから修正欄へ戻る |
| 執筆する人 | 編集・承認 | 入力エラーから修正欄へ戻る |
| 管理者 | 組織 | 入力エラーから修正欄へ戻る |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_field_validation_accessible_description-538f308a82.md)）
- ガイド：執筆する人／編集・承認：文書名などの必須入力を空欄にすると、該当欄の修正案内を表示します。修正すると入力欄の既存の操作案内だけを残し、エラー表示を解除します。（100-title-validation-description）
  - light：[実画面](screenshots/guide-images/100-title-validation-description-light-original.png)・[操作箇所](screenshots/guide-images/100-title-validation-description-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-title-validation-description-dark-original.png)・[操作箇所](screenshots/guide-images/100-title-validation-description-dark-marked.png)
- 画面：[UI-057：必須欄の既存案内と追加エラーを結び、修正後に元の案内を保持する。](screenshots/100-title-validation-description.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`[field-validation-a11y]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`[blank-title-remains-invalid]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.equal(await titleField.getAttribute("aria-describedby"),"test-title-guide")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-059
移管先は移管のときだけ必須とし、未入力と中止では組織を変えない。

受入テスト：`tests/architecture/test_portal.py::test_admin_move_destination_follows_action`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 組織 | 移管先の条件を変更する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_admin_move_destination_follows_action-316185b77c.md)）
- ガイド：管理者／組織：組織の移管でだけ移管先を指定します。移管先が未入力なら確定できません。移管以外の操作では移管先を指定しません。（100-org-destination-required）
  - light：[実画面](screenshots/guide-images/100-org-destination-required-light-original.png)・[操作箇所](screenshots/guide-images/100-org-destination-required-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-org-destination-required-dark-original.png)・[操作箇所](screenshots/guide-images/100-org-destination-required-dark-marked.png)
- 画面：[UI-059：移管のときだけ移管先必須、未入力時には変更APIへ送信しない。](screenshots/100-org-destination-required.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`[org-transfer-required]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.equal(await destinationField.getAttribute("aria-describedby"),"validation-for-change-parent")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.equal(await destinationField.isDisabled(),true)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`assert.equal(await destinationField.getAttribute("aria-describedby"),null)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-060
管理者だけが移管の影響範囲と取り消しの案内を読み、対応する実画面の証拠を開ける。

受入テスト：`tests/architecture/test_portal.py::test_organization_move_guide_matches_preview`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 組織 | 操作ガイドの移管手順に沿って確認し取り消す |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_organization_move_guide_matches_preview-3baaa2cdbe.md)）
- ガイド：管理者／組織：「組織と管理権限の変更」で「移管」を選び、対象の組織IDと移管先部署を指定します。「影響範囲を確認」で配下組織・文書・参照を確認します。内容に問題がなければ「変更を確定」、保存しない場合は「変更を取り消す」を押します。（org-transfer）
  - light：[実画面](screenshots/guide-images/org-transfer-light-original.png)・[操作箇所](screenshots/guide-images/org-transfer-light-marked.png)
  - dark：[実画面](screenshots/guide-images/org-transfer-dark-original.png)・[操作箇所](screenshots/guide-images/org-transfer-dark-marked.png)
- 画面：[UI-060：組織の移管先と影響範囲を確定前に確認し、取り消せる。](screenshots/org-transfer.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`[org-transfer-no-mutation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/operation_evidence94.cjs`、`assert.equal(await parent.inputValue(),department.id)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-061
通知画面を開くと未読と要対応が別に見え、取得できない場合は件数を出さず再試行できる。

受入テスト：`tests/architecture/test_portal.py::test_notice_feed_is_visible_on_entry`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 公開通知 | 通知を開いて未読と要対応を確認する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_notice_feed_is_visible_on_entry-166f83e32a.md)）
- ガイド：閲覧する人／公開通知：通知を開くと未読と要対応の件数が別々に表示されます。取得できない場合は「未読と要対応を確認」を押して再取得します。（100-notice-retry）
  - light：[実画面](screenshots/guide-images/100-notice-retry-light-original.png)・[操作箇所](screenshots/guide-images/100-notice-retry-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-notice-retry-dark-original.png)・[操作箇所](screenshots/guide-images/100-notice-retry-dark-marked.png)
- 画面：[UI-061：通知の取得に失敗したとき、未確認を0件と表示せず、再取得する操作を案内する。](screenshots/100-notice-retry.png)
- 画面：[UI-061：通知を開くだけで未読と要対応を別々に確認できる。](screenshots/notices-auto-count.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`[notice-unavailable-count]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`[notice-count-status]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`await page.getByText(/^未読 [0-9]+件　要対応 [0-9]+件$/).and(page.locator("#notice-count")).waitFor()`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-062
同じ本人の別タブに既読を反映し、要対応と別利用者の未読・閲覧範囲を変えない。

受入テスト：`tests/architecture/test_portal.py::test_notice_tabs_share_receipts_only_for_same_reader`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 公開通知 | 二つのタブで既読の反映を確認する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_notice_tabs_share_receipts_only_for_same_reader-d296563fd7.md)）
- ガイド：閲覧する人／公開通知：同じ利用者の別タブで通知を既読にしても、未対応の申請は要対応として残ります。「対応する」を押して対象のタスクを確認します。（109-notice-tab-read）
  - light：[実画面](screenshots/guide-images/109-notice-tab-read-light-original.png)・[操作箇所](screenshots/guide-images/109-notice-tab-read-light-marked.png)
  - dark：[実画面](screenshots/guide-images/109-notice-tab-read-dark-original.png)・[操作箇所](screenshots/guide-images/109-notice-tab-read-dark-marked.png)
- 画面：[UI-062：同じ利用者が別タブに戻っても既読が反映され、要対応は残る。](screenshots/109-notice-tab-read.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/notice_tabs109.cjs`、`[notice-tab-hides-stale]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/notice_tabs109.cjs`、`[notice-tab-refetch]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/notice_tabs109.cjs`、`[notice-tab-same-user]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/notice_tabs109.cjs`、`[notice-tab-other-user]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-063
招待の形式を送信前に検査し、中止や形式違反では送信せず、失敗後は同じ入力で一度だけ再試行できる。

受入テスト：`tests/architecture/test_portal.py::test_invitation_input_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 組織 | 招待の入力を修正する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_invitation_input_contract-e4fd32b61f.md)）
- ガイド：管理者／組織：招待に使うメールアドレスの形式などを確認して、「招待を送る」を押します。修正案内が出たら該当欄を直します。保存しない場合は「入力を中止」を押します。（115-invite-invalid）
  - light：[実画面](screenshots/guide-images/115-invite-invalid-light-original.png)・[操作箇所](screenshots/guide-images/115-invite-invalid-light-marked.png)
  - dark：[実画面](screenshots/guide-images/115-invite-invalid-dark-original.png)・[操作箇所](screenshots/guide-images/115-invite-invalid-dark-marked.png)
- 画面：[UI-063：招待のメールアドレス形式の誤りを入力欄で知らせ、修正先にフォーカスを戻す。](screenshots/115-invite-invalid.png)
- 画面：[UI-063：招待の氏名201コードポイントなど上限超過を送信前に知らせ、元の入力を保持する。](screenshots/115-invite-length.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/invitation115.cjs`、`[invite-over-limit-before-request]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/invitation115.cjs`、`[invite-boundary-once]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/invitation115.cjs`、`assert.deepEqual(await result.json(),accepted)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-064
不足した添付はファイル選択を案内し、同じ名前へのあいまいな参照はMarkdownの行で知らせる。

受入テスト：`tests/architecture/test_markdown_intake.py::test_intake_missing_attachment_recovery`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 取り込み時に不足した添付を選択し直す |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_markdown_intake-py--test_intake_missing_attachment_recovery-5b72d2b99a.md)）
- ガイド：執筆する人／編集・承認：Markdownに添付ファイルへのリンクがある場合、不足の添付名を確認してファイル選択欄から追加します。入力済みのMarkdownは維持されます。（100-intake-missing）
  - light：[実画面](screenshots/guide-images/100-intake-missing-light-original.png)・[操作箇所](screenshots/guide-images/100-intake-missing-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-intake-missing-dark-original.png)・[操作箇所](screenshots/guide-images/100-intake-missing-dark-marked.png)
- 画面：[UI-064：Markdownに添付ファイルへのリンクがある場合、不足の添付名を確認してファイル選択欄から追加します。入力済みのMarkdownは維持されます。](screenshots/100-intake-missing.png)
- 追試観測点：工程 `intake`、`tests/e2e/markdown-intake.cjs`、`[intake-missing-cleared]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-065
保存前のプレビューは引継ぎ・取込み・追加から選んだ添付にだけMarkdownのリンクを結び付ける。

受入テスト：`tests/architecture/test_markdown_intake.py::test_intake_preview_attachment_names`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 取り込みのプレビューで添付名を確認する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_markdown_intake-py--test_intake_preview_attachment_names-66cafe770f.md)）
- ガイド：執筆する人／編集・承認：取り込んだ文書の保存前のプレビューを開きます。本文の添付リンクと表を確認します。添付の選択を解除するとリンクが消えますが、本文と表は変わりません。（100-intake-preview）
  - light：[実画面](screenshots/guide-images/100-intake-preview-light-original.png)・[操作箇所](screenshots/guide-images/100-intake-preview-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-intake-preview-dark-original.png)・[操作箇所](screenshots/guide-images/100-intake-preview-dark-marked.png)
- ガイド：執筆する人／編集・承認：取り込んだ添付と追加する添付を選び、保存前のプレビューで本文の両方の添付リンクを確認します。取り込む添付を外すか追加を取り消すと、そのリンクだけが消えます。（100-intake-preview-imported-new）
  - light：[実画面](screenshots/guide-images/100-intake-preview-imported-new-light-original.png)・[操作箇所](screenshots/guide-images/100-intake-preview-imported-new-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-intake-preview-imported-new-dark-original.png)・[操作箇所](screenshots/guide-images/100-intake-preview-imported-new-dark-marked.png)
- ガイド：執筆する人／編集・承認：公開済み文書の編集で引き継ぐ添付と追加する添付を選び、保存前のプレビューでリンクを確認します。下書きを保存しても公開済みの版は変わりません。（100-intake-preview-retained-new）
  - light：[実画面](screenshots/guide-images/100-intake-preview-retained-new-light-original.png)・[操作箇所](screenshots/guide-images/100-intake-preview-retained-new-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-intake-preview-retained-new-dark-original.png)・[操作箇所](screenshots/guide-images/100-intake-preview-retained-new-dark-marked.png)
- 画面：[UI-065：取り込んだ文書の保存前のプレビューを開きます。本文の添付リンクと表を確認します。添付の選択を解除するとリンクが消えますが、本文と表は変わりません。](screenshots/100-intake-preview.png)
- 画面：[UI-065：取り込んだ添付と追加する添付を選び、保存前のプレビューで本文の両方の添付リンクを確認します。取り込む添付を外すか追加を取り消すと、そのリンクだけが消えます。](screenshots/100-intake-preview-imported-new.png)
- 画面：[UI-065：公開済み文書の編集で引き継ぐ添付と追加する添付を選び、保存前のプレビューでリンクを確認します。下書きを保存しても公開済みの版は変わりません。](screenshots/100-intake-preview-retained-new.png)
- 追試観測点：工程 `intake`、`tests/e2e/markdown-intake.cjs`、`[intake-preview-attachment]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `intake`、`tests/e2e/markdown-intake.cjs`、`[intake-preview-link-unselected]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `intake`、`tests/e2e/markdown-intake.cjs`、`[intake-preview-unselected]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `intake`、`tests/e2e/markdown-intake.cjs`、`[intake-preview-body-retained]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `intake`、`tests/e2e/markdown-intake.cjs`、`[intake-preview-no-submit]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `intake`、`tests/e2e/markdown-intake.cjs`、`[intake-two-sources-import-no-write]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `intake`、`tests/e2e/markdown-intake.cjs`、`[intake-two-sources-import-saved]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `intake`、`tests/e2e/markdown-intake.cjs`、`[intake-two-sources-retained-no-write]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `intake`、`tests/e2e/markdown-intake.cjs`、`[intake-two-sources-public-unchanged]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `intake`、`tests/e2e/markdown-intake.cjs`、`[intake-two-sources-retained-saved]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-066
文書の質問で回答待ちと時間切れが操作位置から見え、同じ入力を保って再試行できる。

受入テスト：`tests/architecture/test_portal.py::test_reader_deadline_feedback`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 文書内の質問で期限時の案内を確認する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_reader_deadline_feedback-ebe5d58b8e.md)）
- ガイド：閲覧する人／文書：文書内で質問して応答期限が過ぎた場合、質問欄の近くに案内が表示されます。以前の回答と入力を保ったまま再試行できます。（100-reader-deadline-inline）
  - light：[実画面](screenshots/guide-images/100-reader-deadline-inline-light-original.png)・[操作箇所](screenshots/guide-images/100-reader-deadline-inline-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-reader-deadline-inline-dark-original.png)・[操作箇所](screenshots/guide-images/100-reader-deadline-inline-dark-marked.png)
- 画面：[UI-066：文書内で質問して応答期限が過ぎた場合、質問欄の近くに案内が表示されます。以前の回答と入力を保ったまま再試行できます。](screenshots/100-reader-deadline-inline.png)
- 追試観測点：工程 `demo`、`tests/e2e/flows/reader_panel.cjs`、`[reader-deadline-cleared]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-067
狭い画面の質問パネルで待機と時間切れを読み、閉じても入力と本文の位置を保つ。

受入テスト：`tests/architecture/test_portal.py::test_drawer_deadline_feedback`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 狭い画面の会話欄で期限時の案内を確認する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_drawer_deadline_feedback-713adc0825.md)）
- ガイド：閲覧する人／文書：狭い画面で文書のAIを開いて質問します。応答期限が過ぎた場合は会話欄の案内を確認し、入力と以前の回答を保ったまま再試行します。（100-reader-deadline-drawer）
  - light：[実画面](screenshots/guide-images/100-reader-deadline-drawer-light-original.png)・[操作箇所](screenshots/guide-images/100-reader-deadline-drawer-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-reader-deadline-drawer-dark-original.png)・[操作箇所](screenshots/guide-images/100-reader-deadline-drawer-dark-marked.png)
- 画面：[UI-067：狭い画面で文書のAIを開いて質問します。応答期限が過ぎた場合は会話欄の案内を確認し、入力と以前の回答を保ったまま再試行します。](screenshots/100-reader-deadline-drawer.png)
- 追試観測点：工程 `demo`、`tests/e2e/flows/reader_panel.cjs`、`[reader-drawer-cleared]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-068
周知の対象と内容だけを入力欄に結び付け、必須・文字数はAPI定義に従う。

受入テスト：`tests/architecture/test_portal.py::test_bulletin_inputs_use_the_api_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 公開通知 | 通知の題名と対象を修正する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_bulletin_inputs_use_the_api_contract-f2cadcbb85.md)）
- ガイド：管理者／公開通知：通知の題名は200文字以内で入力し、通知対象と内容を確認します。上限を超えた題名は切り落とさず保持され、修正するまで確認や送信を行いません。（100-bulletin-limit）
  - light：[実画面](screenshots/guide-images/100-bulletin-limit-light-original.png)・[操作箇所](screenshots/guide-images/100-bulletin-limit-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-bulletin-limit-dark-original.png)・[操作箇所](screenshots/guide-images/100-bulletin-limit-dark-marked.png)
- 画面：[UI-068：通知題名の201文字を保持し、上限超過では確認通信を送らない。](screenshots/100-bulletin-limit.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/bulletin115.cjs`、`[bulletin-codepoint-limit]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-069
氏名と表示名だけを更新入力に結び、必須・文字数はAPI定義に従う。

受入テスト：`tests/architecture/test_portal.py::test_profile_inputs_use_the_api_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 組織 | プロフィールの氏名と表示名を修正する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_profile_inputs_use_the_api_contract-a9e41b3940.md)）
- ガイド：閲覧する人／組織：「自分のプロフィールを確認」で氏名・表示名を入力します。200文字を超えた欄を直してから「プロフィールを保存」を押し、開き直して値を確認します。（100-profile-limit）
  - light：[実画面](screenshots/guide-images/100-profile-limit-light-original.png)・[操作箇所](screenshots/guide-images/100-profile-limit-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-profile-limit-dark-original.png)・[操作箇所](screenshots/guide-images/100-profile-limit-dark-marked.png)
- 画面：[UI-069：プロフィールの表示名上限を検査し、不正入力を保持したまま更新通信を送らない。](screenshots/100-profile-limit.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/profile_input115.cjs`、`[profile-oversize-no-update]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-070
回答時だけ本文を必須とし、回答の文字数をAPI定義から取り出す。

受入テスト：`tests/architecture/test_portal.py::test_inquiry_answer_uses_conditional_api_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 操作履歴 | 問い合わせ回答を入力・修正する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_inquiry_answer_uses_conditional_api_contract-e17726ee6f.md)）
- ガイド：管理者／操作履歴：問い合わせの回答本文は200文字以内で入力します。未入力や上限超過の入力を修正して「回答を送る」を押します。受付が確定するまで同じ回答を重複送信しません。（100-inquiry-limit）
  - light：[実画面](screenshots/guide-images/100-inquiry-limit-light-original.png)・[操作箇所](screenshots/guide-images/100-inquiry-limit-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-inquiry-limit-dark-original.png)・[操作箇所](screenshots/guide-images/100-inquiry-limit-dark-marked.png)
- 画面：[UI-070：問い合わせの回答上限を超えた入力を保持し、送信・通知を増やさない。](screenshots/100-inquiry-limit.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/inquiry_reply108.cjs`、`[inquiry-answer-notice-before-commit]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-071
改訂理由を任意とし、下書きと改訂申請の共通の長さに従う。

受入テスト：`tests/architecture/test_portal.py::test_revision_reason_uses_optional_api_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 改訂理由を入力する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_revision_reason_uses_optional_api_contract-aeaf2186e7.md)）
- ガイド：執筆する人／編集・承認：改訂理由は200文字以内で入力します。超過すると修正が必要な欄を示して保存を止めます。理由を直すと下書きを保存できます。（100-revision-reason-limit）
  - light：[実画面](screenshots/guide-images/100-revision-reason-limit-light-original.png)・[操作箇所](screenshots/guide-images/100-revision-reason-limit-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-revision-reason-limit-dark-original.png)・[操作箇所](screenshots/guide-images/100-revision-reason-limit-dark-marked.png)
- 画面：[UI-071：改訂理由は200文字以内で入力します。超過すると修正が必要な欄を示して保存を止めます。理由を直すと下書きを保存できます。](screenshots/100-revision-reason-limit.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/draft_feedback145.cjs`、`[draft-reason-long-no-write]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/draft_feedback145.cjs`、`assert.equal(stored.reason,intended)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/draft_feedback145.cjs`、`assert.equal(await reason.inputValue(),intended||"")`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/draft_feedback145.cjs`、`assert.deepEqual((await api(resource+"/personal-draft",200,{token})).draft,stored)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-072
管理者が新規属性のキーを切り詰めずに検証し、編集では既存キーの公開範囲を更新できる。

受入テスト：`tests/architecture/test_portal.py::test_metadata_inputs_use_the_api_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | メタデータ・承認設定 | メタデータの項目キーと公開範囲を修正する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_metadata_inputs_use_the_api_contract-769cb3c5df.md)）
- ガイド：管理者／メタデータ・承認設定：メタデータの項目キーは画面に案内する形式と長さに従います。違反した項目キーと公開範囲を確認し、修正して「項目を保存」を押します。（100-metadata-key-limit）
  - light：[実画面](screenshots/guide-images/100-metadata-key-limit-light-original.png)・[操作箇所](screenshots/guide-images/100-metadata-key-limit-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-metadata-key-limit-dark-original.png)・[操作箇所](screenshots/guide-images/100-metadata-key-limit-dark-marked.png)
- 画面：[UI-072：項目キーの形式・長さに違反すると送信せず、公開範囲の選択を維持する。](screenshots/100-metadata-key-limit.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`[metadata-key-before-request]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-073
執筆者は所属先と承認順を指定でき、作成を拒否されても入力を保ってやり直せる。

受入テスト：`tests/architecture/test_portal.py::test_document_creation_requires_member_project`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 所属プロジェクトと承認順を選んで執筆を始める |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_document_creation_requires_member_project-00ec96a63e.md)）
- ガイド：執筆する人／編集・承認：文書作成時は所属するプロジェクトを選び、承認経路を32段以内にします。指定が不正な場合はファイルや入力を保持して修正し、「取り込んで編集」を押します。（100-document-create-guard）
  - light：[実画面](screenshots/guide-images/100-document-create-guard-light-original.png)・[操作箇所](screenshots/guide-images/100-document-create-guard-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-document-create-guard-dark-original.png)・[操作箇所](screenshots/guide-images/100-document-create-guard-dark-marked.png)
- 画面：[UI-073：新規文書の閲覧承認順超過を拒否し、取込ファイルと所属先を保持する。](screenshots/100-document-create-guard.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/document_guard115.cjs`、`[document-guard-no-write]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-074
規程の提案では未保存の入力を確認し、破棄するまでは入力を保ち、破棄しても送信しない。

受入テスト：`tests/architecture/test_portal.py::test_rule_proposal_can_discard_without_submitting`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 承認する人 | レビュー | 規程の未保存の提案を破棄する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_rule_proposal_can_discard_without_submitting-8272d54c19.md)）
- ガイド：承認する人／レビュー：未保存の規程の入力を中止するときは、破棄するか編集を続けるかを選びます。編集を続けると入力が残り、破棄を選ぶと保存せず一覧へ戻ります。（100-rule-discard）
  - light：[実画面](screenshots/guide-images/100-rule-discard-light-original.png)・[操作箇所](screenshots/guide-images/100-rule-discard-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-rule-discard-dark-original.png)・[操作箇所](screenshots/guide-images/100-rule-discard-dark-marked.png)
- 画面：[UI-074：未保存の規程提案の中止を取り消すと、入力を保持し更新しない。](screenshots/100-rule-discard.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`[rule-cancel-no-mutation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-075
規程の観点が件数・1行の上限を超えるか重複するとき、修正欄を示し、送信せず入力を保つ。

受入テスト：`tests/architecture/test_portal.py::test_rule_checks_follow_list_size_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 承認する人 | レビュー | 規程の観点の個数を修正する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_rule_checks_follow_list_size_contract-bfd84206e9.md)）
- ガイド：承認する人／レビュー：レビュー規程の観点を入力し、重複や上限の案内が出たら修正します。入力した観点を見直してから「承認を依頼」を押します。（115-rule-checks-duplicate）
  - light：[実画面](screenshots/guide-images/115-rule-checks-duplicate-light-original.png)・[操作箇所](screenshots/guide-images/115-rule-checks-duplicate-light-marked.png)
  - dark：[実画面](screenshots/guide-images/115-rule-checks-duplicate-dark-original.png)・[操作箇所](screenshots/guide-images/115-rule-checks-duplicate-dark-marked.png)
- 画面：[UI-075：空白を除いた規程の観点に重複があると入力を保持して修正を案内する。](screenshots/115-rule-checks-duplicate.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`[rule-limit-no-mutation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`[rule-item-length-no-mutation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`[rule-duplicate-no-mutation]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`await row().waitFor()`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-076
管理者が項目名を直す間、入力と公開範囲を保ち、修正前は送信しない。

受入テスト：`tests/architecture/test_portal.py::test_metadata_label_keeps_over_limit_value_for_correction`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | メタデータ・承認設定 | 項目名を修正する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_metadata_label_keeps_over_limit_value_for_correction-2342c3d448.md)）
- ガイド：管理者／メタデータ・承認設定：メタデータの項目名は200文字以内にします。上限違反でも項目名、項目キー、公開範囲を保持するので、項目名を修正して保存します。（100-metadata-label-limit）
  - light：[実画面](screenshots/guide-images/100-metadata-label-limit-light-original.png)・[操作箇所](screenshots/guide-images/100-metadata-label-limit-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-metadata-label-limit-dark-original.png)・[操作箇所](screenshots/guide-images/100-metadata-label-limit-dark-marked.png)
- 画面：[UI-076：項目名201文字と他欄の値を維持し、無効な保存を拒否する。](screenshots/100-metadata-label-limit.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`[metadata-label-before-request]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-077
管理者が承認順を修正する間は入力を保ち、修正前は送信せず、保存の連続操作でも一度だけ反映する。

受入テスト：`tests/architecture/test_portal.py::test_approval_policy_orders_use_the_route_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | メタデータ・承認設定 | 全体の承認順を修正する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_approval_policy_orders_use_the_route_contract-ce59d231d0.md)）
- ガイド：管理者／メタデータ・承認設定：全体の承認経路の公開順・閲覧順を1行に1段、32段以内で入力します。超過した順序を修正して「全体の経路を保存」を押します。（100-policy-order-limit）
  - light：[実画面](screenshots/guide-images/100-policy-order-limit-light-original.png)・[操作箇所](screenshots/guide-images/100-policy-order-limit-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-policy-order-limit-dark-original.png)・[操作箇所](screenshots/guide-images/100-policy-order-limit-dark-marked.png)
- 画面：[UI-077：全体公開順の33段を保持し、閲覧順を変えず保存しない。](screenshots/100-policy-order-limit.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`[policy-limit-no-write]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-078
差戻し理由の上限はVoteから読み、承認では理由の入力を要求しない。

受入テスト：`tests/architecture/test_portal.py::test_review_return_uses_vote_reason_length`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 承認する人 | 編集・承認 | 公開版の差戻し理由を修正する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_review_return_uses_vote_reason_length-27aa115655.md)）
- ガイド：承認する人／編集・承認：公開申請を差し戻すときは理由を200文字以内で入力します。超過した入力は修正できるよう保持されます。承認するときに理由の入力は不要です。（145-return-reason-limit-1280）
  - light：[実画面](screenshots/guide-images/145-return-reason-limit-1280-light-original.png)・[操作箇所](screenshots/guide-images/145-return-reason-limit-1280-light-marked.png)
  - dark：[実画面](screenshots/guide-images/145-return-reason-limit-1280-dark-original.png)・[操作箇所](screenshots/guide-images/145-return-reason-limit-1280-dark-marked.png)
- 画面：[UI-078：公開差戻し（1280px）。文字数の上限を超えた理由を残し、送信せず入力欄に戻す。](screenshots/145-return-reason-limit-1280.png)
- 画面：[UI-078：公開差戻し（390px）。文字数の上限を超えた理由を残し、送信せず入力欄に戻す。](screenshots/145-return-reason-limit-390.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/review_diff145.cjs`、`[review-return-reason-before-request]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/review_diff145.cjs`、`[return-reason-retained]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/review_diff145.cjs`、`[return-reason-retry-once]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/review_diff145.cjs`、`assert.deepEqual(stillPublished.sections,first)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-079
閲覧差戻し理由は任意のまま、文字数はAccessVoteの定義に従う。

受入テスト：`tests/architecture/test_portal.py::test_access_return_reason_uses_optional_api_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 承認する人 | 閲覧申請 | 閲覧差戻し理由を入力する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_access_return_reason_uses_optional_api_contract-835d2651db.md)）
- ガイド：承認する人／閲覧申請：「閲覧を差し戻す」ときの理由は任意で、入力する場合は200文字以内です。長すぎる理由は保持したまま修正を求め、修正した一度の判断だけを送ります。（100-access-return-limit）
  - light：[実画面](screenshots/guide-images/100-access-return-limit-light-original.png)・[操作箇所](screenshots/guide-images/100-access-return-limit-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-access-return-limit-dark-original.png)・[操作箇所](screenshots/guide-images/100-access-return-limit-dark-marked.png)
- 画面：[UI-079：閲覧差戻し理由の201文字超過を拒否し、元の承認状態を維持する。](screenshots/100-access-return-limit.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/access_stages116.cjs`、`[access-return-reason-before-request]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-080
公開文書への質問が上限を超えたら入力を保って送信せず、修正した質問だけを一度送る。

受入テスト：`tests/architecture/test_portal.py::test_public_question_preserves_over_limit_input`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 質問 | 公開文書への質問を修正する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_public_question_preserves_over_limit_input-1752c7c1a8.md)）
- ガイド：閲覧する人／質問：公開文書への質問を200文字以内で入力します。上限を超えたら質問を切り落とさず修正を促すので、直して「根拠を調べる」を押します。（100-public-question-limit）
  - light：[実画面](screenshots/guide-images/100-public-question-limit-light-original.png)・[操作箇所](screenshots/guide-images/100-public-question-limit-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-public-question-limit-dark-original.png)・[操作箇所](screenshots/guide-images/100-public-question-limit-dark-marked.png)
- 画面：[UI-080：公開文書への質問201文字を保持し、修正前に回答APIを呼ばない。](screenshots/100-public-question-limit.png)
- 追試観測点：工程 `portal`、`tests/e2e/portal.cjs`、`[question-before-request]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-081
文書内の質問が上限を超えたら入力と会話を保持し、修正後は同じ文書に一度だけ質問する。

受入テスト：`tests/architecture/test_portal.py::test_document_question_preserves_over_limit_input`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 文書内の質問を修正する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_document_question_preserves_over_limit_input-0959bbed3a.md)）
- ガイド：閲覧する人／文書：文書内で質問するときも200文字以内です。超過した入力を修正して「質問する」を押します。失敗時も同じ文書と以前の回答を保持します。（100-reader-question-limit）
  - light：[実画面](screenshots/guide-images/100-reader-question-limit-light-original.png)・[操作箇所](screenshots/guide-images/100-reader-question-limit-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-reader-question-limit-dark-original.png)・[操作箇所](screenshots/guide-images/100-reader-question-limit-dark-marked.png)
- 画面：[UI-081：文書内質問の上限超過時に通信せず、同じ文書と会話履歴を保持する。](screenshots/100-reader-question-limit.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/reader_anchor145.cjs`、`[reader-question-before-request]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-082
保存前の組織編集を破棄するか確認し、中止しても更新せず一覧から元の値を開ける。

受入テスト：`tests/architecture/test_portal.py::test_group_cancel_preserves_saved_settings`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 組織 | 編集を中止して保存済みの値を開く |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_group_cancel_preserves_saved_settings-6f9371586f.md)）
- ガイド：管理者／組織：組織を編集中に中止を選ぶと、未保存の変更を破棄するか編集を続けるかを確認します。破棄後に開き直すと以前の保存値が表示されます。（100-group-cancel）
  - light：[実画面](screenshots/guide-images/100-group-cancel-light-original.png)・[操作箇所](screenshots/guide-images/100-group-cancel-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-group-cancel-dark-original.png)・[操作箇所](screenshots/guide-images/100-group-cancel-dark-marked.png)
- 画面：[UI-082：組織の編集を破棄して開き直し、保存済みの名称と更新0件を確認する。](screenshots/100-group-cancel.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/group115.cjs`、`[group-cancel-avoids-writes]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-083
個人下書きの本文が上限を超えたら入力を保って通信せず、修正後は一度だけ保存する。

受入テスト：`tests/architecture/test_portal.py::test_personal_draft_body_bytes_before_request`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 個人下書きの本文を修正して保存する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_portal-py--test_personal_draft_body_bytes_before_request-2c36626a51.md)）
- ガイド：執筆する人／編集・承認：個人下書きの本文はUTF-8で50 KB以内です。超過すると本文、文書名、改訂理由を保持して修正を促します。直して「下書きを保存」を押します。（100-personal-draft-byte-limit）
  - light：[実画面](screenshots/guide-images/100-personal-draft-byte-limit-light-original.png)・[操作箇所](screenshots/guide-images/100-personal-draft-byte-limit-light-marked.png)
  - dark：[実画面](screenshots/guide-images/100-personal-draft-byte-limit-dark-original.png)・[操作箇所](screenshots/guide-images/100-personal-draft-byte-limit-dark-marked.png)
- 画面：[UI-083：個人下書きの本文バイト上限違反を拒否し、他欄を維持する。](screenshots/100-personal-draft-byte-limit.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/publication_control110.cjs`、`[personal-draft-before-request]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-084
2つの検索欄は空欄のまま使え、200文字を超えた入力は保持して通信せず、取得失敗の後も一覧位置を保って再試行できる。

受入テスト：`tests/architecture/test_search_inputs.py::test_search_input_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 文書一覧・ヘッダーの検索語を修正する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_search_inputs-py--test_search_input_contract-572f060a5a.md)）
- ガイド：閲覧する人／文書：上部の検索欄も200文字以内です。超過した場合は表示された案内に従い語句を直します。変換を確定してから候補を選びます。（115-header-search-invalid）
  - light：[実画面](screenshots/guide-images/115-header-search-invalid-light-original.png)・[操作箇所](screenshots/guide-images/115-header-search-invalid-light-marked.png)
  - dark：[実画面](screenshots/guide-images/115-header-search-invalid-dark-original.png)・[操作箇所](screenshots/guide-images/115-header-search-invalid-dark-marked.png)
- ガイド：閲覧する人／文書：文書一覧の検索欄は空欄でも利用できます。200文字を超える語句は入力を保ったまま修正を促すので、200文字以内に直して「検索」を押します。（115-list-search-invalid）
  - light：[実画面](screenshots/guide-images/115-list-search-invalid-light-original.png)・[操作箇所](screenshots/guide-images/115-list-search-invalid-light-marked.png)
  - dark：[実画面](screenshots/guide-images/115-list-search-invalid-dark-original.png)・[操作箇所](screenshots/guide-images/115-list-search-invalid-dark-marked.png)
- 画面：[UI-084：ヘッダー検索にも同じ上限を示し、入力を切り詰めない。](screenshots/115-header-search-invalid.png)
- 画面：[UI-084：検索語が200文字を超える場合は入力を保持し、修正欄と上限を示す。](screenshots/115-list-search-invalid.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/search_input115.cjs`、`[list-search-before-request]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-085
適合・不適合を選んだ観点だけ出典と引用を必須にし、未入力や1500文字超過の引用を送信しない。

受入テスト：`tests/architecture/test_review_inputs.py::test_review_fact_conditional_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 承認する人 | レビュー | 規程の判定に必要な引用を修正する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_review_inputs-py--test_review_fact_conditional_contract-38e2c53ee0.md)）
- ガイド：承認する人／レビュー：観点ごとに適合・不適合を判断するときは出典と引用を入力します。引用が1500文字を超えたら修正し、「判定を確定」を押します。未判断にした観点は出典や引用が必須ではありません。（115-review-quote-invalid）
  - light：[実画面](screenshots/guide-images/115-review-quote-invalid-light-original.png)・[操作箇所](screenshots/guide-images/115-review-quote-invalid-light-marked.png)
  - dark：[実画面](screenshots/guide-images/115-review-quote-invalid-dark-original.png)・[操作箇所](screenshots/guide-images/115-review-quote-invalid-dark-marked.png)
- 画面：[UI-085：上限を超える引用は保持して修正箇所を示し、判定を送信しない。](screenshots/115-review-quote-invalid.png)
- 画面：[UI-085：適合・不適合時は根拠となる節と原文の引用が必須になる。](screenshots/115-review-required.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`[fact-over-limit-before-request]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-086
閲覧先・承認省略・文書メタデータの上限を選択前に保ち、新規・変更・下書きで訂正後だけ反映する。

受入テスト：`tests/architecture/test_collection_inputs.py::test_collection_input_limits`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 閲覧先・承認省略・メタデータの選択を修正する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_collection_inputs-py--test_collection_input_limits-1d706304fe.md)）
- ガイド：執筆する人／編集・承認：承認を省略する所属・役職の選択も32件以内です。選択上限の案内が出たら必要なものに絞り、修正した選択だけを保存します。（115-selection-auto-values）
  - light：[実画面](screenshots/guide-images/115-selection-auto-values-light-original.png)・[操作箇所](screenshots/guide-images/115-selection-auto-values-light-marked.png)
  - dark：[実画面](screenshots/guide-images/115-selection-auto-values-dark-original.png)・[操作箇所](screenshots/guide-images/115-selection-auto-values-dark-marked.png)
- ガイド：執筆する人／編集・承認：文書メタデータの選択は32件以内です。上限を超えた選択は送信されないので、修正してから下書きなどの保存操作を行います。（115-selection-metadata）
  - light：[実画面](screenshots/guide-images/115-selection-metadata-light-original.png)・[操作箇所](screenshots/guide-images/115-selection-metadata-light-marked.png)
  - dark：[実画面](screenshots/guide-images/115-selection-metadata-dark-original.png)・[操作箇所](screenshots/guide-images/115-selection-metadata-dark-marked.png)
- ガイド：執筆する人／編集・承認：執筆を始める前に閲覧先を選びます。32件を超えている場合は選択が残るので、32件以内に直して「執筆を始める」を押します。（115-selection-viewers）
  - light：[実画面](screenshots/guide-images/115-selection-viewers-light-original.png)・[操作箇所](screenshots/guide-images/115-selection-viewers-light-marked.png)
  - dark：[実画面](screenshots/guide-images/115-selection-viewers-dark-original.png)・[操作箇所](screenshots/guide-images/115-selection-viewers-dark-marked.png)
- 画面：[UI-086：閲覧承認を省略する所属・役職の選択上限を同様に検査する。](screenshots/115-selection-auto-values.png)
- 画面：[UI-086：既存組織の承認省略先33件を保存せず保持する。](screenshots/115-selection-group-auto.png)
- 画面：[UI-086：既存組織の閲覧範囲33件を保存せず保持する。](screenshots/115-selection-group-viewers.png)
- 画面：[UI-086：文書メタデータの上限を超える選択は下書きや公開申請を送信しない。](screenshots/115-selection-metadata.png)
- 画面：[UI-086：全体承認経路で承認省略先33件を保存せず保持する。](screenshots/115-selection-policy.png)
- 画面：[UI-086：閲覧先の選択上限を超えると選択を保持して修正先と上限を示す。](screenshots/115-selection-viewers.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/collection_limits115.cjs`、`[selection-count-no-write]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-087
公開用の節・本文と共通添付の上限を保存前に照合し、節構造の未完成な個人下書きは保存できる。

受入テスト：`tests/architecture/test_editor_limits.py::test_direct_editor_input_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 公開用の節・本文・添付上限の入力を訂正する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_editor_limits-py--test_direct_editor_input_contract-a1c7a64c1f.md)）
- ガイド：執筆する人／編集・承認：公開する本文の節数・各節の文字数・総バイト数を確認します。超過した項目は入力を保持して案内するので、訂正してから公開します。（115-editor-section-invalid）
  - light：[実画面](screenshots/guide-images/115-editor-section-invalid-light-original.png)・[操作箇所](screenshots/guide-images/115-editor-section-invalid-light-marked.png)
  - dark：[実画面](screenshots/guide-images/115-editor-section-invalid-dark-original.png)・[操作箇所](screenshots/guide-images/115-editor-section-invalid-dark-marked.png)
- ガイド：執筆する人／編集・承認：添付の個数・ファイル名・1件と全体の容量を確認し、上限違反や重複があればファイル選択を訂正します。訂正前には下書きも公開版も更新しません。（115-editor-file-invalid）
  - light：[実画面](screenshots/guide-images/115-editor-file-invalid-light-original.png)・[操作箇所](screenshots/guide-images/115-editor-file-invalid-light-marked.png)
  - dark：[実画面](screenshots/guide-images/115-editor-file-invalid-dark-original.png)・[操作箇所](screenshots/guide-images/115-editor-file-invalid-dark-marked.png)
- 画面：[UI-087：カバーの容量上限に合わない選択を保持して送信しない。](screenshots/115-editor-cover-invalid.png)
- 画面：[UI-087：添付名と容量の条件に合わない選択を保持して修正箇所を示す。](screenshots/115-editor-file-invalid.png)
- 画面：[UI-087：公開する本文の節と総バイト数を照合し、保存せずに修正箇所を示す。](screenshots/115-editor-section-invalid.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_limits115.cjs`、`[editor-section-before-request]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_limits115.cjs`、`[editor-file-before-publication]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_limits115.cjs`、`[editor-file-before-draft]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_limits115.cjs`、`[editor-cover-before-request]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/editor_limits115.cjs`、`assert.deepEqual(result.attachments,[attachment.name])`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-088
任意の期間・要求IDを狭めずに検証し、訂正後は実際の集計・出力を行う。

受入テスト：`tests/architecture/test_dashboard_inputs.py::test_dashboard_input_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 監査担当 | 閲覧状況 | 期間と要求IDを訂正し集計・監査出力する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_dashboard_inputs-py--test_dashboard_input_contract-7d398070a1.md)）
- ガイド：監査担当／閲覧状況：閲覧の集計期間は開始日以前に終了しないよう入力します。終了日を訂正するまで集計や監査の出力は送信されません。（115-dashboard-period-invalid）
  - light：[実画面](screenshots/guide-images/115-dashboard-period-invalid-light-original.png)・[操作箇所](screenshots/guide-images/115-dashboard-period-invalid-light-marked.png)
  - dark：[実画面](screenshots/guide-images/115-dashboard-period-invalid-dark-original.png)・[操作箇所](screenshots/guide-images/115-dashboard-period-invalid-dark-marked.png)
- ガイド：監査担当／閲覧状況：監査の要求IDはUUID形式で入力します。形式を直すまでは文書や操作、期間の入力を保持したまま検索・出力を停止します。（115-dashboard-trace-invalid）
  - light：[実画面](screenshots/guide-images/115-dashboard-trace-invalid-light-original.png)・[操作箇所](screenshots/guide-images/115-dashboard-trace-invalid-light-marked.png)
  - dark：[実画面](screenshots/guide-images/115-dashboard-trace-invalid-dark-original.png)・[操作箇所](screenshots/guide-images/115-dashboard-trace-invalid-dark-marked.png)
- 画面：[UI-088：集計・閲覧明細・監査出力の逆転した期間を送信せず修正箇所を示す。](screenshots/115-dashboard-period-invalid.png)
- 画面：[UI-088：形式に合わない要求IDと併用する絞り込み条件を保持して出力しない。](screenshots/115-dashboard-trace-invalid.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/dashboard_inputs115.cjs`、`[dashboard-audit-period-before-request]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/dashboard_inputs115.cjs`、`[dashboard-trace-before-request]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/dashboard_inputs115.cjs`、`[dashboard-corrected-requests]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-089
種別と管理権限に一致する候補だけを表示し、非管理者は自分をリーダーに含める。

受入テスト：`tests/architecture/test_organization_inputs.py::test_organization_input_contract`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 管理者 | 組織 | 種別と権限別の上位組織を選ぶ |
| 執筆する人 | 組織 | 自分をリーダーから外せないことを確認する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_organization_inputs-py--test_organization_input_contract-039e146fad.md)）
- ガイド：管理者／組織：組織の種別を選ぶと、有効な上位組織だけが表示されます。種別を変更すると一致しない親が解除されるので選び直します。（115-org-parent）
  - light：[実画面](screenshots/guide-images/115-org-parent-light-original.png)・[操作箇所](screenshots/guide-images/115-org-parent-light-marked.png)
  - dark：[実画面](screenshots/guide-images/115-org-parent-dark-original.png)・[操作箇所](screenshots/guide-images/115-org-parent-dark-marked.png)
- 画面：[UI-089：既存の組織の種別と上位組織を保存値として変更不可にする。](screenshots/115-org-immutable.png)
- 画面：[UI-089：非管理者が自分をリーダーから外すと修正箇所を表示し送信しない。](screenshots/115-org-leader.png)
- 画面：[UI-089：種別に合わない上位組織を解除し、選択できる親だけを表示する。](screenshots/115-org-parent.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/organization_inputs115.cjs`、`[org-parent-immutable]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/organization_inputs115.cjs`、`[org-self-leader-before-request]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/organization_inputs115.cjs`、`[org-existing-self-leader-corrected]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-091
規程判定の不一致引用や存在しない判定IDを送信したとき、原因を案内し入力を保持して修正する。

受入テスト：`tests/architecture/test_review_inputs.py::test_review_error_input_retention`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 承認する人 | レビュー | 誤った引用・判定IDを訂正する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_review_inputs-py--test_review_error_input_retention-5ce7a5e5b8.md)）
- ガイド：承認する人／レビュー：規程判定で引用が原文に一致せず拒否された場合、選択した節、引用、判定を残して訂正できます。（115-review-rejected）
  - light：[実画面](screenshots/guide-images/115-review-rejected-light-original.png)・[操作箇所](screenshots/guide-images/115-review-rejected-light-marked.png)
  - dark：[実画面](screenshots/guide-images/115-review-rejected-dark-original.png)・[操作箇所](screenshots/guide-images/115-review-rejected-dark-marked.png)
- ガイド：承認する人／レビュー：存在しないレビューIDで過去の判定の再現に失敗した場合、IDを訂正して再実行できます。（115-replay-rejected）
  - light：[実画面](screenshots/guide-images/115-replay-rejected-light-original.png)・[操作箇所](screenshots/guide-images/115-replay-rejected-light-marked.png)
  - dark：[実画面](screenshots/guide-images/115-replay-rejected-dark-original.png)・[操作箇所](screenshots/guide-images/115-replay-rejected-dark-marked.png)
- 画面：[UI-091：存在しない判定IDの取得が拒否された後もIDを保持し修正できる。](screenshots/115-replay-rejected.png)
- 画面：[UI-091：引用が実際の節に一致せず、サーバーで拒否された後も参照節・引用・判定を保持する。](screenshots/115-review-rejected.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`[fact-backend-rejected]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`[fact-backend-input-retained]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`[replay-backend-input-retained]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`[replay-corrected-once]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/rule_review.cjs`、`assert.equal(await proof.innerText(),initialProof)`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-092
規程名201文字は送信せず、規程提案・属性更新の失敗後も入力を保持する。

受入テスト：`tests/architecture/test_form_retry.py::test_form_retry_preserves_input`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | レビュー | 規程名の超過・提案失敗後に訂正する |
| 管理者 | メタデータ・承認設定 | 属性名の更新失敗後に入力を訂正する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_form_retry-py--test_form_retry_preserves_input-6bafab3d25.md)）
- ガイド：執筆する人／レビュー：規程名は200文字以内です。上限を超えた場合や提案が一時的に失敗した場合も入力した観点を保持し、直してから再試行します。（115-rule-title-invalid）
  - light：[実画面](screenshots/guide-images/115-rule-title-invalid-light-original.png)・[操作箇所](screenshots/guide-images/115-rule-title-invalid-light-marked.png)
  - dark：[実画面](screenshots/guide-images/115-rule-title-invalid-dark-original.png)・[操作箇所](screenshots/guide-images/115-rule-title-invalid-dark-marked.png)
- ガイド：管理者／メタデータ・承認設定：属性定義の更新が一時的に失敗したときは属性名と公開範囲の入力を保持します。案内を確認して再試行します。（115-metadata-retry）
  - light：[実画面](screenshots/guide-images/115-metadata-retry-light-original.png)・[操作箇所](screenshots/guide-images/115-metadata-retry-light-marked.png)
  - dark：[実画面](screenshots/guide-images/115-metadata-retry-dark-original.png)・[操作箇所](screenshots/guide-images/115-metadata-retry-dark-marked.png)
- 画面：[UI-092：属性定義の更新失敗後も名称・公開範囲の入力を保持する。](screenshots/115-metadata-retry.png)
- 画面：[UI-092：規程名201コードポイントを入力のまま保持し送信前に案内する。](screenshots/115-rule-title-invalid.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/form_retry115.cjs`、`[rule-proposal-retry-once]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/form_retry115.cjs`、`[metadata-error-input-retained]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/form_retry115.cjs`、`[metadata-cancel-no-write]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/form_retry115.cjs`、`[metadata-corrected-once]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/form_retry115.cjs`、`[metadata-conflict-current]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-093
認可・公開版の不一致で拒否された根拠は表示を消し、入力を残して現在の候補を取得する。

受入テスト：`tests/architecture/test_review_inputs.py::test_review_authority_loss_removes_proof`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 承認する人 | レビュー | 認可・版の失効後に古い根拠を除き再取得する |
- 受入テスト結果：合格（[実測1](items/tests-architecture-test_review_inputs-py--test_review_authority_loss_removes_proof-4bb4740513.md)）
- ガイド：承認する人／レビュー：判定に使った公開版が変更された場合は、古い根拠が消えます。引用と判定を保持したまま現在の根拠を取り直して訂正できます。（115-review-old-source-denied）
  - light：[実画面](screenshots/guide-images/115-review-old-source-denied-light-original.png)・[操作箇所](screenshots/guide-images/115-review-old-source-denied-light-marked.png)
  - dark：[実画面](screenshots/guide-images/115-review-old-source-denied-dark-original.png)・[操作箇所](screenshots/guide-images/115-review-old-source-denied-dark-marked.png)
- ガイド：承認する人／レビュー：根拠の閲覧権を失った場合は過去の判定の内容を表示しません。要求した判定IDは保持されます。（115-review-rights-denied）
  - light：[実画面](screenshots/guide-images/115-review-rights-denied-light-original.png)・[操作箇所](screenshots/guide-images/115-review-rights-denied-light-marked.png)
  - dark：[実画面](screenshots/guide-images/115-review-rights-denied-dark-original.png)・[操作箇所](screenshots/guide-images/115-review-rights-denied-dark-marked.png)
- 画面：[UI-093：公開版不一致による拒否後に古い根拠候補を消し、入力した引用・判定を保持する。](screenshots/115-review-old-source-denied.png)
- 画面：[UI-093：根拠閲覧権を失った判定は再現できず、古い結果を消して要求したIDを保持する。](screenshots/115-review-rights-denied.png)
- 追試観測点：工程 `portal`、`tests/e2e/flows/review_authority115.cjs`、`[review-old-source-denied]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/review_authority115.cjs`、`[review-denied-source-removed]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/review_authority115.cjs`、`[replay-rights-loss-denied]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/review_authority115.cjs`、`[replay-denied-proof-removed]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））
- 追試観測点：工程 `portal`、`tests/e2e/flows/review_authority115.cjs`、`[review-rights-loss-filtered]`（全実行範囲あり・実行範囲記録あり（実行範囲。検査式の結果ではない））

### UI-187
選択した表だけを変換し、列揃え、文字列001・式に見える文字、強調、空欄とエスケープを保つ。

受入テスト：`tests/test_native_table_editor.py::test_native_table_conversion`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 選択した表をネイティブ表計算に変換する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_table_editor-py--test_native_table_conversion-d40a2257be.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-187)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-188
表の移動・複製・削除は個別のIDを操作し、複製した表の編集が元表に影響しない。

受入テスト：`tests/test_native_table_editor.py::test_native_table_placement_operations`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 表を移動・複製・削除する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_table_editor-py--test_native_table_placement_operations-e452043eba.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-188)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-189
コードブロック・壊れた表・異文書・不明な参照と表名・行列の範囲外入力を拒否する。

受入テスト：`tests/test_native_table_editor.py::test_native_table_conversion_guards`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 不正な表や参照を変換できないことを確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_table_editor-py--test_native_table_conversion_guards-3c555f6a30.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-189)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-190
数式は表示値としてMarkdownに書き出し、ネイティブ表のデータは変更しない。

受入テスト：`tests/test_native_table_editor.py::test_native_table_export_preserves_original`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | ネイティブ表をMarkdownへ書き出す |
- 受入テスト結果：合格（[実測1](items/tests-test_native_table_editor-py--test_native_table_export_preserves_original-d5f8371bc0.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-190)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-191
選択範囲を拡張し、文字列と数値の入力境界・型を維持し、消去を元に戻せる。

受入テスト：`tests/test_native_grid.py::test_native_grid_selection_and_values`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 表のセル選択・値編集・消去・元に戻す |
- 受入テスト結果：合格（[実測1](items/tests-test_native_grid-py--test_native_grid_selection_and_values-0607bb77ba.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-191)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-192
行列を挿入・移動・削除し、値と寸法・固定の正当な境界を維持する。

受入テスト：`tests/test_native_grid.py::test_native_grid_axis_and_dimensions`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 行・列と固定・寸法を操作する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_grid-py--test_native_grid_axis_and_dimensions-6202614d8f.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-192)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-193
未対応の数式や結合がある行列を壊さず、旧形式と追加表示属性を厳格に検証する。

受入テスト：`tests/test_native_grid.py::test_native_grid_protects_references_and_format`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 数式・結合・参照に影響する操作を拒否する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_grid-py--test_native_grid_protects_references_and_format-08901c1bfc.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-193)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-195
共有辺を一本に確定し、隣接辺から消去しても復活せず、範囲外の値・背景と原本を保持する。

受入テスト：`tests/test_native_grid.py::test_native_borders_single_edges`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 共有境界の罫線を選択しペン・消しゴムで編集する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_grid-py--test_native_borders_single_edges-4bd19bb91d.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-195)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-196
線種・RGB・線幅、二方向斜線を同じ型付き版に保存し、旧幅や数式入力は暗黙に変更しない。

受入テスト：`tests/test_native_grid.py::test_native_borders_render_and_rollback`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 罫線の実描画を確認し保存・取消・公開・復元する |
| 閲覧する人 | 文書 | 公開した表を同じ版で確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_grid-py--test_native_borders_render_and_rollback-ebd41cde6b.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-196)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-197
長方形・行・列の結合で重複と値の消失を拒否し、明示確定・取消・解除・罫線復帰・参照の一意性を検査する。

受入テスト：`tests/test_native_grid.py::test_native_merge_preserves_boundaries_and_values`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | セルを結合・解除し失う値と外周を確認する |
| 閲覧する人 | 文書 | 公開した表を同じ版で確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_grid-py--test_native_merge_preserves_boundaries_and_values-a6e8980e7e.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-197)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-198
丸め・文字書式・混在・コピー・解除と型付き値が独立し、未知書式や旧版データを維持する。

受入テスト：`tests/test_native_grid.py::test_native_format_preserves_typed_values`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 実値を維持して表示形式・文字書式を設定する |
| 閲覧する人 | 文書 | 公開した表を同じ版で確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_grid-py--test_native_format_preserves_typed_values-7727c23fd4.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-198)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-199
型・書式・共有辺・TSVの一括更新、転置、連続入力、移動失敗と履歴の独立性。

受入テスト：`tests/test_native_grid.py::test_native_batch_tsv_copy_cut_fill_atomic`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | TSV貼付・範囲コピー・切取・連続入力を安全に実行する |
| 閲覧する人 | 文書 | 公開した表を同じ版で確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_grid-py--test_native_batch_tsv_copy_cut_fill_atomic-cf166d077f.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-199)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-200
置換対象・型・競合状態を独立確認し、無効な一括更新を原子的に拒否する。

受入テスト：`tests/test_native_grid.py::test_native_batch_search_replace_clear_history`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 検索置換の対象を確認し取消・消去・復元する |
| 閲覧する人 | 文書 | 公開した表を同じ版で確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_grid-py--test_native_batch_search_replace_clear_history-b6b861347f.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-200)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-201
許可演算・型・独立エラー・構文・資源上限・結合参照の評価を確認する。

受入テスト：`tests/test_spreadsheet_formula.py::test_formula_evaluation_types_errors_resources`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 数式を入力し計算結果とエラーを確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_formula-py--test_formula_evaluation_types_errors_resources-5319882d9c.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-201)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-202
循環経路、値追従、打ち直し、絶対相対参照・コピー・切取・軸の変更を分離する。

受入テスト：`tests/test_spreadsheet_formula.py::test_formula_dependencies_and_reference_operations`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 数式の参照元・依存先と相対絶対参照・構造変更を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_formula-py--test_formula_dependencies_and_reference_operations-4b6dce2d4e.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-202)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-203
時間・演算・参照・依存・式数の上限で確定停止し、計算前の結果と入力を保持する。

受入テスト：`tests/test_spreadsheet_formula.py::test_formula_resource_and_boundary_limits`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 上限を超える数式を拒否し入力を訂正する |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_formula-py--test_formula_resource_and_boundary_limits-7e5a0e98dc.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-203)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-204
同じ式正本で再計算し、虚偽結果・時間切れ・遅延結果・旧形式への降格をHTTPと確定行で拒否する。

受入テスト：`tests/test_native_spreadsheets.py::test_native_managed_formula_authoritative_http`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 計算結果を再計算した下書きと公開版で確認する |
| 閲覧する人 | 文書 | 公開済み数式の同版計算結果を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_spreadsheets-py--test_native_managed_formula_authoritative_http-735ab3c659.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-204)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-206
41件それぞれの正常・境界・異常を独立の期待値で照合する。

受入テスト：`tests/test_spreadsheet_functions.py::test_function_catalog_complete_normal_boundary_invalid`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 関数候補を検索して入力例を選び、計算結果へ反映する |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_functions-py--test_function_catalog_complete_normal_boundary_invalid-03a7350795.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-206)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-207
照合方式、行列形状、ワイルドカード、型・小計・計算時点を追加検査する。

受入テスト：`tests/test_spreadsheet_functions.py::test_function_extended_lookup_comparisons_subtotal_limits`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 検索・照合・集計関数の結果とエラーの原因を確認して訂正する |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_functions-py--test_function_extended_lookup_comparisons_subtotal_limits-e6e6d1fa0d.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-207)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-208
計算時点は変更操作で採番し、読み取り・再計算照合では固定する。

受入テスト：`tests/test_spreadsheet_functions.py::test_function_clock_and_cycle_are_fixed_at_revision`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 日付時刻の式を確定し、計算時点・時間帯を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_functions-py--test_function_clock_and_cycle_are_fixed_at_revision-3ed915597f.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-208)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-209
計算時点・時刻帯を公開版に固定し、欠落・未来・偽結果を実HTTPで拒否する。

受入テスト：`tests/test_native_spreadsheets.py::test_native_clock_formula_revision_snapshot_http`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 計算時点を保持する下書きを保存・再読込する |
| 閲覧する人 | 文書 | 同一公開版の計算時点と結果を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_spreadsheets-py--test_native_clock_formula_revision_snapshot_http-44870b55b1.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-209)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-211
型別複数キーの安定順序、行ID/全列/式、全件と抽出小計を検証する。

受入テスト：`tests/test_spreadsheet_data_table.py::test_named_table_sort_filters_and_subtotal`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 明細範囲をテーブル化し、件数・集計・絞り込み・複数キー並べ替えを確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_data_table-py--test_named_table_sort_filters_and_subtotal-d1a7fd9e39.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-211)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-212
追記時の列式・書式、列名/結合/型/範囲の拒否と履歴を検証する。

受入テスト：`tests/test_spreadsheet_data_table.py::test_named_table_append_and_atomic_guards`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 明細行を追記し、書式・計算式と入力異常時の保持を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_data_table-py--test_named_table_append_and_atomic_guards-de0cfb8045.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-212)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-213
読者操作は公開版・時刻・原本を変更せず、型付き条件と定義異常を拒む。

受入テスト：`tests/test_spreadsheet_data_table.py::test_reader_named_view_is_temporary_and_typed`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 公開明細の並べ替え・絞り込みを一時変更する |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_data_table-py--test_reader_named_view_is_temporary_and_typed-8b742b5d18.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-213)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-214
明細の範囲・条件・式を正本の版と一体で保存し、偽cache・不正見出し・定義降格を拒否する。

受入テスト：`tests/test_native_spreadsheets.py::test_native_named_data_table_http`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 明細定義を本文と同じ版で保存・再読込する |
| 閲覧する人 | 文書 | 公開明細の一時操作を再読込で戻して同じ版を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_spreadsheets-py--test_native_named_data_table_http-cf37a3cb74.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-214)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-216
ピボットの型付き階層別集計値・根拠明細・総計比と原本不変を照合する。

受入テスト：`tests/test_spreadsheet_pivot.py::test_pivot_typed_hierarchy_totals_and_ratios`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | ピボットの行列階層を指定し、集計値と根拠明細を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_pivot-py--test_pivot_typed_hierarchy_totals_and_ratios-b122af8264.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-216)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-217
表示行だけの集計と該当なし、明細追記後の再集計を確認する。

受入テスト：`tests/test_spreadsheet_pivot.py::test_pivot_visible_scope_updates_and_zero_rows`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 表示明細と集計内の条件を変え、件数・集計値を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_pivot-py--test_pivot_visible_scope_updates_and_zero_rows-8322e34052.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-217)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-218
出力位置の衝突や直接編集を拒否し、既存値と集計定義を保持する。

受入テスト：`tests/test_spreadsheet_pivot.py::test_pivot_collision_refusal_and_immutable_cells`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 集計出力の読み取り専用と位置衝突拒否を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_pivot-py--test_pivot_collision_refusal_and_immutable_cells-811338350f.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-218)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-220
集計元の削除後も定義を保持して失敗を示し、異なる型のグループを混同しない。

受入テスト：`tests/test_spreadsheet_pivot.py::test_pivot_preserves_deleted_source_and_typed_group_distinctions`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 削除した集計元の失敗表示と元に戻す操作を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_pivot-py--test_pivot_preserves_deleted_source_and_typed_group_distinctions-983eef9944.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-220)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-221
同じ原本・版・権限下の集計定義、出力衝突、旧形式、改変をHTTPで検証する。

受入テスト：`tests/test_native_spreadsheets.py::test_native_pivot_revision_http`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 集計定義と原本を同じ版に保存・再読込する |
| 閲覧する人 | 文書 | 公開集計を一時絞り込みし、再読込で公開版へ戻る |
- 受入テスト結果：合格（[実測1](items/tests-test_native_spreadsheets-py--test_native_pivot_revision_http-6be33a147c.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-221)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-222
部署別の棒は3,500円・3,000円から4,000円・3,000円に更新される。部署名をそのまま表示し、保存済みの系列も開ける。

受入テスト：`tests/test_spreadsheet_chart.py::test_chart_pivot_filter_updates_exact_series_and_drawn_points`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 明細を変更し、グラフと数値表の再計算を確認する |
| 閲覧する人 | 文書 | 同じ版の集計グラフを一時フィルタで確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_chart-py--test_chart_pivot_filter_updates_exact_series_and_drawn_points-5c0f081c7f.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-222)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-223
七種の幾何図形、散布図のX/Y、複数系列、空欄と零、円グラフの負値を独立に照合する。

受入テスト：`tests/test_spreadsheet_chart.py::test_chart_seven_kinds_and_missing_not_zero`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 7種類のグラフと数値のプレビューを切り替える |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_chart-py--test_chart_seven_kinds_and_missing_not_zero-ac13d385ce.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-223)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-224
グラフだけを本文で移動・複製・削除し、表の参照・元セル・コードブロックを保持する。

受入テスト：`tests/test_spreadsheet_chart.py::test_chart_body_reference_move_duplicate_delete_preserves_table`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | グラフ参照を本文の位置に移動・複製・削除し元の表を保持する |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_chart-py--test_chart_body_reference_move_duplicate_delete_preserves_table-491ac3ec55.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-224)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-225
色・軸・サイズ・参照・系列数・データなしを検証し、誤った値を図形として表示しない。

受入テスト：`tests/test_spreadsheet_chart.py::test_chart_settings_and_invalid_resources`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 幅などのグラフ設定を変更し、不正値の拒否から復帰する |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_chart-py--test_chart_settings_and_invalid_resources-aa13ff64d1.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-225)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-226
本文・グラフの同一版、本文移動、欠損・旧形式拒否、明示削除を実HTTPとDBで確認する。

受入テスト：`tests/test_native_spreadsheets.py::test_native_chart_version_and_placement_http`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | グラフと本文を同じ版に保存して再読込する |
| 閲覧する人 | 文書 | 同じ版を閲覧・印刷し、一時操作を再読み込みで戻す |
- 受入テスト結果：合格（[実測1](items/tests-test_native_spreadsheets-py--test_native_chart_version_and_placement_http-050e434255.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-226)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-227
散布図の欠測X・ゼロ円・単一円・軸外・集計失敗とマーカー形の違いを確認する。

受入テスト：`tests/test_spreadsheet_chart.py::test_chart_sparse_axis_and_invalid_pivot_output`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 軸範囲外の数値で描画しないことを確認し、設定を訂正する |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_chart-py--test_chart_sparse_axis_and_invalid_pivot_output-acb722c82d.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-227)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-228
同額の式だけの変更、セルの罫線、版配置、ピボット設定とグラフ系列変化を列挙する。

受入テスト：`tests/test_native_review.py::test_native_review_cell_formula_style_and_graph_diff`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 承認する人 | 編集・承認 | 新旧公開版の計算結果・数式・計算時点を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_review-py--test_native_review_cell_formula_style_and_graph_diff-86eb1549ad.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-228)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-229
計算エラーと未計算を新規公開で拒否する一方、同じ下書きと確定版・保存行を保持する。

受入テスト：`tests/test_native_spreadsheets.py::test_native_publish_blocks_unmanaged_errors_and_draft_kept`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 公開時のエラーを確認し下書きを維持して訂正・再申請する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_spreadsheets-py--test_native_publish_blocks_unmanaged_errors_and_draft_kept-1e1ebc8e12.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-229)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-230
同額の式変更、差戻し、再承認、固定履歴、現在の権限と読取監査を実HTTPで照合する。

受入テスト：`tests/test_native_spreadsheets.py::test_native_review_same_amount_approval_rejection_and_archive`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 承認する人 | 編集・承認 | 差分を確認して差戻し、再申請を承認する |
| 執筆する人 | 編集・承認 | 公開履歴から保存された版を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_spreadsheets-py--test_native_review_same_amount_approval_rejection_and_archive-d88d922121.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-230)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-234
表の見える値・型・位置、集計結果、チャート系列のみを返し、非表示・内部式を根拠へ流さない。

受入テスト：`tests/test_native_evidence.py::test_native_evidence_exact_display_and_hidden`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 公開表の表示値を引用し、非表示列は根拠不足と確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_evidence-py--test_native_evidence_exact_display_and_hidden-8f7174f867.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-234)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-235
同名二文書と承認待ち・新版・旧版・権限取消を実HTTPと索引の確定状態で照合する。

受入テスト：`tests/test_native_evidence.py::test_native_evidence_http_current_revision_scope`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 公開文書のAI引用からセル・表・集計・グラフの同一版を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_evidence-py--test_native_evidence_http_current_revision_scope-0a61b5178a.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-235)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-238
上下限0/1/99/100・小数・空欄・貼付違反を拒否し、修正・警告・型別規則を独立に扱う。

受入テスト：`tests/test_native_rules.py::test_native_validation_boundaries_and_atomicity`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 選択範囲の入力規則を設定し、不正値の拒否と警告を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_rules-py--test_native_validation_boundaries_and_atomicity-e93ccbeb92.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-238)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-239
値・重複・空欄・式の表示上書き、データバーと保護解除、消去・貼付を原子拒否する。

受入テスト：`tests/test_native_rules.py::test_native_conditional_format_order_and_protection`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 条件書式とセル保護を設定し、表示結果または保護された操作の拒否を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_rules-py--test_native_conditional_format_order_and_protection-c601352db6.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-239)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-240
サーバーでも未解除の式改変・規則欠落・範囲違反を拒否し、編集権限による解除と警告の新版を保存する。

受入テスト：`tests/test_native_rules.py::test_native_rules_http_reject_warn_and_explicit_unlock`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | セル保護を明示解除して変更を保存し、再保護した版を申請する |
| 閲覧する人 | 文書 | 承認された版の保存値と条件書式を確認する |
- 受入テスト結果：合格（[実測1](items/tests-test_native_rules-py--test_native_rules_http_reject_warn_and_explicit_unlock-22f90d53c7.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-240)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-244
追加・複製・改名・並替・表示・先頭変更・削除確認前後のIDと選択を保持する。

受入テスト：`tests/test_native_sheets.py::test_native_sheet_layout_stable_selection`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | シート管理で追加・改名・複製・並べ替え・非表示・再表示・削除確認を行い、初期表示にするシートを指定します。 |
- 受入テスト結果：合格（[実測1](items/tests-test_native_sheets-py--test_native_sheet_layout_stable_selection-4b1e2abb15.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-244)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-245
日本語・空白・引用符付き名、範囲参照、参照元改名・書換・複製・削除を独立期待値で確認する。

受入テスト：`tests/test_native_sheets.py::test_native_sheet_formula_cross_references`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 数式バーから別シートのセルまたは名前付き範囲を指定し、確定します。元シートを改名・更新すると参照先と集計値が更新されます。 |
- 受入テスト結果：合格（[実測1](items/tests-test_native_sheets-py--test_native_sheet_formula_cross_references-81ac48c3f3.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-245)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-247
グラフ・索引の実元と非表示元の索引拒否を確認する。

受入テスト：`tests/test_native_sheets.py::test_native_sheet_cross_pivot_chart_and_hidden_evidence`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | ピボットの集計元シートと範囲を指定し、集計を反映します。集計または明細をグラフの元として本文へ配置できます。参照中の集計元は削除できません。 |
- 受入テスト結果：合格（[実測1](items/tests-test_native_sheets-py--test_native_sheet_cross_pivot_chart_and_hidden_evidence-f263eff0c7.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-247)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-248
実保存・承認では同じ版の全シートを保持し、古いクライアント・キャッシュ改変・権限を拒否する。

受入テスト：`tests/test_native_sheets.py::test_native_sheet_http_version_and_refusal`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 承認された公開文書を開くと、指定した初期シートが表示されます。タブを切り替え、元シートの値やグラフの集計値を確認します。 |
- 受入テスト結果：合格（[実測1](items/tests-test_native_sheets-py--test_native_sheet_http_version_and_refusal-3f9980ec90.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-248)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-253
UTF-8 BOMとCP932で同じ値を保ち、式に見える文字を評価せず、デコード不一致と構文不正を区別する。

受入テスト：`tests/test_spreadsheet_import.py::test_spreadsheet_import_csv_encodings_typed_literals`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | CSVを選び、文字コードと区切り・見出し・列の型を指定してプレビューします。先頭ゼロの識別子と式に見える文字列を元の文字として確認できます。 |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_import-py--test_spreadsheet_import_csv_encodings_typed_literals-a90c71ebde.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-253)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-254
実xlsxのシート選択・範囲、値・日付・書式・結合・罫線・寸法と対応式を復元し、未対応は明示する。

受入テスト：`tests/test_spreadsheet_import.py::test_spreadsheet_import_xlsx_styles_formula_and_loss`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | Excelのシートとセル範囲を選び、プレビューで数値・書式・数式を確認します。取り込めない内容を一覧で確認し、同意して新規表を作成します。承認後の公開表で同じ値を確認します。 |
| 閲覧する人 | 文書 | 承認された取り込んだ表を確認します。 |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_import-py--test_spreadsheet_import_xlsx_styles_formula_and_loss-1f1559208b.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-254)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-255
破損・マクロ・悪意のあるZIP/XML、範囲超過・不明計算値を拒否して一切確定しない。

受入テスト：`tests/test_spreadsheet_import.py::test_spreadsheet_import_security_bounds_and_no_unknown_cache`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 破損したファイルの取り込みは拒否され、未対応内容の同意前には新しい表を作成しません。取り込みを取消しても、作業中の本文・表を保持します。 |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_import-py--test_spreadsheet_import_security_bounds_and_no_unknown_cache-560d73505e.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-255)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-259
非表示・範囲外・他表を除外し、内参照式だけ再配置、外参照は既表示値に固定する。

受入テスト：`tests/test_spreadsheet_export.py::test_spreadsheet_export_visible_projection_and_formula_scope`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 公開文書で「表の出力・印刷」を開き、対象の表・シート・範囲・列を選択します。対象版と非表示箇所の除外、変換内容を確認します。以前の公開版や閲覧権限を失った場合は出力できません。 |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_visible_projection_and_formula_scope-11efd10443.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-259)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-260
xlsxの値・対応式・型・色・罫線・結合・寸法を実再読込しCSVの文字注入だけを防ぐ。

受入テスト：`tests/test_spreadsheet_export.py::test_spreadsheet_export_excel_roundtrip_csv_injection`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 変換内容に同意してExcelまたはCSVを取得します。CSVの文字コード・区切りと、Excelの数式を式または値として扱うかを選択できます。 |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_excel_roundtrip_csv_injection-4ba6e9a20f.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-260)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-261
集計・画像を実データから生成し、選択外や非表示参照のデータを含めない。

受入テスト：`tests/test_spreadsheet_export.py::test_spreadsheet_export_pivot_chart_scope_and_image`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | ピボットおよびグラフを対象範囲に含めてプレビューし、グラフ画像を取得します。 |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_pivot_chart_scope_and_image-ef540ce4e7.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-261)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-262
用紙実寸・余白・見出しの繰り返し・結合分断拒否と表示値を保持する。

受入テスト：`tests/test_spreadsheet_export.py::test_spreadsheet_export_print_plan_and_errors`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 閲覧する人 | 文書 | 用紙・方向・余白・改ページ・見出しなどを指定し、印刷プレビューを確認してPDFへ進みます。 |
- 受入テスト結果：合格（[実測1](items/tests-test_spreadsheet_export-py--test_spreadsheet_export_print_plan_and_errors-dcb49485db.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-262)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-266
式・集計・グラフ・取込・UIの同一定数と、1,000行×20列に行ごとの式を置けることを確かめる。

受入テスト：`tests/test_native_capacity.py::test_native_capacity_shared_contract_and_candidate`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 大きな表は行列数と保存容量の範囲で作業します。計算待ちの入力を中断しても入力欄と元セルを保持し、待機中に変更した入力を勝手に確定しません。関連グラフの更新プレビューで依存した値を確認します。 |
- 受入テスト結果：合格（[実測1](items/tests-test_native_capacity-py--test_native_capacity_shared_contract_and_candidate-aab4d7568f.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-266)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-272
応答消失後の同一ID・同一内容を読取で再送し、確定行/世代不変、別要求・旧版を拒否する。

受入テスト：`tests/test_native_capacity.py::test_native_capacity_idempotent_personal_retry`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 下書き保存の応答を確認できない場合、入力を残したまま再試行できます。前回の保存が確定済みなら世代を重ねず同じ結果を取得します。保存中に変更した新しい入力は未保存として残るため、もう一度保存します。 |
- 受入テスト結果：合格（[実測1](items/tests-test_native_capacity-py--test_native_capacity_idempotent_personal_retry-e41d70bed0.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-272)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-278
実際の編集モデルで表変換・結合・罫線・式の複製・月別部署別集計・グラフの再計算が独立期待に一致する。

受入テスト：`tests/test_native_travel_journey.py::test_native_travel_real_grid_and_derived`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 旅費明細のMarkdown表から表計算へ変換し、数量×単価の式をコピーして金額欄を作ります。罫線と結合で表題を整え、部署×月のピボットと棒グラフを作ります。PC操作と狭幅タッチ・IMEの入力条件を区別します。 |
- 受入テスト結果：合格（[実測1](items/tests-test_native_travel_journey-py--test_native_travel_real_grid_and_derived-242997b23c.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-278)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-280
確定旅費の旧版と新版を区別し、営業の部署計と総計を検索・引用できる。添付と誤った計算の拒否も検証する。

受入テスト：`tests/test_native_travel_journey.py::test_native_travel_http_version_and_citation`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 申請した旅費明細を承認して公開し、数量を変更して再申請します。承認前および差戻し後は旧版を維持します。再申請の差分で金額・集計・グラフを確認して承認し、旧版を履歴から確認します。 |
| 承認する人 | 編集・承認 | 申請した旅費明細を承認して公開し、数量を変更して再申請します。承認前および差戻し後は旧版を維持します。再申請の差分で金額・集計・グラフを確認して承認し、旧版を履歴から確認します。 |
| 閲覧する人 | 文書 | 申請した旅費明細を承認して公開し、数量を変更して再申請します。承認前および差戻し後は旧版を維持します。再申請の差分で金額・集計・グラフを確認して承認し、旧版を履歴から確認します。閲覧権限のある最新版を検索し、AI回答の引用した版・セルを開いて金額を確認します。別の文書では即時公開も行えます。閲覧権限を失うと、元の表と引用の取得はできません。 |
- 受入テスト結果：合格（[実測1](items/tests-test_native_travel_journey-py--test_native_travel_http_version_and_citation-c278393211.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-280)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

### UI-281
表の先頭・前後・末尾へ移動し、非表示行を除き結合範囲を同じページで読める。

受入テスト：`tests/test_native_capacity.py::test_native_capacity_page_selection`

| 役割 | 入口 | 操作 |
| --- | --- | --- |
| 執筆する人 | 編集・承認 | 整形編集中も公開後も、表の『次のページ』『末尾へ』で目的の行を開けます。矢印キーで選択を隣のページへ移し、先頭へ戻るときは『先頭へ』を押します。 |
| 閲覧する人 | 文書 | 表の『次のページ』『末尾へ』で目的の行を開きます。先頭に戻るときは『先頭へ』を押します。 |
- 受入テスト結果：合格（[実測1](items/tests-test_native_capacity-py--test_native_capacity_page_selection-ed8122bbd4.md)）
- 隔離範囲：表計算の画面は専用ブラウザーで検証。配備状態は同じ版の本番確認で照合。 [専用索引](native-guide-traceability.md#ui-281)
- 補足：手順を表計算の専用索引に掲載。
- 補足：操作ごとの画面は表計算の専用索引に掲載。

## 画像から条件への逆引き

| 画像 | 受入条件 |
| --- | --- |
| 100-access-return-limit | [UI-079](#ui-079) |
| 100-access-revoked | [ACCESS-014](#access-014) |
| 100-account-switch | [ACCESS-023](#access-023) |
| 100-activity-org | [OPS-063](#ops-063) |
| 100-activity-revoked | [OPS-063](#ops-063) |
| 100-activity-self | [OPS-063](#ops-063) |
| 100-answer-insufficient | [KNOW-036](#know-036) |
| 100-audit-export | [OPS-051](#ops-051) |
| 100-audit-snapshot | [OPS-059](#ops-059) |
| 100-bulletin-limit | [UI-068](#ui-068) |
| 100-candidate-boundary | [KNOW-038](#know-038) |
| 100-catalog-page-bounded | [PUB-052](#pub-052) |
| 100-changed-scope | [PUB-050](#pub-050) |
| 100-conditional-approval | [ACCESS-012](#access-012) |
| 100-cover-reader-obsolete | [PUB-047](#pub-047) |
| 100-cover-reader-pin | [PUB-047](#pub-047) |
| 100-create-known-retry | [QA-134](#qa-134) |
| 100-create-recovery-denied | [QA-134](#qa-134) |
| 100-create-uncertain | [QA-134](#qa-134) |
| 100-deadline-ambiguity | [KNOW-040](#know-040) |
| 100-descendant-visibility | [ACCESS-013](#access-013) |
| 100-dictionary-scope | [KNOW-039](#know-039) |
| 100-document-create-guard | [UI-073](#ui-073) |
| 100-fallback-grounding | [KNOW-037](#know-037) |
| 100-field-visibility | [ACCESS-007](#access-007) |
| 100-graph-remaining-approver | [ACCESS-047](#access-047) |
| 100-group-cancel | [UI-082](#ui-082) |
| 100-guide-index | [UI-002](#ui-002) |
| 100-inherited-approval | [ACCESS-011](#access-011) |
| 100-inquiry-limit | [UI-070](#ui-070) |
| 100-inquiry-reader-complete | [OPS-045](#ops-045) |
| 100-inquiry-reader-notice | [OPS-045](#ops-045) |
| 100-inquiry-response | [OPS-045](#ops-045) |
| 100-intake-duplicate | [UI-052](#ui-052) |
| 100-intake-missing | [UI-064](#ui-064) |
| 100-intake-preview | [UI-065](#ui-065) |
| 100-intake-preview-imported-new | [UI-065](#ui-065) |
| 100-intake-preview-retained-new | [UI-065](#ui-065) |
| 100-legacy-revision | [PUB-034](#pub-034) |
| 100-login | [ACCESS-001](#access-001) |
| 100-login-required | [ACCESS-015](#access-015) |
| 100-metadata-filter | [ACCESS-009](#access-009) |
| 100-metadata-key-limit | [UI-072](#ui-072) |
| 100-metadata-label-limit | [UI-076](#ui-076) |
| 100-metrics-page-bounded | [QA-141](#qa-141) |
| 100-nav-current | [UI-003](#ui-003) |
| 100-notice-retry | [UI-061](#ui-061) |
| 100-org-destination-required | [UI-059](#ui-059) |
| 100-pagination-last | [PUB-041](#pub-041) |
| 100-personal-draft-byte-limit | [UI-083](#ui-083) |
| 100-policy-order-limit | [UI-077](#ui-077) |
| 100-profile-contact-open | [ACCESS-053](#access-053) |
| 100-profile-contact-unconfirmed | [ACCESS-053](#access-053) |
| 100-profile-limit | [UI-069](#ui-069) |
| 100-public-question-limit | [UI-080](#ui-080) |
| 100-publish-confirm | [PUB-001](#pub-001) |
| 100-reader-deadline-drawer | [UI-067](#ui-067) |
| 100-reader-deadline-inline | [UI-066](#ui-066) |
| 100-reader-question-limit | [UI-081](#ui-081) |
| 100-reassigned-reviewer | [ACCESS-010](#access-010) |
| 100-removed-approver | [PUB-007](#pub-007) |
| 100-replayed-grounding | [KNOW-004](#know-004) |
| 100-review-diff | [PUB-045](#pub-045) |
| 100-revision-body-limit | [PUB-004](#pub-004) |
| 100-revision-conflict | [PUB-002](#pub-002) |
| 100-revision-reason-limit | [UI-071](#ui-071) |
| 100-revoked-citation | [ACCESS-003](#access-003) |
| 100-revoked-midread | [ACCESS-041](#access-041) |
| 100-rich-ime-cancel | [QA-133](#qa-133)、[UI-053](#ui-053) |
| 100-rich-raw-preserved | [QA-133](#qa-133)、[UI-053](#ui-053) |
| 100-rich-structure-tools | [QA-133](#qa-133)、[UI-053](#ui-053) |
| 100-rich-table-change | [UI-035](#ui-035) |
| 100-rich-table-row | [QA-133](#qa-133)、[UI-035](#ui-035)、[UI-053](#ui-053) |
| 100-roster-identity | [ACCESS-024](#access-024) |
| 100-rule-discard | [UI-074](#ui-074) |
| 100-self-approval-blocked | [PUB-036](#pub-036) |
| 100-semantic-search | [KNOW-002](#know-002) |
| 100-share-access-task | [ACCESS-035](#access-035) |
| 100-share-link | [ACCESS-035](#access-035) |
| 100-share-publication-task | [ACCESS-035](#access-035) |
| 100-space-filter | [UI-037](#ui-037) |
| 100-stopped-session | [ACCESS-054](#access-054) |
| 100-suspension-impact | [ACCESS-046](#access-046) |
| 100-task-board | [UI-036](#ui-036) |
| 100-three-valued | [KNOW-007](#know-007) |
| 100-title-validation-description | [UI-057](#ui-057) |
| 100-usage-after-move | [OPS-053](#ops-053) |
| 100-workspace-page-bounded | [QA-141](#qa-141) |
| 100-workspace-page-return | [QA-141](#qa-141) |
| 100-workspace-pending-first | [QA-141](#qa-141) |
| 105-graph-access-1280 | [ACCESS-045](#access-045) |
| 105-graph-access-390 | [ACCESS-045](#access-045) |
| 105-graph-edit-1280 | [PUB-051](#pub-051) |
| 105-graph-edit-390 | [PUB-051](#pub-051) |
| 105-graph-group-1280 | [PUB-051](#pub-051) |
| 105-graph-group-390 | [PUB-051](#pub-051) |
| 105-graph-layer-trial-1280 | [ACCESS-044](#access-044) |
| 105-graph-layer-trial-390 | [ACCESS-044](#access-044) |
| 105-graph-policy-1280 | [PUB-051](#pub-051) |
| 105-graph-policy-390 | [PUB-051](#pub-051) |
| 105-graph-progress-1280 | [PUB-051](#pub-051) |
| 105-graph-progress-390 | [PUB-051](#pub-051) |
| 105-route-trial-1280 | [ACCESS-044](#access-044) |
| 105-route-trial-390 | [ACCESS-044](#access-044) |
| 108-access-review-changed-board | [UI-036](#ui-036) |
| 108-access-revoked-board | [ACCESS-014](#access-014)、[UI-036](#ui-036) |
| 108-access-role-lost-1280 | [UI-036](#ui-036) |
| 108-access-role-lost-390 | [UI-036](#ui-036) |
| 108-board-return-desktop | [UI-036](#ui-036) |
| 108-board-return-mobile | [UI-036](#ui-036) |
| 108-inquiry-acknowledged | [OPS-045](#ops-045)、[UI-036](#ui-036) |
| 108-inquiry-conflict-1280 | [UI-036](#ui-036) |
| 108-inquiry-conflict-390 | [UI-036](#ui-036) |
| 108-inquiry-race-1280 | [UI-036](#ui-036) |
| 108-inquiry-race-390 | [UI-036](#ui-036) |
| 108-inquiry-reply-kept | [UI-036](#ui-036) |
| 108-inquiry-result-focus-desktop | [UI-036](#ui-036) |
| 108-publication-role-lost-1280 | [UI-036](#ui-036) |
| 108-publication-role-lost-390 | [UI-036](#ui-036) |
| 108-stale-access-revoke | [UI-036](#ui-036) |
| 108-stale-access-withdraw | [UI-036](#ui-036) |
| 108-stale-publication-withdraw | [UI-036](#ui-036) |
| 109-notice-tab-read | [PUB-040](#pub-040)、[UI-062](#ui-062) |
| 110-publication-controls | [PUB-042](#pub-042)、[PUB-048](#pub-048) |
| 110-publication-paused | [PUB-042](#pub-042)、[PUB-048](#pub-048) |
| 110-reader-current | [PUB-049](#pub-049) |
| 110-revision-grant | [PUB-042](#pub-042)、[PUB-048](#pub-048) |
| 111-suspension-impact | [ACCESS-046](#access-046) |
| 111-suspension-other-tab | [ACCESS-046](#access-046) |
| 111-suspension-session | [ACCESS-046](#access-046) |
| 111-suspension-stale-impact | [ACCESS-046](#access-046) |
| 114-audit-first-mobile | [OPS-059](#ops-059) |
| 114-audit-revoked-desktop | [OPS-059](#ops-059) |
| 114-audit-second-desktop | [OPS-059](#ops-059) |
| 114-audit-trace-desktop | [OPS-059](#ops-059) |
| 115-dashboard-period-invalid | [UI-088](#ui-088) |
| 115-dashboard-trace-invalid | [UI-088](#ui-088) |
| 115-editor-cover-invalid | [UI-087](#ui-087) |
| 115-editor-file-invalid | [UI-087](#ui-087) |
| 115-editor-section-invalid | [UI-087](#ui-087) |
| 115-header-search-invalid | [UI-084](#ui-084) |
| 115-inquiry-empty-1280-dark | [OPS-045](#ops-045)、[UI-001](#ui-001) |
| 115-inquiry-empty-1280-light | [OPS-045](#ops-045)、[UI-001](#ui-001) |
| 115-inquiry-empty-390-dark | [OPS-045](#ops-045)、[UI-001](#ui-001) |
| 115-inquiry-empty-390-light | [OPS-045](#ops-045)、[UI-001](#ui-001) |
| 115-invite-invalid | [ACCESS-025](#access-025)、[UI-063](#ui-063) |
| 115-invite-length | [UI-063](#ui-063) |
| 115-list-search-invalid | [UI-084](#ui-084) |
| 115-metadata-retry | [UI-092](#ui-092) |
| 115-org-immutable | [UI-089](#ui-089) |
| 115-org-leader | [UI-089](#ui-089) |
| 115-org-parent | [UI-089](#ui-089) |
| 115-publication-return-empty-1280-dark | [PUB-038](#pub-038)、[UI-036](#ui-036) |
| 115-publication-return-empty-1280-light | [PUB-038](#pub-038)、[UI-036](#ui-036) |
| 115-publication-return-empty-390-dark | [PUB-038](#pub-038)、[UI-036](#ui-036) |
| 115-publication-return-empty-390-light | [PUB-038](#pub-038)、[UI-036](#ui-036) |
| 115-replay-rejected | [UI-091](#ui-091) |
| 115-review-old-source-denied | [UI-093](#ui-093) |
| 115-review-quote-invalid | [UI-085](#ui-085) |
| 115-review-rejected | [UI-091](#ui-091) |
| 115-review-required | [UI-085](#ui-085) |
| 115-review-rights-denied | [UI-093](#ui-093) |
| 115-rule-checks-duplicate | [UI-075](#ui-075) |
| 115-rule-title-invalid | [UI-092](#ui-092) |
| 115-selection-auto-values | [UI-086](#ui-086) |
| 115-selection-group-auto | [UI-086](#ui-086) |
| 115-selection-group-viewers | [UI-086](#ui-086) |
| 115-selection-metadata | [UI-086](#ui-086) |
| 115-selection-policy | [UI-086](#ui-086) |
| 115-selection-viewers | [UI-086](#ui-086) |
| 116-account-320-closed-dark | [UI-003](#ui-003) |
| 116-account-320-closed-light | [UI-003](#ui-003) |
| 116-account-320-open-dark | [UI-003](#ui-003) |
| 116-account-320-open-light | [UI-003](#ui-003) |
| 116-account-390-closed-dark | [UI-003](#ui-003) |
| 116-account-390-closed-light | [UI-003](#ui-003) |
| 116-account-390-open-dark | [UI-003](#ui-003) |
| 116-account-390-open-light | [UI-003](#ui-003) |
| 116-account-781-closed-dark | [UI-003](#ui-003) |
| 116-account-781-closed-light | [UI-003](#ui-003) |
| 116-account-781-open-dark | [UI-003](#ui-003) |
| 116-account-781-open-light | [UI-003](#ui-003) |
| 116-account-900-closed-dark | [UI-003](#ui-003) |
| 116-account-900-closed-light | [UI-003](#ui-003) |
| 116-account-900-open-dark | [UI-003](#ui-003) |
| 116-account-900-open-light | [UI-003](#ui-003) |
| 116-account-auditor-320-closed-dark | [UI-003](#ui-003) |
| 116-account-auditor-320-closed-light | [UI-003](#ui-003) |
| 116-account-auditor-320-open-dark | [UI-003](#ui-003) |
| 116-account-auditor-320-open-light | [UI-003](#ui-003) |
| 116-account-auditor-390-closed-dark | [UI-003](#ui-003) |
| 116-account-auditor-390-closed-light | [UI-003](#ui-003) |
| 116-account-auditor-390-open-dark | [UI-003](#ui-003) |
| 116-account-auditor-390-open-light | [UI-003](#ui-003) |
| 116-account-auditor-781-closed-dark | [UI-003](#ui-003) |
| 116-account-auditor-781-closed-light | [UI-003](#ui-003) |
| 116-account-auditor-781-open-dark | [UI-003](#ui-003) |
| 116-account-auditor-781-open-light | [UI-003](#ui-003) |
| 116-account-auditor-900-closed-dark | [UI-003](#ui-003) |
| 116-account-auditor-900-closed-light | [UI-003](#ui-003) |
| 116-account-auditor-900-open-dark | [UI-003](#ui-003) |
| 116-account-auditor-900-open-light | [UI-003](#ui-003) |
| 116-account-reader-320-closed-dark | [UI-003](#ui-003) |
| 116-account-reader-320-closed-light | [UI-003](#ui-003) |
| 116-account-reader-320-open-dark | [UI-003](#ui-003) |
| 116-account-reader-320-open-light | [UI-003](#ui-003) |
| 116-account-reader-390-closed-dark | [UI-003](#ui-003) |
| 116-account-reader-390-closed-light | [UI-003](#ui-003) |
| 116-account-reader-390-open-dark | [UI-003](#ui-003) |
| 116-account-reader-390-open-light | [UI-003](#ui-003) |
| 116-account-reader-781-closed-dark | [UI-003](#ui-003) |
| 116-account-reader-781-closed-light | [UI-003](#ui-003) |
| 116-account-reader-781-open-dark | [UI-003](#ui-003) |
| 116-account-reader-781-open-light | [UI-003](#ui-003) |
| 116-account-reader-900-closed-dark | [UI-003](#ui-003) |
| 116-account-reader-900-closed-light | [UI-003](#ui-003) |
| 116-account-reader-900-open-dark | [UI-003](#ui-003) |
| 116-account-reader-900-open-light | [UI-003](#ui-003) |
| 116-account-reviewer-320-closed-dark | [UI-003](#ui-003) |
| 116-account-reviewer-320-closed-light | [UI-003](#ui-003) |
| 116-account-reviewer-320-open-dark | [UI-003](#ui-003) |
| 116-account-reviewer-320-open-light | [UI-003](#ui-003) |
| 116-account-reviewer-390-closed-dark | [UI-003](#ui-003) |
| 116-account-reviewer-390-closed-light | [UI-003](#ui-003) |
| 116-account-reviewer-390-open-dark | [UI-003](#ui-003) |
| 116-account-reviewer-390-open-light | [UI-003](#ui-003) |
| 116-account-writer-320-closed-dark | [UI-003](#ui-003) |
| 116-account-writer-320-closed-light | [UI-003](#ui-003) |
| 116-account-writer-320-open-dark | [UI-003](#ui-003) |
| 116-account-writer-320-open-light | [UI-003](#ui-003) |
| 116-account-writer-390-closed-dark | [UI-003](#ui-003) |
| 116-account-writer-390-closed-light | [UI-003](#ui-003) |
| 116-account-writer-390-open-dark | [UI-003](#ui-003) |
| 116-account-writer-390-open-light | [UI-003](#ui-003) |
| 116-nav-closed-dark | [UI-003](#ui-003) |
| 116-nav-closed-light | [UI-003](#ui-003) |
| 116-nav-open-dark | [UI-003](#ui-003) |
| 116-nav-open-light | [UI-003](#ui-003) |
| 116-role-nav-admin-closed-dark | [UI-003](#ui-003) |
| 116-role-nav-admin-closed-light | [UI-003](#ui-003) |
| 116-role-nav-admin-open-dark | [UI-003](#ui-003) |
| 116-role-nav-admin-open-light | [UI-003](#ui-003) |
| 116-role-nav-auditor-closed-dark | [UI-003](#ui-003) |
| 116-role-nav-auditor-closed-light | [UI-003](#ui-003) |
| 116-role-nav-auditor-open-dark | [UI-003](#ui-003) |
| 116-role-nav-auditor-open-light | [UI-003](#ui-003) |
| 116-role-nav-leader-closed-dark | [UI-003](#ui-003) |
| 116-role-nav-leader-closed-light | [UI-003](#ui-003) |
| 116-role-nav-leader-open-dark | [UI-003](#ui-003) |
| 116-role-nav-leader-open-light | [UI-003](#ui-003) |
| 116-role-nav-reader-closed-dark | [UI-003](#ui-003) |
| 116-role-nav-reader-closed-light | [UI-003](#ui-003) |
| 116-role-nav-reader-open-dark | [UI-003](#ui-003) |
| 116-role-nav-reader-open-light | [UI-003](#ui-003) |
| 116-role-nav-reviewer-closed-dark | [UI-003](#ui-003) |
| 116-role-nav-reviewer-closed-light | [UI-003](#ui-003) |
| 116-role-nav-reviewer-open-dark | [UI-003](#ui-003) |
| 116-role-nav-reviewer-open-light | [UI-003](#ui-003) |
| 116-role-nav-writer-closed-dark | [UI-003](#ui-003) |
| 116-role-nav-writer-closed-light | [UI-003](#ui-003) |
| 116-role-nav-writer-open-dark | [UI-003](#ui-003) |
| 116-role-nav-writer-open-light | [UI-003](#ui-003) |
| 145-answer-beside-quote | [UI-054](#ui-054) |
| 145-attachment-unavailable | [UI-055](#ui-055) |
| 145-cover-desktop | [PUB-047](#pub-047) |
| 145-cover-mobile | [PUB-047](#pub-047) |
| 145-followup-mobile | [UI-054](#ui-054) |
| 145-header-search-ime | [UI-056](#ui-056) |
| 145-reader-desktop | [UI-037](#ui-037) |
| 145-reader-mobile | [UI-037](#ui-037) |
| 145-return-reason-limit-1280 | [UI-078](#ui-078) |
| 145-return-reason-limit-390 | [UI-078](#ui-078) |
| 145-returned-citation-1280 | [KNOW-006](#know-006) |
| 145-returned-citation-390 | [KNOW-006](#know-006) |
| 157-quote-ambiguous-mobile | [UI-054](#ui-054) |
| 157-quote-ambiguous-pc | [UI-054](#ui-054) |
| 157-quote-attachment-mobile | [UI-055](#ui-055) |
| 157-quote-attachment-pc | [UI-055](#ui-055) |
| 157-quote-blockquote-mobile | [UI-054](#ui-054) |
| 157-quote-blockquote-pc | [UI-054](#ui-054) |
| 157-quote-code-mobile | [UI-054](#ui-054) |
| 157-quote-code-pc | [UI-054](#ui-054) |
| 157-quote-list-mobile | [UI-054](#ui-054) |
| 157-quote-list-pc | [UI-054](#ui-054) |
| 157-quote-table-mobile | [UI-054](#ui-054) |
| 157-quote-table-pc | [UI-054](#ui-054) |
| 160-external-citation-mobile | [UI-054](#ui-054) |
| 160-external-citation-pc | [UI-054](#ui-054) |
| 166-writer-link-reloaded-mobile | [UI-053](#ui-053) |
| 166-writer-link-reloaded-pc | [UI-053](#ui-053) |
| 196-formatted-link-denied-mobile | [UI-055](#ui-055) |
| 196-formatted-link-denied-pc | [UI-055](#ui-055) |
| 196-formatted-link-reader-mobile | [UI-054](#ui-054)、[UI-055](#ui-055) |
| 196-formatted-link-reader-pc | [UI-054](#ui-054)、[UI-055](#ui-055) |
| 196-formatted-link-writer-mobile | [UI-053](#ui-053) |
| 196-formatted-link-writer-pc | [UI-053](#ui-053) |
| 454-office-book | [PUB-473](#pub-473)、[PUB-474](#pub-474)、[PUB-475](#pub-475)、[PUB-476](#pub-476)、[PUB-477](#pub-477)、[PUB-478](#pub-478)、[PUB-479](#pub-479)、[PUB-480](#pub-480)、[PUB-481](#pub-481)、[PUB-482](#pub-482)、[PUB-483](#pub-483)、[PUB-484](#pub-484)、[PUB-485](#pub-485)、[PUB-486](#pub-486)、[PUB-487](#pub-487)、[PUB-488](#pub-488)、[PUB-489](#pub-489)、[PUB-490](#pub-490)、[PUB-491](#pub-491)、[PUB-492](#pub-492)、[PUB-493](#pub-493)、[PUB-494](#pub-494)、[PUB-495](#pub-495)、[PUB-496](#pub-496)、[PUB-500](#pub-500)、[PUB-501](#pub-501)、[PUB-502](#pub-502) |
| 454-office-conflict | [PUB-466](#pub-466)、[PUB-470](#pub-470)、[PUB-471](#pub-471)、[PUB-472](#pub-472) |
| 454-office-import | [PUB-455](#pub-455)、[PUB-456](#pub-456)、[PUB-457](#pub-457)、[PUB-458](#pub-458)、[PUB-459](#pub-459)、[PUB-460](#pub-460)、[PUB-464](#pub-464)、[PUB-497](#pub-497)、[PUB-498](#pub-498)、[PUB-499](#pub-499)、[PUB-533](#pub-533)、[PUB-534](#pub-534)、[PUB-535](#pub-535) |
| 454-office-preview | [PUB-461](#pub-461)、[PUB-462](#pub-462)、[PUB-463](#pub-463)、[PUB-536](#pub-536)、[PUB-537](#pub-537)、[PUB-538](#pub-538) |
| 454-office-review | [PUB-503](#pub-503)、[PUB-504](#pub-504)、[PUB-505](#pub-505)、[PUB-506](#pub-506)、[PUB-507](#pub-507)、[PUB-508](#pub-508)、[PUB-509](#pub-509)、[PUB-510](#pub-510)、[PUB-511](#pub-511)、[PUB-512](#pub-512)、[PUB-513](#pub-513)、[PUB-514](#pub-514)、[PUB-515](#pub-515)、[PUB-516](#pub-516)、[PUB-517](#pub-517)、[PUB-518](#pub-518)、[PUB-519](#pub-519)、[PUB-520](#pub-520)、[PUB-521](#pub-521)、[PUB-522](#pub-522)、[PUB-523](#pub-523)、[PUB-524](#pub-524)、[PUB-525](#pub-525)、[PUB-526](#pub-526)、[PUB-527](#pub-527)、[PUB-528](#pub-528)、[PUB-529](#pub-529)、[PUB-530](#pub-530)、[PUB-531](#pub-531)、[PUB-532](#pub-532) |
| 94-access-withdrawn | [ACCESS-042](#access-042) |
| 94-after-revocation | [KNOW-035](#know-035) |
| 94-answer-ticket | [KNOW-036](#know-036) |
| 94-current-citation | [UI-054](#ui-054) |
| 94-favorites | [PUB-039](#pub-039) |
| 94-first-withdrawn | [PUB-038](#pub-038) |
| 94-invite-accepted | [ACCESS-025](#access-025) |
| 94-leader-conflict | [QA-029](#qa-029) |
| 94-notice-member | [ACCESS-029](#access-029) |
| 94-notice-outsider | [ACCESS-029](#access-029) |
| 94-owner-downloaded | [QA-047](#qa-047) |
| 94-owner-published | [QA-047](#qa-047) |
| 94-personal-files | [PUB-042](#pub-042)、[PUB-046](#pub-046) |
| 94-profile-saved | [ACCESS-043](#access-043) |
| 94-reader-revoked | [ACCESS-040](#access-040) |
| 94-role-revoked | [ACCESS-028](#access-028) |
| 94-rule-approved | [KNOW-005](#know-005) |
| 94-rule-evaluated | [KNOW-005](#know-005) |
| 94-rule-replayed | [KNOW-005](#know-005) |
| 94-transfer-saved | [QA-072](#qa-072) |
| access-approved | [ACCESS-008](#access-008) |
| access-intermediate | [ACCESS-008](#access-008) |
| access-pending | [ACCESS-008](#access-008)、[ACCESS-009](#access-009) |
| access-vote | [ACCESS-008](#access-008) |
| answer | [KNOW-006](#know-006) |
| approval | [PUB-003](#pub-003) |
| demo-rich-edit-empty-draft | [UI-053](#ui-053) |
| demo-rich-edit-mobile | [UI-053](#ui-053) |
| demo-rich-edit-pc | [UI-053](#ui-053) |
| demo-rich-edit-tablet | [UI-053](#ui-053) |
| document | [PUB-001](#pub-001) |
| group | [ACCESS-006](#access-006)、[KNOW-006](#know-006) |
| inquiry | [OPS-030](#ops-030) |
| metadata | [ACCESS-004](#access-004)、[ACCESS-009](#access-009) |
| metrics | [KNOW-006](#know-006) |
| notices | [PUB-040](#pub-040) |
| notices-auto-count | [UI-061](#ui-061) |
| org-transfer | [ACCESS-027](#access-027)、[UI-060](#ui-060) |
| preview | [PUB-033](#pub-033) |
| publication-list | [PUB-003](#pub-003) |
| question | [KNOW-003](#know-003) |
| search | [KNOW-006](#know-006) |
| title | [UI-001](#ui-001) |
| usage-counts | [OPS-051](#ops-051)、[UI-003](#ui-003) |
| usage-counts-1280-dark | [OPS-051](#ops-051)、[UI-003](#ui-003) |
| usage-counts-1280-light | [OPS-051](#ops-051)、[UI-003](#ui-003) |
| usage-counts-390-dark | [OPS-051](#ops-051)、[UI-003](#ui-003) |
| usage-group-closed-narrow | [OPS-051](#ops-051)、[UI-003](#ui-003) |
| usage-group-open-narrow | [OPS-051](#ops-051)、[UI-003](#ui-003) |
| usage-retry | [OPS-051](#ops-051)、[UI-003](#ui-003) |
| usage-retry-1280-dark | [OPS-051](#ops-051)、[UI-003](#ui-003) |
| usage-retry-1280-light | [OPS-051](#ops-051)、[UI-003](#ui-003) |
| usage-retry-390-dark | [OPS-051](#ops-051)、[UI-003](#ui-003) |
| usage-scope | [OPS-051](#ops-051)、[OPS-053](#ops-053) |

## 画面操作対象外の条件

| 受入条件 | 対象外の理由 |
| --- | --- |
| ACCESS-002：接続元の検査と入力の検査は権限を変更しない。 | 接続元・直接HTTP入力の境界検証。画面による入力修正はUI-001等を案内する。 |
| ACCESS-005：アクセス用トークンと監査グループの所属をAPI Gatewayのクレームから読む。 | API Gatewayによるクレームの解釈。利用者の操作ではない。 |
| ACCESS-016：定義外の入力項目を送ると、どの更新操作でも項目名を含む検証エラーが返る。 | 定義外のHTTP入力項目を直接送信する異常系。画面の入力制約とは異なる。 |
| ACCESS-017：登録したすべてのHTTP操作は本人確認を通り、OpenAPIに一意に掲載される。 | OpenAPIの全経路登録・本人確認の静的契約。 |
| ACCESS-018：業務APIの全経路はJWT認証とopenidスコープを要求し、コード交換とログアウトだけを別経路に置く。 | JWT/openidと別経路のインフラ境界。 |
| ACCESS-019：CloudFrontは画面を非公開S3から配信し、APIは専用オリジンにHTTPSで転送する。 | 非公開S3と専用オリジンの配布・転送設定。 |
| ACCESS-020：環境に閉じた専用利用者を通知なしで作成し、この実行が作った本人だけを削除する。 | 配備後スモーク用の一時利用者作成・削除。 |
| ACCESS-021：未設定と本人確認失敗を区別し、本人確認成功後も初期描画を待ってから画面操作を許可する。 | 配備後スモークの本人確認待ち判定の内部検査。 |
| ACCESS-022：認証の失敗時も一時利用者を片付け、実行情報や設定が欠けたときは利用者を作らない。 | 配備後スモークの障害時片付け。 |
| ACCESS-026：招待の再試行で同じCognitoアカウントを確認し、異なる氏名への置換や二重送信を防ぐ。 | 招待のCognito外部連携と再送の内部境界。招待画面はACCESS-025を案内する。 |
| ACCESS-030：要件に結び付けたQuintの全操作を、同一役割・同一承認段階の業務判定と照合する。 | Quintと業務判定の形式再生。利用者が実行する画面操作ではない。 |
| ACCESS-031：同じ形式ケースをHTTPで再生し、拒否後の版・節・添付・索引・通知と外部処理回数が変わらないことを確認する。 | 形式ケースのHTTP・DB再生と外部処理回数の検査。 |
| ACCESS-032：モデルの全役割・全段階の正負両方を実在する受入条件に対応付け、欠落・重複を検出する。 | 形式モデルの全ケースと受入条件の対応検査。 |
| ACCESS-033：全公開操作に権限を必須とし、順序を変えても同じ一覧を生成し、定義の欠落を検出する。 | OpenAPIの権限台帳を生成・検査する開発作業。 |
| ACCESS-049：最新の所属・旧属性・失効を、文書管理・個人下書き・閲覧取消・監査の独立期待値と実HTTP・確定行で照合する。 | 認可の層横断検証。独立期待値と確定行を照合する開発工程が本条件の対象。文書・下書き・取消・監査の利用操作は既存の各業務条件で案内する。 |
| ACCESS-050：追加認可の全ケース・属性取得元・独立期待値と未比較のHTTP操作一覧を改変や欠落から守る。 | 認可検証台帳・属性出所・全ケースを欠落や改変から守る開発検査であり、新規の画面操作はない。 |
| ACCESS-051：全HTTP操作の残りを本人・所属・通知受信者・引用の独立期待値と実入口・確定行・本文・外部呼出しで照合する。 | 全HTTP入口の認可モデルと実行した行・本文・外部呼出しを照合する開発検証。既存の文書・通知・質問の業務導線とは区別する。 |
| ACCESS-052：現行の全HTTPルートを比較対象とし、残りの測定・権限属性・本文・外部呼出し記録の欠落や改変を拒否する。 | HTTPルート一覧と認可試験記録の改変・欠落を拒む開発検査であり、利用者画面への追加操作はない。 |
| KNOW-001：入力を分割し推論失敗・欠落を検出する。 | エンコーダーの入力分割と推論障害の内部単体検査。 |
| KNOW-041：実行版を持つ索引だけを同じ関数版の質問と比較し、旧索引・版変更・分割中の切替・障害で語彙検索を保つ。 | 索引と推論の実行版・分割中に版が替わった場合の内部比較。利用者が版を指定する操作はなく、語彙縮退の画面はKNOW-037で案内する。 |
| KNOW-042：実配布モデルの順位・原本引用・異版の縮退を同一ソースの証跡で検査し、欠落や異なるモデルの未検証を拒む。 | 実配布モデル・ソース同一性・証跡欠落を拒否する配備検査。利用者の検索・引用画面はKNOW-002・038を案内する。 |
| OPS-001：索引処理を過去の版に固定しても、HTTP APIと推論は各自の最新公開版に追随する。 | 個別Lambda版を切り戻す運用操作。文書ポータルの画面ではない。 |
| OPS-002：同じ認証セッションの操作を照合でき、ログにはトークンや認証クレーム原文が残らない。 | 認証セッションとログ相関、秘密値除外の内部観測。 |
| OPS-003：障害通知からログを開ける。通知の対象はエラーの識別子と件数に限定する。 | 障害通知とログを運用基盤で追う。文書ポータルの画面ではない。 |
| OPS-004：同時更新や重複登録を拒否し途中の変更をロールバックする。 | DB更新の競合・ロールバックの内部検証。 |
| OPS-005：本文・版キー・TLS接続・移行用と実行用の資格情報を確認する。 | AWSアダプターと資格情報・TLSの内部境界。 |
| OPS-006：移行は許可した実行ロールだけに再実行可能な権限を付ける。 | 移行用実行ロールと再実行可能性の配備検査。 |
| OPS-007：索引に失敗したメッセージだけを再配信し、送信・確定版・再送の依存境界を独立に検証する。 | 非同期索引の失敗だけを再配信する運用検証。 |
| OPS-008：旧形式と現形式の監査履歴を統合し、他文書の新しい履歴を索引で読み飛ばす。 | 監査索引・旧形式・規模のSQL計測。画面はOPS-051を案内する。 |
| OPS-009：800件を超える公開文書と閲覧申請を複数の一括照会で読み、文書数に比例する個別SQLを防ぐ。 | 一覧の個別SQL退行を検査する内部性能測定。 |
| OPS-010：API・索引・推論の公開版を個別に保持し、業務関数の障害だけを専用通知先へ転送する。 | 関数別配備版と障害通知先のインフラ設定。 |
| OPS-011：文書とサイトのバケットを非公開かつ世代管理付きに保ち、削除時もデータを保持する。 | バケットの非公開・世代管理・削除保護の設定。 |
| OPS-012：業務Lambdaは実行する4パッケージの全モジュールを同じ階層で配布する。 | Lambda配布ソースの配置検査。 |
| OPS-013：エンコーダーは固定したリビジョンのモデルと語彙を配布し、重みのハッシュを照合できる。 | 固定モデルと語彙・重みの配布資材検査。 |
| OPS-014：運用担当者は旧版・新版の監査を文書別に取得でき、削除したレコードのキャッシュを再利用しない。 | 保存レコードの版・文書別の整合性とキャッシュの検査。閲覧明細はOPS-051で案内する。 |
| OPS-015：同じ接続依存から再現可能なLayerを生成し、CAが欠けた配布物を拒否する。 | DSQL接続依存とCAの配布物検査。 |
| OPS-016：後片付けは全対象の実行名・所有者・閲覧範囲・版一覧を事前検証し、別組織・通常文書を保持する。 | 配備後試験用の合成データ片付け。 |
| OPS-017：本番のすべての文書操作が同じ統合SHAで完走した場合だけG6を通す。 | 同じ配備版で本番確認を完走したか判定する運用ゲート。 |
| OPS-018：同一要求の公開・索引・障害通知を追跡し、別利用者、本文、添付、認証秘密をログに混ぜない。 | 公開・索引・障害通知のログ相関検査。 |
| OPS-019：業務ログの全項目と列挙値を型から生成し、本番コードのログ出力を共通ロガーに限定する。 | ログ辞書と共通ロガーの型・ソース検査。 |
| OPS-020：障害を処理・DB・タイムアウト・外部依存・非同期に分け、正常・不正形式と機密値を除外する。 | 障害分類と機密値除外の内部判定。 |
| OPS-039：関数別の保持版と配備元を結び、未知の旧版を区別し、誤った切戻し先・別SHAと機密値を拒否する。 | 関数別保持版・配備元と切戻し先の台帳。 |
| OPS-040：全バケットで用途・暗号化・TLSを検査し、公開入口・版・配備記録の権限混在を拒否する。 | バケット用途と暗号化・TLS・権限の設定検査。 |
| OPS-041：実配備の最小記録を新規保存・再読込し、同じ版の再送を許しつつ異なる内容を拒否する。 | 実配備の最小証跡の再読込および再送検査。 |
| OPS-042：同じ条件で同じ版・権限・監査履歴を生成し、クエリの退行を検出する。 | 規模とクエリの退行を合成データで測定する性能検査。 |
| OPS-044：合成設定とソースを並べ替えても台帳が一致し、変更した方式を反映し未知の方式と秘密値を除外する。 | 暗号技術の合成設定・ソース台帳。 |
| OPS-046：配備失敗の実行URLを全状態で照合し、再実行では同じ障害を、別の実行では別の障害を追跡する。 | 配備障害と再実行の記録を照合する運用検査。 |
| OPS-047：モデル呼出しを50節・3バッチに制限し、失敗と縮退を区別して送信文字数だけを記録する。 | モデル呼び出しの上限・失敗と縮退ログの内部検査。 |
| OPS-048：入口での応答と円建て請求を対象月別に集計し、欠測・未確定・合成値を実績の合格に含めない。 | 月次の応答・請求実績と未確定値を照合する運用検査。 |
| OPS-049：合成した全資源の用途と関数をたどり、割当の境界・超過・未取得を区別する。 | 合成資源・関数の用途・割当とクォータの照合。 |
| OPS-050：合成の隔離先・時点・費用を照合し、誤指定、古い復元点による権限復活、DBと原本不一致を拒否し、実HTTPとRPO/RTOの局所実測を確認する。 | 隔離した復元先の構成と実復旧を検証する運用演習。 |
| OPS-052：障害時の空応答やHTMLでもHTTP結果を保存し、本文や認証情報は証跡から除く。 | 配備後通し試験のHTTP応答・秘匿証跡の記録。 |
| OPS-054：合成テンプレートの文字列置換から実資源の依存をたどり、エスケープと別名を依存に含めない。 | 合成テンプレートの資源依存の解析検査。 |
| OPS-055：通知を実行と相関IDで分け、一時障害後の再送では通知済みを飛ばして残りを届ける。 | 障害通知の配送再開と重複防止の内部運用検査。 |
| OPS-056：APIの全操作と配備先のログ経路を照合し、通知漏れ・再帰と配備設定の転載を防ぐ。 | API操作と配備先ログ経路の台帳検査。 |
| OPS-057：配備対象の判定だけを成功とせず、スタックの実行・出力と同じ版の本番確認がそろった時だけ完了にする。 | スタック・配備・本番確認の同版照合ゲート。 |
| OPS-058：要求IDの新規索引と旧監査を統合し、他の新規監査の走査を避け、削除と失敗を原子的に反映する。 | 監査の要求ID索引の内部物理検索と原子的更新。監査画面はOPS-059で案内する。 |
| OPS-060：並列承認の対応版と本番証跡を先に固定し、床登録前の活性化・旧版への切戻し・証跡の流用を拒む。 | 並列承認を有効化する前の本番床・証跡・切戻しの運用検査。通常画面の操作ではない。 |
| OPS-061：同一実行の重複障害だけをまとめて調査時間帯と安全な絞り込み先を示し、別相関・長大入力・通知元外を混入させない。 | 運用通知の同一相関・障害集約と安全な調査リンクの組立てを検査する運用処理。文継のログイン後画面操作ではない。 |
| OPS-062：型・実装出力式・APIとCDKの受け口を照合し、運用台帳から出力箇所・条件・重要度・対応が漏れない。 | ログ実装とAPI/CDK出力・運用台帳を照合する開発・運用検査。画面上の監査検索とは別。 |
| OPS-064：合成したAWSの入口・本文・索引・ロールを実際の参照と照合し、欠落・誤接続・古い証跡を拒む。 | 合成AWS資源の入口・本文・索引・ロール接続を検査する配備工程。新規の業務UIはない。 |
| OPS-070：合成した全資源の構築パス・用途と実管理タグを照合し、補助・タグ非対応、保持資源の論理IDを識別する。 | CDKの全資源構築パス・用途・タグ・論理IDを管理するインフラ検査。利用者向け操作画面は対象外。 |
| OPS-071：実配布フォルダとZIPの展開サイズをLambdaと付属レイヤーへ結び、未観測・版ずれ・未登録を合格扱いしない。 | 配布ZIP・レイヤーの実サイズと資源の対応を検査する配備資材管理。利用者の画面操作ではない。 |
| OPS-072：公式固定上限とアカウント固有割当を混同せず、境界値・超過・未取得・計測元不明を別々に扱う。 | AWS固定上限・アカウント割当・計測値を区別する運用容量検査。設定値を閲覧する文継画面はない。 |
| OPS-187：両形式対応OFF、同一APIの共同床登録OFF、G6後の個別活性化資材の実配置照合、床へのOFF切戻しの順だけを許す。 | 共同床と同一APIの配備順序および機能スイッチの運用条件。画面の操作ではない。 |
| OPS-188：別々の床、早すぎる活性化、床の削除・置換・旧版pin、片機能ONの切戻しを拒否する。 | 共同床の危険な撤去・置換・旧版pinの拒否。画面の操作ではない。 |
| OPS-189：成功していないG6、別の実行・試行・SHA、失効または不一致の成果物を採用しない。 | 配備済みG6・ソース・実行・証跡の正当性検査。利用者の業務操作ではない。 |
| OPS-190：表計算の有効化・継続配備で、直前の関数版、同一試行の本番操作と片付け、登録後の初回許可を照合し、証跡の取り違えを拒否する。 | 表計算の初回・継続配備で、本番操作・片付けと関数版の照合を検査する運用条件。 |
| PUB-005：公開版に対応する索引メッセージだけを遅延配信する。 | 索引キューの遅延配信の内部整合性。公開・画面表示はPUB-001で案内する。 |
| PUB-006：執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。 | 公開状態遷移のモデル再生と内部状態観測。画面操作はPUB-001、003を案内する。 |
| PUB-031：Quintの競合順を公開・閲覧のHTTPとDBで再生し、並列決定と再送の世代・監査を一意に保つ。 | HTTP・DBの競合順の形式再生。利用者導線はPUB-002、036で案内する。 |
| PUB-032：世代を省略する旧クライアントの再送で同一担当者の二段目を確定させず、最新世代でだけ続行できる。 | 世代を送らない旧HTTPクライアントの互換性。現画面の操作ではない。 |
| PUB-035：未確定の本文を公開せず、送信失敗と重複配送の後も公開監査・索引・通知を一度だけ残す。 | 送信・索引・通知の内部outbox整合性。画面はPUB-040を案内する。 |
| PUB-037：本文・版・決裁・送信・索引・通知の各中断後に別接続から確定版とキューを照合する。 | 永続化・キューの中断と再開を内部状態で再生する運用検証。 |
| PUB-194：共同床G6配布資材のないflag・異なる実行を拒み、隔離実HTTPで許可済み資材と旧クライアントの省略拒否を照合する。 | 実配備された共同床の成立前の機能有効化拒否と旧クライアント書込保護。運用・HTTP互換性の検査。 |
| PUB-465：密な台帳・疎な台帳・長文の先頭を編集し、表示範囲の移動、再集計と全ページの再組版を、初回表示・保存・再読込と分けて比較できる。 | 実機または性能測定の環境と、合成検体ごとの試験結果を検査する。 |
| PUB-467：旅費台帳と規程を無編集で戻し、部分編集後の承認版と新規作成した版をExcel・Wordで再編集し、通常保存したファイルを取り込める。 | 実機または性能測定の環境と、合成検体ごとの試験結果を検査する。 |
| PUB-468：式の値化、型・キャッシュ・図・参照先・番号・コメント・改ページの欠損を個別に位置まで判別できる。 | 実機または性能測定の環境と、合成検体ごとの試験結果を検査する。 |
| PUB-469：全84条件の実装・画面・操作と合否をたどり、対象版の実機検査が足りないときは未検証として完了を止める。 | 実機または性能測定の環境と、合成検体ごとの試験結果を検査する。 |
| QA-001：新しいパッケージを加えるときは依存できる相手を明示する。 | 配置・依存・静的な設計と正本の検査。利用者の直接操作ではない。 |
| QA-002：各パッケージは許可された層だけに依存し、画面や永続化の責務を分離する。 | 配置・依存・静的な設計と正本の検査。利用者の直接操作ではない。 |
| QA-003：別名・相対・関数内のインポートでも、許可した参照と違反を区別できる。 | 配置・依存・静的な設計と正本の検査。利用者の直接操作ではない。 |
| QA-004：レビュー担当者はHTTP検査と関連画面を往復でき、結果・画像・対応の欠落を検出できる。 | 検査証跡・秘密値除外・再現可能性を検証する開発作業。画面の業務操作ではない。 |
| QA-005：認証値を除いた実測値を証跡に残し、標準出力の原文は公開しない。 | 検査証跡・秘密値除外・再現可能性を検証する開発作業。画面の業務操作ではない。 |
| QA-006：仕様の変更がAPI詳細・スキーマ・DB定義・インフラ設定の各資料に反映される。 | 配置・依存・静的な設計と正本の検査。利用者の直接操作ではない。 |
| QA-007：レビュー担当者は日本語の対象業務と、Quintの不変条件・Leanの定理を検証対象のソースと照合できる。 | 配置・依存・静的な設計と正本の検査。利用者の直接操作ではない。 |
| QA-008：マージ判定には品質・受入・Quint・Lean・配布の各検証結果がすべて届き、固定依存環境で最終判定する。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-009：仕様生成は登録済みAPIの契約とテストに記載した受入条件を出力する。 | 配置・依存・静的な設計と正本の検査。利用者の直接操作ではない。 |
| QA-010：配布・受入・負荷・独立計測を並列で実行し、同じ実行の成果物だけを証跡に集約する。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-011：仕様の成功応答・未認証・入力エラーを照合し、本人の閲覧履歴は識別子を載せず件数と検査式を確認できる。 | 検査証跡・秘密値除外・再現可能性を検証する開発作業。画面の業務操作ではない。 |
| QA-012：基準未満のパッケージを他で相殺せず、ファイル別に実行0件と分岐なしを区別する。 | 独立カバレッジ・配布計測・資材を照合する開発検査。画面の業務操作ではない。 |
| QA-013：すべての受入条件を利用者の要求に対応させ、孤立したケースや削除された検査を検出する。 | 配置・依存・静的な設計と正本の検査。利用者の直接操作ではない。 |
| QA-014：レビュー担当者の必須ゲートは失敗・中断・未実行・欠落のどれでも止まる。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-015：異なる版・PR・実行・リポジトリの証跡や改変した成果物は受け入れない。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-016：掲載版の手編集・欠落・余剰を、空の出力先から再生成した版との差分で特定する。 | 検査証跡・秘密値除外・再現可能性を検証する開発作業。画面の業務操作ではない。 |
| QA-017：運用担当者はIDの再利用、公開操作の未対応、理由のない受入変更を検出できる。 | 配置・依存・静的な設計と正本の検査。利用者の直接操作ではない。 |
| QA-018：未登録のパッケージと規約外の配置をパス付きで拒否し、全追跡ファイルを検査する。 | 配置・依存・静的な設計と正本の検査。利用者の直接操作ではない。 |
| QA-019：試験配備の成功、異なる版の公開失敗、直前版への復旧をHTTP応答で確認する。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-020：全変更種別・不明なパスでも同じ版の必須検査が選ばれ、集約条件は実設定と一致する。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-021：証跡公開は照合済みのチェックアウト・統合イベント・一件のマージ済みPRだけを受け入れる。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-022：運用担当者は条件ごとに未実行・部分実行・検査式未実行・不合格・対象外・成功を区別できる。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-023：引き継ぎ表の17タスクは実在する正本を指し、定期検査と配備確認を追跡でき、同じmainの全検査成功を待ち、古い版は配備しない。 | 検査証跡・秘密値除外・再現可能性を検証する開発作業。画面の業務操作ではない。 |
| QA-024：公開境界の和名・入出力・副作用を生成資料に反映し、内部・第三者・生成ファイルを検査対象から除く。 | 配置・依存・静的な設計と正本の検査。利用者の直接操作ではない。 |
| QA-025：最終判定は部分実行・別版・未達と、測定対象の欠落や実行明細と集計値の不一致を拒否する。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-026：一時Git履歴への保存・無変更の再実行・欠落だけの復旧を区別し、別版や破損証跡を拒否する。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-027：通常PRは読み取り専用とし、証跡の書き込みを統合版またはmain環境で確認した復旧に限定する。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-028：Lambda呼出しの正常例を通し、SDKの引数・戻り値の誤りを両検査器で検出して比較できる。 | 直接SDK・HTTPや形式再生の契約検査。通常画面から実行する操作ではない。 |
| QA-030：JSON応答と添付のバイナリ契約を登録し、誤った成功応答と未登録の操作を拒否する。 | 直接SDK・HTTPや形式再生の契約検査。通常画面から実行する操作ではない。 |
| QA-031：依存の通常・セキュリティ更新を区別し、画像・JUnit・受入JSONの欠落や改変を検出する。 | 検査証跡・秘密値除外・再現可能性を検証する開発作業。画面の業務操作ではない。 |
| QA-032：差分で影響する検査を追跡し、全件計画に対するシャードの欠落・重複・途中失敗を拒否する。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-033：変異を検出したと判定するのは同一ケースで指定した業務上の検査式が失敗した場合に限る。 | 検査証跡・秘密値除外・再現可能性を検証する開発作業。画面の業務操作ではない。 |
| QA-034：配布コードではSQL値を束縛し、未検証のHTML、動的実行とテスト専用の依存を拒否する。 | 配置・依存・静的な設計と正本の検査。利用者の直接操作ではない。 |
| QA-035：通常・浅い取得で部分ステージを検査し、mainの削除と履歴消失を送信前に拒否する。 | 配置・依存・静的な設計と正本の検査。利用者の直接操作ではない。 |
| QA-036：失敗分だけを再実行しても各ジョブの成功した試行だけを採用し、失効・別版・重複・失敗を拒否する。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-037：配布物の不足・旧資材・内容差と準備済み依存の改変をオフラインで検出する。 | 検査証跡・秘密値除外・再現可能性を検証する開発作業。画面の業務操作ではない。 |
| QA-038：同じ障害例で修正前後の検査式と既存の正常例を照合し、誤合格・誤不合格・証跡を別々に集計する。 | 検査証跡・秘密値除外・再現可能性を検証する開発作業。画面の業務操作ではない。 |
| QA-039：固定依存の脆弱性と取得失敗を区別し、ブラウザーの一時的な取得障害だけを最大3回試す。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-040：配布対象の欠測と定数・自己比較・明らかに到達しない検査式を拒み、期待例外を区別する。 | 独立カバレッジ・配布計測・資材を照合する開発検査。画面の業務操作ではない。 |
| QA-041：複数のHTTP応答を順序と検査式で照合し、添付のサイズと空の一覧と本文なしを区別する。拒否応答の本文や認証情報を掲載しない。 | 検査証跡・秘密値除外・再現可能性を検証する開発作業。画面の業務操作ではない。 |
| QA-042：型付き要求から全条件を復元し、重複、複合、空の観測点と理由のない廃止を検出する。 | 配置・依存・静的な設計と正本の検査。利用者の直接操作ではない。 |
| QA-043：開発規則の検査先と実行を確認し、規則番号や理由のない抑止、合格扱いの未実行を拒否する。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-044：各公開操作の中断・逆順・重複と、認可の未知操作、古い所属と権限拡大を検出する。 | 直接SDK・HTTPや形式再生の契約検査。通常画面から実行する操作ではない。 |
| QA-045：第一親から形式仕様・DB移行・永続ストレージ配備・非掲載経路の検査先をたどり、履歴欠損と行移動を区別する。 | 配置・依存・静的な設計と正本の検査。利用者の直接操作ではない。 |
| QA-046：合成画面とSQLの対応では未登録の更新先、認可の欠落と主要な成功通信の欠測を拒否する。 | 検査証跡・秘密値除外・再現可能性を検証する開発作業。画面の業務操作ではない。 |
| QA-048：認証拒否・秘匿・入力拒否・内部障害の形式を検査し、OpenAPIとHTTPの対応漏れを検出する。 | 直接SDK・HTTPや形式再生の契約検査。通常画面から実行する操作ではない。 |
| QA-049：画面の短縮名と別名を解決し、移動では増えない孤立・相互再帰・循環・非公開参照を検出する。 | 配置・依存・静的な設計と正本の検査。利用者の直接操作ではない。 |
| QA-050：合成した実テンプレートから固定版・配備元を確かめ、不正な指定では合成を拒否する。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-051：配備と証跡生成は展開後の配布版を照合し、専用計測の未達や版・実行・内容の不一致を拒否する。 | 独立カバレッジ・配布計測・資材を照合する開発検査。画面の業務操作ではない。 |
| QA-052：出典の版・視点が一致し、AIの操作証跡に欠落・混入・差し替えがあれば配布しない。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-053：掲載画像がない場合や、対照の未検出、認証値やメールの写り込み、文字認識の失敗で配布前の検査を止める。 | 検査証跡・秘密値除外・再現可能性を検証する開発作業。画面の業務操作ではない。 |
| QA-054：ブラウザー試験は分割しても全工程を一度ずつ行い、画像の親工程を待ち、欠落・重複・別の実行を拒否する。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-055：画面の計測は同じ版・全工程の実行明細だけを受け入れ、空や別版を拒否する。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-056：4工程の計測を独立に記録し、生成物や空の計測を合格に混ぜない。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-057：Lambda配布生成は単体と固定ロックからの実ビルドを別々に判定し、未達・欠測・別の版を拒否する。 | 独立カバレッジ・配布計測・資材を照合する開発検査。画面の業務操作ではない。 |
| QA-058：実pytestで未到達の直接検査を拒み、補助関数の同じ行や期待例外を混同しない。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-059：二度実行した行や分岐を一度だけ数え、未計測ファイルと別局面の分母を保つ。 | 独立カバレッジ・配布計測・資材を照合する開発検査。画面の業務操作ではない。 |
| QA-060：件数が同じでも異なる位置は混ぜず、片方の局面や実行明細が欠けたら止める。 | 独立カバレッジ・配布計測・資材を照合する開発検査。画面の業務操作ではない。 |
| QA-061：実行結果がないか、全ファイルの分岐分母が空の場合は、比率を出さない。 | 独立カバレッジ・配布計測・資材を照合する開発検査。画面の業務操作ではない。 |
| QA-062：集計結果に実行した局面を記録し、すでにある結果を上書きしない。 | 独立カバレッジ・配布計測・資材を照合する開発検査。画面の業務操作ではない。 |
| QA-063：どの局面も同じファイルを欠かした場合や、同名の異なるソースを使った場合を拒む。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-064：規程の提案・承認・判定・再現がそろうときだけ、実行位置の和集合を集計する。 | 独立カバレッジ・配布計測・資材を照合する開発検査。画面の業務操作ではない。 |
| QA-065：閉じた証跡に既存と追加導線の実行局面をそろえ、配布元と異なる記録や加算した集計を拒む。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-066：計測に必要な資材だけを固定URL・ハッシュで取得し、内容やパスが異なる資材を拒む。 | 独立カバレッジ・配布計測・資材を照合する開発検査。画面の業務操作ではない。 |
| QA-067：通常版・計測版の利用集計は別々のDBとポートで走り、終了時に両方停止する。 | 独立カバレッジ・配布計測・資材を照合する開発検査。画面の業務操作ではない。 |
| QA-068：境界検査の拒否内容は掲載せず、実行した式と経路が違う応答を拒否する。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-069：デモの9場面を3つの幅で比べ、切り抜きや誤った版・差し替え画像を証跡に載せない。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-070：同じ409を観測しただけでは合格にせず、同じ見た目の別経路と実行していない検査式を拒む。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-071：同名の画面モジュールも配布・実行観測・網羅率で別々の相対パスを使う。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-073：本番の確認に使うChromiumをAWS認証前に起動し、準備失敗時は配備を始めない。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-074：配布・公開証跡の照合だけを測り、同じ下限で行・分岐の未達と測定漏れを拒否する。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-075：独立計測の保存前に元データ・変更版・試行を再照合し、違う結果を証跡に入れない。 | CIの実行・必須ゲート・別版や欠落の判定。利用者の直接操作ではない。 |
| QA-076：同じパッケージが合格しても、規程判定・文書取込み・網羅率検査器の単体計測が下限未満・未取得なら拒否する。 | 独立カバレッジ・配布計測・資材を照合する開発検査。画面の業務操作ではない。 |
| QA-077：実CLIの各局面の文脈・実行位置・同版を独立照合し、別領域での相殺や子プロセスの欠測を拒否する。 | ツールCLIの実行文脈・同版・計測漏れを照合するCI検査。 |
| QA-078：実配布・再生成・不正資材拒否の各局面を同版の生成物と照合し、CLIの欠測や異なる分母を拒否する。 | フロントエンドのビルド・再生成と欠測、別分母の拒否を行うCI検査。 |
| QA-091：OpenAPIに制約を持つURL入力の正常・最小最大・不正境界を照合し、拒否時のJSONと全保存行の不変を確認する。 | URL・OpenAPIパラメータ制約と全記録の不変性を照合するHTTP契約検査。 |
| QA-092：OpenAPIのURL制約変更、拒否・競合・依存先障害の応答掲載漏れ・検査未実行を独立に検出する。 | 不正HTTPの応答・失敗時記録とOpenAPIの独立整合検査。 |
| QA-093：下書きのUTF-8サイズ・添付合計・名前重複と規程観点の個数・重複を実HTTPとOpenAPIで照合する。 | HTTP本体の業務境界とOpenAPIの照合。画面の入力はUI-083・087・075で案内する。 |
| QA-094：内部障害が実HTTPの500になり、部分更新を残さず、再実行で初めて確定する。 | 内部障害時のHTTP500・原子性・再実行を隔離した技術試験。 |
| QA-095：実在する非公開文書と不存在文書は同じ404を返し、権限外の操作は403で、添付・識別子・変更を残さない。 | HTTP403・404を直接呼ぶ境界および情報非開示の検査。 |
| QA-096：同じ全導線を1・2並列で一度ずつ実行し、時間・独立ポート・依存の記録の欠落や改変を拒む。 | 独立した全導線の並行計測の実行分母・時間・記録を照合する品質検査。 |
| QA-097：成功・限定再試行・OS依存・恒久障害・終了コード不一致・時間切れを診断に保存し、失敗を成功と扱わない。 | ブラウザー依存ファイル取得の限定再試行と診断記録の検査。 |
| QA-098：キャッシュは固定資材の取得だけを省き、再取得・改変拒否・同じ配布・全検査を保つ。 | 固定配布資材のハッシュ・キャッシュ再利用を確認する開発検査。 |
| QA-099：相対・別名・短縮importを解決し、実際の登録以外を入口として扱わない。 | 配布対象のコード参照・別名解決と入口判定の静的検査。 |
| QA-100：CI・Gitフック・HTML/CSS・Nodeの参照を追い、入口を外した資材と未利用画像を検出する。 | CI・フック・HTML/CSS/Nodeと未利用画像の参照到達性の静的検査。 |
| QA-101：同一SHAの比較結果と失敗根拠を保存し、未比較の棚卸しを差分合格と混同しない。 | 同一SHAでの到達性比較と未比較・合格の区別を検査する開発条件。 |
| QA-102：間接実装・fixture・資材・操作登録から当時の受入IDへ逆引きし、根拠のない影響・変更理由を確定扱いしない。 | 過去の実装変更・資材から当時のACへ逆引きする履歴管理の検査。 |
| QA-103：機能追加・変更を要件・検査先に結び付け、影響なしの根拠欠落や受入IDの付け漏れを拒否する。 | PRで根拠と変更対象・受入検査を宣言する開発ゲート。 |
| QA-104：追加導線では実測と通常版を別DBで動かし、並列承認の明示機能有効化をその導線だけに限定する。 | 追加ブラウザーの合成DB・機能flag・計測を分離する試験工程の検査。 |
| QA-110：OpenAPIの経路を画面起点または明示された非画面用途に分類し、実通信未観測を区別する。 | OpenAPI経路と画面起点の棚卸し・未観測の区別。利用者導線の独立CI検査。 |
| QA-111：同名添付の公開切替前後・古い画面・再読込・承認取消で、取得版、応答本文、実SQLと確定行を照合する。 | 閲覧者の実通信受入とSQL・確定行を照合する品質ゲート。閲覧操作の案内は各ACCESS・KNOW条件に置く。 |
| QA-112：管理・公開・通知の実通信と確定物理行、原本、外部境界を照合し、欠測・余分な更新・取消後の送信を拒否する。 | 管理者・公開・通知の実通信とSQL・原本を照合する品質ゲート。利用者操作は各OPS・PUB条件に置く。 |
| QA-113：CDK appの実在する兄弟モジュールを両起動経路からたどり、任意のスクリプト名や不一致の別名を入口にしない。 | CDK起動経路の兄弟モジュール import の解決と偽入口を拒否する依存・配備設計検査。利用者の業務画面操作ではない。 |
| QA-114：全業務HTTP入口を合成SQLiteで実行し、許可対象の物理行・確定版・拒否時の副作用と未実測の箇所を照合する。 | 業務HTTPの合成DB実行と許可された確定行・版・拒否副作用を比較する開発品質検査。各業務操作の案内は既存条件にある。 |
| QA-115：既知種別の未登録更新・別行の確定・拒否後の書込み・証跡欠落を許さない。 | 未登録更新、拒否後書込み、証跡欠落を検出する検証機構の条件。新規の画面操作はない。 |
| QA-116：閲覧資格と版を照合し、共有先・分類・添付・表操作の正常値と境界で誤った情報を保持しない。 | 独立単体テストの正常値・境界・異常系による純粋ロジック検査。既存の文書・権限・表の画面案内とは別の品質指標。 |
| QA-117：並列承認の設定から実行順を解決し、偽の承認履歴と不正PNGを拒否し、権限エラーの状態を区別する。 | 承認順・表紙画像・認可とエラーの純規則を開発時に独立単体計測する条件。利用者の操作手順ではない。 |
| QA-118：利用停止確定後の全公開操作を実HTTPで拒否し、本人・管理者を問わず保存行が変化しないことを確認する。 | 全公開APIで利用停止時の拒否とDB内部故障を合成HTTP・確定行で検査する開発品質条件。日常画面操作ではない。 |
| QA-119：全公開操作が共通DB開始障害時に内部情報を隠した500応答を返し、永続状態を変更しない。 | OpenAPIの入力参照・認証条件・エラー母集団と実行証跡を照合する開発検査。日常画面操作ではない。 |
| QA-120：固定した全本文入力モデルの必須・長さ・型・列挙・入れ子の不正境界を各HTTP操作で拒否し、保存行を変更しない。 | 全本文入力モデルの必須・型・長さ・選択値とエラー応答の実HTTP検査。 |
| QA-121：正常な最大値・旧入力互換性と連絡先取得の明示条件・依存先障害を実HTTPの応答・ヘッダー・副作用で照合する。 | URL入力の正常・上限と連絡先の取得条件・依存先障害の実HTTP契約検査。 |
| QA-122：不存在の対象・参照先の404と古い世代の承認試行409を全保存行の不変・訂正後の正常な応答まで照合する。 | 対象不存在・試行の世代競合と入力エラー本文の実HTTP・OpenAPI照合を開発時に行う条件。利用者の操作手順ではない。 |
| QA-123：検査元と実行された直接検査を照合し、不正な元・重複・未実行を拒否して、URL入力の制約欠落を検出する。 | 受入証跡・入力台帳・SQL観測・暗号資材の独立単体検査と欠測拒否。利用者の操作手順ではない。 |
| QA-124：閲覧申請の実通信と認可担当、確定世代、再申請履歴、理由、監査索引を照合して欠測・誤更新・古い承認を拒否する。 | 閲覧申請の役割別操作と確定行・実通信を照合する品質ゲート。利用者操作は各ACCESS条件に置く。 |
| QA-125：検索・本文・質問引用・個人棚の全通信と版・確定行を照合し、古い引用の取得や別対象の更新を拒否する。 | 検索・閲覧・AI引用・本人棚の実画面HTTPと確定行・原本を照合する開発検査。画面の操作案内は既存業務条件に紐づける。 |
| QA-126：実行元・再試行・要件変更・再生成・公開証跡を独立期待値で照合し、欠測や改変を拒む。 | 証跡生成・形式範囲・要求・公開前マスキングと実行元の独立単体検査。利用者の操作手順ではない。 |
| QA-127：表計算の型付き値・書式・正規化容量の正負境界を公開と本人下書きの両HTTPで照合する。 | 表計算入力の型・文字数・数値・正規化した保存上限を実HTTPと確定行で照合する品質検査。操作案内は個別の表計算条件に置く。 |
| QA-128：必須ゲート・画面工程・証跡復旧の実際の入口で、欠落・失敗・別版・意図しない上書きを拒む。 | 品質ゲート・画面試験工程・証跡復旧の独立検査と異常時拒否。利用者の操作手順ではない。 |
| QA-129：個人下書き復元・属性付き申請・差戻し・取下げ・受付・最終承認の実通信と新版・確定行を照合する。 | 執筆・差戻し・取下げ・受付再公開・最終承認の全実HTTPと確定行を検査する品質ゲート。既存の業務条件の操作案内とは別。 |
| QA-130：公開HTTP全経路の独立入力台帳、拒否の対応先、未実測応答の表示を別々に照合する。 | HTTP公開契約の全操作・本文スキーマ・拒否証跡の独立単体検査。利用者の操作手順ではない。 |
| QA-131：組織・全体設定の名簿範囲、設定世代と業務確定行、削除確認を実通信と照合し、欠測・誤更新を拒否する。 | 名簿・全体設定・組織変更の実通信と確定行を照合する品質ゲート。利用者操作は各ACCESS条件に置く。 |
| QA-132：同一の配布版で表計算有効の全局面と無効版を別に記録し、欠落・別実行・水増しを拒む。 | 表計算有効版のブラウザーPythonの行・分岐を通常版と分けて集計する品質検査。操作案内は表計算の各条件にある。 |
| QA-135：保存形式v1が同じでも、新型を読める実配布資材とG6の共同契約が一致しなければ床登録・活性化・切戻しを拒否する。 | 新旧保存形式の実配布資材とG6・共同床の識別子を照合する品質ゲート。利用者の画面操作ではない。 |
| QA-136：有限保存モデルの再申請履歴・決定理由・二人の個人領域を実HTTPと確定したSQLite行で対応させる。 | 保存形式の有限モデルとSQL確定行を対応させる品質検査。既存の処理案内は各業務条件に置く。 |
| QA-137：入力の矩形数、貼付UTF-8容量、編集容量、正規化した保存容量は別の境界。 | 表計算の矩形入力5,000個と貼付・保存容量の独立境界を確認する品質検査。操作案内は表計算の条件に置く。 |
| QA-138：権限で先に候補を絞り、文書・通知・検索の旧応答同値と名簿の各ページの実SQL・読取量を保証する。 | 文書・通知・検索・名簿の実HTTP候補削減・権限・索引実行計画の開発検査。利用者の操作案内はPUB-041・PUB-052等に紐づける。 |
| QA-139：設定世代・組織確認票・周知・問い合わせ・規程評価・監査出力の確定記録を実HTTPで照合し拒否時の副作用を防ぐ。 | 設定・組織・問い合わせ・周知・監査・規程評価の有限モデルと確定行を照合する開発品質検査。 |
| QA-140：同じ合成本人の認証クレームでも、ブラウザー証明不足・別トークンの証明は全操作で拒否する。

Gatewayが検証済みとする合成クレームだけをASGI入口に設定し、製品のprincipalを差し替えない。
CognitoによるJWT署名そのものの検証をこの試験で行ったとはみなさない。 | 合成された有効な認証クレームについて、全操作のブラウザー証明の欠落・不一致を実HTTPで拒否し、保存行の不変性を確認する品質検査。 |
| QA-142：一覧の旧API利用者・新API利用者の契約を、生成OpenAPIから独立した期待値と照合する。 | 一覧の旧既定値、能力通知、経路の独立契約と新旧の実操作証跡を照合する品質検査。操作案内は一覧の業務別条件に置く。 |
| QA-143：正規のAPI・公開・索引ログだけを配信条件に沿ってまとめ、不正相関の順序・壊れた一行・再送で通知を失わない。 | 障害通知の相関・順序・購読条件と異常入力を照合する運用品質検査。画面操作はOPS-063で案内。 |
| QA-144：独立Wasm純処理は全配布分母と実行fixtureを照合し、別環境・欠測・品質未達を拒む。 | 配布Wasmの純処理を通常UI・CPythonと別に実行し、欠測と品質未達を拒否する開発検査。新規利用者操作なし。 |
| QA-145：公開時も実モデルの識別子と順位・誤案内・回答保留を別の指標として照合し、不足や改変を拒む。 | 配布モデルの版・検索順位・誤案内・回答保留と公開時証跡の欠落を開発時に検査する。利用者操作はKNOW-006等に紐づける。 |
| QA-146：合成の本文保護・キュー再受信の実測が欠けたり旧版関数を指したりした場合を拒否し、本番G6を代用しない。 | 合成環境の本文とキュー設定、同一メッセージ再受信、現行関数参照、実配備G6との区別を検査する。 |
| QA-147：作業版・閲覧状況のページ、作成復帰、整形原文の各業務案内と実追試の同時欠落や誤リンクを拒む。 | 新しい利用者の操作案内・個別実画面・実行観測の同時削除や誤リンクを拒否する品質検査。利用者操作はQA-133・QA-134・QA-141等に紐づける。 |
| QA-148：公開履歴の旧版読取と監査確定の間で編集資格が失効した場合に、原本を返さず監査を増やさない。 | 固定公開履歴の読取り直前に資格が失効した場合の実通信・SQL・確定行を照合する開発品質検査。 |
| QA-149：転送の中断・転送後の不一致・復元点自身への上書きを拒否し、同じ復元点から実DBと原本を再復元できる。 | 隔離復旧の転送中断・不一致・再試行の検査であり、通常の利用画面を対象にしない。 |
| QA-150：artifactのraw入力契約と台帳を独立照合し、正式生成前の欠測・余剰・誤分類を拒否する。 | CIの生成元成果物と再生成前raw入力の完全一致、欠落・過剰・重複・改変拒否を確認する開発検査。利用者の操作ではない。 |
| QA-151：実ZIPの展開量と関数当たりのレイヤー数を分け、用途タグ欠落・重複、境界超過と破損ZIPを拒否する。 | 合成資源の管理タグと付属レイヤー数・配布ZIP内容を確認する構成・配備検査。 |
| QA-152：固定公開履歴の役割・失効・公開事実・版所有を独立期待と実HTTP/監査行・不変原本で照合する。 | 固定公開履歴の現在の編集権限・公開監査・版所有をCedar候補と実HTTPで照合する。利用画面の操作手順ではない。 |
| QA-154：同一要求IDにまたがる多数の文書を現在の所属で一括照合し、旧形式・同時刻・遅延確定・失効の全頁と出力を実HTTPで確認する。 | 多数文書にわたる監査の実HTTP・実SQL計画と認可、旧形式、並行更新を開発時に独立検査する。利用者操作はOPS-059等に紐づける。 |
| QA-155：編集者の固定公開履歴と拒否時の確定行・版資材を照合し、派生証跡を再取得時にも確認する。 | 編集権限の公開履歴取得、版・認証・派生結果の拒否と確定行・監査を独立HTTPで照合する品質検査。 |
| QA-156：旧本文のキー集合を変えず、表の固定版の引用位置・監査・失効時の不変性を確認する。 | 旧本文引用と新表計算引用の応答形、権限境界、確定監査と非開示情報を実HTTPで照合する品質検査。 |
| QA-157：引用原文を見出し・箇条書き・表・コード・添付の表示位置へ一意に対応させ、曖昧な引用は節だけを示す。 | 引用の原文と整形表示の位置対応、重複した根拠の非強調、添付操作を独立検査する。利用者操作はUI-054・UI-055に紐づける。 |
| QA-158：公開・個人下書きの入力規則・条件書式・保護範囲の偏りのない負例と最大値を実測する。 | 表計算規則の型・同時成立・最大値を公開と本人下書きの実HTTPで拒否・読戻・保全確認する品質検査。 |
| QA-159：明示型・validator・DOM操作から当時の条件を逆引きし、無関係な型・普通のメソッド・コメントを候補にしない。 | 文脈管理型・明示された検証器・画面操作の静的依存を過去の要件へ結び付ける検査。 |
| QA-160：編集時の安全なHTTPリンクだけを原文と対応づけて表示し、認証情報・危険形式・コード・画像は文字として保つ。 | 外部リンクの表示と明示操作、危険なURL・埋込み・自動通信の拒否、原文と引用位置を独立検査する。利用者操作はUI-053・UI-054に紐づける。 |
| QA-161：同名者の招待再送、本人訂正の別タブ、連絡先の同期失敗、停止と新しい主体での再参加を実セッションと確定行で照合する。 | 合成認証・外部照会と実HTTP・確定行で再送、別タブ、停止、再参加時の同一性と非公開属性を確認する開発検査。操作案内はACCESS条件に置く。 |
| QA-162：配置の入力境界、旧形式の保護、可視性と権限を公開・本人下書きの実HTTPで照合する。 | 表計算の複数シート配置・旧版維持・明示削除・権限と検索の境界を公開と本人下書きの実HTTPで確認する品質検査。 |
| QA-163：通知の出力先は設定されたロググループとLambdaが生成する形式に限定し、異常な短い名前とクエリを転記しない。 | 障害通知に含めるログストリームの構文と固定配備元・秘密非転載を検査する開発条件。運用者の操作案内はOPS-063に紐づける。 |
| QA-165：執筆・審査と利用状況の先頭・中間・末尾で認可済み候補だけをSQLで取得し、旧順序、必須索引、読取行と返却量を検査する。 | 執筆・審査と利用状況の実ページの権限付きSQL・読取量・転送量・計測と退行を確認する開発条件。画面操作はQA-141に対応する。 |
| QA-166：安全リンクを実際の執筆操作から同じ公開版へ保存し、案内の画面・役割・試験の欠落を拒否する。 | 整形編集での安全リンク作成・危険URL拒否・再保存・公開読取と原文同一性の開発検査。実ユーザー操作案内はUI-053に対応。 |
| QA-167：書込み・SQLの未登録別名や動的呼出しを静的台帳から消さず、既存の実参照と正規API定義を維持する。 | 保存先の書込み・SQLを未登録の別名・反射で実行する静的漏れを拒否する開発検査。利用者の操作手順ではない。 |
| QA-168：取込正本のファイル型・安全上限・値変換同意と旧添付の不変性を独立に照合する。 | 表ファイルの実形式・型・変換同意・資源上限・原本添付と版の保全を独立の合成ファイルと実HTTPで検査する品質条件。 |
| QA-169：同じ世代の二つの並列段階を同時送信しても一票だけが確定し、再試行と別文書を分離して全段階後だけ公開・閲覧を許可する。 | 同じ世代の並列承認と再試行を独立した実HTTP入口・確定行で照合する品質検査。利用者の操作案内はPUB-051・ACCESS-045に対応する。 |
| QA-170：条件固有の観測点と指定役割の入口を維持し、原画・赤枠・実画面の欠測や形式・寸法不一致を拒否する。 | 条件別の案内と実行観測点、画像原寸、役割別入口の欠落を拒否する開発品質検査。通常画面の利用者操作は各業務条件に紐づける。 |
| QA-171：互換性床は保存段階の型・派生版証跡・新しい表計算正本と内部依存を実配布資材で特定し、欠落や動的依存で登録できない。 | 保存段階、表計算と派生版証跡の読取り正本・配布資材の内部依存を照合する品質検査。業務操作ではない。 |
| QA-172：指定版の再取得で公開範囲と版を照合し、許可された範囲のみ安全に書き出す。 | 公開済み表の選択・再認可・CSV/Excel/SVG/印刷の変換と秘匿を独立に検査する品質条件。 |
| QA-173：複数シートの新形式を両機能停止後も読み、版・式・集計・グラフ・非表示・権限を保ち暗黙の変更を拒む。 | 複数シートの原本を両機能停止状態の実HTTPで読取り、版・集計・非表示・権限を保つ互換性品質検査。 |
| QA-175：認可済み候補・版別メタデータ・作業と監査のページを独立した権限境界の単体で照合する。 | 文書一覧の認可・ページ・版別分類・監査範囲を独立単体で確認する品質検査。 |
| QA-176：応答消失後の同一再送は一度の確定だけを返し、変更入力・権限・版・競合の副作用を独立に検査する。 | 個人下書きの真正な同一再送・変更拒否・競合・失効と保存原本の不変性を実HTTPで確認する品質条件。 |
| QA-177：明示登録した分岐なし正本だけを実Coverage.pyと静的解析で照合し、C0不足・偽の0分岐・欠落を拒む。 | 実ソース解析と独立単体の行・分岐明細を比較し、分岐なしの明示登録でも行の下限を守る品質検査。 |
| QA-178：本物のNodeで案内の観測点を計測し、未実行分岐・重複の一部・未読込・別ソースを成功範囲から区別する。 | Nodeの実行範囲と操作観測点を開発時に照合し、未実行・未計測・一部実行を区別する小実証。全ブラウザー工程や個別アサーションの成功を代替しない。 |
| QA-179：旧版と新版それぞれの集計・グラフの証跡、承認差分と旧比較元の現在権限を照合し、未公開・欠損・改変を拒む。 | 公開版の派生証跡・比較元の権限・変更差分を独立単体で確認する品質検査。 |
| QA-180：性能の達成・未達と測定対象を分離し、欠測や偽p95、秘匿対象入りの実測票を受理しない。 | 合法な固定表のp95を生実測値から再計算し、欠測・偽達成・不正な計測環境と機密の混入を拒否する品質条件。 |
| QA-181：表示用の表根拠と保存入力を、固定原本・非表示・破損・上限・型の独立単体で検証する。 | 表計算の根拠出力と保存入力の許可・拒否・上限を独立単体で照合する品質検査。 |
| QA-182：各HTTP操作の認証と本文外形の不正を区別し、拒否で確定行・物体・応答ヘッダーを変更しない。 | 全操作の未認証・本文外形・JSON媒体・拒否ヘッダーと保存原本不変を実HTTPで検査する品質条件。 |
| QA-183：通知・問い合わせ・名簿・本人連絡先・監査・組織変更は現在の権限、正確な範囲、世代を照合する。 | 通知・問い合わせ・名簿・本人連絡先・監査・組織変更を独立単体で検査する品質検査。 |
| QA-184：明細名の実Grid境界とバックエンド保存契約をCPythonで照合する。 | 新規明細名の必須・Unicode 200文字境界と保存原本を同じモデルで照合する品質条件。実操作はUI-211〜215を参照。 |
| QA-185：同じ有効対象への主体別拒否を停止アカウントの共通拒否と区別し、秘匿応答と保存原本を確認する。 | 主体別の全体設定・所属・公開・規程の拒否と所属名簿の秘匿を確定行・物体・HTTP応答から独立に検査する品質条件。 |
| QA-186：表計算原本と版の対応、保存前検証、旧形式の消失防止、承認試行と実決定を独立に照合する。 | 表計算原本の保存整合性・承認試行・担当による決定を独立単体で照合する品質検査。 |
| QA-187：実在要求・作業版・承認条件の公開範囲を正負HTTPと確定行で独立に照合する。 | 組織と本人の履歴・問い合わせ、作業版添付、承認担当不成立の実HTTPと全操作の主体別403/秘匿404/正常登録を照合する品質条件。 |
| QA-188：公開・個人下書き・認可・監査の実業務をI/OとHTTP配送から独立して再生する。 | 公開・個人下書き・認可・索引・監査の実業務を通信配送と保管I/Oから独立して検査する品質検査。 |
| QA-189：全Python正本を単体・専用・未登録に重複なく分類し、同じソースと測定証跡の作成元を照合する。 | 全正本の独立単体・専用計測・未登録、ソース指紋と証跡作成元の分母を照合する品質検査。 |
| QA-191：配備障害の起票再試行・受入条件の重複と欠落・掲載画像の機密検査を独立した外部境界で確認する。 | 配備障害の起票、要求対応の厳密照合、画像の機密候補を独立単体で検査する品質条件。 |
| QA-192：既定数値だけ一行にし、元の書式・値・明示折返し・縦書きは変更しない。 | 閲覧中の数値・式結果・ピボットの既定折返しを型から判断し、明示折返し・縦書き・保存値を保持する品質条件。実閲覧と一時再描画はUI-213・UI-278・UI-280の隔離操作で確認。 |
| QA-193：配布版の再確認・月次実績の未確定・隔離印刷の漏えい・検証利用者の限定削除を独立単体で拒否する。 | 配備版再試行、合成月次、隔離印刷、検証利用者の操作限定を独立単体で照合する品質検査。 |
| QA-194：明細名のUnicode境界と空白を純Gridと共有正本で照合し、拒否後の原本を保持する。 | ブラウザーの純Grid処理で明細名の必須・Unicode 200文字・空白境界を独立に照合する品質検査。業務操作はUI-211〜215を参照。 |
| QA-195：開発規則・配備画像・隔離復元の証跡を実ファイル、同版の指紋と独立した欠測・改変例で検査する。 | 開発規則・掲載画像・隔離復旧の同版と誤記録を独立単体で検査する品質条件。 |
| QA-196：リンクのラベルに太字・マーカーを付けても原文・整形・引用・安全なリンク先の対応を失わない。 | リンクラベルの原文・整形表示・引用位置・安全なURI・添付再認可を同じ書式で照合する開発検査。利用者操作はUI-053・UI-054・UI-055に対応。 |
| QA-197：規程の判定照合・競合結果・公開再生・認可モデルの入出力境界で、欠落・誤判定・変異の見逃しを拒否する。 | 形式証明器の受領側で操作順・判定・競合・期待値・変異失敗の誤受理を独立単体で検査する品質条件。 |
| QA-198：別セッションの相互停止・剥奪と本人訂正の競合を実通信と確定行で照合し、最後の管理者を維持する。 | 実認証入口を通る二つの合成主体の同時停止・剥奪と本人訂正の競合を確定行で照合し、最後の管理者と監査上の同一性を維持する検査。操作案内はACCESS条件に置く。 |
| QA-199：配備前後の公開版・切戻し床と検証利用者の一時作成・削除を隔離したSDKとHTTP境界で検査する。 | 公開版・共同床・検証利用者の作成と削除・異常終了を隔離SDK境界で検査する品質条件。 |
| QA-200：監査の読取中に別HTTP要求が確定しても同じ検索時点で整列し、遅着・所属失効後の全頁と出力を拒否する。 | 実HTTPと独立DB取引を同時進行させ、監査の検索時点・遅着・所属失効・出力記録を開発時に検証する。利用者操作はOPS-059で案内する。 |
| QA-201：ブラウザー取得の限定再試行と案内観測範囲の実計測で、別資材・不正通信・未観測を成功から除く。 | Chromiumの一時取得障害と案内のNode実行範囲を区別し、別資材・異常・未観測の誤合格を拒否する品質条件。 |
| QA-202：ページ取得中の掲載停止・所属取消を最新境界で反映し、再構成中の再競合は全一覧経路で拒否する。 | 一覧取得中に掲載停止・所属取消を実HTTPで確定させ、最新の認可・件数・競合応答と確定行を確認する。既存の一覧操作案内に対応する開発検査。 |
| QA-203：画面操作の独立受領検査が区間の欠落・重複、別画面の照会条件と認可正本の欠損を成功扱いしない。 | 画面からの通信・SQL・読取所有者の受領結果について未登録・欠落・別の照会と副作用を拒否する品質条件。 |
| QA-204：実合成の購読・起動・SNS配送権限を一続きで確認し、複数障害の再送と秘密の非転載を検証する。 | 実合成の通知配送権限と複数障害・再送・秘密非転載を隔離したSDKで検証する開発条件。実メールや実AWS操作ではない。 |
| QA-205：Cedarとの比較用の全役割・段階・公開履歴のJUnit受領で属性欠落・拒否時更新・別版・二重計測を拒否する。 | 独立認可の実測JUnit受領で役割・属性・公開履歴・拒否時の副作用を検査する品質条件。 |
| QA-206：合成の混在バッチと隔離キューの実測を欠測にせず、本文・キューのTLS限定参照が崩れた構成を拒否する。 | 実合成のTLS限定参照と模擬SQSの混在バッチ部分失敗・再受信上限・隔離キュー移送の配備前検査。実AWSや本番G6とは別。 |
| QA-207：保存先の実SQLite単体観測とページ計測の証跡受領で、未確定更新・物理版・未登録SQL・別条件と不足を拒否する。 | 保存先のSQLite実観測・頁計測・証跡の検査式から別の確定行・未実行・誤った計測を拒否する品質条件。 |
| QA-208：実CDK合成の関数・レイヤー資材をバケットとキーで照合し、保持用途・設定予約数と実アカウント割当を区別する。 | 実合成の配布バケット・キー・展開量、保持用途と設定予約数の境界を検査する開発条件。アカウント固有の割当は未取得。 |
| QA-209：画面操作のSQL観測・証跡の集約・配布版切戻しを独立したASGIと局所ファイルから検証し、未知の記録・誤公開を拒否する。 | 局所画面のASGI通信観測・証跡集約・配布版の誤同一視と切戻しを独立単体で検査する品質条件。 |
| QA-210：複数先行の条件外段階と全段階を省略した層でも合流を早めず、所属変更後は旧申請を保存したまま新経路で再申請できる。 | 条件外の複数先行合流・全中間層省略・所属変更後の旧申請保持を独立HTTP・確定行・Quintで照合する品質検査。画面操作はPUB-051・ACCESS-045の案内に対応する。 |
| QA-211：通常版と隔離版の製品資材・同一試行・案内画像・撮影登録を欠測や異版・複製・機密境界の誤表示から守る。 | 隔離表計算の案内・純Wasm受領・通常配布との同一ソースと試行を独立単体で検査する品質条件。 |
| QA-212：表計算の下書き再送・拒否と索引異常・中断・再配送の実SQLを公開版・確定行・原本から独立に照合する。 | 表計算下書きの同一再送と拒否、非同期索引の破損・中断・再配送を実SQLと確定原本で照合する開発検査。 |
| QA-213：本番検証の同版・失敗時片付け、引継ぎ案内、型検査の誤検出や起動失敗を独立境界で検査する。 | 同一配備検証の片付け、運用案内の版、SDK型検査の正常例と誤型を独立境界で検査する品質条件。 |
| QA-214：並列公開・閲覧の段階選択を独立許可表、最新所属、先行票、実HTTPと確定行から双方向に照合する。 | 並列承認の段階・先行票・最新所属と独立Cedar候補を実HTTP・確定行から照合する開発検査。 |
| QA-215：全形式シャード・実装観測の版固定、固定依存監査の入力と取得失敗の拒否を独立した実ファイルと実行境界で検査する。 | 形式検査の全シャード・実装観測と依存監査の固定入力、取得失敗を独立単体で照合する品質条件。 |
| QA-216：同一版を二つの独立HTTP入口で編集しても本文・二表・参照位置が混ざらず、競合・旧形式・破損時に原本と確定値を保持する。 | 二つの独立HTTP入口の同時保存、本文と表・グラフ配置の不整合、同版DBと原本、旧形式切戻し・破損復元を照合する品質検査。利用者操作はPUB-187・PUB-190・UI-188で案内する。 |
| QA-217：検索モデルの配布を固定ロック・取得元とバイト指紋で照合し、誤取得やサイズ超過を独立した資材で拒否する。 | エンコーダーの固定依存・配布資材・指紋とサイズ上限を独立単体で照合する品質条件。 |
| QA-218：Native旧新版と添付の固定版を別主体・現権限・実HTTP・監査行および不変原本から照合する。 | 表計算の旧版・新版・添付の固定IDと失効後の認可を独立Cedar候補と実HTTP・監査行で照合する開発検査。 |
| QA-219：Gitの実CLI正常・拒否・局面別測定の受領と画面配布の再生成、異なるソースの誤採用を独立単体で検査する。 | Gitと画面配布の専用CLI全局面、同版明細、拒否条件の単体検査。 |
| QA-220：同じ合成業務の判断票・取消・失敗再試行を実復元で確認し、隔離外の親リンクとRPO/RTO・未実行記録の改変を拒否する。 | 隔離した合成DB・原本の同じ復元点から判断票・取消・中断再試行及びRPO/RTO証跡を検証する。実災害・実AWS演習とは別。 |
| QA-221：Lambda生成計測のGit正本・単体・再生成・出力指紋を分離し、余剰資材・誤った版・失敗ケース・上書きを拒否する。 | Lambda・DSQL Layerの独立計測、Git正本、再生成と成果物の誤同一視を拒否する品質条件。 |
| QA-222：通常撮影の全バイト・実行試行・生成元を照合し、実OCRの未完了や配布原本の変更を拒否する。 | 通常撮影の同一版・同一試行・取得元artifact・原本全量とOCR陽性対照を結合し、未完了や改変を拒否する独立した開発工程の品質条件。 |
| QA-223：CDK用途・保持タグ・実ZIP展開量と資源上限を独立した合成資材で照合し、未取得実績と偽の余裕を区別する。 | CDKの管理用途・保持方針・配布容量・割当根拠・依存関係を独立単体で検査する品質条件。 |
| QA-224：外部確認の不正形と実障害を503と区別し、本人の確認済み連絡先だけを公開し招待の誤確定を防ぐ。 | 招待と本人連絡先の依存先異常・型不整合・再試行・応答契約を実HTTPと確定原本で照合する開発検査。 |
| QA-225：SQLiteの合成件数・索引・検索順序・権限・ページ・予算とCLIの失敗境界を独立照合する。 | 合成文書・監査のSQLite実測とAPI・Lambdaのログ経路および実出力式の独立品質検査。 |
| QA-226：初回登録から廃止・復元不能版をまたぐ固定IDの再利用を拒否し、同名検査や重複IDの誤帰属を防ぐ。 | 読取可能な第一親履歴を通じた固定IDの生涯・復元不能版後の再利用・同名検査の曖昧性を検査する開発条件。 |
| QA-227：専用ブラウザー計測器は隔離起動・固定資材・全導線の証跡を拒否条件込みで一件ずつ処理する。 | ブラウザー計測器の隔離・固定依存・各局面の同版照合・並列記録を単体で独立検査する条件。 |
| QA-228：Markdown書出しは実表示と同じ値を出し、通貨・ゼロ表示・式エラー・縦棒と逆斜線でも原本と書式を変更しない。 | Markdown書出しの値・数式・書式と原本不変を照合する品質検査。利用者操作はUI-188・UI-190で案内する。 |
| QA-229：表計算専用計測のすべての分割・局面・幅・試行の配送と、別観測の取り違え拒否を照合する。 | 表計算専用計測の独立分割・全局面・幅・配布指紋・集計の同版品質条件。 |
| QA-230：推論の分割ごとの件数と次元を照合し、壊れた対応の索引を根拠に使わない。 | 推論バッチの件数・次元と公開節の索引対応を開発時に検査し、利用者の検索・引用はKNOW条件へ紐づける。 |
| QA-231：隔離表計算の全工程、各幅、共同OFF、配布指紋と失敗時の証跡拒否を単体で独立照合する。 | 表計算隔離ブラウザー計測器の全工程・再現元・共同OFF・障害拒否を独立単体で確認する条件。 |
| QA-232：添付・属性・カバー・表の送信内容と実HTTPの保存結果を照合し、不一致を保存完了と扱わない。 | 下書きの添付・属性・カバー・表の送信内容と保存結果の一致を実HTTPと独立応答不一致検査で照合する開発検査。 |
| QA-233：受入項目の全収集・正しい対応・同じSHAの目次を、別版・余分・不正画像・CLIでも拒否確認する。 | 受入証跡の収集・検査結果・画面・同版目次の独立単体検査。 |
| QA-234：外部本人照合が無効・曖昧・通信欠損なら招待と連絡先返却を確定しない。 | 外部本人照合の無効・曖昧な応答と通信欠損時の非更新・非開示を開発時に検査する。 |
| QA-235：変異実行器は新しい隔離コピーの正常→指定assert失敗を実pytestで観測し、別失敗・欠測を拒否する。 | 独立pytest実行による正常・変異・指定失敗・別理由・未実行の品質検査。 |
| QA-236：並列・表計算の認可証跡受領器の実ソースを独立単体へ明示し、未登録の分類と区別する。 | 並列認可とNative版認可の証跡受領器を個別の独立単体下限・同版ソース分類へ登録する開発検査。 |
| QA-237：実Gitの同版資材・型import分離・配布源・欠落と改変の拒否を照合する。 | 到達性の共有配布正本・実Git・資材・型import分離・別版拒否の独立単体検査。 |
| QA-238：要求ID索引と原本の矛盾や旧判断の別版混線を拒み、正しい旧形式を保持する。 | 監査索引と原本の対応および旧版判断の結合矛盾を開発時に検査し、利用者の監査操作は既存OPS条件へ対応づける。 |
| QA-239：純fixtureの変換・例外・復元・実行在庫と記録器の境界を照合し、実Wasm合格とは分離する。 | Wasm純処理ランナーのfixture変換・復元・実行在庫・位置正規化を独立単体で検査する条件。実Wasmは別。 |
| QA-240：実API・SQL・物理行から画面通信を区別し、異型・非正規・偽造した証跡を集約時に拒否する。 | 実APIとSQLを記録する画面対応表の全経路・保存先・応答型・非画面通信の独立検査。実ブラウザー区間証跡とは区別する。 |
| QA-241：正常の配布一覧と実位置正規化、別位置・欠測・再開finallyをCPython host境界で確認する。 | ブラウザー計測器の正規化・配布位置・欠測・越境拒否と再開を独立単体で検査する条件。 |
| QA-242：変換した文字列だけの部分強調を表示片にし、原本・数式・引用用文字列・再書出しを変えない。 | Markdown変換時の明示的な部分強調と元文字列・表示値・書式の独立照合。利用者操作はUI-187・UI-190で案内する。 |
| QA-243：専用source3本の分母・SHA・実モデル原本と別実行・欠測・水増しを拒否する。 | 実encoder検査器3本の同版専用位置・配布実測原本・静的分母・下限を照合する条件。 |
| QA-244：実行SQL全体と固定のSQL・DDLを照合し、未登録の結合・別種別・直接更新を拒否する。 | 物理DDL・SQL定数・直接呼出し・SQLite実実行SQLの全体形状を開発時に照合する。 |
| QA-245：履歴の実親不一致・当時の不明定義・明示対応の誤帰属を成功扱いしない。 | 実Gitの第一親・要件影響候補・曖昧参照・欠落理由を独立単体で検査する条件。 |
| QA-246：全入力台帳の実ソース箇所を部品・入力・イベントの抽出表と照合し、欠落した補助入力を拒否する。 | 全入力宣言の台帳と実ソースからの部品・動的入力・表示の抽出を独立照合する条件。実ブラウザー操作の全組合せとは別。 |
| QA-247：画像・受入ID・案内の別目的を混同せず、重複・不明条件・未登録画像を拒否する。 | 案内と受入条件・画像・役割入口の対応、未登録と曖昧な操作参照を独立単体で照合する条件。 |
| QA-248：受入条件の直接検査は正本と実観測位置へ接続し、例外観測を迂回した条件や直接検査なしを拒否する。 | 全受入条件の直接例外観測・正本対応・直接検査の欠落と迂回を拒否する開発条件。 |
| QA-249：合成の既知位置・原本で同一実行と共同床の登録・活性前の実Git互換を照合する。 | 旧版・新版の同じDB互換CLIの実位置と原本・旧版/実行元・下限を照合する開発検査。 |
| QA-250：選択・キー・寸法・本文位置の実ブラウザー観測を登録し、軸と値の取消・未確定入力による行列操作の拒否を照合する。 | 表計算の選択・キー・寸法・本文位置の専用隔離ブラウザー観測と独立単体の開発検査。利用者操作はUI-191・UI-192に対応し。 |
| QA-251：HTTP証跡の掲載範囲と業務観測の型を、実アプリから独立した入力で検査する。 | HTTP実測証跡の期間限定掲載・機密除去・独立した業務観測の型と欠測を検査する条件。 |
| QA-252：部分強調の明示表示書式だけを保存し、公開版・引用・CSV/XLSXの型と原本を保持し、式や旧UIで誤解釈しない。 | 部分強調の公開版・引用・Excel/CSV出力と互換性の独立HTTP検査。利用者操作はUI-187・UI-190で案内する。 |
| QA-253：合成復元の実行CLIは確定した隔離先と同じソースの実測だけをファイルに封印する。 | 隔離合成復旧の実CLIと確定DB・原本・時点・RPO/RTO・予算・未計測を独立測定する開発検査。 |
| QA-254：未指定の閲覧条件を保持した試行が実保存と一致し、進行中の公開・閲覧承認と別文書を混同しない。 | 省略した設定の保全・明示解除と公開閲覧の進行中経路を試行の実SQL・確定保存で区別する開発検査。 |
| QA-255：架空の位置明細は検査器の単体期待値。実Motoの実測合格を表さない。 | 実Moto合成経路と合成構成の独立位置・ロック・実行源を照合する開発検査。本番AWSは別。 |
| QA-256：全受入条件から案内・撮影元・操作名・実行計画・結果原本への対応を照合し、誤結合と未実行を拒否する。 | 全条件の案内撮影元と操作名、実行計画・実結果・証跡への対応を独立照合する条件。実ブラウザーの操作結果とは別。 |
| QA-257：設計生成の配布・直接依存・保護・容量を独立の既知入力と実正本の双方で確認する。 | 設計生成の実配置・依存・容量・保護・形式出典と独立境界を検査する開発条件。 |
| QA-258：共通Markdown・引用の原文対応、安全リンク、下書き保存応答の純境界を実表示文字と独立期待値で照合する。 | 編集・閲覧で共通のMarkdown正本、リンクの安全境界、引用位置、節と属性、保存応答の一致を独立純処理で照合する開発品質検査。業務操作は編集・引用・下書きの条件に置く。 |
| QA-259：公開生成器の独立境界試験。各別検査器は既知入力に対する結果を返し、本物のG5成功とは区別する。 | 公開設計・実測証跡生成器の独立入出力・検査順序・欠落と表示の境界を検査する開発条件。 |
| QA-260：全方向の辺・色見本・連続描画・承認版の検査を登録し、保存辺の一意性と取消を独立に照合する。 | 罫線の辺・色・線幅・連続描画・実承認・印刷の専用隔離ブラウザー観測と独立単体。利用者操作はUI-195・UI-196に対応し。 |
| QA-261：フィルターの取り違え・通知実測欠損・実メールの混同・別版を拒否する。 | 合成障害配送の既存実測とフィルター境界・未実行範囲・位置封印を独立照合する開発検査。 |
| QA-262：閲覧権取消が頁・引用候補・本人通知の読取り中に確定した場合も最新の許可範囲に絞る。 | 閲覧権取消中の文書ページ・通知・参照候補の実SQLと最新の許可範囲を照合する開発検査。 |
| QA-264：正式の全体計測は独立単体・専用の未登録を拒否し、全生産元・成果物を必須検証へ接続する。 | 全正本の独立単体・専用計測の未登録を正式品質ゲートで拒否し、必須生産元と成果物を照合する開発条件。 |
| QA-266：合成経路の入口権限・配備資材・索引起動を正本から照合し、実モック成功とは別に構成不一致を拒否する。 | 合成資材と配布資材の入口起動権限・キュー起動・信頼関係の構成照合。実AWSの起動・権限判定や本番G6の代替ではない。 |
| QA-268：二幅の部分強調・同版・値と実PDFの照合、旧案内分母を保った独立stageを欠測・偽観測から守る。 | 部分強調の二幅実画面・同版・PDF・抽出原本を既存の必須隔離工程へ接続し、不一致や欠測を拒否する品質検査。利用者操作はUI-187・UI-262で案内する。 |
| QA-270：実出力ログの行ID・外側実行ID・時刻が対立した場合は別実行に結び付けず、正規原本・通知の再送識別子を維持する。 | 障害通知の同一ログ行の矛盾・実行IDの対立・調査時刻と再送識別子を独立合成ログで検査する条件。実環境の運用者権限は対象外。 |
| QA-272：実CPythonのパッケージimportと実行環境固有の分岐を同一正本で計測し、Wasmとは合算しない。 | 表計算の実CPythonパッケージimport経路とWasm側の別実行経路を同一正本に結び、環境固有の実行分母を合算しない開発品質検査。 |
| QA-274：Excelの宣言された値と書式部品だけを取り込み、部品不整合と不正保存で下書き・原本・公開版を変えない。 | Excelの宣言部品への厳密な型・値復元、壊れた関係参照と不正下書き／新版の拒否、添付原本の保全を独立確認する品質条件。 |
| QA-276：同じ版・試行でも別撮影の案内を混ぜず、producerダイジェスト表記差とHTTP断片の欠損を拒む。 | 同版の案内成果物でも異なる撮影原本・重複した生成元・欠損HTTP断片または観測範囲を拒む開発条件。利用者の直接操作ではない。 |
| QA-278：出力不能の文字を事前に形式別に知らせ、他形式と修正後の正規値・原本を保つ。 | 出力不能文字を形式個別に事前判定し、他形式と正規値・原本を保つ独立品質検査。利用者操作はUI-260で確認する。 |
| QA-280：管理数式の明示取消・再計算と参照先を同じ正本で照合し、実ブラウザーの結合観測を登録する。 | 管理数式の結合・解除・取消・参照再計算、分断拒否と専用隔離ブラウザー観測の開発検査。利用者操作は結合の受入条件に対応し。 |
| QA-282：構築パスの独立記録・資源種別・実参照・厳密な計測分母を照合し、既定枠を実アカウント残量に置き換えない。 | 構築パスの独立合成記録・依存先・容量結果の型と未取得割当を照合する条件。実AWS枠の取得とは別。 |
| QA-284：中間と最終の承認票で同じ申請原本・派生証跡を検証し、破損時の票・公開・下書きを確定させない。 | 申請版の原本、表計算結果と派生方式を中間・最終承認の直前で照合し、故障時の票・監査・公開状態・旧版保全を実HTTPと確定行で検査する品質条件。 |
| QA-288：案内と撮影を別工程で実行しても、全HTTP・全遷移・全5工程を同じ版・試行・撮影原本からだけ結合する。 | 撮影と案内の同一版の結合を検査する開発条件。利用者の直接操作ではない。 |
| QA-292：紙面の実測高から手動・自動改ページ、結合・見出し・グラフを一つの計画で欠落なく確定する。 | 紙面寸法に基づく手動・自動改ページと原文・結合・罫線・見出し・グラフの欠落防止の独立品質検査。UI-262で物理印刷を確認する。 |
| QA-294：現在の公開ポインタと版の所属・公開状態を照合し、異版と未承認の根拠を検索・回答・索引に混ぜない。 | 公開ポインタ・所有文書・版状態の束縛、別接続の返却前変更、索引再試行を実HTTPと確定行で照合する品質条件。 |
| QA-296：文書一覧の他文書版混入と索引由来の本文偽引用を拒み、原本照合後の失効も確認する。 | 公開一覧・通知・参照の版所属、通常本文索引と引用原本の一致・返却前の失効を独立実HTTPと確定行で検査する品質条件。 |
| QA-298：表・グラフ・ファイル取込だけで使う必須項目は本文の保存契約を変えず、誤入力を保持し該当欄へ戻す。 | 表名・グラフタイトルと代替説明・取込元の操作時必須表示と訂正を保存モデルと照合する品質条件。業務操作は既存の表計算・グラフ・取込案内を参照。 |
| QA-302：全画面APIを応答項目・区間実通信・別保存先契約に結び付け、未実測を合格へ流用しない。 | 全画面APIを成功応答項目、実区間、別の保存先契約と結び付ける品質索引。未区間化を明示し、業務画面の新操作とは扱わない。 |
| QA-304：全案内の登録観測点を実Nodeの分割工程で計測し、未実行範囲・別版・欠測・改変を区別する。 | 全案内の実行範囲の分割・結合・同一版判定を検査する開発条件。利用者の直接操作ではない。 |
| QA-306：表計算の条件付き入力と関数候補は操作に必要な項目を明示し、正本が拒む値を保持して該当項目へ戻す。 | 表計算の条件付き必須・範囲・選択値を同じ保存契約で検査し、誤入力の復帰を確認する開発条件。既存の規則・集計・グラフ・取込・出力案内に対応。 |
| QA-308：お気に入りと承認タスクの取得後に別要求で権限が失われた場合も旧主体への投影を返さない。 | お気に入りと閲覧承認タスクの取得中に実HTTPで権限・担当所属を失わせ、最新の独立許可期待と確定行を照合する品質条件。 |
| QA-310：検査の相対・関数内importとfixtureの間接変更をPRに対応付け、歴史的未追跡を現況と混同しない。 | PRの静的検査依存変更と複数公開操作の対応漏れ、歴史的未追跡と現行候補の区別を検査する履歴品質条件。 |
| QA-312：タブを非表示にして消去した会話は遅れて届いた回答で復活せず、表示に戻ると操作終了後に再確認する。 | 質問応答中にタブを非表示にした場合の応答世代失効・再認可・古い回答非表示を独立純検査と実HTTP遅延で確認する品質条件。利用者の質問操作はUI-066・UI-067の案内に対応。 |
| QA-314：本人情報の読取中停止、同じ世代の訂正、招待再送と訂正・停止の競合を確定行で区別する。 | 本人情報の読取と停止・訂正、同じ世代の訂正、招待再送と訂正・停止の競合を実HTTP・確定行で開発時に検査する。操作はACCESS条件の案内に置く。 |
| QA-316：数式・検索・連続入力・別シート参照と損失同意は、実行時だけ必須にし、訂正する欄と入力原本を保持する。 | 数式・検索・連続入力・別シート参照・取込同意の必須表示と訂正位置、確定前の保存拒否を確認する独立品質検査。既存の数式・一括操作・複数シート・取込案内に対応。 |
| QA-318：レビュー規程の承認・引用拒否/確定・同版判定再現・資格拒否の区間と確定行を欠測や誤更新から守る。 | レビュー規程の提案・承認・根拠選択・誤引用拒否・確定・再現と権限拒否を全区間実通信・実SQL・確定行に結び付ける品質条件。 |
| QA-320：公開・閲覧の確定判断にはJSON真偽値だけを許し、型外の値で旧公開版・申請・監査を変更しない。 | 公開・閲覧承認の真偽値をJSON型と実HTTP・確定行で照合し、型外の決定を拒否する開発時の検査。承認操作は既存の利用者向け案内に置く。 |
| QA-322：閲覧方式と規程への適合判定をJSON真偽値に限定し、誤入力で公開範囲や検査結果を変更しない。 | 閲覧方式と規程適合判定のJSON真偽値を実HTTP・確定行・固定原本で開発時に検査する。利用者の操作は既存の文書・規程案内に置く。 |
| QA-326：表計算の支援技術・編集確定・列削除取消・実横移動を三幅ブラウザーの実導線へ固定する。 | 実ブラウザーのAXツリー、Tab確定と移動、列削除取消、表内横スクロールと本文の位置を隔離三幅で確認する品質条件。利用者操作はUI-191・UI-192に対応。 |
| QA-328：直前版の原本・識別・派生証跡を失ったときは、本文だけの再編集で表を消失させず復旧後にのみ保存できる。 | 直前の公開・審査版の原本・所属・表計算及び派生証跡の欠損を実HTTPで拒否し、復旧後の正常保存と旧版保持を検査する品質条件。利用者操作はPUB-187・PUB-190・UI-188で案内する。 |
| QA-330：シート名と行列数は操作別の項目へ誤りを戻し、未保存の表の取消を確認しない限り原本と編集中内容を保持する。 | シート名・行列数・寸法・固定数の必須と訂正位置、表の未保存取消の確認と無送信を検査する独立品質検査。 |
| QA-332：本人履歴から受付・再送・競合拒否・引継・回答・本人確認の区間と確定物理行を欠測や誤更新から守る。 | 本人履歴から受付・再送、担当競合拒否・引継・回答・本人完了の全通信と確定行の照合を行う品質条件。 |
| QA-334：組織作成と入力拒否、閲覧集計・所属失効拒否、監査・公開通知を確定行と全通信の欠測から守る。 | 所属条件の組織作成と入力拒否、閲覧集計・監査・公開通知の全通信および確定保存先の照合を行う品質条件。 |
| QA-336：保存値と抽出・並べ替えの誤入力を業務拒否から区別し、既存正本で拒否した値と元版を保持する。 | 実セル・TSV・置換・明細と集計の抽出/並べ替え入力を既存型契約と照合し、項目誤りと保存・認可境界を分離する品質検査。 |
| QA-338：全画面APIの成功区間を正式集約で必須とし、契約と証跡の同時欠落・未タグの成功を拒否する。 | 全画面APIの成功区間が正式集約の必須条件であること、区間と証跡の同時欠落や単なる通信成功を拒否することを検証する品質条件。 |
| QA-340：表や添付の原本だけが残った不完全な版は、本文・作業比較・履歴・添付とも部分返却せず復旧を求める。 | 不完全な版の本文・比較・履歴・添付の部分返却拒否と原本復旧後の実HTTPを開発時に検査する。利用者操作は既存の公開版・添付案内に置く。 |
| QA-342：回答待ちに読み進めた原文の位置と次の質問を保ち、PCでは引用した文と回答を並べて読める。 | 同じ文書の版を表示した質問の正常・期限切れ・通信失敗・再試行と原文の節位置、失効時の応答境界を隔離検査する品質条件。利用者操作はUI-066・UI-067の案内に対応。 |
| QA-344：実行環境の実import先で値・抽出・計算・集計・表示・拒否を同じ業務入力から独立観測する。 | CPython packageと実配布Wasmの独立入口で7つの表計算正本を業務入力から検査。版や実行環境を合算せず、値・明細・集計・グラフ・上限・拒否と原本不変を確認する開発条件。 |
| QA-346：旧168認可ケースの実属性取得元・物理行版・拒否時差分を受領し、欠落・付替え・過剰変更を拒否する。 | 認可候補の旧168ケースに対し実HTTP直前の所属・トークン・担当・受付属性と確定物理行版の欠落・付替えを拒否する品質条件。 |
| QA-348：全体・部署・プロジェクトの未知担当設定を公開・閲覧の両経路で拒否し、既存の進行中申請と原本を保持する。 | 全体・部署・プロジェクトの未知担当設定の拒否、実SQLの巻き戻しと公開・閲覧の旧申請保持を照合する品質検査。 |
| QA-350：実保存した表のセル内改行・表示値・縦棒を同じMarkdown列に書き出し、旧版・未変換表・閲覧取消を維持する。 | 表計算の表示値をMarkdownへ書き出すときの改行・列境界、同一公開版・旧版・別表・権限取消を実HTTPと原文で開発時に検査する。操作はUI-187・UI-188の案内に置く。 |
| QA-352：管理表の確認済削除だけを版に残し、他表・旧版・参照中グラフ・再試行・未許可操作を保護する。 | 管理表の明示削除、削除記録と別表・グラフの参照、旧版原本、保存再試行・権限の境界を実HTTPで独立検査する。表の削除操作はUI-187・UI-188の案内に置く。 |
| QA-356：再質問で閲覧できなくなった引用を消し、表示中の文書への質問に別の版で回答しない。 | 質問の再表示前に旧・新引用版を現在権限で照合し、失効・通信障害・旧API互換と許可済み根拠を隔離検査する品質条件。利用者操作はUI-066・UI-067の案内に対応。 |
| QA-358：罫線・色・集計・グラフ・印刷の入力誤りを対象欄に結び付け、訂正前の元値と公開版を変更しない。 | 罫線・書式の色・集計軸・グラフの文字や寸法・条件書式・印刷の入力を正本に照合し、誤入力の訂正と元版不変を検査する。 |
| QA-360：全変異の原本位置は実ソースで一意とし、複数の欠測や重複を全件報告して実行前に拒否する。 | 変異対象の原本の全件・一意性を実行前に照合する品質検査。 |
| QA-362：製品の16msタイマーを実CPython loopで実行し、取消・順序・例外をWasm実UIとは独立に観測する。 | セル確定の16msタイマーの取消・呼出順・引数保持・例外を独立実loopで検査する開発条件。実Wasm・画面操作・性能の標準実測とは別。 |
| QA-364：確認済み連絡先の外部照合後に本人行を読む途中で停止・訂正が確定しても、古い情報を返さない。 | 確認済み連絡先の外部照合後の本人情報読取と停止・訂正の競合を実HTTP・確定行で開発時に検査する。操作はACCESS条件の案内に置く。 |
| QA-366：JSON数値の整数だけで世代・版・引用節を指定でき、型違いの指定で確定行と原本を変えない。 | 世代番号・版番号・引用節のJSON整数型を実HTTP・確定行・原本で照合する開発時の検査。 |
| QA-368：全明暗の案内原画・赤枠は対象の外周に新たな不透明赤画素がある場合だけ採用し、別部位の変化・既存赤色・透明色・寸法不一致を拒否する。管理数式結合の4操作も両幅の実画像定義に結ぶ。 | 操作案内の実画像に対象位置の赤枠画素が存在することと隔離管理数式の撮影登録を検査する開発条件。利用者操作はUI-034・UI-197の案内に対応。 |
| QA-370：同一行の二重更新と同じSQL文の追加実行を、既存登録への重複吸収として見逃さない。 | 同一行の重複書込み・同じSQL文の追加実行を開発時に検出する。 |
| QA-372：障害の要求IDと業務相関IDを記録の有無で分け、旧配送識別子・調査時刻を維持し、出力条件の変更を検査する。 | 実行ID・業務相関IDの欠測と旧配送識別子を独立に照合し、出力条件が変わった場合に運用台帳の再レビューを要求する品質検査。 |
| QA-374：メニュー取得中の所属・管理権限・利用資格の取消を確定した後に旧属性を返さない。 | 組織メニューの読取り中に所属・管理権限・分類値の公開範囲・利用資格を変更して最新の許可範囲と確定行を実HTTPで検証する開発検査。 |
| QA-376：入口の生成秘密値への参照と、設定不良時も認証入口で拒否する実HTTP境界を独立照合する。 | 合成構成における入口秘密値の生成・同一参照と、空欄・欠落した設定でのAPI・ログイン入口拒否を独立検査する。本番の秘密値解決は別。 |
| QA-378：実資源種別ごとのタグ構造・項目を区別し、不正な形状やタグ非対応資源を管理済みとしない。 | 合成資源のタグ構造・対応項目・用途タグを開発時に照合する。 |
| QA-382：長い日本語の横棒項目名を描画領域に収め、完全値・元明細・系列色を保持する。 | 横棒グラフの長い項目名を描画範囲内に収め、完全値・同一版・画像とCSV出力を維持する。操作案内はUI-223。 |
| QA-384：既存リンクは入れ子にせず、変更・拒否・取消・履歴・保存と公開同一性を実際の編集導線で照合する。 | 既存リンク内のリンク先変更、本文・複数リンク横断・危険URL・取消、履歴、同一原文の保存・再読込と公開版を独立実ブラウザーで照合する品質検査。利用者操作はUI-053。 |
| QA-388：ページ取得の旧新比較と作業版・利用状況の同版証跡を必須化し、原標本・p95・計測漏れ・退行を拒否する。 | 一覧の実SQL・読取量・原時間標本とp95・比較証跡を開発時に照合する。 |
| QA-390：配備対象の直接ログを拒み、型付き出力とツール・テスト・通常のファイル処理を区別する。 | Lambdaの自社配布ソースから型付きEventを経ない直接ログ出力、入口出力条件の不整合を検出する開発検査。AWS実行ログそのものや運用者の権限確認は別。 |
| QA-392：旧添付とUnicode名の実取得・必須ヘッダー、版指定・閲覧失効時の原本不変を照合する。 | 添付の実UTF-8ファイル名・キャッシュ禁止・バイナリ、拒否時のヘッダーと確定原本の不変をOpenAPIと実HTTPで照合する。利用者操作は既存の添付案内。 |
| QA-394：実公開OpenAPIの認証契約と入力訂正の実関数を独立観測し、要件影響の明示候補を保つ。 | 実公開OpenAPIの認証・権限ラッパーと入力訂正の実関数を独立DOM境界で照合する履歴品質条件。画面操作はUI-057。 |
| QA-408：固定版の全OS依存を独立照合し、未導入の署名済み導入と実Chromium起動を必須にする。未知・欠落は成功にしない。 | 固定ブラウザーの全OS依存を事前照合し、未導入時だけ既存導入処理を行い、実際の起動と日本語DOMまで確認する開発条件。 |
| QA-409：既存表の実削除に必要な案内・撮影・保存結果を削除や誤リンクから守る。 | 既存管理表削除UI-188の操作案内・個別撮影・保存結果照合の欠落と誤リンクを拒否する開発条件。利用者の直接操作はUI-188に対応。 |
| QA-411：数値の連続変更と取り消しで、式・参照先・集計・グラフが全件計算に一致し、保護と計算上限を守る。 | 数値変更時の計算・履歴・保護と全件再計算の同値性を確認する品質検査。操作案内は大きな表の条件に置く。 |
| QA-413：並列承認・表計算の独立合成HTTP観測を版・試行・利用者・実結果に拘束し、旧証跡や本番への転用を拒否する。 | 並列承認・表計算の機能別合成HTTP証跡を版、試行、役割、実観測に結び付け、誤用を拒否する開発条件。本番有効化や直接操作ではない。 |
| QA-416：片付け対象全件の不整合・版一覧異常・DB操作失敗は外部削除0、部分削除とcommit失敗は未完として残し、同一主体の再実行で残分だけを消す。 | 既存検証片付けの全対象・原本版一覧の事前照合と部分失敗を合成SQLiteとfake原本で検証する開発条件。利用者の直接操作ではない。 |
| QA-428：開発者は分割した全導線の通信・原画・赤枠と実行範囲を同じ版と試行で漏れなく照合できる。 | 通常撮影の分割、実行区間、全画像、通信と計測を集約する開発工程。利用者の直接操作ではない。 |
| QA-511：検証担当者は主張から検査式・実通信・SQL・移行・変異・モデルを逆引きし、古い試行や未実行を拒否できる。 | 実行原本から各主張を逆引きする検証工程。利用者の操作手順を持たない。 |
| QA-512：検証担当者はテスト本体の関数・SQL発行と保存操作をケース単位で観測し、引数や別ケースの混入を防げる。 | 検査本体の実行箇所を計測するpytestの検査。画面外で完結する。 |
| QA-513：開発者は全入口、物理スキーマと収集ケースから主張の適用範囲を照合し、仮定のすり替えや検査式の削除を検出できる。 | HTTP・非同期・DB・検査式の独立した分母の照合。利用者が操作する対象ではない。 |
| QA-514：設計者は承認・取消・所属・版の有限領域で許可と拒否の証人、矛盾、未分類、空虚な規則を区別できる。 | 有限入力と判定規則の照合は画面操作に依存しない。 |
| QA-515：検証者は共通の誤りと片側だけの誤りを判別し、実測の転記・副作用確認の削除・常成功への置換を拒否できる。 | 業務例から導く期待値と検査式の独立性を検査する。 |
| QA-516：検証者は許可と拒否の全有限入力について実際の承認、取消、版と保存結果・送信待ちを独立の業務例と照合できる。 | 合成DBで業務処理と保存結果を再生する。 |
| QA-517：検証者はIDと版の所属、必須項目と型、NULL、参照先、削除済み添付枠への書き戻しを検査できる。 | 保存項目と参照制約の検査は画面操作を含まない。 |
| QA-518：検証者は実SQLiteの読取列と保存内容、返却の過剰や欠落、別経路の代用、禁止された同値更新を検出できる。 | 実SQLiteで読取列・対象行と応答の差替えを検査する。 |
| QA-519：受入担当者はHTTP・キュー・再送と全配備入口に必須・許可・禁止を割り当て、欠測や余分な読書きを区別できる。 | 操作別の許可台帳と同一実行のSQL照合を検査する。 |
| QA-520：永続化担当者は同じ種別とIDを重複登録できず、別種別の同一IDを維持する。 | 隔離SQLiteで実行したSQLと確定行を照合する。 |
| QA-521：永続化担当者は内容がNULLの行を確定できない。 | 隔離SQLiteで実行したSQLと確定行を照合する。 |
| QA-522：同じ物理版を読んだ後発の接続は先発の確定行を上書きできない。 | 隔離SQLiteで実行したSQLと確定行を照合する。 |
| QA-523：保存者は内容更新と同時に対象行の物理版だけを一つ進める。 | 隔離SQLiteで実行したSQLと確定行を照合する。 |
| QA-524：利用者は同じIDの文書と個人情報を取り違えない。 | 隔離SQLiteで実行したSQLと確定行を照合する。 |
| QA-525：一覧を読む人は現在所属しない公開先の文書をページに含めない。 | 隔離SQLiteで実行したSQLと確定行を照合する。 |
| QA-526：処理が途中で止まれば削除済みの行も他の接続から元のまま見える。 | 隔離SQLiteで実行したSQLと確定行を照合する。 |
| QA-527：移行担当者は閲覧世代補填の直後に停止しても旧形式のまま再開できる。 | 隔離SQLiteで実行したSQLと確定行を照合する。 |
| QA-528：旧文書の閲覧世代だけを既存の読み取り規則の初期値で補う。 | 隔離SQLiteで実行したSQLと確定行を照合する。 |
| QA-529：移行担当者は既存の閲覧世代と文書以外の行を一切書き換えない。 | 隔離SQLiteで実行したSQLと確定行を照合する。 |
| QA-530：検証担当者はSQLの単独欠陥を狙った検査式と確定行で判定し、別の失敗や未判定を除く。 | SQLの欠陥注入と検査式の対応をCIで検査する。 |
| QA-531：検証担当者は補填と版記録の前後を観測し、未知の読取形式には更新をかけない。 | 旧形式と新形式の補填境界を隔離SQLiteで検査する。 |
| QA-532：検証者は到達できるすべての連続二遷移を最短の初期化列で再生し、各段階の確定行と照合できる。 | 申請と取消の連続する業務操作を独立接続で検査する。 |
| QA-533：開発者は判定の境界と取消の列を欠測させ、同じ入力から生成した二つの回帰を実際に実行できる。 | 未観測から再生成した回帰をpytestで実行する。 |
| QA-534：開発者は正常系の水増しや境界の一致、独立条件、連続二遷移、検査式の欠測を拒否できる。 | 実装から独立した仕様網羅率を検査する。 |
| QA-535：検証者は違反の種類を保つ最小入力と最短の操作部分列を求め、再現不能・未決・変異を区別する。 | 反例の最小化と回帰生成の冪等性を検査する。 |
| QA-536：業務担当者は双方の確定順で管理者、承認、失効、返却、再配信の同期点と対象外データの不変を確認できる。 | SQLiteの独立した読取点で両順を検査する。 |
| QA-537：決定者は承認確定後に応答が届かなくても同じ内容の再送で監査・通知・世代を増やさない。 | 確定後の応答を失った場合の同一要求を再生する。 |
| QA-538：運用者は模擬SQLSTATE競合の取消と、送信後の応答消失で重複し得る外部配送を区別できる。 | SQLSTATE競合と外部キューの応答消失を模擬する。 |
| QA-539：検証担当者は古い判定による許可、競合成功、二重履歴、同期点の欠測、過剰再送と応答消失の誤分類を拒否する。 | 同期点、確定行と外部送信の限界を検査する。 |
| QA-540：管理担当者は現行のDDLと権限文の前後で停止しても別接続で再開し、元の全行と権限を保持できる。 | 実DDLと合成権限で停止と再開を検査する。 |
| QA-541：二重起動で先発と後発が利用ロール未作成を観測しても、重複を失敗として再実行し、補填も一度に保つ。 | 二重起動を別接続で再生する。 |
| QA-542：移行担当者は未補填だけを更新し、全停止位置で補填と版が同時に確定するか旧形式に戻ることを確認できる。 | 版記録と補填を隔離SQLiteで検査する。 |
| QA-543：利用者は共同読取床と現行版で移行前後の本文と添付を読み、旧画面の再送、権限外の読取を拒否される。 | 実Git版を展開してHTTPと確定行を検査する。 |
| QA-544：運用担当者は停止・補填・再適用・旧画面再送・権限・共同床の欠落や差替えを検出し、実環境の未測定を区別できる。 | 移行の停止位置、配備版と合成実測を検査する。 |
| QA-545：検証者は全モデルの到達数と探索完了を区別し、未登録・除外・未完走・不正な反例を拒否できる。 | 有限グラフの列挙と完走はCIの検査であり、利用者操作を伴わない。 |
| QA-546：利用者は生成途中のITFによる期待値の改変、名前や操作の入替え、状態欠落を検出できる。 | モデルの反例とトレース順序はCIが照合する。 |
| QA-547：検証者は実行版、試行、コマンド、型検査、ログ、名前付き実行と実装の確定順を再照合できる。 | 生成コマンドと同版証跡の再検査はCI内の処理。 |
| QA-548：検証者は名前付きの閲覧、公開、競合操作を別DBで確定し、Quintの各段階と独立例に照合できる。 | 公開や閲覧の案内とは別の、形式仕様からのDB再生試験。 |
| QA-549：審査者は比較元の型や遷移の差替え、結論を前提にする改変、証明の省略を拒否できる。 | 証明の型と命題差替えは開発用の検査。 |
| QA-550：検証者は公理、依存版、独立カーネル、型の負例の欠落・取違え・実行失敗を検出できる。 | カーネルと公理・推移的依存の再検査は利用者操作を伴わない。 |
| QA-551：審査者は同一SHAの命題・依存ログと実装照合を公開し、旧原本、異なる試行や未実測を拒否できる。 | 比較元と実装再生の同版照合をCIで実行する。 |
| QA-552：検証者は実SQLの物理キー、NULL、所属候補、重複、競合と拒否後の全行を独立例と照合できる。 | SQLの返却・保存行と抽象意味の照合は合成DBで実施する。 |
| QA-553：検証者は実装だけ・変換器だけの条件削除、バインドの取違え、未知構文、旧スキーマを拒否できる。 | 発行文と変換処理の独立した欠陥注入は利用者操作の対象外。 |
| QA-554：審査者は証明した発行位置と未証明を区別し、旧SHA、誤った命題、未検査のSQLを公開前に拒否できる。 | Lean命題と実DBの検査原本の再照合はCI内で実施する。 |
| QA-555：撮影担当者は隔離した新規合成環境でのみ素材を作成でき、禁止入力や異常の後に素材が残らない。 | 合成専用の撮影環境と破棄の検査は利用者の操作案内に含めない。 |
| QA-556：検証者は全手順の時刻、位置、原本、役割と同じ文書・申請世代・公開結果を独立して照合できる。 | 撮影目録と承認の世代照合は証跡の内部検査である。 |
| QA-557：閲覧者は同じ版で照合した二分岐の動画を取得でき、字幕のずれ・復号異常・別原本を検出できる。 | 字幕と配布原本の再検査は検証工程であり業務操作を追加しない。 |
| QA-558：開発者は比較元の全規則と採否を確認し、適用規則の削除や理由・担当の置換を検出できる。 | 開発規則の比較と採否を検査し、画面操作を伴わない。 |
| QA-559：検査担当者は必須工程・追跡ファイルをたどり、実行の迂回や理由のない抑止を拒否できる。 | 検査の適用範囲と理由を照合し、画面操作を伴わない。 |
| QA-560：検査担当者は規則と全開発検査・到達位置を相互にたどり、欠測や再生成との差異を検出できる。 | 開発規則の検査原本に基づく索引生成を照合する。 |
| QA-561：開発者は配布する関数・モジュールの規模上限と旧実装の限定範囲を確認し、上限の緩和を拒否できる。 | 配布単位・構文の規模を検査するため、画面操作は伴わない。 |
| QA-562：開発者は規約に合うHTTP処理と例外の報告を保ち、同期入出力・期限なし通信・空の例外処理・曖昧な命名を防げる。 | HTTP実装の構文、失敗処理と名称を検査する。 |
| QA-563：開発者は実際のビルド対象から規模を再測定し、配布漏れや理由を失った例外と読取契約の変更を検出できる。 | 配布コードから開発規則の適用範囲を再生成する。 |
| QA-564：配布と開発の各領域を両方の型検査と追加規則で調べ、例外の追加とSDKの不一致を拒否する。 | 型検査の対象・抑止とSDK境界を確認する開発時の条件。 |
| QA-565：検査器の実出力と診断位置を照合し、正常例の誤検出・対照の見逃し・対象欠落を拒否する。 | 各検査器の標準出力と対照の対応を確認する開発時の条件。 |
| QA-566：同一実行・同一依存の診断だけを採用し、総数が同じ別欠陥や旧試行の差替えを拒否する。 | 静的解析の同一版・試行と追加診断を検証する開発時の条件。 |
| QA-567：並列承認と表計算の設定ごとに変更前と同じHTTP操作、認証拒否、公開・承認と本人・他部署の文書・添付の結果を維持する。 | 再配置前後のHTTPと権限の同一性を比較する開発検査。 |
| QA-568：全HTTP登録を実入口・依存・履歴と突合し、未追跡の登録や受付内のファイル同期操作を見逃さない。 | 実際に登録したHTTP操作と配置・依存の突合を行う開発検査。 |
| QA-569：検索候補を返す前に版と節の内容を照合し、再読込後の失効や索引の別版混入を除く。 | 索引の候補と再取得した本文の整合を検査する内部条件。 |
| QA-570：実配布先と同じ階層で全画面の読込みを照合し、旧配置・不足・逆依存・循環・非公開名への越境を拒否する。 | 画面配布物を展開し、同梱と依存を検査する開発条件。 |
| QA-571：閲覧許可を失った引用が一つあれば回答全体を外し、許可が続く別回答と新しい要求を残す。 | 複数引用の許可判定と処理中の要求の破棄順を検査するフロントエンドの単体条件。 |
| QA-572：開発者は目的・名前のないボタン、危険操作の誤分類と、編集専用の例外を汎用画面に追加する変更を検出できる。 | 配布前の構文検査で部品の操作目的と例外範囲を照合するため。 |
| QA-573：開発者は共通の一覧、余白、フォーカス、危険操作の適用漏れと、重ね順や色を直接指定した画面を拒否できる。 | 一覧と共通CSSの開発上の制約を検査し、実際のメニュー操作はUI-003で案内するため。 |
| QA-574：閲覧・実行・危険な変更は名前と役割を失わず、許可された選択肢だけを本来のボタンとして描画する。 | 配布前の部品単体で名前と目的ごとの描画属性を確認するため。 |
| QA-575：各受入から実画面と記事へ往復でき、追加画面の未掲載、廃止、誤権限、操作文と条件の誤参照を拒否する。 | 実装と追試を照合する生成検査で、利用者の操作は既存手順の各条件から案内するため。 |
| QA-576：配備した画面の操作案内を再生成し、古い手順、違う配布物とHTMLへのフォールバックを拒否する。 | 配備物の内容を照合する管理工程で、閲覧手順は各記事を扱う画面条件で確認するため。 |
| QA-577：許可が変わると案内、開始手順と検索結果から対象の画面を取り除き、別の条件で操作できる手順を残す。 | 検索索引の権限を照合する単体検査で、画面操作はナビゲーションのUI-003に含めるため。 |
| QA-578：実部品の座標・文言番号だけを許可し、操作不能な明暗の例に対象と隣を残して、危険属性や不可視の部品を拒否する。 | 実画面の入力を取り除く生成規則で、利用手順は掲載元の条件を参照するため。 |
| QA-579：通常ガイドの撮影元、テーマ、SHA、試行、原画・赤枠の対を拘束し、旧画面や欠測、秘密値の持ち込みを拒否する。 | 原画と赤枠の同一性を照合する検査で、利用者は操作例の生成元を指定しないため。 |
| QA-580：配布したHTMLを全件読み戻し、旧SHA、別の画像、危険な要素の追記、異なる形式と余分なページを拒否する。 | 公開資材を照合する配備検査で、操作例の閲覧手順は掲載元に含めるため。 |
| QA-581：比較版の固定証跡と最新実行を照合し、欠測、実行中、失敗、別版・古い試行・原本改変時は全件を実行する。 | 固定証跡と実測範囲を読み取るCI内部の処理で、利用者に操作がないため。 |
| QA-582：実装の依存・共有ソースの実呼出・文書を優先し、不明な差分と定期実行で全件を新規測定する。 | 検査担当を決めるCI内部の処理で、利用者に操作がないため。 |
| QA-583：二つの担当を全件収集・受入と再照合し、未実行、分母の増減・二重実行、計測と合成テンプレートの改変を拒否する。 | 全件分母と分割した実行結果を照合するCIの検査で、利用者に操作がないため。 |
| QA-584：本文編集は元のコード検査を打ち切らず、最新の正文と同じPR・同じ版の成功した原本だけを照合する。 | PR本文の編集者が対象の開発工程で、文継の利用者に操作がないため。 |
| QA-585：全受入条件の個別実行とCIの実入口を生成し、古い手順や書換え・登録漏れを拒否する。 | 開発者向け手順の生成は利用者のポータル操作を伴わない。 |
| QA-586：手順の壊れた相対リンク、削除タスクや循環、存在しない実行先と引数を拒否する。 | リンクとコマンドの存在は追跡元の静的検査で確認する。 |
| QA-587：環境変数と秘密情報は名前だけを列挙し、認証値の直書きや配備先の変更を拒否する。 | 秘密値の非掲載は設定の合成負例で検査する。 |
| QA-588：ローカル起動で合成用サーバーに認証値と外部の保存先を渡さず、終了時に一時データを消去する。 | 起動時の環境分離はプロセスの実行条件で確認する。 |
| QA-589：配布した容量記録と合成結果を同じ統合版に固定し、予約同時実行の残量ゼロと超過を分ける。 | 合成済みの配布物と容量の境界は配備担当者向けの検査である。 |
| QA-590：公式SDKの合成応答で対象アカウントとリージョンを照合し、未予約枠を実行中の関数数と取り違えない。 | SDKの設定と模擬したアカウント照会はポータルを操作しない。 |
| QA-591：明示的な照会だけで非公開の割当記録を保存し、失敗時は前回の残量・認証情報・生のエラーを残さない。 | 権限を持つ担当者だけが参照するローカルの割当記録を検査する。 |
| QA-592：案内の対象とする全操作に正しい画面・役割・操作名・検査区間を結び、別操作へのすり替えを拒む。 | 画面・操作・案内と通信区間の検査元を照合する開発用の条件。 |
| QA-593：手動更新の実行結果を自動読込や他の同一API、別画面、拒否、確定状態未検査で代用させない。 | 操作の実行と保存確認を別の通信で代替しないことを検証する開発用の条件。 |
| QA-594：入力台帳を通常・隔離の実行範囲と合格した全ケースに結び未接続・未到達・別版を拒否する。 | 入力試験の計測元と実行記録を検査するため利用者の画面操作は対象外。 |
| QA-595：全ての通常入力検査が本来のブラウザー工程から一意に到達可能で表計算と混在しない。 | 入力台帳から試験の実行経路への到達性を検証するため利用者の画面操作は対象外。 |
| QA-596：本文と添付を版ごとに一度だけ書き、既存の原本を守り読込エラーでも応答を閉じる。 | 本文・添付の版別保存を独立に測る永続化単体のため操作案内の対象外。 |
| QA-597：合成結果の公開割当との差を対象ごとの最大数で算出し、条件分岐や不明な参照先は未判定にする。 | 配備担当者向けの合成結果と割当単位を検査する。 |
| UI-034：手順ごとのテーマ・操作例の欠落、異種画像の重複、不正な形式を配布前に拒否する。 | ガイド画像の生成・掲載時に欠落や重複を拒否するCI検査。 |
| UI-058：役割ごとの案内を対応する画面・受入条件と照合し、案内を削除しても検査対象から外さない。 | ガイド手順と正本条件を照合するCI検査。利用者向け画面そのものの操作ではない。 |
| UI-090：入力宣言と台帳を双方向に照合し、実試験の根拠と未検証事項を区別する。 | 入力正本・宣言・独立試験の台帳一致を検証する開発ゲート。利用者の入力操作はUI-087〜089・091〜093に対応する。 |
| UI-205：APIとブラウザーで単一の副作用なし数式正本を使い、偽の同名コピーを拒否する。 | APIとブラウザーで単一の副作用なし数式正本を配布し偽同名コピーを拒否する開発検査。数式の実操作はUI-201〜204で案内する。 |
| UI-210：値のkind別の制約と正規化後UTF8容量をOpenAPI正本に露出し、型契約を維持する。 | 値のkind別の型、条件付き時刻属性・正規化後UTF8容量をOpenAPI正本と照合する開発検査。関数の実操作はUI-206〜209で案内。 |
| UI-215：独立モデルへの不正構造・型・選択外操作、時刻型と空欄の安定順序を検査する。 | 独立モデルの不正構造・型・範囲と時刻型/空欄の安定順序の検査。利用者の操作・エラー案内はUI-211〜214で提供。 |
| UI-219：独立集計モデルの不正定義、参照境界、計算資源上限を拒否する。 | 独立集計モデルの型/定義・計算資源上限・出力範囲・参照の網羅的な拒否検査。画面での出力位置の異常とデータ保持はUI-218/220を案内。 |
| UI-231：配備済み旧版をそのまま読み、旧式の虚偽結果を新規公開として再利用しない。 | 配備前の旧形式を保存状態のまま読み、再計算・虚偽結果の新規公開を拒否する互換境界をHTTPと保存fixtureで検証。通常の履歴閲覧はUI-230を案内し旧形式の未撮影を成功扱いしない。 |
| UI-232：固定版の旧式・セルエラー・集計エラー・グラフ参照切れを公開前だけ拒否する。 | 純公開前検査で旧式・未計算・セル/集計エラー・グラフ参照切れを全量拒否する。実画面の訂正・再申請はUI-229。 |
| UI-233：新規公開の派生方式・結果指紋を固定し、改変や未知計算方式と旧版互換を区別する。 | 固定される派生計算方式・結果指紋と改変を開発時の独立保存行・HTTP検査で照合する。利用者が指紋を編集する操作はない。 |
| UI-236：候補選択後の別接続の公開版指紋変更と破損した索引を返却前に拒否する。 | 公開版を候補選択後に別接続で変更した競合・索引改変を実HTTP/保存fixtureで拒否する品質検査。旧引用拒否の利用者操作はUI-235。 |
| UI-237：明細名・結合の固定範囲、可視グラフの欠測と非公開旧計算を区別する。 | 名前付き明細・結合・欠測・非公開旧計算の固定版投影の網羅的な純モデル/API検査。利用者の引用操作はUI-234/235を案内し旧計算を新規作成できるとは示さない。 |
| UI-241：型の排他・境界、無効式と時刻依存、範囲・ID・結合の欠陥を明示拒否する。 | 規則の型・無効式・時刻依存・範囲識別子と結合の不正な組合せを純モデルで網羅拒否する開発検査。利用者の入力拒否はUI-238/239の専用案内。 |
| UI-242：日付等の型を比較し、範囲移動・保護変更・旧解除履歴消失の負例と依存式の入力拒否を検証する。 | 範囲移動、保護変更、旧解除履歴の消失、依存式の一貫性を独立モデルと保存境界で確認する開発検査。実際の規則の設定と保護解除はUI-238〜240。 |
| UI-243：型付き規則・保護・解除のHTTP正本を旧版の空欄省略と同じ版に保存する。 | 規則・解除・旧形式の省略を配置済みWorkbookの型とJSON往復で確認する開発検査。利用者がSchemaを編集する操作はなく、規則設定・解除はUI-238〜240専用案内。 |
| UI-246：相互循環と他文書相当・未知範囲をエラーとし旧形式の同じ保存値は再解釈しない。 | 循環参照・旧形式の互換を純モデルで検査する開発条件。一般的な数式の操作はUI-245。 |
| UI-249：配置形式・初期可視ID・重複ID・削除履歴・旧クライアントの喪失を拒否する。 | 配置形式・ID重複・削除履歴等の契約負例を検査する開発条件。画面操作はUI-244。 |
| UI-250：絶対・相対・範囲・名前付きの参照を別シートの行移動やコピーで正しく保持し、範囲外はREFにする。 | 相対参照・切取・構造変更の純モデルにおける一貫性検査。画面操作はUI-245。 |
| UI-251：表全体で式数・深さ・計算量を上限拒否し、未検証旧式の参照を拒否する。 | 計算資源上限と旧形式・管理外式を純モデルで検査する開発条件。 |
| UI-252：別シートの明細集計・グラフ実値と参照元消失拒否を共通正本で照合する。 | 別シートのピボットとグラフの純計算・参照を検査する開発条件。実画面はUI-247。 |
| UI-256：CSVの全型・文字数・区切り・空欄と、Excelの構成・共有文字・XML・未対応書式の境界を照合する。 | 型付き値とOPCパッケージ境界を純モデルで網羅する開発条件。CSV/Excelの実入口・拒否はUI-253〜255。 |
| UI-257：カスタム表示、色・配置・対角線、1904日付と参照範囲、未対応オブジェクトの位置を確認する。 | 個別書式・日付起点・オブジェクト・参照式の境界を純モデルで網羅する開発条件。Excel実プレビューはUI-254。 |
| UI-258：ブラウザーのxlsx/CSV原本が単体検査で使う同じ合成バイトであることを確認する。 | ブラウザーと単体検査が同一合成バイトを使うことを独立検証する開発条件。 |
| UI-263：全表示型・日付時刻・罫線線種・配置の書式を実Excelで保持し、非対応の損失を明示する。 | 出力する個別書式・型・資源や境界を純モデルで網羅する開発検査。実形式の出力はUI-260。 |
| UI-264：明細型・指定範囲の画像、未対応/失効元/別シート集計の拒否を確認する。 | 指定する範囲とグラフの元値・非表示範囲の純計算境界を網羅する開発検査。実操作はUI-259/261。 |
| UI-265：ブラウザーの日本語PDF・式・秘密行/列・画像原本が純fixtureと同じ構造・値であることを確認する。 | ブラウザーと純モデルの合成fixtureが同じ正本バイトであることを独立検証する開発検査。 |
| UI-267：1,000行の表と集計・グラフは保存でき、追加の入力で正規化後500 KBを超えれば拒否する。 | APIのスキーマと正規化保存容量の境界検査。利用者向け操作はUI-266。 |
| UI-268：セル数、Unicode文字、式文字/トークン/参照/計算量の直前・一致・超過を実検査する。 | セル・文字・式の厳密な資源上限の直前・一致・超過を純モデルで検査。操作はUI-266等。 |
| UI-269：APIへ保存するセル数・Unicode文字数の直前/一致/超過を拒否境界で検査する。 | Unicode文字数とセル数のAPI保存境界検査。利用者が直接行うHTTP操作ではない。 |
| UI-270：集計・グラフ・ZIP展開を同じ上限で拒否し、正規化保存容量の近傍を独立に確認する。 | ピボット・グラフ・ファイル取り込みの資源上限の純モデル検査。通常の実操作はUI-266等。 |
| UI-271：ブラウザーの測定母集団と純粋な合成原本が同じ内容であることを確認する。 | ブラウザーと純モデルの固定測定fixtureの同一性を独立に照合する開発検査。 |
| UI-273：参照5,000・実集計5,000・実点数1,000の直前・一致・超過を数え、上限を縮小しない。 | 参照5,000・集計5,000・点1,000の正本境界を実計算で検査する開発条件。 |
| UI-274：構文と限定四則式の再利用は変更入力・依存・上限を隠さず、各編集の完全再計算に一致する。 | 構文解析キャッシュ有無の意味が一致することを純評価で検査する開発条件。 |
| UI-275：親の旅費明細6,500→7,000と別明細8,100→9,900を製品コードなしで独立算出する。 | 旅費の独立した期待金額・部署・月別集計を検査する品質条件。利用者の実操作はUI-278〜280。 |
| UI-276：式参照のずれ、古い集計、失われた罫線、誤った版と総計の参照ずれを、それぞれ証跡検査で拒否する。 | 旧集計・罫線・式範囲・誤版の意図的な変異を独立証跡検査器が拒否する品質条件。 |
| UI-277：二つの異なる旅費・幅を固定し、場面未実行・重複・偽の実機・狭幅スクロール欠落を拒否する。 | 旅費の実行条件・局面・端末条件の欠測や誤表示を拒否する品質条件。 |
| UI-279：実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。 | 実表の式参照・古い確定計算値・罫線を破損させて独立検査が検出する品質条件。利用者の通常操作ではない。 |
