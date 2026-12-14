[所有验证项](../README.zh-CN.md)　·　[English](../en/09-system.md) · [日本語](../ja/09-system.md) · **简体中文**

# 系统、连接与构建

打开已装中文版 Skill 的本地会话。每次只复制一个文本框，框下的源码链接供工程师复查。数字沿用 Skill 测试卡，X 是本目录扩展编号。

先核对当前 SDK 版本和权限。只使用测试副本，不自动安装或覆盖应用。采集、写入、联网和修改配置前征得同意。测完撤订、停止自己启动的服务并恢复设置。无设备时只返回调用路径和待测项。

[48.1](#test-48-1) · [48.2](#test-48-2) · [49.1](#test-49-1) · [49.2](#test-49-2) · [50.1](#test-50-1) · [50.2](#test-50-2) · [51.1](#test-51-1) · [51.2](#test-51-2) · [X15](#test-x15) · [X16](#test-x16) · [57.1](#test-57-1) · [59.2](#test-59-2)

<a name="test-48-1"></a>

### 48.1　轻调一档亮度再恢复

```text
用 G2 First Run 单测 48.1「轻调一档亮度再恢复」。
门面限制为 1–9，GetBrightnessLevel 仅返回缓存。
请佩戴者先确认原始值，获准后调整一档并恢复，拒绝将缓存当作实测亮度。
不要打开会自动回写瞳距的设置示例。
先确认授权及恢复方案，未授权只给方案。
```

**上层接口**　调用线索　`SingrayG2Manager.SetDisplayBrightness / XvSystemSettingManager.GetBrightnessLevel`　[SingrayG2Manager.cs L171](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L171)

<a name="test-48-2"></a>

### 48.2　试调系统音量

```text
用 G2 First Run 单测 48.2「试调系统音量」。
独立读取当前音量和上限，授权后调一档并读回、恢复。
Editor 路径固定返回 0，不代表真机静音。
不要打开会自动回写瞳距的设置示例。
先确认授权及恢复方案，未授权只给方案。
```

**上层接口**　调用线索　`XvSystemSettingManager.GetVolumeCurrent → GetVolumeMax → AdjustVolume`　[XvSystemSettingManager.cs L102](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SystemSetting/XvSystemSettingManager.cs#L102)

<a name="test-49-1"></a>

### 49.1　只读检查瞳距

```text
用 G2 First Run 单测 49.1「只读检查瞳距」。
只读 GetIPD。
不要进入启动时回写 IPD 的 SystemSetting 示例，分开报告读数和 IPDState 是否存在。
先确认权限。
无设备时只核对调用并标待实机。
```

**有条件**　先核对条件　`XvSystemSettingManager.GetIPD`　[XvSystemSettingManager.cs L66](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SystemSetting/XvSystemSettingManager.cs#L66)

<a name="test-49-2"></a>

### 49.2　追踪瞳距调用链

```text
用 G2 First Run 单测 49.2「追踪瞳距调用链」。
只读追踪 SetIPD 到 updateCalibra 的实际路径，说明如何分辨请求、读回和佩戴观察。
不要改变校准或瞳距。
只核对支持范围，不写入设备。
```

**上层接口**　调用线索　`XvSystemSettingManager.SetIPD → XvXRAndroidDevice.updateCalibra → XvXRManager.SDK.GetDevice().setFedDis`　[XvSystemSettingManager.cs L53](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SystemSetting/XvSystemSettingManager.cs#L53)

<a name="test-50-1"></a>

### 50.1　镜片变色档位支持检查

```text
用 G2 First Run 单测 50.1「镜片变色档位支持检查」。
核对当前 C# 版本是否提供 SetElectrochromicLevel 或 AdjustElectrochromicLevel。
缺少时列为接口缺口，不能替换成屏幕亮度或假定档位。
只核对支持范围，不写入设备。
```

**缺入口**　此版缺少的完整入口　`SetElectrochromicLevel / AdjustElectrochromicLevel`　[相邻实现，不能替代 · XvSystemSettingManager.cs L30](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SystemSetting/XvSystemSettingManager.cs#L30)

<a name="test-50-2"></a>

### 50.2　透过率测试前置检查

```text
用 G2 First Run 单测 50.2「透过率测试前置检查」。
只查接口。
底层导出 xslam_set_hms_electrochromic_level，但此版无对应 C# 声明，不猜签名，不改亮度。
说明取得正式接口后如何用仪表做同光照对照。
只核对支持范围，不写入设备。
```

**缺入口**　此版缺少的完整入口　`xslam_set_hms_electrochromic_level`　[相邻实现，不能替代 · API.cs L975](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L975)

<a name="test-51-1"></a>

### 51.1　看启动模式和计算盒通道

```text
用 G2 First Run 单测 51.1「看启动模式和计算盒通道」。
只读启动模式和计算盒通道，保留原始返回值。
未确认枚举含义、权限和恢复方案时不设置启动模式。
先确认权限。
无设备时只核对调用并标待实机。
```

**底层入口**　底层定位，先核对契约　`API.xslam_get_start_mode → API.xslam_get_box_channel`　[API.cs L961](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L961)

<a name="test-51-2"></a>

### 51.2　记录测试机与软件版本

```text
用 G2 First Run 单测 51.2「记录测试机与软件版本」。
示例以 512 字节缓冲读取固件，API.xslam_read_version 属旧版兼容接口。
SDK 快照、应用及设备版本分列，用本地代号替代序列号，勿启动会打印完整序列号的示例。
先确认权限。
无设备时只核对调用并标待实机。
```

**有条件**　先核对条件　`XvEyeInit.DeviceVersion → API.xslam_read_device_version`　[XvEyeInit.cs L152](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/EyeTrackingNew/Scripts/XvEyeInit.cs#L152)

<a name="test-x15"></a>

### X15　Wi-Fi 交付范围

```text
用 G2 First Run 单测 X15「Wi-Fi 交付范围」。
只核对是否属于客户交付以及只读开关接口，不连接、不扫描、不输入密码。
只核对支持范围，不写入设备。
```

**有条件**　先核对条件　`AndroidConnection.getWifiState`　[WifiControlDemo.cs L80](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Wifi/Scripts/WifiControlDemo.cs#L80)

<a name="test-x16"></a>

### X16　蓝牙交付范围

```text
用 G2 First Run 单测 X16「蓝牙交付范围」。
只核对交付说明与只读状态入口，不枚举、配对或更改设备。
只核对支持范围，不写入设备。
```

**有条件**　先核对条件　`AndroidConnection.IsTurnOnBluetooth`　[BluetoothDemo.cs L83](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Bluetooth/Scripts/BluetoothDemo.cs#L83)

<a name="test-57-1"></a>

### 57.1　检查我打开了哪个示例入口

```text
用 G2 First Run 单测 57.1「检查我打开了哪个示例入口」。
先查 EditorBuildSettings 与本轮构建实际场景，默认是 Viewer。
Hub 需显式选 SDKSamples.unity，再核 14 个模块 ID 与对应预制体。
只核对支持范围，不写入设备。
```

**工具链**　调用线索　`SdkSamplesHubController.LoadSample → SwitchSample → ReturnHome`　[SdkSamplesHubController.cs L80](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SDKSampleHub/Scripts/SdkSamplesHubController.cs#L80)

<a name="test-59-2"></a>

### 59.2　从干净副本编译烟花

```text
用 G2 First Run 单测 59.2「从干净副本编译烟花」。
用 Skill 的 first_run.py 中 qualify fireworks 流程验收默认烟花。
记录工具和 SDK 版本、APK 路径与七项检查，保留回执。
不要安装到设备。
编译和设备运行分别报告。
```

**工具链**　调用线索　`G2 First Run → qualify fireworks → BuildPipeline.BuildPlayer`　[first_run.py L236](../../skills/g2-first-run-zh/scripts/first_run.py#L236)

[所有验证项](../README.zh-CN.md)　·　[English](../en/09-system.md) · [日本語](../ja/09-system.md) · **简体中文**
