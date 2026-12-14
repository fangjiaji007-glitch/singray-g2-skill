[全項目](../README.ja.md)　·　[English](../en/03-camera.md) · **日本語** · [简体中文](../zh/03-camera.md)

# RGB・魚眼カメラ

日本語版スキルを導入したローカルセッションで、枠内を一件ずつコピーしてください。ソースリンクは確認用です。X 番号はこの一覧の追加項目です。

SDK 版と権限を確認して作業用コピーを使用します。インストール、収録、書き込み、通信、設定変更の前に同意を確認します。終了時は自分の購読と処理を停止し、設定を戻します。実機がなければ呼び出し経路と未確認事項を示します。

[X18](#test-x18) · [07.1](#test-07-1) · [07.2](#test-07-2) · [07.3](#test-07-3) · [08.1](#test-08-1) · [08.2](#test-08-2) · [09.1](#test-09-1) · [09.2](#test-09-2) · [X06](#test-x06) · [10.1](#test-10-1) · [10.2](#test-10-2) · [11.1](#test-11-1) · [X05](#test-x05)

<a name="test-x18"></a>

### X18　RGB の 10 秒テスト

```text
G2 First Run で X18「RGB の 10 秒テスト」だけを確認。
同意後、付属の RGB 計測で 1280×720、30 FPS を要求。
最初のフレームから 10 秒間の実寸、新規数、最長間隔を記録し、画像は保存しない。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`G2RgbProbe → ConfigureRgb → CameraFrameArrived → StartSensor → StopSensor`　[SingrayG2Manager.cs L157](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L157) · [G2RgbProbe](../../skills/g2-first-run-ja/assets/G2RgbProbe.cs)

<a name="test-07-1"></a>

### 07.1　カラー映像の開始と停止を 2 回試して

```text
G2 First Run で 07.1「カラー映像の開始と停止を 2 回試して」だけを確認。
RGB フレームの受信を登録し、配信の開始と停止を 2 回試してください。
各回の初回フレームと停止後のタイムスタンプ更新を記録し、静止したプレビューで受信を判断せず、最後に登録を解除してください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`SingrayG2Manager.CameraFrameArrived → StartSensor(Rgb) → StopSensor(Rgb)`　[SingrayG2ValidationController.cs L310](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SingrayG2Validation/Scripts/SingrayG2ValidationController.cs#L310)

<a name="test-07-2"></a>

### 07.2　カラー映像のフレームレートを 2 通りで比較して

```text
G2 First Run で 07.2「カラー映像のフレームレートを 2 通りで比較して」だけを確認。
RGB 配信を止めてから解像度を切り替え、各設定で同じ時間だけ測定してください。
タイムスタンプが進んだフレームだけを数えて毎秒の受信数を比較し、コールバックの平均頻度とは区別してください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`ConfigureRgb → CameraFrameArrived → StartSensor(Rgb) → StopSensor(Rgb) × 2`　[SingrayG2ValidationController.cs L397](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SingrayG2Validation/Scripts/SingrayG2ValidationController.cs#L397)

<a name="test-07-3"></a>

### 07.3　このフレームのカメラパラメーターを表示して

```text
G2 First Run で 07.3「このフレームのカメラパラメーターを表示して」だけを確認。
受信した RGB フレームの実際の寸法、タイムスタンプ、位置・姿勢、内部・外部パラメーター、歪みを示してください。
空欄や解像度と一致しない校正値は明記してください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**上位 API**　呼び出し経路　`SingrayG2Manager.CameraFrameArrived → SingrayG2CameraFrame`　[SingrayG2Types.cs L79](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Types.cs#L79)

<a name="test-08-1"></a>

### 08.1　同じカラーチャートを 2 種類の画像形式で比較して

```text
G2 First Run で 08.1「同じカラーチャートを 2 種類の画像形式で比較して」だけを確認。
画像サイズ、バッファー容量、ストライドを確認して、同じカラーチャートを RGBA と YUV（I420）で読み取ってください。
各フレームのタイムスタンプを残し、読めた画像だけで色を比較してください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**低水準**　低水準の参照先。仕様を先に確認　`API.xslam_get_rgb_image_RGBA / API.xslam_get_rgb_image_YUV`　[API.cs L471](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L471)

<a name="test-08-2"></a>

### 08.2　矢印を使って画像の反転を確認して

```text
G2 First Run で 08.2「矢印を使って画像の反転を確認して」だけを確認。
RGB の入力元を固定し、向きを示す目印で通常画像と反転画像を比べてください。
入力元の切り替えは機種の対応状況と復元方法を確認してから、別に試してください。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**低水準**　低水準の参照先。仕様を先に確認　`API.xslam_get_rgb_image_RGBA / API.xslam_get_rgb_image_RGBA_flip / API.xslam_set_rgb_source`　[API.cs L466](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L466)

<a name="test-09-1"></a>

### 09.1　単焦点モードを試して

```text
G2 First Run で 09.1「単焦点モードを試して」だけを確認。
お使いの機種が単焦点レンズに対応し、SDK の準備が完了していることを確認してください。
単焦点に切り替え、サンプルでは省略される成否の戻り値、切り替え後の初回フレームと画角を記録してください。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**サンプル**　呼び出し経路　`CameraDemo.setPrime → API.xslam_prime_lens`　[CameraDemo.cs L98](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/CameraDemo.cs#L98)

<a name="test-09-2"></a>

### 09.2　同じ場所でズームを試して

```text
G2 First Run で 09.2「同じ場所でズームを試して」だけを確認。
カメラの位置を固定し、ズーム切り替えの前後で受信画像の寸法、対象物の幅を示す画素数、新しいフレームの到着を比較してください。
呼び出しログだけで切り替え成功と判定しないでください。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**サンプル**　呼び出し経路　`CameraDemo.setZoom → API.xslam_zoom_lens`　[CameraDemo.cs L83](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/CameraDemo.cs#L83)

<a name="test-x06"></a>

### X06　RGB 露出

```text
G2 First Run で X06「RGB 露出」だけを確認。
許可、設定仕様、復元可能な初期値がそろう場合だけ二段階の明るさを比較し、元に戻す。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**低水準**　低水準の参照先。仕様を先に確認　`API.xslam_rgb_set_exposure`　[API.cs L510](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L510)

<a name="test-10-1"></a>

### 10.1　左右の魚眼映像が同時に更新されるか見て

```text
G2 First Run で 10.1「左右の魚眼映像が同時に更新されるか見て」だけを確認。
左右の魚眼カメラでタイムスタンプの更新回数を別々に数え、両方が同時に更新されるか、片方を止めてももう片方が動くか確認してください。
最後に両方の受信登録を解除してください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`CameraDemo.StartLeftStereoCamera / CameraDemo.StartRightStereoCamera`　[CameraDemo.cs L237](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/CameraDemo.cs#L237)

<a name="test-10-2"></a>

### 10.2　他にどの魚眼カメラのチャンネルが使えるか調べて

```text
G2 First Run で 10.2「他にどの魚眼カメラのチャンネルが使えるか調べて」だけを確認。
魚眼カメラの校正データ数を確認し、インデックス 2 と 3 のうち利用できるチャンネルだけで初回フレームを待ってください。
校正データ不足と受信タイムアウトは分けて報告してください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`CameraDemo.StartFisheyeCamera2 / CameraDemo.StartFisheyeCamera3 → XvStereoCamera.StartCapture`　[CameraDemo.cs L277](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/CameraDemo.cs#L277)

<a name="test-11-1"></a>

### 11.1　魚眼映像の特徴点に印を付けて

```text
G2 First Run で 11.1「魚眼映像の特徴点に印を付けて」だけを確認。
最大点数に合わせて Vector2 配列を用意し、戻り値で確認した有効件数だけを処理してください。
左右の魚眼画像で画面内外の特徴点数を数え、模様の違いによる変化を比較してください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**低水準**　低水準の参照先。仕様を先に確認　`API.xslam_get_stereo_max_points → API.xslam_get_left_points / API.xslam_get_right_points`　[API.cs L415](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L415)

<a name="test-x05"></a>

### X05　計算機側カメラ

```text
G2 First Run で X05「計算機側カメラ」だけを確認。
CameraDemo.StartWebCamera と ComputeCamera の対応を確認。
許可後に入力元と初回フレームの実寸を確認し、StopWebCamera で停止。
保存せず、番号から機器を推定しない。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`CameraDemo.StartWebCamera → StopWebCamera / ComputeCamera`　[CameraDemo.cs L221](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/CameraDemo.cs#L221)

[全項目](../README.ja.md)　·　[English](../en/03-camera.md) · **日本語** · [简体中文](../zh/03-camera.md)
