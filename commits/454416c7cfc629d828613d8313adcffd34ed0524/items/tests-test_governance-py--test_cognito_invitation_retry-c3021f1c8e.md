# 招待の再試行で同じCognitoアカウントを確認し、異なる氏名への置換や二重送信を防ぐ。

検査項目 `tests/test_governance.py::test_cognito_invitation_retry`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L381 directory.provision(event, None) == {"subject": "123"} → {'subject': '123'} == {'subject': '123'}
L382 client.admin_create_user.call_args.kwargs["DesiredDeliveryMediums"] == ["EMAIL"] → ['EMAIL'] == ['EMAIL']
L387 directory.provision(event, None) == {"subject": "123"} → {'subject': '123'} == {'subject': '123'}
L388 directory.provision({**event, "name": "別人"}, None) == {"conflict": True} → {'conflict': True} == {'conflict': True}
期待した例外 ClientError → An error occurred (TooManyRequestsException) when calling the AdminCreateUser operation: Unknown
```
