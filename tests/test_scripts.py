#!/usr/bin/env python3
"""Regression tests for safe installation, config creation, and routing."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "shared"))
from project_detect import detect  # noqa: E402


class ProjectDetectTests(unittest.TestCase):
    def test_esp_idf_wins_over_generic_cmake(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "sdkconfig").touch()
            (root / "CMakeLists.txt").touch()
            (root / "main").mkdir()
            (root / "main" / "CMakeLists.txt").touch()
            result = detect(root)
        self.assertEqual(result["classification"], "esp-idf")
        self.assertIn("build-idf", result["suggested_skills"])
        self.assertNotIn("build-cmake", result["suggested_skills"])
        self.assertNotIn("flash-openocd", result["suggested_skills"])

    def test_unsupported_vendor_project_requires_manual_selection(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "board.uvprojx").touch()
            result = detect(root)
        self.assertTrue(result["manual_selection_required"])
        self.assertIn("keil", result["manual_selection_required"][0])


class ScriptSafetyTests(unittest.TestCase):
    def run_script(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, *args],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_init_refuses_silent_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            config = Path(temporary) / "workflow.json"
            config.write_text('{"keep": true}\n', encoding="utf-8")
            refused = self.run_script("scripts/em_config.py", "--init", str(config))
            self.assertNotEqual(refused.returncode, 0)
            self.assertEqual(config.read_text(encoding="utf-8"), '{"keep": true}\n')
            forced = self.run_script("scripts/em_config.py", "--init", str(config), "--force")
            self.assertEqual(forced.returncode, 0, forced.stderr)
            self.assertEqual(json.loads(config.read_text(encoding="utf-8"))["project"]["name"], "firmware-project")

    def test_install_replace_is_explicit_and_complete(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary) / "skills"
            installed = self.run_script("scripts/install.py", "--target", str(target))
            self.assertEqual(installed.returncode, 0, installed.stderr)
            self.assertTrue((target / "flash-openocd" / "shared" / "safety.md").is_file())
            refused = self.run_script("scripts/install.py", "--target", str(target))
            self.assertNotEqual(refused.returncode, 0)
            replaced = self.run_script("scripts/install.py", "--target", str(target), "--replace")
            self.assertEqual(replaced.returncode, 0, replaced.stderr)
            self.assertFalse(list(target.glob(".embedskills-stage-*")))
            self.assertFalse(list(target.glob(".embedskills-backup-*")))


if __name__ == "__main__":
    unittest.main()
