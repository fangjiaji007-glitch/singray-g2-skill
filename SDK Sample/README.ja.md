[English](README.md) · **日本語** · [简体中文](README.zh-CN.md)

# SDK Sample · G2 の機能を一つずつ確認

[日本語版スキルを導入](../README.ja.md)し、Codex は `$g2-first-run-ja`、Claude Code は `/g2-first-run-ja` を指定します。他のローカルエージェントには [SKILL.md](../skills/g2-first-run-ja/SKILL.md) を読み込ませます。目的を選び、該当の枠を一つコピーしてください。

**最初のテスト**　実機がなければシーンの確認から始めます。実機があれば IMU、机の平面検出、タグの順に試せます。

[57.1 シーン確認](ja/09-system.md#test-57-1)　·　[59.2 APK ビルド](ja/09-system.md#test-59-2)　·　[18.1 IMU 10 秒](ja/02-motion.md#test-18-1)　·　[38.1 決定と戻る](ja/02-motion.md#test-38-1)　·　[X18 RGB 映像](ja/03-camera.md#test-x18)　·　[X10 机の平面](ja/05-space.md#test-x10)　·　[30.1 実寸立方体](ja/06-tags.md#test-30-1)

```text
G2 First Run で 18.1「頭を回すので慣性センサーの値を集計して」だけを確認。
付属の IMU 計測を使い、5 秒静止して 5 秒ゆっくり向きを変える。
最初のサンプルまでの時間、新規数と角速度の生のピーク値を記録し停止する。
ポーリングを機器のレートと混同しない。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**判定方法**　最初の有効サンプル、増加する時刻の件数、角速度の生のピーク値、停止結果を確認します。データなし、模擬、終了失敗は区別します。コンパイルだけでは機器の動作を確認できません。

## 目的から探す

| 分野 | 件数 | 主な入口 |
|---|---:|---|
| [起動・モード・両眼追跡](ja/01-runtime.md) | 13 | [X01](ja/01-runtime.md#test-x01) · [01.1](ja/01-runtime.md#test-01-1) · [02.2](ja/01-runtime.md#test-02-2) |
| [IMU・環境光・キー](ja/02-motion.md) | 9 | [18.1](ja/02-motion.md#test-18-1) · [X04](ja/02-motion.md#test-x04) · [38.1](ja/02-motion.md#test-38-1) |
| [RGB・魚眼カメラ](ja/03-camera.md) | 13 | [X18](ja/03-camera.md#test-x18) · [07.2](ja/03-camera.md#test-07-2) · [10.1](ja/03-camera.md#test-10-1) |
| [深度・点群・RGBD・校正](ja/04-depth.md) | 15 | [14.1](ja/04-depth.md#test-14-1) · [15.1](ja/04-depth.md#test-15-1) · [16.1](ja/04-depth.md#test-16-1) |
| [平面・メッシュ・空間地図](ja/05-space.md) | 7 | [X10](ja/05-space.md#test-x10) · [23.1](ja/05-space.md#test-23-1) · [25.2](ja/05-space.md#test-25-2) |
| [タグと QR コード](ja/06-tags.md) | 6 | [26.1](ja/06-tags.md#test-26-1) · [27.1](ja/06-tags.md#test-27-1) · [30.1](ja/06-tags.md#test-30-1) |
| [手・視線・キーボード・眼球追跡](ja/07-interaction.md) | 14 | [34.2](ja/07-interaction.md#test-34-2) · [37.2](ja/07-interaction.md#test-37-2) · [39.1](ja/07-interaction.md#test-39-1) |
| [合成・録画・配信・音声](ja/08-media.md) | 11 | [41.1](ja/08-media.md#test-41-1) · [42.2](ja/08-media.md#test-42-2) · [43.1](ja/08-media.md#test-43-1) |
| [システム・接続・ビルド](ja/09-system.md) | 12 | [48.1](ja/09-system.md#test-48-1) · [50.1](ja/09-system.md#test-50-1) · [59.2](ja/09-system.md#test-59-2) |

全 100 件のうち 82 件は v0.4.0 と同じ番号です。X01～X18 はこの一覧の追加分なので、番号だけでなく枠内を全文コピーします。模擬、読み取り、未提供の確認を含み、100 件が実機で動作するという意味ではありません。

## 一件ずつ進める

```text
この SDK Sample を読み、18.1、38.1、X18、X10 を一つずつ案内してください。
操作と予想される結果を最初に説明してください。
導入、データ収集、設定変更の前に確認します。
番号、ファームウェア、SDK 版、実際のモード、期待値、観察結果、根拠と終了処理を記録してください。
実機がなければソースのみ確認し、実機未確認とします。
入口がなければ推測せずその項目で止め、私の観察結果を待ってください。
次回は未完了から再開します。
```

連続テストではこのフォルダーの GitHub リンクかローカルパスを渡してください。単体テストなら枠内だけで使えます。

[API の範囲と検証記録](Verification.ja.md)　·　[Native SDK 4.2.0.2](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/tree/11cbcce4405872be2e48a6ee26ab88ba3765ba40)　·　[Samples](../Samples/README.ja.md)
