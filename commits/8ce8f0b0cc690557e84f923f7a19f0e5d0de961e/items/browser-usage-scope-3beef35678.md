# OPS-051：監査担当には現在の所属で参照できる文書の集計と明細だけを表示する。

![OPS-051：監査担当には現在の所属で参照できる文書の集計と明細だけを表示する。](../screenshots/usage-scope.png)

#### 関連するHTTP検査（別の合成データ）

- [兼務は一人として集計し、異動で閲覧権がなくなった後も所属監査の履歴は保持する。：`test_usage_after_membership_move`](tests-test_governance-py--test_usage_after_membership_move-533c00ae84.md)

- [利用者と公開状態で集計範囲を絞り、所属監査の出力を要求IDと期間で限定する。：`test_usage_and_audit_export`](tests-test_governance-py--test_usage_and_audit_export-00d9fcebe0.md)
