**English** · [日本語](README.ja.md) · [简体中文](README.zh-CN.md)

# Two-color fireworks

Use G2 First Run v0.4.1 locally on Windows with Unity 2022.3.62f3 and public SDK 4.2.0.2. Build the baseline, then vary one setting. Use 1–32 printable ASCII characters and 5–300 seconds including a final 1.6-second fade.

```text
Use G2 First Run to build the default fireworks from source and complete all seven checks.
If successful, change the title to G2 SKY, use only sky blue #35C8FF and violet #AB68FF and finish after 9 seconds including the fade.
Keep both APKs.
Check the scene title and configuration and show both paths.
Build only, without a headset.
```

| Language | Title | Colors | Seconds |
|---|---|---|---:|
| 中文 | HELLO G2 | `#61DEFF` + `#FFBA32` | 8 |
| English | G2 SKY | `#35C8FF` + `#AB68FF` | 9 |
| 日本語 | G2 TOKYO | `#FF83B2` + `#FFD15C` | 10 |

Codex produced separate baseline and custom APKs for all three configurations. The scene title and configuration marker were checked inside each new APK. Expect `environment_verified` for the baseline and `custom_apk_verified` for the variant. Check binocular readability, colors and time from display readiness through fade and exit on hardware. Build logs include missing-script warnings requiring scene review.

The teaching source ships with this skill. Debug builds share `com.singray.starter.fireworks`. The SDK declares camera, microphone and location permissions among others. Build-only requests do not install an app. Before deploying confirm the target, signature, permissions and data. Do not automatically uninstall an existing app.

[Samples](../README.md) · [G2 First Run](../../README.md) · [Lite v0.4.1](https://github.com/fangjiaji007-glitch/singray-g2-skill/releases/tag/v0.4.1-lite)
