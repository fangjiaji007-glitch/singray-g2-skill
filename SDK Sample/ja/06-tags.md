[全項目](../README.ja.md)　·　[English](../en/06-tags.md) · **日本語** · [简体中文](../zh/06-tags.md)

# タグと QR コード

日本語版スキルを導入したローカルセッションで、枠内を一件ずつコピーしてください。ソースリンクは確認用です。X 番号はこの一覧の追加項目です。

SDK 版と権限を確認して作業用コピーを使用します。インストール、収録、書き込み、通信、設定変更の前に同意を確認します。終了時は自分の購読と処理を停止し、設定を戻します。実機がなければ呼び出し経路と未確認事項を示します。

[26.1](#test-26-1) · [26.2](#test-26-2) · [26.3](#test-26-3) · [27.1](#test-27-1) · [29.1](#test-29-1) · [30.1](#test-30-1)

<a name="test-26-1"></a>

### 26.1　カラーカメラで既知の AprilTag を読み取って

```text
G2 First Run で 26.1「カラーカメラで既知の AprilTag を読み取って」だけを確認。
RGB 検出には 36h11 のタグを使い、実物の一辺の長さをメートル単位で設定し、結果の通知を登録してから開始してください。
既知の ID、位置・姿勢、初回検出までの時間を確認し、検出停止後に登録を解除してください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`OnDetectedAprilTagEvent → StartTagDetector(RecognizerMode.RGB_Apriltag) → StopTagDetector`　[XvTagRecognizerUIController.cs L47](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/TagRecognizer/Scripts/XvTagRecognizerUIController.cs#L47)

<a name="test-26-2"></a>

### 26.2　魚眼カメラで同じタグを読み取って

```text
G2 First Run で 26.2「魚眼カメラで同じタグを読み取って」だけを確認。
RGB 検出を停止し、結果の通知を登録してから魚眼カメラで同じタグを読み取ってください。
タグの寸法とカメラの位置をそろえ、認識率と初回検出までの時間を比較してください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`OnDetectedAprilTagEvent → StartTagDetector(RecognizerMode.FishEye_Apriltag) → StopTagDetector`　[XvTagRecognizerUIController.cs L48](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/TagRecognizer/Scripts/XvTagRecognizerUIController.cs#L48)

<a name="test-26-3"></a>

### 26.3　タグを隠してからまた見せたらどうなるか試して

```text
G2 First Run で 26.3「タグを隠してからまた見せたらどうなるか試して」だけを確認。
タグを隠して再び見せ、状態の変化に基づいて初回検出、見失い、再検出を数えてください。
初期化時、無効化時、連続フレームの重複通知は除いてください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`XvTagRecognizerBehavior.OnFoundEvent / OnLostEvent`　[XvTagRecognizerBehavior.cs L70](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/TagRecognizer/Scripts/XvTagRecognizerBehavior.cs#L70)

<a name="test-27-1"></a>

### 27.1　G2-TEST と書かれた QR コードを読み取って

```text
G2 First Run で 27.1「G2-TEST と書かれた QR コードを読み取って」だけを確認。
QR コードの終端バイトを除いて UTF-8 で復号し、全文が G2-TEST と一致するか確認してください。
部分一致だけで合格とせず、読み取った内容は実行しないでください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`XvTagRecognizerManager.StartTagDetector(RecognizerMode.RGB_QRCode) → TagDetection.qrcode → StopTagDetector`　[XvTagRecognizerUIController.cs L49](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/TagRecognizer/Scripts/XvTagRecognizerUIController.cs#L49)

<a name="test-29-1"></a>

### 29.1　コーナーと再投影した輪郭を照合して

```text
G2 First Run で 29.1「コーナーと再投影した輪郭を照合して」だけを確認。
36h11、ID 0、一辺 80 mm の実物タグで、RgbTagAlignment が示す Corner RMSE をピクセル単位で確認してください。
これは RGB 単独の検出と PnP による当てはめの結果です。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`RgbTagAlignmentDemo.StartDetection → StopDetection`　[RgbTagAlignmentDemo.cs L72](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/RgbTagAlignment/Scripts/RgbTagAlignmentDemo.cs#L72)

<a name="test-30-1"></a>

### 30.1　実寸のタグに立方体を重ねる

```text
G2 First Run で 30.1「実寸のタグに立方体を重ねる」だけを確認。
既存の AprilTagPlacement で認識を停止後、辺長を cm で指定。
実寸にして 3 距離で辺のずれを確認する。
SelectTagSize は推測しない。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`AprilTagPlacementDemo.SetTagCentimeters → SetTargetId → ActualSize → StartRecognition → StopRecognition`　[AprilTagPlacementDemo.cs L108](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/AprilTagPlacement/Scripts/AprilTagPlacementDemo.cs#L108)

[全項目](../README.ja.md)　·　[English](../en/06-tags.md) · **日本語** · [简体中文](../zh/06-tags.md)
