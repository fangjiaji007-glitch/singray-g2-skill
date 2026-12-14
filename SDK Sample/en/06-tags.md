[All checks](../README.md)　·　**English** · [日本語](../ja/06-tags.md) · [简体中文](../zh/06-tags.md)

# Tags and QR codes

Open a local session with the English skill. Copy one prompt at a time. Source links are for review. X IDs extend the numbered skill cards.

Confirm the SDK revision and permissions. Use a test copy. Ask before installation, capture, writes, network access or setting changes. Release owned resources and restore settings. Without hardware, report the call path and pending checks only.

[26.1](#test-26-1) · [26.2](#test-26-2) · [26.3](#test-26-3) · [27.1](#test-27-1) · [29.1](#test-29-1) · [30.1](#test-30-1)

<a name="test-26-1"></a>

### 26.1　Read a known AprilTag with the color camera

```text
Use G2 First Run for 26.1 only.
Read a known AprilTag with the color camera.
Use a known 36h11 AprilTag, set its measured side length in meters and subscribe before starting RGB detection.
Check the ID, pose and time to first detection, then stop and unsubscribe.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`OnDetectedAprilTagEvent → StartTagDetector(RecognizerMode.RGB_Apriltag) → StopTagDetector`　[XvTagRecognizerUIController.cs L47](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/TagRecognizer/Scripts/XvTagRecognizerUIController.cs#L47)

<a name="test-26-2"></a>

### 26.2　Read the same tag with a fisheye camera

```text
Use G2 First Run for 26.2 only.
Read the same tag with a fisheye camera.
Stop RGB detection and subscribe before starting fisheye detection.
Use the same tag, size and camera position to compare detection rate and time to first detection.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`OnDetectedAprilTagEvent → StartTagDetector(RecognizerMode.FishEye_Apriltag) → StopTagDetector`　[XvTagRecognizerUIController.cs L48](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/TagRecognizer/Scripts/XvTagRecognizerUIController.cs#L48)

<a name="test-26-3"></a>

### 26.3　What happens when I cover a tag and reveal it again

```text
Use G2 First Run for 26.3 only.
What happens when I cover a tag and reveal it again.
Track the first detection, loss during occlusion and detection after uncovering the tag.
Count state changes only, filtering out initialization, component shutdown and duplicate frame events.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`XvTagRecognizerBehavior.OnFoundEvent / OnLostEvent`　[XvTagRecognizerBehavior.cs L70](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/TagRecognizer/Scripts/XvTagRecognizerBehavior.cs#L70)

<a name="test-27-1"></a>

### 27.1　Scan a QR code containing G2-TEST

```text
Use G2 First Run for 27.1 only.
Scan a QR code containing G2-TEST.
Decode the QR payload as UTF-8 and strip the terminator.
Check for an exact match with G2-TEST and never execute the contents.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`XvTagRecognizerManager.StartTagDetector(RecognizerMode.RGB_QRCode) → TagDetection.qrcode → StopTagDetector`　[XvTagRecognizerUIController.cs L49](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/TagRecognizer/Scripts/XvTagRecognizerUIController.cs#L49)

<a name="test-29-1"></a>

### 29.1　Check the corners and reprojected outline

```text
Use G2 First Run for 29.1 only.
Check the corners and reprojected outline.
Use a physical 80 mm 36h11 tag with ID 0 and report Corner RMSE in pixels.
Label this as the standalone RGB detection and PnP fitting test.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`RgbTagAlignmentDemo.StartDetection → StopDetection`　[RgbTagAlignmentDemo.cs L72](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/RgbTagAlignment/Scripts/RgbTagAlignmentDemo.cs#L72)

<a name="test-30-1"></a>

### 30.1　Match a cube to the printed tag

```text
Use G2 First Run for 30.1 only.
Match a cube to the printed tag.
Use AprilTagPlacement.
Stop recognition before setting the edge in cm.
Select actual size and compare cube edges at three distances.
Do not invent SelectTagSize.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`AprilTagPlacementDemo.SetTagCentimeters → SetTargetId → ActualSize → StartRecognition → StopRecognition`　[AprilTagPlacementDemo.cs L108](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/AprilTagPlacement/Scripts/AprilTagPlacementDemo.cs#L108)

[All checks](../README.md)　·　**English** · [日本語](../ja/06-tags.md) · [简体中文](../zh/06-tags.md)
