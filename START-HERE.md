**English** · [简体中文](START-HERE.zh-CN.md) · [日本語](START-HERE.ja.md)　 | 　[Back to the project](README.md)

# Start here · Build your first G2 app with AI

**SiNGRAY G2 First Run · v0.4.1 Lite**

## Why we built this skill

If you’ve used an AI coding agent, you can start exploring G2 with a question like “What can the glasses measure when I turn my head?” We built this skill so you can try an idea in your own words without first studying Unity or digging through SDK documentation.

The skill gives your agent G2 instructions, examples and check scripts. You describe the goal. The agent looks up the relevant material, prepares a program and helps you interpret the result. When an API limit matters, you can look up that specific page together.

> New here? Start at step 1 and send the prompts under “Send to your agent” to your local agent. You can finish step 5 without glasses. Already have G2 and an installed app? Go to [step 6](#s6).

1. [Find the right download](#s1)
2. [Load the skill](#s2)
3. [Check your computer](#s3)
4. [Build your first APK](#s4)
5. [Describe your own fireworks](#s5)
6. [Test on the glasses](#s6)
7. [Choose the next test](#s7)

<a id="s1"></a>

## 1 · Find the right download

Open [GitHub · SiNGRAY G2](https://github.com/fangjiaji007-glitch/singray-g2-skill). The README is the front page. Click a folder to explore it or the repository name to return. One language ZIP is enough. You can skip signing in to GitHub, cloning the repository and learning Git commands.

Use [Demo](Demo/README.zh-CN.md) to adapt an app like Fireworks. Open [SDK Sample](SDK%20Sample/README.zh-CN.md) for a single feature such as the camera or head motion. [skills](https://github.com/fangjiaji007-glitch/singray-g2-skill/tree/main/skills) holds agent instructions and scripts. Maintainers use [tools](https://github.com/fangjiaji007-glitch/singray-g2-skill/tree/main/tools) for testing and packaging.

1. In [Releases](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/tag/v0.4.1-lite), expand Assets for v0.4.1-lite. Or download [G2-First-Run-0.4.1-en-Lite.zip](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.1-lite/G2-First-Run-0.4.1-en-Lite.zip) and [SHA256SUMS.txt](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/download/v0.4.1-lite/SHA256SUMS.txt) here. Code → Download ZIP gives you the whole repository, and Source code is a source snapshot.
2. Type `powershell` in the download folder’s address bar and press Enter. Run the command below. Compare every character in Hash with the entry for that ZIP in the list. Letter case can differ.

```powershell
Get-FileHash .\G2-First-Run-0.4.1-en-Lite.zip -Algorithm SHA256
```

> **✓ Check your result**　If the values match, right-click the ZIP and choose Extract All. Find SKILL.md beside two Install files. If they differ, stop and download the same release again.

<a id="s2"></a>

## 2 · Load the skill

Use Windows x64, Python 3.8 or later and either Codex or Claude Code with access to local files and commands. A web chat can explain the steps. To inspect this computer, start a local session.

Double-click only the installer for your agent. Note the destination printed in the window. This copies the skill into your user folder. Unity comes later.

Codex　`Install-Codex.cmd` → `$g2-first-run-en`

Claude Code　`Install-Claude-Code.cmd` → `/g2-first-run-en`

Create an empty folder such as `D:\G2Demo` and open it in your agent. Start a new chat, type and select the matching skill above, then send the request below. Repeat this when starting a fresh chat.

**Send to your agent**

```text
Read the installed g2-first-run-en. Show the actual SKILL.md path, its
version and the working folder. Explain what you can help me do. Skip tool
installation and headset connection for now.
```

> **✓ Check your result**　Check that the installed path matches, the version is 0.4.1 and the work folder is correct. If missing, check the installer choice and start a new local chat. Back up a conflicting older copy outside the skills directory.

<a id="s3"></a>

## 3 · Check your computer

Unity is the editor that packages the scene and code. The resulting Android installer is an APK. Lite includes the fireworks source and verification data. The first build needs internet access to fetch dependencies.

**Send to your agent**

```text
Inspect Python, Git, Git LFS, Unity licensing, Android modules and free
space without changing anything. List actual versions and paths under ready,
missing or unknown. Give me one action at a time to fill any gaps.
```

Compare with [the build guide](skills/g2-first-run-en/references/build.md). Use an activated Unity Editor 2022.3.62f3, Android Build Support with SDK, NDK and OpenJDK, and G2 Native SDK 4.2.0.2. For gaps, ask “Explain the downloads, then help me install the missing items.” Handle Unity sign-in, licensing and system prompts yourself.

> **✓ Check your result**　Repeat the check after setup. You are ready to try a build. The next step establishes whether the toolchain actually works.

<a id="s4"></a>

## 4 · Build your first APK

Build the default fireworks unchanged so you have a known starting point. You can leave the glasses disconnected.

**Send to your agent**

```text
Run qualify fireworks from source with G2 First Run. Perform all seven
checks for the default app without connecting the headset. Report each
result and the full paths of this run’s APK, environment.json, receipt.json
and Editor.log. If blocked, explain the first failed check and the next
action.
```

> **✓ Check your result**　Find `G2StarterFireworks.apk` in the new output folder. Open this run’s `environment.json` in a text editor and check that the final status is `environment_verified`. Keep `receipt.json` for the next step.

**What do the seven checks cover?**

Build provenance, source and dependencies, signature, package and launch settings, scene and title, permissions, and ARM64 libraries. A pass covers this fireworks build on this computer. The display and sensor performance need separate tests.

**What if I get another status?**

For `needs_unity`, recheck the editor and activation. For `blocked` or `review_required`, give your local agent this run’s log path and repeat qualification after fixing the issue. `reference_metadata_only` describes Lite reference data. `apk_verified` covers a single file.

<a id="s5"></a>

## 5 · Describe your own fireworks

Try changing just the title for an easy comparison. For the design illustrated above, send this request.

**Send to your agent**

```text
Use the receipt.json that just passed. Keep the default APK and build a
separate HELLO G2 edition with ice blue #61DEFF and gold #FFBA32 fireworks
lasting 8 seconds including fade-out. Build and verify only. Show both APK
paths and the result from custom.json.
```

> **✓ Check your result**　Keep the original and look for `G2CustomFireworks.apk` plus `custom_apk_verified` in `custom.json`. This is a good stopping point without glasses.

[Fireworks](Demo/Fireworks/README.zh-CN.md) accepts 1–32 printable ASCII characters for the title, such as G2 TOKYO. Choose 5–300 seconds including the final 1.6-second fade. Next try “Keep everything else and change only the title to G2 LAB.”

<a id="s6"></a>

## 6 · Test on the glasses

Already have glasses with an app installed? Start here. Put on the G2, unlock it and confirm you see the home screen. Open [the pairing guide](skills/g2-first-run-en/references/device.md) and use an agent on the PC that will connect to the glasses.

**Send to your agent**

```text
I see the G2 home screen. Guide me through wireless connection for my
firmware one action at a time, with the expected screen. Check the target
and existing apps. Before installing the custom fireworks, explain the
signature, permissions and data impact and wait for confirmation. Do not
uninstall automatically.
```

Enter codes and passwords only in device or PC prompts. Both APKs share a package name, so installation may replace an existing version. After confirmation, launch the custom app. Check the title, both colors and fade yourself, then return home and reopen it.

> **✓ Check your result**　Record your observations. For example, “I saw HELLO G2, blue and gold, and could reopen the app. I haven’t timed it yet.” If you only have a process log, leave the display unconfirmed.

<a id="s7"></a>

## 7 · Choose the next test

Browse 100 prompts in [SDK Sample](SDK%20Sample/README.zh-CN.md), including 82 bundled with the skill. Open [motion tests](SDK%20Sample/en/02-motion.md), pick one question and tell the agent your goal and test conditions. You can also watch [the official G2 video](https://www.youtube.com/watch?v=xsqhoHyesOI).

**Send to your agent**

```text
How do G2 IMU readings change when I turn my head? Check sampling readiness,
then guide me through a 10-second test. Record stationary and turning
readings, units and gaps separately. Without hardware, prepare only and list
what remains untested.
```

> **✓ Check your result**　Ask your agent to save versions, output paths, observations and next steps in g2-session.md in your work folder. Next time, reopen it and recheck the current state. Remove serial numbers, credentials, pairing codes and customer images before posting to [GitHub Issues](https://github.com/fangjiaji007-glitch/singray-g2-skill/issues).

---

**English** · [简体中文](START-HERE.zh-CN.md) · [日本語](START-HERE.ja.md)　 | 　[Back to the project](README.md)
