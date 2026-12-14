<p align="center"><a href="README.md">English</a> &nbsp;·&nbsp; <a href="README.ja.md">日本語</a> &nbsp;·&nbsp; <strong>简体中文</strong></p>

<h2 align="center"><a href="START-HERE.zh-CN.md">把这个链接发给 AI，开始做你的第一个 G2 应用</a></h2>

**[不用先读文档。这个项目就是写给 AI 编程助手的。把下面这段话发给你常用的 Codex、Gemini、Claude 或其他 AI 助手，让它带你配好环境、做出第一个 Demo。接下来，想做什么，用自己的话告诉它就好。](START-HERE.zh-CN.md)**

<strong><a href="https://github.com/fangjiaji007-glitch/singray-g2-skill/issues/new">遇到问题？请在 Issues 中提交反馈，尽量附上操作步骤、版本号和完整报错。公开前请隐去敏感信息，作者会尽快回复。</a></strong>

<p align="center"><a href="https://github.com/fangjiaji007-glitch/singray-g2-skill/issues/new"><img src="docs/assets/open-issue-zh.svg" width="176" height="44" alt="提交 Issue"></a></p>

```text
https://github.com/fangjiaji007-glitch/singray-g2-skill
请先阅读这个项目，用中文一步步带我配置开发环境，从源码编译并验证第一个 G2 烟花 Demo。
```

<p align="center">
  <a href="https://www.youtube.com/watch?v=xsqhoHyesOI"><img src="docs/assets/g2-video.svg" alt="点击观看 SiNGRAY G2 官方介绍视频（YouTube，英文）" width="100%"></a>
</p>

<h2 align="center"><a href="START-HERE.zh-CN.md">📖 从这里开始 · 用 AI 做出你的第一个 G2 应用 →</a></h2>

<table align="center">
  <tr>
    <th width="430"><a href="https://hms-g2-launch-partner-packagepack.pages.dev/#launch100">了解 G2 Launch 100 ↗</a></th>
    <th width="430"><a href="https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK">获取 G2 Native SDK ↗</a></th>
  </tr>
  <tr>
    <td>查看面向首批 100 家企业的 G2 预订计划、会员权益和参与流程（英文／日文）。</td>
    <td>下载 Android 原生库，查看 Unity 接入指南、传感器接口和示例场景。</td>
  </tr>
</table>

<p align="center"><a href="https://www.hms-global.com/">HMS 官网</a> &nbsp;·&nbsp; <a href="https://www.hms-global.com/service/singray-ar">G2 产品页</a> &nbsp;·&nbsp; <a href="https://github.com/fangjiaji007-glitch/singray-g2-skill/releases">版本发布</a></p>

# G2 First Run 开发指南

用中文告诉 Codex 或 Claude Code 你想做什么。它可以带你连接 SiNGRAY G2、检查传感器，或用 Unity 编译应用。眼镜还没到手，也能先在电脑上生成第一个 Android APK。

<table>
  <thead>
    <tr>
      <th width="185">入口</th>
      <th width="432">可以做什么</th>
      <th width="243">第一步</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="skills/g2-first-run-zh/SKILL.md"><strong>G2 Skill</strong></a></td>
      <td>配置 Windows 开发环境，连接眼镜</td>
      <td><a href="https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.1-lite/G2-First-Run-0.4.1-zh-Lite.zip"><strong>下载 ZIP</strong></a></td>
    </tr>
    <tr>
      <td><a href="SDK%20Sample/README.zh-CN.md"><strong>SDK Sample</strong></a></td>
      <td>用 100 条提示词逐项验证 SDK 功能</td>
      <td><a href="SDK%20Sample/zh/02-motion.md#test-18-1">测 IMU</a></td>
    </tr>
    <tr>
      <td><a href="Demo/README.zh-CN.md"><strong>Demo</strong></a></td>
      <td>调整应用的文字、配色和播放时长</td>
      <td><a href="Demo/Fireworks/README.zh-CN.md">双色烟花</a></td>
    </tr>
  </tbody>
</table>

## 仓库目录结构

```text
singray-g2-skill/
├── README*.md                    # 三语首页
├── START-HERE*.md                # 新手指南 · EN / 中文 / 日本語
├── SDK Sample/                   # 100 条 SDK 测试提示词
│   ├── README*.md                # 按功能查找测试
│   ├── en/, ja/, zh/             # 每种语言各有 9 个主题文件，如 IMU、相机、深度
│   └── Verification*.md          # 提示词与源码的离线核对记录
├── Demo/                         # 应用示例指南
│   ├── README*.md                # 示例索引
│   └── Fireworks/                # 双色烟花的构建步骤和文字、配色、时长调整方法
├── skills/                       # 供 Codex 和 Claude Code 使用的技能包
│   └── g2-first-run-{en,ja,zh}/  # 三选一，下面以单个语言包为例
│       ├── SKILL.md              # 编程助手首先读取的操作说明
│       ├── Install-*.cmd         # Windows 安装入口，按助手选择
│       ├── references/           # 设备连接、构建、示例、测量和 82 项检查
│       ├── assets/               # 烟花、IMU 和 RGB 相机的 C# 源码
│       ├── scripts/              # 环境配置、构建和设备检查脚本及配置文件
│       └── files.json            # 技能包文件清单
├── docs/assets/                  # 首页图片
├── tools/                        # 维护者用来定制、测试和打包发布的脚本
└── CONTRIBUTING.md               # 三语同步与发布检查步骤
```

## 快速开始

在 **Windows x64** 上准备好 **Python 3.8 或更高版本**。[中文轻量版 v0.4.1](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.1-lite/G2-First-Run-0.4.1-zh-Lite.zip) 包含 Skill、烟花样例源码和构建校验基准。在本机编译 APK 还需要 Git、Git LFS 和已激活的 Unity。

1. 对照 [SHA256SUMS.txt](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.1-lite/SHA256SUMS.txt) 核对 ZIP 的校验值，然后完整解压。
2. 按使用的助手双击 `Install-Codex.cmd` 或 `Install-Claude-Code.cmd`，安装到当前用户的技能目录。
3. 在本机打开新会话。Codex 选 `$g2-first-run-zh`，Claude Code 选 `/g2-first-run-zh`，再粘贴下面的请求。

```text
先别连接眼镜。请检查电脑，从源码编译默认烟花，完成七项验证。
通过后，把文字改成 HELLO G2，烟花只用冰蓝 #61DEFF 和金色 #FFBA32，
连淡出一共播放 8 秒。另存一个新的 APK。
保留两个 APK，告诉我文件和验证记录在哪里。
```

**完成标志**　助手返回 `G2StarterFireworks.apk` 和 `G2CustomFireworks.apk` 的保存位置。眼镜里的文字、颜色和实际播放时长还需单独确认。

<details>
<summary>校验 ZIP、升级或仅安装到指定项目</summary>

在下载目录打开 PowerShell，执行以下命令，核对清单中同名文件的 SHA-256。

```powershell
Get-FileHash .\G2-First-Run-0.4.1-zh-Lite.zip -Algorithm SHA256
```

下载 ZIP 无需登录 GitHub 或注册 HMS 账号。安装器只复制所选语言，发现内容不同的同名目录会保留原文件。升级前先把旧版备份到技能目录外。

只给某个项目安装时，先把路径换成已存在的项目目录，在解压后的 Skill 目录中选一条执行。

```powershell
py -3 -B scripts/install.py --agent codex --project "D:\G2Demo"
```

```powershell
py -3 -B scripts/install.py --agent claude-code --project "D:\G2Demo"
```

其他本地编程助手可以直接读取解压后的 [SKILL.md](skills/g2-first-run-zh/SKILL.md)。

</details>

<details>
<summary>用一条命令安装轻量版</summary>

装好 Node.js 和 Git 后，在目标项目中选一条命令执行。[Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) 会从默认分支复制 Skill。使用 `-y` 前先备份同名技能。

[Codex](https://developers.openai.com/codex/skills/)

```powershell
npx --yes skills@1.10.1 add fangjiaji007-glitch/singray-g2-skill --skill g2-first-run-zh --agent codex --copy -y
```

[Claude Code](https://code.claude.com/docs/en/skills)

```powershell
npx --yes skills@1.10.1 add fangjiaji007-glitch/singray-g2-skill --skill g2-first-run-zh --agent claude-code --copy -y
```

命令行和轻量版 ZIP 安装的 Skill 相同，都包含构建校验基准。APK 需要在本机编译。

</details>

## 构建环境与版本

| 组件 | 验证使用的配置 |
| --- | --- |
| 开发电脑 | Windows x64 · Python 3.8+ · Git · Git LFS |
| Unity Editor | **2022.3.62f3** · Android Build Support · SDK · NDK · OpenJDK |
| G2 Native SDK | [4.2.0.2 · `11cbcce`](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/tree/11cbcce4405872be2e48a6ee26ab88ba3765ba40) · [API 参考](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Docs/API-Reference.md) |
| 构建目标 | Android ARM64 · IL2CPP · min API 30 · target API 35 |

首次配置需联网下载依赖。Unity 登录、许可和系统确认由本人完成。请确保工作盘和系统盘都有足够的可用空间。

<details>
<summary>查看构建与验包结果</summary>

- `environment.json` 中的 `environment_verified` 说明本地构建和七项检查通过。单独核对参考 APK 只能证明文件完整。
- `custom.json` 中的 `custom_apk_verified` 说明已核对场景标题与配置标记。标题支持 1–32 个可打印 ASCII 字符，播放时间 5–300 秒，包含最后 1.6 秒的淡出。
- 构建中出现过 `HandMenu_Small` 和 `rgbrecord` 脚本缺失警告，相关场景需上机确认。不同构建的文件摘要和调试证书可能不同。

</details>

## 在 G2 上试一个功能

拿到眼镜后，可以看[连接指南](skills/g2-first-run-zh/references/device.md)，或让助手带你一次试一个功能。

[实体按键](SDK%20Sample/zh/02-motion.md#test-38-1) · [彩色相机](SDK%20Sample/zh/03-camera.md#test-x18) · [桌面平面检测](SDK%20Sample/zh/05-space.md#test-x10) · [标签定位](SDK%20Sample/zh/06-tags.md#test-30-1)

完整目录包含 [Skill 内置的 82 项检查](skills/g2-first-run-zh/references/probes.md)及 18 项扩展测试。使用 v0.4.1 ZIP 时，请单独打开 [SDK Sample](SDK%20Sample/README.zh-CN.md) 获取完整目录。[验证记录](SDK%20Sample/Verification.zh-CN.md)涵盖提示词和源码核对，设备性能需另做实测。

> **安装前检查**
> SDK 声明相机、麦克风、位置等权限。调试包共用 `com.singray.starter.fireworks`。部署前确认设备、签名、权限及原有数据，不要自动卸载已有应用。

## [📖 从这里开始 · 用 AI 做出你的第一个 G2 应用 →](START-HERE.zh-CN.md)

每一步都有可以直接发给 AI 助手的提示词和检查结果的方法。选一个适合你当前进度的起点。

[安装 Skill](START-HERE.zh-CN.md#s1)　·　[没有眼镜，先编译第一个 APK](START-HERE.zh-CN.md#s4)　·　[戴上 G2 做实机验证](START-HERE.zh-CN.md#s6)

<details>
<summary>常见问题和反馈方式</summary>

- Windows 提示文件被占用或错误 267 时，请关闭压缩包预览，换一个较短的本地路径解压。安装器遇到临时文件锁会重试最多 15 秒。
- Unity 的 Android 扩展可能自动扫描设备，并在退出时停止 ADB 服务。其他调试任务不能中断时，请使用独立工位。
- 反馈问题时请附 Skill、Unity 和 SDK 版本、复现步骤、预期结果及脱敏错误。请勿上传序列号、账号凭据、配对码或客户影像。

</details>

---

[构建指南](skills/g2-first-run-zh/references/build.md) · [示例索引](skills/g2-first-run-zh/references/examples.md) · [实测方法](skills/g2-first-run-zh/references/measure.md) · [参与维护](CONTRIBUTING.md) · [问题反馈](https://github.com/fangjiaji007-glitch/singray-g2-skill/issues)

<sub>产品图片来源 <a href="https://prtimes.jp/main/html/rd/p/000000015.000110128.html">HMS 的 SiNGRAY G2 发布资料</a>。</sub>
