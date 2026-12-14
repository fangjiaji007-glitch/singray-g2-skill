[All checks](../README.md)　·　**English** · [日本語](../ja/05-space.md) · [简体中文](../zh/05-space.md)

# Planes, meshes and maps

Open a local session with the English skill. Copy one prompt at a time. Source links are for review. X IDs extend the numbered skill cards.

Confirm the SDK revision and permissions. Use a test copy. Ask before installation, capture, writes, network access or setting changes. Release owned resources and restore settings. Without hardware, report the call path and pending checks only.

[X10](#test-x10) · [23.1](#test-23-1) · [23.2](#test-23-2) · [24.1](#test-24-1) · [25.1](#test-25-1) · [25.2](#test-25-2) · [25.3](#test-25-3)

<a name="test-x10"></a>

### X10　Detect a tabletop

```text
Use G2 First Run for X10 only.
Detect a tabletop.
Scan a table slowly.
Time the first valid plane and record counts and boundary changes.
Stop and unsubscribe.
Separate missing callbacks from empty results.
Check the exact start method spelling in XvPlaneManager.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`XvPlaneManager.planesChanged → StartPlaneDetction → StopPlaneDetection`　[XvPlaneManager.cs L55](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/PlaneDetection/Scripts/XvPlaneManager.cs#L55)

<a name="test-23-1"></a>

### 23.1　Scan a tabletop and measure mesh changes

```text
Use G2 First Run for 23.1 only.
Scan a tabletop and measure mesh changes.
In SpatialMesh, subscribe before starting and avoid starting a second scan if one is already running.
Count vertices, normals and triangle indices by mapID, then unsubscribe and stop only the scan you started.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`XvSpatialMeshManager.meshChanged → StartMeshDetection → StopMeshDetection`　[XvSpatialMeshVisualizer.cs L41](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SpatialMesh/Scripts/XvSpatialMeshVisualizer.cs#L41)

<a name="test-23-2"></a>

### 23.2　Test mesh visibility and collision separately

```text
Use G2 First Run for 23.2 only.
Test mesh visibility and collision separately.
Keep the mesh and test ray fixed while toggling collision and rendering independently.
Report ray hits and mesh visibility for each setting.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`XvSpatialMeshVisualizer.SetCollider / SetVisualizer`　[XvSpatialMeshVisualizer.cs L151](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SpatialMesh/Scripts/XvSpatialMeshVisualizer.cs#L151)

<a name="test-24-1"></a>

### 24.1　Inspect mesh texture support

```text
Use G2 First Run for 24.1 only.
Inspect mesh texture support.
Check the second argument to xslam_start_surface_callback and inspect NowXslamSurface for texture data.
This snapshot disables textures and exposes no texture payload, so report texture support as unverified even if geometry appears.
Inspect support only.
No device writes.
```

**Conditional**　Check availability first　`API.xslam_start_surface_callback(true, false, OnStartSurfaceCallback)`　[XvSpatialMeshManager.cs L44](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SpatialMesh/Scripts/XvSpatialMeshManager.cs#L44)

<a name="test-25-1"></a>

### 25.1　Create a test map in an isolated area

```text
Use G2 First Run for 25.1 only.
Create a test map in an isolated area.
Creating a test map resets SLAM, so get permission and wait for readiness in a separate test area.
Enable feature points only if hidden, then compare counts while stationary and moving.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Sample**　Call path　`XvSpatialMapManager.StartSlamMap → ShowFeaturePoint → SwitchFeaturePointState → GetFeaturePoint`　[XvSpatialMapManager.cs L182](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SpatialMap/Scripts/XvSpatialMapManager.cs#L182)

<a name="test-25-2"></a>

### 25.2　Save the map and confirm that writing finished

```text
Use G2 First Run for 25.2 only.
Save the map and confirm that writing finished.
Subscribe to the save completion event before saving, then record the requested path, callback status and quality.
Check that the same file exists and is nonempty, and avoid resubmitting after a timeout.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Sample**　Call path　`XvSpatialMapManager.onMapSaveCompleteEvent → SaveSlamMap`　[SpatialMapDemo.cs L212](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SpatialMap/Scripts/SpatialMapDemo.cs#L212)

<a name="test-25-3"></a>

### 25.3　Try relocalization when I return to the same room

```text
Use G2 First Run for 25.3 only.
Try relocalization when I return to the same room.
Get permission for the SLAM reset and subscribe to both load and matching events before loading the map.
Report load completion, match similarity and reference-point error separately.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Sample**　Call path　`onMapLoadCompleteEvent / onMapMatchingEvent → LoadSlamMap`　[XvSpatialMapManager.cs L216](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SpatialMap/Scripts/XvSpatialMapManager.cs#L216)

[All checks](../README.md)　·　**English** · [日本語](../ja/05-space.md) · [简体中文](../zh/05-space.md)
