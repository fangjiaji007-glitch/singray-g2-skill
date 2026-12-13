# 客户可用的样例

用户提到“烟花”“HelloFireworks”或“Fireworks”时，直接执行 build.md 中的 fireworks 路径。所有程序从随包源码和公开 SDK 构建。没有客户另行提供的文件时，基于下面的清单回答。

| 想做的事 | 目标 | 可观察结果 |
|---|---|---|
| 第一个烟花应用 | fireworks · G2 Starter Fireworks · com.singray.starter.fireworks | 自动生成专用 XR 场景，正前方出现 Hello! World 与彩色烟花。观察约 20 秒后的淡出和退出。检查应用日志与实际画面。 |
| 转头时看 IMU 读数 | imu · com.singray.g2imucheck | 记录开始、静置、转头和释放，检查时间戳去重。详见 probes.md 的 18.1。 |
| 看真实相机出帧 | rgb · com.singray.g2rgbcheck | 获准打开相机后运行 10 秒，记录实际大小、去重帧率与最大间隔。详见 07.2。 |
| 运行一套官方交互 | hub · SDK Samples Hub | 显式指定 SDKSamples.unity，打开分类并选择功能。 |
| 查看相机与传感器面板 | viewer · Camera Viewer | 只切换一个受支持的数据流，观察新帧，停止后再启动。 |

## 公开 Hub 的 14 个项目

按本机实际菜单逐个测试、退出回 Home。缺少许可、测试物、可用接口时写下条件，继续其余项目。只有用户要求运行设备时才进入连接与安装。

| 类别 | 功能与最小任务 |
|---|---|
| Sensors & Cameras | Camera Viewer 打开关闭彩色流。RGBD 选图像像素检查有效空间点。ToF Point Cloud 观察随物距变化的点。MR Video Capture 只在获准后录一段并检查文件。 |
| Spatial Understanding | Plane Detection 看桌面平面。Spatial Map 在新测试地图上验证保存与重载。Spatial Mesh 观察几何与碰撞。Tag Recognizer 对照配套标记编号及姿态。 |
| Interaction | Keyboard 输入测试文字再清空。Static Gesture 切换手势并观察分类。MRTK2 用射线、抓取与确认键操作，检查一次输入是否只触发一次。 |
| Media & System | Media Recorder 验证获准的短录制和停止。RTSP Streamer 仅在批准的局域网与接收端测试。System Settings 先检查读取，若请求调整则记录原值并恢复。 |

独立场景如 KeyInput、Gaze 等按公开工程中实际存在的场景和依赖选择。SDK 有场景文件不代表特定机型支持。用户要测全部功能时，按 probes.md 生成独立测试清单，避免把“打开过菜单”统计为完整性能验收。
