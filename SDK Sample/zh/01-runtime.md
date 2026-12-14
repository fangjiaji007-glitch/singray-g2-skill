[所有验证项](../README.zh-CN.md)　·　[English](../en/01-runtime.md) · [日本語](../ja/01-runtime.md) · **简体中文**

# 启动、模式与双眼追踪

打开已装中文版 Skill 的本地会话。每次只复制一个文本框，框下的源码链接供工程师复查。数字沿用 Skill 测试卡，X 是本目录扩展编号。

先核对当前 SDK 版本和权限。只使用测试副本，不自动安装或覆盖应用。采集、写入、联网和修改配置前征得同意。测完撤订、停止自己启动的服务并恢复设置。无设备时只返回调用路径和待测项。

[X01](#test-x01) · [01.1](#test-01-1) · [X02](#test-x02) · [01.2](#test-01-2) · [02.1](#test-02-1) · [02.2](#test-02-2) · [03.1](#test-03-1) · [03.2](#test-03-2) · [03.3](#test-03-3) · [04.1](#test-04-1) · [05.1](#test-05-1) · [05.2](#test-05-2) · [05.3](#test-05-3)

<a name="test-x01"></a>

### X01　当前是真机还是模拟

```text
用 G2 First Run 单测 X01「当前是真机还是模拟」。
从实际运行的眼镜读取配置和生效模式，解释 Auto 的选择，不切换后端。
先确认权限。
无设备时只核对调用并标待实机。
```

**上层接口**　调用线索　`ConfiguredRuntimeMode → ActiveRuntimeMode / IsSimulation`　[SingrayG2Manager.cs L58](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L58)

<a name="test-01-1"></a>

### 01.1　告诉我眼镜几秒准备好

```text
用 G2 First Run 单测 01.1「告诉我眼镜几秒准备好」。
用现有 XR 主机，分开记录启动到就绪和第一份有效数据的耗时。
XvDeviceManager.init 会停流，不要调用它初始化。
先确认权限。
无设备时只核对调用并标待实机。
```

**上层接口**　调用线索　`SingrayG2Manager.Instance → ActiveRuntimeMode → IsSdkReady`　[SingrayG2Manager.cs L63](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L63)

<a name="test-x02"></a>

### X02　诊断开关

```text
用 G2 First Run 单测 X02「诊断开关」。
在测试眼镜上记录诊断开关原值，获准后短暂切换，核对一条脱敏日志并恢复。
先确认授权及恢复方案，未授权只给方案。
```

**上层接口**　调用线索　`DiagnosticsEnabled → SetDiagnosticsEnabled`　[SingrayG2Manager.cs L139](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L139)

<a name="test-01-2"></a>

### 01.2　查初始化入口

```text
用 G2 First Run 单测 01.2「查初始化入口」。
只读追踪实际初始化分支与组件掩码。
只有声明就报告未发现调用点，不打开设备或重复初始化。
只核对支持范围，不写入设备。
```

**底层入口**　底层定位，先核对契约　`API.xslam_init_with_fd / xslam_init_components_with_fd`　[API.cs L247](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L247)

<a name="test-02-1"></a>

### 02.1　检查左右眼看到的视角

```text
用 G2 First Run 单测 02.1「检查左右眼看到的视角」。
比较双眼位置与投影矩阵是否有效，另请佩戴者确认单一目标是否重影。
先确认权限。
无设备时只核对调用并标待实机。
```

**上层接口**　调用线索　`XvXRManager.SDK.EyePose / Projection`　[XvXRManager.cs L301](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/XR/XvXRScripts/Engine/XvXRManager.cs#L301)

<a name="test-02-2"></a>

### 02.2　回到原位看虚拟物体是否漂移

```text
用 G2 First Run 单测 02.2「回到原位看虚拟物体是否漂移」。
对准固定实物，原地转头再回到起点，记录虚拟方块偏移。
没有外部基准不宣称绝对精度。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`XvXRHeadTracking → XvXRManager.SDK.HeadPose`　[XvXRHeadTracking.cs L53](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/XR/XvXRScripts/Engine/XvXRHeadTracking.cs#L53)

<a name="test-03-1"></a>

### 03.1　数一下左右眼有多少次成对提交

```text
用 G2 First Run 单测 03.1「数一下左右眼有多少次成对提交」。
只观测 XR 主机已有提交，分别数双眼有效对和缺对。
提交数不等于屏幕刷新率。
先确认权限。
无设备时只核对调用并标待实机。
```

**底层入口**　底层定位，先核对契约　`SetCopyTextureIds → SubmitFrame`　[XvXRAndroidDevice.cs L484](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/XR/XvXRScripts/Engine/Devices/XvXRAndroidDevice.cs#L484)

<a name="test-03-2"></a>

### 03.2　看深度提交有没有启用

```text
用 G2 First Run 单测 03.2「看深度提交有没有启用」。
分开记录深度开关与双眼有效纹理，不改渲染链。
先确认权限。
无设备时只核对调用并标待实机。
```

**底层入口**　底层定位，先核对契约　`XvXRSdkConfig.UseDepth → SubmitFrame`　[XvXRAndroidDevice.cs L480](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/XR/XvXRScripts/Engine/Devices/XvXRAndroidDevice.cs#L480)

<a name="test-03-3"></a>

### 03.3　比较预测姿态和当前姿态

```text
用 G2 First Run 单测 03.3「比较预测姿态和当前姿态」。
同帧记录有效标记与两个时间戳，核对时序。
预测量不代表显示延迟。
先确认权限。
无设备时只核对调用并标待实机。
```

**底层入口**　底层定位，先核对契约　`getCurrentTwoPoseWithTimesResult`　[XvXRAndroidDevice.cs L143](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/XR/XvXRScripts/Engine/Devices/XvXRAndroidDevice.cs#L143)

<a name="test-04-1"></a>

### 04.1　在新的测试会话检查定位重置

```text
用 G2 First Run 单测 04.1「在新的测试会话检查定位重置」。
先说明对定位的影响。
仅获准且有独立测试会话时重置一次，量首次有效位姿等待时间，不清除既有地图。
先确认授权及恢复方案，未授权只给方案。
```

**底层入口**　底层定位，先核对契约　`API.xslam_slam_type / xslam_reset_slam`　[API.cs L292](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L292)

<a name="test-05-1"></a>

### 05.1　按 RGB 拍摄时刻查头部姿态

```text
用 G2 First Run 单测 05.1「按 RGB 拍摄时刻查头部姿态」。
先核实时钟域与时间单位，按图像时间查询。
记成功率，失败不用旧值。
先确认权限。
无设备时只核对调用并标待实机。
```

**底层入口**　底层定位，先核对契约　`API.xslam_get_pose_at`　[API.cs L355](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L355)

<a name="test-05-2"></a>

### 05.2　试两组已知预测时长

```text
用 G2 First Run 单测 05.2「试两组已知预测时长」。
确认单位和缓冲约定后比两组预测时长，分别记录返回状态与目标时刻的对照。
先确认权限。
无设备时只核对调用并标待实机。
```

**底层入口**　底层定位，先核对契约　`API.xslam_get_pose_prediction`　[API.cs L352](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L352)

<a name="test-05-3"></a>

### 05.3　记录跟踪丢失和恢复

```text
用 G2 First Run 单测 05.3「记录跟踪丢失和恢复」。
原地对比纹理丰富和单调区域，记录状态、置信度和位姿新鲜度，别自定合格线。
先确认权限。
无设备时只核对调用并标待实机。
```

**底层入口**　底层定位，先核对契约　`API.xslam_get_pose_confidence`　[API.cs L358](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L358)

[所有验证项](../README.zh-CN.md)　·　[English](../en/01-runtime.md) · [日本語](../ja/01-runtime.md) · **简体中文**
