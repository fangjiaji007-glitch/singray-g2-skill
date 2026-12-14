[全項目](../README.ja.md)　·　[English](../en/08-media.md) · **日本語** · [简体中文](../zh/08-media.md)

# 合成・録画・配信・音声

日本語版スキルを導入したローカルセッションで、枠内を一件ずつコピーしてください。ソースリンクは確認用です。X 番号はこの一覧の追加項目です。

SDK 版と権限を確認して作業用コピーを使用します。インストール、収録、書き込み、通信、設定変更の前に同意を確認します。終了時は自分の購読と処理を停止し、設定を戻します。実機がなければ呼び出し経路と未確認事項を示します。

[41.1](#test-41-1) · [41.2](#test-41-2) · [42.1](#test-42-1) · [42.2](#test-42-2) · [42.3](#test-42-3) · [43.1](#test-43-1) · [43.2](#test-43-2) · [44.1](#test-44-1) · [44.2](#test-44-2) · [44.3](#test-44-3) · [X14](#test-x14)

<a name="test-41-1"></a>

### 41.1　カメラだけ、仮想映像だけ、両方の合成を比較して

```text
G2 First Run で 41.1「カメラだけ、仮想映像だけ、両方の合成を比較して」だけを確認。
OnlyUnityScene でも RGB を要求するため事前に許可を得る。
専用コピーで OnlyCamera、OnlyUnityScene、MR の実物と仮想マーカーを個別に比較する。
HasFrame だけで判定せず、StopCapture(true) で終了し解放を確認する。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**上位 API**　呼び出し経路　`CaptureType → XvMRVideoCaptureManager.StartCapture → CameraRenderTexture → StopCapture(true)`　[XvMRVideoCaptureManager.cs L54](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/MRVideoCapture/Scripts/XvMRVideoCaptureManager.cs#L54)

<a name="test-41-2"></a>

### 41.2　最初に使える合成フレームまでの時間を測って

```text
G2 First Run で 41.2「最初に使える合成フレームまでの時間を測って」だけを確認。
MR モードで撮影が停止していることを確認し、プレビュー開始から最初の有効な新規フレームが見えるまでを測り、今回のプレビューを停止してください。
共有セッションに残っていたフレームは除いてください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`MRVideoCaptureDemo.StartMRCaptureCamera → XvMRVideoCaptureManager.IsOn + HasFrame → MRVideoCaptureDemo.StopMRCaptureCamera`　[MRVideoCaptureDemo.cs L58](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/MRVideoCapture/Scripts/MRVideoCaptureDemo.cs#L58)

<a name="test-42-1"></a>

### 42.1　カウントダウンしてテスト写真を 1 枚撮って

```text
G2 First Run で 42.1「カウントダウンしてテスト写真を 1 枚撮って」だけを確認。
許可を得てからサンプルのカウントダウンで撮影し、コールバックが返した保存先の JPG を開いてください。
管理クラス単体にはカウントダウンがなく、パスが空の場合やタイムアウトは失敗として記録してください。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**サンプル**　呼び出し経路　`XvMediaRecorder.SaveScreenshot → XvMediaRecorderManager.SaveScreenshot`　[XvMediaRecorder.cs L108](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/MediaRecorder/XvMediaRecorder.cs#L108)

<a name="test-42-2"></a>

### 42.2　10 秒間録画して書き込みが終わるまで待って

```text
G2 First Run で 42.2「10 秒間録画して書き込みが終わるまで待って」だけを確認。
撮影と保存の同意後、専用コピーで StartCapture を実行し、制限時間内に IsCameraFrameReady を確認する。
有効なら StartRecording を開始し実録画 10 秒後に StopRecording の通知と再生を確認する。
タイムアウト時も StopCapture(true) で終了する。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**サンプル**　呼び出し経路　`StartCapture → IsCameraFrameReady → StartRecording → StopRecording(callback) → StopCapture(true)`　[XvMediaRecorderManager.cs L120](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/MediaRecorder/XvMediaRecorderManager.cs#L120)

<a name="test-42-3"></a>

### 42.3　録画した映像の音声と保存先を確認して

```text
G2 First Run で 42.3「録画した映像の音声と保存先を確認して」だけを確認。
マイクの使用許可を先に確認し、音声トラックには recordAudio と有効な AudioListener を使い、マイク入力は recordMicrophone で別に設定してください。
保存先、MP4 の長さ、音声、映像をそれぞれ確認してください。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**サンプル**　呼び出し経路　`ReplayCam.recordAudio + recordMicrophone → StartRecording → StopRecording(callback)`　[ReplayCam.cs L237](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/MediaRecorder/NatCorder/Examples/ReplayCam/ReplayCam.cs#L237)

<a name="test-43-1"></a>

### 43.1　LAN 経由で最初のフレームを受信するまでを測って

```text
G2 First Run で 43.1「LAN 経由で最初のフレームを受信するまでを測って」だけを確認。
許可された LAN 内で Android 側の初期化後に RTSP 配信を開始し、受信側が最初のフレームを復号するまでの時間を測ってください。
過去に再生失敗の記録があるため、配信開始だけで合格としないでください。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**サンプル**　呼び出し経路　`XvRTSPStreamerManager.StartRtspStreaming → StopRtspStreaming`　[XvRTSPStreamerManager.cs L177](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/RTSPStreamer/Scripts/XvRTSPStreamerManager.cs#L177)

<a name="test-43-2"></a>

### 43.2　配信を止めて再開したら見られるか試して

```text
G2 First Run で 43.2「配信を止めて再開したら見られるか試して」だけを確認。
RTSP 配信を停止し、実際に受信が止まったことを確認してから再開し、受信側が新規フレームを再び復号できるか確認してください。
IsStreeaming はソース上の表記で、アプリ側の状態だけを示します。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**サンプル**　呼び出し経路　`SdkSamplesHubController.ToggleRtspStreaming → XvRTSPStreamerManager.IsStreeaming → StopRtspStreaming / StartRtspStreaming`　[SdkSamplesHubController.cs L166](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SDKSampleHub/Scripts/SdkSamplesHubController.cs#L166)

<a name="test-44-1"></a>

### 44.1　マイク通知の集計のみ

```text
G2 First Run で 44.1「マイク通知の集計のみ」だけを確認。
マイクの使用許可を得てから専用コールバックを登録し、参照を保持して呼び出し回数と総バイト数だけを集計してください。
終了時は登録を解除し、録音ファイルを作成する Sound.Record は使わないでください。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**低水準**　低水準の参照先。仕様を先に確認　`API.xslam_set_mic_callback → API.xslam_unset_mic_callback`　[API.cs L715](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L715)

<a name="test-44-2"></a>

### 44.2　短いテスト音を再生して

```text
G2 First Run で 44.2「短いテスト音を再生して」だけを確認。
対応形式を確認した短いローカルテスト音を低音量で 1 回だけ再生し、実際に音が聞こえたか、停止したかを確認してください。
Sound サンプルの繰り返し再生は避けてください。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**低水準**　低水準の参照先。仕様を先に確認　`API.xslam_play_sound_file → API.xslam_is_playing → API.xslam_stop_play`　[API.cs L704](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L704)

<a name="test-44-3"></a>

### 44.3　スピーカーへのストリーミングを試して

```text
G2 First Run で 44.3「スピーカーへのストリーミングを試して」だけを確認。
スピーカーへの音声配信は入力形式、戻り値の意味、出力経路を確認してから行い、1 回の転送量はソースの注記に従い 7680 バイト以内にしてください。
元の出力経路が不明な場合は切り替えないでください。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**低水準**　低水準の参照先。仕様を先に確認　`API.xslam_start_speaker_stream → API.xslam_transfer_speaker_buffer → API.xslam_stop_speaker_stream`　[API.cs L730](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L730)

<a name="test-x14"></a>

### X14　音声の入口

```text
G2 First Run で X14「音声の入口」だけを確認。
起動語と音声認識のメニュー、ビルド、サービス要件を個別に確認。
無効な入口で止め、マイクは開かない。
対応範囲だけ確認し、機器には書き込まない。
```

**条件付き**　先に対応条件を確認　`StartAVW / StartASR → StopAVW / StopASR`　[XvSpeechVoiceDemo.cs L83](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SpeechVoice/Scripts/XvSpeechVoiceDemo.cs#L83)

[全項目](../README.ja.md)　·　[English](../en/08-media.md) · **日本語** · [简体中文](../zh/08-media.md)
