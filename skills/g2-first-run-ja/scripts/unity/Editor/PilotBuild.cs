using System;
using System.IO;
using UnityEditor;
using UnityEditor.Android;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;
using UnityEditorInternal;
using UnityEngine;

public static class G2PilotBuild
{
    private const string EditorVersion = "2022.3.62f3";
    private const string EditorRevision = "96770f904ca7";
    private const string ViewerScene = "Assets/XRFoundation/SampleScenes/Viewer/Scenes/Viewer.unity";
    private const string HubScene = "Assets/XRFoundation/SampleScenes/SDKSampleHub/Scenes/SDKSamples.unity";
    private const string ProbeScene = "Assets/XRFoundation/SampleScenes/MRTK2/Scenes/MRTK2.unity";
    private const string StarterScene = "Assets/G2Starter/G2Fireworks.unity";

    // Called by Unity -executeMethod G2PilotBuild.Perform in the isolated SDK checkout.
    public static void Perform()
    {
        string scene = Environment.GetEnvironmentVariable("G2_BUILD_SCENE");
        if (scene != ViewerScene && scene != HubScene && scene != ProbeScene)
            throw new ArgumentException("Unexpected entry scene.");
        Build(scene);
    }

    public static void BuildFireworks(string scene)
    {
        if (scene != StarterScene)
            throw new ArgumentException("The generated starter scene is missing.");
        Build(scene);
    }

    private static void Build(string scene)
    {
        string output = Environment.GetEnvironmentVariable("G2_BUILD_APK");
        if (string.IsNullOrWhiteSpace(output) || !Path.IsPathRooted(output) ||
            Path.GetFullPath(output) != output || !string.Equals(Path.GetExtension(output), ".apk", StringComparison.OrdinalIgnoreCase))
            throw new ArgumentException("G2_BUILD_APK must be a normalized, absolute .apk path.");
        if (File.Exists(output) || Directory.Exists(output))
            throw new IOException("The output path already exists: " + output);

        string revision = InternalEditorUtility.GetUnityBuildHash();
        if (Application.unityVersion != EditorVersion || string.IsNullOrEmpty(revision) ||
            !revision.StartsWith(EditorRevision, StringComparison.OrdinalIgnoreCase))
            throw new InvalidOperationException("Unexpected Unity Editor: " + Application.unityVersion + " (" + revision + ")");
        if (EditorUserBuildSettings.activeBuildTarget != BuildTarget.Android ||
            !BuildPipeline.IsBuildTargetSupported(BuildTargetGroup.Android, BuildTarget.Android))
            throw new InvalidOperationException("Start the editor with -buildTarget Android and Android Build Support installed.");
        if (PlayerSettings.GetScriptingBackend(NamedBuildTarget.Android) != ScriptingImplementation.IL2CPP ||
            PlayerSettings.Android.targetArchitectures != AndroidArchitecture.ARM64 ||
            (int)PlayerSettings.Android.minSdkVersion != 30 || (int)PlayerSettings.Android.targetSdkVersion != 35)
            throw new InvalidOperationException("Expected Android IL2CPP, ARM64 only, minimum API 30 and target API 35.");
        if (EditorUserBuildSettings.buildAppBundle || EditorUserBuildSettings.exportAsGoogleAndroidProject)
            throw new InvalidOperationException("The Android output settings must produce an APK.");
        if (AssetDatabase.LoadAssetAtPath<SceneAsset>(scene) == null)
            throw new InvalidOperationException("Unity could not import the selected scene: " + scene);

        RequireBundledTool("SDK", AndroidExternalToolsSettings.sdkRootPath);
        RequireBundledTool("NDK", AndroidExternalToolsSettings.ndkRootPath);
        RequireBundledTool("OpenJDK", AndroidExternalToolsSettings.jdkRootPath);
        RequireBundledTool(Path.Combine("Tools", "gradle"), AndroidExternalToolsSettings.gradlePath);

        Directory.CreateDirectory(Path.GetDirectoryName(output));
        Debug.Log("G2Pilot building " + scene + " with " + Application.unityVersion + " (" + revision + ")");
        // Passing the explicit scene array preserves EditorBuildSettings.scenes in the upstream project.
        string[] defines = Array.Empty<string>();
        if (scene == StarterScene)
        {
            SetIdentity("G2 Starter Fireworks", "com.singray.starter.fireworks");
        }
        if (scene == ProbeScene)
        {
            bool imu = AssetDatabase.LoadAssetAtPath<MonoScript>("Assets/G2ImuProbe.cs") != null;
            bool rgb = AssetDatabase.LoadAssetAtPath<MonoScript>("Assets/G2RgbProbe.cs") != null;
            if (imu == rgb)
                throw new InvalidOperationException("Include exactly one probe in this test project.");
            // This entry runs exclusively in a disposable copy of the SDK project.
            SetIdentity(imu ? "G2 IMU Check" : "G2 RGB Check",
                imu ? "com.singray.g2imucheck" : "com.singray.g2rgbcheck");
            defines = new[] { imu ? "G2_IMU_PROBE" : "G2_RGB_PROBE" };
        }
        BuildReport report = BuildPipeline.BuildPlayer(new BuildPlayerOptions {
            scenes = new[] { scene },
            extraScriptingDefines = defines,
            target = BuildTarget.Android,
            locationPathName = output,
            options = BuildOptions.None
        });
        BuildSummary result = report.summary;
        Debug.Log(string.Format("G2Pilot result={0} errors={1} warnings={2} bytes={3} output={4}",
            result.result, result.totalErrors, result.totalWarnings, result.totalSize, result.outputPath));
        if (result.result != BuildResult.Succeeded || !File.Exists(output) || new FileInfo(output).Length == 0)
            throw new InvalidOperationException("Unity did not produce the requested APK.");
    }

    private static void SetIdentity(string displayName, string packageName)
    {
        PlayerSettings.productName = displayName;
        PlayerSettings.SetApplicationIdentifier(NamedBuildTarget.Android, packageName);
        if (PlayerSettings.GetApplicationIdentifier(NamedBuildTarget.Android) != packageName)
            throw new InvalidOperationException("Check the Android application identifier override in the project copy.");
    }

    private static void RequireBundledTool(string relativePath, string configuredPath)
    {
        string bundled = Path.GetFullPath(Path.Combine(EditorApplication.applicationContentsPath,
            "PlaybackEngines", "AndroidPlayer", relativePath));
        // Empty selects Unity's bundled installation. A configured override must resolve to the same folder.
        string actual = string.IsNullOrWhiteSpace(configuredPath) ? bundled : Path.GetFullPath(configuredPath);
        string effective = actual.TrimEnd(Path.DirectorySeparatorChar, Path.AltDirectorySeparatorChar);
        StringComparison comparison = Path.DirectorySeparatorChar == '\\' ? StringComparison.OrdinalIgnoreCase : StringComparison.Ordinal;
        if (!string.Equals(effective, bundled, comparison) || !Directory.Exists(effective))
            throw new InvalidOperationException("Expected " + bundled + " for " + relativePath + ", resolved " + effective);
        Debug.Log("G2Pilot tool " + relativePath + "=" + effective);
    }
}
