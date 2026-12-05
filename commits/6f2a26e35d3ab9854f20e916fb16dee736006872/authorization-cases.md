# 文書認可の検証範囲

Quintの有限モデルから4役割・5段階の判定を生成します。

| 操作 | 要件・受入条件 |
| --- | --- |
| read | ACCESS-003 |
| attachment | ACCESS-009 |
| sections | KNOW-003 |
| search | KNOW-006 |
| citation | KNOW-004 |
| workspace | PUB-003 |
| publish_vote | PUB-006 |
| access_vote | ACCESS-014 |

単体は業務の認可判定、HTTP・DB結合は保存状態と外部処理回数を照合します。それぞれの実行結果はreplayのJUnitに記録します。
Leanの証明対象は規程レビューの適合・不適合です。三値判定のPythonとの照合結果をleanジョブに記録します。
