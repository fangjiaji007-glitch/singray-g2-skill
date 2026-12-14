[English](START-HERE.md) · [简体中文](START-HERE.zh-CN.md) · **日本語**　 | 　[トップに戻る](README.ja.md)

# はじめての方へ · AI で最初の G2 アプリを作ろう

**SiNGRAY G2 First Run · v0.4.1 Lite**

## このスキルを作った理由

AI コーディングエージェントを使ったことがあれば、「頭を動かすと、グラスからどんな値が取れる？」という一言から G2 を試せます。SDK の資料を読み込んだり、API を探したり、Unity を習得したりする前に、自分の言葉でアイデアを試せるように、このスキルを作りました。

スキルは G2 の手順、作例、確認用スクリプトを普段のエージェントに渡します。目的を伝えると、必要な資料を探し、プログラムを準備し、結果の見方を案内します。API の制約を知りたいときに該当箇所を一緒に読みます。

> 初めての方は手順 1 から、「エージェントへの依頼」の文をローカルのエージェントに送ります。グラスなしでも手順 5 まで進めます。端末とアプリがある方は [手順 6 へ](#s6)。

1. [GitHub で入手するもの](#s1)
2. [スキルを呼び出す](#s2)
3. [開発 PC を点検する](#s3)
4. [最初の APK を作る](#s4)
5. [言葉で花火を変える](#s5)
6. [G2 で確かめる](#s6)
7. [次に試すこと](#s7)

<a id="s1"></a>

## 1 · GitHub で入手するもの

[GitHub · SiNGRAY G2](https://github.com/fangjiaji007-glitch/singray-g2-skill) を開きます。README は案内ページです。フォルダー名で中身を、上部のリポジトリ名でトップを開けます。初回は言語別の ZIP が 1 つあれば十分です。GitHub へのログインやクローンは不要です。

[Demo](Demo/README.ja.md) は花火などのアプリ別の作例、[SDK Sample](SDK%20Sample/README.ja.md) はカメラや頭の動きなど機能別のテスト集です。[skills](https://github.com/fangjiaji007-glitch/singray-g2-skill/tree/main/skills) にはエージェント用の手順とスクリプト、[tools](https://github.com/fangjiaji007-glitch/singray-g2-skill/tree/main/tools) には保守担当者向けのツールがあります。

1. [Releases](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/tag/v0.4.1-lite) で v0.4.1-lite の Assets を開くか、ここから [G2-First-Run-0.4.1-ja-Lite.zip](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.1-lite/G2-First-Run-0.4.1-ja-Lite.zip) と照合用の [SHA256SUMS.txt](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.1-lite/SHA256SUMS.txt) を保存します。Code → Download ZIP はリポジトリ全体、Source code はソース一式です。
2. ダウンロード先のアドレスバーに `powershell` と入力して Enter を押し、下のコマンドを実行します。Hash 欄と一覧の同名 ZIP の値を、大文字と小文字を区別せず全桁照合します。

```powershell
Get-FileHash .\G2-First-Run-0.4.1-ja-Lite.zip -Algorithm SHA256
```

> **✓ 確認ポイント**　一致したら ZIP を右クリックして「すべて展開」。SKILL.md と 2 つの Install ファイルを確認します。不一致なら実行せず同じ版を再取得します。

<a id="s2"></a>

## 2 · スキルを呼び出す

Windows x64、Python 3.8 以上、ローカルのフォルダーを開いてコマンドを実行できる Codex または Claude Code を用意します。ブラウザーのチャットだけでも手順は読めます。PC の確認はローカルで行います。

使うエージェントのインストーラーだけをダブルクリックし、表示された保存先を控えます。この操作で個人用フォルダーにスキルが入ります。Unity は後で準備します。

Codex　`Install-Codex.cmd` → `$g2-first-run-ja`

Claude Code　`Install-Claude-Code.cmd` → `/g2-first-run-ja`

空のフォルダー（例 `D:\G2Demo`）をエージェントで開きます。新しい会話で上記のスキル名を入力して選び、下の依頼文を送ります。次回も同じ方法で始められます。

**エージェントへの依頼**

```text
インストールした g2-first-run-ja を読み、実際に開いた SKILL.md のパス、バージョン、作業フォルダー、できることを教えてください。
まだツールの導入やグラスへの接続はしないでください。
```

> **✓ 確認ポイント**　保存先、バージョン 0.4.1、作業フォルダーが一致すれば準備完了です。見つからないときはインストーラーの種類を確認して会話を開き直します。旧版が競合する場合はスキルフォルダーの外にバックアップします。

<a id="s3"></a>

## 3 · 開発 PC を点検する

Unity はシーンとコードをまとめるエディターです。完成した Android インストールファイルが APK です。Lite には花火のソースと照合基準が入り、初回ビルドにはネット接続が必要です。

**エージェントへの依頼**

```text
Python、Git、Git LFS、Unity ライセンス、Android モジュール、空き容量を変更せず確認してください。
実際の版とパスを、準備済み・不足・未確認に分け、私が行う操作を一つずつ教えてください。
```

[ビルド手順](skills/g2-first-run-ja/references/build.md) と照合します。Unity Editor 2022.3.62f3 の有効なライセンス、Android Build Support（SDK、NDK、OpenJDK）、G2 Native SDK 4.2.0.2 を使います。不足があれば「ダウンロード内容を説明してから、不足分を導入してください」と依頼します。Unity ログイン、ライセンス、OS の確認はご自身で行います。

> **✓ 確認ポイント**　不足分を補って再確認したら、ビルドに進めます。環境の合否は次の実ビルドで判定します。

<a id="s4"></a>

## 4 · 最初の APK を作る

まず設定を変えずに花火を作り、後で比較できるようにします。グラスは不要です。

**エージェントへの依頼**

```text
G2 First Run でソースから qualify fireworks を実行し、標準の花火の 7 項目を検証してください。
グラスには接続せず、各結果と今回の APK、environment.json、receipt.json、Editor.log のフルパスを示してください。
失敗時は最初の問題と次の操作を教えてください。
```

> **✓ 確認ポイント**　今回の出力先で `G2StarterFireworks.apk` を確認します。同じ回の `environment.json` をメモ帳で開き、最終状態が `environment_verified` か確認します。次に使う `receipt.json` も残します。

**7 項目の内訳は？**

今回のビルドの出所、ソースと依存関係、署名、パッケージと起動設定、シーンとタイトル、権限、ARM64 ライブラリです。合格はこの PC でこの版の花火を作れたことを示します。表示とセンサー性能は別途確認します。

**合格しなかったら？**

`needs_unity` ならエディターとライセンスを再確認します。`blocked` または `review_required` なら今回のログの場所をローカルのエージェントに伝え、修正後に再検証します。`reference_metadata_only` は Lite の参照情報、`apk_verified` は単体 APK の確認です。

<a id="s5"></a>

## 5 · 言葉で花火を変える

最初はタイトルだけ変えると比較が簡単です。冒頭のイメージに合わせる場合は次の依頼文を使います。

**エージェントへの依頼**

```text
先ほど合格した receipt.json を使い、標準 APK を残してください。
別に HELLO G2 と表示し、水色 #61DEFF と金色 #FFBA32 の花火をフェード込みで 8 秒流す版を作ってください。
ビルドと確認だけを行い、両方の APK のパスと custom.json の結果を示してください。
```

> **✓ 確認ポイント**　標準版に加えて `G2CustomFireworks.apk` があり、`custom.json` が `custom_apk_verified` なら完了です。グラスがない場合はここまでで十分です。

[花火の作例](Demo/Fireworks/README.ja.md) のタイトルは G2 TOKYO など印字可能な ASCII 文字 1～32 字です。再生時間は最後のフェード 1.6 秒を含む 5～300 秒。「ほかは変えずにタイトルを G2 LAB に」と続けてみましょう。

<a id="s6"></a>

## 6 · G2 で確かめる

グラスにアプリが入っていればここから始められます。装着し、ロックを解除してホーム画面を確認します。[接続ガイド](skills/g2-first-run-ja/references/device.md) を開き、接続先の PC でエージェントを使います。

**エージェントへの依頼**

```text
G2 のホーム画面が見えます。
ファームウェアに合わせて無線接続を一手順ずつ案内し、何が見えるか教えてください。
端末と既存アプリを確認し、変更版の導入前に署名、権限、データへの影響を説明して確認を待ってください。
自動でアンインストールしないでください。
```

ペアリングコード、パスワード、認証コードは端末か PC の入力画面だけで扱います。両 APK は同じパッケージ名で、上書きの可能性があります。確認後に変更版を起動し、タイトル、2 色、フェードを目で確認してホームに戻り、再度開きます。

> **✓ 確認ポイント**　観察結果を残します。例「HELLO G2 と水色・金色を確認。再起動できた。時間は未計測」。起動ログしかなければ表示は未確認と記録します。

<a id="s7"></a>

## 7 · 次に試すこと

[SDK Sample](SDK%20Sample/README.ja.md) は全 100 件で、そのうち 82 件がスキルに付属します。[モーションテスト](SDK%20Sample/ja/02-motion.md) から 1 件選び、目的と利用条件を伝えます。[公式紹介動画（英語）](https://www.youtube.com/watch?v=xsqhoHyesOI) も参考にできます。

**エージェントへの依頼**

```text
頭を動かすと G2 の IMU 値がどう変わるか知りたいです。
取得できるか確認し、準備後に 10 秒のテストを案内してください。
静止時と回転時の値、単位、欠測を記録してください。
端末がなければ準備だけ行い、未測定項目を示してください。
```

> **✓ 確認ポイント**　最後に版、出力先、確認結果、次の操作を作業先の g2-session.md に保存するよう依頼します。次回は同じ場所で記録を読み、現状を再確認します。[GitHub Issues](https://github.com/fangjiaji007-glitch/singray-g2-skill/issues) への投稿からシリアル番号、認証情報、ペアリングコード、顧客画像を除いてください。

---

[English](START-HERE.md) · [简体中文](START-HERE.zh-CN.md) · **日本語**　 | 　[トップに戻る](README.ja.md)
