[所有验证项](../README.zh-CN.md)　·　[English](../en/06-tags.md) · [日本語](../ja/06-tags.md) · **简体中文**

# 标签与二维码

打开已装中文版 Skill 的本地会话。每次只复制一个文本框，框下的源码链接供工程师复查。数字沿用 Skill 测试卡，X 是本目录扩展编号。

先核对当前 SDK 版本和权限。只使用测试副本，不自动安装或覆盖应用。采集、写入、联网和修改配置前征得同意。测完撤订、停止自己启动的服务并恢复设置。无设备时只返回调用路径和待测项。

[26.1](#test-26-1) · [26.2](#test-26-2) · [26.3](#test-26-3) · [27.1](#test-27-1) · [29.1](#test-29-1) · [30.1](#test-30-1)

<a name="test-26-1"></a>

### 26.1　用彩色相机读一个已知 AprilTag

```text
用 G2 First Run 单测 26.1「用彩色相机读一个已知 AprilTag」。
该模式启动时指定 36h11，预设米制边长并订阅，核对已知 ID、姿态与首次识别延迟，再停止和撤订。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`OnDetectedAprilTagEvent → StartTagDetector(RecognizerMode.RGB_Apriltag) → StopTagDetector`　[XvTagRecognizerUIController.cs L47](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/TagRecognizer/Scripts/XvTagRecognizerUIController.cs#L47)

<a name="test-26-2"></a>

### 26.2　用鱼眼读同一个标签

```text
用 G2 First Run 单测 26.2「用鱼眼读同一个标签」。
先停彩色检测并订阅结果，用同一标签、尺寸和机位对比识别率及首次识别耗时。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`OnDetectedAprilTagEvent → StartTagDetector(RecognizerMode.FishEye_Apriltag) → StopTagDetector`　[XvTagRecognizerUIController.cs L48](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/TagRecognizer/Scripts/XvTagRecognizerUIController.cs#L48)

<a name="test-26-3"></a>

### 26.3　看标签遮挡再露出会怎样

```text
用 G2 First Run 单测 26.3「看标签遮挡再露出会怎样」。
按状态变化计首次发现、遮挡丢失和重现，过滤初始化、禁用及连续帧的重复事件。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`XvTagRecognizerBehavior.OnFoundEvent / OnLostEvent`　[XvTagRecognizerBehavior.cs L70](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/TagRecognizer/Scripts/XvTagRecognizerBehavior.cs#L70)

<a name="test-27-1"></a>

### 27.1　扫一张写着 G2-TEST 的二维码

```text
用 G2 First Run 单测 27.1「扫一张写着 G2-TEST 的二维码」。
按示例 UTF-8 解码并去掉终止字节后与 G2-TEST 全文比较，不能仅依赖子串匹配，也不执行内容。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`XvTagRecognizerManager.StartTagDetector(RecognizerMode.RGB_QRCode) → TagDetection.qrcode → StopTagDetector`　[XvTagRecognizerUIController.cs L49](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/TagRecognizer/Scripts/XvTagRecognizerUIController.cs#L49)

<a name="test-29-1"></a>

### 29.1　核对角点和重投影轮廓

```text
用 G2 First Run 单测 29.1「核对角点和重投影轮廓」。
用 36h11、ID 0、80 mm 的实物核对 Corner RMSE 像素值，这是独立的 RGB 检测与 PnP 拟合。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`RgbTagAlignmentDemo.StartDetection → StopDetection`　[RgbTagAlignmentDemo.cs L72](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/RgbTagAlignment/Scripts/RgbTagAlignmentDemo.cs#L72)

<a name="test-30-1"></a>

### 30.1　按实物标签尺寸放立方体

```text
用 G2 First Run 单测 30.1「按实物标签尺寸放立方体」。
优先用已有 AprilTagPlacement。
先停识别，按厘米设置边长，再以 1:1 比较实物和方块边缘，检查三种距离。
不要猜 SelectTagSize。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`AprilTagPlacementDemo.SetTagCentimeters → SetTargetId → ActualSize → StartRecognition → StopRecognition`　[AprilTagPlacementDemo.cs L108](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/AprilTagPlacement/Scripts/AprilTagPlacementDemo.cs#L108)

[所有验证项](../README.zh-CN.md)　·　[English](../en/06-tags.md) · [日本語](../ja/06-tags.md) · **简体中文**
