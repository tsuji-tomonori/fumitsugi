---
name: verify-fumitsugi-tests
description: 文継の受入条件と検証結果を更新する。
---

1. 機能を追加したら、利用者ができることを受入テストの日本語docstringに書く。CIが受入条件を集計する。
2. 状態遷移は tests/formal/publication.qnt と対応するpytestを更新する。三値判定は tests/formal/Decision.lean、Pythonとの照合、実装テストを更新する。
3. task verify と task test:mutation を実行し、変更前の実装で成功して変異で失敗することを確認する。
4. 画面は tests/e2e/portal.cjs で利用者の導線を検証する。Verifyの集約ジョブ test と自動生成した証跡を確認する。
