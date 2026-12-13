[简体中文](Verification.zh-CN.md) · [日本語](Verification.ja.md) · **English**

[All checks](README.md)

# G2 Native SDK · Choosing and checking an API

**Baseline**　Public development snapshot 4.2.0.2, Unity 2022.3.62f3, Android ARM64 / IL2CPP. Check the customer's installed revision first. The 100 tasks can share APIs. Some native functions lack customer-facing bindings.

## Call order

1. Reuse the XR host. Obtain `SingrayG2Manager.Instance` on the Unity main thread. Record `ActiveRuntimeMode` and `IsSdkReady`. Auto resolves to simulation in the Editor. On Android this revision's `XvDeviceManager.init()` stops streams. Do not use it to initialize again.
2. Prefer the product API for cameras, point clouds, RGBD, IMU, device events and display brightness. Configure and subscribe before starting. Wait separately for readiness and the first valid result. Track fresh timestamps, duplicates, invalid results and timeouts. Unsubscribe and stop only owned streams.
3. For spatial features, tags, gestures and media, preserve the corresponding scene and serialized references in `Singray.Foundation`. For physical keys use `Singray.InputSystem.SingrayKeyInput`. Avoid starting a service twice.
4. For low-level bindings verify `API.cs`, the specified ARM64 library, buffers, units and ownership. Stop if the contract is unknown. Arrows locate implementations and typical flow. Internal methods are not necessarily public app APIs.

[Native SDK 11cbcce](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/tree/11cbcce4405872be2e48a6ee26ab88ba3765ba40) · [API Reference](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Docs/API-Reference.md) · [SingrayG2Manager](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L40) · [XvDeviceManager](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/XR/XvXRScripts/Engine/XvDeviceManager.cs#L223) · [API.cs](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L247) · [Delivery](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Docs/Delivery/README.md#L27)

**45** Sample · **15** Managed API · **21** Low-level · **11** Conditional · **4** Missing entry · **4** Tooling

A sample supplies a starting point and may need instrumentation. Conditional entries have version, hardware, permission or coverage limits. A missing entry means the complete requested path was not found. Hardware support may differ.

## Start from the official Hub

The enabled default is Viewer. Explicitly choose SDKSamples for the Hub. These 14 module IDs map to related checks. Some measurements need an isolated copy.

[EditorBuildSettings](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/ProjectSettings/EditorBuildSettings.asset#L8) · [SDKSamples](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SDKSampleHub/Scenes/SDKSamples.unity#L8242) · [LoadSample](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SDKSampleHub/Scripts/SdkSamplesHubController.cs#L80)

| Hub ID | Related tasks |
|---|---|
| Viewer | [07.1](en/03-camera.md#test-07-1) · [X18](en/03-camera.md#test-x18) · [10.1](en/03-camera.md#test-10-1) |
| Rgbd | [16.1](en/04-depth.md#test-16-1) · [X08](en/04-depth.md#test-x08) |
| TofPointCloud | [15.1](en/04-depth.md#test-15-1) · [15.2](en/04-depth.md#test-15-2) |
| MRVideoCapture | [41.1](en/08-media.md#test-41-1) · [41.2](en/08-media.md#test-41-2) |
| PlaneDetection | [X10](en/05-space.md#test-x10) |
| SpatialMap | [25.1](en/05-space.md#test-25-1) · [25.2](en/05-space.md#test-25-2) · [25.3](en/05-space.md#test-25-3) |
| SpatialMesh | [23.1](en/05-space.md#test-23-1) · [23.2](en/05-space.md#test-23-2) |
| TagRecognizer | [26.1](en/06-tags.md#test-26-1) · [26.2](en/06-tags.md#test-26-2) · [27.1](en/06-tags.md#test-27-1) |
| Keyboard | [40.1](en/07-interaction.md#test-40-1) |
| StaticGesture | [35.1](en/07-interaction.md#test-35-1) |
| MRTK2 | [37.1](en/07-interaction.md#test-37-1) · [37.2](en/07-interaction.md#test-37-2) · [37.3](en/07-interaction.md#test-37-3) |
| MediaRecorder | [42.1](en/08-media.md#test-42-1) · [42.2](en/08-media.md#test-42-2) · [42.3](en/08-media.md#test-42-3) |
| RTSPStreamer | [43.1](en/08-media.md#test-43-1) · [43.2](en/08-media.md#test-43-2) |
| SystemSetting | [48.1](en/09-system.md#test-48-1) · [48.2](en/09-system.md#test-48-2) · [49.1](en/09-system.md#test-49-1) |

**SystemSetting is an index entry only.** Avoid launching it for read-only checks. Disable automatic capture in the eye-image prefab copy and obtain separate consent before enabling it.

## Cases that need care

- 20.1 and 20.2 lack the built-in raw pair export and nearest-frame panel. 50.1 and 50.2 lack the managed tint interface. A native export gives no permission to guess a signature or substitute brightness.
- For 30.1 use the available AprilTagPlacement sample, `SetTagCentimeters` and `ActualSize`. For X10 the exact name is `StartPlaneDetction`. Prefer the pinned source over older guidance.
- The settings demo writes IPD on startup. Use isolated reads for brightness and volume. Starting or loading maps affects tracking. Keep Wi-Fi and Bluetooth to scope checks per the delivery notes. Speech demo menu and build entries are disabled. Eye tracking needs hardware and consent. RTSP requires receiver-side decoding.
- Some recording and calibration demos write files. Avoid retaining images, eye data, audio, room maps or identifiers by default. Obtain approval for the target, collection and retention first.

## Checks performed

- 100 prompts per language were rehearsed in Codex in batches. With the skill text and four candidate routes, the final match was 100/100 per language. An additional open-response run used the skill, relevant test cards and source excerpts to check entry points, evidence and pending work. We clarified compute camera and eye image prompts and retested. Free-form status wording varies.
- Separate sessions checked Chinese IMU, English tag placement and Japanese tabletop detection against source. All three editions produced IMU, RGB and fireworks build plans on Windows. The IMU probe, RGB probe and an API call contract check passed C# compilation using Unity Android references. No APK was rebuilt in this round.
- The Android assembly's global `API` class has 162 interop declarations for 160 distinct library and symbol pairs. 157 matched direct ARM64 exports. The following three did not. Existing source paths are shown for comparison and must not be treated as equivalent signatures.

| No direct match | Current path |
|---|---|
| [xv_get_sony_tof_image](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L483) | `xv_get_tof_image_depth` |
| [xslam_stop_skeleton_with_cb](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L859) | `xslam_stop_slam_skeleton_with_cb` |
| [xv_rgb_device_get_rgba](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L1055) | `xslam_get_rgb_image_RGBA_Byte → xslam_get_rgb_image_RGBA` |

**Device validation is pending.** No G2 was connected. Service startup, sensor output, visible behavior, reliability and performance remain unverified. Record SDK, firmware, device alias, actual mode, test object, observation, cleanup and replay steps. Routing accuracy is separate from hardware acceptance.
