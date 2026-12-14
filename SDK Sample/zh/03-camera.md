[所有验证项](../README.zh-CN.md)　·　[English](../en/03-camera.md) · [日本語](../ja/03-camera.md) · **简体中文**

# 彩色相机与鱼眼

打开已装中文版 Skill 的本地会话。每次只复制一个文本框，框下的源码链接供工程师复查。数字沿用 Skill 测试卡，X 是本目录扩展编号。

先核对当前 SDK 版本和权限。只使用测试副本，不自动安装或覆盖应用。采集、写入、联网和修改配置前征得同意。测完撤订、停止自己启动的服务并恢复设置。无设备时只返回调用路径和待测项。

[X18](#test-x18) · [07.1](#test-07-1) · [07.2](#test-07-2) · [07.3](#test-07-3) · [08.1](#test-08-1) · [08.2](#test-08-2) · [09.1](#test-09-1) · [09.2](#test-09-2) · [X06](#test-x06) · [10.1](#test-10-1) · [10.2](#test-10-2) · [11.1](#test-11-1) · [X05](#test-x05)

<a name="test-x18"></a>

### X18　十秒彩色相机

```text
用 G2 First Run 单测 X18「十秒彩色相机」。
获准后用 Skill 自带 RGB 探针请求 1280×720、30 FPS，首帧后测 10 秒，报告实收尺寸、新帧数和最长间隔，不存图。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`G2RgbProbe → ConfigureRgb → CameraFrameArrived → StartSensor → StopSensor`　[SingrayG2Manager.cs L157](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L157) · [G2RgbProbe](../../skills/g2-first-run-zh/assets/G2RgbProbe.cs)

<a name="test-07-1"></a>

### 07.1　开关彩色画面两次

```text
用 G2 First Run 单测 07.1「开关彩色画面两次」。
订阅后开流两轮，逐轮记首帧与停止后的新时间戳，再撤订，不能用预览残帧判定仍在采集。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`SingrayG2Manager.CameraFrameArrived → StartSensor(Rgb) → StopSensor(Rgb)`　[SingrayG2ValidationController.cs L310](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SingrayG2Validation/Scripts/SingrayG2ValidationController.cs#L310)

<a name="test-07-2"></a>

### 07.2　比较两种彩色画面的帧率

```text
用 G2 First Run 单测 07.2「比较两种彩色画面的帧率」。
每轮停流换分辨率，按递增时间戳统计同一窗口的新帧，样例显示的回调平均值不能替代去重帧率。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`ConfigureRgb → CameraFrameArrived → StartSensor(Rgb) → StopSensor(Rgb) × 2`　[SingrayG2ValidationController.cs L397](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SingrayG2Validation/Scripts/SingrayG2ValidationController.cs#L397)

<a name="test-07-3"></a>

### 07.3　显示这帧相机参数

```text
用 G2 First Run 单测 07.3「显示这帧相机参数」。
仅取 RGB 帧的实收尺寸、时间戳、位姿、内外参和畸变，未填充的字段及与当前分辨率不匹配的标定必须标明。
先确认权限。
无设备时只核对调用并标待实机。
```

**上层接口**　调用线索　`SingrayG2Manager.CameraFrameArrived → SingrayG2CameraFrame`　[SingrayG2Types.cs L79](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Types.cs#L79)

<a name="test-08-1"></a>

### 08.1　比较同一色卡的两种图像格式

```text
用 G2 First Run 单测 08.1「比较同一色卡的两种图像格式」。
SDK 注释指定 YUV 为 I420，先核对尺寸、容量与步幅，各自保留时间戳，只比较成功读取的同一色卡。
先确认权限。
无设备时只核对调用并标待实机。
```

**底层入口**　底层定位，先核对契约　`API.xslam_get_rgb_image_RGBA / API.xslam_get_rgb_image_YUV`　[API.cs L471](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L471)

<a name="test-08-2"></a>

### 08.2　用方向标检查图像翻转

```text
用 G2 First Run 单测 08.2「用方向标检查图像翻转」。
先固定来源，对照方向标判别翻转，另测来源切换时先确认设备支持和恢复方式，切换与翻转不可混作一项。
先确认授权及恢复方案，未授权只给方案。
```

**底层入口**　底层定位，先核对契约　`API.xslam_get_rgb_image_RGBA / API.xslam_get_rgb_image_RGBA_flip / API.xslam_set_rgb_source`　[API.cs L466](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L466)

<a name="test-09-1"></a>

### 09.1　试定焦模式

```text
用 G2 First Run 单测 09.1「试定焦模式」。
需支持该镜头且 SDK 就绪，样例忽略布尔返回值，另记录调用结果与切换后首帧和画面范围。
先确认授权及恢复方案，未授权只给方案。
```

**示例**　调用线索　`CameraDemo.setPrime → API.xslam_prime_lens`　[CameraDemo.cs L98](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/CameraDemo.cs#L98)

<a name="test-09-2"></a>

### 09.2　同一位置试变焦

```text
用 G2 First Run 单测 09.2「同一位置试变焦」。
同一机位比较切换前后实收分辨率、目标像素跨度和新帧，调用日志本身不代表镜头已切换。
先确认授权及恢复方案，未授权只给方案。
```

**示例**　调用线索　`CameraDemo.setZoom → API.xslam_zoom_lens`　[CameraDemo.cs L83](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/CameraDemo.cs#L83)

<a name="test-x06"></a>

### X06　彩色曝光

```text
用 G2 First Run 单测 X06「彩色曝光」。
有授权、有效参数表和可恢复原值才比较两档曝光的亮度，否则只列缺项。
先确认授权及恢复方案，未授权只给方案。
```

**底层入口**　底层定位，先核对契约　`API.xslam_rgb_set_exposure`　[API.cs L510](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L510)

<a name="test-10-1"></a>

### 10.1　同时看左右鱼眼是不是更新

```text
用 G2 First Run 单测 10.1「同时看左右鱼眼是不是更新」。
左右分别统计新时间戳并验证两路同时更新，停一路再看另一路，结束后清理两路订阅。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`CameraDemo.StartLeftStereoCamera / CameraDemo.StartRightStereoCamera`　[CameraDemo.cs L237](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/CameraDemo.cs#L237)

<a name="test-10-2"></a>

### 10.2　查设备还有哪些鱼眼通道

```text
用 G2 First Run 单测 10.2「查设备还有哪些鱼眼通道」。
示例在内部按标定数量检查索引 2 和 3，仅对可用通道等首帧，数量不足与超时要分开报告。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`CameraDemo.StartFisheyeCamera2 / CameraDemo.StartFisheyeCamera3 → XvStereoCamera.StartCapture`　[CameraDemo.cs L277](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/CameraDemo.cs#L277)

<a name="test-11-1"></a>

### 11.1　标出鱼眼画面里的特征点

```text
用 G2 First Run 单测 11.1「标出鱼眼画面里的特征点」。
先按最大点数准备 Vector2 数组，仅处理返回的有效数量，分别记录左右图内外的点数并对照纹理变化。
先确认权限。
无设备时只核对调用并标待实机。
```

**底层入口**　底层定位，先核对契约　`API.xslam_get_stereo_max_points → API.xslam_get_left_points / API.xslam_get_right_points`　[API.cs L415](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L415)

<a name="test-x05"></a>

### X05　计算盒相机

```text
用 G2 First Run 单测 X05「计算盒相机」。
先查 CameraDemo.StartWebCamera 与 ComputeCamera 的映射。
获准后核实实际镜头和首帧尺寸，StopWebCamera 后不留图。
不能按设备序号猜来源。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`CameraDemo.StartWebCamera → StopWebCamera / ComputeCamera`　[CameraDemo.cs L221](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/Viewer/Scripts/CameraDemo.cs#L221)

[所有验证项](../README.zh-CN.md)　·　[English](../en/03-camera.md) · [日本語](../ja/03-camera.md) · **简体中文**
