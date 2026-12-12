# 全バケットで用途・暗号化・TLSを検査し、公開入口・版・配備記録の権限混在を拒否する。

検査項目 `tests/architecture/test_infrastructure.py::test_bucket_protection`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L273 purpose in {"portal", "revisions", "verification"} and purpose not in roles → ('portal' in {'portal', 'revisions', 'verification'} and 'portal' not in {})
L275 all(props["PublicAccessBlockConfiguration"].values()) → True
L277 encryption[0]["ServerSideEncryptionByDefault"]["SSEAlgorithm"] == "AES256" → 'AES256' == 'AES256'
L273 purpose in {"portal", "revisions", "verification"} and purpose not in roles → ('revisions' in {'portal', 'revisions', 'verification'} and 'revisions' not in {'portal': 'SiteE53D7754'})
L275 all(props["PublicAccessBlockConfiguration"].values()) → True
L277 encryption[0]["ServerSideEncryptionByDefault"]["SSEAlgorithm"] == "AES256" → 'AES256' == 'AES256'
L273 purpose in {"portal", "revisions", "verification"} and purpose not in roles → ('verification' in {'portal', 'revisions', 'verification'} and 'verification' not in {'portal': 'SiteE53D7754', 'revisions': 'Documents7E5B2978'})
L275 all(props["PublicAccessBlockConfiguration"].values()) → True
L277 encryption[0]["ServerSideEncryptionByDefault"]["SSEAlgorithm"] == "AES256" → 'AES256' == 'AES256'
L278 set(roles) == {"portal", "revisions", "verification"} → {'portal', 'r...verification'} == {'portal', 'r...verification'}
L286 any(
                s["Effect"] == "Deny"
                and s.get("Condition", {}).get("Bool", {}).get("aws:SecureTransport") == "false"
                and s["Action"] == "s3:*"
                for s in statements
            ) → True
L293 all(s["Principal"] not in ("*", {"AWS": "*"}) for s in allowed) → True
L295 bool(edge) == (purpose == "portal") → True == ('portal' == 'portal'
L297 all("AWS:SourceArn" in s["Condition"]["StringEquals"] for s in edge) → True
L286 any(
                s["Effect"] == "Deny"
                and s.get("Condition", {}).get("Bool", {}).get("aws:SecureTransport") == "false"
                and s["Action"] == "s3:*"
                for s in statements
            ) → True
L293 all(s["Principal"] not in ("*", {"AWS": "*"}) for s in allowed) → True
L295 bool(edge) == (purpose == "portal") → False == ('revisions' == 'portal'
L286 any(
                s["Effect"] == "Deny"
                and s.get("Condition", {}).get("Bool", {}).get("aws:SecureTransport") == "false"
                and s["Action"] == "s3:*"
                for s in statements
            ) → True
L293 all(s["Principal"] not in ("*", {"AWS": "*"}) for s in allowed) → True
L295 bool(edge) == (purpose == "portal") → False == ('verification' == 'portal'
L299 len(allowed) == 1 and allowed[0]["Principal"] == {"AWS": {"Ref": "E2EInvoker"}} → (1 == 1 and {'AWS': {'Ref': 'E2EInvoker'}} == {'AWS': {'Ref': 'E2EInvoker'}}
L300 set(allowed[0]["Action"]) == {"s3:GetObject", "s3:PutObject"} → {'s3:GetObjec...s3:PutObject'} == {'s3:GetObjec...s3:PutObject'}
L301 "/commits/*/production.json" in json.dumps(allowed[0]["Resource"]) → '/commits/*/production.json' in '{"Fn::Join": ["", [{"Fn::GetAtt": ["Evidence4CC26D68", "Arn"]}, "/commits/*/production.json"]]}'
L310 len(statements) == 1 and set(statements[0]["Action"]) == {"s3:GetObject", "s3:PutObject"} → (1 == 1 and {'s3:GetObjec...s3:PutObject'} == {'s3:GetObjec...s3:PutObject'}
L312 roles["revisions"] in scope and "/revisions/*" in scope → ('Documents7E5B2978' in '{"Fn::Join": ["", [{"Fn::GetAtt": ["Documents7E5B2978", "Arn"]}, "/revisions/*"]]}' and '/revisions/*' in '{"Fn::Join": ["", [{"Fn::GetAtt": ["Documents7E5B2978", "Arn"]}, "/revisions/*"]]}')
L273 purpose in {"portal", "revisions", "verification"} and purpose not in roles → ('portal' in {'portal', 'revisions', 'verification'} and 'portal' not in {})
L275 all(props["PublicAccessBlockConfiguration"].values()) → True
L277 encryption[0]["ServerSideEncryptionByDefault"]["SSEAlgorithm"] == "AES256" → 'AES256' == 'AES256'
期待した例外 AssertionError → assert (None in {'portal', 'revisions', 'verification'})
L273 purpose in {"portal", "revisions", "verification"} and purpose not in roles → ('portal' in {'portal', 'revisions', 'verification'} and 'portal' not in {})
L275 all(props["PublicAccessBlockConfiguration"].values()) → True
L277 encryption[0]["ServerSideEncryptionByDefault"]["SSEAlgorithm"] == "AES256" → 'AES256' == 'AES256'
L273 purpose in {"portal", "revisions", "verification"} and purpose not in roles → ('revisions' in {'portal', 'revisions', 'verification'} and 'revisions' not in {'portal': 'SiteE53D7754'})
期待した例外 AssertionError → assert False
L273 purpose in {"portal", "revisions", "verification"} and purpose not in roles → ('portal' in {'portal', 'revisions', 'verification'} and 'portal' not in {})
L275 all(props["PublicAccessBlockConfiguration"].values()) → True
L277 encryption[0]["ServerSideEncryptionByDefault"]["SSEAlgorithm"] == "AES256" → 'AES256' == 'AES256'
L273 purpose in {"portal", "revisions", "verification"} and purpose not in roles → ('revisions' in {'portal', 'revisions', 'verification'} and 'revisions' not in {'portal': 'SiteE53D7754'})
L275 all(props["PublicAccessBlockConfiguration"].values()) → True
期待した例外 AssertionError → assert 'unknown' == 'AES256'
L273 purpose in {"portal", "revisions", "verification"} and purpose not in roles → ('portal' in {'portal', 'revisions', 'verification'} and 'portal' not in {})
L275 all(props["PublicAccessBlockConfiguration"].values()) → True
L277 encryption[0]["ServerSideEncryptionByDefault"]["SSEAlgorithm"] == "AES256" → 'AES256' == 'AES256'
L273 purpose in {"portal", "revisions", "verification"} and purpose not in roles → ('revisions' in {'portal', 'revisions', 'verification'} and 'revisions' not in {'portal': 'SiteE53D7754'})
L275 all(props["PublicAccessBlockConfiguration"].values()) → True
L277 encryption[0]["ServerSideEncryptionByDefault"]["SSEAlgorithm"] == "AES256" → 'AES256' == 'AES256'
L273 purpose in {"portal", "revisions", "verification"} and purpose not in roles → ('verification' in {'portal', 'revisions', 'verification'} and 'verification' not in {'portal': 'SiteE53D7754', 'revisions': 'Documents7E5B2978'})
L275 all(props["PublicAccessBlockConfiguration"].values()) → True
L277 encryption[0]["ServerSideEncryptionByDefault"]["SSEAlgorithm"] == "AES256" → 'AES256' == 'AES256'
L278 set(roles) == {"portal", "revisions", "verification"} → {'portal', 'r...verification'} == {'portal', 'r...verification'}
L286 any(
                s["Effect"] == "Deny"
                and s.get("Condition", {}).get("Bool", {}).get("aws:SecureTransport") == "false"
                and s["Action"] == "s3:*"
                for s in statements
            ) → True
L293 all(s["Principal"] not in ("*", {"AWS": "*"}) for s in allowed) → True
L295 bool(edge) == (purpose == "portal") → True == ('portal' == 'portal'
L297 all("AWS:SourceArn" in s["Condition"]["StringEquals"] for s in edge) → True
期待した例外 AssertionError → assert False
```
