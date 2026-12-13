# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '3dcf5f2647af4e3793f728a8eec66237' in {'3dcf5f2647af4e3793f728a8eec66237', '9f5f0cddb18649bfae877950e1852ed5'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'aa0bc2bcf8c449759025e170b52206bf' not in {'3dcf5f2647af4e3793f728a8eec66237', '9f5f0cddb18649bfae877950e1852ed5'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '3dcf5f2647af4e3793f728a8eec66237' not in {'9f5f0cddb18649bfae877950e1852ed5', 'c697cb72a6d64062ac3807ba9054113c'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'aa0bc2bcf8c449759025e170b52206bf' in {'3dcf5f2647af4e3793f728a8eec66237', '9f5f0cddb18649bfae877950e1852ed5', 'aa0bc2bcf8c449759025e170b52206bf', 'c697cb72a6d64062ac3807ba9054113c'}
```
