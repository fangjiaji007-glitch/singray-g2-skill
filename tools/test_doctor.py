"""Offline checks for SDK discovery, without starting adb."""
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/g2-first-run-zh/scripts"))
import first_run as kit


class AdbDiscovery(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.editor = self.root / "Unity Editor/Unity.exe"
        self.unity = self.editor.parent / "Data/PlaybackEngines/AndroidPlayer/SDK/platform-tools/adb.exe"
        self.android = self.root / "Android SDK/platform-tools/adb.exe"
        self.local = self.root / "Android/Sdk/platform-tools/adb.exe"

    def lookup(self, expected, env, explicit=None):
        # Python 3.8 on Windows requires the extension for fully qualified paths.
        def which(path):
            return str(path) if Path(path) == expected else None

        with patch.dict(os.environ, env, clear=True), patch.object(kit.sys, "platform", "win32"), \
                patch.object(kit.shutil, "which", side_effect=which):
            return kit.find_adb(explicit, self.editor)

    def test_unity_sdk(self):
        self.assertEqual(self.lookup(self.unity, {}), str(self.unity))

    def test_android_locations(self):
        for key in ("ANDROID_HOME", "ANDROID_SDK_ROOT"):
            with self.subTest(key=key):
                self.assertEqual(self.lookup(self.android, {key: str(self.android.parents[1])}), str(self.android))
        self.assertEqual(self.lookup(self.local, {"LOCALAPPDATA": str(self.root)}), str(self.local))

    def test_explicit_does_not_fall_back(self):
        self.assertIsNone(self.lookup(self.unity, {}, str(self.android)))
        self.assertEqual(self.lookup(self.android, {}, str(self.android)), str(self.android))


if __name__ == "__main__":
    unittest.main()
