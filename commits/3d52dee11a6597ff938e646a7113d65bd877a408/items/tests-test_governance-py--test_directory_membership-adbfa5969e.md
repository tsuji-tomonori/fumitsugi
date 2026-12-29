# 同名の利用者を別IDで扱い、部署の直接所属・配下の所属と氏名の開示を区別する。

検査項目 `tests/test_governance.py::test_directory_membership`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L401 {r["membership"] for r in admin} == {"直接", "継承"} → {'直接', '継承'} == {'直接', '継承'}
L402 {r["group"] for r in admin} == {root["id"], child["id"], team["id"]} → {'361e3e2e2b2...387317748502'} == {'361e3e2e2b2...387317748502'}
L403 {r["subject"] for r in admin if r["name"] == "同名"} == {
        "manager",
        "peer",
        "lead",
        "reader",
        "engineer",
    } → {'engineer', ...er', 'reader'} == {'engineer', ...er', 'reader'}
L410 all("private" not in r for r in admin) → True
L412 roster(wiki, root["id"]) == admin → [{'subject': ...': '継承', ...}] == [{'subject': ...': '継承', ...}]
L414 {r["subject"] for r in roster(wiki, root["id"])} == {"manager", "peer"} → {'manager', 'peer'} == {'manager', 'peer'}
期待した例外 Problem → 所属一覧が見つかりません。
L420 target["name"] is None and target["display_name"] is None → (None is None and None is None)
```
