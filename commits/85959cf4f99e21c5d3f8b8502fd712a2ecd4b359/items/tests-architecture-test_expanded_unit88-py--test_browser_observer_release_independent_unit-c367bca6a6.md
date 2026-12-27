# 画面操作のSQL観測・証跡の集約・配布版切戻しを独立したASGIと局所ファイルから検証し、未知の記録・誤公開を拒否する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_browser_observer_release_independent_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
L6179 messages[-1]["type"] == "http.response.body" → 'http.response.body' == 'http.response.body'
L6180 browser_contract.current.get() is None → None is None
L6183 json.loads(file.read_text()) == ["initial", "GET", "/api/documents", 200, ["SELECT doc"]] → ['initial', '...'SELECT doc']] == ['initial', '...'SELECT doc']]
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
L6179 messages[-1]["type"] == "http.response.body" → 'http.response.body' == 'http.response.body'
L6180 browser_contract.current.get() is None → None is None
L6212 last[-2:] == [action, shape] → ['create', 'w...cument={key}'] == ['create', 'w...cument={key}']
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
L6179 messages[-1]["type"] == "http.response.body" → 'http.response.body' == 'http.response.body'
L6180 browser_contract.current.get() is None → None is None
L6212 last[-2:] == [action, shape] → ['open', 'workspace=true'] == ['open', 'workspace=true']
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
L6179 messages[-1]["type"] == "http.response.body" → 'http.response.body' == 'http.response.body'
L6180 browser_contract.current.get() is None → None is None
L6212 last[-2:] == [action, shape] → ['create', 'catalog=true'] == ['create', 'catalog=true']
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
L6179 messages[-1]["type"] == "http.response.body" → 'http.response.body' == 'http.response.body'
L6180 browser_contract.current.get() is None → None is None
L6212 last[-2:] == [action, shape] → ['submit', 'v...ace&number=1'] == ['submit', 'v...ace&number=1']
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
L6179 messages[-1]["type"] == "http.response.body" → 'http.response.body' == 'http.response.body'
L6180 browser_contract.current.get() is None → None is None
L6212 last[-2:] == [action, shape] → ['attachment-...kspace=false'] == ['attachment-...kspace=false']
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
L6179 messages[-1]["type"] == "http.response.body" → 'http.response.body' == 'http.response.body'
L6180 browser_contract.current.get() is None → None is None
L6212 last[-2:] == [action, shape] → ['access-apply', ''] == ['access-apply', '']
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
L6179 messages[-1]["type"] == "http.response.body" → 'http.response.body' == 'http.response.body'
L6180 browser_contract.current.get() is None → None is None
L6212 last[-2:] == [action, shape] → ['invitation', ''] == ['invitation', '']
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
L6179 messages[-1]["type"] == "http.response.body" → 'http.response.body' == 'http.response.body'
L6180 browser_contract.current.get() is None → None is None
L6212 last[-2:] == [action, shape] → ['reader-open...pace=<group>'] == ['reader-open...pace=<group>']
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
L6179 messages[-1]["type"] == "http.response.body" → 'http.response.body' == 'http.response.body'
L6180 browser_contract.current.get() is None → None is None
L6212 last[-2:] == [action, shape] → ['writer-metadata-submit', ''] == ['writer-metadata-submit', '']
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
L6179 messages[-1]["type"] == "http.response.body" → 'http.response.body' == 'http.response.body'
L6180 browser_contract.current.get() is None → None is None
L6212 last[-2:] == [action, shape] → ['profile-con...contact=true'] == ['profile-con...contact=true']
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
L6179 messages[-1]["type"] == "http.response.body" → 'http.response.body' == 'http.response.body'
L6180 browser_contract.current.get() is None → None is None
L6212 last[-2:] == [action, shape] → ['review-list...catalog=true'] == ['review-list...catalog=true']
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
L6179 messages[-1]["type"] == "http.response.body" → 'http.response.body' == 'http.response.body'
L6180 browser_contract.current.get() is None → None is None
L6212 last[-2:] == [action, shape] → ['history-lis... 'scope=self'] == ['history-lis... 'scope=self']
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
L6179 messages[-1]["type"] == "http.response.body" → 'http.response.body' == 'http.response.body'
L6180 browser_contract.current.get() is None → None is None
L6212 last[-2:] == [action, shape] → ['notice-list...er=&limit=11'] == ['notice-list...er=&limit=11']
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
L6179 messages[-1]["type"] == "http.response.body" → 'http.response.body' == 'http.response.body'
L6180 browser_contract.current.get() is None → None is None
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
L6179 messages[-1]["type"] == "http.response.body" → 'http.response.body' == 'http.response.body'
L6180 browser_contract.current.get() is None → None is None
L6216 file.read_bytes() == before → b'["initial",...&limit=11"]\n' == b'["initial",...&limit=11"]\n'
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
期待した例外 ValueError → 未登録の画面操作です。
L6227 browser_contract.current.get() is None and file.read_bytes() == before → (None is None and b'["initial",...&limit=11"]\n' == b'["initial",...&limit=11"]\n'
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
期待した例外 ValueError → 未登録の画面操作の照会条件です。
L6227 browser_contract.current.get() is None and file.read_bytes() == before → (None is None and b'["initial",...&limit=11"]\n' == b'["initial",...&limit=11"]\n'
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
期待した例外 ValueError → 未登録の画面操作の照会条件です。
L6227 browser_contract.current.get() is None and file.read_bytes() == before → (None is None and b'["initial",...&limit=11"]\n' == b'["initial",...&limit=11"]\n'
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
期待した例外 ValueError → レビュー画面の照会条件が未登録です。
L6227 browser_contract.current.get() is None and file.read_bytes() == before → (None is None and b'["initial",...&limit=11"]\n' == b'["initial",...&limit=11"]\n'
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
期待した例外 ValueError → 履歴問い合わせ画面の照会条件が未登録です。
L6227 browser_contract.current.get() is None and file.read_bytes() == before → (None is None and b'["initial",...&limit=11"]\n' == b'["initial",...&limit=11"]\n'
L6144 data == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
期待した例外 ValueError → 組織集計通知画面の照会条件が未登録です。
L6227 browser_contract.current.get() is None and file.read_bytes() == before → (None is None and b'["initial",...&limit=11"]\n' == b'["initial",...&limit=11"]\n'
L6229 db.get("doc", "one") == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
L6230 browser_contract.sql_kind("SELECT payload FROM entries WHERE kind='audit'", ()) == "SELECT audit" → 'SELECT audit' == 'SELECT audit'
期待した例外 ValueError → 主要操作の実通信が不足しています。('GET', '/api/documents/{key}')
期待した例外 ValueError → 画面・経路・応答が未登録です。
期待した例外 ValueError → 未登録または非正規の保存先です。
L6272 "公開確認の取消" in text and "通信なし" in text and "自動読込" in text → ('公開確認の取消' in '\n## 執筆操作の受入条件 QA-046\n\n合成ブラウザーの操作区間ごとに通信の件数を照合し、SQLiteの確定状態と本文オブジェクトも検査する。\nプレビューと公開確認の取消はそれ以前の文書作成を取り消す操作ではない。\n\n...evision} で、この試験は同じ Objects.save のローカル保存分岐を検査する。実AWSへの書込実績ではない。\n\n未照合：他の編集操作や通信失敗時の分岐はこの区間検査に含まない。添付取得の閲覧権限境界は別節で検査する。' and '通信なし' in '\n## 執筆操作の受入条件 QA-046\n\n合成ブラウザーの操作区間ごとに通信の件数を照合し、SQLiteの確定状態と本文オブジェクトも検査する。\nプレビューと公開確認の取消はそれ以前の文書作成を取り消す操作ではない。\n\n...evision} で
期待した例外 ValueError → 未登録の画面操作です。
期待した例外 ValueError → 画面操作の通信が不一致です。submit
期待した例外 ValueError → 画面操作が別画面に付け替えられています。
期待した例外 ValueError → 画面読込の更新先が不一致です。open
期待した例外 ValueError → 画面操作の更新先が不一致です。draft
期待した例外 ValueError → 画面操作の更新先が不一致です。draft
期待した例外 ValueError → 画面操作の更新先が不一致です。submit
期待した例外 ValueError → 画面操作の検査が欠落または重複しています。
期待した例外 ValueError → 画面操作の検査が欠落または重複しています。
期待した例外 ValueError → 画面操作の保存先検査が不正です。
期待した例外 ValueError → 画面操作の保存先検査が不正です。
期待した例外 ValueError → 画面操作の保存先検査が不正です。
期待した例外 ValueError → 画面操作の保存先検査が不正です。
L6328 rows == all_events and observations == [{"action": name} for name in family] → ([['documents'...e', ...], ...] == [['documents'...e', ...], ...]
L6328 rows == all_events and observations == [{"action": name} for name in family] → ([['documents'...e', ...], ...] == [['documents'...e', ...], ...]
L6328 rows == all_events and observations == [{"action": name} for name in family] → ([['documents'...e', ...], ...] == [['documents'...e', ...], ...]
L6328 rows == all_events and observations == [{"action": name} for name in family] → ([['documents'...e', ...], ...] == [['documents'...e', ...], ...]
L6328 rows == all_events and observations == [{"action": name} for name in family] → ([['documents'...e', ...], ...] == [['documents'...e', ...], ...]
L6328 rows == all_events and observations == [{"action": name} for name in family] → ([['documents'...e', ...], ...] == [['documents'...e', ...], ...]
L6328 rows == all_events and observations == [{"action": name} for name in family] → ([['documents'...e', ...], ...] == [['documents'...e', ...], ...]
L6328 rows == all_events and observations == [{"action": name} for name in family] → ([['documents'...e', ...], ...] == [['documents'...e', ...], ...]
L6328 rows == all_events and observations == [{"action": name} for name in family] → ([['documents'...e', ...], ...] == [['documents'...e', ...], ...]
L6340 len(visited) == 9 and all("receipt-section " + name in output for name in visited) → (9 == 9 and True)
L6341 "APIから画面を探す" in output and "権限条件から画面を探す" in output and "物理表 `entries`" in output → ('APIから画面を探す' in "# 画面とAPIの実通信\n\n物理表 `entries`\u3000主キー `kind, id`。SQLは同じ要求内で実行した操作で、拒否時に巻き戻した更新も含む。\n\n|画面|操作|権限|応答|SQLと種別|\n|---|---...3|organizations|読込|'me'|—|\n|workspace.py:1530|organizations|読込|'me'|—|\n|workspace.py:1558|organizations|読込|'me'|—|\n" and '権限条件から画面を探す' in "# 画面とAPIの実通信\n\n物理表 `entries`\u3000主キー `kind, id`。SQLは同じ要求内で実行した操作で、拒否時に巻き戻した更新も含む。\n\n|画面|操作|権限|応答|SQLと種別|\n|---|---...
L6342 "画面での成功未観測" in output and "公開確認の取消" in output → ('画面での成功未観測' in "# 画面とAPIの実通信\n\n物理表 `entries`\u3000主キー `kind, id`。SQLは同じ要求内で実行した操作で、拒否時に巻き戻した更新も含む。\n\n|画面|操作|権限|応答|SQLと種別|\n|---|---...3|organizations|読込|'me'|—|\n|workspace.py:1530|organizations|読込|'me'|—|\n|workspace.py:1558|organizations|読込|'me'|—|\n" and '公開確認の取消' in "# 画面とAPIの実通信\n\n物理表 `entries`\u3000主キー `kind, id`。SQLは同じ要求内で実行した操作で、拒否時に巻き戻した更新も含む。\n\n|画面|操作|権限|応答|SQLと種別|\n|---|---...3|org
L6343 "画面操作区間・API応答項目・保存先の全経路索引" in output → '画面操作区間・API応答項目・保存先の全経路索引' in "# 画面とAPIの実通信\n\n物理表 `entries`\u3000主キー `kind, id`。SQLは同じ要求内で実行した操作で、拒否時に巻き戻した更新も含む。\n\n|画面|操作|権限|応答|SQLと種別|\n|---|---...3|organizations|読込|'me'|—|\n|workspace.py:1530|organizations|読込|'me'|—|\n|workspace.py:1558|organizations|読込|'me'|—|\n"
期待した例外 ValueError → 画面通信記録の形式が不正です。
期待した例外 ValueError → 画面通信記録の形式が不正です。
期待した例外 ValueError → 画面通信記録の形式が不正です。
L6367 url == "http://127.0.0.1:8042" and sha == source["sha"] → ('http://127.0.0.1:8042' == 'http://127.0.0.1:8042'
L6367 url == "http://127.0.0.1:8042" and sha == source["sha"] → ('http://127.0.0.1:8042' == 'http://127.0.0.1:8042'
L6367 url == "http://127.0.0.1:8042" and sha == source["sha"] → ('http://127.0.0.1:8042' == 'http://127.0.0.1:8042'
L6378 calls == ["a" * 40, "b" * 40, "a" * 40] → ['aaaaaaaaaaa...aaaaaaaaaaaa'] == ['aaaaaaaaaaa...aaaaaaaaaaaa']
L6380 proof["source"] == source and proof["observations"] == [
        "配布版一致",
        "版不一致を拒否",
        "切り戻し後の版一致",
    ] → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L6385 proof["browser_job"] == "fixture-job" and release_drill.marker(source["sha"]) == {"sha": source["sha"]} → ('fixture-job' == 'fixture-job'
L6367 url == "http://127.0.0.1:8042" and sha == source["sha"] → ('http://127.0.0.1:8042' == 'http://127.0.0.1:8042'
L6367 url == "http://127.0.0.1:8042" and sha == source["sha"] → ('http://127.0.0.1:8042' == 'http://127.0.0.1:8042'
期待した例外 ValueError → other error
L6390 (
            json.loads(target.read_text()) == {"sha": source["sha"]}
            and not Path("build/evidence/recovery.json").exists()
        ) → ({'sha': 'aaaa...aaaaaaaaaaaa'} == {'sha': 'aaaa...aaaaaaaaaaaa'}
L6367 url == "http://127.0.0.1:8042" and sha == source["sha"] → ('http://127.0.0.1:8042' == 'http://127.0.0.1:8042'
L6367 url == "http://127.0.0.1:8042" and sha == source["sha"] → ('http://127.0.0.1:8042' == 'http://127.0.0.1:8042'
期待した例外 ValueError → 配備版の誤りを見逃しました。
L6390 (
            json.loads(target.read_text()) == {"sha": source["sha"]}
            and not Path("build/evidence/recovery.json").exists()
        ) → ({'sha': 'aaaa...aaaaaaaaaaaa'} == {'sha': 'aaaa...aaaaaaaaaaaa'}
L6367 url == "http://127.0.0.1:8042" and sha == source["sha"] → ('http://127.0.0.1:8042' == 'http://127.0.0.1:8042'
L6367 url == "http://127.0.0.1:8042" and sha == source["sha"] → ('http://127.0.0.1:8042' == 'http://127.0.0.1:8042'
L6367 url == "http://127.0.0.1:8042" and sha == source["sha"] → ('http://127.0.0.1:8042' == 'http://127.0.0.1:8042'
L6398 calls == ["b" * 40, "a" * 40, "b" * 40] → ['bbbbbbbbbbb...bbbbbbbbbbbb'] == ['bbbbbbbbbbb...bbbbbbbbbbbb']
```
