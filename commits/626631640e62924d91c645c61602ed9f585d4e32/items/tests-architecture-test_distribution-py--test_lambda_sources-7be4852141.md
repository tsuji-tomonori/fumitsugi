# 業務Lambdaは実行する4パッケージの全モジュールを同じ階層で配布する。

検査項目 `tests/architecture/test_distribution.py::test_lambda_sources`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L23 {p.relative_to(staged) for p in (staged / "packages").rglob("*.py")} == expected → {PosixPath('p...ors.py'), ...} == {PosixPath('p...ors.py'), ...}
L25 (staged / path).read_bytes() == path.read_bytes() → b'import math...8\xb6\xb3"}\n' == b'import math...8\xb6\xb3"}\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'import math...turn scores\n' == b'import math...turn scores\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'from dateti...isoformat()\n' == b'from dateti...isoformat()\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'from __futu...ad_bytes())\n' == b'from __futu...ad_bytes())\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'import json...in results]\n' == b'import json...in results]\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'"""AWS\xe3\...l}",\n    )\n' == b'"""AWS\xe3\...l}",\n    )\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x83...of(access))\n' == b'"""\xe3\x83...of(access))\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'from __futu...turn result\n' == b'from __futu...turn result\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'import logg...ted": True}\n' == b'import logg...ted": True}\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'import base...turn result\n' == b'import base...turn result\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'from packag..."], facts)}\n' == b'from packag..."], facts)}\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'from enum i...ict.UNKNOWN\n' == b'from enum i...ict.UNKNOWN\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x83...cess", row)\n' == b'"""\xe3\x83...cess", row)\n'
L25 (staged / path).read_bytes() == path.read_bytes() → b'import base...length=24)]\n' == b'import base...length=24)]\n'
```
