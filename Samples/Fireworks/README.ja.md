[English](README.md) · **日本語** · [简体中文](README.zh-CN.md)

# 2 色の花火

Windows のローカル環境で G2 First Run v0.4.0、Unity 2022.3.62f3、公開 SDK 4.2.0.2 を使用します。標準版の後で値を一つ変えて試せます。タイトルは印字可能な ASCII 1～32 文字、再生時間は最後の 1.6 秒のフェードを含む 5～300 秒です。

```text
G2 First Run で標準の花火をソースからビルドし、7 項目を照合してください。
合格後、文字を G2 TOKYO、花火の色を桜色 #FF83B2 と金色 #FFD15C の 2 色に変更し、フェードアウトを含めて 10 秒で終了する APK を作ってください。
標準版を残し、タイトルと設定を検証して両方の保存先を教えてください。
実機には接続しません。
```

| 言語 | タイトル | 配色 | 秒数 |
|---|---|---|---:|
| 中文 | HELLO G2 | `#61DEFF` + `#FFBA32` | 8 |
| English | G2 SKY | `#35C8FF` + `#AB68FF` | 9 |
| 日本語 | G2 TOKYO | `#FF83B2` + `#FFD15C` | 10 |

3 種とも Codex で標準版と変更版を別々にビルドし、変更版 APK 内のタイトルと設定情報を確認済みです。標準版は `environment_verified`、変更版は `custom_apk_verified` が目印です。両眼での読みやすさ、色、表示開始からフェード終了と終了処理までの時間は実機未確認です。ビルドにはスクリプト欠落の警告があり、関連シーンの確認が必要です。

付属の学習用ソースを利用します。デバッグ版のパッケージ名は共通で `com.singray.starter.fireworks` です。SDK はカメラ、マイク、位置情報などの権限を宣言します。ビルドだけではインストールされません。端末、署名、権限、既存データを確認し、既存のアプリを自動削除しないでください。

[Samples](../README.ja.md) · [G2 First Run](../../README.ja.md) · [Lite v0.4.0](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/tag/v0.4.0-lite)
