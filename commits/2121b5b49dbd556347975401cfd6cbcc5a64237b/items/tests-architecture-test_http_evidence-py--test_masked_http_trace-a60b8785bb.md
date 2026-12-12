# 複数のHTTP応答を順序と検査式で照合し、拒否応答の本文や認証情報を掲載しない。

検査項目 `tests/architecture/test_http_evidence.py::test_masked_http_trace`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
L121 "secret" not in body and "添付 6 bytes" in body and body.count("curl -i") == len(routes) → ('secret' not in '#### 通信記録 合...・対象を開示しない応答）'
L122 "実測 HTTP 200" in body and '"count": 4' in body → ('実測 HTTP 200' in '#### 通信記録 合成試験の順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 操作 1\u3000POST /api/search\u3000実測 HTTP 200 ```sh\ncurl -i ...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '"count": 4' in '#### 通信記録 合成試験の順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 操作 1\u3000POST /api/search\u3000実測 HTTP 200 ```sh\ncurl -i ...
L123 "実測 HTTP 409" in body and '"generation": 2' in body → ('実測 HTTP 409' in '#### 通信記録 合成試験の順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 操作 1\u3000POST /api/search\u3000実測 HTTP 200 ```sh\ncurl -i ...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '"generation": 2' in '#### 通信記録 合成試験の順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 操作 1\u3000POST /api/search\u3000実測 HTTP 200 ```sh\ncurl -
L124 "実測 HTTP 204" in body and '"空"' in body → ('実測 HTTP 204' in '#### 通信記録 合成試験の順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 操作 1\u3000POST /api/search\u3000実測 HTTP 200 ```sh\ncurl -i ...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '"空"' in '#### 通信記録 合成試験の順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 操作 1\u3000POST /api/search\u3000実測 HTTP 200 ```sh\ncurl -i ...cuments
L125 body.count("応答本文：非掲載") == 3 and "公開済み" not in body and "78421" not in body → (3 == 3 and '公開済み' not in '#### 通信記録 合...・対象を開示しない応答）'
L128 f"実測 HTTP {status}" in body and entry["output"] == "本文非掲載" → ('実測 HTTP 401' in '#### 通信記録 合成試験の順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 操作 1\u3000POST /api/search\u3000実測 HTTP 200 ```sh\ncurl -i ...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '\u672c\u6587...e\u63b2\u8f09' == '\u672c\u6587...e\u63b2\u8f09'
期待した例外 ValueError → 拒否応答の本文は掲載できません。
L128 f"実測 HTTP {status}" in body and entry["output"] == "本文非掲載" → ('実測 HTTP 403' in '#### 通信記録 合成試験の順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 操作 1\u3000POST /api/search\u3000実測 HTTP 200 ```sh\ncurl -i ...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '\u672c\u6587...e\u63b2\u8f09' == '\u672c\u6587...e\u63b2\u8f09'
期待した例外 ValueError → 拒否応答の本文は掲載できません。
L128 f"実測 HTTP {status}" in body and entry["output"] == "本文非掲載" → ('実測 HTTP 404' in '#### 通信記録 合成試験の順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 操作 1\u3000POST /api/search\u3000実測 HTTP 200 ```sh\ncurl -i ...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '\u672c\u6587...e\u63b2\u8f09' == '\u672c\u6587...e\u63b2\u8f09'
期待した例外 ValueError → 拒否応答の本文は掲載できません。
期待した例外 ValueError → 応答と操作の不一致です。
期待した例外 ValueError → 実行した検査式かHTTP実測がありません。
期待した例外 ValueError → 許可していない内容です。
期待した例外 ValueError → 実行した検査式かHTTP実測がありません。
````
