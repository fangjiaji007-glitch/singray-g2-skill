[All checks](../README.md)　·　**English** · [日本語](../ja/07-interaction.md) · [简体中文](../zh/07-interaction.md)

# Hands, gaze, keyboards and eye tracking

Open a local session with the English skill. Copy one prompt at a time. Source links are for review. X IDs extend the numbered skill cards.

Confirm the SDK revision and permissions. Use a test copy. Ask before installation, capture, writes, network access or setting changes. Release owned resources and restore settings. Without hardware, report the call path and pending checks only.

[34.1](#test-34-1) · [34.2](#test-34-2) · [35.1](#test-35-1) · [36.1](#test-36-1) · [36.2](#test-36-2) · [37.1](#test-37-1) · [37.2](#test-37-2) · [37.3](#test-37-3) · [39.1](#test-39-1) · [40.1](#test-40-1) · [40.2](#test-40-2) · [X11](#test-x11) · [X12](#test-x12) · [X13](#test-x13)

<a name="test-34-1"></a>

### 34.1　Draw both hand skeletons

```text
Use G2 First Run for 34.1 only.
Draw both hand skeletons.
Use the skeleton callbacks started by the XR host, checking tracking status separately for each hand.
Draw valid joints on the main thread and hide them when tracking is lost.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Managed API**　Call path　`XvXRInput.Hands.GetHandState → HandState.isTracked / HandState.jointsPoseDict`　[XvXRInputDeviceManager.cs L148](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/MRTK/Scripts/XvXRInputDeviceManager.cs#L148)

<a name="test-34-2"></a>

### 34.2　Mark just the index fingertip

```text
Use G2 First Run for 34.2 only.
Mark just the index fingertip.
Use MRTK's IndexTip mapping for each hand and check the return value and coordinates before showing the fingertip.
Hide the marker on tracking loss and avoid guessing native joint indices.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Managed API**　Call path　`HandJointUtils.TryGetJointPose(TrackedHandJoint.IndexTip, handedness, out pose)`　[HandInputManager.cs L36](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Common/Scripts/HandInputManager.cs#L36)

<a name="test-35-1"></a>

### 35.1　Distinguish a fist from a pinch

```text
Use G2 First Run for 35.1 only.
Distinguish a fist from a pinch.
In StaticGesture, record GRAB, Pinch and UNKONOW separately for each hand.
Note misclassifications while making a fist, pinching and moving the hand out of view.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`XvStaticGestureManager.GetCurrentStaticGesture(HandType.Left) / GetCurrentStaticGesture(HandType.Right)`　[XvStaticGestureManager.cs L41](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/StaticGesture/Scripts/XvStaticGestureManager.cs#L41)

<a name="test-36-1"></a>

### 36.1　Test one dynamic gesture stream

```text
Use G2 First Run for 36.1 only.
Test one dynamic gesture stream.
On a headset, try one known motion and log start, read and stop.
First confirm the source, gesture codes and ownership.
Stop at inspection if any are unknown.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Low-level**　Low-level reference, verify the contract first　`API.xslam_start_dynamic_gesture → xslam_get_dynamic_gesture → xslam_stop_dynamic_gesture`　[API.cs L768](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L768)

<a name="test-36-2"></a>

### 36.2　Compare two gesture filter settings

```text
Use G2 First Run for 36.2 only.
Compare two gesture filter settings.
Compare false triggers for one motion under two filter levels on the headset.
Restore the original.
The binding is write-only, so stop if levels, baseline or recovery are unknown.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Low-level**　Low-level reference, verify the contract first　`API.xslam_set_gesture_filter(int level, bool easy_pinch)`　[API.cs L839](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L839)

<a name="test-37-1"></a>

### 37.1　Point at a distant button and pinch

```text
Use G2 First Run for 37.1 only.
Point at a distant button and pinch.
In MRTK2, record the ray target, pinch input events and button callback separately.
Count successes, duplicates and missed clicks per complete pinch-and-release cycle.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`XvXRController.IsPinching → CoreServices.InputSystem.RaiseOnInputDown / RaiseOnInputUp → Interactable.OnClick`　[XvXRController.cs L264](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/MRTK/Scripts/XvXRController.cs#L264)

<a name="test-37-2"></a>

### 37.2　Increment once per near-button press

```text
Use G2 First Run for 37.2 only.
Increment once per near-button press.
Use a button with MrtkClickGate already installed and avoid adding duplicate listeners.
Count callbacks when holding, releasing and sliding off the button.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`Singray.UI.MrtkClickGate.Install → Interactable.OnClick`　[MrtkClickGate.cs L22](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Viewer/Scripts/MrtkClickGate.cs#L22)

<a name="test-37-3"></a>

### 37.3　Slide a control, then move and resize a model

```text
Use G2 First Run for 37.3 only.
Slide a control, then move and resize a model.
Check slider values in MRTK2, then move and resize the Grab & Scale cube in AprilTagPlacement.
Record the slider reading and the cube's pose and scale after release.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`PinchSlider.OnValueUpdated / ObjectManipulator.HostTransform`　[AprilTagPlacementBuilder.cs L87](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/AprilTagPlacement/Editor/AprilTagPlacementBuilder.cs#L87)

<a name="test-39-1"></a>

### 39.1　Select a button by pointing my head at it

```text
Use G2 First Run for 39.1 only.
Select a button by pointing my head at it.
In Gaze, aim with your head for over two seconds, then repeat and leave the target before two seconds.
Compare button clicks and keep eye tracking unverified.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`XvGazeButton.OnPointerEnter / OnPointerExit → Button.onClick`　[XvGazeButton.cs L34](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Gaze/Scripts/XvGazeButton.cs#L34)

<a name="test-40-1"></a>

### 40.1　Enter text, then close and reopen the keyboard

```text
Use G2 First Run for 40.1 only.
Enter text, then close and reopen the keyboard.
Use the Hub's MRTK Alpha keyboard and fictional text to test editing, deletion and confirmation.
Reopen the keyboard and check input focus.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`MrtkKeyboardSample.OpenKeyboard → NonNativeKeyboard.PresentKeyboard → ShutdownSample`　[MrtkKeyboardSample.cs L55](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SDKSampleHub/Scripts/MrtkKeyboardSample.cs#L55)

<a name="test-40-2"></a>

### 40.2　Check legacy input fields and Pinyin

```text
Use G2 First Run for 40.2 only.
Check legacy input fields and Pinyin.
Open the standalone Keyboard scene and check the Files/pinyin dictionary, candidate selection, text insertion and reopening.
Use fictional input because the keyboard may retain frequent terms locally.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Sample**　Call path　`CustomInputField.BtClick → MRKeyboard.Instance.Show → PinYin.Instance.GetHanZi`　[InputContentPanel.cs L121](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/Keyboard/Scripts/InputContentPanel.cs#L121)

<a name="test-x11"></a>

### X11　Eye tracking

```text
Use G2 First Run for X11 only.
Eye tracking.
Confirm hardware, firmware and bindings first.
With consent look at two targets without moving the head.
Keep no eye images.
Head gaze cannot establish eye tracking.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Conditional**　Check availability first　`XvEyeTrackingManager.StartGaze → Tracking → StopGaze`　[XvEyeTrackingManager.cs L150](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/EyeTracking/Scripts/XvEyeTrackingManager.cs#L150)

<a name="test-x12"></a>

### X12　Eye image events

```text
Use G2 First Run for X12 only.
Eye image events.
Inspect EyeImageDemo and XvEyeTrackingManager.onEyeCameraStreamFrameArrived.
The prefab captures on enable.
Disable autoCapture in the copy before activation and obtain separate consent.
Only on supported hardware count valid frames and dimensions.
Do not save or share.
Unsubscribe and explicitly call StopCapture and StopGaze.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Conditional**　Check availability first　`StartGaze → StartCapture → StopCapture → StopGaze`　[EyeImageDemo.cs L65](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/EyeTracking/Scripts/EyeImageDemo.cs#L65)

<a name="test-x13"></a>

### X13　Eye calibration readiness

```text
Use G2 First Run for X13 only.
Eye calibration readiness.
Inspect prerequisites, entry points and completion signals only.
Do not start calibration or modify the wearer profile.
Inspect support only.
No device writes.
```

**Conditional**　Check availability first　`GazeCalibrationEnter / GazeCalibrationCollect / CalibrationComplete`　[XvEyeTrackingManager.cs L415](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/EyeTracking/Scripts/XvEyeTrackingManager.cs#L415)

[All checks](../README.md)　·　**English** · [日本語](../ja/07-interaction.md) · [简体中文](../zh/07-interaction.md)
