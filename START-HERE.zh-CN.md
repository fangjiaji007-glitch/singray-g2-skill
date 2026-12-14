[English](START-HERE.md) · **简体中文** · [日本語](START-HERE.ja.md)　 | 　[返回项目首页](README.zh-CN.md)

# 从这里开始 · 用 AI 做出你的第一个 G2 应用

**SiNGRAY G2 First Run · v0.4.1 Lite**

## 为什么做这个 Skill？

如果你已经用过 AI 编程助手，探索 G2 可以从一句话开始：“我转头时，眼镜能读到什么？” 我们做这个 Skill，就是为了让你不用先通读 SDK 文档、查接口或学会 Unity，也能用自己的话提出想法，动手验证。

Skill 把 G2 的操作步骤、示例和检查脚本交给你熟悉的助手。你说目标，助手查对应资料、准备程序，带你看结果。需要弄清某个接口的限制时，再一起查那一页 SDK 文档。

> 第一次使用？从第 1 步开始，把“发给助手”下方的提示词复制给本机助手。没有眼镜也可以做到第 5 步。已有 G2 和可运行应用，直接看 [第 6 步](#s6)。

1. [从 GitHub 选对文件](#s1)
2. [让助手认识 Skill](#s2)
3. [检查开发电脑](#s3)
4. [编译第一份 APK](#s4)
5. [用一句话改烟花](#s5)
6. [戴上 G2 验证](#s6)
7. [下一次怎么用](#s7)

<a id="s1"></a>

## 1 · 从 GitHub 选对文件

打开 [GitHub · SiNGRAY G2](https://github.com/fangjiaji007-glitch/singray-g2-skill)。首页的 README 是说明书，点文件夹可以看内容，点上方仓库名可回首页。第一次使用只需下载一个语言包，无需登录 GitHub、克隆仓库或学习 Git 命令。

[Demo](Demo/README.zh-CN.md) 按应用组织，想改烟花从这里看。[SDK Sample](SDK%20Sample/README.zh-CN.md) 按功能组织，想测相机或头部运动来这里找提示词。[skills](https://github.com/fangjiaji007-glitch/singray-g2-skill/tree/main/skills) 存放助手的指令和脚本，[tools](https://github.com/fangjiaji007-glitch/singray-g2-skill/tree/main/tools) 供维护者打包和测试。

1. 在 [Releases](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/tag/v0.4.1-lite) 里选 v0.4.1-lite，展开 Assets。也可以直接下载 [G2-First-Run-0.4.1-zh-Lite.zip](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.1-lite/G2-First-Run-0.4.1-zh-Lite.zip) 和校验清单 [SHA256SUMS.txt](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.1-lite/SHA256SUMS.txt)。Code → Download ZIP 下载的是整个仓库，Source code 是源码快照。
2. 在下载文件夹的地址栏输入 `powershell` 并回车，执行下方命令。把 Hash 一栏与清单中同名 ZIP 的整串字符对照，大小写可忽略。

```powershell
Get-FileHash .\G2-First-Run-0.4.1-zh-Lite.zip -Algorithm SHA256
```

> **✓ 自己核对**　一致后右键 ZIP → 全部解压。找到同时含有 SKILL.md 和两个 Install 文件的文件夹。校验不一致时停止，重新下载同一版本。

<a id="s2"></a>

## 2 · 让助手认识 Skill

准备 Windows x64 电脑、Python 3.8 或更高版本，以及能在本机打开文件夹和运行命令的 Codex 或 Claude Code。只有网页聊天时，可以先学习步骤，电脑上的检查要在本地会话中完成。

只双击你使用的助手对应的安装文件。记下窗口显示的安装路径。这一步只把 Skill 复制到个人目录，Unity 稍后准备。

Codex　`Install-Codex.cmd` → `$g2-first-run-zh`

Claude Code　`Install-Claude-Code.cmd` → `/g2-first-run-zh`

建一个空文件夹，例如 `D:\G2Demo`。让助手打开这个文件夹，新建对话，输入上面对应的技能名并选中，再把下面的话发给它。之后每次新开对话都可以这样开始。

**发给助手**

```text
请读取已安装的 g2-first-run-zh，告诉我实际读取的 SKILL.md 路径、版本和当前工作目录。
说明它能帮我做什么。
先不安装工具，也不连接眼镜。
```

> **✓ 自己核对**　路径与安装位置一致、版本为 0.4.1、工作目录正确，就可以开始。找不到时重开本地会话，确认安装器与助手相符。遇到旧版本冲突先把旧目录备份到技能目录外。

<a id="s3"></a>

## 3 · 检查开发电脑

Unity 是把场景和代码打包的编辑器。APK 是生成的 Android 安装文件。Lite 自带烟花源码和校验基准，第一次编译要联网获取依赖。

**发给助手**

```text
请只读检查本机的 Python、Git、Git LFS、Unity 许可、Android 模块和磁盘空间。
按已就绪、缺失、无法确认列出实际版本和路径。
缺什么就告诉我下一步，只让我一次做一个动作。
```

对照 [构建指南](skills/g2-first-run-zh/references/build.md)。使用已激活的 Unity Editor 2022.3.62f3、Android Build Support（SDK、NDK、OpenJDK）和 G2 Native SDK 4.2.0.2。缺工具时可回复“请按刚才的清单帮我补齐，先说明要下载什么”。本人完成 Unity 登录、许可和系统确认。

> **✓ 自己核对**　工具齐全后再跑一次检查。此时可以尝试编译，下一步的真实构建才是环境验收。

<a id="s4"></a>

## 4 · 编译第一份 APK

先做一份不改参数的默认烟花，作为后续比较的基准。这一步不用眼镜。

**发给助手**

```text
用 G2 First Run 从源码运行 qualify fireworks，完成默认烟花的七项验收。
不要连接眼镜。
逐项报告结果，给我本轮 APK、environment.json、receipt.json 和 Editor.log 的完整路径。
失败时请指出第一个未通过项和下一步。
```

> **✓ 自己核对**　打开本轮输出目录，找到 `G2StarterFireworks.apk`。用记事本打开同一轮的 `environment.json`，搜索 `environment_verified` 并确认它是最终状态。保存 `receipt.json`，下一步要用。

**七项检查覆盖什么？**

本轮构建来源、默认源码和依赖、签名、包名与启动配置、场景与标题、权限、ARM64 原生库。通过说明这台电脑可以构建该版本烟花。眼镜显示和传感器性能还要另测。

**没有通过怎么办？**

`needs_unity` 时回到上一步检查编辑器和激活状态。`blocked` 或 `review_required` 时把本轮日志路径发给本地助手，修好后重跑验收。`reference_metadata_only` 是 Lite 的参考信息，`apk_verified` 仅说明单包校验通过。

<a id="s5"></a>

## 5 · 用一句话改烟花

第一次可以只换标题，方便比较。想做页首示意图里的版本，可以直接发下面这段话。

**发给助手**

```text
使用刚通过验收的 receipt.json，保留默认 APK。
另做一个 HELLO G2 版本，烟花只用冰蓝 #61DEFF 和金色 #FFBA32，含淡出共 8 秒。
只编译并核对新包，告诉我两个 APK 的路径和 custom.json 中的结果。
```

> **✓ 自己核对**　确认默认包还在，新文件名为 `G2CustomFireworks.apk`，`custom.json` 显示 `custom_apk_verified`。没有眼镜可以先停在这里。

[烟花示例](Demo/Fireworks/README.zh-CN.md) 使用 1–32 个可打印 ASCII 字符作标题，例如 G2 TOKYO。播放时间为 5–300 秒，含最后 1.6 秒淡出。下次可以说“保持其他条件，只把标题改成 G2 LAB”。

<a id="s6"></a>

## 6 · 戴上 G2 验证

已有眼镜和已安装的应用？可从这里直接开始。先佩戴、解锁并确认能看到桌面。打开 [连接指南](skills/g2-first-run-zh/references/device.md)，在连接眼镜的电脑上使用本地助手。

**发给助手**

```text
我已看到 G2 桌面。
请根据当前固件带我完成无线连接，每次只让我做一步，告诉我应该看到什么。
先确认目标设备和已有应用。
要安装改版烟花前，请说明签名、权限、数据影响并等我确认。
不要自动卸载。
```

配对码、密码和验证码只在本机或设备窗口输入。两个 APK 共用包名，可能覆盖已有版本。确认后再让助手启动改版，亲眼看标题、两种颜色和淡出，回到桌面再打开一次。

> **✓ 自己核对**　记录你实际看到的结果。比如“看到 HELLO G2，蓝色和金色都出现了，能再次打开。时长还没计时”。只有进程启动日志时，把画面记为待确认。

<a id="s7"></a>

## 7 · 下一次怎么用

[SDK Sample](SDK%20Sample/README.zh-CN.md) 有 100 项提示词，其中 82 项随 Skill 提供。打开 [运动测试](SDK%20Sample/zh/02-motion.md)，选一个问题，把目标和现场条件一起告诉助手。也可以先看 [官方英文介绍片](https://www.youtube.com/watch?v=xsqhoHyesOI)。

**发给助手**

```text
我想知道转头时 G2 的 IMU 读数会怎么变。
先检查能否采样，准备好后带我做一次 10 秒测试。
分别记录静止和转头的读数、单位和缺失数据。
没有设备就只做准备，列出未测部分。
```

> **✓ 自己核对**　结束前请助手在工作目录保存 g2-session.md，记下版本、产物路径、已确认结果和下一步。下次打开同一目录，让它先读记录并复查当前状态。到 [GitHub Issues](https://github.com/fangjiaji007-glitch/singray-g2-skill/issues) 反馈时请删去序列号、凭据、配对码和客户影像。

---

[English](START-HERE.md) · **简体中文** · [日本語](START-HERE.ja.md)　 | 　[返回项目首页](README.zh-CN.md)
