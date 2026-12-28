# 開発者は配布する関数・モジュールの規模上限と旧実装の限定範囲を確認し、上限の緩和を拒否できる。

検査項目 `tests/architecture/test_python_policy.py::test_delivery_limits`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L14 policy.LIMITS == {"module": 850, "branch": 65, "function": 320} → {'module': 85... 'branch': 65} == {'module': 85...unction': 320}
L15 policy.sizes("unit", ast.parse("\n" * 849 + "i=1\n# end"), {})[1]["module"] == 850 → 850 == 850
期待した例外 ValueError → 規模の上限を超えています。unit  module 851
期待した例外 ValueError → 規模の上限を超えています。unit many function 321
期待した例外 ValueError → 規模の上限を超えています。unit f branch 66
L26 maxima == dict(branch=65, module=320, function=320) → {'module': 32... 'branch': 65} == {'branch': 65...unction': 320}
L29 active == {("unit", "", "module"): 851} → {('unit', '', 'module'): 851} == {('unit', '', 'module'): 851}
期待した例外 ValueError → 規模の上限を超えています。unit  module 852
期待した例外 ValueError → 規模の上限を超えています。unit  module 853
期待した例外 ValueError → 配布規則の閾値または例外理由が不正です。
期待した例外 ValueError → 既存例外の追加または上限の無断変更です。
期待した例外 ValueError → 配布規則の閾値または例外理由が不正です。
L42 policy.sizes("unit", tree, {})[1]["branch"] == 1 → 1 == 1
```
