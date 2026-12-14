[所有验证项](../README.zh-CN.md)　·　[English](../en/04-depth.md) · [日本語](../ja/04-depth.md) · **简体中文**

# 深度、点云、RGBD 与标定

打开已装中文版 Skill 的本地会话。每次只复制一个文本框，框下的源码链接供工程师复查。数字沿用 Skill 测试卡，X 是本目录扩展编号。

先核对当前 SDK 版本和权限。只使用测试副本，不自动安装或覆盖应用。采集、写入、联网和修改配置前征得同意。测完撤订、停止自己启动的服务并恢复设置。无设备时只返回调用路径和待测项。

[14.1](#test-14-1) · [14.2](#test-14-2) · [14.3](#test-14-3) · [14.4](#test-14-4) · [15.1](#test-15-1) · [15.2](#test-15-2) · [16.1](#test-16-1) · [X08](#test-x08) · [X09](#test-x09) · [19.1](#test-19-1) · [19.2](#test-19-2) · [19.3](#test-19-3) · [19.4](#test-19-4) · [20.1](#test-20-1) · [20.2](#test-20-2)

<a name="test-14-1"></a>

### 14.1　看墙面距离和深度图是否一致

```text
用 G2 First Run 单测 14.1「看墙面距离和深度图是否一致」。
在应用副本内部按读前读后尺寸和时间戳一致的原始浮点深度计算中心区域中位数，确认单位后再与实测比较，不能从伪彩纹理反推。
先确认权限。
无设备时只核对调用并标待实机。
```

**底层入口**　底层定位，先核对契约　`XvTofCamera.Update → XvTofNative.ReadDepth → API.xv_get_tof_image_depth`　[XvTofCamera.cs L138](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Viewer/Scripts/Base/XvTofCamera.cs#L138)

<a name="test-14-2"></a>

### 14.2　看红外图，比较伽马开关

```text
用 G2 First Run 单测 14.2「看红外图，比较伽马开关」。
同一环境停流后切换 enableInfraredGamma，再开红外流并比较有效新帧的亮度分布。
先确认权限。
无设备时只核对调用并标待实机。
```

**上层接口**　调用线索　`ConfigureTof → StartSensor(TofInfrared) → StopSensor(TofInfrared)`　[XvTofManager.cs L148](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Viewer/Scripts/Base/Manager/XvTofManager.cs#L148)

<a name="test-14-3"></a>

### 14.3　试两档深度分辨率

```text
用 G2 First Run 单测 14.3「试两档深度分辨率」。
更换 SingrayG2TofSettings.resolution 后重开流核对实收尺寸与新帧率，xslam_tof_set_steam_mode 仅选择流类型。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`SingrayG2Manager.ConfigureTof → StartSensor(TofDepth) → StopSensor(TofDepth)`　[SingrayG2ValidationController.cs L420](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SingrayG2Validation/Scripts/SingrayG2ValidationController.cs#L420)

<a name="test-14-4"></a>

### 14.4　ToF 曝光条件

```text
用 G2 First Run 单测 14.4「ToF 曝光条件」。
四参数重载会重启流，获准且可恢复时才测试，记录返回值与新帧时间戳及长度，xv_get_tof_info 不含幅值。
先确认授权及恢复方案，未授权只给方案。
```

**有条件**　先核对条件　`XvCameraManager.SetTofExposure → API.xslam_tof_set_exposure`　[XvCameraManager.cs L732](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Viewer/Scripts/XvCameraManager.cs#L732)

<a name="test-15-1"></a>

### 15.1　显示点云并统计有效点数

```text
用 G2 First Run 单测 15.1「显示点云并统计有效点数」。
只在返回成功时统计非空数组中的有限有效点，数组长度不等于有效点数，模拟时另停本次开启的深度流。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`SingrayG2Manager.StartTofPointCloud → TryGetTofPointCloud → StopTofPointCloud`　[SingrayG2ValidationController.cs L120](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SingrayG2Validation/Scripts/SingrayG2ValidationController.cs#L120)

<a name="test-15-2"></a>

### 15.2　检查点云尺度和轴向

```text
用 G2 First Run 单测 15.2「检查点云尺度和轴向」。
用已知距离及左右移动测试物验尺度和方向，原始注释注明该接口已变换坐标，不得再次翻转。
先确认权限。
无设备时只核对调用并标待实机。
```

**上层接口**　调用线索　`XvCameraManager.GetPointCloudData → API.xslam_get_cloud_data_ex`　[XvCameraManager.cs L663](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Viewer/Scripts/XvCameraManager.cs#L663)

<a name="test-16-1"></a>

### 16.1　点 RGB 画面中心，在三维空间标记

```text
用 G2 First Run 单测 16.1「点 RGB 画面中心，在三维空间标记」。
等到有效 RGB 帧再用实际像素查询，失败时隐藏标记，亦可用 SingrayG2Manager.TryGetRgbPixelWorldPosition，模拟固定深度 1.5 米。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`SingrayG2Manager.StartRgbd → TryGetRgbPixelWorldPosition → StopRgbd`　[XvRgbdDemo.cs L156](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Rgbd/Scripts/XvRgbdDemo.cs#L156)

<a name="test-x08"></a>

### X08　一次查多个 RGBD 像素

```text
用 G2 First Run 单测 X08「一次查多个 RGBD 像素」。
选择同一帧内三个点，逐点核 isValid 和三维位置，失败点不沿用旧值。
先确认权限。
无设备时只核对调用并标待实机。
```

**上层接口**　调用线索　`StartRgbPose → GetRgbPixelPoseList → StopRgbPose`　[XvRgbdManager.cs L115](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Rgbd/Scripts/XvRgbdManager.cs#L115)

<a name="test-x09"></a>

### X09　红外坐标转世界坐标

```text
用 G2 First Run 单测 X09「红外坐标转世界坐标」。
检查实际图像和点阵尺寸，用中心与边缘验证索引和映射。
拒绝越界，不照抄固定分辨率。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`IRToWorldDemo.GetWorldPosition`　[IRToWorldDemo.cs L110](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/IRToWorld/Scripts/IRToWorldDemo.cs#L110)

<a name="test-19-1"></a>

### 19.1　比较两种 RGB 分辨率的内参

```text
用 G2 First Run 单测 19.1「比较两种 RGB 分辨率的内参」。
样例会写文件，未获授权就只读 API，按 1080p、720p 或 640×480 对应记录比较内参，其他尺寸不得默认沿用 720p。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`XvSensorCalibrationDump.DumpRGBCalibration → API.readRGBCalibration`　[XvSensorCalibrationDump.cs L114](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/XvSensorCalibrationDump.cs#L114)

<a name="test-19-2"></a>

### 19.2　核一下深度相机的标定

```text
用 G2 First Run 单测 19.2「核一下深度相机的标定」。
只读对照深度流实收尺寸、模型、内外参，示例自动保存标定文件须预先获准。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`XvSensorCalibrationDump.DumpTofCalibration → API.readToFCalibration`　[XvSensorCalibrationDump.cs L130](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/XvSensorCalibrationDump.cs#L130)

<a name="test-19-3"></a>

### 19.3　列出每个鱼眼的标定模型

```text
用 G2 First Run 单测 19.3「列出每个鱼眼的标定模型」。
只读核对鱼眼标定和 IMU 时差。
此版缺 TryReadSeucm，两个固定槽不能证明额外通道可用。
不要运行自动导出。
先确认权限。
无设备时只核对调用并标待实机。
```

**有条件**　先核对条件　`XvSensorCalibrationDump.DumpStereoCalibration → API.readStereoFisheyesCalibration`　[XvSensorCalibrationDump.cs L145](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/XvSensorCalibrationDump.cs#L145)

<a name="test-19-4"></a>

### 19.4　检查左右显示标定

```text
用 G2 First Run 单测 19.4「检查左右显示标定」。
分别读取单组和双目标定，双目接口返回两组记录，核对通道对应关系和有效性，不改设备标定。
先确认权限。
无设备时只核对调用并标待实机。
```

**底层入口**　底层定位，先核对契约　`API.readDisplayCalibration / API.readStereoDisplayCalibration`　[API.cs L681](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L681)

<a name="test-20-1"></a>

### 20.1　检查有无成对导出功能

```text
用 G2 First Run 单测 20.1「检查有无成对导出功能」。
未找到 RgbdCapturePanel，深度流回调已转为伪彩，获准后可另写原始浮点帧和 RGB 导出，不得声称 SDK 自带三文件导出。
只核对支持范围，不写入设备。
```

**缺入口**　此版缺少的完整入口　`RgbdCapturePanel · rgb.png + depth.f32 + metadata.json`　[相邻实现，不能替代 · XvTofCamera.cs L138](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Viewer/Scripts/Base/XvTofCamera.cs#L138)

<a name="test-20-2"></a>

### 20.2　检查有无 RGB 和深度最近帧配对

```text
用 G2 First Run 单测 20.2「检查有无 RGB 和深度最近帧配对」。
未找到 RgbdCapturePanel 或现成最近帧配对，只有位姿查询等基础能力，80 毫秒是自定义容差，需同钟域才能另行验证。
只核对支持范围，不写入设备。
```

**缺入口**　此版缺少的完整入口　`RgbdCapturePanel · RGB ↔ depth Δt`　[相邻实现，不能替代 · API.cs L355](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L355)

[所有验证项](../README.zh-CN.md)　·　[English](../en/04-depth.md) · [日本語](../ja/04-depth.md) · **简体中文**
