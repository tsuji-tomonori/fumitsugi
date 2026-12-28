# 検証者は全手順の時刻、位置、原本、役割と同じ文書・申請世代・公開結果を独立して照合できる。

検査項目 `tests/architecture/test_tutorial.py::test_tutorial_manifest`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L202 [r["role"] for r in record["steps"]] == ["editor"] * 4 + ["review", "reader"] → ['editor', 'e...ew', 'reader'] == ['editor', 'e...ew', 'reader']
L203 record["steps"][3]["request"] == record["identity"][2] → '4e4d87297946...a1381f487f09e' == '4e4d87297946...a1381f487f09e'
L204 record["steps"][5]["published"] == record["identity"][1] → '399e79829e0f...66dec554a673c' == '399e79829e0f...66dec554a673c'
L205 [r["guide"] for r in record["scenes"]] == [
        "title",
        "preview",
        "100-publish-confirm",
        "preview",
        "approval",
        "notices",
    ] → ['title', 'pr...l', 'notices'] == ['title', 'pr...l', 'notices']
L213 [r["sequence"] for r in record["steps"]] == [None, None, 2, 4, 5, 2] → [None, None, 2, 4, 5, 2] == [None, None, 2, 4, 5, 2]
L214 media.validate(record, "return", SOURCE, tmp_path) == record → {'branch': 'r...87f09e'], ...} == {'branch': 'r...87f09e'], ...}
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
L255 len(video.stamp()["programs"]) == len(video.PROGRAMS) → 7 == 7
```
