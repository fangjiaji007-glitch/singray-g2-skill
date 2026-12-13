# PC の準備、実機デモ、ビルド

**初めてのビルド、環境確認、参照版との比較は「花火サンプルによる環境の検証」から始める。** グラスで実際に起動したい場合だけ、ビルド済み APK と接続の章を読む。作業は利用者から許可を得た PC で行い、技術的な知識がなくても操作できるよう、一つずつ案内する。

## 花火サンプルによる環境の検証

利用者は「グラスはまだ接続せずに、花火をソースからビルドして、付属のバージョンと比較して」と言うだけでよい。プログラムは Windows x64 で動作し、Git、Git LFS、Python 3.8 以上、公開 SDK、ライセンスが有効な Unity が必要。足りないツールがあれば「花火を一からビルドする」に進む。Full 版には参照用のテスト APK も含まれるが、初めて環境を構築する際にはインターネット接続が必要。ビルドの検証だけならグラスは接続しない。

<!-- kit-only -->
ZIP 版は先に展開する。Windows では `Install-Codex.cmd` または `Install-Claude-Code.cmd` をダブルクリックすると、使用するエージェントのユーザー別ディレクトリにスキルが入る。このインストーラーは SDK をインストールしない。リポジトリから 1 コマンドでインストールする場合は軽量版になる。

PowerShell で $kit に展開した g2-first-run-ja ディレクトリ、$work に独立した書き込み可能な短い作業パスを指定する。次の 1 行目は参照ファイルの確認のみ、2 行目は PC のビルド環境を検証する。環境検証の依頼だけなら直接 2 行目を実行する。変更版を作るときは、まず次節の customize を使う。手動で編集する場合は別途 build で作ったコピーを使う。

```powershell
py -3 -B "$kit/scripts/first_run.py" reference fireworks
py -3 -B "$kit/scripts/first_run.py" qualify fireworks --work "$work"
```

- Full 版のテスト用パッケージは assets/reference/G2StarterFireworks.apk にある。reference_hash_verified はサイズと SHA-256 がリリースの記録と一致したことを示す。この操作ではビルドは行われていない。Full 版でファイルが欠けていたりハッシュ値が異なったりする場合は、信頼できる経路から同じバージョンのキットを復元する。記録済みのハッシュ値を置き換えない。軽量版では reference_metadata_only が返る。同じ検証基準で再ビルドできるが、ファイルごとの比較は行わない。ZIP 自体のハッシュ値は配布者から信頼できる経路で別途提供してもらう。
- qualify は既存 APK を入力として受け付けない。独立したプロジェクト、Library、新しい出力先を自動作成し、キットの既定のソースを使用する。準備済みで変更のない SDK があれば --project で基準ディレクトリを指定する。指定バージョンの Editor がすでにある場合は --editor で Unity.exe を指定できる。スクリプトは Windows の標準インストール先と、インストール済みプログラムのバージョンが記録されたレジストリから Editor を探す。needs_unity または終了コード 3 が返った場合は、後述のインストールとライセンス有効化を完了させ、同じ作業ディレクトリでもう一度実行する。検証には新しいディレクトリを使うため、初回ビルドの前に十分な空き容量を確保する。
- PC 上で実際にビルドし、7 項目すべてに合格した場合にのみ environment_verified と表示される。今回の runs 配下にある environment.json、receipt.json、Editor.log と新しい APK を確認する。review_required または blocked の場合は、未合格の項目を特定する。ログ内の成功を示す 1 行や apk_verified だけで環境検証の完了を判断しない。verify で検証するのは単一の APK のみ。
- 利用者がビルド済みの花火だけを試したいときは、先に参照ファイルを検証する。パッケージは Android Debug のテスト署名付きで、承認を得た試験にのみ使用する。再ビルドした APK と同じパッケージ名なので、証明書が異なる場合は上書きインストールや自動アンインストールを行わない。デバイスの章に従い、対象を確認し、権限の範囲を説明して、許可を得てから配備する。

### 自然言語で花火の文字、色、再生時間を変更する

例えば「花火の文字を HELLO G2 にして、色はアイスブルーとゴールドの 2 色だけに。8 秒でフェードアウトして終了するようにして」と依頼されたら、既定の花火で環境検証に合格した後、同じ回の `receipt.json` のパスを `$receipt` に指定する。エージェントが次のコマンドを実行する。

```powershell
py -3 -B "$kit/scripts/customize.py" --work "$work" --receipt "$receipt" --title "HELLO G2" --seconds 8 --colors "#61DEFF,#FFBA32"
```

必要に応じて `--editor` で Editor の実行ファイルを指定できる。タイトルは印字可能な ASCII 文字 1～32 文字、再生時間は 5～300 秒で、最後の 1.6 秒間のフェードアウトを含む。ソースを一時的に変更して差分ビルドを行い、元の C# ファイルを復元する。元の APK、変更版の APK、変更後のシーンのコピーを保管する。`custom_apk_verified` と出力記録で、変更版が別の APK として作成されたこと、タイトルなどの指定項目が反映されたことを確認する。色の見え方や再生時間、終了動作の確認は実機で別途行う。両方ともパッケージ名は同じなので、利用者の承認なく上書きしない。補助スクリプトが使えない場合は「スクリプトを使わない方法と手動での変更」に進む。
<!-- end-kit -->

次の 7 項目を検証する。① Unity プロセスの結果、今回の BuildReport、Gradle の元の出力、今回の APK が対応し、ビルド GUID がプロジェクトの中間生成物と一致している。② 元のサンプルとバージョンを固定した依存関係が変わっていない。③ 新しい APK の署名が有効である。④ パッケージ名、バージョン、起動エントリ、API、アーキテクチャが一致する。⑤ 花火のシーン、既定のタイトル、クラスがすべて含まれる。⑥ 宣言された権限の集合が一致する。⑦ ARM64 ライブラリの一覧と、重要な XR および Unity ライブラリのフィンガープリントが一致する。参照 APK と新しい APK それぞれのファイル全体のハッシュ値、ビルド GUID、証明書を別に示す。ビルドごとにこれらの値が異なるだけでは不合格にしない。ファイル単位の比較には、展開後の内容の SHA-256 を使う。この結果だけでは、バイト単位でビルドが再現できることや、実行時にまったく同じ表示になることまでは証明できない。

ネイティブライブラリの検証ルールは、このバージョンで固定した ARM64 ツールチェーン専用。G2 XR プラグインをバイト単位で照合する。Unity と IL2CPP のランタイムライブラリは比較試験により、GNU Build ID とデバッグシンボルのチェックサムがビルドごとに変わる場合があると分かった。形式を検証したうえでこの 2 フィールドだけを比較から除き、コード、データ、その他の内容のハッシュ値は維持する。APK の書き換えや署名検証の緩和は行わない。Full 版のファイルごとの差分一覧は、常に展開後の元のデータを対象とするため、これらのライブラリも変更一覧に現れることがある。新しいバージョンや認識できない形式は要確認として残す。

単一ファイル版のガイドには、APK、インストールスクリプト、機械判読用の比較リストは含まれない。下記のスクリプトを使わない方法でビルドし、確認できた項目だけを記録する。自動比較が必要なら対応する ZIP を使う。

## グラスで最初の動作を確認する

device.md に従って案内する。すでに開けるデモがあればそのまま使う。既存のサンプルがない場合は現場で承認されたバージョンを優先する。HMS の開発者向けページから [Engine.apk サンプル](https://drive.google.com/file/d/1w5wDoP0_AUeo0vX2Ii2-E9j4SYL0rLEm/view) も入手できる。エージェントは[ファイルのダウンロード先](https://drive.usercontent.google.com/download?id=1w5wDoP0_AUeo0vX2Ii2-E9j4SYL0rLEm&export=download&confirm=t)から作業ディレクトリの新規ファイルに保存し、取得内容を確認する。ネットワークに制限がある場合は HMS がオフラインで提供する同じバージョンのパッケージを使える。ダウンロード確認用の Web ページを APK と取り違えない。

- 確認済みテスト版 Engine.apk は 296084082 バイト、SHA-256 は `6d9026dc5fae53ce8509101460592be055d7dd5a6965100bf3082eff9fd1f8f8`、パッケージ名は `com.singray.Engine`、バージョンは 4.2.0.2 (2)、起動エントリは `top.xv.xrlib.launcher.XvARLauncher`。API 30+、ARM64、Android Debug 署名を使用する。承認された試験に限って使用する。ハッシュ値が異なる場合は先に新しいバージョンの正式な記録を照合し、出所不明のファイルに合わせてロックを書き換えない。Engine デモ、付属の花火、公開 SDK の Samples Hub は別々のアプリ。最初の画面が見えることと少なくとも 1 回の操作への反応を確認し、実際に表示された内容に応じて観察する。
- フル機能のスキルに付属する任意の Python 3.8 以上のツールは標準ライブラリのみを使う。次の例では `$kit` に SKILL.md を含むディレクトリの絶対パス、`$adb` に実際の adb.exe、`$serial` に利用者と確認した完全な対象識別子、`$apk` にローカルファイルのパスを指定する。コマンドはエージェントが実行する。Python がなければ Configure または OS のコマンドを使い、単一ファイル版では末尾の代替手順を使う。

```powershell
py -3 -B "$kit/scripts/first_run.py" doctor
py -3 -B "$kit/scripts/first_run.py" doctor --devices --adb "$adb"
py -3 -B "$kit/scripts/device.py" --adb "$adb" register --serial "$serial" --confirm-g2
py -3 -B "$kit/scripts/device.py" --adb "$adb" check --serial "$serial"
py -3 -B "$kit/scripts/device.py" --adb "$adb" deploy --serial "$serial" --apk "$apk"
```

先に状態を確認し、必要な行だけを順に実行する。register は利用者が対象のグラスを確認した後にのみ実行する。PC 上のローカルデバイス登録情報は、既定ではローカルユーザーの G2Pilot ディレクトリに書き込まれる。識別情報はハッシュ値で保存し、接続先アドレスはその PC でデバイスを選ぶためだけに使用する。共有 PC ではグローバル引数 `--registry <ユーザー別の独立ディレクトリ>` を指定できる。deploy を使うのは Engine のみ。すでにインストール済みならホーム画面から直接起動する。その他のパッケージは device.md の対象を指定する手順に従う。承認済みの PC でも、複数の対象が表示されたら先頭行を対象と決めつけない。権限が拒否された場合、組織のポリシーでブロックされた場合、デバイスの識別情報が変わった場合は、まず正しい接続を復旧する。

## 花火を一からビルドする

Windows x64 を使う。新しい作業ディレクトリに書き込みできることを確認し、Editor、Android モジュール、SDK、Library、Gradle キャッシュ用の空き容量を確保する。`git --version` と `git lfs version` を確認する。不足している場合は [Git for Windows](https://gitforwindows.org/) と [Git LFS](https://git-lfs.com/) の公式配布版を使う。GitHub への登録は不要。[公開プロジェクト](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/tree/11cbcce4405872be2e48a6ee26ab88ba3765ba40) と対応する [Unity 2022.3.62f3](https://unity.com/releases/editor/whats-new/2022.3.62f3)（リビジョン 96770f904ca7）を使う。利用者の既存のライセンスを使用し、本人のターミナルまたは Unity Hub で本人がサインインして有効化する。代わりに規約に同意したり、ライセンスの種類を選んだりしない。

ビルドの基準構成は Android Build Support、OpenJDK 11.0.14.1、NDK r23b、Build Tools 34.0.0、SDK Platform 34 と 35。Platform Tools の基準バージョンは 32.0.0。Gradle テンプレートでは compileSdkVersion 34 を明示的に設定する。プロジェクトのターゲット API は 35、最小 API は 30。IL2CPP と ARM64 を有効にする。Editor 付属のツールを使用する。この Windows 版の Gradle の起動ファイルは AndroidPlayer/Tools/gradle/lib/gradle-launcher-7.5.1.jar であり、bin/gradle.bat がなくても正常な構成である。OS に別途 Gradle をインストールする必要はない。ソースの取得後も Unity の初回インポート、UPM、Gradle でインターネット接続が必要な場合がある。

インストーラーが Windows のシステムコンポーネントを使って .NET Framework 3.5（NetFx3）をインストールすることがある。Installing playback engines で進捗が止まったように見える場合は、対応するインストールプロセスと DISM がまだ動作しているかを調べ、システムドライブの空き容量と Windows Update の進捗を確認する。実行中のプロセスを維持し、別のインストーラーを同時に起動しない。初回ビルドでは今回の Editor.log でパッケージの解決、スクリプトのコンパイル、初回のアセットインポート、シーン生成、IL2CPP、Gradle、BuildReport の順に進捗を見る。途中のビルドグラフの再計算や単独の警告だけでは、ビルド全体が失敗したと判断できない。最終的な終了コード、該当する成果物、検証結果で判断する。

<!-- kit-only -->
フル機能のスキルは Python 3.8 以上の標準ライブラリを使う。まず `py -3 --version` を実際に実行する。例の `py -3` は、動作する `python.exe` に置き換えてもよい。Microsoft Store のエイリアスしかない場合は [Python 公式配布版](https://www.python.org/downloads/windows/) または後述の手動手順を利用する。PowerShell で $kit に SKILL.md が実際にあるディレクトリ、$work に今回の試験専用の短いパスを指定する。両者を入れ子にしない。すべてのコマンドはエージェントが状態に応じて選択する。

```powershell
$work = 'D:\G2\trial'
py -3 -B "$kit/scripts/first_run.py" doctor
py -3 -B "$kit/scripts/first_run.py" plan fireworks
py -3 -B "$kit/scripts/first_run.py" build fireworks --work "$work"
```

build は中断後も再開できる基本のコマンド。初回に公開 SDK を取得し、$work の下に変更のない基準となる sdk とアプリ用のコピー fireworks を生成する。コピーには花火のソースとシーン生成用のスクリプトが組み込まれる。.unity シーンは Editor を実際に呼び出したときに生成される。別途 unitypackage を探す必要はない。プログラムは LFS ファイル 17 個とロックファイルのパッケージ 46 件を確認し、Git の依存関係を固定する。既定のディレクトリ以外に Editor がある場合は `--editor "Editor\Unity.exe のフルパス"` を付ける。プロジェクトの準備だけなら build の代わりに stage を使う。imu、rgb に切り替える場合は対象名を置き換える。基準となるプロジェクトのコードは変更しない。

終了コードが 3 で状態が needs_unity ならプロジェクトの準備は完了している。setup の planExit、license、editor を確認する。Editor がなければ、ハッシュ値を固定した公式 Unity CLI が自動で取得され、約 5.62 GB のインストール計画を取得する。キットのコマンドを優先し、独自にダウンロード引数を組み合わせない。CLI 1.1.0 の --download-directory は独立したインストール先を指定する引数で、--download-only とは併用できない。INVALID_COMMAND_ARGS が出たら下記の手順に戻る。インストーラーを個別に先にダウンロードする必要はない。1 行目は無人実行での障害要因の確認。残る 2 行は本人の PC に操作用のウィンドウを開いて本人に引き継ぐ。現在の障害を一つずつ解消し、複数のインストーラーを並列実行しない。Google SDK/NDK の規約への同意と UAC の承認は本人のみが行う。

```powershell
py -3 -B "$kit/scripts/unity_setup.py" --work "$work" --install
py -3 -B "$kit/scripts/unity_setup.py" --work "$work" --install --open-window
py -3 -B "$kit/scripts/unity_setup.py" --work "$work" --login --open-window
```

ローカルエージェントのターミナルが対話操作をサポートしない場合がある。インストールの依頼を受け、利用者が自分で承認を行う場合は、--open-window で Windows デスクトップに別ウィンドウを開く。window_started と終了コード 3 はウィンドウの起動を要求した段階を示す。pid のプロセスが動作中かを確認し、receipt のパスに結果が出るのを待つ。サインインとインストールは別々に行い、一度に一つのウィンドウだけを案内する。本人の対話ターミナルで直接実行する場合は、インストールに --install --interactive、サインインに --login のみを使用できる。サインイン用リンク、ユーザー名、認証コード、認証情報は試験記録に書き込まない。

Editor のインストール先が別のドライブでも、ダウンロードキャッシュにシステムドライブが使われる場合があるため、空き容量を確保する。ダウンロードが終了したら Windows の権限確認が出ていないか確認し、表示された場合は本人に署名を確認して判断してもらう。UAC の確認中は Editor ファイルの書き込みが一時停止することがあり、ダウンロードが停止したとは限らない。確認画面が閉じられた場合やタイムアウトした場合は、キャッシュを保持し、インストールプロセス、終了コード、インストール先を調べる。利用者が続行を希望した場合にだけ再度開く。規約への自動同意、OS の権限確認の回避、不完全なインストールへの強制上書き、複数インストーラーの同時実行は行わない。

実際の試験で WINDOWS_ELEVATION_CANCELLED_OR_TIMEOUT が発生した際、子モジュールに出た「親 Editor のインストールに失敗」というメッセージも同じ原因によるものだった。CLI 1.1.0 では --resume と --download-directory も併用できない。同じコマンドをそのまま再実行すると約 5.62 GB が再ダウンロードされ、末尾に (1) が付いたコピーができる場合がある。まず既存のキャッシュを調べる。再ダウンロードが必要な場合は既存のファイルを保持し、システムドライブの空き容量を確保する。2 つのウィンドウが同時に入力待ちにならないよう、先にインストールを済ませてからサインインする。SIGN_IN_INCOMPLETE の場合は古いリンクを再利用せず、本人が PC の前にいることを確認して --login でブラウザーを開き直す。ウィンドウを手動で閉じたため結果が残っていない場合は、プロセスと実際のインストール状態を再確認する。結果が空でも成功とは見なさない。

### 規約に同意した後にインストールが中断された場合のキャッシュ再利用

今回の SDK/NDK などに適用される規約を本人が確認して同意し、続行を希望した場合に限り、同じバージョンのキャッシュを使う。同意を確認できない場合は公式の対話型インストール手順に従う。Windows では今回のインストールに使用した `$env:APPDATA\UnityHub\downloads\portable-*` を調べる。$cache にこのバージョンのファイルを含む実際のフォルダーを指定する。信頼できるダウンロード先のフォルダーも使用できる。既存プロセスの終了を確認してから実行する。一つずつ確認し、すでに正常に入っているコンポーネントはインストールを省略する。2 つのインストーラーを同時に実行しない。

```powershell
$root = Join-Path $work 'editors\2022.3.62f3'
$android = Join-Path $root 'Editor\Data\PlaybackEngines\AndroidPlayer'
& "$kit/scripts/cached_installer.ps1" -Work $work -Cache $cache -Component Editor -Install
& "$kit/scripts/cached_installer.ps1" -Work $work -Cache $cache -Component Android -Install
py -3 -B "$kit/scripts/android_archives.py" --cache "$cache" --android "$android" --install
py -3 -B "$kit/scripts/unity_env.py" check --project "$work/sdk" --editor "$root/Editor/Unity.exe"
```

-Install または --install を外すと、インストールせずに検証だけを先に実行できる。2 つの EXE はいずれも SHA-256 と発行元の署名を検証する。Windows の権限確認は本人に任せる。Unity.exe は Editor のインストール初期に作成されるため、処理の終了を待ち、終了コードとバージョンを確認してから Android モジュールのインストールに進む。モジュールのインストールに成功してから 9 個の ZIP で JDK、NDK、SDK をそろえる。検証で不一致が見つかった場合は既存のファイルを保持し、同一バージョンの公式インストーラーまたは新しい作業環境に切り替える。

### サインイン後もライセンスが使えない場合

CLI の signedIn=true はサインイン済みであることだけを示す。license activate が成功しても、有効化された製品が一つもない場合がある。license status の active、Hub のライセンス状態、実際の Editor の動作をそれぞれ確認する。サインイン済みで active=false なら Unity Hub の「ライセンスの管理 → ライセンスを追加」を開き、本人に適用プランを選んで確認してもらう。本人に代わってプランを選んだり規約に同意したりしない。シリアル番号を尋ねたり、サインインを繰り返したりしない。Hub の初期設定で案内される最新の Editor はスキップできる。Windows 版では [Unity 公式ダウンロード](https://unity.com/download) から署名付き Hub をインストールできる。旧版の固定 EXE ダウンロード URL は 404 を返すことがある。

$work 配下の editors/2022.3.62f3 にインストールした後、利用者の既存ライセンスを PC 上で有効化する。サインイン画面を開くのは未サインインで認証が必要な場合だけ。ブラウザーでのサインイン後、active と signedIn を再確認する。サインイン済みでもライセンスが有効でない場合は、組織で割り当てられたシートに従って [Unity Hub のライセンス管理](https://docs.unity.com/en-us/hub/manage-license) を利用するか、チームのライセンス管理者に依頼する。承認済みの Hub 環境があれば、Hub から指定バージョンと Android の子モジュールをインストールできる。今回と同じ $work に戻って build を再実行する。既存のプロジェクトはキットの出所とスクリプトを先に確認し、変更を保持して古いパッケージを上書きしない。実際の出力ディレクトリの runs 配下から今回の Editor.log、APK、receipt.json を使用する。事後のパッケージ検証に合格したことを示すのは apk_verified のみ。終了コードが 2 なら実際のエラーを調べる。Editor の模擬実行、空の ZIP、既存の APK でビルドを代用しない。

利用者が指定した公開 SDK のカテゴリ選択画面をビルドする場合は、花火の試験や他のプロジェクトと混ざらないよう、新しい独立したパスを使用する。

```powershell
py -3 -B "$kit/scripts/unity_env.py" prepare --project "$work\hub-sdk"
py -3 -B "$kit/scripts/unity_env.py" build --project "$work\hub-sdk" --editor "$editor" --scene hub --out "$work\Hub-01.apk"
```

2 行目では実際の Editor のパスを使う。viewer と hub は既定の Android ID が同じなので、更新するのか共存させるのかを先に確認する。公式サンプルのビルド結果についても、後述の署名とパッケージ名の検証を行う。
<!-- end-kit -->

## スクリプトを使わない方法と手動での変更

単一ファイル版ではこの節をそのまま使う。$sdk には新規の基準ディレクトリ、$project にはそれとは別の独立したアプリ用プロジェクトディレクトリを指定する。必要なツールと、ライセンスが有効な指定バージョンの Editor を準備してから、$editor に実際の Unity.exe のパスを指定する。Editor がない場合でも、以下の Git とファイルの準備は先に進められる。各行の終了コードを確認する。

```powershell
git clone --no-checkout --depth 1 --branch dev/4.2 https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK.git "$sdk"
git -C "$sdk" lfs install --local
git -C "$sdk" fetch --depth 1 origin 11cbcce4405872be2e48a6ee26ab88ba3765ba40
git -C "$sdk" checkout --detach 11cbcce4405872be2e48a6ee26ab88ba3765ba40
git -C "$sdk" lfs pull
git -C "$sdk" lfs fsck
git -C "$sdk" rev-parse HEAD
```

.aar と MRTK 2.8.3 の .tgz 4 個がいずれも実体のあるファイルであることと、ProjectVersion を確認する。新規の $project に Assets、Packages、ProjectSettings をコピーする。Packages/manifest.json と Packages/packages-lock.json にある com.coplaydev.unity-mcp の Git 参照の #main を、ロックファイルの hash に対応する #30d22075093d1d35dfb0091c1c7550e9ad948577 にそれぞれ固定する。他の依存関係とパスは維持する。利用者が MCP サービスを別途起動する必要はない。

このファイルの末尾またはスキルのソースコードをそのまま次の場所に書き込み、UTF-8 で保存する。試験ごとに独立したコピーを使う。共通ビルドスクリプトは `scripts/unity/Editor/PilotBuild.cs` の内容を `Assets/Editor/G2PilotBuild.cs` に書き込む。

- 花火には同名のソースから `Assets/G2Starter/G2Fireworks.cs` と `Assets/G2Starter/Editor/G2FireworksBuilder.cs` も作成する。下記の花火用メソッドを使う。このエントリポイントでシーンを生成する。
- IMU または RGB の試験には、`Assets/G2ImuProbe.cs` と `Assets/G2RgbProbe.cs` のいずれか一つだけを追加する。メソッドを `G2PilotBuild.Perform` に変更し、環境変数 G2_BUILD_SCENE に `Assets/XRFoundation/SampleScenes/MRTK2/Scenes/MRTK2.unity` を設定する。新しい出力パスを使う。
- カテゴリ選択画面には共通ビルドスクリプトだけを追加し、`G2PilotBuild.Perform` を呼び出す。G2_BUILD_SCENE には `Assets/XRFoundation/SampleScenes/SDKSampleHub/Scenes/SDKSamples.unity` を設定する。カメラパネルの場合は `Assets/XRFoundation/SampleScenes/Viewer/Scenes/Viewer.unity` に変更できる。

```powershell
$env:G2_BUILD_APK = 'D:\G2\output\G2StarterFireworks-01.apk'
$log = Join-Path $project 'fireworks-01.log'
$argsUnity = '-batchmode -quit -buildTarget Android -projectPath "' + $project + '" -executeMethod G2FireworksBuilder.BuildApk -logFile "' + $log + '"'
$job = Start-Process -FilePath $editor -ArgumentList $argsUnity -WindowStyle Hidden -PassThru -Wait
if ($job.ExitCode -ne 0 -or !(Test-Path -LiteralPath $env:G2_BUILD_APK)) { throw "$log を確認してください" }
Get-FileHash -LiteralPath $env:G2_BUILD_APK -Algorithm SHA256
```

APK とログは今回まだ使っていない新しいパスに出力する。Editor.log で今回の BuildReport が成功し、エラーがないことを確認する。Android Build Tools の aapt dump badging でパッケージ名、起動 Activity の top.xv.xrlib.launcher.XvARLauncher、最小 API 30、ターゲット API 35、ABI が arm64-v8a のみであることを確認する。apksigner verify --print-certs で署名と証明書のフィンガープリントを照合する。ZIP の整合性と ARM64 の libil2cpp.so、libunity.so、libXvXRRenderPlugin.so を確認する。署名の検証で分かるのは、そのパッケージの署名が有効であることまで。外部配布には HMS による配布元の確認が必要。グラスで実行していなければ、花火が見えたと報告しない。

学習用の花火では APK の assets/bin/Data/globalgamemanagers に Assets/G2Starter/G2Fireworks.unity、level0 に G2 Fireworks、IL2CPP のメタデータに G2Fireworks が含まれることを確認する。既定のタイトルは Hello! World。利用者がタイトルを変更した場合は実際の依頼内容に合わせて検証する。署名の種類、実際のファイルサイズ、APK 内で宣言された権限名を検証記録に残す。デバッグ証明書を使ったパッケージはテスト専用。Illegal byte sequence や no AndroidManifest.xml が出たら、まず ZIP を確認する。Windows 版の aapt 34 は漢字を含む絶対パスを開けない場合がある。独立した一時ディレクトリと英字だけのファイル名を使い、コピーのハッシュ値が一致したことを確認してから再試行する。

このバージョンの公開 SDK プロジェクトでは、花火だけをビルドしても結合後のマニフェストにカメラ、録音、位置情報、ストレージ、デバイス管理などの権限が含まれる場合がある。権限の宣言だけでは、OS が実際に許可を付与したか、花火でその機能を使ったかは判断できない。初回の実ビルドでは HandMenu_Small、rgbrecord にアタッチされたスクリプトの欠落を知らせるメッセージも記録された。これらの警告、現在のシーン、グラス実機での検証状況を報告する。警告を消すために SDK の基準プロジェクトを直接書き換えない。

<!-- kit-only -->
生成済みの花火 APK を再確認する場合は、次のコマンドを使う。$editor は実際の Unity.exe のパス、$apk は検証対象のファイル。結果が apk_verified と表示されても、第三者による既存のパッケージを今回のビルド成功として記録しない。同じ回で成功した Editor.log、元の receipt.json、一致する SHA-256 を照合してからビルドの出所を確定する。

```powershell
py -3 -B "$kit/scripts/first_run.py" verify fireworks --editor "$editor" --apk "$apk"
```
<!-- end-kit -->

「タイトルを Welcome G2 に変更し、8 秒後に終了して」と依頼された場合、スクリプトが使えないときは花火プロジェクトのコピーで G2Fireworks.cs の Title と DurationSeconds を変更する。この節で示した Editor の明示的なコマンドを使って再ビルドし、元のファイルを残す。フェードアウトの長さがコードで別途設定されていないかを確認する。表示に必要な字形がプログラム付属の文字セットにない場合は、使用許諾のある新しい字形を先に用意する。最初の試験条件に戻る場合は build に新しい作業ディレクトリを指定する。
