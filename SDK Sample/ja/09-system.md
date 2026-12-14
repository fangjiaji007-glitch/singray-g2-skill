[全項目](../README.ja.md)　·　[English](../en/09-system.md) · **日本語** · [简体中文](../zh/09-system.md)

# システム・接続・ビルド

日本語版スキルを導入したローカルセッションで、枠内を一件ずつコピーしてください。ソースリンクは確認用です。X 番号はこの一覧の追加項目です。

SDK 版と権限を確認して作業用コピーを使用します。インストール、収録、書き込み、通信、設定変更の前に同意を確認します。終了時は自分の購読と処理を停止し、設定を戻します。実機がなければ呼び出し経路と未確認事項を示します。

[48.1](#test-48-1) · [48.2](#test-48-2) · [49.1](#test-49-1) · [49.2](#test-49-2) · [50.1](#test-50-1) · [50.2](#test-50-2) · [51.1](#test-51-1) · [51.2](#test-51-2) · [X15](#test-x15) · [X16](#test-x16) · [57.1](#test-57-1) · [59.2](#test-59-2)

<a name="test-48-1"></a>

### 48.1　明るさを 1 段階だけ変えて元に戻して

```text
G2 First Run で 48.1「明るさを 1 段階だけ変えて元に戻して」だけを確認。
装着者に元の明るさを確認し、許可を得てから 1～9 の範囲で 1 段階だけ変更し、元に戻してください。
GetBrightnessLevel はキャッシュ値を返すため、実測した明るさとは区別してください。
起動時に IPD を書く設定デモは開かない。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**上位 API**　呼び出し経路　`SingrayG2Manager.SetDisplayBrightness / XvSystemSettingManager.GetBrightnessLevel`　[SingrayG2Manager.cs L171](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L171)

<a name="test-48-2"></a>

### 48.2　システムの音量調整を試して

```text
G2 First Run で 48.2「システムの音量調整を試して」だけを確認。
実機で現在の音量と上限を読み、許可を得てから 1 段階だけ調整して値を読み直し、元に戻してください。
Editor では常に 0 が返るため、実機の消音状態は判断できません。
起動時に IPD を書く設定デモは開かない。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**上位 API**　呼び出し経路　`XvSystemSettingManager.GetVolumeCurrent → GetVolumeMax → AdjustVolume`　[XvSystemSettingManager.cs L102](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SystemSetting/XvSystemSettingManager.cs#L102)

<a name="test-49-1"></a>

### 49.1　瞳孔間距離の読み取り

```text
G2 First Run で 49.1「瞳孔間距離の読み取り」だけを確認。
GetIPD だけを読み取る。
起動時に IPD を書き戻す SystemSetting デモは避け、読取値と IPDState の有無を別々に示す。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**条件付き**　先に対応条件を確認　`XvSystemSettingManager.GetIPD`　[XvSystemSettingManager.cs L66](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SystemSetting/XvSystemSettingManager.cs#L66)

<a name="test-49-2"></a>

### 49.2　瞳孔間距離の設定経路

```text
G2 First Run で 49.2「瞳孔間距離の設定経路」だけを確認。
ソース上で SetIPD から updateCalibra への経路だけ追う。
要求、読取値、装着感を区別し、瞳孔間距離や校正値は変更しない。
対応範囲だけ確認し、機器には書き込まない。
```

**上位 API**　呼び出し経路　`XvSystemSettingManager.SetIPD → XvXRAndroidDevice.updateCalibra → XvXRManager.SDK.GetDevice().setFedDis`　[XvSystemSettingManager.cs L53](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SystemSetting/XvSystemSettingManager.cs#L53)

<a name="test-50-1"></a>

### 50.1　調光レベル対応の確認

```text
G2 First Run で 50.1「調光レベル対応の確認」だけを確認。
この版の C# に SetElectrochromicLevel または AdjustElectrochromicLevel があるか確認する。
ない場合は入口なしとし、画面の明るさで代用せず段階を仮定しない。
対応範囲だけ確認し、機器には書き込まない。
```

**入口なし**　この版で欠ける入口　`SetElectrochromicLevel / AdjustElectrochromicLevel`　[関連実装のみ · XvSystemSettingManager.cs L30](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SystemSetting/XvSystemSettingManager.cs#L30)

<a name="test-50-2"></a>

### 50.2　透過率試験の前提確認

```text
G2 First Run で 50.2「透過率試験の前提確認」だけを確認。
入口のみ確認する。
xslam_set_hms_electrochromic_level のネイティブ出力はあるが C# 宣言はない。
署名を推測せず、明るさを変更しない。
同じ照明での計測器による比較方法を示す。
対応範囲だけ確認し、機器には書き込まない。
```

**入口なし**　この版で欠ける入口　`xslam_set_hms_electrochromic_level`　[関連実装のみ · API.cs L975](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L975)

<a name="test-51-1"></a>

### 51.1　起動モードと演算ボックスのチャンネルを表示して

```text
G2 First Run で 51.1「起動モードと演算ボックスのチャンネルを表示して」だけを確認。
起動モードと処理ボックスのチャンネルを読み取り、戻り値をそのまま記録してください。
列挙値の意味、変更権限、復元手順が未確認の間は起動モードを変更しないでください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**低水準**　低水準の参照先。仕様を先に確認　`API.xslam_get_start_mode → API.xslam_get_box_channel`　[API.cs L961](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L961)

<a name="test-51-2"></a>

### 51.2　テスト機とソフトウェアのバージョンを記録して

```text
G2 First Run で 51.2「テスト機とソフトウェアのバージョンを記録して」だけを確認。
サンプルの 512 バイトのバッファーを参考にファームウェアを読み取り、SDK の版、アプリの版、機器の版を分けて示してください。
旧互換 API の xslam_read_version やシリアル番号を全文出力するサンプルは避け、記録には機器の仮名を使ってください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**条件付き**　先に対応条件を確認　`XvEyeInit.DeviceVersion → API.xslam_read_device_version`　[XvEyeInit.cs L152](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/EyeTrackingNew/Scripts/XvEyeInit.cs#L152)

<a name="test-x15"></a>

### X15　Wi-Fi の提供範囲

```text
G2 First Run で X15「Wi-Fi の提供範囲」だけを確認。
顧客向けの提供対象と状態取得の入口だけ確認する。
接続、スキャン、認証情報の入力は行わない。
対応範囲だけ確認し、機器には書き込まない。
```

**条件付き**　先に対応条件を確認　`AndroidConnection.getWifiState`　[WifiControlDemo.cs L80](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Wifi/Scripts/WifiControlDemo.cs#L80)

<a name="test-x16"></a>

### X16　Bluetooth の提供範囲

```text
G2 First Run で X16「Bluetooth の提供範囲」だけを確認。
提供資料と状態取得の入口だけ調べる。
機器の列挙、ペアリング、設定変更はしない。
対応範囲だけ確認し、機器には書き込まない。
```

**条件付き**　先に対応条件を確認　`AndroidConnection.IsTurnOnBluetooth`　[BluetoothDemo.cs L83](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Bluetooth/Scripts/BluetoothDemo.cs#L83)

<a name="test-57-1"></a>

### 57.1　どのサンプルを起動したか確認して

```text
G2 First Run で 57.1「どのサンプルを起動したか確認して」だけを確認。
EditorBuildSettings と実際にビルドされた起動シーンを照合してください。
既定は Viewer なので、Hub を試す場合は SDKSamples.unity を明示的に選び、14 件のモジュール ID と対応するプレハブを確認してください。
対応範囲だけ確認し、機器には書き込まない。
```

**ツール**　呼び出し経路　`SdkSamplesHubController.LoadSample → SwitchSample → ReturnHome`　[SdkSamplesHubController.cs L80](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SDKSampleHub/Scripts/SdkSamplesHubController.cs#L80)

<a name="test-59-2"></a>

### 59.2　新規コピーで花火をビルド

```text
G2 First Run で 59.2「新規コピーで花火をビルド」だけを確認。
スキルの first_run.py の qualify fireworks 手順で標準の花火を検証する。
ツールと SDK の版、APK の場所、7 項目の結果と記録を残す。
端末にはインストールしない。
ビルドと実機結果を分ける。
```

**ツール**　呼び出し経路　`G2 First Run → qualify fireworks → BuildPipeline.BuildPlayer`　[first_run.py L236](../../skills/g2-first-run-ja/scripts/first_run.py#L236)

[全項目](../README.ja.md)　·　[English](../en/09-system.md) · **日本語** · [简体中文](../zh/09-system.md)
