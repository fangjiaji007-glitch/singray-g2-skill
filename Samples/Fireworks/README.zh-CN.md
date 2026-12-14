[English](README.md) · [日本語](README.ja.md) · **简体中文**

# 双色烟花

在 Windows 本地会话中使用 G2 First Run v0.4.0，Unity 2022.3.62f3 和公开 SDK 4.2.0.2。先让助手完成默认版，再改一个参数。标题限 1–32 个可打印 ASCII 字符，时长 5–300 秒，包含最后 1.6 秒的淡出。

```text
第一次使用 G2。
请用 G2 First Run 从源码编译默认烟花并完成七项对照。
通过后把文字换成 HELLO G2，烟花只用冰蓝 #61DEFF 和金色 #FFBA32，连淡出共 8 秒。
保留默认 APK，另存新 APK，核对场景标题和参数，告诉我两个文件在哪里。
只编译，不连接眼镜。
```

| 语言 | 文字 | 配色 | 总秒数 |
|---|---|---|---:|
| 中文 | HELLO G2 | `#61DEFF` + `#FFBA32` | 8 |
| English | G2 SKY | `#35C8FF` + `#AB68FF` | 9 |
| 日本語 | G2 TOKYO | `#FF83B2` + `#FFD15C` | 10 |

三组配置均已由 Codex 分别编出默认版与定制版，静态核对新 APK 的场景标题和参数标记。默认回执应为 `environment_verified`，改版为 `custom_apk_verified`。实机待测项包括双眼是否都能看清文字、配色、从显示就绪到淡出退出的时间。构建日志有缺失脚本警告，交付前需检查相关场景。

此示例复用本仓库的教学源码。调试包共用 `com.singray.starter.fireworks`。SDK 会声明相机、麦克风、位置等权限，单做编译不会向设备安装应用。要上机时先确认目标、签名、权限和原有数据。不得自动卸载。

[Samples](../README.zh-CN.md) · [G2 First Run](../../README.zh-CN.md) · [Lite v0.4.0](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/tag/v0.4.0-lite)
