# 業務Lambdaは実行する4パッケージの全モジュールを同じ階層で配布する。

検査項目 `tests/architecture/test_distribution.py::test_lambda_sources`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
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
L100 "The Noto Project Authors" in license_file.read_text(encoding="utf-8") → 'The Noto Project Authors' in 'Copyright 2022 The Noto Project Authors (https://github.com/notofonts/math)\n\nThis Font Software is licensed under t...E, ARISING\nFROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM\nOTHER DEALINGS IN THE FONT SOFTWARE.\n'
L101 "SIL Open Font License, Version 1.1" in license_file.read_text(encoding="utf-8") → 'SIL Open Font License, Version 1.1' in 'Copyright 2022 The Noto Project Authors (https://github.com/notofonts/math)\n\nThis Font Software is licensed under t...E, ARISING\nFROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM\nOTHER DEALINGS IN THE FONT SOFTWARE.\n'
L103 (staged / "packages/agent/src/candidates.py").is_file() → True
L104 not list(staged.rglob("*.onnx")) and not (staged / "packages/model/encoder").exists() → (not [] and not False)
L105 not (staged / "native-activation.json").exists() → not False
L107 (staged / path).read_bytes() == path.read_bytes() → b'from packag..."], facts)}\n' == b'from packag..."], facts)}\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x90...return body\n' == b'"""\xe5\x90...return body\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x8b...urn current\n' == b'"""\xe6\x8b...urn current\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Word\xe3...3\x80\x82")\n' == b'"""Word\xe3...3\x80\x82")\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Excel\xe...urn results\n' == b'"""Excel\xe...urn results\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x88...ICT,\n    )\n' == b'"""\xe5\x88...ICT,\n    )\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'from typing... str | None\n' == b'from typing... str | None\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\xae...mt, bundle)\n' == b'"""\xe5\xae...mt, bundle)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Word\xe8...return data\n' == b'"""Word\xe8...return data\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Excel\xe...  ],\n    )\n' == b'"""Excel\xe...  ],\n    )\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe7\xa2...lure.ASYNC)\n' == b'"""\xe7\xa2...lure.ASYNC)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Word\xe3...urrent % 2)\n' == b'"""Word\xe3...urrent % 2)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe9\x96...ICT,\n    )\n' == b'"""\xe9\x96...ICT,\n    )\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Word\xe8...grid.sync()\n' == b'"""Word\xe8...grid.sync()\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x9c...ted.pkg.raw\n' == b'"""\xe6\x9c...ted.pkg.raw\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x82....pkg.start)\n' == b'"""\xe3\x82....pkg.start)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x82...str(error)}\n' == b'"""\xe3\x82...str(error)}\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x90...turn result\n' == b'"""\xe5\x90...turn result\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe8\xa1...TIO,\n    }\n' == b'"""\xe8\xa1...TIO,\n    }\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\xa4...turn result\n' == b'"""\xe6\xa4...turn result\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe8\xa6...y.remove(n)\n' == b'"""\xe8\xa6...y.remove(n)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'from __futu...p=by_group)\n' == b'from __futu...p=by_group)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Word\xe3...ields(doc))\n' == b'"""Word\xe3...ields(doc))\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x9c...ICT,\n    )\n' == b'"""\xe6\x9c...ICT,\n    )\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe7\x89...") from exc\n' == b'"""\xe7\x89...") from exc\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x9c...ad_bytes())\n' == b'"""\xe6\x9c...ad_bytes())\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'from typing...8\xb6\xb3"]\n' == b'from typing...8\xb6\xb3"]\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x85..., **result}\n' == b'"""\xe5\x85..., **result}\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Excel\xe....pkg.start)\n' == b'"""Excel\xe....pkg.start)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe7\xb7...   )\n    )\n' == b'"""\xe7\xb7...   )\n    )\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'from dateti...isoformat()\n' == b'from dateti...isoformat()\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\xa4...es),\n    }\n' == b'"""\xe5\xa4...es),\n    }\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Office \...     i += 1\n' == b'"""Office \...     i += 1\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe7\xae...nt},\n    )\n' == b'"""\xe7\xae...nt},\n    )\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Excel\xe...return None\n' == b'"""Excel\xe...return None\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'import math...turn scores\n' == b'import math...turn scores\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\xae...vious(item)\n' == b'"""\xe6\xae...vious(item)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x82...w.after = 0\n' == b'"""\xe3\x82...w.after = 0\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'Copyright 2...T SOFTWARE.\n' == b'Copyright 2...T SOFTWARE.\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x85...ems() if v}\n' == b'"""\xe5\x85...ems() if v}\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""AWS\xe3\...afe], False\n' == b'"""AWS\xe3\...afe], False\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x95...e).decode()\n' == b'"""\xe6\x95...e).decode()\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x83...urn mapping\n' == b'"""\xe3\x83...urn mapping\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x90...: 0,\n    }\n' == b'"""\xe5\x90...: 0,\n    }\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x96... identifier\n' == b'"""\xe6\x96... identifier\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x8e...ue(value)})\n' == b'"""\xe6\x8e...ue(value)})\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe8\xa8...3\x80\x82")\n' == b'"""\xe8\xa8...3\x80\x82")\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'from typing...return self\n' == b'from typing...return self\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x96...5\xbc\x8f"}\n' == b'"""\xe6\x96...5\xbc\x8f"}\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x90...eturn table\n' == b'"""\xe5\x90...eturn table\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'import base...9\x96\x8b"]\n' == b'import base...9\x96\x8b"]\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Office M...ded,\n    }\n' == b'"""Office M...ded,\n    }\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe4\xbf..._text(cell)\n' == b'"""\xe4\xbf..._text(cell)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe9\x9b...turn output\n' == b'"""\xe9\x9b...turn output\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x82...alue, opts)\n' == b'"""\xe3\x82...alue, opts)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x89...82",\n    )\n' == b'"""\xe6\x89...82",\n    )\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x82...collection)\n' == b'"""\xe3\x82...collection)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""API\xe3\...turn record\n' == b'"""API\xe3\...turn record\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Word\xe8...efresh(doc)\n' == b'"""Word\xe8...efresh(doc)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe7\xb5...le",\n    )\n' == b'"""\xe7\xb5...le",\n    )\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Office\x... + ".rels")\n' == b'"""Office\x... + ".rels")\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x83...\n        ]\n' == b'"""\xe3\x83...\n        ]\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Word\xe3..."), prompt)\n' == b'"""Word\xe3..."), prompt)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x83...em),\n    )\n' == b'"""\xe3\x83...em),\n    )\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe8\xa1...grid.sync()\n' == b'"""\xe8\xa1...grid.sync()\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Word\xe3...emove(node)\n' == b'"""Word\xe3...emove(node)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe7\x9b...return None\n' == b'"""\xe7\x9b...return None\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe9\x85...ved": True}\n' == b'"""\xe9\x85...ved": True}\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Excel\xe...ppend(item)\n' == b'"""Excel\xe...ppend(item)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Word\xe3...n str(page)\n' == b'"""Word\xe3...n str(page)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\xa0...emove(node)\n' == b'"""\xe6\xa0...emove(node)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Word\xe3...emove(node)\n' == b'"""Word\xe3...emove(node)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""OpenAPI\...route.name]\n' == b'"""OpenAPI\...route.name]\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x82...data_table}\n' == b'"""\xe3\x82...data_table}\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe4\xbf...t in voted]\n' == b'"""\xe4\xbf...t in voted]\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe8\xa1...eturn False\n' == b'"""\xe8\xa1...eturn False\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe9\x80...r in rows))\n' == b'"""\xe9\x80...r in rows))\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe7\xb7....pkg.start)\n' == b'"""\xe7\xb7....pkg.start)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x88...ICT,\n    )\n' == b'"""\xe5\x88...ICT,\n    )\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Excel\xe...RVICE"),\n}\n' == b'"""Excel\xe...RVICE"),\n}\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x96...turn result\n' == b'"""\xe6\x96...turn result\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Word\xe3...dded\n    )\n' == b'"""Word\xe3...dded\n    )\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Word\xe3...w_x, new_y)\n' == b'"""Word\xe3...w_x, new_y)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'\x00\x01\x0...\x03 \x00\x00' == b'\x00\x01\x0...\x03 \x00\x00'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe9\x96...name, args)\n' == b'"""\xe9\x96...name, args)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x85...turn result\n' == b'"""\xe5\x85...turn result\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x96...ue": issue}\n' == b'"""\xe6\x96...ue": issue}\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe7\x8f... view=view)\n' == b'"""\xe7\x8f... view=view)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Word\xe3...remove(run)\n' == b'"""Word\xe3...remove(run)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x96...urn openapi\n' == b'"""\xe6\x96...urn openapi\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x83...n(details)}\n' == b'"""\xe3\x83...n(details)}\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe9\x85....getvalue()\n' == b'"""\xe9\x85....getvalue()\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe9\x80...LICT\n    )\n' == b'"""\xe9\x80...LICT\n    )\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Word\xe3...ew(indices)\n' == b'"""Word\xe3...ew(indices)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x85...turn result\n' == b'"""\xe5\x85...turn result\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\xa4...True\n    )\n' == b'"""\xe6\xa4...True\n    )\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x96... return "1"\n' == b'"""\xe6\x96... return "1"\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x85...es),\n    }\n' == b'"""\xe5\x85...es),\n    }\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe8\xa1...3\x80\x82")\n' == b'"""\xe8\xa1...3\x80\x82")\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe7\xb5...LICT\n    )\n' == b'"""\xe7\xb5...LICT\n    )\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x8f...es.items()}\n' == b'"""\xe5\x8f...es.items()}\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x96...ent]\n    )\n' == b'"""\xe6\x96...ent]\n    )\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Word\xe3...3\x80\x82")\n' == b'"""Word\xe3...3\x80\x82")\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Excel \x...3\x80\x82")\n' == b'"""Excel \x...3\x80\x82")\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x83...5\x8a\xb9"}\n' == b'"""\xe3\x83...5\x8a\xb9"}\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe9\x9d...ted": True}\n' == b'"""\xe9\x9d...ted": True}\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\xbd...82",\n    }\n' == b'"""\xe5\xbd...82",\n    }\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x83...nd - start)\n' == b'"""\xe3\x83...nd - start)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\xa4...8\xb6\xb3"}\n' == b'"""\xe6\xa4...8\xb6\xb3"}\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe8\xa1...ew["sheet"]\n' == b'"""\xe8\xa1...ew["sheet"]\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x83...return rows\n' == b'"""\xe3\x83...return rows\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe8\xa6...viewRecord)\n' == b'"""\xe8\xa6...viewRecord)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x82...ell in row]\n' == b'"""\xe3\x82...ell in row]\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\xa4...eturn False\n' == b'"""\xe6\xa4...eturn False\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe4\xb8...ICT,\n    )\n' == b'"""\xe4\xb8...ICT,\n    )\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe7\xa2...* scale, 3)\n' == b'"""\xe7\xa2...* scale, 3)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'import hash...ues)\n    )\n' == b'import hash...ues)\n    )\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'from pydant...80\x82"}\n}\n' == b'from pydant...80\x82"}\n}\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x9c...turn result\n' == b'"""\xe6\x9c...turn result\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\xb0...onn.close()\n' == b'"""\xe6\xb0...onn.close()\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe7\x8f...exdigest()}\n' == b'"""\xe7\x8f...exdigest()}\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x82...eturn cells\n' == b'"""\xe3\x82...eturn cells\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe9\x80...82",\n    )\n' == b'"""\xe9\x80...82",\n    )\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x82... val=label)\n' == b'"""\xe3\x82... val=label)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\xae...lf, target)\n' == b'"""\xe6\xae...lf, target)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\xae...409, STALE)\n' == b'"""\xe5\xae...409, STALE)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x85...te(results)\n' == b'"""\xe5\x85...te(results)\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x85...hart_pages}\n' == b'"""\xe5\x85...hart_pages}\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x97...cal,\n    }\n' == b'"""\xe6\x97...cal,\n    }\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe8\xaa..."function")\n' == b'"""\xe8\xaa..."function")\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe3\x83...of(access))\n' == b'"""\xe3\x83...of(access))\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x85...turn result\n' == b'"""\xe5\x85...turn result\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe8\xaa...s, scores)]\n' == b'"""\xe8\xaa...s, scores)]\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe4\xb8...ist(items)}\n' == b'"""\xe4\xb8...ist(items)}\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""Office\x...  ],\n    }\n' == b'"""Office\x...  ],\n    }\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe5\x8e...eturn False\n' == b'"""\xe5\x8e...eturn False\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe8\xa6...ict.UNKNOWN\n' == b'"""\xe8\xa6...ict.UNKNOWN\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x93...unctions()}\n' == b'"""\xe6\x93...unctions()}\n'
L107 (staged / path).read_bytes() == path.read_bytes() → b'"""\xe6\x98...e["value"])\n' == b'"""\xe6\x98...e["value"])\n'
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
L112 install_count == 5 and layer.read_bytes() != before → (5 == 5 and b'PK\x03\x04\x14\x00\x00\x00\x08\x00\x00\x00!\x00\xfa\xd9\xdc\x8d\x1a\x00\x00\x00\x18\x00\x00\x00\x1a\x00\x00\x00pytho...01\x00python/psycopg_binary/__init__.pyPK\x05\x06\x00\x00\x00\x00\x04\x00\x04\x00&\x01\x00\x00\x9b\xe0\x01\x00\x00\x00' != b'PK\x03\x04\x14\x00\x00\x00\x08\x00\x00\x00!\x00\xfa\xd9\xdc\x8d\x1a\x00\x00\x00\x18\x00\x00\x00\x1a\x00\x00\x00pytho...01\x00python/psycopg_bi
L113 "DSQL Layer SHA-256" not in capsys.readouterr().out → 'DSQL Layer SHA-256' not in ''
```
