# Samples available to customers

For “fireworks”, “HelloFireworks” or “Fireworks”, follow the fireworks workflow in build.md directly. All programs use the included source files and the public SDK. Use this inventory unless the customer supplies additional files.

| Goal | Target | What to observe |
|---|---|---|
| Build a first fireworks app | fireworks · G2 Starter Fireworks · com.singray.starter.fireworks | A dedicated XR scene is generated automatically. Look straight ahead for Hello! World and colorful fireworks. Check that the app fades out and exits after about 20 seconds. Compare the app log with what the wearer sees. |
| Read IMU data during a head turn | imu · com.singray.g2imucheck | Record startup, rest, head movement and resource release. Check how duplicate timestamps are handled. See 18.1 in probes.md. |
| Inspect actual camera frames | rgb · com.singray.g2rgbcheck | With permission to use the camera, run for 10 seconds. Record the actual dimensions, frame rate after deduplication and longest gap. See 07.2. |
| Try the official interactions | hub · SDK Samples Hub | Select SDKSamples.unity explicitly, open a category and choose a feature. |
| Inspect cameras and sensors | viewer · Camera Viewer | Switch one supported stream at a time, check for new frames, stop the stream and restart it. |

## The 14 public Hub entries

Follow the menus in the installed version. Test each item and exit to Home. If a permission, physical test object or interface is missing, record the prerequisite and continue with the remaining items. Connect and install only when the user wants to run the headset.

| Category | Features and basic tasks |
|---|---|
| Sensors & Cameras | In Camera Viewer, start and stop the color stream. In RGBD, select an image pixel and check for a valid 3D point. In ToF Point Cloud, observe how the points change with object distance. With approval, make a short recording in MR Video Capture and check the file. |
| Spatial Understanding | Use Plane Detection to identify a tabletop. In Spatial Map, save and reload a new test map. In Spatial Mesh, inspect geometry and collisions. In Tag Recognizer, compare the ID and pose with the supplied marker. |
| Interaction | In Keyboard, enter test text and clear it. In Static Gesture, change gestures and watch the classification. In MRTK2, try ray selection, grabbing and the confirmation button. Check that each input triggers only once. |
| Media & System | In Media Recorder, test a short authorized recording and stop it. Test RTSP Streamer only with an approved LAN and receiver. In System Settings, check reads first. If asked to change a setting, record the original value and restore it afterward. |

Select standalone scenes such as KeyInput and Gaze according to the scenes and dependencies actually present in the public project. A scene file in the SDK does not establish support on a particular device model. For a full feature test, use probes.md to create a separate checklist. Opening a menu alone cannot establish performance.
