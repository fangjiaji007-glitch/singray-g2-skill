[全項目](../README.ja.md)　·　[English](../en/07-interaction.md) · **日本語** · [简体中文](../zh/07-interaction.md)

# 手・視線・キーボード・眼球追跡

日本語版スキルを導入したローカルセッションで、枠内を一件ずつコピーしてください。ソースリンクは確認用です。X 番号はこの一覧の追加項目です。

SDK 版と権限を確認して作業用コピーを使用します。インストール、収録、書き込み、通信、設定変更の前に同意を確認します。終了時は自分の購読と処理を停止し、設定を戻します。実機がなければ呼び出し経路と未確認事項を示します。

[34.1](#test-34-1) · [34.2](#test-34-2) · [35.1](#test-35-1) · [36.1](#test-36-1) · [36.2](#test-36-2) · [37.1](#test-37-1) · [37.2](#test-37-2) · [37.3](#test-37-3) · [39.1](#test-39-1) · [40.1](#test-40-1) · [40.2](#test-40-2) · [X11](#test-x11) · [X12](#test-x12) · [X13](#test-x13)

<a name="test-34-1"></a>

### 34.1　左右の手の骨格を描いて

```text
G2 First Run で 34.1「左右の手の骨格を描いて」だけを確認。
XR ホストが開始した骨格コールバックを使い、左右の手の追跡状態を別々に確認してください。
メインスレッドで有効な関節だけを描画し、見失った手は非表示にしてください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**上位 API**　呼び出し経路　`XvXRInput.Hands.GetHandState → HandState.isTracked / HandState.jointsPoseDict`　[XvXRInputDeviceManager.cs L148](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/MRTK/Scripts/XvXRInputDeviceManager.cs#L148)

<a name="test-34-2"></a>

### 34.2　人さし指の先だけに印を付けて

```text
G2 First Run で 34.2「人さし指の先だけに印を付けて」だけを確認。
MRTK の既存の関節対応を使い、左右別に人差し指の先端を取得して、成否と座標の有効性を確認してください。
視野から外れたら目印を隠し、ネイティブ側の配列番号は推測しないでください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**上位 API**　呼び出し経路　`HandJointUtils.TryGetJointPose(TrackedHandJoint.IndexTip, handedness, out pose)`　[HandInputManager.cs L36](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Common/Scripts/HandInputManager.cs#L36)

<a name="test-35-1"></a>

### 35.1　握りこぶしとピンチを見分けて

```text
G2 First Run で 35.1「握りこぶしとピンチを見分けて」だけを確認。
StaticGesture で左右の手を別々に測り、握り拳、つまむ動作、視野から外した状態で GRAB、Pinch、UNKONOW のどれが返るか記録してください。
各動作の誤判定を数えてください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`XvStaticGestureManager.GetCurrentStaticGesture(HandType.Left) / GetCurrentStaticGesture(HandType.Right)`　[XvStaticGestureManager.cs L41](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/StaticGesture/Scripts/XvStaticGestureManager.cs#L41)

<a name="test-36-1"></a>

### 36.1　動的ジェスチャーのストリームを試して

```text
G2 First Run で 36.1「動的ジェスチャーのストリームを試して」だけを確認。
実機で既知の動作を 1 回行い、開始・読み取り・停止の結果を記録する。
入力元、コード、資源の管理者が不明なら事前確認で止める。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**低水準**　低水準の参照先。仕様を先に確認　`API.xslam_start_dynamic_gesture → xslam_get_dynamic_gesture → xslam_stop_dynamic_gesture`　[API.cs L768](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L768)

<a name="test-36-2"></a>

### 36.2　ジェスチャーのフィルター設定を 2 通り比較して

```text
G2 First Run で 36.2「ジェスチャーのフィルター設定を 2 通り比較して」だけを確認。
実機で同じ動作の誤検出数を 2 段階で比較し元に戻す。
設定専用のため、対応値、元の値、復元手順が不明なら中止する。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**低水準**　低水準の参照先。仕様を先に確認　`API.xslam_set_gesture_filter(int level, bool easy_pinch)`　[API.cs L839](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L839)

<a name="test-37-1"></a>

### 37.1　離れたボタンを指してピンチしてみたい

```text
G2 First Run で 37.1「離れたボタンを指してピンチしてみたい」だけを確認。
MRTK2 で遠くのボタンを指してつまみ、レイの対象、ピンチイベント、ボタンのコールバックを分けて記録してください。
ひと続きの操作ごとに成功、重複、取りこぼしを数えてください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`XvXRController.IsPinching → CoreServices.InputSystem.RaiseOnInputDown / RaiseOnInputUp → Interactable.OnClick`　[XvXRController.cs L264](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/MRTK/Scripts/XvXRController.cs#L264)

<a name="test-37-2"></a>

### 37.2　近くのボタンに触れたら 1 回につき 1 だけ増やして

```text
G2 First Run で 37.2「近くのボタンに触れたら 1 回につき 1 だけ増やして」だけを確認。
MrtkClickGate が設定済みのボタンを使い、長押し、指を離す操作、押したまま外す操作でコールバックの回数を確認してください。
リスナーは重複登録しないでください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`Singray.UI.MrtkClickGate.Install → Interactable.OnClick`　[MrtkClickGate.cs L22](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Viewer/Scripts/MrtkClickGate.cs#L22)

<a name="test-37-3"></a>

### 37.3　スライダーを動かして、モデルを移動・拡大縮小して

```text
G2 First Run で 37.3「スライダーを動かして、モデルを移動・拡大縮小して」だけを確認。
MRTK2 のスライダーを動かし、AprilTagPlacement の「Grab & Scale」の立方体を移動・拡大縮小してください。
スライダーの値と、手を離した後の立方体の位置・向き・大きさを別々に記録してください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`PinchSlider.OnValueUpdated / ObjectManipulator.HostTransform`　[AprilTagPlacementBuilder.cs L87](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/AprilTagPlacement/Editor/AprilTagPlacementBuilder.cs#L87)

<a name="test-39-1"></a>

### 39.1　頭の向きでボタンを選べるようにして

```text
G2 First Run で 39.1「頭の向きでボタンを選べるようにして」だけを確認。
Gaze で頭をボタンに向けたまま 2 秒を超えた場合と、2 秒未満で外した場合の反応を比べてください。
頭の向きで選択できても、眼球の動きによる視線追跡は別途検証してください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`XvGazeButton.OnPointerEnter / OnPointerExit → Button.onClick`　[XvGazeButton.cs L34](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Gaze/Scripts/XvGazeButton.cs#L34)

<a name="test-40-1"></a>

### 40.1　文字を入力してからキーボードを閉じてもう一度開いて

```text
G2 First Run で 40.1「文字を入力してからキーボードを閉じてもう一度開いて」だけを確認。
Hub の MRTK キーボードで Alpha 配列を使い、架空の文字列を編集・削除・確定してください。
キーボードを開き直し、入力欄にフォーカスが戻るかを確認してください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`MrtkKeyboardSample.OpenKeyboard → NonNativeKeyboard.PresentKeyboard → ShutdownSample`　[MrtkKeyboardSample.cs L55](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SDKSampleHub/Scripts/MrtkKeyboardSample.cs#L55)

<a name="test-40-2"></a>

### 40.2　旧式の入力欄とピンイン入力を確認して

```text
G2 First Run で 40.2「旧式の入力欄とピンイン入力を確認して」だけを確認。
単独の Keyboard シーンを開き、Files/pinyin の辞書、ピンイン候補、文字の確定、再表示を確認してください。
Hub のキーボードとは別の機能で、入力履歴が端末に残ることがあるため架空の語句を使ってください。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**サンプル**　呼び出し経路　`CustomInputField.BtClick → MRKeyboard.Instance.Show → PinYin.Instance.GetHanZi`　[InputContentPanel.cs L121](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Keyboard/Scripts/InputContentPanel.cs#L121)

<a name="test-x11"></a>

### X11　眼球追跡

```text
G2 First Run で X11「眼球追跡」だけを確認。
機器、ファームウェア、バインディングを確認し、許可後に頭を動かさず 2 点を見る。
頭の向きで代用せず眼画像は保存しない。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**条件付き**　先に対応条件を確認　`XvEyeTrackingManager.StartGaze → Tracking → StopGaze`　[XvEyeTrackingManager.cs L150](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/EyeTracking/Scripts/XvEyeTrackingManager.cs#L150)

<a name="test-x12"></a>

### X12　眼画像の通知

```text
G2 First Run で X12「眼画像の通知」だけを確認。
EyeImageDemo と XvEyeTrackingManager.onEyeCameraStreamFrameArrived を確認。
既定は自動撮影のため、コピーで autoCapture を無効にし、個別同意前には起動しない。
対応と同意を確認後、件数と寸法だけ集計する。
保存や転送をせず、購読解除と StopCapture、StopGaze を明示的に行う。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**条件付き**　先に対応条件を確認　`StartGaze → StartCapture → StopCapture → StopGaze`　[EyeImageDemo.cs L65](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/EyeTracking/Scripts/EyeImageDemo.cs#L65)

<a name="test-x13"></a>

### X13　視線校正の事前確認

```text
G2 First Run で X13「視線校正の事前確認」だけを確認。
開始条件と完了通知だけ調べる。
校正を開始せず、装着者の設定を変更しない。
対応範囲だけ確認し、機器には書き込まない。
```

**条件付き**　先に対応条件を確認　`GazeCalibrationEnter / GazeCalibrationCollect / CalibrationComplete`　[XvEyeTrackingManager.cs L415](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/EyeTracking/Scripts/XvEyeTrackingManager.cs#L415)

[全項目](../README.ja.md)　·　[English](../en/07-interaction.md) · **日本語** · [简体中文](../zh/07-interaction.md)
