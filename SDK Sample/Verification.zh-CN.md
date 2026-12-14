[English](Verification.md) · [日本語](Verification.ja.md) · **简体中文**

[返回验证目录](README.zh-CN.md)

# G2 Native SDK · 如何选接口和判断结果

**基线**　公开开发快照 4.2.0.2，Unity 2022.3.62f3，Android ARM64 / IL2CPP。请以客户实际安装版本为准。这里的 100 项是用户任务，多个任务可共用一个接口；底层函数也可能没有面向客户的封装。

## 调用顺序

1. 使用已有 XR 主机。在 Unity 主线程取得 `SingrayG2Manager.Instance`，记录 `ActiveRuntimeMode` 与 `IsSdkReady`。Editor 的 Auto 走模拟，不能作为设备证据。此版 `XvDeviceManager.init()` 在 Android 会停流，不能用来重复初始化。
2. 相机、点云、RGBD、IMU、设备事件和显示亮度优先用产品接口。先配置和订阅，后启动。分别等待就绪和首份有效数据。统计新时间戳，重复、无效和超时分开记。结束撤订，只停止本次启动的流。
3. 地图、网格、平面、标签、手势、媒体等从 `Singray.Foundation` 同名样例进入，保留场景引用。物理按键用 `Singray.InputSystem.SingrayKeyInput`。有自动启动组件时，不再启动第二份。
4. 只有底层绑定时，先核对 `API.cs`、指定 ARM64 库、缓冲区、参数单位及资源归属。缺合同时只给阻断原因。箭头表示源码定位和典型次序，不能把私有方法当作应用可直接调用的公共 API。

[Native SDK 11cbcce](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/tree/11cbcce4405872be2e48a6ee26ab88ba3765ba40) · [API Reference](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Docs/API-Reference.md) · [SingrayG2Manager](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L40) · [XvDeviceManager](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/XR/XvXRScripts/Engine/XvDeviceManager.cs#L223) · [API.cs](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L247) · [Delivery](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Docs/Delivery/README.md#L27)

**45** 示例 · **15** 上层接口 · **21** 底层入口 · **11** 有条件 · **4** 缺入口 · **4** 工具链

“示例”表示有可参考的场景或示例实现，可能需要增加统计。“有条件”表示依赖版本、外设、许可或仅部分实现。“缺入口”指未找到所要求的完整流程，不能据此判断硬件一定不支持。

## 从官方 Hub 选择入口

工程默认启用 Viewer。进入 Hub 需要显式选择 SDKSamples 场景。下表按场景中 14 个模块 ID 对应到相关测试任务，有些测量需要单独的应用副本。

[EditorBuildSettings](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/ProjectSettings/EditorBuildSettings.asset#L8) · [SDKSamples](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SDKSampleHub/Scenes/SDKSamples.unity#L8242) · [LoadSample](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SDKSampleHub/Scripts/SdkSamplesHubController.cs#L80)

| Hub ID | 相关任务 |
|---|---|
| Viewer | [07.1](zh/03-camera.md#test-07-1) · [X18](zh/03-camera.md#test-x18) · [10.1](zh/03-camera.md#test-10-1) |
| Rgbd | [16.1](zh/04-depth.md#test-16-1) · [X08](zh/04-depth.md#test-x08) |
| TofPointCloud | [15.1](zh/04-depth.md#test-15-1) · [15.2](zh/04-depth.md#test-15-2) |
| MRVideoCapture | [41.1](zh/08-media.md#test-41-1) · [41.2](zh/08-media.md#test-41-2) |
| PlaneDetection | [X10](zh/05-space.md#test-x10) |
| SpatialMap | [25.1](zh/05-space.md#test-25-1) · [25.2](zh/05-space.md#test-25-2) · [25.3](zh/05-space.md#test-25-3) |
| SpatialMesh | [23.1](zh/05-space.md#test-23-1) · [23.2](zh/05-space.md#test-23-2) |
| TagRecognizer | [26.1](zh/06-tags.md#test-26-1) · [26.2](zh/06-tags.md#test-26-2) · [27.1](zh/06-tags.md#test-27-1) |
| Keyboard | [40.1](zh/07-interaction.md#test-40-1) |
| StaticGesture | [35.1](zh/07-interaction.md#test-35-1) |
| MRTK2 | [37.1](zh/07-interaction.md#test-37-1) · [37.2](zh/07-interaction.md#test-37-2) · [37.3](zh/07-interaction.md#test-37-3) |
| MediaRecorder | [42.1](zh/08-media.md#test-42-1) · [42.2](zh/08-media.md#test-42-2) · [42.3](zh/08-media.md#test-42-3) |
| RTSPStreamer | [43.1](zh/08-media.md#test-43-1) · [43.2](zh/08-media.md#test-43-2) |
| SystemSetting | [48.1](zh/09-system.md#test-48-1) · [48.2](zh/09-system.md#test-48-2) · [49.1](zh/09-system.md#test-49-1) |

**SystemSetting 仅作索引。** 只读测试不要打开该示例。启用眼图预制体前，在副本里关闭自动采集并取得单独同意。

## 需要特别处理的情况

- 20.1、20.2 缺少内置的原始帧成对导出和最近帧配对面板。50.1、50.2 缺少镜片变色的 C# 方法。即使找到原生导出，也不能猜签名或拿显示亮度代替。
- 30.1 已有 AprilTagPlacement。优先使用 `SetTagCentimeters` 和 `ActualSize`。X10 的平面检测方法拼作 `StartPlaneDetction`。这两处以此版源码为准。
- 系统设置示例启动会回写 IPD，读取亮度或音量时请使用独立副本。地图新建与加载会影响当前定位。Wi-Fi 和蓝牙按交付说明只作范围核对。语音示例的菜单和构建入口停用，眼动依赖设备与授权。RTSP 需要接收端真实解码。
- 标定导出和部分录音示例会写文件。默认不保存人像、眼图、音频、房间地图或设备标识。对测试目标、采集和保留范围获得明确同意后再操作。

## 本次做了哪些验证

- 三语各 100 段在 Codex 中按语言分批演练。给定 Skill 正文和四个候选调用路径，最终每种语言均匹配 100/100。另给出 Skill、相关测试卡和源码摘录做无选项演练，逐条核对入口、所需证据和待测状态。初轮发现计算盒相机、眼图回调等歧义，已补入口再测。自由回答的状态措辞会变化。
- 三个独立会话分别只读演练了中文 IMU、英文标签立方体、日文桌面平面。Windows 上核对了三个语言版本的 IMU、RGB 和烟花构建计划。IMU 和 RGB 探针、主要接口调用检查均通过 Unity Android 引用下的 C# 编译。本轮没有重新构建 APK。
- 当前 Android 程序集的全局 `API` 类有 162 条互操作声明，对应 160 个不同的库名与符号组合，157 个在指定 ARM64 库中直接命中。下表三条在指定库未直接命中，源码中另有现用路径。不能假定二者的签名或行为等价。

| 未直接匹配 | 现用路径 |
|---|---|
| [xv_get_sony_tof_image](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L483) | `xv_get_tof_image_depth` |
| [xslam_stop_skeleton_with_cb](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L859) | `xslam_stop_slam_skeleton_with_cb` |
| [xv_rgb_device_get_rgba](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L1055) | `xslam_get_rgb_image_RGBA_Byte → xslam_get_rgb_image_RGBA` |

**实机结果仍待补。** 这次没有接入 G2，未验证服务启动、传感器输出、佩戴效果、稳定性和性能。每次记录 SDK、固件、设备代号、实际模式、测试物、观察值、清理和复现步骤，不能把匹配率当设备通过率。
