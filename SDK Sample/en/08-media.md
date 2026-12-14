[All checks](../README.md)　·　**English** · [日本語](../ja/08-media.md) · [简体中文](../zh/08-media.md)

# Capture, streaming and audio

Open a local session with the English skill. Copy one prompt at a time. Source links are for review. X IDs extend the numbered skill cards.

Confirm the SDK revision and permissions. Use a test copy. Ask before installation, capture, writes, network access or setting changes. Release owned resources and restore settings. Without hardware, report the call path and pending checks only.

[41.1](#test-41-1) · [41.2](#test-41-2) · [42.1](#test-42-1) · [42.2](#test-42-2) · [42.3](#test-42-3) · [43.1](#test-43-1) · [43.2](#test-43-2) · [44.1](#test-44-1) · [44.2](#test-44-2) · [44.3](#test-44-3) · [X14](#test-x14)

<a name="test-41-1"></a>

### 41.1　Compare camera-only, virtual-only and mixed views

```text
Use G2 First Run for 41.1 only.
Compare camera-only, virtual-only and mixed views.
Get camera permission before starting.
Even OnlyUnityScene requests RGB.
Compare physical and virtual markers in OnlyCamera, OnlyUnityScene and MR individually.
HasFrame alone is insufficient.
In an isolated copy use StopCapture(true) and check release.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Managed API**　Call path　`CaptureType → XvMRVideoCaptureManager.StartCapture → CameraRenderTexture → StopCapture(true)`　[XvMRVideoCaptureManager.cs L54](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/MRVideoCapture/Scripts/XvMRVideoCaptureManager.cs#L54)

<a name="test-41-2"></a>

### 41.2　Measure time to the first usable composite frame

```text
Use G2 First Run for 41.2 only.
Measure time to the first usable composite frame.
Confirm MR mode and start a fresh capture session with no active preview.
Measure time to the first visible new frame, exclude any cached frame from a shared session and stop the preview you started.
Check permissions first.
Without hardware verify the call path and mark device testing pending.
```

**Sample**　Call path　`MRVideoCaptureDemo.StartMRCaptureCamera → XvMRVideoCaptureManager.IsOn + HasFrame → MRVideoCaptureDemo.StopMRCaptureCamera`　[MRVideoCaptureDemo.cs L58](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/MRVideoCapture/Scripts/MRVideoCaptureDemo.cs#L58)

<a name="test-42-1"></a>

### 42.1　Take a test photo after a countdown

```text
Use G2 First Run for 42.1 only.
Take a test photo after a countdown.
After permission, use the sample's countdown, wait for the callback path and decode the JPEG.
The manager alone has no countdown, and an empty path or timeout counts as a failure.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Sample**　Call path　`XvMediaRecorder.SaveScreenshot → XvMediaRecorderManager.SaveScreenshot`　[XvMediaRecorder.cs L108](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/MediaRecorder/XvMediaRecorder.cs#L108)

<a name="test-42-2"></a>

### 42.2　Record ten seconds of video and wait for the file to finish writing

```text
Use G2 First Run for 42.2 only.
Record ten seconds of video and wait for the file to finish writing.
Obtain camera and file consent first.
In an isolated copy call StartCapture and wait for IsCameraFrameReady with a timeout.
If ready, call StartRecording and time ten seconds of actual recording.
Wait for the StopRecording callback and verify playback.
Always finish with StopCapture(true).
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Sample**　Call path　`StartCapture → IsCameraFrameReady → StartRecording → StopRecording(callback) → StopCapture(true)`　[XvMediaRecorderManager.cs L120](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/MediaRecorder/XvMediaRecorderManager.cs#L120)

<a name="test-42-3"></a>

### 42.3　Check the video's audio and file location

```text
Use G2 First Run for 42.3 only.
Check the video's audio and file location.
Confirm microphone permission before recording, check recordAudio and an active AudioListener for the audio track, and verify recordMicrophone separately.
Check the callback path, MP4 duration, sound and picture individually.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Sample**　Call path　`ReplayCam.recordAudio + recordMicrophone → StartRecording → StopRecording(callback)`　[ReplayCam.cs L237](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/MediaRecorder/NatCorder/Examples/ReplayCam/ReplayCam.cs#L237)

<a name="test-43-1"></a>

### 43.1　Measure time to the first frame received on the LAN

```text
Use G2 First Run for 43.1 only.
Measure time to the first frame received on the LAN.
On an approved local network, start RTSP after Android initialization and measure time to the first frame decoded by the receiver.
Earlier delivery records mention playback failure, so verify receiver playback even if the sender reports success.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Sample**　Call path　`XvRTSPStreamerManager.StartRtspStreaming → StopRtspStreaming`　[XvRTSPStreamerManager.cs L177](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Foundation/RTSPStreamer/Scripts/XvRTSPStreamerManager.cs#L177)

<a name="test-43-2"></a>

### 43.2　Can I watch again after stopping the stream

```text
Use G2 First Run for 43.2 only.
Can I watch again after stopping the stream.
Confirm the stream stops, restart it and verify that the receiver decodes fresh frames again.
IsStreeaming is the SDK's spelling and reflects only the sender's state.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Sample**　Call path　`SdkSamplesHubController.ToggleRtspStreaming → XvRTSPStreamerManager.IsStreeaming → StopRtspStreaming / StartRtspStreaming`　[SdkSamplesHubController.cs L166](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SDKSampleHub/Scripts/SdkSamplesHubController.cs#L166)

<a name="test-44-1"></a>

### 44.1　Count microphone callbacks only

```text
Use G2 First Run for 44.1 only.
Count microphone callbacks only.
After microphone permission, register a dedicated callback and keep its delegate alive while counting calls and total bytes only.
Unregister afterward and avoid Sound.Record because it saves audio.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Low-level**　Low-level reference, verify the contract first　`API.xslam_set_mic_callback → API.xslam_unset_mic_callback`　[API.cs L715](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L715)

<a name="test-44-2"></a>

### 44.2　Play a short test tone

```text
Use G2 First Run for 44.2 only.
Play a short test tone.
Play a short local test tone once at low volume using a confirmed file format.
Verify audible playback and stopping, avoiding the Sound sample's playback loop.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Low-level**　Low-level reference, verify the contract first　`API.xslam_play_sound_file → API.xslam_is_playing → API.xslam_stop_play`　[API.cs L704](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L704)

<a name="test-44-3"></a>

### 44.3　Test a short speaker stream

```text
Use G2 First Run for 44.3 only.
Test a short speaker stream.
Confirm the speaker data format, return-value conventions and device routing before starting the stream.
Limit each transfer to 7,680 bytes, stop after the test and leave routing unchanged if the original route is unknown.
Ask before acting and plan recovery.
Without approval give a plan only.
```

**Low-level**　Low-level reference, verify the contract first　`API.xslam_start_speaker_stream → API.xslam_transfer_speaker_buffer → API.xslam_stop_speaker_stream`　[API.cs L730](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/Core/Sdk/Xslam/Scripts/API.cs#L730)

<a name="test-x14"></a>

### X14　Voice entry points

```text
Use G2 First Run for X14 only.
Voice entry points.
Check menu, build and service requirements for wake and recognition separately.
Stop at disabled entries and leave the microphone off.
Inspect support only.
No device writes.
```

**Conditional**　Check availability first　`StartAVW / StartASR → StopAVW / StopASR`　[XvSpeechVoiceDemo.cs L83](https://github.com/HMS-Unity/SiNGRAY_G2_NativeSDK/blob/11cbcce4405872be2e48a6ee26ab88ba3765ba40/Assets/XRFoundation/SampleScenes/SpeechVoice/Scripts/XvSpeechVoiceDemo.cs#L83)

[All checks](../README.md)　·　**English** · [日本語](../ja/08-media.md) · [简体中文](../zh/08-media.md)
