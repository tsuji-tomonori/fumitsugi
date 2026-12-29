# 完成の定義

- パッケージ別 C0 90％、C1 85％

## references

先行ジョブ：なし

- ロック済み依存を取得
- 固定ID・公開操作・受入変更理由と検査選定を照合
- 比較元の実測と変更・依存から実行順を決定
- PR影響候補の全量・比較版・宣言照合を保存
- 到達性の比較結果と検証元を保存

## architecture-tests

先行ジョブ：references

- ロック済み依存を取得
- 差分計画の担当ファイルと実行結果を照合

## architecture

先行ジョブ：references、architecture-tests

- ロック済み依存を取得
- 全パッケージの配置・依存・生成規約を検査

## replay

先行ジョブ：なし

- ロック済み依存を取得
- 前版と新版を同じDBに接続して公開・承認・添付・切戻し後の再改訂を検証
- モデルと実装で同じ操作列を再生し、早期公開の変異を検出
- 保存種別の形式対応を同じSHAの実HTTP・確定行と照合
- 有限モデルをTLCで探索し固定seedのITFを実装で再生
- 比較元の業務命題をLeanと独立カーネルで再検査
- 両新形式の停止時に表付き版と承認・閲覧の整合性を再生
- HTTPの実測をCedar候補と照合

## quality

先行ジョブ：なし

- ロック済み依存を取得
- 受入条件をコードから集計
- Gitフックのテキストと機密情報を検査
- 固定依存を監査して比較元の依存を復元
- 書式と型を検査
- 配布・開発コードの型と追加規則を検査

## acceptance

先行ジョブ：なし

- ロック済み依存を取得
- 配備済みの共同読取床を取得
- 受入テストと分岐カバレッジを検査
- HTTP検査式の記録を実行文脈ごとに分ける

## quint

先行ジョブ：なし

- Quintの公開・承認不変条件を検証

## lean

先行ジョブ：なし

- Leanの規程判定を証明しPythonと照合

## tutorial

先行ジョブ：なし

- 合成専用の画面と字幕・検査環境を準備
- 外部通信を遮断して承認・差戻しの実操作を再生し全フレームを復号
- 独立した配布原本を再取得し動画と目録を照合

## distribution-capture

先行ジョブ：なし

- ロック済み依存を取得
- 固定ハッシュのブラウザー資材の取得だけを再利用
- 画面を固定資材からビルド
- ブラウザーで公開・引用・閲覧集計を確認
- 画面操作の中間原本を同じ版で封印

## distribution-guides

先行ジョブ：distribution-capture

- ロック済み依存を取得
- 撮影元の画面と全案内画像を照合
- 全案内の明暗・原画・赤枠・役割別入口を実際に確認
- 全案内の実行記録と元画像の同一性を封印

## distribution-core

先行ジョブ：distribution-capture、distribution-guides

- ロック済み依存を取得
- 固定ハッシュのブラウザー資材の取得だけを再利用
- 同版画面操作原本を独立照合して復元
- LambdaをビルドしCDKを合成
- 全画面OCRと同一の配布原本を検査
- 独立した画面計測のブラウザーを準備
- 独立した合成データで画面の行と分岐を計測

## native-browser

先行ジョブ：なし

- 固定された同じ製品配布資材を独立生成
- ネイティブ表計算の隔離Chromium全工程（合成環境のみ有効）

## distribution

先行ジョブ：distribution-core、native-browser

- 両実行元の製品資材・版・全画面を照合して配布証跡を結合

## native-coverage-a

先行ジョブ：distribution-capture

- 同一配布版で隔離表計算の実計測 A を行う

## native-coverage-b

先行ジョブ：distribution-capture

- 同一配布版で隔離表計算の実計測 B を行う

## native-coverage-c

先行ジョブ：distribution-capture

- 同一配布版で隔離表計算の実計測 C を行う

## native-coverage

先行ジョブ：distribution-core、native-coverage-a、native-coverage-b、native-coverage-c

- 同一版の独立した隔離工程を全量・重複なしで照合して結合する

## native-pyodide-unit

先行ジョブ：distribution-core

- 固定製品Wasmの独立純処理実測を行う

## scale

先行ジョブ：なし

- 文書・版・閲覧権・監査件数から検索と深いページを実測

## reports

先行ジョブ：acceptance、distribution、scale、architecture、replay、references、tutorial、quality、native-coverage-a、native-coverage-b、native-coverage-c、native-coverage、native-pyodide-unit

- 素材を含まない動画照合記録の実行版・試行を確認
- 静的解析の対象と規則・実行版・試行を確認
- 配布物の展開先を準備
- 配布と同じ展開先の契約を照合し、証跡の入力を配置
- 独立した網羅率の計測元と記録を照合して証跡に追加
- 実CLI・子プロセスの明細と検査元を照合して証跡に追加
- 到達性の基準・実行・試行・差分を独立照合して証跡に追加
- PR影響候補の全量・比較版・実行・試行・本文を再照合して証跡に追加
- 表計算の独立計測元と同一配布・実行位置を照合して証跡に追加
- Wasm純処理の実測・配布製品・fixtureを独立照合して証跡に追加
- 設計資料・項目別証跡を生成し、本文と実行結果を照合

## G1

先行ジョブ：references

- 必須検査の結果を照合

## G2

先行ジョブ：architecture

- 必須検査の結果を照合

## G3

先行ジョブ：quint、lean、replay

- 必須検査の結果を照合

## G4

先行ジョブ：quality、acceptance、distribution-capture、distribution-guides、distribution-core、native-browser、distribution、scale

- 必須検査の結果を照合

## G5

先行ジョブ：reports、native-pyodide-unit、native-coverage-a、native-coverage-b、native-coverage-c、native-coverage

- 必須検査の結果を照合

## test

先行ジョブ：G1、G2、G3、G4、G5

- 全検査の成功を確認
- 受入条件と網羅率の実測を最終判定する
