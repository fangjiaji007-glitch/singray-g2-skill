**简体中文** · [日本語](README.ja.md) · [English](README.md)

# SDK Sample · 用一句话验证一项 G2 功能

先[安装中文 Skill](../README.zh-CN.md)，在 Codex 输入 `$g2-first-run-zh`，或在 Claude Code 输入 `/g2-first-run-zh`。选一个目标，复制对应文本框。其他编程助手可先读取 [SKILL.md](../skills/g2-first-run-zh/SKILL.md)。

**第一次试用**　没有眼镜先核对入口，有眼镜先做 IMU。想画虚拟物体，再试桌面平面和标签。

[57.1 工程入口](zh/09-system.md#test-57-1)　·　[59.2 编出 APK](zh/09-system.md#test-59-2)　·　[18.1 转头十秒](zh/02-motion.md#test-18-1)　·　[38.1 确认与返回](zh/02-motion.md#test-38-1)　·　[X18 彩色首帧](zh/03-camera.md#test-x18)　·　[X10 桌面平面](zh/05-space.md#test-x10)　·　[30.1 实物等大方块](zh/06-tags.md#test-30-1)

```text
用 G2 First Run 单测 18.1「转一下头，给我惯导读数统计」。
用随包 IMU 探针，静置 5 秒后缓慢转头 5 秒。
报告首样本延迟、有效新样本数和原始角速度峰值，停止采样。
轮询次数不能当硬件采样率。
先确认权限。
无设备时只核对调用并标待实机。
```

**验收方法**　看首个有效样本、时间戳递增的新样本数、角速度峰值和停止回执。没有新数据、仅模拟或未停止都应分列。能编译不代表眼镜已返回数据。

## 按目标查找

| 领域 | 条数 | 常用入口 |
|---|---:|---|
| [启动、模式与双眼追踪](zh/01-runtime.md) | 13 | [X01](zh/01-runtime.md#test-x01) · [01.1](zh/01-runtime.md#test-01-1) · [02.2](zh/01-runtime.md#test-02-2) |
| [IMU、环境光和按键](zh/02-motion.md) | 9 | [18.1](zh/02-motion.md#test-18-1) · [X04](zh/02-motion.md#test-x04) · [38.1](zh/02-motion.md#test-38-1) |
| [彩色相机与鱼眼](zh/03-camera.md) | 13 | [X18](zh/03-camera.md#test-x18) · [07.2](zh/03-camera.md#test-07-2) · [10.1](zh/03-camera.md#test-10-1) |
| [深度、点云、RGBD 与标定](zh/04-depth.md) | 15 | [14.1](zh/04-depth.md#test-14-1) · [15.1](zh/04-depth.md#test-15-1) · [16.1](zh/04-depth.md#test-16-1) |
| [平面、网格与空间地图](zh/05-space.md) | 7 | [X10](zh/05-space.md#test-x10) · [23.1](zh/05-space.md#test-23-1) · [25.2](zh/05-space.md#test-25-2) |
| [标签与二维码](zh/06-tags.md) | 6 | [26.1](zh/06-tags.md#test-26-1) · [27.1](zh/06-tags.md#test-27-1) · [30.1](zh/06-tags.md#test-30-1) |
| [手势、凝视、键盘与眼动](zh/07-interaction.md) | 14 | [34.2](zh/07-interaction.md#test-34-2) · [37.2](zh/07-interaction.md#test-37-2) · [39.1](zh/07-interaction.md#test-39-1) |
| [合成、录制、推流与声音](zh/08-media.md) | 11 | [41.1](zh/08-media.md#test-41-1) · [42.2](zh/08-media.md#test-42-2) · [43.1](zh/08-media.md#test-43-1) |
| [系统、连接与构建](zh/09-system.md) | 12 | [48.1](zh/09-system.md#test-48-1) · [50.1](zh/09-system.md#test-50-1) · [59.2](zh/09-system.md#test-59-2) |

共有 100 个验证任务。82 个编号与 Skill v0.4.0 对齐，X01–X18 是这里新增的检查。X 编号请复制整段，旧版 Skill 单独收到编号时可能找不到。它们包含模拟、只读检查和缺口确认，不能解读为 100 项已支持或实测通过。

## 让助手一项一项带你做

```text
读取这个 SDK Sample 目录。
先做 18.1，再做 38.1、X18、X10。
每次只引导我完成一项，先说明该做什么和会看到什么。
需要安装、采集、改设置时先问我。
记录编号、固件、SDK 版本、实际模式、期望、观察值、证据和清理结果。
没有眼镜就只查源码，标为待实机。
缺接口就停止该项，不要猜名字。
等我确认观察结果再继续，下次从未完成项恢复。
```

连续测试时请把当前目录的 GitHub 链接或本地路径一并交给助手。单项测试只需复制提示词。

[接口分层与验证记录](Verification.zh-CN.md)　·　[Native SDK 4.2.0.2](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/tree/11cbcce4405872be2e48a6ee26ab88ba3765ba40)　·　[Samples](../Samples/README.zh-CN.md)
