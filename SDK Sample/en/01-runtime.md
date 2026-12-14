[All checks](../README.md)　·　**English** · [日本語](../ja/01-runtime.md) · [简体中文](../zh/01-runtime.md)

# Startup, modes and stereo tracking

Open a local session with the English skill. Copy one prompt at a time. Source links are for review. X IDs extend the numbered skill cards.

Confirm the SDK revision and permissions. Use a test copy. Ask before installation, capture, writes, network access or setting changes. Release owned resources and restore settings. Without hardware, report the call path and pending checks only.

[X01](#test-x01) · [01.1](#test-01-1) · [X02](#test-x02) · [01.2](#test-01-2) · [02.1](#test-02-1) · [02.2](#test-02-2) · [03.1](#test-03-1) · [03.2](#test-03-2) · [03.3](#test-03-3) · [04.1](#test-04-1) · [05.1](#test-05-1) · [05.2](#test-05-2) · [05.3](#test-05-3)

<a name="test-x01"></a>

### X01　Device or simulation

```text
Use G2 First Run for X01 only.
Device or simulation.
Read configured and active modes on the running headset.
Explain Auto without switching backends.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Managed API**　Call path　`ConfiguredRuntimeMode → ActiveRuntimeMode / IsSimulation`　[SingrayG2Manager.cs L58](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L58)

<a name="test-01-1"></a>

### 01.1　How many seconds does it take for the headset to be ready

```text
Use G2 First Run for 01.1 only.
How many seconds does it take for the headset to be ready.
Use the existing XR host.
Time readiness and the first valid sample separately.
Do not call XvDeviceManager.init to initialize, it stops streams.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Managed API**　Call path　`SingrayG2Manager.Instance → ActiveRuntimeMode → IsSdkReady`　[SingrayG2Manager.cs L63](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L63)

<a name="test-x02"></a>

### X02　Diagnostic logging

```text
Use G2 First Run for X02 only.
Diagnostic logging.
On a test headset, record the diagnostics flag.
Toggle it with consent, check one redacted log and restore the flag.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Managed API**　Call path　`DiagnosticsEnabled → SetDiagnosticsEnabled`　[SingrayG2Manager.cs L139](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L139)

<a name="test-01-2"></a>

### 01.2　Inspect initialization

```text
Use G2 First Run for 01.2 only.
Inspect initialization.
Inspect the active initialization path and component mask.
Report declarations without a call site.
Do not open or initialize a device again.
Inspect support only.
No device writes.
```

**Low-level**　Low-level reference, verify the contract first　`API.xslam_init_with_fd / xslam_init_components_with_fd`　[API.cs L247](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L247)

<a name="test-02-1"></a>

### 02.1　Check the view for each eye

```text
Use G2 First Run for 02.1 only.
Check the view for each eye.
Check left/right poses and projection matrices.
Ask whether a single target appears doubled.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Managed API**　Call path　`XvXRManager.SDK.EyePose / Projection`　[XvXRManager.cs L301](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/XR/XvXRScripts/Engine/XvXRManager.cs#L301)

<a name="test-02-2"></a>

### 02.2　Check drift after turning back

```text
Use G2 First Run for 02.2 only.
Check drift after turning back.
Use a fixed marker, turn and return.
Log virtual cube drift without claiming absolute accuracy.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`XvXRHeadTracking → XvXRManager.SDK.HeadPose`　[XvXRHeadTracking.cs L53](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/XR/XvXRScripts/Engine/XvXRHeadTracking.cs#L53)

<a name="test-03-1"></a>

### 03.1　Count paired submissions for the two eyes

```text
Use G2 First Run for 03.1 only.
Count paired submissions for the two eyes.
Observe existing XR submissions only.
Count valid and missing eye pairs separately from display refresh.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Low-level**　Low-level reference, verify the contract first　`SetCopyTextureIds → SubmitFrame`　[XvXRAndroidDevice.cs L484](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/XR/XvXRScripts/Engine/Devices/XvXRAndroidDevice.cs#L484)

<a name="test-03-2"></a>

### 03.2　Is depth submission enabled

```text
Use G2 First Run for 03.2 only.
Is depth submission enabled.
Separate requested depth from actual valid textures for both eyes.
Leave the render pipeline unchanged.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Low-level**　Low-level reference, verify the contract first　`XvXRSdkConfig.UseDepth → SubmitFrame`　[XvXRAndroidDevice.cs L480](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/XR/XvXRScripts/Engine/Devices/XvXRAndroidDevice.cs#L480)

<a name="test-03-3"></a>

### 03.3　Compare predicted and current poses

```text
Use G2 First Run for 03.3 only.
Compare predicted and current poses.
Check pose validity and both timestamps in one frame.
Prediction is not measured display latency.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Low-level**　Low-level reference, verify the contract first　`getCurrentTwoPoseWithTimesResult`　[XvXRAndroidDevice.cs L143](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/XR/XvXRScripts/Engine/Devices/XvXRAndroidDevice.cs#L143)

<a name="test-04-1"></a>

### 04.1　Check a tracking reset in a new session

```text
Use G2 First Run for 04.1 only.
Check a tracking reset in a new session.
Explain tracking effects first.
Only with approval in a disposable session, reset once and time the next valid pose.
Keep existing maps.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Low-level**　Low-level reference, verify the contract first　`API.xslam_slam_type / xslam_reset_slam`　[API.cs L292](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L292)

<a name="test-05-1"></a>

### 05.1　Get the head pose at RGB capture time

```text
Use G2 First Run for 05.1 only.
Get the head pose at RGB capture time.
Confirm clock and units before querying image-time poses.
Report success rate without stale fallback.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Low-level**　Low-level reference, verify the contract first　`API.xslam_get_pose_at`　[API.cs L355](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L355)

<a name="test-05-2"></a>

### 05.2　Try two known prediction intervals

```text
Use G2 First Run for 05.2 only.
Try two known prediction intervals.
Check units and buffers.
Compare two horizons with known units against poses observed at each target time.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Low-level**　Low-level reference, verify the contract first　`API.xslam_get_pose_prediction`　[API.cs L352](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L352)

<a name="test-05-3"></a>

### 05.3　Record tracking loss and recovery

```text
Use G2 First Run for 05.3 only.
Record tracking loss and recovery.
Compare textured and plain views while stationary.
Record status, confidence and pose freshness without inventing a threshold.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Low-level**　Low-level reference, verify the contract first　`API.xslam_get_pose_confidence`　[API.cs L358](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L358)

[All checks](../README.md)　·　**English** · [日本語](../ja/01-runtime.md) · [简体中文](../zh/01-runtime.md)
