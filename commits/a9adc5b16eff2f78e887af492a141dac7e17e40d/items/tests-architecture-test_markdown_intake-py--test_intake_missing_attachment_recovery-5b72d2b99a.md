# 不足した添付はファイル選択を案内し、同じ名前へのあいまいな参照はMarkdownの行で知らせる。

検査項目 `tests/architecture/test_markdown_intake.py::test_intake_missing_attachment_recovery`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L107 (missing.name, missing.index, missing.choose) == ("添付/旅費.xlsx", None, True) → ('添付/旅費.xlsx', None, True) == ('添付/旅費.xlsx', None, True)
L108 not linked_file_problems(body, ["旅費.xlsx"], 1) → not []
L110 not linked_file_problems(body, duplicate, 1) → not []
L112 (other.name, other.choose) == ("旅行程.xlsx", True) → ('旅行程.xlsx', True) == ('旅行程.xlsx', True)
L113 list(reader_ranges(body, duplicate)) == [(body, None, None, (0, len(body)))] → [('[精算](./添付/...one, (0, 18))] == [('[精算](./添付/...one, (0, 18))]
L115 {(problem.name, problem.index, problem.choose) for problem in mixed} == {
        ("添付/旅費.xlsx", 1, False),
        ("旧版/旅費.xlsx", 1, False),
        ("旅行程.xlsx", None, True),
    } → {('旅行程.xlsx',...x', 1, False)} == {('旅行程.xlsx',...x', 1, False)}
```
