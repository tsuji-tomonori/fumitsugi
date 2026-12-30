# 組織作成と入力拒否、閲覧集計・所属失効拒否、監査・公開通知を確定行と全通信の欠測から守る。

検査項目 `tests/architecture/test_screen_routes99.py::test_dashboard_action_receipt`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1815 all(query_shape(q) == q for q in ("", "catalog=true", "by_group=true", "after=&limit=11")) → True
期待した例外 ValueError → 組織集計通知画面の照会条件が未登録です。
L1835 "QA-334" in report and "入力拒否・認可拒否" in report → ('QA-334' in '\n## 組織作成・公開通知・閲覧状況集計（QA-334）\n\n上位部署を管理する執筆者の組織作成、監査者の所属失効時の拒否、閲覧の実集計・明細、公開通知の全通信・物理行を照合する。\n入力拒否・認可拒否・読取りには業務更新を許さず...messages 200  ×1、GET /api/notices 200 after=&limit=11 ×1|不変|\n|notice-refresh334|notices|GET /api/messages 200  ×1|不変|' and '入力拒否・認可拒否' in '\n## 組織作成・公開通知・閲覧状況集計（QA-334）\n\n上位部署を管理する執筆者の組織作成、監査者の所属失効時の拒否、閲覧の実集計・明細、公開通知の全通信・物理行を照合する。\n入力拒否・認可拒否・読取りには業務更新を許さず...messag
L1836 "metrics-denied334" in report and "403" in report → ('metrics-denied334' in '\n## 組織作成・公開通知・閲覧状況集計（QA-334）\n\n上位部署を管理する執筆者の組織作成、監査者の所属失効時の拒否、閲覧の実集計・明細、公開通知の全通信・物理行を照合する。\n入力拒否・認可拒否・読取りには業務更新を許さず...messages 200  ×1、GET /api/notices 200 after=&limit=11 ×1|不変|\n|notice-refresh334|notices|GET /api/messages 200  ×1|不変|' and '403' in '\n## 組織作成・公開通知・閲覧状況集計（QA-334）\n\n上位部署を管理する執筆者の組織作成、監査者の所属失効時の拒否、閲覧の実集計・明細、公開通知の全通信・物理行を照合する。\n入力拒否・認可拒否・読取りには業務更新を許さず...m
L1837 ACTIONS["notice-refresh334"] == {("GET", "/api/messages", 200, ""): 1} → Counter({('GE... 200, ''): 1}) == {('GET', '/ap..., 200, ''): 1}
L1838 "notice-refresh334" in report and SCREENS["notice-refresh334"] == "notices" → ('notice-refresh334' in '\n## 組織作成・公開通知・閲覧状況集計（QA-334）\n\n上位部署を管理する執筆者の組織作成、監査者の所属失効時の拒否、閲覧の実集計・明細、公開通知の全通信・物理行を照合する。\n入力拒否・認可拒否・読取りには業務更新を許さず...messages 200  ×1、GET /api/notices 200 after=&limit=11 ×1|不変|\n|notice-refresh334|notices|GET /api/messages 200  ×1|不変|' and 'notices' == 'notices'
L1839 "metrics-denied334" in report and delta_for("metrics-denied334") == [] → ('metrics-denied334' in '\n## 組織作成・公開通知・閲覧状況集計（QA-334）\n\n上位部署を管理する執筆者の組織作成、監査者の所属失効時の拒否、閲覧の実集計・明細、公開通知の全通信・物理行を照合する。\n入力拒否・認可拒否・読取りには業務更新を許さず...messages 200  ×1、GET /api/notices 200 after=&limit=11 ×1|不変|\n|notice-refresh334|notices|GET /api/messages 200  ×1|不変|' and [] == []
期待した例外 ValueError → 組織集計通知区間が欠落または重複しています。
期待した例外 ValueError → 組織集計通知区間が欠落または重複しています。
期待した例外 ValueError → 組織集計通知確定行または読戻しが不一致です。
期待した例外 ValueError → 組織集計通知確定行または読戻しが不一致です。
期待した例外 ValueError → 組織集計通知確定行または読戻しが不一致です。
期待した例外 ValueError → 組織集計通知確定行または読戻しが不一致です。
期待した例外 ValueError → 組織集計通知区間の全通信が不一致です。
期待した例外 ValueError → 組織集計通知区間の全通信が不一致です。
期待した例外 ValueError → 組織集計通知区間の全通信が不一致です。
期待した例外 ValueError → 組織集計通知画面起点が不一致です。
期待した例外 ValueError → 組織集計通知読込に更新SQLが混在しています。
期待した例外 ValueError → 組織集計通知実行SQL更新が不一致です。
期待した例外 ValueError → 組織集計通知実SQL読取りが不足しています。
期待した例外 ValueError → 組織集計通知読込に更新SQLが混在しています。
```
