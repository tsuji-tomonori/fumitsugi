# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '00c1b41a2cc5443b9d970ea203648bd7' in {'00c1b41a2cc5443b9d970ea203648bd7', '360211d3238f4927be3564fb963ec8ab'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'ec22f4090a2d42a6b6064abfa86e659f' not in {'00c1b41a2cc5443b9d970ea203648bd7', '360211d3238f4927be3564fb963ec8ab'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '00c1b41a2cc5443b9d970ea203648bd7' not in {'028ead81b9074795a039a4e55c196637', '360211d3238f4927be3564fb963ec8ab'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'ec22f4090a2d42a6b6064abfa86e659f' in {'00c1b41a2cc5443b9d970ea203648bd7', '028ead81b9074795a039a4e55c196637', '360211d3238f4927be3564fb963ec8ab', 'ec22f4090a2d42a6b6064abfa86e659f'}
```
