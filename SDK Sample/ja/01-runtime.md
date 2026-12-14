[全項目](../README.ja.md)　·　[English](../en/01-runtime.md) · **日本語** · [简体中文](../zh/01-runtime.md)

# 起動・モード・両眼追跡

日本語版スキルを導入したローカルセッションで、枠内を一件ずつコピーしてください。ソースリンクは確認用です。X 番号はこの一覧の追加項目です。

SDK 版と権限を確認して作業用コピーを使用します。インストール、収録、書き込み、通信、設定変更の前に同意を確認します。終了時は自分の購読と処理を停止し、設定を戻します。実機がなければ呼び出し経路と未確認事項を示します。

[X01](#test-x01) · [01.1](#test-01-1) · [X02](#test-x02) · [01.2](#test-01-2) · [02.1](#test-02-1) · [02.2](#test-02-2) · [03.1](#test-03-1) · [03.2](#test-03-2) · [03.3](#test-03-3) · [04.1](#test-04-1) · [05.1](#test-05-1) · [05.2](#test-05-2) · [05.3](#test-05-3)

<a name="test-x01"></a>

### X01　実機かシミュレーションか

```text
G2 First Run で X01「実機かシミュレーションか」だけを確認。
動作中のグラスで設定と有効なモードを読み取る。
切り替えずに Auto の選択結果を説明する。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**上位 API**　呼び出し経路　`ConfiguredRuntimeMode → ActiveRuntimeMode / IsSimulation`　[SingrayG2Manager.cs L58](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L58)

<a name="test-01-1"></a>

### 01.1　グラスが使えるようになるまで何秒かかるか教えて

```text
G2 First Run で 01.1「グラスが使えるようになるまで何秒かかるか教えて」だけを確認。
既存の XR ホストで起動から準備完了と最初の有効データまでを別々に測る。
XvDeviceManager.init はストリームを停止するため初期化には使わない。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**上位 API**　呼び出し経路　`SingrayG2Manager.Instance → ActiveRuntimeMode → IsSdkReady`　[SingrayG2Manager.cs L63](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L63)

<a name="test-x02"></a>

### X02　診断ログ

```text
G2 First Run で X02「診断ログ」だけを確認。
テスト用グラスの診断設定を記録し、同意のもとで切り替える。
匿名化したログを一件確認後、設定を戻す。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**上位 API**　呼び出し経路　`DiagnosticsEnabled → SetDiagnosticsEnabled`　[SingrayG2Manager.cs L139](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L139)

<a name="test-01-2"></a>

### 01.2　初期化経路を確認

```text
G2 First Run で 01.2「初期化経路を確認」だけを確認。
初期化経路とマスクを読み取り専用で追う。
宣言しかなければ呼び出し元未確認とし、再オープンや再初期化はしない。
対応範囲だけ確認し、機器には書き込まない。
```

**低水準**　低水準の参照先。仕様を先に確認　`API.xslam_init_with_fd / xslam_init_components_with_fd`　[API.cs L247](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L247)

<a name="test-02-1"></a>

### 02.1　左右の目から見える画角を確認して

```text
G2 First Run で 02.1「左右の目から見える画角を確認して」だけを確認。
左右の位置と投影行列を確認し、目標が二重に見えるかは装着者に確かめる。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**上位 API**　呼び出し経路　`XvXRManager.SDK.EyePose / Projection`　[XvXRManager.cs L301](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/XR/XvXRScripts/Engine/XvXRManager.cs#L301)

<a name="test-02-2"></a>

### 02.2　向きを戻した時のずれ

```text
G2 First Run で 02.2「向きを戻した時のずれ」だけを確認。
固定物を基準に、その場で向きを変えて戻り、仮想立方体のずれを記録する。
絶対精度としない。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`XvXRHeadTracking → XvXRManager.SDK.HeadPose`　[XvXRHeadTracking.cs L53](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/XR/XvXRScripts/Engine/XvXRHeadTracking.cs#L53)

<a name="test-03-1"></a>

### 03.1　左右の画像をペアで送れた回数を数えて

```text
G2 First Run で 03.1「左右の画像をペアで送れた回数を数えて」だけを確認。
既存の XR 提出経路だけで左右の対と欠落を数える。
表示リフレッシュレートとは区別する。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**低水準**　低水準の参照先。仕様を先に確認　`SetCopyTextureIds → SubmitFrame`　[XvXRAndroidDevice.cs L484](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/XR/XvXRScripts/Engine/Devices/XvXRAndroidDevice.cs#L484)

<a name="test-03-2"></a>

### 03.2　深度の送信が有効か調べて

```text
G2 First Run で 03.2「深度の送信が有効か調べて」だけを確認。
深度設定と両眼の有効な深度テクスチャを分けて記録し、描画経路は変更しない。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**低水準**　低水準の参照先。仕様を先に確認　`XvXRSdkConfig.UseDepth → SubmitFrame`　[XvXRAndroidDevice.cs L480](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/XR/XvXRScripts/Engine/Devices/XvXRAndroidDevice.cs#L480)

<a name="test-03-3"></a>

### 03.3　予測姿勢と現在の姿勢を比較して

```text
G2 First Run で 03.3「予測姿勢と現在の姿勢を比較して」だけを確認。
同一フレームで有効性と両タイムスタンプを照合する。
予測量で表示遅延を評価しない。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**低水準**　低水準の参照先。仕様を先に確認　`getCurrentTwoPoseWithTimesResult`　[XvXRAndroidDevice.cs L143](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/XR/XvXRScripts/Engine/Devices/XvXRAndroidDevice.cs#L143)

<a name="test-04-1"></a>

### 04.1　新しいセッションで位置推定のリセットを試して

```text
G2 First Run で 04.1「新しいセッションで位置推定のリセットを試して」だけを確認。
影響を説明し、許可された専用セッションでのみ一度リセットする。
既存地図を残し、有効な姿勢が戻るまでを測る。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**低水準**　低水準の参照先。仕様を先に確認　`API.xslam_slam_type / xslam_reset_slam`　[API.cs L292](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L292)

<a name="test-05-1"></a>

### 05.1　RGB の撮影時刻の頭の姿勢を調べて

```text
G2 First Run で 05.1「RGB の撮影時刻の頭の姿勢を調べて」だけを確認。
時刻系と単位を確認し、撮影時刻で姿勢を検索する。
成功率を記録し、前回値を流用しない。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**低水準**　低水準の参照先。仕様を先に確認　`API.xslam_get_pose_at`　[API.cs L355](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L355)

<a name="test-05-2"></a>

### 05.2　既知の 2 通りの予測時間を試して

```text
G2 First Run で 05.2「既知の 2 通りの予測時間を試して」だけを確認。
単位とバッファ仕様の確認後、2 種類の予測と対象時刻の姿勢を比較し、成否を記録する。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**低水準**　低水準の参照先。仕様を先に確認　`API.xslam_get_pose_prediction`　[API.cs L352](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L352)

<a name="test-05-3"></a>

### 05.3　トラッキングが途切れて復帰する様子を記録して

```text
G2 First Run で 05.3「トラッキングが途切れて復帰する様子を記録して」だけを確認。
その場で模様の多い面と少ない面を比べ、状態、信頼度と姿勢の更新を記録する。
閾値は推測しない。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**低水準**　低水準の参照先。仕様を先に確認　`API.xslam_get_pose_confidence`　[API.cs L358](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L358)

[全項目](../README.ja.md)　·　[English](../en/01-runtime.md) · **日本語** · [简体中文](../zh/01-runtime.md)
