[All checks](../README.md)　·　**English** · [日本語](../ja/09-system.md) · [简体中文](../zh/09-system.md)

# System, connectivity and builds

Open a local session with the English skill. Copy one prompt at a time. Source links are for review. X IDs extend the numbered skill cards.

Confirm the SDK revision and permissions. Use a test copy. Ask before installation, capture, writes, network access or setting changes. Release owned resources and restore settings. Without hardware, report the call path and pending checks only.

[48.1](#test-48-1) · [48.2](#test-48-2) · [49.1](#test-49-1) · [49.2](#test-49-2) · [50.1](#test-50-1) · [50.2](#test-50-2) · [51.1](#test-51-1) · [51.2](#test-51-2) · [X15](#test-x15) · [X16](#test-x16) · [57.1](#test-57-1) · [59.2](#test-59-2)

<a name="test-48-1"></a>

### 48.1　Adjust brightness one step and restore it

```text
Use G2 First Run for 48.1 only.
Adjust brightness one step and restore it.
Ask the wearer to confirm the starting brightness, then with permission change one step within levels 1–9 and restore it.
GetBrightnessLevel returns a cached value, so ask the wearer to verify both changes.
Avoid the settings demo that writes IPD at startup.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Managed API**　Call path　`SingrayG2Manager.SetDisplayBrightness / XvSystemSettingManager.GetBrightnessLevel`　[SingrayG2Manager.cs L171](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L171)

<a name="test-48-2"></a>

### 48.2　Try a system volume adjustment

```text
Use G2 First Run for 48.2 only.
Try a system volume adjustment.
Read current and maximum volume independently, then with permission change one step, read it back and restore the original setting.
The Editor always returns zero, so verify mute status only on hardware.
Avoid the settings demo that writes IPD at startup.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Managed API**　Call path　`XvSystemSettingManager.GetVolumeCurrent → GetVolumeMax → AdjustVolume`　[XvSystemSettingManager.cs L102](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SystemSetting/XvSystemSettingManager.cs#L102)

<a name="test-49-1"></a>

### 49.1　Inspect IPD without writing

```text
Use G2 First Run for 49.1 only.
Inspect IPD without writing.
Read GetIPD only.
Avoid the SystemSetting demo which writes IPD at startup.
Report the value and whether IPDState exists separately.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Conditional**　Check availability first　`XvSystemSettingManager.GetIPD`　[XvSystemSettingManager.cs L66](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SystemSetting/XvSystemSettingManager.cs#L66)

<a name="test-49-2"></a>

### 49.2　Trace the IPD path

```text
Use G2 First Run for 49.2 only.
Trace the IPD path.
Trace SetIPD to updateCalibra in source only.
Distinguish request, readback and wearer observations.
Do not change IPD or calibration.
Inspect support only.
No device writes.
```

**Managed API**　Call path　`XvSystemSettingManager.SetIPD → XvXRAndroidDevice.updateCalibra → XvXRManager.SDK.GetDevice().setFedDis`　[XvSystemSettingManager.cs L53](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SystemSetting/XvSystemSettingManager.cs#L53)

<a name="test-50-1"></a>

### 50.1　Check lens tint level support

```text
Use G2 First Run for 50.1 only.
Check lens tint level support.
Check the installed C# layer for SetElectrochromicLevel or AdjustElectrochromicLevel.
When absent mark the missing interface.
Do not change display brightness or assume any levels.
Inspect support only.
No device writes.
```

**Missing entry**　Missing managed workflow　`SetElectrochromicLevel / AdjustElectrochromicLevel`　[Related source only · XvSystemSettingManager.cs L30](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SystemSetting/XvSystemSettingManager.cs#L30)

<a name="test-50-2"></a>

### 50.2　Check transmittance prerequisites

```text
Use G2 First Run for 50.2 only.
Check transmittance prerequisites.
Check availability only.
The native symbol xslam_set_hms_electrochromic_level lacks a matching C# declaration.
Never guess its signature or change brightness.
Explain a future meter test under fixed lighting.
Inspect support only.
No device writes.
```

**Missing entry**　Missing managed workflow　`xslam_set_hms_electrochromic_level`　[Related source only · API.cs L975](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L975)

<a name="test-51-1"></a>

### 51.1　Show the startup mode and compute box channel

```text
Use G2 First Run for 51.1 only.
Show the startup mode and compute box channel.
Read the boot mode and compute-box channel, preserving the raw return values.
Leave boot settings unchanged unless the enum meanings, permissions and recovery plan are confirmed.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Low-level**　Low-level reference, verify the contract first　`API.xslam_get_start_mode → API.xslam_get_box_channel`　[API.cs L961](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L961)

<a name="test-51-2"></a>

### 51.2　Record the test device and software versions

```text
Use G2 First Run for 51.2 only.
Record the test device and software versions.
Read firmware using the sample's 512-byte buffer approach, avoiding the sample startup that prints a full serial number and treating xslam_read_version as a legacy interface.
Report SDK snapshot, app and firmware versions separately under a local device alias.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Conditional**　Check availability first　`XvEyeInit.DeviceVersion → API.xslam_read_device_version`　[XvEyeInit.cs L152](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/EyeTrackingNew/Scripts/XvEyeInit.cs#L152)

<a name="test-x15"></a>

### X15　Wi-Fi scope

```text
Use G2 First Run for X15 only.
Wi-Fi scope.
Check delivery scope and the read-only state entry only.
Do not connect, scan or enter credentials.
Inspect support only.
No device writes.
```

**Conditional**　Check availability first　`AndroidConnection.getWifiState`　[WifiControlDemo.cs L80](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Wifi/Scripts/WifiControlDemo.cs#L80)

<a name="test-x16"></a>

### X16　Bluetooth scope

```text
Use G2 First Run for X16 only.
Bluetooth scope.
Inspect the delivery notes and the read-only state entry.
Do not enumerate, pair or modify devices.
Inspect support only.
No device writes.
```

**Conditional**　Check availability first　`AndroidConnection.IsTurnOnBluetooth`　[BluetoothDemo.cs L83](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Bluetooth/Scripts/BluetoothDemo.cs#L83)

<a name="test-57-1"></a>

### 57.1　Which sample opens first

```text
Use G2 First Run for 57.1 only.
Which sample opens first.
Compare EditorBuildSettings with the actual entry scene for this build, which defaults to Viewer.
To test the Hub, select SDKSamples.unity explicitly and check all 14 module IDs against their prefabs.
Inspect support only.
No device writes.
```

**Tooling**　Call path　`SdkSamplesHubController.LoadSample → SwitchSample → ReturnHome`　[SdkSamplesHubController.cs L80](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SDKSampleHub/Scripts/SdkSamplesHubController.cs#L80)

<a name="test-59-2"></a>

### 59.2　Build Fireworks in a clean copy

```text
Use G2 First Run for 59.2 only.
Build Fireworks in a clean copy.
Use the skill’s first_run.py workflow for qualify fireworks.
Report tool and SDK versions, APK path, the seven checks and receipts.
Do not install on a device.
Separate build and device results.
```

**Tooling**　Call path　`G2 First Run → qualify fireworks → BuildPipeline.BuildPlayer`　[first_run.py L236](../../skills/g2-first-run-en/scripts/first_run.py#L236)

[All checks](../README.md)　·　**English** · [日本語](../ja/09-system.md) · [简体中文](../zh/09-system.md)
