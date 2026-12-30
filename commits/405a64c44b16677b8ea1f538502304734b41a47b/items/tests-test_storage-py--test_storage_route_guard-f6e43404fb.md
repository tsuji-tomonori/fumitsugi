# 既知種別の未登録更新・別行の確定・拒否後の書込み・証跡欠落を許さない。

検査項目 `tests/test_storage.py::test_storage_route_guard`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2133 check_writers(tmp_path) → [('access', 'C/U', 'governance.py', 'access_vote', 591, 'put'), ('access', 'C/U', 'governance.py', 'request_access', 4..._cleanup.py', 'cleanup', 152, 'remove'), ('access-history', 'C/U', 'governance.py', 'request_access', 479, 'put'), ...]
期待した例外 ValueError → 未登録または消失した更新箇所があります。
期待した例外 ValueError → 許可した更新行と実測の差分またはSQL対象が一致しません。
期待した例外 ValueError → 拒否・障害時に確定行が変わりました。
期待した例外 ValueError → 読取りの再開前に未確定更新があります。
L2160 "audit-trace" in baseline and "group" not in baseline → ('audit-trace' in ['access-history', 'audit', 'audit-export', 'audit-trace', 'bulletin', 'decision', ...] and 'group' not in ['access-history', 'audit', 'audit-export', 'audit-trace', 'bulletin', 'decision', ...])
期待した例外 ValueError → Wiki.row の未登録呼出しがあります。
期待した例外 ValueError → Wiki.row の未登録呼出しがあります。
期待した例外 ValueError → Wiki.row の間接参照が未登録です。
期待した例外 ValueError → Wiki.row の間接呼出しが未登録です。
L2171 set(row_reference_scope(tmp_path)) == set(baseline) - {"audit-trace"} → {'access-hist...avorite', ...} == {'access-hist...avorite', ...}
期待した例外 ValueError → Wiki.row のDB委譲が登録と異なります。
L2206 validate_receipt(candidate)[0] == static["write_rows"] - 1 → 87 == (88 - 1)
期待した例外 ValueError → 到達可能な書込み箇所の実測が欠落または重複しています。
期待した例外 ValueError → 読取りの呼出し観測が欠落または未登録です。
期待した例外 ValueError → 未実測の読取り箇所が残っています。
期待した例外 ValueError → 読取りの実SQL観測が欠落または未登録です。
期待した例外 ValueError → CRUDの工程・実行SQLまたは静的台帳に欠落があります。
L2221 receipt(values, ROUTE_NODE) → ['#### 業務HTTP・非同期処理の実行SQLと確定行（QA-114）', '合成SQLiteの実行SQLと独立した対象行・物理版・原本を照合。呼出し先の動的種別を別行に展開。実DSQLの動作保証ではない。', '- 静的登録：31...utbox・personal-draft・policy・read-receipt', '- 静的展開のみで到達しない更新：activity.py:bookmark (hidden-view)。解除はお気に入りに限定。', '', ...]
期待した例外 ValueError → 保存先検査証跡が欠落または重複しています。
期待した例外 ValueError → 保存先検査式が未実行です。
```
