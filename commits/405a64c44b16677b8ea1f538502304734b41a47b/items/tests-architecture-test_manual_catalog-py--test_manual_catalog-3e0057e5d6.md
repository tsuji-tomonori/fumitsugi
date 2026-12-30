# 各受入から実画面と記事へ往復でき、追加画面の未掲載、廃止、誤権限、操作文と条件の誤参照を拒否する。

検査項目 `tests/architecture/test_manual_catalog.py::test_manual_catalog`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L19 len(rows) >= 119 and len(actual["public"]) == 2 and len(actual["isolated"]) >= 65 → (199 >= 119 and 2 == 2 and 65 >= 65)
L20 set(rows) | set(actual["public"].values()) | set(actual["isolated"]) == set(rules["user"]) → {'ACCESS-001'...ESS-008', ...} == {'ACCESS-001'...ESS-008', ...}
L21 {key for row in rows.values() for key in row["steps"]} == trials.keys() → {'100-access-...ty-self', ...} == dict_keys(['s...ice-preview'])
L22 {screen for _, screen, _, _ in trials.values()} == actual["routes"].keys() → {'メタデータ・承認設定'...歴', '文書', ...} == dict_keys(['文...'メタデータ・承認設定'])
L23 set(rows["KNOW-003"]["steps"]) == {"question"} and "版と節" in rows["KNOW-003"]["result"] → ({'question'} == {'question'}
L24 set(rows["PUB-001"]["steps"]) == {"100-publish-confirm"} → {'100-publish-confirm'} == {'100-publish-confirm'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'KNOW-006'} == {'KNOW-006'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'KNOW-003'} == {'KNOW-003'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-008'} == {'ACCESS-008'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'OPS-030'} == {'OPS-030'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-001'} == {'UI-001'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-033'} == {'PUB-033'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-040'} == {'PUB-040'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-003'} == {'PUB-003'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-008'} == {'ACCESS-008'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-004'} == {'ACCESS-004'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-006'} == {'ACCESS-006'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-027', 'UI-060'} == {'ACCESS-027', 'UI-060'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'KNOW-036'} == {'KNOW-036'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-042'} == {'ACCESS-042'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-039'} == {'PUB-039'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-043'} == {'ACCESS-043'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'KNOW-005'} == {'KNOW-005'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'OPS-051'} == {'OPS-051'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'OPS-045'} == {'OPS-045'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-061'} == {'UI-061'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-040'} == {'ACCESS-040'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'KNOW-035'} == {'KNOW-035'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-029'} == {'ACCESS-029'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-054'} == {'UI-054'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-056'} == {'UI-056'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-084'} == {'UI-084'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-084'} == {'UI-084'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-037'} == {'UI-037'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-038'} == {'PUB-038'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-042', 'PUB-046'} == {'PUB-042', 'PUB-046'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'QA-047'} == {'QA-047'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-044'} == {'ACCESS-044'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-086'} == {'UI-086'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-086'} == {'UI-086'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-086'} == {'UI-086'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'QA-029'} == {'QA-029'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-078'} == {'UI-078'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-075'} == {'UI-075'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-085'} == {'UI-085'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-025'} == {'ACCESS-025'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-063'} == {'UI-063'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-009'} == {'ACCESS-009'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-014'} == {'ACCESS-014'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-028'} == {'ACCESS-028'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'OPS-053'} == {'OPS-053'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-001'} == {'PUB-001'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-036'} == {'PUB-036'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-042', 'PUB-048'} == {'PUB-042', 'PUB-048'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-047'} == {'PUB-047'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-047'} == {'PUB-047'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-047'} == {'PUB-047'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-042', 'PUB-048'} == {'PUB-042', 'PUB-048'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-049'} == {'PUB-049'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'QA-072'} == {'QA-072'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-003'} == {'UI-003'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-036'} == {'UI-036'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-053'} == {'UI-053'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-055'} == {'UI-055'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-062'} == {'UI-062'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-035'} == {'ACCESS-035'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-045'} == {'PUB-045'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-068'} == {'UI-068'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-069'} == {'UI-069'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-070'} == {'UI-070'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-072'} == {'UI-072'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-073'} == {'UI-073'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-074'} == {'UI-074'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-076'} == {'UI-076'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-077'} == {'UI-077'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-079'} == {'UI-079'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-080'} == {'UI-080'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-081'} == {'UI-081'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-082'} == {'UI-082'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-083'} == {'UI-083'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-057'} == {'UI-057'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-059'} == {'UI-059'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-035'} == {'UI-035'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-003'} == {'ACCESS-003'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-041'} == {'ACCESS-041'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-064'} == {'UI-064'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-052'} == {'UI-052'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-065'} == {'UI-065'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-065'} == {'UI-065'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-065'} == {'UI-065'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-066'} == {'UI-066'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-067'} == {'UI-067'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-071'} == {'UI-071'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-041'} == {'PUB-041'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-050'} == {'PUB-050'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-002'} == {'UI-002'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-023'} == {'ACCESS-023'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'KNOW-004'} == {'KNOW-004'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'KNOW-007'} == {'KNOW-007'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-024'} == {'ACCESS-024'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-002'} == {'PUB-002'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-034'} == {'PUB-034'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-004'} == {'PUB-004'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-007'} == {'PUB-007'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-007'} == {'ACCESS-007'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-010'} == {'ACCESS-010'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-011'} == {'ACCESS-011'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-012'} == {'ACCESS-012'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-013'} == {'ACCESS-013'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'KNOW-002'} == {'KNOW-002'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'KNOW-037'} == {'KNOW-037'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'KNOW-038'} == {'KNOW-038'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'KNOW-039'} == {'KNOW-039'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'KNOW-040'} == {'KNOW-040'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-045'} == {'ACCESS-045'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-046'} == {'ACCESS-046'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'OPS-059'} == {'OPS-059'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-051'} == {'PUB-051'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-051'} == {'PUB-051'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-087'} == {'UI-087'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-087'} == {'UI-087'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-088'} == {'UI-088'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-088'} == {'UI-088'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-089'} == {'UI-089'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-091'} == {'UI-091'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-091'} == {'UI-091'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-092'} == {'UI-092'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-092'} == {'UI-092'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-093'} == {'UI-093'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-093'} == {'UI-093'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-047'} == {'ACCESS-047'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-052'} == {'PUB-052'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-053'} == {'ACCESS-053'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-053'} == {'ACCESS-053'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-054'} == {'ACCESS-054'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'OPS-063'} == {'OPS-063'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'OPS-063'} == {'OPS-063'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'OPS-063'} == {'OPS-063'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'QA-141'} == {'QA-141'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'QA-141'} == {'QA-141'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'QA-141'} == {'QA-141'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'QA-141'} == {'QA-141'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'QA-134'} == {'QA-134'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'QA-134'} == {'QA-134'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'QA-134'} == {'QA-134'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'QA-133', 'UI-053'} == {'QA-133', 'UI-053'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'QA-133', 'UI-053'} == {'QA-133', 'UI-053'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'QA-133', 'UI-035', 'UI-053'} == {'QA-133', 'UI-035', 'UI-053'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'QA-133', 'UI-053'} == {'QA-133', 'UI-053'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-054'} == {'UI-054'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-054'} == {'UI-054'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-054'} == {'UI-054'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-054'} == {'UI-054'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-054'} == {'UI-054'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-054'} == {'UI-054'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-054'} == {'UI-054'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-054'} == {'UI-054'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-054'} == {'UI-054'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-054'} == {'UI-054'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-055'} == {'UI-055'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-055'} == {'UI-055'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-054'} == {'UI-054'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-054'} == {'UI-054'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-053'} == {'UI-053'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-053'} == {'UI-053'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-053'} == {'UI-053'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-053'} == {'UI-053'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-054', 'UI-055'} == {'UI-054', 'UI-055'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'UI-054', 'UI-055'} == {'UI-054', 'UI-055'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'OPS-045'} == {'OPS-045'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'OPS-045'} == {'OPS-045'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-035'} == {'ACCESS-035'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'ACCESS-035'} == {'ACCESS-035'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-473', '...PUB-478', ...} == {'PUB-473', '...PUB-478', ...}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-455', '...PUB-460', ...} == {'PUB-455', '...PUB-460', ...}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-466', '...1', 'PUB-472'} == {'PUB-466', '...1', 'PUB-472'}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-503', '...PUB-508', ...} == {'PUB-503', '...PUB-508', ...}
L26 {cid for cid, row in rows.items() if key in row["steps"]} == {
            primary,
            *rules["guide_aliases"].get(key, ()),
        } → {'PUB-461', '...7', 'PUB-538'} == {'PUB-461', '...7', 'PUB-538'}
期待した例外 ValueError → 全画面と操作の索引が一致しません。
期待した例外 ValueError → 操作の重複・廃止画面または追試の欠落です。100-deadline-ambiguity
期待した例外 ValueError → 役割・操作文または入口が異なります。question
期待した例外 ValueError → 役割・操作文または入口が異なります。question
期待した例外 ValueError → 別条件または重複した手順です。ACCESS-004 metadata
期待した例外 ValueError → 役割・操作文または入口が異なります。question
期待した例外 ValueError → 操作と追試の集合が異なります。
期待した例外 ValueError → 操作と追試の集合が異なります。
期待した例外 ValueError → 追試から記事を逆引きできません。question
期待した例外 ValueError → 別条件または重複した手順です。KNOW-003 search
期待した例外 ValueError → 別条件または重複した手順です。KNOW-003 question
期待した例外 ValueError → 操作または結果がありません。KNOW-003
期待した例外 ValueError → 操作名または画面の登録がありません。KNOW-003 閲覧する人
期待した例外 ValueError → 操作名または画面の登録がありません。KNOW-003 閲覧する人
期待した例外 ValueError → 案内の対象条件と対象外理由を照合できません。
期待した例外 ValueError → 案内の対象条件と対象外理由を照合できません。
期待した例外 ValueError → ログイン手順の対応が異なります。
期待した例外 ValueError → ログイン手順の対応が異なります。
期待した例外 ValueError → 通常案内、公開手順または専用の表計算の分母が不足しています。
期待した例外 ValueError → 役割別の開始手順が一致しません。
期待した例外 ValueError → 記事の条件が重複しています。QA-001
```
