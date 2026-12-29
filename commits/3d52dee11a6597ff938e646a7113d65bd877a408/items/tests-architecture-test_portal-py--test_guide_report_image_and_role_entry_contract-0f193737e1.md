# 条件固有の観測点と指定役割の入口を維持し、原画・赤枠・実画面の欠測や形式・寸法不一致を拒否する。

検査項目 `tests/architecture/test_portal.py::test_guide_report_image_and_role_entry_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2903 verify_browser(tmp_path, screens, source) == receipt → {'source': {'...psed_ms': 1}]} == {'source': {'...psed_ms': 1}]}
期待した例外 ValueError → PNG形式ではありません: one.png
期待した例外 ValueError → 操作の実画面の欠落・余剰があります。
期待した例外 ValueError → 手順の画像が不足しているか、余分な画像があります。
期待した例外 ValueError → 実画面の画像がありません。100-access-return-limit-dark-marked.png
期待した例外 ValueError → 原画と赤枠の画像寸法が一致しません。100-access-return-limit-dark-original.png: (390, 80) != (8000, 80)
L2927 verify_browser(tmp_path, screens, source) == receipt → {'source': {'...psed_ms': 1}]} == {'source': {'...psed_ms': 1}]}
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-008
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-008
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-008: tests/e2e/portal.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-014
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-014
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-014: tests/e2e/portal.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-027
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-027
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-027: tests/e2e/portal.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-042
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-042
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-042: tests/e2e/portal.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-004
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-004
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-004: tests/e2e/flows/rule_review.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-005
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-005
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-004: tests/e2e/flows/rule_review.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-007
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-007
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-007: tests/e2e/flows/rule_review.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-036
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-036
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-036: tests/e2e/flows/operation_reader94.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。OPS-030
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。OPS-030
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。OPS-030: tests/e2e/portal.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。OPS-045
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。OPS-045
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。OPS-045: tests/e2e/flows/inquiry_reply108.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。OPS-051
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。OPS-051
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。OPS-051: tests/e2e/flows/usage126.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。OPS-053
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。OPS-053
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。OPS-053: tests/e2e/flows/usage126.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。OPS-059
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。OPS-059
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。OPS-059: tests/e2e/flows/audit114.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。OPS-063
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。OPS-063
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。OPS-063: tests/e2e/flows/activity119.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-060
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-060
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-027: tests/e2e/portal.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-088
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-088
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-088: tests/e2e/flows/dashboard_inputs115.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-089
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-089
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-089: tests/e2e/flows/organization_inputs115.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-035
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-035
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-035: tests/e2e/flows/share_task100.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-053
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-053
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-053: tests/e2e/flows/editor_external_link166.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-004
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-004
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-004: tests/e2e/portal.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-006
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-006
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-006: tests/e2e/portal.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-007
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-007
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-007: tests/e2e/flows/authorization_gap100.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-009
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-009
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-009: tests/e2e/portal.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-010
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-010
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-010: tests/e2e/flows/authorization_gap100.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-011
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-011
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-011: tests/e2e/flows/authorization_gap100.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-012
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-012
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-012: tests/e2e/flows/authorization_gap100.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-013
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-013
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-013: tests/e2e/flows/authorization_gap100.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-024
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-024
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-024: tests/e2e/portal.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-025
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-025
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-025: tests/e2e/flows/invitation115.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-028
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-028
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-028: tests/e2e/portal.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-029
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-029
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-029: tests/e2e/flows/operation_reader94.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-040
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-040
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-040: tests/e2e/flows/operation_reader94.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-043
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-043
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-043: tests/e2e/flows/profile_conflict111.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-044
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-044
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-044: tests/e2e/flows/approval_preview105.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-045
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-045
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-045: tests/e2e/flows/approval_graph105.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-046
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-046
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-046: tests/e2e/flows/suspension111.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-053
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-053
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-053: tests/e2e/flows/profile_conflict111.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-054
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-054
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。ACCESS-054: tests/e2e/flows/suspension111.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-002
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-002
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-002: tests/e2e/flows/knowledge_gap100.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-003
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-003
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-003: tests/e2e/flows/operation_reader94.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-006
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-006
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-006: tests/e2e/flows/reader_journey99.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-035
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-035
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-035: tests/e2e/flows/operation_reader94.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-037
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-037
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-037: tests/e2e/flows/knowledge_gap100.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-038
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-038
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-038: tests/e2e/flows/knowledge_gap100.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-039
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-039
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-039: tests/e2e/flows/knowledge_gap100.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-040
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-040
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。KNOW-040: tests/e2e/flows/knowledge_gap100.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-001
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-001
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-001: tests/e2e/portal.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-002
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-002
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-002: tests/e2e/flows/publication_integrity100.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-003
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-003
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-003: tests/e2e/flows/writer_journey99.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-004
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-004
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-004: tests/e2e/flows/publication_integrity100.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-007
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-007
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-007: tests/e2e/flows/publication_integrity100.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-033
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-033
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-033: tests/e2e/portal.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-036
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-036
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-036: tests/e2e/flows/writer_journey99.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-038
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-038
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-038: tests/e2e/flows/operation_evidence94.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-039
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-039
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-039: tests/e2e/flows/reader_journey99.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-040
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-040
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-040: tests/e2e/flows/notice_tabs109.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-041
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-041
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-041: tests/e2e/flows/list_return112.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-042
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-042
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-042: tests/e2e/flows/publication_control110.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-046
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-046
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-046: tests/e2e/flows/operation_reader94.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-047
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-047
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-047: tests/e2e/cover_reader.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-048
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-048
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-048: tests/e2e/flows/publication_control110.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-049
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-049
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-049: tests/e2e/flows/reader_publication110.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-050
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-050
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-050: tests/e2e/flows/publication_control110.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-051
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-051
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。PUB-051: tests/e2e/flows/approval_graph105.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。QA-029
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。QA-029
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。QA-029: tests/e2e/flows/operation_edges94.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。QA-047
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。QA-047
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。QA-047: tests/e2e/flows/operation_edges94.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。QA-072
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。QA-072
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。QA-072: tests/e2e/portal.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-001
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-001
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-001: tests/e2e/portal.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-002
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-002
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-002: tests/e2e/guide_check.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-003
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-003
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-003: tests/e2e/flows/navigation116.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-036
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-036
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-036: tests/e2e/flows/task_board_return108.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-037
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-037
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-037: tests/e2e/portal.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-054
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-054
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-054: tests/e2e/flows/same_document145.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-055
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-055
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-055: tests/e2e/flows/same_document145.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-056
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-056
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-056: tests/e2e/flows/header_search_ime145.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-057
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-057
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-057: tests/e2e/portal.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-059
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-059
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。QA-072: tests/e2e/portal.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-061
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-061
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-061: tests/e2e/portal.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-062
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-062
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-062: tests/e2e/flows/notice_tabs109.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-063
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-063
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-063: tests/e2e/flows/invitation115.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-065
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-065
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-065: tests/e2e/markdown-intake.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-071
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-071
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-071: tests/e2e/flows/draft_feedback145.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-075
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-075
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-075: tests/e2e/flows/rule_review.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-078
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-078
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-078: tests/e2e/flows/review_diff145.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-087
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-087
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-087: tests/e2e/flows/editor_limits115.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-091
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-091
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-091: tests/e2e/flows/rule_review.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-092
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-092
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-092: tests/e2e/flows/form_retry115.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-093
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-093
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-093: tests/e2e/flows/review_authority115.cjs
L2951 'await roleGuideLinks("管理者")' in role_flow → 'await roleGuideLinks("管理者")' in 'async function roleGuideLinks(role) {\n      for (const [id,[expected,heading,route]] of Object.entries(guideFollowup...uideIds.length);\n  }finally{await browser.close();}\n})().catch(error=>{console.error(error);process.exitCode=1;});\n'
L2952 "await checkImages(step,id)" in role_flow → 'await checkImages(step,id)' in 'async function roleGuideLinks(role) {\n      for (const [id,[expected,heading,route]] of Object.entries(guideFollowup...uideIds.length);\n  }finally{await browser.close();}\n})().catch(error=>{console.error(error);process.exitCode=1;});\n'
L2953 "await checkRoute(step,id,heading,route)" in role_flow → 'await checkRoute(step,id,heading,route)' in 'async function roleGuideLinks(role) {\n      for (const [id,[expected,heading,route]] of Object.entries(guideFollowup...uideIds.length);\n  }finally{await browser.close();}\n})().catch(error=>{console.error(error);process.exitCode=1;});\n'
L2954 "await destination.click()" in script → 'await destination.click()' in 'const fs=require("node:fs");\nconst assert=require("node:assert/strict");\nconst pngSignature=Buffer.from([137,80,78,...uideIds.length);\n  }finally{await browser.close();}\n})().catch(error=>{console.error(error);process.exitCode=1;});\n'
L2955 "[guide-role-routes-all]" in script → '[guide-role-routes-all]' in 'const fs=require("node:fs");\nconst assert=require("node:assert/strict");\nconst pngSignature=Buffer.from([137,80,78,...uideIds.length);\n  }finally{await browser.close();}\n})().catch(error=>{console.error(error);process.exitCode=1;});\n'
L2956 "assert.deepEqual([...checkedRoutes].sort(),[...guideIds].sort()" in script → 'assert.deepEqual([...checkedRoutes].sort(),[...guideIds].sort()' in 'const fs=require("node:fs");\nconst assert=require("node:assert/strict");\nconst pngSignature=Buffer.from([137,80,78,...uideIds.length);\n  }finally{await browser.close();}\n})().catch(error=>{console.error(error);process.exitCode=1;});\n'
```
