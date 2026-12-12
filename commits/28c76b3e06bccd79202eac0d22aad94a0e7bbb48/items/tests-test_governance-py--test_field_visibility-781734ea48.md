# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '827b6106050745e988f98a72d2495dfa' in {'827b6106050745e988f98a72d2495dfa', 'd51b02d4a3024a85b5734483f49938d9'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'c363ec56239e4b8dbf377c7265ee82cb' not in {'827b6106050745e988f98a72d2495dfa', 'd51b02d4a3024a85b5734483f49938d9'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '827b6106050745e988f98a72d2495dfa' not in {'1fb0033895c8481fabffa3166601728c', 'd51b02d4a3024a85b5734483f49938d9'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'c363ec56239e4b8dbf377c7265ee82cb' in {'1fb0033895c8481fabffa3166601728c', '827b6106050745e988f98a72d2495dfa', 'c363ec56239e4b8dbf377c7265ee82cb', 'd51b02d4a3024a85b5734483f49938d9'}
```
