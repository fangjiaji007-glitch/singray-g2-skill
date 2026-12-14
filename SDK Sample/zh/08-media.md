[所有验证项](../README.zh-CN.md)　·　[English](../en/08-media.md) · [日本語](../ja/08-media.md) · **简体中文**

# 合成、录制、推流与声音

打开已装中文版 Skill 的本地会话。每次只复制一个文本框，框下的源码链接供工程师复查。数字沿用 Skill 测试卡，X 是本目录扩展编号。

先核对当前 SDK 版本和权限。只使用测试副本，不自动安装或覆盖应用。采集、写入、联网和修改配置前征得同意。测完撤订、停止自己启动的服务并恢复设置。无设备时只返回调用路径和待测项。

[41.1](#test-41-1) · [41.2](#test-41-2) · [42.1](#test-42-1) · [42.2](#test-42-2) · [42.3](#test-42-3) · [43.1](#test-43-1) · [43.2](#test-43-2) · [44.1](#test-44-1) · [44.2](#test-44-2) · [44.3](#test-44-3) · [X14](#test-x14)

<a name="test-41-1"></a>

### 41.1　对比纯相机、纯虚拟和混合画面

```text
用 G2 First Run 单测 41.1「对比纯相机、纯虚拟和混合画面」。
先获相机许可，OnlyUnityScene 也会请求 RGB。
分别在独立副本中比较 OnlyCamera、OnlyUnityScene、MR 的实物与虚拟标记，不能只看 HasFrame。
结束调用 StopCapture(true) 并确认相机释放。
先确认权限。
无设备时只核对调用并标待实机。
```

**上层接口**　调用线索　`CaptureType → XvMRVideoCaptureManager.StartCapture → CameraRenderTexture → StopCapture(true)`　[XvMRVideoCaptureManager.cs L54](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/MRVideoCapture/Scripts/XvMRVideoCaptureManager.cs#L54)

<a name="test-41-2"></a>

### 41.2　测首个可用合成帧

```text
用 G2 First Run 单测 41.2「测首个可用合成帧」。
先确认 MR 模式且未在采集，计时至新鲜有效帧可见，再停止本次预览。
共享采集会话已有帧不算首次启动。
先确认权限。
无设备时只核对调用并标待实机。
```

**示例**　调用线索　`MRVideoCaptureDemo.StartMRCaptureCamera → XvMRVideoCaptureManager.IsOn + HasFrame → MRVideoCaptureDemo.StopMRCaptureCamera`　[MRVideoCaptureDemo.cs L58](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/MRVideoCapture/Scripts/MRVideoCaptureDemo.cs#L58)

<a name="test-42-1"></a>

### 42.1　倒计时拍一张测试照

```text
用 G2 First Run 单测 42.1「倒计时拍一张测试照」。
授权后用示例倒计时，等待回调路径并解码 JPG。
仅调用管理器没有倒计时，空路径或超时记失败。
先确认授权及恢复方案，未授权只给方案。
```

**示例**　调用线索　`XvMediaRecorder.SaveScreenshot → XvMediaRecorderManager.SaveScreenshot`　[XvMediaRecorder.cs L108](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/MediaRecorder/XvMediaRecorder.cs#L108)

<a name="test-42-2"></a>

### 42.2　录十秒视频并等写完

```text
用 G2 First Run 单测 42.2「录十秒视频并等写完」。
先获相机和保存许可。
独立副本调用 StartCapture，限时等待 IsCameraFrameReady，超时就清理。
再 StartRecording，从实际开始录制计 10 秒。
StopRecording 后等回调并确认文件可播放，最后 StopCapture(true)。
先确认授权及恢复方案，未授权只给方案。
```

**示例**　调用线索　`StartCapture → IsCameraFrameReady → StartRecording → StopRecording(callback) → StopCapture(true)`　[XvMediaRecorderManager.cs L120](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/MediaRecorder/XvMediaRecorderManager.cs#L120)

<a name="test-42-3"></a>

### 42.3　检查成片的声音和位置

```text
用 G2 First Run 单测 42.3「检查成片的声音和位置」。
录制前确认麦克风授权。
录音轨需要 recordAudio 与活动 AudioListener，麦克风另控，回调路径、MP4 时长、声音和画面分别检查。
先确认授权及恢复方案，未授权只给方案。
```

**示例**　调用线索　`ReplayCam.recordAudio + recordMicrophone → StartRecording → StopRecording(callback)`　[ReplayCam.cs L237](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/MediaRecorder/NatCorder/Examples/ReplayCam/ReplayCam.cs#L237)

<a name="test-43-1"></a>

### 43.1　测局域网接收首帧

```text
用 G2 First Run 单测 43.1「测局域网接收首帧」。
限授权局域网，Android 初始化后推流，接收端实际解码首帧再计时确认。
交付清单记录过播放失败，不能仅凭启动成功判定。
先确认授权及恢复方案，未授权只给方案。
```

**示例**　调用线索　`XvRTSPStreamerManager.StartRtspStreaming → StopRtspStreaming`　[XvRTSPStreamerManager.cs L177](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/RTSPStreamer/Scripts/XvRTSPStreamerManager.cs#L177)

<a name="test-43-2"></a>

### 43.2　停流后能否再看

```text
用 G2 First Run 单测 43.2「停流后能否再看」。
核对实际停止与重启，接收端要能再次解码新帧。
IsStreeaming 是源码原拼写，仅表示应用侧状态。
先确认授权及恢复方案，未授权只给方案。
```

**示例**　调用线索　`SdkSamplesHubController.ToggleRtspStreaming → XvRTSPStreamerManager.IsStreeaming → StopRtspStreaming / StartRtspStreaming`　[SdkSamplesHubController.cs L166](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SDKSampleHub/Scripts/SdkSamplesHubController.cs#L166)

<a name="test-44-1"></a>

### 44.1　只计麦克风回调

```text
用 G2 First Run 单测 44.1「只计麦克风回调」。
授权后单独注册并保活回调，只统计次数和总字节数，结束撤订。
不要复用会写录音文件的 Sound.Record。
先确认授权及恢复方案，未授权只给方案。
```

**底层入口**　底层定位，先核对契约　`API.xslam_set_mic_callback → API.xslam_unset_mic_callback`　[API.cs L715](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L715)

<a name="test-44-2"></a>

### 44.2　播放短测试音

```text
用 G2 First Run 单测 44.2「播放短测试音」。
使用已确认格式的本地短测试音，低音量核对实际播放与停止，避免 Sound 示例的循环播放。
先确认授权及恢复方案，未授权只给方案。
```

**底层入口**　底层定位，先核对契约　`API.xslam_play_sound_file → API.xslam_is_playing → API.xslam_stop_play`　[API.cs L704](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L704)

<a name="test-44-3"></a>

### 44.3　测一段扬声器流

```text
用 G2 First Run 单测 44.3「测一段扬声器流」。
先核实输入格式、返回值约定和设备路由，单次传输不超过源码注释的 7680 字节，未知原路由时不切换。
先确认授权及恢复方案，未授权只给方案。
```

**底层入口**　底层定位，先核对契约　`API.xslam_start_speaker_stream → API.xslam_transfer_speaker_buffer → API.xslam_stop_speaker_stream`　[API.cs L730](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L730)

<a name="test-x14"></a>

### X14　语音唤醒与识别入口

```text
用 G2 First Run 单测 X14「语音唤醒与识别入口」。
分别检查示例菜单、构建启用状态与语音服务依赖。
入口禁用就停，麦克风保持关闭。
只核对支持范围，不写入设备。
```

**有条件**　先核对条件　`StartAVW / StartASR → StopAVW / StopASR`　[XvSpeechVoiceDemo.cs L83](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SpeechVoice/Scripts/XvSpeechVoiceDemo.cs#L83)

[所有验证项](../README.zh-CN.md)　·　[English](../en/08-media.md) · [日本語](../ja/08-media.md) · **简体中文**
