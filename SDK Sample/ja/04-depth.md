[全項目](../README.ja.md)　·　[English](../en/04-depth.md) · **日本語** · [简体中文](../zh/04-depth.md)

# 深度・点群・RGBD・校正

日本語版スキルを導入したローカルセッションで、枠内を一件ずつコピーしてください。ソースリンクは確認用です。X 番号はこの一覧の追加項目です。

SDK 版と権限を確認して作業用コピーを使用します。インストール、収録、書き込み、通信、設定変更の前に同意を確認します。終了時は自分の購読と処理を停止し、設定を戻します。実機がなければ呼び出し経路と未確認事項を示します。

[14.1](#test-14-1) · [14.2](#test-14-2) · [14.3](#test-14-3) · [14.4](#test-14-4) · [15.1](#test-15-1) · [15.2](#test-15-2) · [16.1](#test-16-1) · [X08](#test-x08) · [X09](#test-x09) · [19.1](#test-19-1) · [19.2](#test-19-2) · [19.3](#test-19-3) · [19.4](#test-19-4) · [20.1](#test-20-1) · [20.2](#test-20-2)

<a name="test-14-1"></a>

### 14.1　壁までの距離と深度画像が一致するか見て

```text
G2 First Run で 14.1「壁までの距離と深度画像が一致するか見て」だけを確認。
アプリの作業用コピーで、読み取り前後の寸法とタイムスタンプが一致する浮動小数点の生の深度データから中央領域の中央値を求めてください。
単位を確認して壁までの実測距離と比べ、疑似カラー画像から距離を推定しないでください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**低水準**　低水準の参照先。仕様を先に確認　`XvTofCamera.Update → XvTofNative.ReadDepth → API.xv_get_tof_image_depth`　[XvTofCamera.cs L138](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Viewer/Scripts/Base/XvTofCamera.cs#L138)

<a name="test-14-2"></a>

### 14.2　赤外線画像をガンマ補正の有無で比較して

```text
G2 First Run で 14.2「赤外線画像をガンマ補正の有無で比較して」だけを確認。
照明と被写体を固定し、赤外線配信を止めてから enableInfraredGamma のオンとオフを切り替えてください。
配信を再開した後の有効な新規フレームで明るさの分布を比較してください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**上位 API**　呼び出し経路　`ConfigureTof → StartSensor(TofInfrared) → StopSensor(TofInfrared)`　[XvTofManager.cs L148](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Viewer/Scripts/Base/Manager/XvTofManager.cs#L148)

<a name="test-14-3"></a>

### 14.3　深度の解像度を 2 段階試して

```text
G2 First Run で 14.3「深度の解像度を 2 段階試して」だけを確認。
深度配信を止めて SingrayG2TofSettings.resolution を変更し、再開後の受信寸法と新規フレームの毎秒の受信数を 2 設定で比較してください。
xslam_tof_set_steam_mode は配信の種類だけを選びます。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`SingrayG2Manager.ConfigureTof → StartSensor(TofDepth) → StopSensor(TofDepth)`　[SingrayG2ValidationController.cs L420](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SingrayG2Validation/Scripts/SingrayG2ValidationController.cs#L420)

<a name="test-14-4"></a>

### 14.4　ToF 露出の条件

```text
G2 First Run で 14.4「ToF 露出の条件」だけを確認。
4 引数の ToF 露出設定は配信を再起動するため、許可と復元方法を確認してから試してください。
戻り値と新規フレームのタイムスタンプ、データ長を記録し、xv_get_tof_info には振幅が含まれないことを明記してください。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**条件付き**　先に対応条件を確認　`XvCameraManager.SetTofExposure → API.xslam_tof_set_exposure`　[XvCameraManager.cs L732](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Viewer/Scripts/XvCameraManager.cs#L732)

<a name="test-15-1"></a>

### 15.1　点群を表示して有効な点の数を教えて

```text
G2 First Run で 15.1「点群を表示して有効な点の数を教えて」だけを確認。
ToF 点群の取得に成功したときだけ、空でない配列から座標が有限で有効な点を数え、配列長と区別してください。
終了時に点群取得を止め、シミュレーションで今回開始した深度配信も停止してください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`SingrayG2Manager.StartTofPointCloud → TryGetTofPointCloud → StopTofPointCloud`　[SingrayG2ValidationController.cs L120](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SingrayG2Validation/Scripts/SingrayG2ValidationController.cs#L120)

<a name="test-15-2"></a>

### 15.2　点群の縮尺と軸の向きを確認して

```text
G2 First Run で 15.2「点群の縮尺と軸の向きを確認して」だけを確認。
距離のわかる対象物を左右に動かし、点群の縮尺と軸の向きを確認してください。
この API の座標は変換済みなので、再度反転しないでください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**上位 API**　呼び出し経路　`XvCameraManager.GetPointCloudData → API.xslam_get_cloud_data_ex`　[XvCameraManager.cs L663](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Viewer/Scripts/XvCameraManager.cs#L663)

<a name="test-16-1"></a>

### 16.1　RGB 画像の中央をタップしたら 3D 空間に印を付けて

```text
G2 First Run で 16.1「RGB 画像の中央をタップしたら 3D 空間に印を付けて」だけを確認。
有効な RGB フレームを受信したら、実際の画像の中央画素に対応する 3D 位置を求めて目印を置き、取得に失敗したら隠してください。
TryGetRgbPixelWorldPosition も使えますが、シミュレーションの深度は 1.5 m 固定です。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`SingrayG2Manager.StartRgbd → TryGetRgbPixelWorldPosition → StopRgbd`　[XvRgbdDemo.cs L156](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Rgbd/Scripts/XvRgbdDemo.cs#L156)

<a name="test-x08"></a>

### X08　RGBD 複数点

```text
G2 First Run で X08「RGBD 複数点」だけを確認。
同じフレームの 3 画素で isValid と三次元位置を個別に記録し、無効な値を流用しない。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**上位 API**　呼び出し経路　`StartRgbPose → GetRgbPixelPoseList → StopRgbPose`　[XvRgbdManager.cs L115](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Rgbd/Scripts/XvRgbdManager.cs#L115)

<a name="test-x09"></a>

### X09　赤外線から世界座標へ

```text
G2 First Run で X09「赤外線から世界座標へ」だけを確認。
画像と点群の実寸を確認し、中央と端の対応を検証する。
固定解像度を仮定せず、範囲外を除く。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`IRToWorldDemo.GetWorldPosition`　[IRToWorldDemo.cs L110](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/IRToWorld/Scripts/IRToWorldDemo.cs#L110)

<a name="test-19-1"></a>

### 19.1　RGB の解像度を 2 通りにして内部パラメーターを比較して

```text
G2 First Run で 19.1「RGB の解像度を 2 通りにして内部パラメーターを比較して」だけを確認。
RGB の解像度に対応する 1080p、720p、640×480 の校正データで内部パラメーターを比較し、他の解像度に 720p の値を流用しないでください。
サンプルはファイルを保存するため、許可がない場合は API での読み取りに限定してください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`XvSensorCalibrationDump.DumpRGBCalibration → API.readRGBCalibration`　[XvSensorCalibrationDump.cs L114](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/XvSensorCalibrationDump.cs#L114)

<a name="test-19-2"></a>

### 19.2　深度カメラのキャリブレーションを確認して

```text
G2 First Run で 19.2「深度カメラのキャリブレーションを確認して」だけを確認。
深度画像の実際の寸法、カメラモデル、内部・外部パラメーターを読み取り専用で照合してください。
校正ファイルを自動保存するサンプルの実行には、事前に許可を得てください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`XvSensorCalibrationDump.DumpTofCalibration → API.readToFCalibration`　[XvSensorCalibrationDump.cs L130](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/XvSensorCalibrationDump.cs#L130)

<a name="test-19-3"></a>

### 19.3　魚眼カメラごとのキャリブレーションモデルを一覧にして

```text
G2 First Run で 19.3「魚眼カメラごとのキャリブレーションモデルを一覧にして」だけを確認。
魚眼校正と IMU 時間差を読み取り専用で確認する。
固定 2 枠では追加チャンネルの確認にならない。
この版に TryReadSeucm はない。
自動出力しない。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**条件付き**　先に対応条件を確認　`XvSensorCalibrationDump.DumpStereoCalibration → API.readStereoFisheyesCalibration`　[XvSensorCalibrationDump.cs L145](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/XvSensorCalibrationDump.cs#L145)

<a name="test-19-4"></a>

### 19.4　左右のディスプレイのキャリブレーションを確認して

```text
G2 First Run で 19.4「左右のディスプレイのキャリブレーションを確認して」だけを確認。
表示系の校正データを単眼用と両眼用で別々に読み、両眼用の 2 組がどちらの目に対応するか、各値が有効かを確認してください。
機器の校正設定は変更しないでください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**低水準**　低水準の参照先。仕様を先に確認　`API.readDisplayCalibration / API.readStereoDisplayCalibration`　[API.cs L681](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L681)

<a name="test-20-1"></a>

### 20.1　ペア出力の有無

```text
G2 First Run で 20.1「ペア出力の有無」だけを確認。
この版には RgbdCapturePanel が見当たらず、深度コールバックの画像は疑似カラーに変換済みです。
許可を得た場合のみ、浮動小数点の生の深度データと RGB 画像の保存を個別に試し、SDK 標準の 3 ファイル出力とは区別してください。
対応範囲だけ確認し、機器には書き込まない。
```

**入口なし**　この版で欠ける入口　`RgbdCapturePanel · rgb.png + depth.f32 + metadata.json`　[関連実装のみ · XvTofCamera.cs L138](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Viewer/Scripts/Base/XvTofCamera.cs#L138)

<a name="test-20-2"></a>

### 20.2　RGB と深度の最近傍ペアの有無

```text
G2 First Run で 20.2「RGB と深度の最近傍ペアの有無」だけを確認。
この版には姿勢照会などの基礎機能がありますが、RgbdCapturePanel や最も時刻の近いフレームを組み合わせる機能は見当たりません。
両方の時計の基準が一致する場合だけ、80 ミリ秒を独自の許容差としてペアリングを別途検証してください。
対応範囲だけ確認し、機器には書き込まない。
```

**入口なし**　この版で欠ける入口　`RgbdCapturePanel · RGB ↔ depth Δt`　[関連実装のみ · API.cs L355](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L355)

[全項目](../README.ja.md)　·　[English](../en/04-depth.md) · **日本語** · [简体中文](../zh/04-depth.md)
