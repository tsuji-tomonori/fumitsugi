# 検証者は全モデルの到達数と探索完了を区別し、未登録・除外・未完走・不正な反例を拒否できる。

検査項目 `tests/architecture/test_finite_check.py::test_finite_inventory`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L85 len(paths) == len(check.FLOOR) → 10 == 10
L90 f"depth < {limit}, step, depth' = depth + 1" in body → "depth < 16, step, depth' = depth + 1" in "// 閲覧承認の取消と再申請\nmodule access {\n  type Status = NoneYet | Pending | Granted | Revoked | Withdrawn\n  var request: { ... action finiteInit = all { init, depth' = 0 }\n  action finiteStep = all { depth < 16, step, depth' = depth + 1 }\n}\n"
L90 f"depth < {limit}, step, depth' = depth + 1" in body → "depth < 16, step, depth' = depth + 1" in "// 管理権限の変更と古い確認結果の失効\nmodule admin {\n  var admins: Set[int]\n  var generation: int\n  action init = all { admins' = ... action finiteInit = all { init, depth' = 0 }\n  action finiteStep = all { depth < 16, step, depth' = depth + 1 }\n}\n"
L92 body == path.read_text() → '// \u4e0a\u4...on == 4)\n}\n' == '// \u4e0a\u4...on == 4)\n}\n'
L92 body == path.read_text() → '// \u7701\u7..."left"))\n}\n' == '// \u7701\u7..."left"))\n}\n'
L92 body == path.read_text() → '// \u540c\u3...dits==1)\n}\n' == '// \u540c\u3...dits==1)\n}\n'
L92 body == path.read_text() → '// \u5236\u9...nown")))\n}\n' == '// \u5236\u9...nown")))\n}\n'
L90 f"depth < {limit}, step, depth' = depth + 1" in body → "depth < 10, step, depth' = depth + 1" in "// 文書の公開・改訂と段階承認\nmodule publication {\n  var state: { paused: bool, published: int, draft: int, next: int, votes: in... action finiteInit = all { init, depth' = 0 }\n  action finiteStep = all { depth < 10, step, depth' = depth + 1 }\n}\n"
L90 f"depth < {limit}, step, depth' = depth + 1" in body → "depth < 5, step, depth' = depth + 1" in "// 設定世代・組織確認票・問い合わせ・周知・規程の有限状態\nmodule storage_governance {\n  type Version = {generation: int, value: bool}\n  type ...  action finiteInit = all { init, depth' = 0 }\n  action finiteStep = all { depth < 5, step, depth' = depth + 1 }\n}\n"
L90 f"depth < {limit}, step, depth' = depth + 1" in body → "depth < 6, step, depth' = depth + 1" in "// 監査索引・再申請履歴・理由・個人データの有限保存不変条件\nmodule storage_records {\n  type Event = { id: int, actor: int, document: int, revis...  action finiteInit = all { init, depth' = 0 }\n  action finiteStep = all { depth < 6, step, depth' = depth + 1 }\n}\n"
L90 f"depth < {limit}, step, depth' = depth + 1" in body → "depth < 10, step, depth' = depth + 1" in "// 停止・移管後の既票と未投票の資格を抽象化する。閲覧権は公開済みの版と別に扱う。\nmodule suspension {\n  type State = {\n    parallel: bool, access: bool, ... action finiteInit = all { init, depth' = 0 }\n  action finiteStep = all { depth < 10, step, depth' = depth + 1 }\n}\n"
L96 len(check.inventory(tmp_path)) == len(paths) → 10 == 10
期待した例外 ValueError → 有限検査の未対応・欠落モデルです。[PosixPath('/tmp/pytest-of-runner/pytest-0/test_finite_inventory0/access.qnt'), PosixPath('/tmp/pytest-of-runner/pytest-0/test_finite_inventory0/admin.qnt'), PosixPath('/tmp/pytest-of
期待した例外 ValueError → 有限検査の未対応・欠落モデルです。[PosixPath('/tmp/pytest-of-runner/pytest-0/test_finite_inventory0/access.qnt'), PosixPath('/tmp/pytest-of-runner/pytest-0/test_finite_inventory0/approval_graph.qnt'), PosixPath('/tmp/
期待した例外 ValueError → 反例の対象が一致しません。
期待した例外 ValueError → モデルの終端が不正です。
期待した例外 ValueError → TLCの完走または反例ログが欠落しました。access [TLC] Running TLC model checker...
期待した例外 ValueError → TLCの完走または反例ログが欠落しました。access 0 states left on queue.
期待した例外 ValueError → TLCの完走または反例ログが欠落しました。access [ok] No violation found
期待した例外 ValueError → TLCの完走または反例ログが欠落しました。access Linting of module access
期待した例外 ValueError → TLCの探索範囲が異なります。access
期待した例外 ValueError → TLCの探索範囲が異なります。access
期待した例外 ValueError → TLCの探索範囲が異なります。access
期待した例外 ValueError → TLCの完走または反例ログが欠落しました。decision_race Error: Invariant q_inv is violated.
```
