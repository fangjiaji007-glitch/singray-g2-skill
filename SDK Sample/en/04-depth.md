[All checks](../README.md)　·　**English** · [日本語](../ja/04-depth.md) · [简体中文](../zh/04-depth.md)

# Depth, clouds, RGBD and calibration

Open a local session with the English skill. Copy one prompt at a time. Source links are for review. X IDs extend the numbered skill cards.

Confirm the SDK revision and permissions. Use a test copy. Ask before installation, capture, writes, network access or setting changes. Release owned resources and restore settings. Without hardware, report the call path and pending checks only.

[14.1](#test-14-1) · [14.2](#test-14-2) · [14.3](#test-14-3) · [14.4](#test-14-4) · [15.1](#test-15-1) · [15.2](#test-15-2) · [16.1](#test-16-1) · [X08](#test-x08) · [X09](#test-x09) · [19.1](#test-19-1) · [19.2](#test-19-2) · [19.3](#test-19-3) · [19.4](#test-19-4) · [20.1](#test-20-1) · [20.2](#test-20-2)

<a name="test-14-1"></a>

### 14.1　Does the depth image agree with the distance to the wall

```text
Use G2 First Run for 14.1 only.
Does the depth image agree with the distance to the wall.
In a test copy, compute the median raw floating-point depth near the image center only when dimensions and timestamps agree before and after the read.
Confirm units before comparing with the measured wall distance, and never infer depth from preview colors.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Low-level**　Low-level reference, verify the contract first　`XvTofCamera.Update → XvTofNative.ReadDepth → API.xv_get_tof_image_depth`　[XvTofCamera.cs L138](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Viewer/Scripts/Base/XvTofCamera.cs#L138)

<a name="test-14-2"></a>

### 14.2　Show the infrared image with gamma on and off

```text
Use G2 First Run for 14.2 only.
Show the infrared image with gamma on and off.
Under the same lighting, stop the infrared stream before toggling enableInfraredGamma and restart it after each change.
Compare brightness distributions using fresh, valid frames.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Managed API**　Call path　`ConfigureTof → StartSensor(TofInfrared) → StopSensor(TofInfrared)`　[XvTofManager.cs L148](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Viewer/Scripts/Base/Manager/XvTofManager.cs#L148)

<a name="test-14-3"></a>

### 14.3　Try two depth resolutions

```text
Use G2 First Run for 14.3 only.
Try two depth resolutions.
Change SingrayG2TofSettings.resolution between runs, restart depth capture and check the received dimensions and fresh frame rate.
The xslam_tof_set_steam_mode call selects the stream type.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`SingrayG2Manager.ConfigureTof → StartSensor(TofDepth) → StopSensor(TofDepth)`　[SingrayG2ValidationController.cs L420](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SingrayG2Validation/Scripts/SingrayG2ValidationController.cs#L420)

<a name="test-14-4"></a>

### 14.4　ToF exposure checks

```text
Use G2 First Run for 14.4 only.
ToF exposure checks.
The four-argument SetTofExposure restarts the stream, so proceed only with permission and a restoration plan.
Log the result, new frame timestamps and byte counts, and flag that xv_get_tof_info provides no amplitude data.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Conditional**　Check availability first　`XvCameraManager.SetTofExposure → API.xslam_tof_set_exposure`　[XvCameraManager.cs L732](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Viewer/Scripts/XvCameraManager.cs#L732)

<a name="test-15-1"></a>

### 15.1　Show the point cloud and count valid points

```text
Use G2 First Run for 15.1 only.
Show the point cloud and count valid points.
After successful reads, count finite, valid points in each nonempty cloud and report the array length separately.
Stop the cloud and, in simulation, also stop any depth stream this test started.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`SingrayG2Manager.StartTofPointCloud → TryGetTofPointCloud → StopTofPointCloud`　[SingrayG2ValidationController.cs L120](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SingrayG2Validation/Scripts/SingrayG2ValidationController.cs#L120)

<a name="test-15-2"></a>

### 15.2　Check point cloud scale and axis directions

```text
Use G2 First Run for 15.2 only.
Check point cloud scale and axis directions.
Move a target left and right at a measured distance to check point-cloud scale and axis direction.
The SDK already transforms the coordinates from xslam_get_cloud_data_ex, so avoid a second flip.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Managed API**　Call path　`XvCameraManager.GetPointCloudData → API.xslam_get_cloud_data_ex`　[XvCameraManager.cs L663](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Viewer/Scripts/XvCameraManager.cs#L663)

<a name="test-16-1"></a>

### 16.1　Tap the center of the RGB image and mark it in 3D

```text
Use G2 First Run for 16.1 only.
Tap the center of the RGB image and mark it in 3D.
Wait for a valid RGB frame, query its center in image pixels and hide the marker on failure.
SingrayG2Manager.TryGetRgbPixelWorldPosition is also available, with a fixed simulated depth of 1.5 m.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`SingrayG2Manager.StartRgbd → TryGetRgbPixelWorldPosition → StopRgbd`　[XvRgbdDemo.cs L156](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Rgbd/Scripts/XvRgbdDemo.cs#L156)

<a name="test-x08"></a>

### X08　Batch RGBD points

```text
Use G2 First Run for X08 only.
Batch RGBD points.
Pick three pixels in one frame.
Report isValid and 3D position per point.
Never reuse invalid values.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Managed API**　Call path　`StartRgbPose → GetRgbPixelPoseList → StopRgbPose`　[XvRgbdManager.cs L115](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Rgbd/Scripts/XvRgbdManager.cs#L115)

<a name="test-x09"></a>

### X09　Infrared to world

```text
Use G2 First Run for X09 only.
Infrared to world.
Check image and point grid dimensions.
Test center and edge pixels.
Reject out-of-bounds indices and assumed resolution.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`IRToWorldDemo.GetWorldPosition`　[IRToWorldDemo.cs L110](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/IRToWorld/Scripts/IRToWorldDemo.cs#L110)

<a name="test-19-1"></a>

### 19.1　Compare camera intrinsics for two RGB resolutions

```text
Use G2 First Run for 19.1 only.
Compare camera intrinsics for two RGB resolutions.
Read RGB calibration for two supported resolutions among 1920×1080, 1280×720 and 640×480, matching each record to the actual stream.
Use the read-only API unless file export is approved, and never substitute 720p calibration for other resolutions.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`XvSensorCalibrationDump.DumpRGBCalibration → API.readRGBCalibration`　[XvSensorCalibrationDump.cs L114](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/XvSensorCalibrationDump.cs#L114)

<a name="test-19-2"></a>

### 19.2　Check the depth camera calibration

```text
Use G2 First Run for 19.2 only.
Check the depth camera calibration.
Read the depth calibration and compare the model, intrinsics and extrinsics with the actual stream dimensions.
Get permission before using the sample that automatically writes a calibration file.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`XvSensorCalibrationDump.DumpTofCalibration → API.readToFCalibration`　[XvSensorCalibrationDump.cs L130](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/XvSensorCalibrationDump.cs#L130)

<a name="test-19-3"></a>

### 19.3　List the calibration model for each fisheye camera

```text
Use G2 First Run for 19.3 only.
List the calibration model for each fisheye camera.
Inspect fisheye calibration and IMU time offset without exporting.
Two fixed slots do not establish extra channels.
TryReadSeucm is absent here.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Conditional**　Check availability first　`XvSensorCalibrationDump.DumpStereoCalibration → API.readStereoFisheyesCalibration`　[XvSensorCalibrationDump.cs L145](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/XvSensorCalibrationDump.cs#L145)

<a name="test-19-4"></a>

### 19.4　Check calibration for the left and right displays

```text
Use G2 First Run for 19.4 only.
Check calibration for the left and right displays.
Read the single-display calibration and both stereo records.
Verify channel assignments and valid values without changing device calibration.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Low-level**　Low-level reference, verify the contract first　`API.readDisplayCalibration / API.readStereoDisplayCalibration`　[API.cs L681](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L681)

<a name="test-20-1"></a>

### 20.1　Check for paired export support

```text
Use G2 First Run for 20.1 only.
Check for paired export support.
Check for RgbdCapturePanel and report that this SDK snapshot lacks the built-in three-file export.
The depth callback supplies a colorized preview, so offer a separate raw floating-point depth and RGB exporter only with permission.
Inspect support only.
No device writes.
```

**Missing entry**　Missing managed workflow　`RgbdCapturePanel · rgb.png + depth.f32 + metadata.json`　[Related source only · XvTofCamera.cs L138](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Viewer/Scripts/Base/XvTofCamera.cs#L138)

<a name="test-20-2"></a>

### 20.2　Check for nearest-frame RGB and depth pairing

```text
Use G2 First Run for 20.2 only.
Check for nearest-frame RGB and depth pairing.
Report that this snapshot has pose queries but no RgbdCapturePanel or built-in nearest-frame pairing.
Test a separate pairing method only with a shared clock, treating 80 ms as a test tolerance with no claim of hardware synchronization.
Inspect support only.
No device writes.
```

**Missing entry**　Missing managed workflow　`RgbdCapturePanel · RGB ↔ depth Δt`　[Related source only · API.cs L355](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L355)

[All checks](../README.md)　·　**English** · [日本語](../ja/04-depth.md) · [简体中文](../zh/04-depth.md)
