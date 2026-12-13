**English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# SiNGRAY G2 First Run

Use your coding agent to set up a G2, try a sample, or turn a short description into a new fireworks APK. You can build the first app before the headset arrives. No HMS developer account is required.

## Start here

Choose a goal. Install the skill for a first session or jump to a prompt in an existing setup.

| Section | Goal |
|---|---|
| [G2 Skill](skills/g2-first-run-en/SKILL.md) | Install, pair, pin Unity and build an APK from source |
| [SDK Sample](SDK%20Sample/README.md) | Check one capability at a time. Try head motion, RGB or planes |
| [Samples](Samples/README.md) | Recreate or adapt small apps and use the sharing template |

[Native SDK 4.2.0.2](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/tree/11cbcce4405872be2e48a6ee26ab88ba3765ba40) · [API reference](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Docs/API-Reference.md) · [Checks and limitations](SDK%20Sample/Verification.md)

HMS-Unity maintains the SDK separately. When installing only a skill or downloading the v0.4.0 ZIP, open the prompt directories here separately.

## Install one language

### Full ZIP · recommended for a first build

1. Get the [English Full ZIP, about 255 MiB](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.0/G2-First-Run-0.4.0-en-Full.zip) and [SHA256SUMS.txt](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.0/SHA256SUMS.txt). Access to a private release requires repository access. You can also obtain the ZIP and a trusted checksum directly from your provider and skip the GitHub account.
2. In Windows PowerShell run `Get-FileHash .\G2-First-Run-0.4.0-en-Full.zip` and compare the result to the matching line. Extract the entire ZIP. The installers require Python 3.8 or later.
3. Double-click **Install-Codex.cmd** or **Install-Claude-Code.cmd**. This copies one skill to your personal skills directory. If you have a different edition with the same name, back it up outside the skills directory first.
4. Open a new local session. In Codex use `$g2-first-run-en`. In Claude Code use `/g2-first-run-en`. If the agent does not detect it, point it to the extracted `SKILL.md` and ask it to follow the guide.

For a project-only installation, run `py -3 -B scripts/install.py --agent codex --project "D:\G2Demo"` from the extracted skill directory. Choose an existing project folder. Substitute `claude-code` for Claude Code.

### Lightweight GitHub installation

If you already have Node.js, Git and read access to the repository, choose one command in a fresh project directory. The third-party [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) copies the chosen skill from the default branch. Back up any existing skill of the same name before using `-y`.

**[Codex](https://developers.openai.com/codex/skills/)**
```powershell
npx --yes skills@1.10.1 add fangjiaji007-glitch/singray-g2-skill --skill g2-first-run-en --agent codex --copy -y
```
**[Claude Code](https://code.claude.com/docs/en/skills)**
```powershell
npx --yes skills@1.10.1 add fangjiaji007-glitch/singray-g2-skill --skill g2-first-run-en --agent claude-code --copy -y
```

Both editions include the source, toolchain pins and reference criteria. Only the Full release asset contains a prebuilt reference APK. GitHub's automatic source archive contains the lightweight editions. First-time setup may download tools and the [pinned public SDK](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/tree/11cbcce4405872be2e48a6ee26ab88ba3765ba40).

## Ask for your first app

> I have never used G2 or Unity. Check this computer, build the default fireworks from source and verify the result. Then change the title to G2 SKY, use only sky blue #35C8FF and violet #AB68FF, and finish after 9 seconds including the fade. Keep both APKs and show me the paths, checks and any remaining limitations. Skip the headset for now.

- Building requires a local agent that can run commands on Windows x64, Git, Git LFS, Python 3.8+ and a licensed Unity 2022.3.62f3 with Android Build Support, SDK, NDK and OpenJDK. Use a short writable path with plenty of disk space. Handle sign-in, licenses and system approvals yourself.
- Look for `environment_verified` with seven checks in `environment.json`. Checking a prebuilt APK alone only establishes file integrity. The customized build should have `custom_apk_verified` in `custom.json` beside the new `G2CustomFireworks.apk`. Use 1–32 printable ASCII characters for the title and 5–300 seconds including the final 1.6-second fade.
- The file digest and debug certificate can differ across builds. The scene title and timing/color markers can be checked in the APK. Confirm visuals, elapsed time, tracking and performance separately on the G2.
- The test apps are debug signed. The SDK declares permissions including camera, microphone and location. All variants share `com.singray.starter.fireworks`. Confirm the device, permissions and existing data before installation. If signatures differ, avoid overwriting or automatically removing an installed app.

## Explore further

[Unboxing and pairing](skills/g2-first-run-en/references/device.md) · [Unity builds](skills/g2-first-run-en/references/build.md) · [Sample index](skills/g2-first-run-en/references/examples.md) · [82 test cards](skills/g2-first-run-en/references/probes.md) · [Measurements](skills/g2-first-run-en/references/measure.md) · [Maintainer guide](CONTRIBUTING.md)

Try “Guide me through opening the first demo, one step at a time” or “Measure head movement for 10 seconds and explain each column.”

## Two Windows checks

- A large APK can briefly be held open by another program. The installer retries moving the verified directory for up to 15 seconds. If Windows still reports a locked file or error 267, close any open archive previews, extract to a fresh short local path and retry. Keep your existing skill until installation succeeds.
- Unity's Android extension may scan ADB devices and stop the ADB server when the Editor closes, even in build-only mode. Use a separate workstation if another debugging session must remain uninterrupted. A build alone never confirms headset behavior.
