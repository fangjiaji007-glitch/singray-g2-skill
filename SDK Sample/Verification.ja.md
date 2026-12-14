[English](Verification.md) · **日本語** · [简体中文](Verification.zh-CN.md)

[一覧へ](README.ja.md)

# G2 Native SDK · API の選び方と判定方法

**基準**　公開開発版 4.2.0.2、Unity 2022.3.62f3、Android ARM64 / IL2CPP。実際の導入版を先に確認してください。100 件は利用者のテスト項目です。複数項目が同じ API を使うことがあり、ネイティブ関数に顧客用の入口がない場合もあります。

## 呼び出しの順序

1. 既存の XR ホストを使い、Unity メインスレッドで `SingrayG2Manager.Instance` を取得します。`ActiveRuntimeMode` と `IsSdkReady` を記録します。Editor の Auto は模擬です。この版の `XvDeviceManager.init()` は Android でストリームを止めるため再初期化に使いません。
2. カメラ、点群、RGBD、IMU、機器イベント、表示輝度は製品 API を優先します。設定と購読後に開始し、準備完了と最初の有効データを別々に待ちます。新規時刻、重複、無効値、タイムアウトを分け、自分の購読とストリームだけ終了します。
3. 空間認識、タグ、ジェスチャー、メディアでは `Singray.Foundation` の対応サンプルとシーンの参照を維持します。物理キーには `Singray.InputSystem.SingrayKeyInput` を使います。自動開始済みの機能は二重起動しません。
4. 低水準の場合は `API.cs`、指定の ARM64 ライブラリ、バッファ、単位と所有権を確認します。仕様が不明なら停止します。矢印は実装の場所と処理の流れを表し、内部メソッドを直接呼べるとは限りません。

[Native SDK 11cbcce](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/tree/11cbcce4405872be2e48a6ee26ab88ba3765ba40) · [API Reference](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Docs/API-Reference.md) · [SingrayG2Manager](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L40) · [XvDeviceManager](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/XR/XvXRScripts/Engine/XvDeviceManager.cs#L223) · [API.cs](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L247) · [Delivery](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Docs/Delivery/README.md#L27)

**45** サンプル · **15** 上位 API · **21** 低水準 · **11** 条件付き · **4** 入口なし · **4** ツール

サンプルは参考実装で、計測の追加が必要な場合があります。条件付きには版、機器、権限、一部実装の制限があります。入口なしは要求した一連の操作が見つからない状態で、ハードウェアの非対応を断定しません。

## 公式 Hub から探す

既定は Viewer です。Hub には SDKSamples を明示的に選択します。シーンの 14 のモジュールに対応するテストを示します。一部の計測には独立コピーが必要です。

[EditorBuildSettings](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/ProjectSettings/EditorBuildSettings.asset#L8) · [SDKSamples](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SDKSampleHub/Scenes/SDKSamples.unity#L8242) · [LoadSample](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SDKSampleHub/Scripts/SdkSamplesHubController.cs#L80)

| Hub ID | 関連項目 |
|---|---|
| Viewer | [07.1](ja/03-camera.md#test-07-1) · [X18](ja/03-camera.md#test-x18) · [10.1](ja/03-camera.md#test-10-1) |
| Rgbd | [16.1](ja/04-depth.md#test-16-1) · [X08](ja/04-depth.md#test-x08) |
| TofPointCloud | [15.1](ja/04-depth.md#test-15-1) · [15.2](ja/04-depth.md#test-15-2) |
| MRVideoCapture | [41.1](ja/08-media.md#test-41-1) · [41.2](ja/08-media.md#test-41-2) |
| PlaneDetection | [X10](ja/05-space.md#test-x10) |
| SpatialMap | [25.1](ja/05-space.md#test-25-1) · [25.2](ja/05-space.md#test-25-2) · [25.3](ja/05-space.md#test-25-3) |
| SpatialMesh | [23.1](ja/05-space.md#test-23-1) · [23.2](ja/05-space.md#test-23-2) |
| TagRecognizer | [26.1](ja/06-tags.md#test-26-1) · [26.2](ja/06-tags.md#test-26-2) · [27.1](ja/06-tags.md#test-27-1) |
| Keyboard | [40.1](ja/07-interaction.md#test-40-1) |
| StaticGesture | [35.1](ja/07-interaction.md#test-35-1) |
| MRTK2 | [37.1](ja/07-interaction.md#test-37-1) · [37.2](ja/07-interaction.md#test-37-2) · [37.3](ja/07-interaction.md#test-37-3) |
| MediaRecorder | [42.1](ja/08-media.md#test-42-1) · [42.2](ja/08-media.md#test-42-2) · [42.3](ja/08-media.md#test-42-3) |
| RTSPStreamer | [43.1](ja/08-media.md#test-43-1) · [43.2](ja/08-media.md#test-43-2) |
| SystemSetting | [48.1](ja/09-system.md#test-48-1) · [48.2](ja/09-system.md#test-48-2) · [49.1](ja/09-system.md#test-49-1) |

**SystemSetting は索引のみです。** 読み取りのために起動しないでください。眼画像プレハブはコピーで自動撮影を無効にし、個別の同意後に有効にします。

## 注意点

- 20.1、20.2 の生データのペア出力と最近傍フレームのパネル、50.1、50.2 の調光用 C# API は見当たりません。ネイティブのシンボルから署名を推測したり、画面の明るさで代用したりしません。
- 30.1 には AprilTagPlacement の `SetTagCentimeters` と `ActualSize` を使います。X10 の正確な名前は `StartPlaneDetction` です。古い資料より対象版のソースを優先します。
- 設定デモは起動時に IPD を書き戻します。明るさと音量は別のコピーで読み取ります。地図の作成と読込は追跡に影響します。Wi-Fi と Bluetooth は提供範囲の確認に限定します。音声デモのメニューとビルドは無効です。眼球追跡は対応機器と許可、RTSP は受信側のデコード確認が必要です。
- 校正データ出力や録音でファイルを作る例があります。人物、眼、音声、室内地図や識別子は原則保存しません。対象、収集、保管範囲は事前に同意を確認します。

## 実施した確認

- 各言語 100 件を Codex で言語別に一括確認しました。スキル本文と 4 候補から選ぶテストでは最終的に各言語 100/100 が一致しました。別途、スキル、テスト資料、ソース抜粋を使った自由回答で入口、必要な根拠、未確認事項を確認しました。計算機側カメラと眼画像通知などの曖昧な点を修正して再確認しました。自由回答での状態の表現には差があります。
- 中国語 IMU、英語のタグ配置、日本語の机の平面検出は独立セッションでも確認しました。Windows で全言語の IMU、RGB、花火のビルド計画を作成しました。IMU と RGB の計測処理と主な API 呼び出しは Unity Android の参照を使った C# コンパイルに成功しました。この検証では APK を再ビルドしていません。
- Android アセンブリのグローバル `API` クラスには 162 件の相互運用宣言があり、ライブラリ名とシンボルの組は 160 種類です。157 件は指定の ARM64 ライブラリから直接エクスポートされています。以下の 3 件は未一致です。併記した既存の呼び出し先を同じ署名とみなさないでください。

| 直接一致なし | 既存の経路 |
|---|---|
| [xv_get_sony_tof_image](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L483) | `xv_get_tof_image_depth` |
| [xslam_stop_skeleton_with_cb](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L859) | `xslam_stop_slam_skeleton_with_cb` |
| [xv_rgb_device_get_rgba](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L1055) | `xslam_get_rgb_image_RGBA_Byte → xslam_get_rgb_image_RGBA` |

**実機未確認。** G2 は接続していません。起動、センサー出力、装着時の見え方、安定性、性能は別途確認します。SDK、ファームウェア、機器別名、実際のモード、対象物、観察値、終了処理と再現手順を記録し、経路の一致率と実機合格率を混同しないでください。
