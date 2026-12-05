# 業務Lambdaは実行する4パッケージの全モジュールを同じ階層で配布する。

検査項目 `tests/architecture/test_distribution.py::test_lambda_sources`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L23 {p.relative_to(staged) for p in (staged / "packages").rglob("*.py")} == expected → {PosixPath('p...ory.py'), ...} == {PosixPath('p...ory.py'), ...}
L25 (staged / path).read_bytes() == path.read_bytes() → b'import math...turn scores\n' == b'import math...turn scores\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x83...cess", row)\n' == b'"""\xe3\x83...cess", row)\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'from packag...ationChange\n' == b'from packag...ationChange\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe9\x9d...ted": True}\n' == b'"""\xe9\x9d...ted": True}\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'from pydant...\x80\x82"}}\n' == b'from pydant...\x80\x82"}}\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe9\x85...ved": True}\n' == b'"""\xe9\x85...ved": True}\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x8b...subject"]))\n' == b'"""\xe6\x8b...subject"]))\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe7\xae...nt},\n    )\n' == b'"""\xe7\xae...nt},\n    )\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x83...of(access))\n' == b'"""\xe3\x83...of(access))\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'from __futu...turn result\n' == b'from __futu...turn result\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'from packag... str | None\n' == b'from packag... str | None\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'import json...in results]\n' == b'import json...in results]\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'"""AWS\xe3\...afe, [safe]\n' == b'"""AWS\xe3\...afe, [safe]\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'from dateti...isoformat()\n' == b'from dateti...isoformat()\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\xb0...ad_bytes())\n' == b'"""\xe6\xb0...ad_bytes())\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'"""OpenAPI\...route.name]\n' == b'"""OpenAPI\...route.name]\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'"""API\xe3\...turn record\n' == b'"""API\xe3\...turn record\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'from packag..."], facts)}\n' == b'from packag..."], facts)}\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'import base...length=24)]\n' == b'import base...length=24)]\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe8\xa6...ict.UNKNOWN\n' == b'"""\xe8\xa6...ict.UNKNOWN\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'from typing...8\xb6\xb3"]\n' == b'from typing...8\xb6\xb3"]\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x96...urn openapi\n' == b'"""\xe6\x96...urn openapi\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\xa4...8\xb6\xb3"}\n' == b'"""\xe6\xa4...8\xb6\xb3"}\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x96...turn result\n' == b'"""\xe6\x96...turn result\n'
```
