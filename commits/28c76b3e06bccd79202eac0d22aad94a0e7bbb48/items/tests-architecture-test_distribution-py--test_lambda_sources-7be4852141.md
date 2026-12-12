# 業務Lambdaは実行する4パッケージの全モジュールを同じ階層で配布する。

検査項目 `tests/architecture/test_distribution.py::test_lambda_sources`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L26 {p.relative_to(staged) for p in (staged / "packages").rglob("*.py")} == expected → {PosixPath('p...api.py'), ...} == {PosixPath('p...api.py'), ...}
L27 (staged / "packages/agent/src/candidates.py").is_file() → True
L28 not list(staged.rglob("*.onnx")) and not (staged / "packages/model/encoder").exists() → (not [] and not False)
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe7\xa2... candidates\n' == b'"""\xe7\xa2... candidates\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'from pydant...\x80\x82"}}\n' == b'from pydant...\x80\x82"}}\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\xa4...8\xb6\xb3"}\n' == b'"""\xe6\xa4...8\xb6\xb3"}\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe9\x80...r in rows))\n' == b'"""\xe9\x80...r in rows))\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe7\xae...nt},\n    )\n' == b'"""\xe7\xae...nt},\n    )\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x90...return body\n' == b'"""\xe5\x90...return body\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'from dateti...isoformat()\n' == b'from dateti...isoformat()\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x9c...entifier))}\n' == b'"""\xe6\x9c...entifier))}\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'from typing... str | None\n' == b'from typing... str | None\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x83...cess", row)\n' == b'"""\xe3\x83...cess", row)\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x96...turn result\n' == b'"""\xe6\x96...turn result\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe8\xa6...ict.UNKNOWN\n' == b'"""\xe8\xa6...ict.UNKNOWN\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x85...turn result\n' == b'"""\xe5\x85...turn result\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'from typing...8\xb6\xb3"]\n' == b'from typing...8\xb6\xb3"]\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'from packag..."], facts)}\n' == b'from packag..."], facts)}\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x96...urn openapi\n' == b'"""\xe6\x96...urn openapi\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x8b...urn current\n' == b'"""\xe6\x8b...urn current\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'from __futu...turn result\n' == b'from __futu...turn result\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'from packag...ration: int\n' == b'from packag...ration: int\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'import json...ues)\n    )\n' == b'import json...ues)\n    )\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'import base...9\x96\x8b"]\n' == b'import base...9\x96\x8b"]\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'import math...turn scores\n' == b'import math...turn scores\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe9\x9d...ted": True}\n' == b'"""\xe9\x9d...ted": True}\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe8\xaa...s, scores)]\n' == b'"""\xe8\xaa...s, scores)]\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""AWS\xe3\...afe, [safe]\n' == b'"""AWS\xe3\...afe, [safe]\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe9\x85...ved": True}\n' == b'"""\xe9\x85...ved": True}\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\xb0...ad_bytes())\n' == b'"""\xe6\xb0...ad_bytes())\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe9\x9b...verse=True)\n' == b'"""\xe9\x9b...verse=True)\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""OpenAPI\...route.name]\n' == b'"""OpenAPI\...route.name]\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""API\xe3\...turn record\n' == b'"""API\xe3\...turn record\n'
L30 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x83...of(access))\n' == b'"""\xe3\x83...of(access))\n'
```
