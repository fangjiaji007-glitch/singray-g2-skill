# Prepare the workstation, run a device demo and build an APK

**For a first build, an environment check or a reference comparison, start with “Qualify the build environment with Fireworks”.** Read the prebuilt APK and connection sections only when the customer wants to run an app on the device. Work on the user's authorized local computer and give one instruction at a time in terms a newcomer can follow.

## Install the skill

Extract the ZIP on Windows, then double-click `Install-Codex.cmd` or `Install-Claude-Code.cmd` to install the skill in the user's personal directory. This installer leaves SDK setup to the build workflow. The one-command repository installation supplies the lightweight edition. The scripts search standard Windows locations and version-specific registration records for installed programs to find the Unity Editor.

## Qualify the build environment with Fireworks

A customer can say “Build Fireworks from source and compare it with the included version. Don't connect the headset yet.” Run this workflow on Windows x64 with Git, Git LFS, Python 3.8+, the public SDK and a licensed Unity installation. If tools are missing, continue to “Build Fireworks from scratch”. The Full edition includes an additional test APK. Initial setup still requires network access. Build qualification requires no headset connection.

<!-- kit-only -->
In PowerShell, set `$kit` to the extracted g2-first-run-en directory and `$work` to a separate, writable directory with a short path. The first command checks the reference file alone. The second qualifies the local build environment. If only qualification is requested, go directly to the second command. For a custom version, prefer the customization procedure below after qualification.

```powershell
py -3 -B "$kit/scripts/first_run.py" reference fireworks
py -3 -B "$kit/scripts/first_run.py" qualify fireworks --work "$work"
```

- The Full edition stores the test package at assets/reference/G2StarterFireworks.apk. The state `reference_hash_verified` means the size and SHA-256 match the release manifest. No compilation has taken place. If the file is missing or its digest is wrong, restore the same release from a trusted source. Do not replace the expected fingerprint. The lightweight edition returns `reference_metadata_only`. It supports the same qualification criteria without a file-by-file comparison. The distributor should supply a separate ZIP digest over a trusted channel.
- `qualify` accepts no existing APK. It creates an isolated project, a new Library and a fresh output directory using the kit's default source files. If a clean SDK baseline is ready, point --project to that directory. For an existing Editor, point --editor to Unity.exe. On `needs_unity` or exit code 3, follow the installation and activation steps below and rerun with the same working directory. Qualification uses a new directory each time. Allow enough space for a first build.
- Only an actual local build that passes all seven checks returns `environment_verified`. Inspect environment.json, receipt.json, Editor.log and the new APK in this run's directory under runs. If the result is `review_required` or blocked, identify the failed check. A single success line in the log or an `apk_verified` result is insufficient for qualification. The verify command checks one APK.
- To try the prebuilt Fireworks sample, verify the reference file first. Its Android Debug signature is for approved testing only. It shares its package name with the rebuilt version. If the certificates differ, do not overwrite the installed app or automatically uninstall it. Confirm the target using the device guide, explain the permission scope and deploy only when authorized.
<!-- end-kit -->

Qualification covers seven checks.

1. The Unity process outcome, this run's BuildReport, the original Gradle output and this run's APK agree. The build GUID matches the project intermediates.
2. The original sample and pinned dependencies are unchanged.
3. The new APK has a valid signature.
4. Its package name, version, launcher, API levels and architecture match.
5. The APK contains the fireworks scene, default title and class.
6. The declared permission sets match.
7. The ARM64 library inventory and key XR and Unity library fingerprints match.

Report the complete APK hashes, build GUIDs and signing certificates separately for the reference and rebuilt packages. A difference across builds does not automatically fail qualification. File-by-file comparison uses SHA-256 over each decompressed entry. These checks do not establish byte-for-byte reproducibility or identical runtime behavior.

The native library checks apply only to the ARM64 toolchain pinned for this release. Compare the G2 XR plugin byte for byte. The GNU Build ID and debug symbol checksum can change between builds of the Unity and IL2CPP runtime libraries. Validate the format of those two fields and exclude only their values from the runtime comparison. The digest still covers code, data and all other content. The APK stays untouched and signature verification remains in force. The Full edition always computes its per-file differences from the original decompressed bytes, so these libraries can still appear in the change list. Leave a new version or unrecognized format pending review.

The single-file guide contains no APK, installation scripts or machine-readable comparison manifest. Use the manual build procedure below, recording only supported conclusions. Use the matching ZIP for automated comparison.

## Help the customer see the first result on the headset

Follow `device.md`. If an existing demo opens, use it. Otherwise, prefer a version approved for the site. The HMS developer guide also offers an [Engine.apk example](https://drive.google.com/file/d/1w5wDoP0_AUeo0vX2Ii2-E9j4SYL0rLEm/view). The agent can use the [download link](https://drive.usercontent.google.com/download?id=1w5wDoP0_AUeo0vX2Ii2-E9j4SYL0rLEm&export=download&confirm=t) to save a new file in the working directory and check its contents. On a restricted network, use the same version supplied offline by HMS. Verify that the download is an APK. An HTML confirmation page cannot be installed.

- The verified test version of Engine.apk is 296084082 bytes with SHA-256 `6d9026dc5fae53ce8509101460592be055d7dd5a6965100bf3082eff9fd1f8f8`. Package `com.singray.Engine`, version 4.2.0.2 (2), launcher `top.xv.xrlib.launcher.XvARLauncher`, API 30+, ARM64, Android Debug signing. Use it only for approved tests. If the digest differs, check the official record for a newer version. Never change the lock to accommodate an unknown file. Engine, the included Fireworks sample and the public SDK Samples Hub are three separate apps. Check for a visible first screen and at least one response to input, then inspect what actually appears.
- The optional Python 3.8+ utilities in the skill use only the standard library. In the examples below, `$kit` is the absolute directory containing SKILL.md, `$adb` is the actual adb.exe, `$serial` is the complete target identifier confirmed with the customer and `$apk` is the local file. The agent runs the commands. If Python is unavailable, use Configure or system commands. The single-file guide provides a manual alternative at the end.

```powershell
py -3 -B "$kit/scripts/first_run.py" doctor
py -3 -B "$kit/scripts/first_run.py" doctor --devices --adb "$adb"
py -3 -B "$kit/scripts/device.py" --adb "$adb" register --serial "$serial" --confirm-g2
py -3 -B "$kit/scripts/device.py" --adb "$adb" check --serial "$serial"
py -3 -B "$kit/scripts/device.py" --adb "$adb" deploy --serial "$serial" --apk "$apk"
```

Check the current state first and run only the relevant commands, one at a time. Run register only after the user identifies the headset. It saves a local device record in the user's G2Pilot directory by default. Identity fields are hashed. Connection addresses are for local device selection only. On a shared computer, use the global option `--registry <PRIVATE_DIRECTORY>`. Use deploy only for Engine. If already installed, launch it from the desktop. For other packages, follow the explicit target selection procedure in `device.md`. On an authorized computer with multiple targets, never guess based on the first row. If authorization is denied, an enterprise policy blocks access or the device identity changes, restore a verified connection first.

## Build Fireworks from scratch

Use Windows x64. Confirm a new writable working directory with space for the Editor, Android modules, SDK, Library and Gradle caches. Run `git --version` and `git lfs version`. If missing, install official releases of [Git for Windows](https://gitforwindows.org/) and [Git LFS](https://git-lfs.com/). The public SDK requires no GitHub registration. Use the [public project](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/tree/11cbcce4405872be2e48a6ee26ab88ba3765ba40) with [Unity 2022.3.62f3](https://unity.com/releases/editor/whats-new/2022.3.62f3), revision 96770f904ca7. Use the customer's existing entitlement. The user signs in and activates it in their terminal or Unity Hub. Never accept terms or choose a license category for them.

The build baseline includes Android Build Support, OpenJDK 11.0.14.1, NDK r23b, Build Tools 34.0.0, SDK Platforms 34 and 35 and a reference Platform Tools version of 32.0.0. The Gradle templates explicitly set compileSdkVersion 34. The project targets API 35 with minimum API 30. Enable IL2CPP and ARM64. Use the Editor's bundled tools. On this Windows release, the Gradle launcher is AndroidPlayer/Tools/gradle/lib/gradle-launcher-7.5.1.jar. It is normal for bin/gradle.bat to be absent. No separate system Gradle installation is needed. Even after restoring the source, Unity's first import, UPM and Gradle may need network access.

The installer may use Windows components to install .NET Framework 3.5 (NetFx3). If progress appears to pause at Installing playback engines, check whether the associated installer and DISM are running. Check system drive space and Windows Update progress. Leave active processes running and avoid starting a second installer. During the first build, monitor this run's Editor.log for package resolution, script compilation, initial asset import, scene generation, IL2CPP, Gradle and BuildReport. An intermediate build graph recalculation or a single warning does not establish a failed build. Check the final exit code, artifacts and verification results.

<!-- kit-only -->
The skill uses the Python 3.8+ standard library. Run `py -3 --version` first. You can substitute a working `python.exe` for `py -3`. If only a Microsoft Store placeholder is present, use an [official Python release](https://www.python.org/downloads/windows/) or the manual procedure below. In PowerShell, set `$kit` to the directory containing SKILL.md and `$work` to a separate short path for the trial. Keep these directories outside one another. The agent chooses commands based on the current state.

```powershell
$work = 'D:\G2\trial'
py -3 -B "$kit/scripts/first_run.py" doctor
py -3 -B "$kit/scripts/first_run.py" plan fireworks
py -3 -B "$kit/scripts/first_run.py" build fireworks --work "$work"
```

`build` is the resumable entry point. On first use, it fetches the public SDK and creates a clean sdk baseline and a fireworks application copy under `$work`. The application copy includes the fireworks source and scene generator. The Editor creates the .unity scene when the build actually runs. No separate unitypackage is needed. The program checks 17 LFS files and 46 package lock entries and pins Git dependencies. For an Editor outside the default directory, append `--editor "FULL_PATH_TO\Editor\Unity.exe"`. To prepare the project only, use stage in place of build. Switch to imu or rgb by replacing the target name. Leave the baseline project unchanged.

If the process exits with 3 and the status is `needs_unity`, the project is staged. Inspect planExit, license and editor in setup. When the Editor is missing, the utility downloads the official Unity CLI, checks its pinned digest and obtains an installation plan of about 5.62 GB. Prefer the bundled commands over manually assembled download options. In CLI 1.1.0, --download-directory sets a standalone installation location and is mutually exclusive with --download-only. If `INVALID_COMMAND_ARGS` appears, return to the commands below. No separate installer download is required in advance. The first command checks unattended blockers. The other two give the user local interactive windows. Handle one blocker at a time and avoid parallel installers. Only the user can accept the Google SDK/NDK terms and respond to UAC prompts.

```powershell
py -3 -B "$kit/scripts/unity_setup.py" --work "$work" --install
py -3 -B "$kit/scripts/unity_setup.py" --work "$work" --install --open-window
py -3 -B "$kit/scripts/unity_setup.py" --work "$work" --login --open-window
```

The local agent's terminal may lack interactive input. If the user requested installation and will handle approvals, use --open-window to open a separate window on the Windows desktop. A `window_started` result and exit code 3 mean the window was launched. Check whether its pid is running and wait for the result at the receipt path. Handle installation and sign-in separately, asking the user to attend to one window at a time. In the user's own interactive terminal, --install --interactive can install directly, and --login can start sign-in. Exclude sign-in links, usernames, codes and credentials from trial records.

Downloads can be cached on the system drive even when the Editor is installed on another drive. Reserve space there too. After downloading, check for Windows permission prompts. Have the user check the signature and decide how to proceed. The installer may temporarily stop writing Editor files while waiting for UAC. This pause alone does not indicate a stalled download. If the prompt closes or times out, retain the cache, inspect installer processes, exit code and destination, then reopen only when the user is ready to continue. Never automatically accept terms, bypass system approval, overwrite a partial installation or run multiple installers at once.

With `WINDOWS_ELEVATION_CANCELLED_OR_TIMEOUT`, an Android submodule reporting “parent Editor installation failed” has the same root cause. In CLI 1.1.0, --resume is also incompatible with --download-directory. Retrying the original command can download another 5.62 GB and create duplicates with a (1) suffix. Check the old cache first. If downloading again is necessary, preserve the existing files and reserve system drive space. Finish installation before sign-in so the user has one prompt at a time. For `SIGN_IN_INCOMPLETE`, discard the old link and use --login to open a new browser session when the user is at the computer. If the window was closed manually and there is no receipt, recheck the process and actual installation. A missing receipt cannot confirm success.

### Reuse the cache after the user approved the terms and installation was interrupted

Use cached files of the same version only after the user personally confirmed the applicable SDK/NDK terms for this installation and asked to continue. If that is unclear, stay in the official interactive installer. On Windows, look for this installation's `$env:APPDATA\UnityHub\downloads\portable-*` folder. Set `$cache` to the actual folder holding the matching files. A trusted download directory can also be used. Wait for existing installation processes to end. Check each step, skip components already present and valid, and never run two installers at once.

```powershell
$root = Join-Path $work 'editors\2022.3.62f3'
$android = Join-Path $root 'Editor\Data\PlaybackEngines\AndroidPlayer'
& "$kit/scripts/cached_installer.ps1" -Work $work -Cache $cache -Component Editor -Install
& "$kit/scripts/cached_installer.ps1" -Work $work -Cache $cache -Component Android -Install
py -3 -B "$kit/scripts/android_archives.py" --cache "$cache" --android "$android" --install
py -3 -B "$kit/scripts/unity_env.py" check --project "$work/sdk" --editor "$root/Editor/Unity.exe"
```

Omit -Install or --install to verify without installing. Check SHA-256 and the publisher signature of each EXE. The user reviews the Windows permission prompts. Unity.exe appears early in the Editor installation. Wait for the installer to exit and check its exit code and version before installing the Android module. After that module installs, restore the JDK, NDK and SDK from the 9 ZIPs. If verification fails, preserve the existing files and use the matching official installer or a fresh workstation.

### The user signed in but the license is still unavailable

The CLI flag `signedIn=true` confirms sign-in only. Even a successful license activate response can leave zero products activated. Check active in license status, the Hub license state and the actual Editor run separately. If signed in with `active=false`, open **Manage licenses → Add license** in Unity Hub. Have the user choose and confirm the applicable license. Never choose a plan for them, sign an agreement, ask for a serial number or repeat sign-in unnecessarily. The latest Editor offered during Hub onboarding can be skipped. On Windows, obtain a signed Hub from the [official Unity download](https://unity.com/download). An old fixed EXE download URL can return 404.

After installation in editors/2022.3.62f3 under `$work`, have the user activate their existing entitlement locally. Open a login window only if the user is signed out and needs to sign in. Recheck active and signedIn after browser sign-in. If signed in but still inactive, use [Unity Hub license management](https://docs.unity.com/en-us/hub/manage-license) for the organization's assigned seat or contact the team's license administrator. An approved Hub workstation can also install the specified Editor and Android child modules through Hub. Return to the same `$work` and rerun build. The utility checks existing project provenance and scripts first, preserves edits and avoids overwriting previous APKs. Inspect this run's Editor.log, APK and receipt.json under runs in the actual output directory. Only `apk_verified` confirms successful post-build verification. On exit 2, diagnose the actual error. Do not substitute a simulated Editor, an empty ZIP or a prebuilt APK for compilation.

To build the public SDK category menu at the user's request, choose a new independent path to keep it separate from Fireworks and other projects.

```powershell
py -3 -B "$kit/scripts/unity_env.py" prepare --project "$work\hub-sdk"
py -3 -B "$kit/scripts/unity_env.py" build --project "$work\hub-sdk" --editor "$editor" --scene hub --out "$work\Hub-01.apk"
```

Use the actual Editor path in the second command. viewer and hub share a default Android ID. Check upgrade and coexistence requirements first. Verify signatures and package names for these official samples using the checks below.
<!-- end-kit -->

<!-- kit-only -->
## Customize the qualified sample

For a change to the title, colors or duration, start with the default build that returned `environment_verified`. Set `$receipt` to that same run's `receipt.json` and keep the same `$work`. For example, the customer can say “Change the title to HELLO G2, use only ice blue and gold, and play for 8 seconds including the fade.”

```powershell
py -3 -B "$kit/scripts/customize.py" --work "$work" --receipt "$receipt" --title "HELLO G2" --seconds 8 --colors "#61DEFF,#FFBA32"
```

Append `--editor` with the full path to Unity.exe when needed. Choose 1–32 printable ASCII characters for the title and 5–300 seconds for the total duration, including the final 1.6-second fade. The example uses two RGB hex colors. The script makes temporary edits for an incremental build, restores the original C# and retains the new APK and a copy of the modified scene. Look for `custom_apk_verified`, confirm the new APK is separate from the baseline, and check the title and recorded changes against the request. The wearer still needs to verify the appearance, timing, fade and exit on a real G2. The two builds share a package name. Confirm signing compatibility and obtain permission before replacing an installed app.

Use the manual procedure below if the customization script is unavailable or the requested change needs a different implementation.
<!-- end-kit -->

## Manual build and customer changes

For the single-file edition, start here. Set `$sdk` to a new baseline directory and `$project` to a separate application project directory. When the tools and the exact licensed Editor version are ready, set `$editor` to the actual Unity.exe path. Git and file preparation can proceed before the Editor is available. Check every exit code.

```powershell
git clone --no-checkout --depth 1 --branch dev/4.2 https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK.git "$sdk"
git -C "$sdk" lfs install --local
git -C "$sdk" fetch --depth 1 origin 11cbcce4405872be2e48a6ee26ab88ba3765ba40
git -C "$sdk" checkout --detach 11cbcce4405872be2e48a6ee26ab88ba3765ba40
git -C "$sdk" lfs pull
git -C "$sdk" lfs fsck
git -C "$sdk" rev-parse HEAD
```

Check that the .aar files and the 4 MRTK 2.8.3 .tgz archives have their full contents. Verify ProjectVersion. Copy Assets, Packages and ProjectSettings into the new `$project`. In both Packages/manifest.json and Packages/packages-lock.json, pin the com.coplaydev.unity-mcp Git reference by replacing #main with #30d22075093d1d35dfb0091c1c7550e9ad948577 from the lock file's hash field. Keep other dependencies and paths unchanged. The customer need not run a separate MCP service.

Copy the source blocks from the end of this file or the skill into the following locations unchanged. Save as UTF-8. Use an independent copy for each experiment. Copy the shared builder from `scripts/unity/Editor/PilotBuild.cs` to `Assets/Editor/G2PilotBuild.cs`.

- For Fireworks, add `Assets/G2Starter/G2Fireworks.cs` and `Assets/G2Starter/Editor/G2FireworksBuilder.cs` from the corresponding source files. Use the Fireworks method below. This entry point creates the scene.
- For IMU or RGB, include only one probe, either `Assets/G2ImuProbe.cs` or `Assets/G2RgbProbe.cs`. Use `G2PilotBuild.Perform` and set the G2_BUILD_SCENE environment variable to `Assets/XRFoundation/SampleScenes/MRTK2/Scenes/MRTK2.unity`. Choose a fresh output path.
- For the category menu, include only the shared builder, call `G2PilotBuild.Perform` and set G2_BUILD_SCENE to `Assets/XRFoundation/SampleScenes/SDKSampleHub/Scenes/SDKSamples.unity`. For the camera panel, use `Assets/XRFoundation/SampleScenes/Viewer/Scenes/Viewer.unity`.

```powershell
$env:G2_BUILD_APK = 'D:\G2\output\G2StarterFireworks-01.apk'
$log = Join-Path $project 'fireworks-01.log'
$argsUnity = '-batchmode -quit -buildTarget Android -projectPath "' + $project + '" -executeMethod G2FireworksBuilder.BuildApk -logFile "' + $log + '"'
$job = Start-Process -FilePath $editor -ArgumentList $argsUnity -WindowStyle Hidden -PassThru -Wait
if ($job.ExitCode -ne 0 -or !(Test-Path -LiteralPath $env:G2_BUILD_APK)) { throw "Check $log" }
Get-FileHash -LiteralPath $env:G2_BUILD_APK -Algorithm SHA256
```

Choose unused paths for this run's APK and log. In this run's Editor.log, verify that BuildReport succeeded with zero errors. Use aapt dump badging from Android Build Tools to check the package name, launcher Activity top.xv.xrlib.launcher.XvARLauncher, minimum API 30, target API 35 and arm64-v8a as the only ABI. Use apksigner verify --print-certs to check the signature and certificate fingerprint. Verify ZIP integrity and the ARM64 libraries libil2cpp.so, libunity.so and libXvXRRenderPlugin.so. A valid signature establishes signature integrity only. HMS must still confirm the signing identity before external distribution. Without a device run, leave the visual appearance of the fireworks unconfirmed.

For the Fireworks teaching sample, verify that assets/bin/Data/globalgamemanagers contains Assets/G2Starter/G2Fireworks.unity, level0 contains G2 Fireworks and the IL2CPP metadata includes G2Fireworks. The default greeting is Hello! World. For a customized title, use the customer's request as the acceptance criterion. Record signing type, actual APK file size and declared permission names in the verification receipt. Builds signed with a debug certificate are for testing only. If you see Illegal byte sequence or no AndroidManifest.xml, inspect the ZIP first. Windows aapt 34 may fail to open an absolute path containing Chinese characters. Use a separate temporary directory and an ASCII filename, verify that the copy's digest matches and retry.

Even a Fireworks-only build of this public SDK project may have a merged manifest declaring camera, microphone, location, storage and device management permissions. A declaration establishes neither a grant by the system nor use by the sample. The first actual build also reported missing scripts on HandMenu_Small and rgbrecord. Record these warnings and identify the current scene and device verification status. Leave the SDK baseline intact when investigating warnings.

<!-- kit-only -->
To recheck an existing Fireworks APK, use the following command with `$editor` set to the actual Unity.exe path and `$apk` set to the file to verify. A third-party APK returning `apk_verified` cannot establish that this session compiled it. Confirm provenance by matching this run's successful Editor.log, original receipt.json and SHA-256.

```powershell
py -3 -B "$kit/scripts/first_run.py" verify fireworks --editor "$editor" --apk "$apk"
```
<!-- end-kit -->

If the script is unavailable and the user asks to “Change the title to Welcome G2 and exit after 8 seconds”, edit `Title` and `DurationSeconds` in `G2Fireworks.cs` in a copy of the Fireworks project. Rebuild with the explicit Editor command above and preserve the original. Check for a separate fade duration in the code. If the requested text needs characters outside the built-in set, provide properly licensed glyphs first. To return to the original experiment, choose a new working directory for build.
