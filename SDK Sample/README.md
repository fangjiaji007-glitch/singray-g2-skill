[简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **English**

# SDK Sample · Test one G2 feature at a time

[Install the English skill](../README.md). In Codex use `$g2-first-run-en`. In Claude Code use `/g2-first-run-en`. Other local agents can read [SKILL.md](../skills/g2-first-run-en/SKILL.md). Choose a goal and copy its prompt.

**First run**　Start with scene selection if you have no headset. With a G2, try the IMU first, then planes and tags for world placement.

[57.1 Entry scene](en/09-system.md#test-57-1)　·　[59.2 Build an APK](en/09-system.md#test-59-2)　·　[18.1 10 s IMU](en/02-motion.md#test-18-1)　·　[38.1 Confirm / Back](en/02-motion.md#test-38-1)　·　[X18 RGB frames](en/03-camera.md#test-x18)　·　[X10 Tabletop](en/05-space.md#test-x10)　·　[30.1 Life-size cube](en/06-tags.md#test-30-1)

```text
Use G2 First Run for 18.1 only.
Give me inertial statistics as I turn my head.
Use the bundled IMU probe.
Stay still for 5 seconds then slowly turn for 5 seconds.
Report first sample delay, fresh count and raw peak angular velocity.
Stop sampling.
Keep polling separate from hardware rate.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**What counts**　Check first valid sample, fresh timestamps, peak raw angular velocity and stop result. Distinguish missing data, simulation and failed cleanup. Compilation alone cannot verify the sensor.

## Find a test

| Area | Checks | Shortcuts |
|---|---:|---|
| [Startup, modes and stereo tracking](en/01-runtime.md) | 13 | [X01](en/01-runtime.md#test-x01) · [01.1](en/01-runtime.md#test-01-1) · [02.2](en/01-runtime.md#test-02-2) |
| [IMU, ambient light and keys](en/02-motion.md) | 9 | [18.1](en/02-motion.md#test-18-1) · [X04](en/02-motion.md#test-x04) · [38.1](en/02-motion.md#test-38-1) |
| [RGB and tracking cameras](en/03-camera.md) | 13 | [X18](en/03-camera.md#test-x18) · [07.2](en/03-camera.md#test-07-2) · [10.1](en/03-camera.md#test-10-1) |
| [Depth, clouds, RGBD and calibration](en/04-depth.md) | 15 | [14.1](en/04-depth.md#test-14-1) · [15.1](en/04-depth.md#test-15-1) · [16.1](en/04-depth.md#test-16-1) |
| [Planes, meshes and maps](en/05-space.md) | 7 | [X10](en/05-space.md#test-x10) · [23.1](en/05-space.md#test-23-1) · [25.2](en/05-space.md#test-25-2) |
| [Tags and QR codes](en/06-tags.md) | 6 | [26.1](en/06-tags.md#test-26-1) · [27.1](en/06-tags.md#test-27-1) · [30.1](en/06-tags.md#test-30-1) |
| [Hands, gaze, keyboards and eye tracking](en/07-interaction.md) | 14 | [34.2](en/07-interaction.md#test-34-2) · [37.2](en/07-interaction.md#test-37-2) · [39.1](en/07-interaction.md#test-39-1) |
| [Capture, streaming and audio](en/08-media.md) | 11 | [41.1](en/08-media.md#test-41-1) · [42.2](en/08-media.md#test-42-2) · [43.1](en/08-media.md#test-43-1) |
| [System, connectivity and builds](en/09-system.md) | 12 | [48.1](en/09-system.md#test-48-1) · [50.1](en/09-system.md#test-50-1) · [59.2](en/09-system.md#test-59-2) |

There are 100 test tasks. 82 retain their v0.4.0 IDs. Copy the whole prompt for X01–X18 because the new IDs live here. Tasks include simulation, inspection and missing interfaces. The total is not a count of supported or device-tested capabilities.

## Run one at a time

```text
Read this SDK Sample directory.
Guide me through 18.1, 38.1, X18 and X10, one at a time.
Explain the next action and expected observation.
Ask before installing, collecting data or changing settings.
Log the ID, firmware, SDK version, actual mode, expectation, observation, evidence and cleanup.
Without a headset inspect source only and mark hardware pending.
Stop a missing interface case without guessing.
Wait for my observation before continuing.
Resume at the first incomplete item.
```

For a sequence, give the agent this folder’s GitHub link or local path. A single test needs only its prompt.

[API coverage and verification](Verification.md)　·　[Native SDK 4.2.0.2](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/tree/11cbcce4405872be2e48a6ee26ab88ba3765ba40)　·　[Samples](../Samples/README.md)
