[所有验证项](../README.zh-CN.md)　·　[English](../en/05-space.md) · [日本語](../ja/05-space.md) · **简体中文**

# 平面、网格与空间地图

打开已装中文版 Skill 的本地会话。每次只复制一个文本框，框下的源码链接供工程师复查。数字沿用 Skill 测试卡，X 是本目录扩展编号。

先核对当前 SDK 版本和权限。只使用测试副本，不自动安装或覆盖应用。采集、写入、联网和修改配置前征得同意。测完撤订、停止自己启动的服务并恢复设置。无设备时只返回调用路径和待测项。

[X10](#test-x10) · [23.1](#test-23-1) · [23.2](#test-23-2) · [24.1](#test-24-1) · [25.1](#test-25-1) · [25.2](#test-25-2) · [25.3](#test-25-3)

<a name="test-x10"></a>

### X10　找到桌面平面

```text
用 G2 First Run 单测 X10「找到桌面平面」。
缓慢扫过桌面，记录首次有效平面时间、数量与边界变化。
停止并撤订，区分无回调和零平面。
核对 XvPlaneManager 中启动函数的实际拼写。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`XvPlaneManager.planesChanged → StartPlaneDetction → StopPlaneDetection`　[XvPlaneManager.cs L55](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/PlaneDetection/Scripts/XvPlaneManager.cs#L55)

<a name="test-23-1"></a>

### 23.1　扫一块桌面，统计网格变化

```text
用 G2 First Run 单测 23.1「扫一块桌面，统计网格变化」。
SpatialMesh 先订阅再开始，按 mapID 统计顶点、法线和三角索引，退出撤订，勿重复启动自动扫描。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`XvSpatialMeshManager.meshChanged → StartMeshDetection → StopMeshDetection`　[XvSpatialMeshVisualizer.cs L41](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SpatialMesh/Scripts/XvSpatialMeshVisualizer.cs#L41)

<a name="test-23-2"></a>

### 23.2　分开测试可见网格与碰撞

```text
用 G2 First Run 单测 23.2「分开测试可见网格与碰撞」。
分开切换碰撞和渲染，固定同一网格与射线，分别记录命中和可见性。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`XvSpatialMeshVisualizer.SetCollider / SetVisualizer`　[XvSpatialMeshVisualizer.cs L151](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SpatialMesh/Scripts/XvSpatialMeshVisualizer.cs#L151)

<a name="test-24-1"></a>

### 24.1　检查网格是否带纹理

```text
用 G2 First Run 单测 24.1「检查网格是否带纹理」。
第二个参数关闭纹理，当前 NowXslamSurface 未传出纹理，不能据网格可见断言贴图可用。
只核对支持范围，不写入设备。
```

**有条件**　先核对条件　`API.xslam_start_surface_callback(true, false, OnStartSurfaceCallback)`　[XvSpatialMeshManager.cs L44](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SpatialMesh/Scripts/XvSpatialMeshManager.cs#L44)

<a name="test-25-1"></a>

### 25.1　在独立场地新建测试地图

```text
用 G2 First Run 单测 25.1「在独立场地新建测试地图」。
新建会重置 SLAM，获准后在独立场地等待就绪，仅在未显示特征点时切换，比较静止与移动点数。
先确认授权及恢复方案，未授权只给方案。
```

**示例**　调用线索　`XvSpatialMapManager.StartSlamMap → ShowFeaturePoint → SwitchFeaturePointState → GetFeaturePoint`　[XvSpatialMapManager.cs L182](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SpatialMap/Scripts/XvSpatialMapManager.cs#L182)

<a name="test-25-2"></a>

### 25.2　保存地图并告诉我确实写完了没有

```text
用 G2 First Run 单测 25.2「保存地图并告诉我确实写完了没有」。
先监听保存完成事件，记录请求路径、回调状态和质量，核同一文件非空，超时不重复提交。
先确认授权及恢复方案，未授权只给方案。
```

**示例**　调用线索　`XvSpatialMapManager.onMapSaveCompleteEvent → SaveSlamMap`　[SpatialMapDemo.cs L212](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SpatialMap/Scripts/SpatialMapDemo.cs#L212)

<a name="test-25-3"></a>

### 25.3　再次进入同一房间试重定位

```text
用 G2 First Run 单测 25.3「再次进入同一房间试重定位」。
加载也会重置 SLAM，先监听两个事件，分开记录载入、匹配相似度和参照点偏差。
先确认授权及恢复方案，未授权只给方案。
```

**示例**　调用线索　`onMapLoadCompleteEvent / onMapMatchingEvent → LoadSlamMap`　[XvSpatialMapManager.cs L216](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/SpatialMap/Scripts/XvSpatialMapManager.cs#L216)

[所有验证项](../README.zh-CN.md)　·　[English](../en/05-space.md) · [日本語](../ja/05-space.md) · **简体中文**
