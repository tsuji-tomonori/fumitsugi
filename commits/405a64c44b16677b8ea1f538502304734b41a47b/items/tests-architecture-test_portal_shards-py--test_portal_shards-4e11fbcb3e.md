# 開発者は分割した全導線の通信・原画・赤枠と実行範囲を同じ版と試行で漏れなく照合できる。

検査項目 `tests/architecture/test_portal_shards.py::test_portal_shards`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L20 list(calls) == names and len(screens) > len(names) → (['journey', '...rations', ...] == ['journey', '...rations', ...]
L21 len(shards.filenames(screens)) > len(screens) → 1006 > 346
L22 len(set(shards.PORTS)) == len(shards.PARTS) → 8 == 8
期待した例外 ValueError → ポータルの導線の欠落・重複・順序違いです。
期待した例外 ValueError → 呼出のない空の導線です。
L38 screens == set(names) → {'attachments...owledge', ...} == {'attachments...owledge', ...}
L39 len(shards.filenames(screens)) == len(names) + 4 → 13 == (9 + 4)
期待した例外 ValueError → 通常画面の分割数または隔離先が不正です。
期待した例外 ValueError → 通常画面の分割数または隔離先が不正です。
期待した例外 ValueError → 通常画面の分割数または隔離先が不正です。
期待した例外 ValueError → 通常画面の分割数または隔離先が不正です。
期待した例外 ValueError → 撮影導線が欠落・重複・未完了です。
期待した例外 ValueError → 実行したNode呼出が導線と一致しません。journey ./journey.cjs
期待した例外 ValueError → 分割撮影にはPythonとNodeの同時計測が必要です。
期待した例外 ValueError → 通常画面の分割実行元が一致しません。
期待した例外 ValueError → 分割導線の画面名に重複または余剰があります。
期待した例外 ValueError → 分割導線に登録外のファイルがあります。
期待した例外 ValueError → 分割導線の通信記録がありません。
期待した例外 RuntimeError → 隔離サーバーの起動に失敗しました。
L130 shards.ORDER[:2] == ("journey", "audit") → ('journey', 'audit') == ('journey', 'audit')
期待した例外 ValueError → 撮影の実行順に不足・重複があります。
期待した例外 CalledProcessError → Command '['node', 'tests/e2e/portal.cjs']' returned non-zero exit status 1.
L138 not Path(config["output"]).exists() → not False
期待した例外 ValueError → 分割画像の不足・余剰・重複があります。
L149 process.terminate.called and receipt["workers"] == 3 → (True and 3 == 3)
L150 [row["port"] for row in receipt["parts"]] == list(shards.PORTS) → ['8042', '804..., '8048', ...] == ['8042', '804..., '8048', ...]
L151 total["arcs"] == {"app.py": [[1, n] for n in range(2, 10)], "reader.py": [[1, 2]]} → {'app.py': [[...py': [[1, 2]]} == {'app.py': [[...py': [[1, 2]]}
L152 sample["coverage_files"] == len(shards.PARTS) → 8 == 8
L153 {p.relative_to(shards.IMAGES).as_posix() for p in shards.IMAGES.rglob("*.png")} == shards.filenames(
        names
    ) → {'attachments...nal.png', ...} == {'attachments...nal.png', ...}
L156 [json.loads(line)[0] for line in shards.HTTP.read_text().splitlines()] == list(shards.PORTS) → ['8042', '804..., '8048', ...] == ['8042', '804..., '8048', ...]
期待した例外 ValueError → 応答取得後の利用者変更と拒否の実行範囲が不足しています。
期待した例外 ValueError → 応答取得後の利用者変更と拒否の実行範囲が不足しています。
期待した例外 ValueError → 応答取得後の利用者変更と拒否の実行範囲が不足しています。
期待した例外 ValueError → 応答取得後の利用者変更と拒否の実行範囲が不足しています。
期待した例外 ValueError → 応答を返す直前の利用者確認がありません。
L181 boundary.call_args.args == (tmp_path, receipt["parts"][0]["trace"]) → (PosixPath('/...ons': 1, ...}) == (PosixPath('/...ons': 1, ...})
期待した例外 ValueError → 通常画面の分割計測の版・試行・実行範囲が一致しません。
期待した例外 ValueError → 通常画面の分割計測の版・試行・実行範囲が一致しません。
期待した例外 ValueError → 通常画面の分割計測の版・試行・実行範囲が一致しません。
期待した例外 ValueError → 通常画面の分割計測の版・試行・実行範囲が一致しません。
期待した例外 ValueError → 通常画面の分割計測の版・試行・実行範囲が一致しません。
期待した例外 ValueError → zip() argument 2 is shorter than argument 1
期待した例外 ValueError → 通常画面の工程・通信・原画または実行範囲が一致しません。
期待した例外 ValueError → 通常画面の工程・通信・原画または実行範囲が一致しません。
期待した例外 ValueError → 通常画面の工程・通信・原画または実行範囲が一致しません。
期待した例外 ValueError → 通常画面の工程・通信・原画または実行範囲が一致しません。
期待した例外 ValueError → 撮影導線が欠落・重複・未完了です。
期待した例外 ValueError → 通常画面の工程・通信・原画または実行範囲が一致しません。
期待した例外 ValueError → 分割計測の通信・Node計測数が不正です。
期待した例外 ValueError → 通常画面の工程・通信・原画または実行範囲が一致しません。
期待した例外 ValueError → 通常画面の工程・通信・原画または実行範囲が一致しません。
期待した例外 ValueError → 通常画面の工程・通信・原画または実行範囲が一致しません。
期待した例外 ValueError → 分割計測の実行範囲が不足しています。
期待した例外 ValueError → 分割計測の実行範囲数が不正です。
期待した例外 ValueError → 分割計測の原本がありません。
期待した例外 ValueError → 通常画面の全画像・通信・計測の欠落または重複です。
期待した例外 ValueError → 通常画面の工程・通信・原画または実行範囲が一致しません。
期待した例外 ValueError → 実行したPythonの版が異なります。
期待した例外 ValueError → 分割計測と合算したPythonの実行範囲が異なります。
期待した例外 ValueError → 未登録の撮影画像です。
期待した例外 ValueError → 通常画面の分割計測の版・試行・実行範囲が一致しません。
期待した例外 ValueError → 通常画面の分割計測の版・試行・実行範囲が一致しません。
期待した例外 FileExistsError → [Errno 17] File exists: 'build/evidence/screenshots/editor.png'
期待した例外 ValueError → PNG形式ではありません: journey.png
```
