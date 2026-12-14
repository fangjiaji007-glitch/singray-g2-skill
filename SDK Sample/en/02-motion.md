[All checks](../README.md)　·　**English** · [日本語](../ja/02-motion.md) · [简体中文](../zh/02-motion.md)

# IMU, ambient light and keys

Open a local session with the English skill. Copy one prompt at a time. Source links are for review. X IDs extend the numbered skill cards.

Confirm the SDK revision and permissions. Use a test copy. Ask before installation, capture, writes, network access or setting changes. Release owned resources and restore settings. Without hardware, report the call path and pending checks only.

[18.1](#test-18-1) · [X07](#test-x07) · [X03](#test-x03) · [X04](#test-x04) · [38.1](#test-38-1) · [38.2](#test-38-2) · [38.3](#test-38-3) · [38.4](#test-38-4) · [X17](#test-x17)

<a name="test-18-1"></a>

### 18.1　Give me inertial statistics as I turn my head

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

**Sample**　Call path　`SingrayG2Manager.StartImu → TryGetImuSample → StopImu`　[SingrayG2ValidationController.cs L113](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SingrayG2Validation/Scripts/SingrayG2ValidationController.cs#L113) · [G2ImuProbe](../../skills/g2-first-run-en/assets/G2ImuProbe.cs)

<a name="test-x07"></a>

### X07　IMU bias

```text
Use G2 First Run for X07 only.
IMU bias.
Read only.
Check success and vector validity.
Do not calibrate or guess units.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Low-level**　Low-level reference, verify the contract first　`API.readIMUBias`　[API.cs L663](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L663)

<a name="test-x03"></a>

### X03　Device events

```text
Use G2 First Run for X03 only.
Device events.
Listen for ten seconds.
Report type, state and host and device times separately.
Unsubscribe and stop.
Zero events are inconclusive.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Managed API**　Call path　`DeviceEventArrived → StartDeviceEvents → StopDeviceEvents`　[SingrayG2Manager.cs L66](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/SingrayG2/Runtime/SingrayG2Manager.cs#L66)

<a name="test-x04"></a>

### X04　Ambient light

```text
Use G2 First Run for X04 only.
Ambient light.
Turn from a bright surface to a darker one.
Report state transitions and timestamps, not lux.
Stop and unsubscribe.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`AmbientLightChanged → StartDeviceEvents → StopDeviceEvents`　[SingrayG2ValidationController.cs L457](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SingrayG2Validation/Scripts/SingrayG2ValidationController.cs#L457)

<a name="test-38-1"></a>

### 38.1　Test the confirm and back buttons

```text
Use G2 First Run for 38.1 only.
Test the confirm and back buttons.
In KeyInput, test short and long presses of Confirm and Back separately.
Record event order and any system interception, then unsubscribe on exit.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`SingrayKeyInput.KeyDown / KeyUp / KeyClick / KeyCancelled`　[KeyInputDemo.cs L31](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/KeyInput/Scripts/KeyInputDemo.cs#L31)

<a name="test-38-2"></a>

### 38.2　Do the volume up and down buttons send events

```text
Use G2 First Run for 38.2 only.
Do the volume up and down buttons send events.
Verify the active volume-key mapping against the default raw codes 10 and 11, then press each key once.
Record both callbacks and check actual system volume separately.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`SingrayKeyInput.OnVolumeUpClick / OnVolumeDownClick`　[SingrayKeyInput.cs L61](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Input/Runtime/SingrayKeyInput.cs#L61)

<a name="test-38-3"></a>

### 38.3　Turn the knob three clicks in each direction

```text
Use G2 First Run for 38.3 only.
Turn the knob three clicks in each direction.
Confirm this device has a knob, then turn it three detents in each direction.
Sum the steps separately for each direction and report missed or reversed events even if the net total is zero.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`SingrayKeyInput.KnobRotated → SingrayKnobEvent.Steps`　[KeyInputDemo.cs L56](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/KeyInput/Scripts/KeyInputDemo.cs#L56)

<a name="test-38-4"></a>

### 38.4　Replay button presses in the Editor

```text
Use G2 First Run for 38.4 only.
Replay button presses in the Editor.
In the Editor, select an isolated key mapping, confirm simulation mode and count simulated clicks in the event queue.
Leave physical key behavior for a separate device test.
Simulation only.
Leave hardware untested.
```

**Tooling**　Call path　`SingrayKeyInput.SetMappingProfile → IsSimulation → SimulateKeyClick`　[SingrayKeyInput.cs L187](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Input/Runtime/SingrayKeyInput.cs#L187)

<a name="test-x17"></a>

### X17　Simulated knob

```text
Use G2 First Run for X17 only.
Simulated knob.
In an isolated Editor simulation send +3 and −3 steps and check each signed callback.
Leave the physical knob unverified.
Simulation only.
Leave hardware untested.
```

**Tooling**　Call path　`SingrayKeyInput.SimulateKnob → KnobRotated`　[SingrayKeyInput.cs L200](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Input/Runtime/SingrayKeyInput.cs#L200)

[All checks](../README.md)　·　**English** · [日本語](../ja/02-motion.md) · [简体中文](../zh/02-motion.md)
