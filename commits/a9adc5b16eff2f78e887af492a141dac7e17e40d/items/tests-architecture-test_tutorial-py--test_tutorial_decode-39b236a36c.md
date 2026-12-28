# 閲覧者は同じ版で照合した二分岐の動画を取得でき、字幕のずれ・復号異常・別原本を検出できる。

検査項目 `tests/architecture/test_tutorial.py::test_tutorial_decode`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
L310 list(tmp_path.iterdir()) == [] → [] == []
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
L310 list(tmp_path.iterdir()) == [] → [] == []
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
L310 list(tmp_path.iterdir()) == [] → [] == []
期待した例外 ValueError → 動画の処理に失敗しました。
L310 list(tmp_path.iterdir()) == [] → [] == []
L313 {p.name for p in dest.iterdir()} == {"approve.mp4", "return.mp4", "manifest.json"} → {'approve.mp4... 'return.mp4'} == {'approve.mp4... 'return.mp4'}
L314 "00:00:25,000 --> 00:00:30,000" in codec.subtitles("approve") → '00:00:25,000 --> 00:00:30,000' in '1\n00:00:00,000 --> 00:00:05,000\n文書名を入力\u3000文書を開き、文書名と節ごとの本文を入力します。\n\n2\n00:00:05,000 --> 00:00:10,000\n公開内容を確認\u3...\n新版を承認\u3000担当する文書の作業版を開き、内容を確認して承認または差し戻します。\n\n6\n00:00:25,000 --> 00:00:30,000\n新版を読む\u3000公開された版を開いて内容を確認します。\n\n'
L315 codec.subtitles("approve") != codec.subtitles("return") → '1\n00:00:00,000 --> 00:00:05,000\n文書名を入力\u3000文書を開き、文書名と節ごとの本文を入力します。\n\n2\n00:00:05,000 --> 00:00:10,000\n公開内容を確認\u3...\n新版を承認\u3000担当する文書の作業版を開き、内容を確認して承認または差し戻します。\n\n6\n00:00:25,000 --> 00:00:30,000\n新版を読む\u3000公開された版を開いて内容を確認します。\n\n' != '1\n00:00:00,000 --> 00:00:05,000\n文書名を入力\u3000文書を開き、文書名と節ごとの本文を入力します。\n\n2\n00:00:05,000 --> 00:00:10,000\n公開内容を確認\u3...差し戻す\u3000担当する文書の作業版を開き、内容を確認して承認また
L322 "caption" not in path.read_text().replace('"caption":', "") → 'caption' not in '{"approve":...000000000}}}'
L323 not any(out.rglob("*.mp4")) and not any(out.rglob("*.png")) → (not False and not False)
L326 [r["film"]["frames"] for r in checked.values()] == [750, 750] → [750, 750] == [750, 750]
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
L337 "48.1" in (out / "tutorial.md").read_text() → '48.1' in '# 操作動画の検証\n\nQA-555〜QA-557。合成DBで初回公開、承認を要する設定への変更、改訂、承認または差戻し、閲覧を確認した。版番号には設定保存も含む。画面と入力の原本は保存しない。\n\n独立した実行成果物に日本語字幕...3a2d8f15d8136 |\n| return | 6 | 12 | 750 | 48.1 | 7187f0675eb3827939741acf7342ba78836ecec21a31ecf3f34a55309d3bee8a |\n'
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
L347 codec.subtitles("return").count("-->") == 6 → 6 == 6
```
