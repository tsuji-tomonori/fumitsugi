# 招待の再試行で同じCognitoアカウントを確認し、異なる氏名への置換や二重送信を防ぐ。

検査項目 `tests/test_governance.py::test_cognito_invitation_retry`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L597 directory.provision(event, None) == {"subject": "123"} → {'subject': '123'} == {'subject': '123'}
L598 client.admin_create_user.call_args.kwargs["DesiredDeliveryMediums"] == ["EMAIL"] → ['EMAIL'] == ['EMAIL']
L603 directory.provision(event, None) == {"subject": "123"} → {'subject': '123'} == {'subject': '123'}
L604 directory.provision({**event, "name": "別人"}, None) == {"conflict": True} → {'conflict': True} == {'conflict': True}
期待した例外 ClientError → An error occurred (TooManyRequestsException) when calling the AdminCreateUser operation: Unknown
```
