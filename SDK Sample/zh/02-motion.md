[所有验证项](../README.zh-CN.md)　·　[English](../en/02-motion.md) · [日本語](../ja/02-motion.md) · **简体中文**

# IMU、环境光和按键

打开已装中文版 Skill 的本地会话。每次只复制一个文本框，框下的源码链接供工程师复查。数字沿用 Skill 测试卡，X 是本目录扩展编号。

先核对当前 SDK 版本和权限。只使用测试副本，不自动安装或覆盖应用。采集、写入、联网和修改配置前征得同意。测完撤订、停止自己启动的服务并恢复设置。无设备时只返回调用路径和待测项。

[18.1](#test-18-1) · [X07](#test-x07) · [X03](#test-x03) · [X04](#test-x04) · [38.1](#test-38-1) · [38.2](#test-38-2) · [38.3](#test-38-3) · [38.4](#test-38-4) · [X17](#test-x17)

<a name="test-18-1"></a>

### 18.1　转一下头，给我惯导读数统计

```text
用 G2 First Run 单测 18.1「转一下头，给我惯导读数统计」。
用随包 IMU 探针，静置 5 秒后缓慢转头 5 秒。
报告首样本延迟、有效新样本数和原始角速度峰值，停止采样。
轮询次数不能当硬件采样率。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`SingrayG2Manager.StartImu → TryGetImuSample → StopImu`　[SingrayG2ValidationController.cs L113](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SingrayG2Validation/Scripts/SingrayG2ValidationController.cs#L113) · [G2ImuProbe](../../skills/g2-first-run-zh/assets/G2ImuProbe.cs)

<a name="test-x07"></a>

### X07　IMU 偏置读取

```text
用 G2 First Run 单测 X07「IMU 偏置读取」。
只读偏置并核对返回状态和向量有效性，不改标定、不猜单位。
先确认权限。
无设备时只核对调用并标待实机。
```

**底层入口**　底层定位，先核对契约　`API.readIMUBias`　[API.cs L663](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L663)

<a name="test-x03"></a>

### X03　设备事件

```text
用 G2 First Run 单测 X03「设备事件」。
订阅后监听 10 秒，分列事件类型、状态、主机时间和设备时间。
撤订并停止，零事件不算成功。
先确认权限。
无设备时只核对调用并标待实机。
```

**上层接口**　调用线索　`DeviceEventArrived → StartDeviceEvents → StopDeviceEvents`　[SingrayG2Manager.cs L66](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L66)

<a name="test-x04"></a>

### X04　环境光变化

```text
用 G2 First Run 单测 X04「环境光变化」。
从明处转向暗处，记录状态变化和时间，停止并撤订。
不能将状态值当作勒克斯。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`AmbientLightChanged → StartDeviceEvents → StopDeviceEvents`　[SingrayG2ValidationController.cs L457](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SingrayG2Validation/Scripts/SingrayG2ValidationController.cs#L457)

<a name="test-38-1"></a>

### 38.1　测确认键和返回键

```text
用 G2 First Run 单测 38.1「测确认键和返回键」。
在 KeyInput 逐个短按和长按确认、返回，记录事件顺序及系统拦截，退出撤订。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`SingrayKeyInput.KeyDown / KeyUp / KeyClick / KeyCancelled`　[KeyInputDemo.cs L31](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/KeyInput/Scripts/KeyInputDemo.cs#L31)

<a name="test-38-2"></a>

### 38.2　看音量加减键有没有事件

```text
用 G2 First Run 单测 38.2「看音量加减键有没有事件」。
默认原始码 10、11，核对当前映射和两次按键事件，不能用回调代替系统音量实测。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`SingrayKeyInput.OnVolumeUpClick / OnVolumeDownClick`　[SingrayKeyInput.cs L61](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Input/Runtime/SingrayKeyInput.cs#L61)

<a name="test-38-3"></a>

### 38.3　正反各转三格

```text
用 G2 First Run 单测 38.3「正反各转三格」。
确认设备有旋钮，正反各三格分段累加，分别核方向和漏报，不能只看净和为零。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`SingrayKeyInput.KnobRotated → SingrayKnobEvent.Steps`　[KeyInputDemo.cs L56](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/KeyInput/Scripts/KeyInputDemo.cs#L56)

<a name="test-38-4"></a>

### 38.4　在编辑器重放按键

```text
用 G2 First Run 单测 38.4「在编辑器重放按键」。
在 Editor 使用独立映射并确认模拟模式，按事件队列观察点击次数，真机物理键仍需另测。
只做模拟，真机另记。
```

**工具链**　调用线索　`SingrayKeyInput.SetMappingProfile → IsSimulation → SimulateKeyClick`　[SingrayKeyInput.cs L187](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Input/Runtime/SingrayKeyInput.cs#L187)

<a name="test-x17"></a>

### X17　模拟旋钮

```text
用 G2 First Run 单测 X17「模拟旋钮」。
在 Editor 独立模拟配置下输入正三格和负三格，逐段核步骤与回调，不能当成物理旋钮实测。
只做模拟，真机另记。
```

**工具链**　调用线索　`SingrayKeyInput.SimulateKnob → KnobRotated`　[SingrayKeyInput.cs L200](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Input/Runtime/SingrayKeyInput.cs#L200)

[所有验证项](../README.zh-CN.md)　·　[English](../en/02-motion.md) · [日本語](../ja/02-motion.md) · **简体中文**
