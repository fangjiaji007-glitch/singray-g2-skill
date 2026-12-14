[全項目](../README.ja.md)　·　[English](../en/02-motion.md) · **日本語** · [简体中文](../zh/02-motion.md)

# IMU・環境光・キー

日本語版スキルを導入したローカルセッションで、枠内を一件ずつコピーしてください。ソースリンクは確認用です。X 番号はこの一覧の追加項目です。

SDK 版と権限を確認して作業用コピーを使用します。インストール、収録、書き込み、通信、設定変更の前に同意を確認します。終了時は自分の購読と処理を停止し、設定を戻します。実機がなければ呼び出し経路と未確認事項を示します。

[18.1](#test-18-1) · [X07](#test-x07) · [X03](#test-x03) · [X04](#test-x04) · [38.1](#test-38-1) · [38.2](#test-38-2) · [38.3](#test-38-3) · [38.4](#test-38-4) · [X17](#test-x17)

<a name="test-18-1"></a>

### 18.1　頭を回すので慣性センサーの値を集計して

```text
G2 First Run で 18.1「頭を回すので慣性センサーの値を集計して」だけを確認。
付属の IMU 計測を使い、5 秒静止して 5 秒ゆっくり向きを変える。
最初のサンプルまでの時間、新規数と角速度の生のピーク値を記録し停止する。
ポーリングを機器のレートと混同しない。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`SingrayG2Manager.StartImu → TryGetImuSample → StopImu`　[SingrayG2ValidationController.cs L113](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SingrayG2Validation/Scripts/SingrayG2ValidationController.cs#L113) · [G2ImuProbe](../../skills/g2-first-run-ja/assets/G2ImuProbe.cs)

<a name="test-x07"></a>

### X07　IMU バイアス

```text
G2 First Run で X07「IMU バイアス」だけを確認。
読み取りの成否とベクトルの有効性だけ確認し、再校正や単位の推測をしない。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**低水準**　低水準の参照先。仕様を先に確認　`API.readIMUBias`　[API.cs L663](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L663)

<a name="test-x03"></a>

### X03　デバイスイベント

```text
G2 First Run で X03「デバイスイベント」だけを確認。
10 秒間の種類、状態、ホスト時刻、機器時刻を記録し、購読解除して停止する。
ゼロ件なら未確認。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**上位 API**　呼び出し経路　`DeviceEventArrived → StartDeviceEvents → StopDeviceEvents`　[SingrayG2Manager.cs L66](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L66)

<a name="test-x04"></a>

### X04　環境光

```text
G2 First Run で X04「環境光」だけを確認。
明るい面から暗い面へ向きを変え、状態と時刻を確認して停止し購読解除する。
ルクスには換算しない。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`AmbientLightChanged → StartDeviceEvents → StopDeviceEvents`　[SingrayG2ValidationController.cs L457](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SingrayG2Validation/Scripts/SingrayG2ValidationController.cs#L457)

<a name="test-38-1"></a>

### 38.1　決定ボタンと戻るボタンを試して

```text
G2 First Run で 38.1「決定ボタンと戻るボタンを試して」だけを確認。
KeyInput で決定キーと戻るキーをそれぞれ短押し・長押しし、イベントの順序と OS による横取りの有無を確認してください。
終了時はイベント登録を解除してください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`SingrayKeyInput.KeyDown / KeyUp / KeyClick / KeyCancelled`　[KeyInputDemo.cs L31](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/KeyInput/Scripts/KeyInputDemo.cs#L31)

<a name="test-38-2"></a>

### 38.2　音量の上げ下げでイベントが出るか見て

```text
G2 First Run で 38.2「音量の上げ下げでイベントが出るか見て」だけを確認。
音量の上げ下げを 1 回ずつ行い、現在のキー割り当てと受信イベントを照合してください。
既定の生のコードは 10 と 11 で、実際のシステム音量の変化は別に確認してください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`SingrayKeyInput.OnVolumeUpClick / OnVolumeDownClick`　[SingrayKeyInput.cs L61](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Input/Runtime/SingrayKeyInput.cs#L61)

<a name="test-38-3"></a>

### 38.3　ダイヤルを両方向に 3 目盛りずつ回してみるよ

```text
G2 First Run で 38.3「ダイヤルを両方向に 3 目盛りずつ回してみるよ」だけを確認。
つまみがある機種で、時計回りと反時計回りに 3 目盛りずつ回し、方向ごとにステップ数を合計してください。
差し引きゼロでも、符号と取りこぼしをそれぞれ確認してください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`SingrayKeyInput.KnobRotated → SingrayKnobEvent.Steps`　[KeyInputDemo.cs L56](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/KeyInput/Scripts/KeyInputDemo.cs#L56)

<a name="test-38-4"></a>

### 38.4　エディターでボタン操作を再現して

```text
G2 First Run で 38.4「エディターでボタン操作を再現して」だけを確認。
Unity Editor でテスト専用のキー割り当てとシミュレーションモードを確認し、模擬入力がキューから処理された後のクリック数を確認してください。
実機の物理キーは別途検証してください。
模擬結果と実機を分ける。
```

**ツール**　呼び出し経路　`SingrayKeyInput.SetMappingProfile → IsSimulation → SimulateKeyClick`　[SingrayKeyInput.cs L187](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Input/Runtime/SingrayKeyInput.cs#L187)

<a name="test-x17"></a>

### X17　ノブの模擬入力

```text
G2 First Run で X17「ノブの模擬入力」だけを確認。
Editor の専用シミュレーションで +3 と −3 ステップを送り、各通知の符号を確認する。
物理ノブは未測定。
模擬結果と実機を分ける。
```

**ツール**　呼び出し経路　`SingrayKeyInput.SimulateKnob → KnobRotated`　[SingrayKeyInput.cs L200](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Input/Runtime/SingrayKeyInput.cs#L200)

[全項目](../README.ja.md)　·　[English](../en/02-motion.md) · **日本語** · [简体中文](../zh/02-motion.md)
