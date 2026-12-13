[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# SiNGRAY G2 First Run 日本語版

いつもの Codex や Claude Code に日本語で依頼して、G2 の初期設定やサンプルのビルドを進められます。**グラスが手元になくても、花火の文字・色・再生時間を変えた Android アプリ（APK）を作れます。** Unity のコードを手で書く必要も、新しい開発プラットフォームへの登録もありません。

## 目的から選ぶ

初めての場合はスキルを導入してください。導入済みなら目的のプロンプトから始められます。

| 入口 | 目的 |
|---|---|
| [G2 Skill](skills/g2-first-run-ja/SKILL.md) | 導入、接続、Unity 環境の固定、APK のビルド |
| [SDK Sample](SDK%20Sample/README.ja.md) | 一件ずつ確認。頭の動き、RGB 映像、机の平面検出から開始 |
| [Samples](Samples/README.ja.md) | 小さなアプリを再現・変更し、共有方法を確認 |

[Native SDK 4.2.0.2](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/tree/11cbcce4405872be2e48a6ee26ab88ba3765ba40) · [API リファレンス](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Docs/API-Reference.md) · [検証範囲と制限](SDK%20Sample/Verification.ja.md)

SDK は HMS-Unity が別途管理します。スキル単体または v0.4.0 ZIP を利用する場合、上記のプロンプト集は別途開いてください。

## 1. スキルをインストールする

### 初めての方には Full 版がおすすめです

1. [日本語版 Full ZIP（v0.4.0）](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.0/G2-First-Run-0.4.0-ja-Full.zip) と [SHA256SUMS.txt](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.0/SHA256SUMS.txt) を入手します。非公開リポジトリへのアクセス権がない場合は、配布担当者から両方のファイルをオフラインで受け取れます。
2. ZIP の SHA-256 を一覧の同名ファイルと照合し、Windows で「すべて展開」を選びます。インストールには Python 3.8 以上が必要です。
3. 展開先で、お使いのエージェントに対応するファイルをダブルクリックします。インストーラーがコピーするのはスキル一式です。Unity と G2 SDK はビルドの準備段階で取得します。

| エージェント | ダブルクリックするファイル | 個人用のインストール先 |
|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `Install-Codex.cmd` | `~/.agents/skills/g2-first-run-ja/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `Install-Claude-Code.cmd` | `~/.claude/skills/g2-first-run-ja/` |

特定のプロジェクトだけで使う場合は、ダブルクリックの代わりに、展開した `SKILL.md` のあるフォルダーで PowerShell を開きます。下記のパスを既存のプロジェクトに置き換え、該当する 1 行だけを実行してください。

```powershell
py -3 -B .\scripts\install.py --agent codex --project "D:\G2\MyProject"
py -3 -B .\scripts\install.py --agent claude-code --project "D:\G2\MyProject"
```

### GitHub から軽量版を入れる場合

軽量版には同じソースと検証用データが含まれます。ビルド済みの比較用 APK も必要な場合は Full 版を選んでください。Node.js と npx が使え、リポジトリを読み取れる環境で、対象プロジェクトのルートから [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) のコマンドをどちらか 1 行実行します。同名のスキルがあれば、事前にバックアップしてください。

```shell
npx --yes skills@1.10.1 add fangjiaji007-glitch/singray-g2-skill --skill g2-first-run-ja --agent codex --copy -y
npx --yes skills@1.10.1 add fangjiaji007-glitch/singray-g2-skill --skill g2-first-run-ja --agent claude-code --copy -y
```

## 2. 新しい会話で花火を作る

PC 上でコマンドを実行できるエージェントを開きます。Codex なら次の文章をそのまま送ってください。Claude Code では先頭を `/g2-first-run-ja` に変えます。

> $g2-first-run-ja G2 は初めてです。グラスはまだ接続しません。まずこの PC の環境を確認し、標準の花火をソースからビルドして検証してください。合格したら文字を「G2 TOKYO」、色を桜色（#FF83B2）と金色（#FFD15C）の 2 色に変更し、フェードアウトを含めて 10 秒で終わる APK を別に作ってください。元の APK と検証記録を残し、両方の保存先を教えてください。

ビルド対象は Windows x64、Unity 2022.3.62f3、Android Build Support、公開 G2 Native SDK 4.2.0.2 です。初回の準備には Git、Git LFS、インターネット接続、有効な Unity ライセンスが必要です。Unity へのサインイン、規約への同意、OS の権限確認はご自身で行ってください。

## 3. 結果を確かめる

| 表示された結果 | 確認できたこと | 残すもの |
|---|---|---|
| `environment_verified` | この PC で標準の花火をビルドし、署名や依存関係など 7 項目に合格 | 標準版 APK、`environment.json`、`receipt.json`、`Editor.log` |
| `custom_apk_verified` | 同じ検証回の記録を使って別の APK を生成し、シーンのタイトルと設定情報を確認 | 変更版 APK、シーンのコピー、`custom.json`、ビルド記録 |

**実機での表示、花火の色、再生時間、操作感は別途確認します。** 比較用 APK のハッシュ確認だけでは、この PC でのビルド成功は判定できません。タイトルは半角の印字可能な ASCII 文字 1～32 文字、再生時間は最後の 1.6 秒のフェードアウトを含めて 5～300 秒です。テスト用 APK はデバッグ署名付きです。SDK はカメラ、マイク、位置情報などの権限を宣言します。標準版と変更版はパッケージ名が同じなので、端末への上書きや削除の前に対象と署名を確認し、利用者の許可を得てください。

グラスが届いたら、例えば「`/g2-first-run-ja` 開梱したところです。ホーム画面から Wi-Fi 接続、最初のサンプルの起動まで、一つずつ案内して」と依頼できます。ペアリングとカメラなどの権限確認はグラス上で行います。

## 詳しい手順と開発者向け資料

[スキルの入口](skills/g2-first-run-ja/SKILL.md) · [初期設定と接続](skills/g2-first-run-ja/references/device.md) · [Unity ビルドとトラブル対応](skills/g2-first-run-ja/references/build.md) · [サンプルと Hub の 14 機能](skills/g2-first-run-ja/references/examples.md) · [82 項目のテストカード](skills/g2-first-run-ja/references/probes.md) · [性能の測り方](skills/g2-first-run-ja/references/measure.md) · [公開 SDK の基準バージョン](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/tree/11cbcce4405872be2e48a6ee26ab88ba3765ba40) · [保守手順](CONTRIBUTING.md)

## Windows での注意点

- 大きな APK が他のプロセスで一時的に使用される場合があります。インストーラーは検証済みフォルダーの移動を最大 15 秒間再試行します。ファイルの使用中やエラー 267 が表示されたら、プレビューを閉じ、新しい短いローカルパスに展開し直してください。以前のスキルは残しておきます。
- ビルドだけでも Unity の Android 拡張機能が ADB デバイスを検出し、終了時に ADB サーバーを停止することがあります。中断できないデバッグ作業がある場合は、別の PC をお使いください。グラスでの動作は別途検証が必要です。
