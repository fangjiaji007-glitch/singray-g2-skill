<p align="center"><strong>English</strong> &nbsp;·&nbsp; <a href="README.ja.md">日本語</a> &nbsp;·&nbsp; <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">
  <a href="https://www.hms-global.com/en/service/singray-ar"><img src="docs/assets/singray-g2.png" alt="SiNGRAY G2 AR glasses by HMS, for Unity and Android" width="100%"></a>
</p>

<p align="center"><a href="https://www.hms-global.com/en">HMS website</a> &nbsp;·&nbsp; <a href="https://www.hms-global.com/en/service/singray-ar">G2 glasses</a> &nbsp;·&nbsp; <a href="https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK">SDK</a> &nbsp;·&nbsp; <a href="https://github.com/fangjiaji007-glitch/singray-g2-skill/releases">Releases</a></p>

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
      <td><a href="https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.0/G2-First-Run-0.4.0-en-Full.zip"><strong>Download ZIP</strong></a></td>
    </tr>
    <tr>
      <td><a href="SDK%20Sample/README.md"><strong>SDK Sample</strong></a></td>
      <td>Choose from 100 SDK checks</td>
      <td><a href="SDK%20Sample/en/02-motion.md#test-18-1">Test the IMU</a></td>
    </tr>
    <tr>
      <td><a href="Samples/README.md"><strong>Samples</strong></a></td>
      <td>Customize a Unity app</td>
      <td><a href="Samples/Fireworks/README.md">Fireworks</a></td>
    </tr>
  </tbody>
</table>

## Quick start

Use **Windows x64** with **Python 3.8+**. The [Full ZIP v0.4.0](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.0/G2-First-Run-0.4.0-en-Full.zip) (255 MiB) includes the skill, sample source and a reference APK. For a source build you also need Git, Git LFS and a licensed Unity Editor.

1. Compare the ZIP digest with [SHA256SUMS.txt](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.0/SHA256SUMS.txt), then extract the entire archive.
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
Get-FileHash .\G2-First-Run-0.4.0-en-Full.zip -Algorithm SHA256
```

Private release links require repository access. You can also obtain the archive and a trusted checksum directly from your provider. No HMS developer account is required. The installer copies one language edition and leaves existing installations with different content untouched. Back up the old copy outside the skill directory before upgrading.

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

With Node.js and Git read access, run one command from your project. The [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) copies the default branch. Back up any same-name skill before using `-y`.

[Codex](https://developers.openai.com/codex/skills/)

```powershell
npx --yes skills@1.10.1 add fangjiaji007-glitch/singray-g2-skill --skill g2-first-run-en --agent codex --copy -y
```

[Claude Code](https://code.claude.com/docs/en/skills)

```powershell
npx --yes skills@1.10.1 add fangjiaji007-glitch/singray-g2-skill --skill g2-first-run-en --agent claude-code --copy -y
```

The lightweight install and GitHub’s automatic source ZIP include the sample source and reference checks. Only the Full release ZIP includes the prebuilt APK.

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

The SDK Sample catalog contains [82 bundled checks](skills/g2-first-run-en/references/probes.md) and 18 additions. Open [SDK Sample](SDK%20Sample/README.md) separately when using the v0.4.0 ZIP. The [verification record](SDK%20Sample/Verification.md) covers offline prompt and source checks. Device performance needs separate testing.

> **Before installing an APK**
> The SDK declares camera, microphone and location permissions. Debug builds share `com.singray.starter.fireworks`. Confirm the target, signing certificate, permissions and existing data before deployment. Never uninstall automatically.

<details>
<summary>Troubleshooting and issue reports</summary>

- If Windows reports a locked file or error 267, close archive previews and extract to a new short path. The installer retries temporary locks for up to 15 seconds.
- Unity’s Android extension may scan devices and stop the ADB server on exit. If another debugging session must stay active, use a separate workstation.
- To report an issue, include the skill, Unity and SDK versions, steps, expected result and a redacted error. Omit serial numbers, credentials, pairing codes and customer recordings.

</details>

---

[Build guide](skills/g2-first-run-en/references/build.md) · [Sample index](skills/g2-first-run-en/references/examples.md) · [Measurements](skills/g2-first-run-en/references/measure.md) · [Contributing](CONTRIBUTING.md) · [Issues](https://github.com/fangjiaji007-glitch/singray-g2-skill/issues)

<sub>Product image from the <a href="https://prtimes.jp/main/html/rd/p/000000015.000110128.html">HMS SiNGRAY G2 announcement</a>.</sub>
