"""Offline tests of the Skill installer's final directory rename (Python 3.8+)."""
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch


SCRIPT = Path(__file__).resolve().parents[1] / "skills/g2-first-run-zh/scripts/install.py"
SPEC = importlib.util.spec_from_file_location("g2_test_installer", SCRIPT)
installer = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(installer)


def windows_error(code):
    error = OSError("simulated Windows failure")
    error.winerror = code
    return error


class PublishTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.source = Path(tmp.name) / "staged"
        self.source.mkdir()
        (self.source / "SKILL.md").write_bytes(b"new")
        self.target = Path(tmp.name) / "installed"
        self.stage = Mock(spec=Path)
        self.elapsed = 0
        clock = patch.object(installer, "time")
        self.clock = clock.start()
        self.addCleanup(clock.stop)
        self.clock.monotonic.side_effect = lambda: 100 + self.elapsed
        self.clock.sleep.side_effect = self.advance

    def advance(self, seconds):
        self.assertGreater(seconds, 0)
        self.elapsed += seconds
        self.assertLessEqual(self.elapsed, 15)

    def test_transient_windows_locks_then_success(self):
        failures = iter([windows_error(code) for code in (5, 32, 33)])

        def rename(target):
            error = next(failures, None)
            if error:
                raise error
            return self.source.rename(target)

        self.stage.rename.side_effect = rename
        installer.publish(self.stage, self.target)
        self.assertEqual(self.stage.rename.call_count, 4)
        self.assertEqual(self.clock.sleep.call_count, 3)
        self.assertEqual((self.target / "SKILL.md").read_bytes(), b"new")
        self.assertFalse(self.source.exists())

    def test_target_created_during_retry_is_preserved(self):
        def concurrent_install(seconds):
            self.advance(seconds)
            self.target.mkdir()
            (self.target / "SKILL.md").write_bytes(b"customer edits")

        self.clock.sleep.side_effect = concurrent_install
        self.stage.rename.side_effect = windows_error(32)
        with self.assertRaises(ValueError):
            installer.publish(self.stage, self.target)
        self.stage.rename.assert_called_once_with(self.target)
        self.assertEqual((self.target / "SKILL.md").read_bytes(), b"customer edits")
        self.assertEqual((self.source / "SKILL.md").read_bytes(), b"new")

    def test_persistent_lock_expires_after_fifteen_seconds(self):
        error = windows_error(33)
        self.stage.rename.side_effect = error
        with self.assertRaises(OSError) as caught:
            installer.publish(self.stage, self.target)
        self.assertIs(caught.exception, error)
        self.assertAlmostEqual(self.elapsed, 15)
        self.assertGreater(self.stage.rename.call_count, 1)
        self.assertFalse(self.target.exists())

    def test_unrelated_os_errors_fail_immediately(self):
        for error in (windows_error(112), OSError("other error")):
            with self.subTest(error=error):
                self.stage.rename.reset_mock()
                self.stage.rename.side_effect = error
                with self.assertRaises(OSError) as caught:
                    installer.publish(self.stage, self.target)
                self.assertIs(caught.exception, error)
                self.stage.rename.assert_called_once_with(self.target)
                self.clock.sleep.assert_not_called()


if __name__ == "__main__":
    unittest.main()
