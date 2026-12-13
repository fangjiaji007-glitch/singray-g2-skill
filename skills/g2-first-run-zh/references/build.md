# 电脑准备、设备演示和编译

**首次编译、环境检查和对照测试从“烟花环境验收”开始。** 仅在客户要实际运行设备时，才读现成 APK 和连接章节。先在客户授权的本机执行，保留非技术用户能理解的一步提示。

## 烟花环境验收

客户可直接说“帮我从源码编译烟花，和随包版本比对，先不要连眼镜”。程序在 Windows x64 上运行，需 Git、Git LFS、Python 3.8+、公开 SDK 和已授权的 Unity。工具缺失时继续读“从零编译烟花”。Full 多带一份测试 APK，首次搭建仍需联网。仅验收构建不用连接眼镜。

<!-- kit-only -->
在 PowerShell 中令 $kit 指向解压后的 g2-first-run-zh 目录，$work 为独立且可写的短路径。下面第一条只核查参考文件，第二条完成本机验收。只要求环境验收时直接执行第二条。用户想要改版则先验收默认版，再用 customize 脚本处理。

```powershell
py -3 -B "$kit/scripts/first_run.py" reference fireworks
py -3 -B "$kit/scripts/first_run.py" qualify fireworks --work "$work"
```

- Full 在 assets/reference/G2StarterFireworks.apk 存放测试包。reference_hash_verified 表明其大小和 SHA-256 与发布清单匹配，未执行编译。完整版缺文件或摘要错误时从可信渠道恢复同版套件，不允许替换指纹。轻量版返回 reference_metadata_only，仍可按相同的验收指标重编，无逐文件比较。ZIP 外部摘要应由提供者通过可信渠道另行给出。
- qualify 不接收已有 APK。自动创建独立工程、Library 和全新输出，使用套件默认源码。已准备的干净 SDK 可附加 --project 指向基线目录。已有指定 Editor 可附加 --editor 指向 Unity.exe。遇到 needs_unity 或退出 3，按下方安装与激活步骤完成后用同一工作目录重跑。验收会使用新目录，首次编译需留足空间。
- 只有本机真实构建并且七项校验全通过才会输出 environment_verified。查看本轮 runs 下的 environment.json、receipt.json、Editor.log 和新 APK。review_required 或 blocked 时定位未通过项。不要仅凭日志里的一行成功或 apk_verified 判定验收完成。verify 只校验单个 APK。
- 如果用户只想试现成烟花，先验证参考文件。此包为 Android Debug 测试签名，仅限获准测试。与重编包同包名，证书不同时不要覆盖安装或自动卸载。按设备章节确认目标，告知权限范围并获得授权后才部署。
<!-- end-kit -->

验收看七项。① Unity 进程、本轮 BuildReport、Gradle 原始输出和本轮 APK 一致，构建 GUID 与工程中间产物一致。② 原始样例与锁定依赖未变。③ 新包签名有效。④ 包名、版本、启动入口、API 与架构相符。⑤ 烟花场景、默认标题和类都在包内。⑥ 权限声明集合相符。⑦ ARM64 库清单与关键 XR、Unity 库指纹相符。参考包与新包的整包哈希、构建 GUID 和证书单独列出，跨次差异本身不判失败。逐文件比较使用解压后内容的 SHA-256。此结果不证明逐字节可重复构建或运行时效果相同。

原生库的验收规则只针对本版锁定的 ARM64 工具链。G2 XR 插件逐字节核验。Unity 与 IL2CPP 运行库经对照发现每轮的 GNU Build ID 和调试符号校验值可能变化，验收仅跳过这两个经过格式校验的字段，保留代码、数据和其余内容的摘要。不会修改 APK 或放宽签名验证。Full 的逐文件差异清单始终按原始解压内容计算，因此这些库仍可能出现在变更列表中。遇到新版本或无法识别的格式保留待复核状态。

单文件指引不含 APK、安装脚本或机器可读的对照清单。使用下方无脚本路径构建，仅记录已能证明的项目。需要自动对照时使用对应 ZIP。

## 按客户说的文字、颜色、时长改版

先使用上面的 qualify。只有本次 environment.json 显示 environment_verified，才能用其同目录的默认版 receipt.json 作为 $receipt。$work 保持不变。只改标题、配色或时长时，优先使用下面的工具。例如“把标题换成 HELLO G2，烟花只要冰蓝和金色，8 秒结束”。

```powershell
py -3 -B "$kit/scripts/customize.py" --work "$work" --receipt "$receipt" --title "HELLO G2" --seconds 8 --colors "#61DEFF,#FFBA32"
```

标题支持 1–32 个可打印 ASCII 字符，时长 5–300 秒，包含末尾 1.6 秒淡出。颜色按逗号分隔，使用带井号的六位十六进制 RGB 值。可选 --editor 指定已安装的 Unity.exe。工具会在默认版工程中临时写入参数，增量构建后恢复原始脚本和场景，保留独立的新源码和 APK。若客户已经修改了工程，不覆盖文件。只有拿到 custom_apk_verified、custom.json 和新包，才表示标题及参数标记与新包核对成功。真实颜色、播放时长和淡出表现都需要佩戴设备另测。同包名的两个版本不能默认覆盖安装。

Windows 上会先查指定版本的标准目录和已安装程序的注册记录。ZIP 解压后可双击 Install-Codex.cmd 或 Install-Claude-Code.cmd，将本语言版复制到个人目录。安装 Skill 不会安装 Unity 或 SDK。

## 先让客户在眼镜中看到第一个结果

按 device.md 引导。已经有可打开的演示就直接使用。无现成样例时，先选现场批准版本。HMS 开发入口还提供 [Engine.apk 示例](https://drive.google.com/file/d/1w5wDoP0_AUeo0vX2Ii2-E9j4SYL0rLEm/view)。可由 Agent 通过 [文件下载入口](https://drive.usercontent.google.com/download?id=1w5wDoP0_AUeo0vX2Ii2-E9j4SYL0rLEm&export=download&confirm=t) 下载至工作目录的新文件，核对下载内容。网络受限时可用 HMS 线下提供的同版包。不要把下载确认网页当作 APK。

- 已核对的测试版 Engine.apk 长 296084082 字节，SHA-256 为 `6d9026dc5fae53ce8509101460592be055d7dd5a6965100bf3082eff9fd1f8f8`，包名 `com.singray.Engine`，版本 4.2.0.2 (2)，入口 `top.xv.xrlib.launcher.XvARLauncher`，API 30+，ARM64，Android Debug 签名。只用于获准测试。若摘要不同，先核对新版本正式记录，不改写锁来迁就未知文件。Engine 演示、内置烟花、公开 SDK Samples Hub 分属不同的应用。先确认可见首屏及至少一次界面响应，按实际内容观察。
- 完整 Skill 中可选的 Python 3.8+ 工具只用标准库。下例中令 `$kit` 指向含 SKILL.md 的绝对目录，`$adb` 是实际 adb.exe，`$serial` 是已向客户确认的完整目标，`$apk` 为本地文件。命令由 Agent 执行。没有 Python 可用 Configure 或系统命令，单文件版走文末备用路径。

```powershell
py -3 -B "$kit/scripts/first_run.py" doctor
py -3 -B "$kit/scripts/first_run.py" doctor --devices --adb "$adb"
py -3 -B "$kit/scripts/device.py" --adb "$adb" register --serial "$serial" --confirm-g2
py -3 -B "$kit/scripts/device.py" --adb "$adb" check --serial "$serial"
py -3 -B "$kit/scripts/device.py" --adb "$adb" deploy --serial "$serial" --apk "$apk"
```

先检查，再按需逐行执行。register 只在用户确认了这副眼镜后运行，写入电脑本地设备登记，默认在本机用户的 G2Pilot 目录，身份字段存摘要，连接地址仅供本机选设备。共用电脑可用全局参数 `--registry <个人独立目录>`。仅 Engine 使用 deploy，已安装时直接从桌面启动。其他包走 device.md 的指定目标流程。在已经授权的电脑上，查询结果显示多个目标时不要用首行猜测。拒绝授权、企业策略阻止或身份变化时先恢复正确连接。

## 从零编译烟花

使用 Windows x64。先确认工作目录是可写的新目录，预留 Editor、Android 模块、SDK、Library 和 Gradle 缓存空间。检查 `git --version`、`git lfs version`。如缺少，用 [Git for Windows](https://gitforwindows.org/) 和 [Git LFS](https://git-lfs.com/) 的正式发行版。无需在 GitHub 注册。使用 [公开工程](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/tree/11cbcce4405872be2e48a6ee26ab88ba3765ba40) 及其对应 [Unity 2022.3.62f3](https://unity.com/releases/editor/whats-new/2022.3.62f3)，修订 96770f904ca7。沿用当前客户的授权，在本人终端或 Unity Hub 登录、激活；不可代客户接受许可或选择许可类别。

构建基线为 Android Build Support、OpenJDK 11.0.14.1、NDK r23b、Build Tools 34.0.0、SDK Platform 34 和 35、Platform Tools 参考版本 32.0.0。Gradle 模板显式使用 compileSdkVersion 34，项目目标 35，最低 30。启用 IL2CPP、ARM64。使用 Editor 自带工具。这个 Windows 版的 Gradle 入口是 AndroidPlayer/Tools/gradle/lib/gradle-launcher-7.5.1.jar，缺少 bin/gradle.bat 属于正常布局。无需另装系统 Gradle。源码恢复后，Unity 首次导入、UPM 和 Gradle 仍可能联网。

安装器可能通过 Windows 系统组件安装 .NET Framework 3.5（NetFx3）。若进度停在 Installing playback engines，检查所属安装进程和 DISM 是否仍在运行，确认系统盘空间及 Windows 更新进度。保留运行中的进程，不要启动第二个安装程序。首次构建时，观察本次 Editor.log 的包解析、脚本编译、首次资源导入、场景生成、IL2CPP、Gradle 和 BuildReport。中间的构建图重算、单条警告不能单独判定整个构建失败。以最终退出码、对应产物和校验结果为准。

<!-- kit-only -->
完整 Skill 采用 Python 3.8+ 标准库。先实际运行 `py -3 --version`，用能工作的 `python.exe` 替换示例中的 `py -3` 也可。仅有应用商店占位符时可用 [Python 官方发行版](https://www.python.org/downloads/windows/) 或下方手动路径。在 PowerShell 里，令 $kit 为实际含 SKILL.md 的目录，$work 为本次试验独立短路径，两者不要嵌套。所有命令均由 Agent 根据状态选用。

```powershell
$work = 'D:\G2\trial'
py -3 -B "$kit/scripts/first_run.py" doctor
py -3 -B "$kit/scripts/first_run.py" plan fireworks
py -3 -B "$kit/scripts/first_run.py" build fireworks --work "$work"
```

build 是可恢复的主入口。首次获取公开 SDK，在 $work 下生成 sdk 干净基线和 fireworks 应用副本。烟花源码和场景生成器已经放进副本，.unity 场景在真正调用 Editor 时生成。无需另找 unitypackage。程序会核对 17 个 LFS 文件和 46 条包锁、固定 Git 依赖。已有非默认目录的 Editor 时附加 `--editor "完整的 Editor\Unity.exe 路径"`。只想准备工程时用 stage 代替 build。切换 imu、rgb 时直接替换目标名即可。不要在基线工程中修改代码。

若退出 3 且状态为 needs_unity，工程准备已完成。检查 setup 的 planExit、license 和 editor。缺 Editor 时自动取固定摘要的官方 Unity CLI，获取约 5.62 GB 安装计划。优先运行套件命令，不要自行拼接下载参数。CLI 1.1.0 的 --download-directory 指定独立安装目录，和 --download-only 互斥。遇到 INVALID_COMMAND_ARGS 时回到下方入口。无需提前下载单独的安装器。第一条为无人值守阻塞检查；其余两条在用户面前的本机交互窗口由本人接管。先完成当前阻塞项，避免并行运行多个安装器。仅用户本人可接受 Google SDK/NDK 条款和 UAC 提示。

```powershell
py -3 -B "$kit/scripts/unity_setup.py" --work "$work" --install
py -3 -B "$kit/scripts/unity_setup.py" --work "$work" --install --open-window
py -3 -B "$kit/scripts/unity_setup.py" --work "$work" --login --open-window
```

本机 Agent 的终端可能不支持交互。用户已要求安装并愿意亲自授权时，使用 --open-window 在 Windows 桌面打开单独窗口。返回 window_started 和退出码 3 表示窗口已发起，检查 pid 是否仍在运行，并等 receipt 路径出现结果。登录和安装分开进行，一次只提示用户处理一个窗口。已在用户自己的可交互终端时，安装可改用 --install --interactive，登录只用 --login。不要把登录链接、用户名、验证码或凭据写到试验记录。

下载缓存可能使用系统盘，即使 Editor 目标在其他盘也需预留空间。下载结束后检查 Windows 的权限提示，若出现请本人核对签名并作决定。安装程序遇到 UAC 时暂时不写入 Editor 文件，不能据此推断下载卡死。若关闭提示或超时，保留缓存，检查安装进程、退出码和目标目录，用户愿意继续时才重开。不要自动同意条款、绕过系统授权、强制覆盖残留安装或同时运行多个安装器。

实测遇到 WINDOWS_ELEVATION_CANCELLED_OR_TIMEOUT 时，子模块显示“父编辑器安装失败”属于同一原因。CLI 1.1.0 的 --resume 也不能和 --download-directory 同用。原样重跑可能重新下载约 5.62 GB，并出现带 (1) 后缀的副本。先检查旧缓存。若需重新下载，原有文件保留，预留系统盘空间。先处理安装再登录，避免两个交互窗口同时等待。SIGN_IN_INCOMPLETE 时不要复用旧链接，确认本人在电脑前后重新通过 --login 打开浏览器。若手动关掉窗口且没有回执，复查进程与实际安装状态，不把空回执当成成功。

### 已确认协议但安装中断时复用缓存

只在用户已亲自确认本次 SDK/NDK 等适用条款并要求继续后，使用相同版本的缓存。无法确认时留在官方交互安装流程里。Windows 下查看本次安装使用的 `$env:APPDATA\UnityHub\downloads\portable-*`。令 $cache 指向实际装有本版文件的文件夹，可以是受信任下载所在路径。确认现存进程已经结束后执行。逐步检查，遇到有效的已有组件就跳过对应安装。绝不同时运行两个安装器。

```powershell
$root = Join-Path $work 'editors\2022.3.62f3'
$android = Join-Path $root 'Editor\Data\PlaybackEngines\AndroidPlayer'
& "$kit/scripts/cached_installer.ps1" -Work $work -Cache $cache -Component Editor -Install
& "$kit/scripts/cached_installer.ps1" -Work $work -Cache $cache -Component Android -Install
py -3 -B "$kit/scripts/android_archives.py" --cache "$cache" --android "$android" --install
py -3 -B "$kit/scripts/unity_env.py" check --project "$work/sdk" --editor "$root/Editor/Unity.exe"
```

去掉 -Install 或 --install 可先校验而不安装。两个 EXE 都要校验 SHA-256 和发布者签名，Windows 权限提示由用户本人核对。Editor 安装初期就会出现 Unity.exe，需等安装进程结束并核对退出码与版本，才能继续安装 Android 模块。模块安装成功后再补齐 9 个 ZIP 的 JDK、NDK 与 SDK。校验不符时保留已有文件，切回同版本官方安装器或新的工位。

### 登录成功后许可证仍不可用

CLI 返回 signedIn=true 只说明已经登录。即使 license activate 报成功，仍可能没有激活任何产品。以 license status 的 active、Hub 许可状态及 Editor 的真实运行结果分别核对。若已登录但 active=false，打开 Unity Hub 的“管理许可证 → 添加许可证”，由本人选择适用许可并确认。不要代选方案、签署协议、索要序列号或重复登录。Hub 首次设置中的最新 Editor 可以跳过。Windows 版可通过 [Unity 官方下载](https://unity.com/download) 安装已签名的 Hub，旧版固定 EXE 下载地址可能返回 404。

安装到 $work 下的 editors/2022.3.62f3 后，按用户已有许可在本机完成激活。只在未登录且需要登录时才打开登录窗口。在浏览器中登录后再检查 active 与 signedIn。已登录但许可仍未激活时，按实际组织席位通过 [Unity Hub 许可管理](https://docs.unity.com/en-us/hub/manage-license) 或团队授权管理员处理。若已有批准的 Hub 工位，可由 Hub 安装指定版本及 Android 子模块。回到本轮同一个 $work 再次运行 build。已存在的工程会先核对套件来源与脚本，保留改动，不覆盖旧包。使用实际输出目录中 runs 下本轮的 Editor.log、APK 和 receipt.json；只有 apk_verified 才表明通过后置验证。退出 2 时用实际错误定位，不用模拟 Editor、空 ZIP 或现成 APK 代替构建。

构建用户指定的公开 SDK 分类入口时，用新的独立路径，避免与烟花试验或其他项目混用。

```powershell
py -3 -B "$kit/scripts/unity_env.py" prepare --project "$work\hub-sdk"
py -3 -B "$kit/scripts/unity_env.py" build --project "$work\hub-sdk" --editor "$editor" --scene hub --out "$work\Hub-01.apk"
```

第二行需使用实际 Editor 路径。viewer 与 hub 使用同一默认 Android ID，预先检查升级或共存要求。官方示例构建结果需补充下文的签名与包名核查。
<!-- end-kit -->

## 无脚本路径和用户改写

单文件版直接使用本节。先设定 $sdk 为全新的基线目录、$project 为另一独立应用工程目录。准备工具及获授权的精确 Editor 后，把 $editor 设为实际 Unity.exe 路径。没有 Editor 时也可先完成下面的 Git 与文件准备。逐条核对退出码。

```powershell
git clone --no-checkout --depth 1 --branch dev/4.2 https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK.git "$sdk"
git -C "$sdk" lfs install --local
git -C "$sdk" fetch --depth 1 origin 11cbcce4405872be2e48a6ee26ab88ba3765ba40
git -C "$sdk" checkout --detach 11cbcce4405872be2e48a6ee26ab88ba3765ba40
git -C "$sdk" lfs pull
git -C "$sdk" lfs fsck
git -C "$sdk" rev-parse HEAD
```

核对 .aar 和 4 个 MRTK 2.8.3 .tgz 均为实体，检查 ProjectVersion。把 Assets、Packages、ProjectSettings 复制到新的 $project 中。分别把 Packages/manifest.json、Packages/packages-lock.json 里的 com.coplaydev.unity-mcp Git 引用的 #main 固定为锁文件中 hash 对应的 #30d22075093d1d35dfb0091c1c7550e9ad948577，保留其他依赖和路径。客户无需另外运行 MCP 服务。

将本文件末尾或 Skill 里的源码块原样写入下列目标，按 UTF-8 保存。每个实验用独立副本。公共构建器写入 `Assets/Editor/G2PilotBuild.cs`，来源为 `scripts/unity/Editor/PilotBuild.cs`。

- 烟花需另写 `Assets/G2Starter/G2Fireworks.cs` 与 `Assets/G2Starter/Editor/G2FireworksBuilder.cs`，内容来自同名源码。使用下方的烟花方法。此入口会创建场景。
- IMU 或 RGB 只加入其中一个探针 `Assets/G2ImuProbe.cs` 或 `Assets/G2RgbProbe.cs`。将方法改为 `G2PilotBuild.Perform`，另设环境变量 G2_BUILD_SCENE 为 `Assets/XRFoundation/SampleScenes/MRTK2/Scenes/MRTK2.unity`。使用新输出路径。
- 分类入口只加入公共构建器，调用 `G2PilotBuild.Perform`，设置 G2_BUILD_SCENE 为 `Assets/XRFoundation/SampleScenes/SDKSampleHub/Scenes/SDKSamples.unity`。相机面板可改为 `Assets/XRFoundation/SampleScenes/Viewer/Scenes/Viewer.unity`。

```powershell
$env:G2_BUILD_APK = 'D:\G2\output\G2StarterFireworks-01.apk'
$log = Join-Path $project 'fireworks-01.log'
$argsUnity = '-batchmode -quit -buildTarget Android -projectPath "' + $project + '" -executeMethod G2FireworksBuilder.BuildApk -logFile "' + $log + '"'
$job = Start-Process -FilePath $editor -ArgumentList $argsUnity -WindowStyle Hidden -PassThru -Wait
if ($job.ExitCode -ne 0 -or !(Test-Path -LiteralPath $env:G2_BUILD_APK)) { throw "检查 $log" }
Get-FileHash -LiteralPath $env:G2_BUILD_APK -Algorithm SHA256
```

APK 与日志使用本次未占用的新路径。核对 Editor.log 本次 BuildReport 成功、无错误。以 Android Build Tools 的 aapt dump badging 核对包名、启动 Activity top.xv.xrlib.launcher.XvARLauncher、最低 API 30、目标 35 和仅 arm64-v8a，以 apksigner verify --print-certs 核对签名和证书指纹，检查 ZIP 完整性及 ARM64 的 libil2cpp.so、libunity.so 和 libXvXRRenderPlugin.so。签名验证通过只能说明包签名有效，外发还需 HMS 确认发布身份。没有发生设备运行时不报告观察到烟花。

对教学版烟花，复查 APK 的 assets/bin/Data/globalgamemanagers 中有 Assets/G2Starter/G2Fireworks.unity，level0 中有 G2 Fireworks，IL2CPP 元数据中有 G2Fireworks。默认标题为 Hello! World，客户改过标题时以实际需求验收。把签名类型、实际文件大小和 APK 内声明的权限名称记录在验包回执。采用调试证书的包仅供测试。若收到 Illegal byte sequence 或 no AndroidManifest.xml，先核对 ZIP。Windows 版 aapt 34 可能无法打开含中文的绝对路径。使用独立临时目录及纯英文文件名，核验副本摘要一致后重试。

本版公开 SDK 工程即使只构建烟花，合并清单也可能包含相机、录音、位置、存储及设备管理等声明。声明不表示系统已经授予该权限，也不代表烟花用到了该能力。首次实编的日志还出现过 HandMenu_Small、rgbrecord 挂载脚本缺失提示。记录这些警告，报告当前场景及眼镜实机验证状态。避免为消除警告而直接改写 SDK 基线。

<!-- kit-only -->
复查已生成的烟花 APK 时执行下列命令，$editor 是实际 Unity.exe 路径，$apk 是待核验文件。不要因为回执显示 apk_verified 就把第三方现成包记作本次编译成功。关联本轮成功的 Editor.log、原始 receipt.json 和一致的 SHA-256 后再确认构建来源。

```powershell
py -3 -B "$kit/scripts/first_run.py" verify fireworks --editor "$editor" --apk "$apk"
```
<!-- end-kit -->

只有无法运行上文的定制工具时，在烟花工程副本中改 G2Fireworks.cs 里的 Title 与 DurationSeconds，使用本节的显式 Editor 命令重建，保留原件；核对代码是否另设淡出时长。字形超出程序自带字符集时先提供有授权的新字形。若需回到原始试验，为 build 选择新的工作目录。


