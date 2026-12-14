<p align="center"><strong>English</strong> &nbsp;·&nbsp; <a href="README.ja.md">日本語</a> &nbsp;·&nbsp; <a href="README.zh-CN.md">简体中文</a></p>

<h2 align="center"><a href="START-HERE.md">Send this link to your AI agent and build your first G2 app</a></h2>

**[You can skip the docs for now. We wrote this project for AI coding agents. Send the message below to Codex, Gemini, Claude or your preferred agent. It can guide you through setup and your first demo. Then describe what you want to make next in your own words.](START-HERE.md)**

<strong><a href="https://github.com/fangjiaji007-glitch/singray-g2-skill/issues/new">Need help? Open a report in Issues with as much detail as possible, including your steps, versions and full error message. Remove sensitive information before posting. The author will reply as soon as possible.</a></strong>

<p align="center"><a href="https://github.com/fangjiaji007-glitch/singray-g2-skill/issues/new"><img src="docs/assets/open-issue-en.svg" width="204" height="44" alt="Open an issue"></a></p>

```text
https://github.com/fangjiaji007-glitch/singray-g2-skill
Read this project and walk me through setting up my environment, building the first G2 fireworks demo from source and verifying the build.
```

<p align="center">
  <a href="https://www.youtube.com/watch?v=xsqhoHyesOI"><img src="docs/assets/g2-video.svg" alt="Watch the SiNGRAY G2 introduction on YouTube (English)" width="100%"></a>
</p>

<h2 align="center"><a href="START-HERE.md">📖 Start here · Build your first G2 app with AI →</a></h2>

<table align="center">
  <tr>
    <th width="430"><a href="https://hms-g2-launch-partner-packagepack.pages.dev/#launch100">Explore G2 Launch 100 ↗</a></th>
    <th width="430"><a href="https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK">Open the G2 Native SDK ↗</a></th>
  </tr>
  <tr>
    <td>See how the first 100 companies can join the G2 pre-order program and what membership includes.</td>
    <td>Get the Android libraries, follow the Unity setup guide and explore sensor APIs and sample scenes.</td>
  </tr>
</table>

<p align="center"><a href="https://www.hms-global.com/en">HMS website</a> &nbsp;·&nbsp; <a href="https://www.hms-global.com/en/service/singray-ar">G2 glasses</a> &nbsp;·&nbsp; <a href="https://github.com/fangjiaji007-glitch/singray-g2-skill/releases">Releases</a></p>

# G2 First Run

Use Codex or Claude Code to set up your SiNGRAY G2, check a sensor or build a Unity app from a plain-language request. You can build your first Android APK before the glasses arrive.

<table>
  <thead>
    <tr>
      <th width="185">Guide</th>
      <th width="460">Task</th>
      <th width="215">First step</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="skills/g2-first-run-en/SKILL.md"><strong>G2 Skill</strong></a></td>
      <td>Set up your PC and pair your G2</td>
      <td><a href="https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.1-lite/G2-First-Run-0.4.1-en-Lite.zip"><strong>Download ZIP</strong></a></td>
    </tr>
    <tr>
      <td><a href="SDK%20Sample/README.md"><strong>SDK Sample</strong></a></td>
      <td>Choose from 100 SDK checks</td>
      <td><a href="SDK%20Sample/en/02-motion.md#test-18-1">Test the IMU</a></td>
    </tr>
    <tr>
      <td><a href="Demo/README.md"><strong>Demo</strong></a></td>
      <td>Customize a Unity app</td>
      <td><a href="Demo/Fireworks/README.md">Fireworks</a></td>
    </tr>
  </tbody>
</table>

## Repository layout

```text
singray-g2-skill/
├── README*.md                    # Home pages in three languages
├── START-HERE*.md                # Beginner guide · EN / 中文 / 日本語
├── SDK Sample/                   # 100 SDK test prompts
│   ├── README*.md                # Find tests by feature
│   ├── en/, ja/, zh/             # 9 topics per language, including motion, camera and depth
│   └── Verification*.md          # Offline review of prompts and source code
├── Demo/                         # App walkthroughs
│   ├── README*.md                # Example index
│   └── Fireworks/                # Build the fireworks demo and change text, colors and duration
├── skills/                       # Skills for Codex and Claude Code
│   └── g2-first-run-{en,ja,zh}/  # Choose one language. Each package contains the following
│       ├── SKILL.md              # Instructions the agent reads first
│       ├── Install-*.cmd         # Windows installers for each agent
│       ├── references/           # Pairing, builds, examples, measurements and 82 checks
│       ├── assets/               # C# source for fireworks, IMU and RGB camera examples
│       ├── scripts/              # Setup, build and device check scripts and settings
│       └── files.json            # Package file list
├── docs/assets/                  # Home page images
├── tools/                        # Maintainer scripts for customization, tests and releases
└── CONTRIBUTING.md               # Translation and release checklist
```

## Quick start

Use **Windows x64** and **Python 3.8+**. The [English Lite ZIP v0.4.1](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.1-lite/G2-First-Run-0.4.1-en-Lite.zip) contains the skill, Fireworks source and reference checks. Build the APK locally with Git, Git LFS and a licensed Unity Editor.

1. Compare the ZIP digest with [SHA256SUMS.txt](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.1-lite/SHA256SUMS.txt), then extract the entire archive.
2. Double-click `Install-Codex.cmd` or `Install-Claude-Code.cmd`. This installs the skill for the current user.
3. Start a new local session. Select `$g2-first-run-en` in Codex or `/g2-first-run-en` in Claude Code and paste the request below.

```text
Check this PC and build the default fireworks from source.
Run all seven checks. If they pass, create a second APK.
Set the title to G2 SKY and use two colors for the fireworks,
sky blue #35C8FF and violet #AB68FF.
Play for 9 seconds including the fade.
Keep both APKs and tell me where to find the build records.
Do not connect the glasses yet.
```

**Expected result**　The agent returns paths to `G2StarterFireworks.apk` and `G2CustomFireworks.apk`. Check the title, colors and timing on the glasses separately.

<details>
<summary>Verify the ZIP, upgrade or install for a single project</summary>

From the download folder, run the following command in PowerShell. Match its SHA-256 to the line for your language.

```powershell
Get-FileHash .\G2-First-Run-0.4.1-en-Lite.zip -Algorithm SHA256
```

Download the ZIP without signing in to GitHub or registering with HMS. The installer copies one language edition and leaves existing installations with different content untouched. Back up the old copy outside the skill directory before upgrading.

For a project-only install, replace `D:\G2Demo` with your existing project folder. Run one command from the extracted skill directory.

```powershell
py -3 -B scripts/install.py --agent codex --project "D:\G2Demo"
```

```powershell
py -3 -B scripts/install.py --agent claude-code --project "D:\G2Demo"
```

Other local agents can follow the extracted [SKILL.md](skills/g2-first-run-en/SKILL.md).

</details>

<details>
<summary>Install the lightweight skill with one command</summary>

With Node.js and Git installed, run one command from your project. The [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) copies the default branch. Back up any same-name skill before using `-y`.

[Codex](https://developers.openai.com/codex/skills/)

```powershell
npx --yes skills@1.10.1 add fangjiaji007-glitch/singray-g2-skill --skill g2-first-run-en --agent codex --copy -y
```

[Claude Code](https://code.claude.com/docs/en/skills)

```powershell
npx --yes skills@1.10.1 add fangjiaji007-glitch/singray-g2-skill --skill g2-first-run-en --agent claude-code --copy -y
```

The command and the Lite ZIP install the same skill. Both include the build checks. Neither includes a prebuilt APK.

</details>

## Build compatibility

| Component | Tested configuration |
| --- | --- |
| Development PC | Windows x64 · Python 3.8+ · Git · Git LFS |
| Unity Editor | **2022.3.62f3** · Android Build Support · SDK · NDK · OpenJDK |
| G2 Native SDK | [4.2.0.2 · `11cbcce`](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/tree/11cbcce4405872be2e48a6ee26ab88ba3765ba40) · [API reference](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Docs/API-Reference.md) |
| Build target | Android ARM64 · IL2CPP · min API 30 · target API 35 |

First-time setup needs internet access to download dependencies. Complete Unity sign-in, licensing and system prompts yourself. Allow room on both the project and system drives.

<details>
<summary>Read the build results</summary>

- `environment_verified` in `environment.json` confirms a local build and seven checks. Checking the reference APK alone verifies file integrity.
- `custom_apk_verified` in `custom.json` confirms the scene title and configuration markers. Titles accept 1–32 printable ASCII characters. Durations are 5–300 seconds including a 1.6-second fade.
- Missing-script warnings were observed for `HandMenu_Small` and `rgbrecord`. Check the affected scenes on hardware. The digest and debug certificate may vary between builds.

</details>

## Try a feature on G2

Once the glasses are ready, open the [pairing guide](skills/g2-first-run-en/references/device.md) or ask your agent to guide you through a single check.

[Physical keys](SDK%20Sample/en/02-motion.md#test-38-1) · [RGB preview](SDK%20Sample/en/03-camera.md#test-x18) · [Tabletop detection](SDK%20Sample/en/05-space.md#test-x10) · [AprilTag placement](SDK%20Sample/en/06-tags.md#test-30-1)

The SDK Sample catalog contains [82 bundled checks](skills/g2-first-run-en/references/probes.md) and 18 additions. Open [SDK Sample](SDK%20Sample/README.md) separately when using the v0.4.1 ZIP. The [verification record](SDK%20Sample/Verification.md) covers offline prompt and source checks. Device performance needs separate testing.

> **Before installing an APK**
> The SDK declares camera, microphone and location permissions. Debug builds share `com.singray.starter.fireworks`. Confirm the target, signing certificate, permissions and existing data before deployment. Never uninstall automatically.

## [📖 Start here · Build your first G2 app with AI →](START-HERE.md)

Each step includes a prompt to send your agent and a way to check the result. Pick up where you are.

[Install the skill](START-HERE.md#s1)　·　[Build your first APK without glasses](START-HERE.md#s4)　·　[Test on G2](START-HERE.md#s6)

<details>
<summary>Troubleshooting and issue reports</summary>

- If Windows reports a locked file or error 267, close archive previews and extract to a new short path. The installer retries temporary locks for up to 15 seconds.
- Unity’s Android extension may scan devices and stop the ADB server on exit. If another debugging session must stay active, use a separate workstation.
- To report an issue, include the skill, Unity and SDK versions, steps, expected result and a redacted error. Omit serial numbers, credentials, pairing codes and customer recordings.

</details>

---

[Build guide](skills/g2-first-run-en/references/build.md) · [Sample index](skills/g2-first-run-en/references/examples.md) · [Measurements](skills/g2-first-run-en/references/measure.md) · [Contributing](CONTRIBUTING.md) · [Issues](https://github.com/fangjiaji007-glitch/singray-g2-skill/issues)

<sub>Product image from the <a href="https://prtimes.jp/main/html/rd/p/000000015.000110128.html">HMS SiNGRAY G2 announcement</a>.</sub>
