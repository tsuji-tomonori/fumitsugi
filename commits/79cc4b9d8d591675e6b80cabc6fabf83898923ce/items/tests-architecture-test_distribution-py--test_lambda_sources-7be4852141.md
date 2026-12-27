# 業務Lambdaは実行する4パッケージの全モジュールを同じ階層で配布する。

検査項目 `tests/architecture/test_distribution.py::test_lambda_sources`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L36 check → True
L36 check → True
L48 args == [
            "uv",
            "pip",
            "install",
            "--require-hashes",
            "--only-binary",
            ":all:",
            "--python-platform",
            "x86_64-manylinux_2_34",
            "--python-version",
            "3.14",
            "--target",
            args[-3],
            "-r",
            "build/lambda-requirements.txt",
        ] → ['uv', 'pip',... ':all:', ...] == ['uv', 'pip',... ':all:', ...]
L64 Path(args[-1]).read_bytes() == export_receipt → b'synthetic d...dency receipt' == b'synthetic d...dency receipt'
L66 target.resolve().parent.is_relative_to(Path("build").resolve()) and target.name == "function" → (True and 'function' == 'function'
L67 list(target.iterdir()) == [] → [] == []
L83 install_count == 1 and "DSQL Layer SHA-256" not in capsys.readouterr().out → (1 == 1 and 'DSQL Layer SHA-256' not in ''
L88 archive.read("python/psycopg/__init__.py") == fixture_source → b'# stable locked fixture\n' == b'# stable locked fixture\n'
L89 "python/certifi/cacert.pem" in archive.namelist() → 'python/certifi/cacert.pem' in ['python/certifi/__init__.py', 'python/certifi/cacert.pem', 'python/psycopg/__init__.py', 'python/psycopg_binary/__init__.py']
L36 check → True
L36 check → True
L48 args == [
            "uv",
            "pip",
            "install",
            "--require-hashes",
            "--only-binary",
            ":all:",
            "--python-platform",
            "x86_64-manylinux_2_34",
            "--python-version",
            "3.14",
            "--target",
            args[-3],
            "-r",
            "build/lambda-requirements.txt",
        ] → ['uv', 'pip',... ':all:', ...] == ['uv', 'pip',... ':all:', ...]
L64 Path(args[-1]).read_bytes() == export_receipt → b'synthetic d...dency receipt' == b'synthetic d...dency receipt'
L66 target.resolve().parent.is_relative_to(Path("build").resolve()) and target.name == "function" → (True and 'function' == 'function'
L67 list(target.iterdir()) == [] → [] == []
L36 check → True
L36 check → True
L48 args == [
            "uv",
            "pip",
            "install",
            "--require-hashes",
            "--only-binary",
            ":all:",
            "--python-platform",
            "x86_64-manylinux_2_34",
            "--python-version",
            "3.14",
            "--target",
            args[-3],
            "-r",
            "build/lambda-requirements.txt",
        ] → ['uv', 'pip',... ':all:', ...] == ['uv', 'pip',... ':all:', ...]
L64 Path(args[-1]).read_bytes() == export_receipt → b'synthetic d...dency receipt' == b'synthetic d...dency receipt'
L66 target.resolve().parent.is_relative_to(Path("build").resolve()) and target.name == "function" → (True and 'function' == 'function'
L67 list(target.iterdir()) == [] → [] == []
L94 install_count == 3 and not stale.exists() and layer.read_bytes() == before → (3 == 3 and not False and b'PK\x03\x04\...1\x00\x00\x00' == b'PK\x03\x04\...1\x00\x00\x00'
L95 capsys.readouterr().out.splitlines() == [f"DSQL Layer SHA-256: {hashlib.sha256(before).hexdigest()}"] → ['DSQL Layer ...6f6fbf2daca8'] == ['DSQL Layer ...6f6fbf2daca8']
L97 {p.relative_to(staged) for p in (staged / "packages").rglob("*.py")} == expected → {PosixPath('p...api.py'), ...} == {PosixPath('p...api.py'), ...}
L98 (staged / "packages/agent/src/candidates.py").is_file() → True
L99 not list(staged.rglob("*.onnx")) and not (staged / "packages/model/encoder").exists() → (not [] and not False)
L101 (staged / path).read_bytes() == path.read_bytes() → b'from typing...8\xb6\xb3"]\n' == b'from typing...8\xb6\xb3"]\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""OpenAPI\...route.name]\n' == b'"""OpenAPI\...route.name]\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe9\x85...ved": True}\n' == b'"""\xe9\x85...ved": True}\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""API\xe3\...turn record\n' == b'"""API\xe3\...turn record\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'from packag..."], facts)}\n' == b'from packag..."], facts)}\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe4\xbf..._text(cell)\n' == b'"""\xe4\xbf..._text(cell)\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x82...str(error)}\n' == b'"""\xe3\x82...str(error)}\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe7\x8f...exdigest()}\n' == b'"""\xe7\x8f...exdigest()}\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe8\xa1...ew["sheet"]\n' == b'"""\xe8\xa1...ew["sheet"]\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'from dateti...isoformat()\n' == b'from dateti...isoformat()\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\xb0...ad_bytes())\n' == b'"""\xe6\xb0...ad_bytes())\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe8\xa1...TIO,\n    }\n' == b'"""\xe8\xa1...TIO,\n    }\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe9\x9b...turn output\n' == b'"""\xe9\x9b...turn output\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x83...cess", row)\n' == b'"""\xe3\x83...cess", row)\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x9c...entifier))}\n' == b'"""\xe6\x9c...entifier))}\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x90...turn result\n' == b'"""\xe5\x90...turn result\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe8\xa6...ict.UNKNOWN\n' == b'"""\xe8\xa6...ict.UNKNOWN\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe7\x8f...{}),\n    )\n' == b'"""\xe7\x8f...{}),\n    )\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x85...ges,\n    }\n' == b'"""\xe5\x85...ges,\n    }\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'import hash...ues)\n    )\n' == b'import hash...ues)\n    )\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x96...turn result\n' == b'"""\xe6\x96...turn result\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe7\x89...") from exc\n' == b'"""\xe7\x89...") from exc\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe9\x9d...ted": True}\n' == b'"""\xe9\x9d...ted": True}\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe9\x80...r in rows))\n' == b'"""\xe9\x80...r in rows))\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe8\xaa...s, scores)]\n' == b'"""\xe8\xaa...s, scores)]\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'from __futu...turn result\n' == b'from __futu...turn result\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x89...82",\n    )\n' == b'"""\xe6\x89...82",\n    )\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe9\x96...name, args)\n' == b'"""\xe9\x96...name, args)\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'import math...turn scores\n' == b'import math...turn scores\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""AWS\xe3\...afe, [safe]\n' == b'"""AWS\xe3\...afe, [safe]\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\xa4...8\xb6\xb3"}\n' == b'"""\xe6\xa4...8\xb6\xb3"}\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe8\xa1...eturn False\n' == b'"""\xe8\xa1...eturn False\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x85...turn result\n' == b'"""\xe5\x85...turn result\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe7\xae...nt},\n    )\n' == b'"""\xe7\xae...nt},\n    )\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x90...return body\n' == b'"""\xe5\x90...return body\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'from pydant...\x80\x82"}}\n' == b'from pydant...\x80\x82"}}\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'import base...9\x96\x8b"]\n' == b'import base...9\x96\x8b"]\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x8b...urn current\n' == b'"""\xe6\x8b...urn current\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x90...eturn table\n' == b'"""\xe5\x90...eturn table\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe8\xa1...3\x80\x82")\n' == b'"""\xe8\xa1...3\x80\x82")\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'from typing... str | None\n' == b'from typing... str | None\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x98...e["value"])\n' == b'"""\xe6\x98...e["value"])\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe4\xbf...t in voted]\n' == b'"""\xe4\xbf...t in voted]\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe7\xa2...lure.ASYNC)\n' == b'"""\xe7\xa2...lure.ASYNC)\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x96...urn openapi\n' == b'"""\xe6\x96...urn openapi\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x85...turn result\n' == b'"""\xe5\x85...turn result\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x83...of(access))\n' == b'"""\xe3\x83...of(access))\n'
L101 (staged / path).read_bytes() == path.read_bytes() → b'from typing...ue is None)\n' == b'from typing...ue is None)\n'
L36 check → True
L36 check → True
L48 args == [
            "uv",
            "pip",
            "install",
            "--require-hashes",
            "--only-binary",
            ":all:",
            "--python-platform",
            "x86_64-manylinux_2_34",
            "--python-version",
            "3.14",
            "--target",
            args[-3],
            "-r",
            "build/lambda-requirements.txt",
        ] → ['uv', 'pip',... ':all:', ...] == ['uv', 'pip',... ':all:', ...]
L64 Path(args[-1]).read_bytes() == export_receipt → b'synthetic d...dency receipt' == b'synthetic d...dency receipt'
L66 target.resolve().parent.is_relative_to(Path("build").resolve()) and target.name == "function" → (True and 'function' == 'function'
L67 list(target.iterdir()) == [] → [] == []
L36 check → True
L36 check → True
L48 args == [
            "uv",
            "pip",
            "install",
            "--require-hashes",
            "--only-binary",
            ":all:",
            "--python-platform",
            "x86_64-manylinux_2_34",
            "--python-version",
            "3.14",
            "--target",
            args[-3],
            "-r",
            "build/lambda-requirements.txt",
        ] → ['uv', 'pip',... ':all:', ...] == ['uv', 'pip',... ':all:', ...]
L64 Path(args[-1]).read_bytes() == export_receipt → b'synthetic d...dency receipt' == b'synthetic d...dency receipt'
L66 target.resolve().parent.is_relative_to(Path("build").resolve()) and target.name == "function" → (True and 'function' == 'function'
L67 list(target.iterdir()) == [] → [] == []
期待した例外 SystemExit → 同じlockから再構築したLayerのSHAが異なります。
L106 install_count == 5 and layer.read_bytes() != before → (5 == 5 and b'PK\x03\x04\x14\x00\x00\x00\x08\x00\x00\x00!\x00\xfa\xd9\xdc\x8d\x1a\x00\x00\x00\x18\x00\x00\x00\x1a\x00\x00\x00pytho...01\x00python/psycopg_binary/__init__.pyPK\x05\x06\x00\x00\x00\x00\x04\x00\x04\x00&\x01\x00\x00\x9b\xe0\x01\x00\x00\x00' != b'PK\x03\x04\x14\x00\x00\x00\x08\x00\x00\x00!\x00\xfa\xd9\xdc\x8d\x1a\x00\x00\x00\x18\x00\x00\x00\x1a\x00\x00\x00pytho...01\x00python/psycopg_bi
L107 "DSQL Layer SHA-256" not in capsys.readouterr().out → 'DSQL Layer SHA-256' not in ''
```
