using System;
using System.Globalization;
using Singray.G2;
using UnityEngine;
using Stopwatch = System.Diagnostics.Stopwatch;

// Own the only RGB request in a dedicated XR scene. No image data is saved.
[DisallowMultipleComponent]
public sealed class G2RgbProbe : MonoBehaviour
{
    private const string Tag = "[G2-RGB] ";
    private const double Timeout = 15;
    private const double Window = 10;
    private const SingrayG2SensorStream Rgb = SingrayG2SensorStream.Rgb;
    private static G2RgbProbe owner;
    private readonly object gate = new object();
    private SingrayG2Manager sdk;
    private bool requested, accepting, announced;
    private double since, first, previous, maxGap, lastTimestamp;
    private int fresh, repeated, backwards, invalid, width, height, sizeChanges;

    private static double Now => (double)Stopwatch.GetTimestamp() / Stopwatch.Frequency;

#if G2_RGB_PROBE
    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
    private static void Attach()
    {
        if (FindObjectOfType<G2RgbProbe>() == null)
            new GameObject("G2 RGB Probe").AddComponent<G2RgbProbe>();
    }
#endif

    private void OnEnable()
    {
        if (owner != null && owner != this)
        {
            Debug.LogWarning(Tag + "duplicate component skipped");
            enabled = false;
            return;
        }
        owner = this;
        since = Now;
        first = previous = maxGap = 0;
        lastTimestamp = double.NegativeInfinity;
        fresh = repeated = backwards = invalid = width = height = sizeChanges = 0;
        announced = false;
        Debug.Log(Tag + "waiting for XR host");
    }

    private void Update()
    {
        try
        {
            if (!requested)
            {
                sdk = SingrayG2Manager.Instance;
                if (!sdk.IsSdkReady)
                {
                    if (Now - since >= Timeout) Finish("sdk-timeout");
                    return;
                }
                if (sdk.IsSensorRunning(Rgb))
                {
                    Finish("rgb-in-use");
                    return;
                }
                sdk.ConfigureRgb(new SingrayG2RgbSettings
                {
                    resolution = SingrayG2RgbResolution.R1280x720,
                    framesPerSecond = 30
                });
                Debug.Log(Tag + "mode=" + sdk.ActiveRuntimeMode + " request=1280x720@30");
                sdk.CameraFrameArrived += OnFrame;
                since = Now;
                requested = true;
                lock (gate) accepting = true;
                sdk.StartSensor(Rgb);
            }
            if (sdk == null || !sdk.IsSdkReady)
            {
                Finish("sdk-lost");
                return;
            }
            string reason = null;
            lock (gate)
            {
                if (fresh > 0 && !announced)
                {
                    Debug.Log(Tag + "firstFrameSec=" + (first - since).ToString("F3", CultureInfo.InvariantCulture));
                    announced = true;
                }
                if (fresh == 0 && Now - since >= Timeout) reason = "first-frame-timeout";
                if (fresh > 0 && Now - first >= Window) reason = "window-ended";
            }
            if (reason != null) Finish(reason);
        }
        catch (Exception error)
        {
            Debug.LogError(Tag + error.GetType().Name + " " + error.Message);
            Finish("exception");
        }
    }

    // Callback threading is backend-dependent. Only inspect immutable metadata here.
    private void OnFrame(SingrayG2SensorStream stream, SingrayG2CameraFrame frame)
    {
        if (stream != Rgb) return;
        lock (gate)
        {
            if (!accepting) return;
            double now = Now;
            if (fresh == 0 ? now - since >= Timeout : now - first >= Window) return;
            double stamp = frame.Timestamp;
            if (frame.Width <= 0 || frame.Height <= 0 || double.IsNaN(stamp) || double.IsInfinity(stamp)
                || stamp <= 0 || ReferenceEquals(frame.Texture, null))
            {
                invalid++;
                return;
            }
            if (stamp == lastTimestamp) { repeated++; return; }
            if (stamp < lastTimestamp) { backwards++; return; }
            if (fresh == 0) first = now;
            else
            {
                maxGap = Math.Max(maxGap, now - previous);
                if (width != frame.Width || height != frame.Height) sizeChanges++;
            }
            previous = now;
            lastTimestamp = stamp;
            width = frame.Width;
            height = frame.Height;
            fresh++;
        }
    }

    private void Finish(string reason)
    {
        lock (gate) accepting = false;
        double elapsed = fresh == 0 ? 0 : Math.Min(Window, Now - first);
        if (fresh > 0) maxGap = Math.Max(maxGap, first + elapsed - previous);
        Debug.Log(string.Format(CultureInfo.InvariantCulture,
            Tag + "end={0} elapsedSec={1:F3} actual={2}x{3} fresh={4} repeated={5} backwards={6} " +
            "invalid={7} sizeChanges={8} freshFramesPerSec={9:F2} maxGapMs={10:F2}",
            reason, elapsed, width, height, fresh, repeated, backwards, invalid, sizeChanges,
            elapsed > 0 ? fresh / elapsed : 0, maxGap * 1000));
        enabled = false;
    }

    private void OnApplicationPause(bool paused)
    {
        if (paused && enabled) Finish("interrupted");
    }

    private void OnDisable()
    {
        if (owner == this) owner = null;
        lock (gate) accepting = false;
        if (!requested) return;
        requested = false;
        if (sdk == null) return;
        sdk.CameraFrameArrived -= OnFrame;
        try
        {
            sdk.StopSensor(Rgb);
            Debug.Log(Tag + "stop=requested");
        }
        catch (Exception error) { Debug.LogError(Tag + "stop failed: " + error.Message); }
    }
}
