# 有限モデルと実装再生

対象版 `405a64c44b16677b8ea1f538502304734b41a47b`　実行 52724018785　TLC 試行 1　受入試行 1。

[型検査とTLCログ、反例、ITF](finite-models.json)。全10モデル完走。未対応・未完走なし。Quint 0.34.0、Apalache 0.62.4、safe を検査。

|モデル|操作上限|生成数|相異なる状態|深さ|秒|
|---|---:|---:|---:|---:|---:|
|access|16|68|57|17|18.848|
|admin|16|705|109|17|5.089|
|approval_graph|有限集合全体|282|28|7|4.487|
|approval_graph_layers|有限集合全体|10064|774|18|5.615|
|decision_race|有限集合全体|7|3|2|4.086|
|document_authorization|有限集合全体|7|5|4|4.356|
|publication|10|488557|78656|11|5.443|
|storage_governance|5|91561|11510|6|6.101|
|storage_records|6|39201|5783|7|5.383|
|suspension|10|79424|10523|11|4.847|

上限付きは原モデルの init・step に操作回数を加えた有限射影。世代を更新し続ける申請と管理権限は16、版の更新と停止後の再申請は10、物理行は6、設定と問合せは5操作まで。深さには初期状態を含む。TLCは指紋による状態比較を使い、デッドロックと活性は対象外。既存の乱択検査（seed 42、最大16操作、1000標本）および任意列の帰納証明とは区別する。

## 固定 seed 42 の実装照合

`tests/test_finite_replay.py::test_quint_trace_replay` は確定後の閲覧状態・世代、公開版・未決版・未決票数、競合時の状態・世代差・決定監査件数を照合する。公開通知など投影外の値はこの照合には含めない。反例では最初の承認で監査0件の仮説を棄却した。

- access / withdrawTest　3操作、初期状態を含む4段階
- access / revokeAndReapplyTest　4操作、初期状態を含む5段階
- decision_race / approveFirstTest　2操作、初期状態を含む3段階
- decision_race / returnFirstTest　2操作、初期状態を含む3段階
- publication / twoStagesTest　4操作、初期状態を含む5段階
- publication / returnedRequestTest　5操作、初期状態を含む6段階
- publication / replacesVotesTest　3操作、初期状態を含む4段階
