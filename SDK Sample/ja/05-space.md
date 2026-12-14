[全項目](../README.ja.md)　·　[English](../en/05-space.md) · **日本語** · [简体中文](../zh/05-space.md)

# 平面・メッシュ・空間地図

日本語版スキルを導入したローカルセッションで、枠内を一件ずつコピーしてください。ソースリンクは確認用です。X 番号はこの一覧の追加項目です。

SDK 版と権限を確認して作業用コピーを使用します。インストール、収録、書き込み、通信、設定変更の前に同意を確認します。終了時は自分の購読と処理を停止し、設定を戻します。実機がなければ呼び出し経路と未確認事項を示します。

[X10](#test-x10) · [23.1](#test-23-1) · [23.2](#test-23-2) · [24.1](#test-24-1) · [25.1](#test-25-1) · [25.2](#test-25-2) · [25.3](#test-25-3)

<a name="test-x10"></a>

### X10　机の平面検出

```text
G2 First Run で X10「机の平面検出」だけを確認。
机をゆっくり見渡し、初検出までの時間、件数、境界の変化を記録。
停止して購読解除し、通知なしと 0 件を区別する。
XvPlaneManager の開始メソッドの綴りを確認する。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`XvPlaneManager.planesChanged → StartPlaneDetction → StopPlaneDetection`　[XvPlaneManager.cs L55](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/PlaneDetection/Scripts/XvPlaneManager.cs#L55)

<a name="test-23-1"></a>

### 23.1　机の一部をスキャンしてメッシュの変化を集計して

```text
G2 First Run で 23.1「机の一部をスキャンしてメッシュの変化を集計して」だけを確認。
SpatialMesh の更新通知を登録してからスキャンを始め、自動スキャン中は重複して開始しないでください。
mapID ごとに頂点、法線、三角形の頂点インデックスを集計し、最後に通知登録を解除してください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`XvSpatialMeshManager.meshChanged → StartMeshDetection → StopMeshDetection`　[XvSpatialMeshVisualizer.cs L41](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SpatialMesh/Scripts/XvSpatialMeshVisualizer.cs#L41)

<a name="test-23-2"></a>

### 23.2　表示用メッシュと衝突判定を別々に試して

```text
G2 First Run で 23.2「表示用メッシュと衝突判定を別々に試して」だけを確認。
同じメッシュに同じレイを当て、衝突判定と描画を一つずつ切り替えてください。
レイが当たったか、メッシュが見えたかを別々に記録してください。
権限を確認し、実機がなければ呼び出し経路を調べて実機未確認とする。
```

**サンプル**　呼び出し経路　`XvSpatialMeshVisualizer.SetCollider / SetVisualizer`　[XvSpatialMeshVisualizer.cs L151](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SpatialMesh/Scripts/XvSpatialMeshVisualizer.cs#L151)

<a name="test-24-1"></a>

### 24.1　メッシュのテクスチャ有無

```text
G2 First Run で 24.1「メッシュのテクスチャ有無」だけを確認。
メッシュの開始処理で第 2 引数がテクスチャーを無効にしていることと、NowXslamSurface がテクスチャーを渡していないことを確認してください。
メッシュが見えても、テクスチャー対応は未確認としてください。
対応範囲だけ確認し、機器には書き込まない。
```

**条件付き**　先に対応条件を確認　`API.xslam_start_surface_callback(true, false, OnStartSurfaceCallback)`　[XvSpatialMeshManager.cs L44](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SpatialMesh/Scripts/XvSpatialMeshManager.cs#L44)

<a name="test-25-1"></a>

### 25.1　専用の場所で新しいテストマップを作って

```text
G2 First Run で 25.1「専用の場所で新しいテストマップを作って」だけを確認。
地図の新規作成は SLAM をリセットするため、許可を得て専用のテスト場所で準備完了を待ってください。
特徴点が非表示のときだけ表示に切り替え、静止時と移動時の点数を比較してください。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**サンプル**　呼び出し経路　`XvSpatialMapManager.StartSlamMap → ShowFeaturePoint → SwitchFeaturePointState → GetFeaturePoint`　[XvSpatialMapManager.cs L182](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SpatialMap/Scripts/XvSpatialMapManager.cs#L182)

<a name="test-25-2"></a>

### 25.2　マップを保存して書き込みが完了したか教えて

```text
G2 First Run で 25.2「マップを保存して書き込みが完了したか教えて」だけを確認。
地図の保存完了通知を先に登録し、保存先、コールバックの状態と品質値を記録して、同じパスに空でないファイルがあるか確認してください。
タイムアウト時は保存要求を重ねないでください。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**サンプル**　呼び出し経路　`XvSpatialMapManager.onMapSaveCompleteEvent → SaveSlamMap`　[SpatialMapDemo.cs L212](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SpatialMap/Scripts/SpatialMapDemo.cs#L212)

<a name="test-25-3"></a>

### 25.3　同じ部屋にもう一度入って再ローカライズを試して

```text
G2 First Run で 25.3「同じ部屋にもう一度入って再ローカライズを試して」だけを確認。
地図の読み込みでも SLAM がリセットされるため、許可を得てから読み込み完了とマッチングの両方の通知を登録してください。
読み込みの成否、マッチングの類似度、基準点のずれを分けて報告してください。
実行前に許可と復元方法を確認し、未許可なら計画だけ示す。
```

**サンプル**　呼び出し経路　`onMapLoadCompleteEvent / onMapMatchingEvent → LoadSlamMap`　[XvSpatialMapManager.cs L216](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SpatialMap/Scripts/XvSpatialMapManager.cs#L216)

[全項目](../README.ja.md)　·　[English](../en/05-space.md) · **日本語** · [简体中文](../zh/05-space.md)
