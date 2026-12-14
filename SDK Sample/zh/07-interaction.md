[所有验证项](../README.zh-CN.md)　·　[English](../en/07-interaction.md) · [日本語](../ja/07-interaction.md) · **简体中文**

# 手势、凝视、键盘与眼动

打开已装中文版 Skill 的本地会话。每次只复制一个文本框，框下的源码链接供工程师复查。数字沿用 Skill 测试卡，X 是本目录扩展编号。

先核对当前 SDK 版本和权限。只使用测试副本，不自动安装或覆盖应用。采集、写入、联网和修改配置前征得同意。测完撤订、停止自己启动的服务并恢复设置。无设备时只返回调用路径和待测项。

[34.1](#test-34-1) · [34.2](#test-34-2) · [35.1](#test-35-1) · [36.1](#test-36-1) · [36.2](#test-36-2) · [37.1](#test-37-1) · [37.2](#test-37-2) · [37.3](#test-37-3) · [39.1](#test-39-1) · [40.1](#test-40-1) · [40.2](#test-40-2) · [X11](#test-x11) · [X12](#test-x12) · [X13](#test-x13)

<a name="test-34-1"></a>

### 34.1　画出左右手骨架

```text
用 G2 First Run 单测 34.1「画出左右手骨架」。
由 XR 主机启动骨架回调，区分左右手和丢失状态，在主线程绘制有效关节，丢失时隐藏。
先确认权限。
无设备时只核对调用并标待实机。
```

**上层接口**　调用线索　`XvXRInput.Hands.GetHandState → HandState.isTracked / HandState.jointsPoseDict`　[XvXRInputDeviceManager.cs L148](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/MRTK/Scripts/XvXRInputDeviceManager.cs#L148)

<a name="test-34-2"></a>

### 34.2　只标出食指指尖

```text
用 G2 First Run 单测 34.2「只标出食指指尖」。
使用 MRTK 现有关节映射，逐手检查返回值和坐标有效性，移出即隐藏，避免猜测原生索引。
先确认权限。
无设备时只核对调用并标待实机。
```

**上层接口**　调用线索　`HandJointUtils.TryGetJointPose(TrackedHandJoint.IndexTip, handedness, out pose)`　[HandInputManager.cs L36](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Common/Scripts/HandInputManager.cs#L36)

<a name="test-35-1"></a>

### 35.1　区分握拳和捏合

```text
用 G2 First Run 单测 35.1「区分握拳和捏合」。
用 StaticGesture 按手区分 GRAB、Pinch 和 UNKONOW，分别记录握拳、捏合及移出后的误判。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`XvStaticGestureManager.GetCurrentStaticGesture(HandType.Left) / GetCurrentStaticGesture(HandType.Right)`　[XvStaticGestureManager.cs L41](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/StaticGesture/Scripts/XvStaticGestureManager.cs#L41)

<a name="test-36-1"></a>

### 36.1　测一次动态手势流

```text
用 G2 First Run 单测 36.1「测一次动态手势流」。
仅在设备上并确认输入源、手势编码和资源归属后，做一次已知手势，核对开始、读取和停止结果。
参数未确认就停在检查阶段。
先确认权限。
无设备时只核对调用并标待实机。
```

**底层入口**　底层定位，先核对契约　`API.xslam_start_dynamic_gesture → xslam_get_dynamic_gesture → xslam_stop_dynamic_gesture`　[API.cs L768](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L768)

<a name="test-36-2"></a>

### 36.2　比较两组手势过滤设置

```text
用 G2 First Run 单测 36.2「比较两组手势过滤设置」。
在测试眼镜上对同一动作比较两档过滤的误触次数，测完恢复。
只有设置入口，未确认支持档位、原值或恢复方法就停止。
先确认授权及恢复方案，未授权只给方案。
```

**底层入口**　底层定位，先核对契约　`API.xslam_set_gesture_filter(int level, bool easy_pinch)`　[API.cs L839](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L839)

<a name="test-37-1"></a>

### 37.1　指向远处按钮并捏合

```text
用 G2 First Run 单测 37.1「指向远处按钮并捏合」。
在 MRTK2 场景区分射线目标、捏合事件与按钮回调，按完整动作计命中、重复和漏触。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`XvXRController.IsPinching → CoreServices.InputSystem.RaiseOnInputDown / RaiseOnInputUp → Interactable.OnClick`　[XvXRController.cs L264](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/MRTK/Scripts/XvXRController.cs#L264)

<a name="test-37-2"></a>

### 37.2　近按按钮，一次只加一

```text
用 G2 First Run 单测 37.2「近按按钮，一次只加一」。
沿用已安装门控的按钮，按住、松开、划出分别检查回调数，避免重复添加监听。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`Singray.UI.MrtkClickGate.Install → Interactable.OnClick`　[MrtkClickGate.cs L22](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Viewer/Scripts/MrtkClickGate.cs#L22)

<a name="test-37-3"></a>

### 37.3　滑动控件并移动缩放模型

```text
用 G2 First Run 单测 37.3「滑动控件并移动缩放模型」。
MRTK2 场景含滑杆，AprilTagPlacement 的 Grab & Scale 方块可用于移动缩放，分别记录滑值和释放后姿态。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`PinchSlider.OnValueUpdated / ObjectManipulator.HostTransform`　[AprilTagPlacementBuilder.cs L87](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/AprilTagPlacement/Editor/AprilTagPlacementBuilder.cs#L87)

<a name="test-39-1"></a>

### 39.1　用头部朝向选中按钮

```text
用 G2 First Run 单测 39.1「用头部朝向选中按钮」。
Gaze 场景用头向停留超过两秒，再做不足两秒移出对照，不能据此认定眼球追踪可用。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`XvGazeButton.OnPointerEnter / OnPointerExit → Button.onClick`　[XvGazeButton.cs L34](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Gaze/Scripts/XvGazeButton.cs#L34)

<a name="test-40-1"></a>

### 40.1　输入文字再开关一次键盘

```text
用 G2 First Run 单测 40.1「输入文字再开关一次键盘」。
Hub 键盘使用 MRTK Alpha 布局，用虚构文本核对编辑、删除、确认和重开焦点。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`MrtkKeyboardSample.OpenKeyboard → NonNativeKeyboard.PresentKeyboard → ShutdownSample`　[MrtkKeyboardSample.cs L55](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SDKSampleHub/Scripts/MrtkKeyboardSample.cs#L55)

<a name="test-40-2"></a>

### 40.2　检查旧输入框和拼音

```text
用 G2 First Run 单测 40.2「检查旧输入框和拼音」。
选独立 Keyboard 场景而非 Hub，确认 Files/pinyin 词库、候选、上屏和重开，并注意本地热词可能持久化。
先确认授权及恢复方案，未授权只给方案。
```

**示例**　调用线索　`CustomInputField.BtClick → MRKeyboard.Instance.Show → PinYin.Instance.GetHanZi`　[InputContentPanel.cs L121](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Keyboard/Scripts/InputContentPanel.cs#L121)

<a name="test-x11"></a>

### X11　眼球追踪

```text
用 G2 First Run 单测 X11「眼球追踪」。
先核实硬件、固件和绑定支持，经许可后头不动看两个目标。
只记有效状态变化，不留眼图，不以头向代替。
先确认授权及恢复方案，未授权只给方案。
```

**有条件**　先核对条件　`XvEyeTrackingManager.StartGaze → Tracking → StopGaze`　[XvEyeTrackingManager.cs L150](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/EyeTracking/Scripts/XvEyeTrackingManager.cs#L150)

<a name="test-x12"></a>

### X12　眼部图像回调

```text
用 G2 First Run 单测 X12「眼部图像回调」。
先核对 EyeImageDemo 和 XvEyeTrackingManager.onEyeCameraStreamFrameArrived。
预制体默认自动采集，未获单独同意前不得激活，先在副本关闭 autoCapture。
确认支持和同意后只统计有效帧数和尺寸，不存图、不外传。
撤订并显式执行 StopCapture 和 StopGaze。
先确认授权及恢复方案，未授权只给方案。
```

**有条件**　先核对条件　`StartGaze → StartCapture → StopCapture → StopGaze`　[EyeImageDemo.cs L65](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/EyeTracking/Scripts/EyeImageDemo.cs#L65)

<a name="test-x13"></a>

### X13　眼动校准流程

```text
用 G2 First Run 单测 X13「眼动校准流程」。
只核对当前版本入口、依赖和完成信号。
不要启动校准或改佩戴者配置。
只核对支持范围，不写入设备。
```

**有条件**　先核对条件　`GazeCalibrationEnter / GazeCalibrationCollect / CalibrationComplete`　[XvEyeTrackingManager.cs L415](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/EyeTracking/Scripts/XvEyeTrackingManager.cs#L415)

[所有验证项](../README.zh-CN.md)　·　[English](../en/07-interaction.md) · [日本語](../ja/07-interaction.md) · **简体中文**
