# 画像・受入ID・案内の別目的を混同せず、重複・不明条件・未登録画像を拒否する。

検査項目 `tests/architecture/test_guide_associations_unit.py::test_guide_associations_independent_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L18 guide.associations(active, manifest, screens, followups, links) == {
        "UI-001": {"reader"},
        "UI-002": {"writer", "legacy"},
    } → defaultdict(<...', 'writer'}}) == {'UI-001': {'...y', 'writer'}}
期待した例外 ValueError → 画像に対応する受入条件がありません。missing
期待した例外 ValueError → 従来の画像に条件の欠落または重複があります。legacy
期待した例外 ValueError → 従来の画像に条件の欠落または重複があります。legacy
期待した例外 ValueError → 実画面の登録に不明な受入条件、未対応画像、または存在しない画像があります。
期待した例外 ValueError → 実画面の登録に不明な受入条件、未対応画像、または存在しない画像があります。
期待した例外 ValueError → 案内の登録が重複しています。id
L40 roles["guest"] == {"login": "ログイン"} → {'login': 'ログイン'} == {'login': 'ログイン'}
L41 set(roles) == set(guide.ROLES) → {'admin', 'ap...er', 'writer'} == {'admin', 'ap...er', 'writer'}
L42 roles["writer"] != roles["guest"] and roles["admin"] != roles["guest"] → ({'documents': '文書', 'questions': '質問', 'guide': '操作ガイド', 'workspace': '編集・承認', ...} != {'login': 'ログイン'} and {'documents': '文書', 'questions': '質問', 'guide': '操作ガイド', 'requests': '閲覧申請', ...} != {'login': 'ログイン'})
L54 set(files["portal"]) == {Path("tests/e2e/portal.cjs"), Path("tests/e2e/flow.cjs")} → {PosixPath('t.../portal.cjs')} == {PosixPath('t.../portal.cjs')}
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_guide_associations_indepe0/tests/e2e/flow.cjs'
```
