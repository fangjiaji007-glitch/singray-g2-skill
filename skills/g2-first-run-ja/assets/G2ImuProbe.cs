using System;
using System.Globalization;
using Singray.G2;
using UnityEngine;

// Use in a dedicated XR scene without other IMU consumers. Run once per enable.
[DisallowMultipleComponent]
public sealed class G2ImuProbe : MonoBehaviour
{
    private const string Tag = "[G2-IMU] ";
    private const float ReadyTimeout = 15f;
    private const float Window = 10f;
    private static G2ImuProbe owner;
    private SingrayG2Manager sdk;
    private bool started;
    private float since;
    private double lastTimestamp;
    private int fresh, repeated, backwards, unavailable, invalid;
    private float peakGyro;

#if G2_IMU_PROBE
    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
    private static void Attach()
    {
        if (FindObjectOfType<G2ImuProbe>() == null)
            new GameObject("G2 IMU Probe").AddComponent<G2ImuProbe>();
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
        since = Time.realtimeSinceStartup;
        fresh = repeated = backwards = unavailable = invalid = 0;
        lastTimestamp = double.NegativeInfinity;
        peakGyro = 0;
        Debug.Log(Tag + "waiting for XR host");
    }

    private void Update()
    {
        try
        {
            float now = Time.realtimeSinceStartup;
            if (!started)
            {
                sdk = SingrayG2Manager.Instance;
                if (!sdk.IsSdkReady)
                {
                    if (now - since >= ReadyTimeout) Finish("sdk-timeout");
                    return;
                }
                int result = sdk.StartImu();
                Debug.Log(Tag + "mode=" + sdk.ActiveRuntimeMode + " startRaw=" + result);
                if (result == -2)
                {
                    Finish("start-not-ready");
                    return;
                }
                started = true;
                since = now;
            }
            if (sdk == null || !sdk.IsSdkReady)
            {
                Finish("sdk-lost");
                return;
            }
            if (now - since >= Window)
            {
                Finish("window-ended");
                return;
            }

            SingrayG2ImuSample sample;
            if (!sdk.TryGetImuSample(out sample)) { unavailable++; return; }
            double t = sample.Timestamp;
            float gyro = sample.AngularVelocity.magnitude;
            if (double.IsNaN(t) || double.IsInfinity(t) || float.IsNaN(gyro) || float.IsInfinity(gyro))
            {
                invalid++;
                return;
            }
            if (t == lastTimestamp) { repeated++; return; }
            if (t < lastTimestamp) { backwards++; return; }
            lastTimestamp = t;
            fresh++;
            peakGyro = Mathf.Max(peakGyro, gyro);
            if (fresh == 1)
                Debug.Log(Tag + "firstSampleSec=" + (now - since).ToString("F3", CultureInfo.InvariantCulture));
        }
        catch (Exception error)
        {
            Debug.LogError(Tag + error.GetType().Name + " " + error.Message);
            Finish("exception");
        }
    }

    private void Finish(string reason)
    {
        float elapsed = Time.realtimeSinceStartup - since;
        Debug.Log(string.Format(CultureInfo.InvariantCulture,
            Tag + "end={0} elapsedSec={1:F3} fresh={2} repeated={3} backwards={4} unavailable={5} invalid={6} " +
            "freshReadsPerSec={7:F2} peakGyroRaw={8:F4}",
            reason, elapsed, fresh, repeated, backwards, unavailable, invalid,
            elapsed > 0 ? fresh / elapsed : 0, peakGyro));
        enabled = false;
    }

    private void OnApplicationPause(bool paused)
    {
        if (paused && enabled) Finish("interrupted");
    }

    private void OnDisable()
    {
        if (owner == this) owner = null;
        if (!started) return;
        started = false;
        if (sdk == null) return;
        try { Debug.Log(Tag + "stopRaw=" + sdk.StopImu()); }
        catch (Exception error) { Debug.LogError(Tag + "stop failed: " + error.Message); }
    }
}
