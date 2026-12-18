# ACCESS-028：管理権限を失った本人が設定画面を再読み込みすると、権限がないことを案内して管理操作を表示しない。

![ACCESS-028：管理権限を失った本人が設定画面を再読み込みすると、権限がないことを案内して管理操作を表示しない。](../screenshots/94-role-revoked.png)

#### 関連するHTTP検査（別の合成データ）

- [管理権限の剥奪を次の要求で反映し、自己剥奪、古い確認結果と非権限者による再送を拒否する。：`test_admin_role_change`](tests-test_governance-py--test_admin_role_change-f5796e4993.md)
