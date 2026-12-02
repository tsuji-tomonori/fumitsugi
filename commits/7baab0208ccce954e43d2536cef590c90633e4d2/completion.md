# 完成の定義

- パッケージ別 C0 90％、C1 85％

## quality

先行ジョブ：なし

- ロック済み依存を取得
- 受入条件をコードから集計
- Gitフックのテキストと機密情報を検査
- 書式と型を検査

## acceptance

先行ジョブ：なし

- ロック済み依存を取得
- 受入テストと分岐カバレッジを検査

## quint

先行ジョブ：なし

- Quintの公開・承認不変条件を検証

## lean

先行ジョブ：なし

- Leanの規程判定を証明しPythonと照合

## distribution

先行ジョブ：なし

- ロック済み依存を取得
- 画面とLambdaをビルドしCDKを合成
- ブラウザーで公開・引用・閲覧集計を確認

## scale

先行ジョブ：なし

- 監査履歴2,000万件で索引と照会結果を実測

## reports

先行ジョブ：acceptance、distribution、scale

- 設計資料・項目別証跡を生成し、本文と実行結果を照合

## test

先行ジョブ：quality、acceptance、quint、lean、distribution、reports

- 全検査の成功を確認
