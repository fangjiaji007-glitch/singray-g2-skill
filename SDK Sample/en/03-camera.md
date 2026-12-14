[All checks](../README.md)　·　**English** · [日本語](../ja/03-camera.md) · [简体中文](../zh/03-camera.md)

# RGB and tracking cameras

Open a local session with the English skill. Copy one prompt at a time. Source links are for review. X IDs extend the numbered skill cards.

Confirm the SDK revision and permissions. Use a test copy. Ask before installation, capture, writes, network access or setting changes. Release owned resources and restore settings. Without hardware, report the call path and pending checks only.

[X18](#test-x18) · [07.1](#test-07-1) · [07.2](#test-07-2) · [07.3](#test-07-3) · [08.1](#test-08-1) · [08.2](#test-08-2) · [09.1](#test-09-1) · [09.2](#test-09-2) · [X06](#test-x06) · [10.1](#test-10-1) · [10.2](#test-10-2) · [11.1](#test-11-1) · [X05](#test-x05)

<a name="test-x18"></a>

### X18　Ten-second RGB test

```text
Use G2 First Run for X18 only.
Ten-second RGB test.
With permission use the bundled RGB probe at 1280×720, 30 FPS.
For ten seconds after the first frame report actual size, fresh frames and longest gap.
Save no images.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`G2RgbProbe → ConfigureRgb → CameraFrameArrived → StartSensor → StopSensor`　[SingrayG2Manager.cs L157](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L157) · [G2RgbProbe](../../skills/g2-first-run-en/assets/G2RgbProbe.cs)

<a name="test-07-1"></a>

### 07.1　Turn the color stream on and off twice

```text
Use G2 First Run for 07.1 only.
Turn the color stream on and off twice.
Subscribe to RGB frames and run two start/stop cycles, logging the first frame and any new timestamps after each stop.
Ignore frozen preview images and unsubscribe when done.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`SingrayG2Manager.CameraFrameArrived → StartSensor(Rgb) → StopSensor(Rgb)`　[SingrayG2ValidationController.cs L310](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SingrayG2Validation/Scripts/SingrayG2ValidationController.cs#L310)

<a name="test-07-2"></a>

### 07.2　Compare the frame rates of two color modes

```text
Use G2 First Run for 07.2 only.
Compare the frame rates of two color modes.
Stop the RGB stream before changing resolution, then restart it.
Compare fresh frame rates over equal time windows using only increasing timestamps, and report the sample's average callback rate separately.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`ConfigureRgb → CameraFrameArrived → StartSensor(Rgb) → StopSensor(Rgb) × 2`　[SingrayG2ValidationController.cs L397](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SingrayG2Validation/Scripts/SingrayG2ValidationController.cs#L397)

<a name="test-07-3"></a>

### 07.3　Show the camera parameters for this frame

```text
Use G2 First Run for 07.3 only.
Show the camera parameters for this frame.
For one RGB frame, report the received dimensions, timestamp, pose, intrinsics, extrinsics and distortion.
Flag missing fields and any calibration that does not match the received resolution.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Managed API**　Call path　`SingrayG2Manager.CameraFrameArrived → SingrayG2CameraFrame`　[SingrayG2Types.cs L79](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Types.cs#L79)

<a name="test-08-1"></a>

### 08.1　Compare two image formats using the same color chart

```text
Use G2 First Run for 08.1 only.
Compare two image formats using the same color chart.
Confirm the image dimensions, buffer capacity and stride for RGBA and the SDK's I420 YUV format.
Keep separate timestamps and compare successful reads of the same color chart.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Low-level**　Low-level reference, verify the contract first　`API.xslam_get_rgb_image_RGBA / API.xslam_get_rgb_image_YUV`　[API.cs L471](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L471)

<a name="test-08-2"></a>

### 08.2　Use a direction marker to check for image flips

```text
Use G2 First Run for 08.2 only.
Use a direction marker to check for image flips.
Keep the RGB source fixed and use an orientation marker to check the flipped image.
Test source switching separately only after confirming device support and how to restore the original source.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Low-level**　Low-level reference, verify the contract first　`API.xslam_get_rgb_image_RGBA / API.xslam_get_rgb_image_RGBA_flip / API.xslam_set_rgb_source`　[API.cs L466](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L466)

<a name="test-09-1"></a>

### 09.1　Try the fixed focal length mode

```text
Use G2 First Run for 09.1 only.
Try the fixed focal length mode.
Check that this G2 supports the prime lens and that the SDK is ready.
Capture the Boolean result the sample ignores, then report the first new frame and field of view after switching.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Sample**　Call path　`CameraDemo.setPrime → API.xslam_prime_lens`　[CameraDemo.cs L98](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/CameraDemo.cs#L98)

<a name="test-09-2"></a>

### 09.2　Try zooming from the same position

```text
Use G2 First Run for 09.2 only.
Try zooming from the same position.
With the camera fixed, compare delivered resolution, target width in pixels and fresh frames before and after selecting zoom.
Check the field of view in the images, since logging the call alone cannot prove that the lens switched.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Sample**　Call path　`CameraDemo.setZoom → API.xslam_zoom_lens`　[CameraDemo.cs L83](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/CameraDemo.cs#L83)

<a name="test-x06"></a>

### X06　RGB exposure

```text
Use G2 First Run for X06 only.
RGB exposure.
Compare brightness at two settings only with consent, documented parameters and a restorable baseline.
Otherwise report what is missing.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Low-level**　Low-level reference, verify the contract first　`API.xslam_rgb_set_exposure`　[API.cs L510](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L510)

<a name="test-10-1"></a>

### 10.1　Are both fisheye images updating

```text
Use G2 First Run for 10.1 only.
Are both fisheye images updating.
Count new timestamps on each fisheye stream while both run, then stop one and check whether the other keeps updating.
Stop the remaining stream and remove both subscriptions.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`CameraDemo.StartLeftStereoCamera / CameraDemo.StartRightStereoCamera`　[CameraDemo.cs L237](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/CameraDemo.cs#L237)

<a name="test-10-2"></a>

### 10.2　Which additional fisheye channels are available

```text
Use G2 First Run for 10.2 only.
Which additional fisheye channels are available.
Check the camera count from calibration before trying fisheye indices 2 and 3.
Wait for a first frame only on available channels and distinguish an absent channel from a timeout.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`CameraDemo.StartFisheyeCamera2 / CameraDemo.StartFisheyeCamera3 → XvStereoCamera.StartCapture`　[CameraDemo.cs L277](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/CameraDemo.cs#L277)

<a name="test-11-1"></a>

### 11.1　Mark feature points on the fisheye images

```text
Use G2 First Run for 11.1 only.
Mark feature points on the fisheye images.
Size the Vector2 buffers using the SDK's maximum point count and process only the returned points.
Vary the scene texture and report in-bounds and out-of-bounds counts for each image.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Low-level**　Low-level reference, verify the contract first　`API.xslam_get_stereo_max_points → API.xslam_get_left_points / API.xslam_get_right_points`　[API.cs L415](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L415)

<a name="test-x05"></a>

### X05　Compute camera

```text
Use G2 First Run for X05 only.
Compute camera.
Check CameraDemo.StartWebCamera and the ComputeCamera mapping.
With consent verify the physical source and first frame size.
Call StopWebCamera and keep no images.
Do not infer identity from an index.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`CameraDemo.StartWebCamera → StopWebCamera / ComputeCamera`　[CameraDemo.cs L221](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/CameraDemo.cs#L221)

[All checks](../README.md)　·　**English** · [日本語](../ja/03-camera.md) · [简体中文](../zh/03-camera.md)
