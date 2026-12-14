<p align="center"><a href="README.md">English</a> &nbsp;·&nbsp; <strong>日本語</strong> &nbsp;·&nbsp; <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">
  <a href="https://www.hms-global.com/service/singray-ar"><img src="docs/assets/singray-g2.png" alt="HMS の産業用 AR グラス SiNGRAY G2。Unity と Android で開発" width="100%"></a>
</p>

<p align="center"><a href="https://www.hms-global.com/">HMS 公式</a> &nbsp;·&nbsp; <a href="https://www.hms-global.com/service/singray-ar">G2 製品情報</a> &nbsp;·&nbsp; <a href="https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK">SDK</a> &nbsp;·&nbsp; <a href="https://github.com/fangjiaji007-glitch/singray-g2-skill/releases">リリース</a></p>

# G2 First Run 開発ガイド

Codex や Claude Code に日本語で依頼して、SiNGRAY G2 の初期設定やセンサーの動作確認、Unity アプリの作成を進められます。グラスが届く前でも、Windows PC で最初の APK をビルドできます。

<table>
  <thead>
    <tr>
      <th width="185">入口</th>
      <th width="432">できること</th>
      <th width="243">試す</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="skills/g2-first-run-ja/SKILL.md"><strong>G2 Skill</strong></a></td>
      <td>Windows の環境を整えて G2 を接続</td>
      <td><a href="https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.0/G2-First-Run-0.4.0-ja-Full.zip"><strong>Full ZIP</strong></a></td>
    </tr>
    <tr>
      <td><a href="SDK%20Sample/README.ja.md"><strong>SDK Sample</strong></a></td>
      <td>100 件から選んで一つずつ検証</td>
      <td><a href="SDK%20Sample/ja/02-motion.md#test-18-1">IMU 計測</a></td>
    </tr>
    <tr>
      <td><a href="Samples/README.ja.md"><strong>Samples</strong></a></td>
      <td>サンプルの文字、配色、再生時間を変更</td>
      <td><a href="Samples/Fireworks/README.ja.md">花火</a></td>
    </tr>
  </tbody>
</table>

## クイックスタート

**Windows x64** と **Python 3.8 以上**を使います。[日本語の Full 版 v0.4.0](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.0/G2-First-Run-0.4.0-ja-Full.zip)（約 255 MiB）にはスキル、ソース、比較用 APK が入っています。ビルドには Git、Git LFS、ライセンス認証済みの Unity も必要です。

1. [SHA256SUMS.txt](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.0/SHA256SUMS.txt) と ZIP のハッシュ値を照合し、ZIP をすべて展開します。
2. お使いのエージェントに合わせて `Install-Codex.cmd` または `Install-Claude-Code.cmd` をダブルクリックします。現在のユーザーにスキルが追加されます。
3. PC で新しい会話を開き、Codex では `$g2-first-run-ja`、Claude Code では `/g2-first-run-ja` を指定して、次の依頼文を貼り付けます。

```text
実機は接続せず、この PC で標準の花火をソースからビルドし、
7 項目を確認してください。合格したら、文字を G2 TOKYO、
花火の色を桜色 #FF83B2 と金色 #FFD15C に変更し、
フェードアウトを含めて 10 秒で終わる APK を別に作ってください。
両方の APK と検証記録の保存先を教えてください。
```

**完了の目安**　エージェントが `G2StarterFireworks.apk` と `G2CustomFireworks.apk` の保存先を返します。タイトル、色、再生時間は別途グラスで確認してください。

<details>
<summary>ZIP の検証、更新、プロジェクト単位の導入</summary>

ダウンロード先で次の PowerShell コマンドを実行します。SHA-256 を日本語版のファイル名に対応する値と照合してください。

```powershell
Get-FileHash .\G2-First-Run-0.4.0-ja-Full.zip -Algorithm SHA256
```

非公開リリースのダウンロードには閲覧権限が必要です。配布担当者から ZIP と信頼できるハッシュ値を直接受け取ることもできます。HMS 開発者アカウントは不要です。インストーラーは選んだ言語だけを導入し、内容が異なる同名フォルダーは残します。更新前にスキルの保存先以外へバックアップしてください。

プロジェクトだけに導入する場合は、展開したスキルのフォルダーで、作成済みのプロジェクトを指定していずれかを実行します。

```powershell
py -3 -B scripts/install.py --agent codex --project "D:\G2Demo"
```

```powershell
py -3 -B scripts/install.py --agent claude-code --project "D:\G2Demo"
```

ほかのエージェントでは、展開した次のファイルを直接指定できます。 [SKILL.md](skills/g2-first-run-ja/SKILL.md)

</details>

<details>
<summary>軽量版をコマンドで導入する</summary>

Node.js とリポジトリの読み取り権限があれば、プロジェクト内で次のどちらかを実行できます。[Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) は既定のブランチからコピーします。`-y` の使用前に同名のスキルをバックアップしてください。

[Codex](https://developers.openai.com/codex/skills/)

```powershell
npx --yes skills@1.10.1 add fangjiaji007-glitch/singray-g2-skill --skill g2-first-run-ja --agent codex --copy -y
```

[Claude Code](https://code.claude.com/docs/en/skills)

```powershell
npx --yes skills@1.10.1 add fangjiaji007-glitch/singray-g2-skill --skill g2-first-run-ja --agent claude-code --copy -y
```

軽量版と GitHub の自動生成 ZIP にはサンプルのソースと検証基準が入っています。ビルド済み APK の同梱は Full 版のみです。

</details>

## ビルド環境と対応バージョン

| 項目 | 検証に使用した構成 |
| --- | --- |
| 開発 PC | Windows x64 · Python 3.8+ · Git · Git LFS |
| Unity Editor | **2022.3.62f3** · Android Build Support · SDK · NDK · OpenJDK |
| G2 Native SDK | [4.2.0.2 · `11cbcce`](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/tree/11cbcce4405872be2e48a6ee26ab88ba3765ba40) · [API リファレンス](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Docs/API-Reference.md) |
| 出力先 | Android ARM64 · IL2CPP · min API 30 · target API 35 |

初回は依存ファイルの取得にネットワーク接続が必要です。Unity のサインイン、ライセンス認証、OS の許可はご自身で行い、作業先とシステムドライブの両方に空き容量を確保してください。

<details>
<summary>ビルド結果の見方</summary>

- `environment.json` の `environment_verified` はローカルビルドと 7 項目の合格を示します。比較用 APK のハッシュ確認だけではビルドの確認になりません。
- `custom.json` の `custom_apk_verified` はシーン内のタイトルと設定情報の確認結果です。タイトルは印字可能な ASCII 1～32 文字、再生時間は最後のフェード 1.6 秒を含む 5～300 秒です。
- `HandMenu_Small` と `rgbrecord` にスクリプト欠落の警告がありました。関連シーンは実機で確認してください。ハッシュ値とデバッグ署名の証明書はビルドによって異なる場合があります。

</details>

## グラスで機能を試す

グラスの準備ができたら、[接続ガイド](skills/g2-first-run-ja/references/device.md) を開くか、一つのテストをエージェントに依頼します。

[物理キー](SDK%20Sample/ja/02-motion.md#test-38-1) · [RGB 映像](SDK%20Sample/ja/03-camera.md#test-x18) · [机の平面検出](SDK%20Sample/ja/05-space.md#test-x10) · [タグへの配置](SDK%20Sample/ja/06-tags.md#test-30-1)

[スキル付属の 82 件](skills/g2-first-run-ja/references/probes.md) と追加の 18 件を合わせ、100 件のテストを用意しています。v0.4.0 ZIP を利用する場合は [SDK Sample](SDK%20Sample/README.ja.md) を別途開いてください。[検証記録](SDK%20Sample/Verification.ja.md) はプロンプトとソースのオフライン確認です。実機の性能は別途測定してください。

> **APK をインストールする前に**
> SDK はカメラ、マイク、位置情報などの権限を宣言します。デバッグ版のパッケージ名は共通で `com.singray.starter.fireworks` です。対象、署名、権限、既存データを確認し、既存アプリを自動削除しないでください。

<details>
<summary>トラブル対処と報告方法</summary>

- ファイルの使用中やエラー 267 が表示されたら、プレビューを閉じ、新しい短いパスに展開し直してください。インストーラーは一時的なロックに対して最大 15 秒間再試行します。
- Unity の Android 拡張機能が端末を検出し、終了時に ADB サーバーを停止することがあります。デバッグを中断できない場合は別の PC をお使いください。
- 問題の報告にはスキル、Unity、SDK の各バージョン、再現手順、期待値、匿名化したエラーを含めます。シリアル番号、認証情報、ペアリングコード、顧客の映像は除いてください。

</details>

---

[ビルド手順](skills/g2-first-run-ja/references/build.md) · [サンプル一覧](skills/g2-first-run-ja/references/examples.md) · [計測方法](skills/g2-first-run-ja/references/measure.md) · [開発への参加](CONTRIBUTING.md) · [問題の報告](https://github.com/fangjiaji007-glitch/singray-g2-skill/issues)

<sub>製品画像の出典 <a href="https://prtimes.jp/main/html/rd/p/000000015.000110128.html">HMS株式会社の発表資料</a></sub>
