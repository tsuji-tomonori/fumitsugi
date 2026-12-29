# 実合成の購読・起動・SNS配送権限を一続きで確認し、複数障害の再送と秘密の非転載を検証する。

検査項目 `tests/architecture/test_infrastructure.py::test_incident_delivery_binding`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1326 len(policy_names) == 2 and len(set(policy_names)) == 2 → (2 == 2 and 2 == 2)
L1330 f"`{flow}` → `{topic}`" in original and "実購読者" in original → ('`FailureDelivery21E3CE4A` → `Failures8A3E1A2F`' in '# API・Lambdaのログ経路\n\nFastAPIのOpenAPIとCDKの合成結果を突合した設計情報です。実環境のログや通知を読み出した結果ではありません。\n\n通知対象のロググループ：`Operations993AC38D...loudWatchの閲覧権限が必要です。配送関数自身は通知元から外し、転送元グループも照合します。\nLambdaが生成する形式のストリーム名だけをリンクに使います。不明な名前は転記せず、固定の購読グループと調査時間帯を案内します。\n' and '実購読者' in '# API・Lambdaのログ経路\n\nFastAPIのOpenAPIとCDKの合成結果を突合した設計情報です。実環境のログや通知を読み出した結果ではありません。\n\n通知対象の
L1375 parts != original_parts → ['{"StartAt":"SendFailure","States":{"SendFailure":{"End":true,"Retry":[{"ErrorEquals":["SNS.InternalError","SNS.Throt...,"Parameters":{"TopicArn":"', {'Ref': 'Failures8A3E1A2F'}, '","Message.$":"$.message","Subject":"文継の処理で障害が発生しました"}}}}'] != ['{"StartAt":"SendFailure","States":{"SendFailure":{"End":true,"Retry":[{"ErrorEquals":["SNS.InternalError","SNS.Throt...,"Parameters":{"TopicArn":"', {'Ref
L1375 parts != original_parts → ['{"StartAt":"SendFailure","States":{"SendFailure":{"End":true,"Retry":[{"ErrorEquals":["SNS.InternalError","SNS.Throt...publish","Parameters":{"TopicArn":"', {'Ref': 'Failures8A3E1A2F'}, '","Message.$":"$","Subject":"文継の処理で障害が発生しました"}}}}'] != ['{"StartAt":"SendFailure","States":{"SendFailure":{"End":true,"Retry":[{"ErrorEquals":["SNS.InternalError","SNS.Throt...,"Parameters":{"TopicArn":"', {'Ref
L1375 parts != original_parts → ['{"StartAt":"SendFailure","States":{"SendFailure":{"End":true,"Retry":[{"ErrorEquals":["SNS.InternalError","SNS.Throt...,"Parameters":{"TopicArn":"', {'Ref': 'Failures8A3E1A2F'}, '","Message.$":"$.message","Subject":"文継の処理で障害が発生しました"}}}}'] != ['{"StartAt":"SendFailure","States":{"SendFailure":{"End":true,"Retry":[{"ErrorEquals":["SNS.InternalError","SNS.Throt...,"Parameters":{"TopicArn":"', {'Ref
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1382 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1382 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1382 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1382 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1382 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1382 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1382 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1382 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1382 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1382 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1382 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1382 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1382 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1382 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1382 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1382 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1388 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1395 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1395 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1395 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1395 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1395 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1395 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1395 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1395 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1395 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
L1463 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L1395 inventory.read_text() == original → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ClientError → An error occurred (ThrottlingException) when calling the StartExecution operation: 
L1564 [item["name"] for item in delivered] == names[:2] → ['71090361836...cf533a54b72f'] == ['71090361836...cf533a54b72f']
L1571 [item["name"] for item in delivered] == [*names[:2], *names] → ['71090361836...6b0dccabb1c5'] == ['71090361836...6b0dccabb1c5']
L1573 len(by_name) == 3 and all(len(message.encode()) <= NOTICE_MAX_BYTES for message in by_name.values()) → (3 == 3 and True)
L1574 all(private not in value and "b" * 24 not in value for value in by_name.values()) → True
L1575 "障害ログ件数：2" in by_name[names[0]] and "700000〜1800000" in by_name[names[0]] → ('障害ログ件数：2' in '障害分類：外部依存、非同期\n要求ID：00000000-0000-4000-a000-000000000710\n相関ID：00000000-0000-4000-a000-000000000710\n障害ログ件数：2（今回の購読配信...g-events/2026$2F12$2F25$2Ffixture-stream$5B1$5D$5B0123456789abcdef0123456789abcdef$5D$3Fstart$3D700000$26end$3D1800000' and '700000〜1800000' in '障害分類：外部依存、非同期\n要求ID：00000000-0000-4000-a000-000000000710\n相関ID：00000000-0000-4000-a000-000000000710\n障害ログ件数：2（今回の購読配信..
L1576 unrelated not in by_name[names[0]] and "処理" not in by_name[names[0]] → ('00000000-00...000000000712' not in '障害分類：外部依存、非...nd$3D1800000'
L1577 unrelated not in by_name[names[1]] and rid not in by_name[names[2]] → ('00000000-00...000000000712' not in '障害分類：非同期\n要...nd$3D2300000'
```
