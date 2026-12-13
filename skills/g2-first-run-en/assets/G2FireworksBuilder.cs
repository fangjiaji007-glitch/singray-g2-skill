using System;
using Singray.Engine;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

// Place this script in Assets/G2Starter/Editor, and G2PilotBuild.cs in Assets/Editor.
public static class G2FireworksBuilder
{
    const string RigPath = "Assets/XRFoundation/Core/Sdk/XR/Resources/XvXRManager.prefab";
    const string ScenePath = "Assets/G2Starter/G2Fireworks.unity";

    public static void BuildApk()
    {
        G2PilotBuild.BuildFireworks(CreateScene());
    }

    public static string CreateScene()
    {
        if (!Application.isBatchMode)
            throw new InvalidOperationException("Run the starter build in a separate Unity batch project.");
        Validate(G2Fireworks.Title, G2Fireworks.DurationSeconds);
        var rigAsset = AssetDatabase.LoadAssetAtPath<GameObject>(RigPath);
        if (!rigAsset) throw new InvalidOperationException("Missing SDK prefab " + RigPath);

        var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
        RenderSettings.skybox = null;
        var rig = (GameObject)PrefabUtility.InstantiatePrefab(rigAsset);
        // This passive show has no hand interaction. Override only this instance.
        var device = Array.Find(rig.GetComponents<MonoBehaviour>(),
            script => script && script.GetType().Name == "XvDeviceManager");
        if (!device) throw new InvalidOperationException("Missing SDK device manager.");
        var settings = new SerializedObject(device);
        var gesture = settings.FindProperty("needStartGesture");
        if (gesture == null) throw new InvalidOperationException("Unexpected SDK gesture settings.");
        gesture.boolValue = false;
        settings.ApplyModifiedPropertiesWithoutUndo();

        Transform view = rig.transform.Find("Head/XvXRCamera");
        if (!view || !view.GetComponent<XvXRStereoController>())
            throw new InvalidOperationException("Missing the SDK stereo camera.");
        var root = new GameObject("G2 Fireworks", typeof(MeshFilter), typeof(MeshRenderer));
        root.transform.SetParent(view, false);
        root.transform.localPosition = Vector3.forward * 2.4f;
        var show = root.AddComponent<G2Fireworks>();
        show.rig = rig.GetComponent<XvXRManager>();
        show.leftEye = Eye(view, "LeftCamera");
        show.rightEye = Eye(view, "RightCamera");
        // Keep a serialized shader reference even if Always Included Shaders is empty.
        show.sparkShader = Shader.Find("Sprites/Default");
        if (!show.rig || !show.sparkShader)
            throw new InvalidOperationException("Missing XR manager or built-in sprite shader.");
        show.greeting = CreateTitle(root.transform);

        if (!EditorSceneManager.SaveScene(scene, ScenePath))
            throw new InvalidOperationException("Cannot save " + ScenePath);
        Debug.Log("[G2Fireworks] SCENE " + ScenePath);
        return ScenePath;
    }

    static Camera Eye(Transform view, string name)
    {
        Transform eye = view.Find(name);
        if (!eye || !eye.GetComponent<Camera>() || !eye.GetComponent<XvXREye>())
            throw new InvalidOperationException("Missing SDK eye " + name);
        return eye.GetComponent<Camera>();
    }

    static TextMesh CreateTitle(Transform parent)
    {
        Font font = Resources.GetBuiltinResource<Font>("LegacyRuntime.ttf");
        if (!font || !font.material)
            throw new InvalidOperationException("Missing Unity 2022.3 built-in font.");
        var title = new GameObject("Greeting").AddComponent<TextMesh>();
        title.transform.SetParent(parent, false);
        title.transform.localPosition = new Vector3(0f, -.16f, -.10f);
        title.anchor = TextAnchor.MiddleCenter;
        title.alignment = TextAlignment.Center;
        title.richText = false;
        title.font = font;
        title.fontSize = 96;
        title.characterSize = .01f;
        title.fontStyle = FontStyle.Bold;
        title.text = G2Fireworks.Title;
        title.color = Color.clear;
        var renderer = title.GetComponent<MeshRenderer>();
        renderer.sharedMaterial = font.material;
        renderer.sortingOrder = 1;
        Vector3 size = renderer.localBounds.size;
        // Some headless batch sessions defer TextMesh layout until the first render.
        if (size.x <= 0f || size.y <= 0f)
            size = new Vector3(.096f * title.text.Length, .096f, 0f);
        title.transform.localScale = Vector3.one * Mathf.Min(.69f / size.x, .112f / size.y);
        return title;
    }

    static void Validate(string title, float seconds)
    {
        if (string.IsNullOrWhiteSpace(title) || title.Length > 32 ||
            Array.Exists(title.ToCharArray(), ch => ch < ' ' || ch > '~'))
            throw new ArgumentException("Use 1 to 32 printable ASCII characters for Title.");
        if (!(seconds >= 5f && seconds <= 300f))
            throw new ArgumentException("Use 5 to 300 seconds for DurationSeconds.");
    }
}
