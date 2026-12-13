# From unboxing to the wearer's first successful action

Read this guide as needed. Give the wearer only the current action and the sign of success. Use the menu labels they see on screen. If the desktop is already visible, continue from there. If the requested sample is installed, try it first. Without a G2, prepare the project, check the samples and mark device steps as pending. Do not ask customers to learn Unity, register for the store or share passwords.

## 1. Reach a working desktop

1. Try starting with “Sit somewhere with even lighting and plenty of space around you. Check the headset and battery for damage and make sure the cameras are clear. Is the battery installed?” Stop using the equipment if you notice damage, swelling, unusual heat or an unusual smell. If the battery is low, place it in the supplied charging dock, connect the matching adapter and cable, and wait for charging to finish. With the headset off, slide the battery into the slot in the rear controller. Listen for the latch to click and check that the battery sits flush. If it sticks, remove it and check the fit without forcing it.
2. Turn the rear adjustment wheel counterclockwise to loosen it. Fit the forehead pad, turn the wheel clockwise to tighten, adjust the top strap and lower the visor. Hold the rear power button until the display lights up, then release it. Expect the HMS logo followed by the Launcher (desktop). If asked for a PIN, the wearer unlocks the headset. Follow any setup wizard on screen. Some versions omit the interpupillary distance adjustment page. If the image is offset, adjust the height and headband first. If you see double or feel dizzy, take the headset off and rest.
3. For someone familiar with HoloLens, try “Lower your hands. Turn your head slowly until the white cursor is on Settings. Hold it there until the progress indicator completes.” The white dot follows the head. If a blue dot or ray appears, pinch as prompted. On models with an OK button, aim and press OK. Some confirmation screens only highlight the target and require a pinch or OK to select it. Desktop icons may span several pages. Opening Settings once confirms basic display and input.
4. Under **Settings → About**, record the model, system version and Launcher version if visible. Collect redacted information only when needed for troubleshooting. In bundled apps, the square Exit control usually returns to the desktop. On some screens, it goes up one level. Another option is to raise the left hand, palm facing the wearer, and select the main menu. Third-party apps have their own exit behavior.

## 2. Look for an installed sample before choosing how to connect

- If a sample is already on the desktop, open it and go to section 5. For a quick hardware check, open **Camera**, see whether the preview changes as you look around, and use Exit to close it. This tests only the system camera path. Follow site rules and notify bystanders before recording or taking pictures.
- If the customer wants to run an APK they built, or the device has no samples, check whether the computer and headset can communicate. Go to **Settings → WLAN**, turn on the switch at the upper right and select a trusted network. Have the user enter and confirm the password on the headset keyboard. The network should move to the top and show **Connected**. Put the computer on the same network with peer access enabled. Check for enterprise guest-network isolation. Keep passwords, QR codes containing passwords and PINs out of conversations and logs.
- If **App Store → Public Apps** is configured on the desktop, select an approved public example and check its installation status in the download tasks. Versions with guest access allow browsing directly. Private apps, QR sign-in and invitations are optional distribution channels. If the catalog is empty, sign-in is required, there is no store or Android blocks installation, use an approved local APK, a preinstalled example or administrator-managed distribution. Never make up a device ID to sign in.
- **Cable support varies.** This G2 hardware manual identifies the onboard USB-C port as charging only. Prefer Wi-Fi. Use Configure's USB path only when HMS confirms that the hardware revision, port and cable support USB data. Charging alone does not establish a data connection.

## 3. Choose an available connection method

### Configure is already on Windows

Check for installed tools locally when possible. Otherwise ask whether SiNGRAY G2 Configure is installed. If needed, give an authorized administrator the [official HMS release page](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/releases/tag/configure-v2.3.8.16). This procedure covers **Windows x64 and Configure 2.3.8.16**. The official installer `SiNGRAY_G2Configure_Setup_2.3.8.16.exe` has SHA-256 `e9a96b8ae4347bdcba0dd1f56e671bb83f0a2d3aee9c699649c4e94e4a30d2e6`. That digest applies only to this release. For another approved version, use its actual interface. The user handles operating system installation prompts. With appropriate permissions, macOS and Linux users can follow the Platform-Tools method below.

Open **Connection → Scan Now**. If the device is missing, enter the headset's current IP in **Manual Connect** and select **Connect**. If a debugging request appears on the headset, the wearer must verify the computer before allowing it. Once the device shows Online, select it and check the current target at the top. If already online, proceed to section 4. If the headset shows two ports and a pairing code, use the pairing procedure below. An IP-only field cannot tell you which dynamic port to use. Configure and a separately installed adb may have independent authorizations and connections.

### Wireless debugging on the headset or a command-line connection

Use this method only on an approved development device and a trusted network. Use an existing local adb or [Google Android SDK Platform-Tools](https://developer.android.com/tools/releases/platform-tools). Have the agent run `adb version` and `adb devices -l` on the computer connected to the headset. Skip pairing if the target already shows `device`. A cloud agent needs a local execution endpoint. If only chat is available, provide a single command to paste locally and request redacted results only.

1. Some Launchers provide **Settings → Device management → Wireless debugging**. Enable Wi-Fi ADB on the headset and confirm. Some versions display an authorization prompt. Follow the prompts on the current device. If this screen is missing, the option is disabled or the system reports that access has not been granted, use the approved Configure method or ask the device administrator for a supported connection method. A normal app permission prompt cannot grant a missing system privilege.
2. If **Get new pairing code** is available, select it only for a new computer. Distinguish the **pairing address** from the **connection address**. Each has its own port. Follow the on-screen countdown, which runs for up to 120 seconds on this version. Replace the angle-bracket placeholders with the actual values shown on the headset. The user runs the first command in a local interactive terminal and enters the six-digit code only when prompted. Keep the code out of the command, chat and command history. A paired computer can skip the first command.

   ```text
   adb pair <PAIRING_IP:PAIRING_PORT>
   adb connect <CONNECTION_IP:CONNECTION_PORT>
   adb devices -l
   ```

3. If the system connected automatically, use the existing entry. For a device that shows only one connection address, use it directly. Do not assume a fixed port. The address and port may change after reconnection. Use the full identifier at the start of the matching line in `adb devices -l` as `<SERIAL>`. It may include a port or service name. The state must be `device`. Use these read-only commands to compare the target with **About** and the physical device. If you cannot distinguish multiple devices or multiple connections to one device, pause writes until the user identifies the target. Recheck after reconnecting.

   ```text
   adb -s <SERIAL> shell getprop ro.product.model
   adb -s <SERIAL> shell getprop ro.build.display.id
   adb -s <SERIAL> shell getprop ro.build.version.sdk
   adb -s <SERIAL> shell getprop ro.product.cpu.abilist
   ```

## 4. Install on the confirmed target

Before installation, state the target, application name and whether this is a new install or an upgrade. Confirm that the user authorized the action. Use only an HMS-approved APK or one built in this session from a known project. Check the package name, launcher, minimum API and ABI against the build record or with `aapt dump badging` from Android Build Tools. Run `apksigner verify --print-certs` to verify the signature and compare it with trusted release records. Record the digest. The SDK baseline requires API 30+ and arm64-v8a. Check other APKs against their manifests. **Viewer and Samples Hub can have the same default package name**, `com.singray.ToFViewer`. Check existing installs first. To keep both, rebuild test copies with different applicationId values.

- **Configure**. Recheck the online target at the top. Open **App Manager**, select the APK and install it. Wait for an explicit success result. Verify the package in the list and launch it there or from the headset desktop. The Downloads page only shows that a file was retrieved. Maintain power and connectivity during installation, and wait for the result before closing the tool.
- **ADB**. Check for an existing install with `adb -s <SERIAL> shell pm path <PACKAGE>`. For a new install use `adb -s <SERIAL> install -R "<LOCAL_APK_PATH>"`. Uppercase R prevents replacement. If the app is installed, open it from the desktop. For a separate upgrade request, check the version, signing identity and intent to overwrite. Use lowercase `install -r` only for an authorized upgrade. After success, run `pm path` again and look for a path starting with `package:` before launch. Once the app's launcher Activity is known from its manifest, use `adb -s <SERIAL> shell am start -W -n <PACKAGE>/<FULL_ACTIVITY_NAME>`. If the entry point is unclear, use the desktop. The wearer confirms required permissions as the selected feature requests them.

## 5. Confirm what the wearer saw

1. Record the installation result and the app name or first screen actually displayed. A running process only confirms that the process exists. Ask “Do you see a category menu, a camera panel or a specific scene?” The category menu belongs to Samples Hub. An immediate camera control panel usually indicates Viewer. If the screen is unexpected, check the first enabled scene in the APK's project and any older installed package with the same name.
2. In Samples Hub, try **Sensors & Cameras → Camera Viewer**. If camera preview is allowed on site, start RGB alone. Turn slightly and check whether the image changes continuously, then stop, return Home and reopen the feature once. If camera use is prohibited, choose **Interaction → Keyboard**, type non-sensitive test text and return. Use the observable action for each other sample as its acceptance test. Label evidence as “wearer observation”, “confirmed by device or logs” or “pending”.
3. Exit the sample and confirm that the desktop responds. If you temporarily enabled wireless debugging, check that no other development work needs it, then restore the original setting. Leaving Settings does not turn off wireless debugging. To power down, hold the rear power button until the screen goes dark.

## Common interruptions and next steps

| Observation | Response |
| --- | --- |
| The headset will not start or the cursor is stuck | Check the charge and battery fit. Hold the power button to start. Clear any camera obstructions and move indoors to even lighting with visible surface detail. If the display flickers, stop using it and contact support. |
| The headset is missing on the same network | Check its current address, the computer's network, wireless debugging and client isolation. Ask the administrator of a managed network to confirm peer access. Avoid repeated scans or firewall changes. |
| `unauthorized`, failed pairing or `offline` | Wake and unlock the headset and check the computer authorization prompt. Request a new code only if pairing timed out. Switch to the connection address after pairing succeeds. For an offline device, check for address changes, reconnect and recheck the target while preserving connections to other devices. |
| Signature conflict, downgrade or insufficient storage | Record the exact error type. Prefer a compatible build signed with the same key or a separate test package name. Let the user decide about backups and freeing space. Preserve the original app, settings and records. |
| The app starts but the screen is black or input stops | Wait for initialization and check permissions and the first screen. Close any other app using the camera and retry once. Record only relevant errors, firmware, package version and scene. Redact identifiers and site content. Escalate persistent problems to the administrator or HMS. |

Routine troubleshooting excludes clearing data, uninstalling, flashing, firmware updates, factory resets, MDM enrollment and changing system privileges. If the administrator restricts deployment, continue with local preview, compilation and package checks. Identify the remaining site authorization and the action it would enable.

## Sources for maintainers

- HMS, *SiNGRAY G2 User Manual*, English edition dated 2026-12-01, pages 3–4, 8–15 and 18. Check the fit, buttons and connection options against the delivered hardware configuration.
- [HMS Configure 2.3.8.16 English quick guide](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/releases/download/configure-v2.3.8.16/01_User_Manual_EN.html), sections 1, 2, 6 and 8, and the [HMS developer guide](https://www.hms-global.com/en/product/singray-ar/g2/guide).
- [Native SDK demo and device regression guide](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Docs/Demo-and-User-Guide.md), sections 1 and 3–5, and [Android wireless debugging and target selection](https://developer.android.com/tools/adb).
- Two-port pairing and guest store access depend on the Launcher, firmware and service configuration. Check menu paths, initial authorization and sample entry points on production hardware after each version change.
