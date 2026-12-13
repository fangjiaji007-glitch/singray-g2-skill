using System.Collections.Generic;
using Singray.Engine;
using UnityEngine;

// Edit the two constants below, then rebuild the APK.
public sealed class G2Fireworks : MonoBehaviour
{
    public const string Title = "Hello! World";  // 1-32 printable ASCII characters.
    public const float DurationSeconds = 20f;    // 5-300 seconds including the fade.

    // The scene builder assigns these references before Unity strips unused assets.
    public XvXRManager rig;
    public Camera leftEye, rightEye;
    public TextMesh greeting;
    public Shader sparkShader;

    const string Tag = "[G2Fireworks] ";
    const float Interval = 1.05f, Rise = 0.52f, Life = 1.65f;
    static readonly Color[] Palette = {
        new Color(1f, .33f, .48f), new Color(.22f, .95f, 1f),
        new Color(1f, .76f, .25f), new Color(.76f, .50f, 1f),
        new Color(.38f, 1f, .68f)
    };
    static readonly float[] Lanes = { -.27f, .25f, -.03f, .29f, -.20f, .08f };

    // All sparks share a single unlit mesh. Reuse the buffers on every frame.
    readonly List<Vector3> vertices = new List<Vector3>(1600);
    readonly List<Color32> colours = new List<Color32>(1600);
    readonly List<int> triangles = new List<int>(2400);
    Mesh mesh;
    Material material;
    float waitingSince, startedAt;
    int leftFrame = -1, rightFrame = -1;
    bool showing, stereo, fading;

    void Start()
    {
        waitingSince = Time.unscaledTime;
        Debug.Log(Tag + "WAIT timeout=30");
        if (!rig || !leftEye || !rightEye || !greeting || !greeting.font ||
            !sparkShader || !sparkShader.isSupported)
        {
            Fail("missing-rig-font-or-shader");
            return;
        }
        mesh = new Mesh { name = "Firework trails" };
        mesh.MarkDynamic();
        GetComponent<MeshFilter>().sharedMesh = mesh;
        material = new Material(sparkShader);
        GetComponent<MeshRenderer>().sharedMaterial = material;
    }

    bool DisplayReady()
    {
#if UNITY_ANDROID && !UNITY_EDITOR
        var device = rig.GetDevice();
        bool nativeReady;
        try { nativeReady = API.xslam_ready(); }
        catch (System.Exception error) { Fail(error.GetType().Name); return false; }
        bool connected = device != null && device.isConnected;
        bool calibrated = device != null && device.isReadFed;
        if (nativeReady && connected && calibrated) return true;
        if (showing || Time.unscaledTime - waitingSince >= 30f)
            Fail((showing ? "disconnected" : "startup-timeout") +
                " native=" + nativeReady + " connected=" + connected + " calibrated=" + calibrated);
#else
        Fail("android-player-required");
#endif
        return false;
    }

    void LateUpdate()
    {
        if (!DisplayReady()) return;
        if (!showing)
        {
            showing = true;
            startedAt = Time.unscaledTime;
            Debug.Log(Tag + "READY duration=" + DurationSeconds);
        }
        float elapsed = Time.unscaledTime - startedAt;
        if (!stereo && elapsed >= 4f)
        {
            Fail("stereo-timeout left=" + leftFrame + " right=" + rightFrame);
            return;
        }
        if (elapsed >= DurationSeconds) { Quit("complete"); return; }
        float remaining = DurationSeconds - elapsed;
        if (!fading && remaining <= 1.6f)
        {
            fading = true;
            Debug.Log(Tag + "FADE");
        }
        Draw(elapsed, Mathf.SmoothStep(0f, 1f, remaining / 1.6f));
    }

    // Culling callbacks for this mesh establish whether both Unity eye cameras
    // see it in one frame. A person still needs to check the optical output.
    void OnWillRenderObject()
    {
        if (!showing || stereo) return;
        if (Camera.current == leftEye) leftFrame = Time.frameCount;
        if (Camera.current == rightEye) rightFrame = Time.frameCount;
        if (leftFrame >= 0 && leftFrame == rightFrame)
        {
            stereo = true;
            Debug.Log(Tag + "STEREO frame=" + leftFrame);
        }
    }

    void Draw(float seconds, float fade)
    {
        greeting.color = new Color(1f, .96f, .85f, fade * Mathf.SmoothStep(0f, 1f, seconds / .6f));
        vertices.Clear();
        colours.Clear();
        triangles.Clear();
        int newest = Mathf.FloorToInt(seconds / Interval);
        for (int n = Mathf.Max(0, newest - 2); n <= newest; n++)
        {
            float age = seconds - n * Interval;
            if (age < Rise + Life)
                Firework(n, age, fade);
        }
        mesh.Clear();
        mesh.SetVertices(vertices);
        mesh.SetColors(colours);
        mesh.SetTriangles(triangles, 0);
    }

    void Firework(int n, float age, float fade)
    {
        var centre = new Vector3(Lanes[n % Lanes.Length], .11f + .025f * (n % 3), .06f * (n % 3 - 1));
        Color tint = Palette[n % Palette.Length];
        if (age < Rise)
        {
            var origin = new Vector3(centre.x < 0 ? -.39f : .39f, -.26f, 0f);
            Vector3 tip = Vector3.Lerp(origin, centre, 1f - Mathf.Pow(1f - age / Rise, 2f));
            tint.a = fade;
            Streak(tip, tip + (origin - centre) * .18f, .005f, tint);
            return;
        }

        // Distribute sparks over a sphere, then apply drag and gravity in metres.
        float t = age - Rise;
        float brightness = fade * (1f - Mathf.SmoothStep(0f, 1f, t / Life));
        const int count = 58;
        for (int i = 0; i < count; i++)
        {
            float z = (2f * i + 1f) / count - 1f;
            float r = Mathf.Sqrt(1f - z * z);
            float angle = 2.399963f * i + n;
            var direction = new Vector3(r * Mathf.Cos(angle), r * Mathf.Sin(angle), z);
            Vector3 velocity = direction * (.49f + .045f * (i % 4));
            Vector3 tip = centre + Flight(velocity, t);
            Vector3 tail = centre + Flight(velocity, Mathf.Max(0f, t - .14f));
            Color colour = i % 5 == 0 ? Color.Lerp(tint, Color.white, .8f) : tint;
            colour.a = brightness * Mathf.Clamp01((tip.y + .10f) / .07f);
            if (colour.a > 0f) Streak(tip, tail, .0038f, colour);
        }
    }

    static Vector3 Flight(Vector3 velocity, float t)
    {
        return velocity * ((1f - Mathf.Exp(-2.3f * t)) / 2.3f) + Vector3.down * (.12f * t * t);
    }

    void Streak(Vector3 tip, Vector3 tail, float width, Color colour)
    {
        Vector3 delta = tip - tail;
        delta.z = 0f;
        Vector3 axis = delta.sqrMagnitude > .000001f ? delta.normalized : Vector3.up;
        Vector3 side = new Vector3(-axis.y, axis.x, 0f) * width;
        int start = vertices.Count;
        vertices.Add(tip + axis * width);
        vertices.Add(tip + side);
        vertices.Add(tail - axis * width);
        vertices.Add(tip - side);
        colours.Add(colour);
        colours.Add(colour);
        colours.Add(Color.clear);
        colours.Add(colour);
        triangles.Add(start); triangles.Add(start + 1); triangles.Add(start + 2);
        triangles.Add(start); triangles.Add(start + 2); triangles.Add(start + 3);
    }

    void Fail(string reason)
    {
        Debug.LogError(Tag + "FAILED " + reason);
        Quit("failed");
    }

    void Quit(string reason)
    {
        enabled = false;
        Debug.Log(Tag + "QUIT reason=" + reason);
        Application.Quit();
    }

    void OnDestroy()
    {
        if (mesh) Destroy(mesh);
        if (material) Destroy(material);
    }
}
