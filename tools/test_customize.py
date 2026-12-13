"""Offline regression tests. No Unity, Android tools or network traffic."""
from contextlib import ExitStack
import json
from pathlib import Path
import struct
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile


scripts = sorted((Path(__file__).resolve().parents[1] / "skills").glob("g2-first-run-*/scripts/first_run.py"))
if scripts:
    sys.path.insert(0, str(scripts[0].parent))
import customize as c


class VariantTests(unittest.TestCase):
    def setUp(self):
        stack = ExitStack()
        self.addCleanup(stack.close)
        self.work = Path(stack.enter_context(tempfile.TemporaryDirectory())).resolve()
        self.config = c.parameters('HELLO G2', 8, '#61deff, #FFBA32')
        self.app = dict(c.kit.recipe("fireworks"), version="0.4.0")
        self.project = self.work / "check-01/fireworks"
        self.source = self.project / c.SOURCE
        self.scene = self.project / self.app["scene"]
        for src, dest in self.app["files"].items():
            target = self.project / dest
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes((c.kit.ROOT.parent / src).read_bytes())
        self.base_source = self.source.read_bytes()
        self.scene.write_bytes(b"default scene")
        c.write_record(self.project / "G2-starter.json", dict(self.app, version="0.3.1"))
        self.pinned = c.q.read_json(c.kit.ROOT / "reference.json")
        self.pinned["projectHashes"] = {}
        for rel in c.q.PINNED:
            target = self.project / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(b"test input")
            self.pinned["projectHashes"][rel] = c.q.normalized_sha(target)
        self.editor = self.work / "Editor/Unity.exe"
        self.editor.parent.mkdir()
        self.editor.touch()
        managed = self.editor.parent / "Data/Managed"
        managed.mkdir(parents=True)
        (managed / "UnityEditor.dll").touch()
        self.path = self.work / "runs/fireworks-default/receipt.json"
        self.path.parent.mkdir(parents=True)
        self.apk = self.path.with_name(self.app["apk"])
        self.apk.write_bytes(b"default artifact")
        self.log = self.path.with_name("Editor.log")
        self.log.write_text("test log")
        self.gradle = self.project / c.q.GRADLE / "launcher/build/outputs/apk/release"
        self.gradle.mkdir(parents=True)
        self.gradle_apk = self.gradle / "launcher-release.apk"
        self.gradle_apk.write_bytes(self.apk.read_bytes())
        c.write_record(self.gradle / "output-metadata.json", {"applicationId": self.app["package"]})
        boot = self.project / c.q.GRADLE / "unityLibrary/src/main/assets/bin/Data/boot.config"
        boot.parent.mkdir(parents=True)
        boot.write_text("build-guid=original\n")
        short = dict(sha256=c.sdk.sha256_file(self.apk), signerSha256="test signer")
        self.env_path = self.path.with_name("environment.json")
        checks = dict.fromkeys(("build", "inputs", "signature", "identity", "scene", "permissions", "native"), True)
        c.write_record(self.env_path, dict(status="environment_verified", kit="0.3.1", sdk=self.app["sdk"],
                       rebuilt=short, checks=checks, editor=c.sdk.LOCK["editor"], rebuiltGuid="original",
                       reference={"sha256":self.pinned["sha256"]}))
        c.write_record(self.path, dict(short, project=str(self.project), apk=str(self.apk), log=str(self.log),
                       editor={"editor":str(self.editor)}, unityExit=0, status="apk_verified", kit="0.3.1",
                       entry=self.app["entry"], sdk=self.app["sdk"]))
        verified = dict(self.pinned, **short, defaultGreetingPresent=True)
        stack.enter_context(patch.object(c.q, "load_reference", return_value=self.pinned))
        stack.enter_context(patch.object(c.kit, "verify_apk", return_value=verified))
        stack.enter_context(patch.object(c.q, "apk_facts", return_value=("original", self.pinned["native"], {})))
        self.evidence = stack.enter_context(patch.object(c.q, "build_evidence", return_value=True))
        self.builder = stack.enter_context(patch.object(c.kit, "build", side_effect=self.mock_build))

    def run_variant(self):
        return c.build_variant(self.work, self.path, self.app, self.config, None)

    def mock_build(self, project, editor, app, work):
        self.assertEqual(editor, self.editor)
        self.assertEqual(app["apk"], c.OUTPUT)
        self.assertEqual(self.source.read_bytes(), c.customize(self.base_source, self.config))
        self.scene.write_bytes(b"new scene")
        self.gradle_apk.write_bytes(b"new intermediate")
        apk = Path(tempfile.mkdtemp(dir=work / "runs")) / app["apk"]
        title = self.config["title"].encode("ascii")
        with zipfile.ZipFile(apk, "w") as z:
            z.writestr("assets/bin/Data/level0", struct.pack("<I", len(title)) + title)
            z.writestr("assets/bin/Data/Managed/Metadata/global-metadata.dat", c.marker(self.config))
        return dict(apk=str(apk), sha256=c.sdk.sha256_file(apk), apkVerified=True, unityExit=0,
                    signerSha256="test signer", signatureSchemes=["v2"], package=app["package"])

    def test_custom_source(self):
        text = c.customize(self.base_source, self.config).decode("utf8")
        self.assertIn('Title = "HELLO G2";', text)
        self.assertIn("DurationSeconds = 8f;", text)
        self.assertIn("remaining <= 1.6f", text)
        self.assertIn('if (elapsed >= DurationSeconds) { Quit("complete"); return; }', text)
        self.assertNotIn("Color.white", text)
        self.assertIn("new Color(97f / 255f, 222f / 255f, 255f / 255f)", text)
        self.assertIn("new Color(255f / 255f, 186f / 255f, 50f / 255f)", text)
        self.assertIn("G2_CUSTOM seconds=8 colors=#61DEFF,#FFBA32", text)
        self.assertIn("Color colour = tint;", text)

    def test_quote_and_backslash(self):
        title = '"\\#; /*'
        text = c.customize(self.base_source, dict(self.config, title=title)).decode("utf8")
        self.assertIn("Title = " + json.dumps(title) + ";", text)

    def test_reject_bad_input(self):
        for args in ((" ",8,"#FFFFFF"), ("X\n",8,"#FFFFFF"), ("X"*33,8,"#FFFFFF"),
                     ("X",4,"#FFFFFF"), ("X",301,"#FFFFFF"), ("X","NaN","#FFFFFF"),
                     ("X",8,"#FED"), ("X",8,"#123456,foo"), ("X",8,"#123456);")):
            with self.subTest(args=args), self.assertRaises(ValueError):
                c.parameters(*args)

    def test_repeat_variant_and_preserve_evidence(self):
        first = self.run_variant()
        self.assertEqual(self.source.read_bytes(), self.base_source)
        self.assertEqual(self.scene.read_bytes(), b"default scene")
        self.assertEqual(self.apk.read_bytes(), b"default artifact")
        self.assertEqual(Path(first["source"]).read_bytes(), c.customize(self.base_source, self.config))
        proof = c.q.read_json(Path(first["defaultEvidence"]))
        self.assertEqual(proof["gradleSha256"], first["defaultSha256"])
        self.assertEqual(proof["baseline"]["buildGuid"], "original")
        self.assertNotEqual(self.gradle_apk.read_bytes(), self.apk.read_bytes())
        self.assertFalse(first["deviceTested"])
        self.config = c.parameters("SECOND", 12, "#88FFAA")
        second = self.run_variant()
        self.assertNotEqual(first["sha256"], second["sha256"])
        self.assertEqual(c.sdk.sha256_file(Path(first["apk"])), first["sha256"])
        self.assertEqual(first["defaultEvidence"], second["defaultEvidence"])
        self.assertEqual(self.evidence.call_count, 3)  # First baseline + both new builds.

    def test_reject_wrong_packed_title_or_marker(self):
        apk = Path(self.run_variant()["apk"])
        for changed in (dict(self.config, title="HELLO"), dict(self.config, seconds=9),
                        dict(self.config, colors=["#00FF00"])):
            with self.assertRaises(ValueError):
                c.check_content(apk, changed)

    def test_rollback_on_failure(self):
        def fail(*args):
            self.scene.write_bytes(b"broken")
            raise RuntimeError("simulated failure")
        self.builder.side_effect = fail
        with self.assertRaises(RuntimeError):
            self.run_variant()
        self.assertEqual(self.source.read_bytes(), self.base_source)
        self.assertEqual(self.scene.read_bytes(), b"default scene")
        self.assertEqual(self.apk.read_bytes(), b"default artifact")

    def test_preserve_user_edits(self):
        self.source.write_bytes(b"customer edit")
        with self.assertRaises(ValueError):
            self.run_variant()
        self.assertEqual(self.source.read_bytes(), b"customer edit")
        self.builder.assert_not_called()

    def test_reject_failed_qualification(self):
        env = c.q.read_json(self.env_path)
        env["checks"]["inputs"] = False
        self.env_path.write_text(json.dumps(env))
        with self.assertRaises(ValueError):
            self.run_variant()
        self.builder.assert_not_called()

    def test_reject_modified_proof(self):
        first = self.run_variant()
        Path(first["defaultEvidence"]).write_text("{}")
        with self.assertRaises(ValueError):
            self.run_variant()
        self.builder.assert_called_once()


if __name__ == "__main__":
    unittest.main()
