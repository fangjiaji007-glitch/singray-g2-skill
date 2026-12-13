[English](README.md) · **简体中文** · [日本語](README.ja.md)

# SiNGRAY G2 上手助手

第一次接触 G2，可以直接让本机的编程助手带你开箱、连接眼镜、编译烟花，或用一句话改出自己的 APK。无需注册 HMS 开发平台。只做编译时，手边可以没有眼镜。

## 从这里开始

先选你想做的事。第一次用眼镜先装 Skill，已有开发环境可以直接复制单项提示词。

| 入口 | 选择目标 |
|---|---|
| [G2 Skill](skills/g2-first-run-zh/SKILL.md) | 安装、连接、锁定 Unity 环境、从源码构建 APK |
| [SDK Sample](SDK%20Sample/README.zh-CN.md) | 每次测一个接口或场景。先试转头、彩色相机或桌面检测 |
| [Samples](Samples/README.zh-CN.md) | 复现并改造完整的小应用，查看团队分享格式 |

[Native SDK 4.2.0.2](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/tree/11cbcce4405872be2e48a6ee26ab88ba3765ba40) · [接口说明](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Docs/API-Reference.md) · [核验范围与已知限制](SDK%20Sample/Verification.zh-CN.md)

本仓库保存 Skill 与提示词，SDK 上游由 HMS-Unity 单独维护。只装 Skill 或只下载 v0.4.0 ZIP 时，请另开上面的提示词目录。

## 选一种安装方式

### 完整版 · 推荐第一次使用

1. 下载 [中文 Full ZIP，约 255 MiB](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.0/G2-First-Run-0.4.0-zh-Full.zip) 和 [SHA256SUMS.txt](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.0/SHA256SUMS.txt)。私有仓库需要访问权限。也可以向交付人员索取对应语言的 ZIP 和可信校验值，无需 GitHub 账号。
2. 在 Windows PowerShell 运行 `Get-FileHash .\G2-First-Run-0.4.0-zh-Full.zip`，确认与清单一致后完整解压。不要直接在压缩包里启动。安装器需要 Python 3.8 或更高版本。
3. 使用 Codex 就双击 `Install-Codex.cmd`，使用 Claude Code 就双击 `Install-Claude-Code.cmd`。安装器只复制这一种语言到当前用户的技能目录，遇到不同版本会保留原目录。升级前把旧版备份到技能目录外。
4. 打开新的本地会话。Codex 用 `$g2-first-run-zh`，Claude Code 用 `/g2-first-run-zh`。如果没有自动识别，把解压后的 `SKILL.md` 路径交给助手，请它按该文件执行。

只给某个项目安装时，在解压后的 `g2-first-run-zh` 目录运行 `py -3 -B scripts/install.py --agent codex --project "D:\G2Demo"`。项目目录应已存在。也可将 `codex` 换成 `claude-code`。

### GitHub 轻量版 · 已安装 Node.js 和 Git 的团队

先确认 Git 可读取本仓库。在目标项目新目录中选择一条命令。第三方 [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) 从默认分支复制技能。使用 `-y` 前请备份同名技能。

**[Codex](https://developers.openai.com/codex/skills/)**
```powershell
npx --yes skills@1.10.1 add fangjiaji007-glitch/singray-g2-skill --skill g2-first-run-zh --agent codex --copy -y
```
**[Claude Code](https://code.claude.com/docs/en/skills)**
```powershell
npx --yes skills@1.10.1 add fangjiaji007-glitch/singray-g2-skill --skill g2-first-run-zh --agent claude-code --copy -y
```

轻量版包含源码、脚本、版本锁和验收标准。只有 Full ZIP 包含预编译的参考 APK。GitHub 自动生成的 Source code ZIP 也只有轻量版。两者首次配置都可能需要联网下载工具和[公开 SDK](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/tree/11cbcce4405872be2e48a6ee26ab88ba3765ba40)。

## 把这段话交给助手

> 我第一次用 G2，不会 Unity。请检查这台电脑，从源码编译默认烟花并对照参考标准。通过后把文字改成 HELLO G2，烟花只用冰蓝 #61DEFF 和金色 #FFBA32，连淡出一共 8 秒。另存新 APK，把两个文件的路径、验收结果和没测的部分告诉我。先不连接眼镜。

- 本地构建支持 Windows x64。需要能执行本机命令的助手、Git、Git LFS、Python 3.8+ 和已授权的 Unity 2022.3.62f3，含 Android Build Support、SDK、NDK 和 OpenJDK。建议使用短路径和充足的可用空间。首次登录、授权和系统确认由本人完成。
- 验收默认烟花时，查看 `environment.json` 中的 `environment_verified` 和七项检查。单纯校验参考 APK 只证明文件完整。改版成功后，新的 `G2CustomFireworks.apk` 旁应有 `custom.json`，状态为 `custom_apk_verified`。改版标题支持 1–32 个可打印 ASCII 字符，时长 5–300 秒，含最后 1.6 秒淡出。
- 不同构建的哈希和调试证书可能不同。包内场景标题、配色和时长标记可以静态核对。显示效果、实际时长、传感器和性能需要在眼镜上另测。
- 测试 APK 使用调试签名，SDK 会声明相机、麦克风、位置等权限。参考包与本地包共用 `com.singray.starter.fireworks`。安装前确认目标设备、权限和已有数据，签名不同时请勿直接覆盖或自动卸载。

## 继续探索

- [开箱和连接](skills/g2-first-run-zh/references/device.md) · [Unity 构建](skills/g2-first-run-zh/references/build.md) · [样例导航](skills/g2-first-run-zh/references/examples.md)
- [82 张能力测试卡](skills/g2-first-run-zh/references/probes.md) · [实测记录方法](skills/g2-first-run-zh/references/measure.md) · [开发维护](CONTRIBUTING.md)

可以继续说“我刚戴上眼镜，一步一步教我打开已有的 Demo”，或者“帮我测 10 秒头部转动，说明每一列数据的含义”。

## 两个容易忽略的 Windows 细节

- 大 APK 可能被其他进程短暂占用。安装器在移动已校验目录时最多重试 15 秒。如仍提示文件被占用或错误 267，先关闭压缩包预览，重新解压到新的本地短路径再试。请保留原有技能。
- 即使只做编译，Unity 的 Android 扩展也可能扫描 ADB 设备并在退出时停止 ADB 服务。若电脑上有不可中断的设备调试任务，请使用独立工位构建。编译结果不代表眼镜上的运行效果。
