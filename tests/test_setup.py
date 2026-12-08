"""Unit tests for setup script, packaging, and deterministic ID calculation."""

import hashlib
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestSetup(unittest.TestCase):
    def test_deterministic_extension_id_format(self):
        """Verify the Chrome unpacked extension ID calculation algorithm."""
        path = os.path.join(REPO_ROOT, "extension")
        h = hashlib.sha256(path.encode("utf-8")).digest()[:16]
        ext_id = "".join(chr(ord("a") + (b >> 4)) + chr(ord("a") + (b & 0x0F)) for b in h)

        self.assertEqual(len(ext_id), 32)
        self.assertTrue(all("a" <= c <= "p" for c in ext_id))

    def test_setup_scripts_exist_and_executable(self):
        setup_sh = os.path.join(REPO_ROOT, "setup.sh")
        package_sh = os.path.join(REPO_ROOT, "scripts", "package.sh")

        self.assertTrue(os.path.isfile(setup_sh))
        self.assertTrue(os.access(setup_sh, os.X_OK))

        self.assertTrue(os.path.isfile(package_sh))
        self.assertTrue(os.access(package_sh, os.X_OK))

    def test_setup_script_help_flag(self):
        res = subprocess.run(
            ["bash", os.path.join(REPO_ROOT, "setup.sh"), "--help"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(res.returncode, 0)
        self.assertIn("Usage: ./setup.sh", res.stdout)
        self.assertIn("--doctor", res.stdout)

    def test_package_script_builds_complete_bundle(self):
        """Verify package.sh creates a self-contained zip with setup, host, and extension files."""
        with tempfile.TemporaryDirectory() as tmpdir:
            res = subprocess.run(
                ["bash", os.path.join(REPO_ROOT, "scripts", "package.sh"), tmpdir],
                capture_output=True,
                text=True,
            )
            self.assertEqual(res.returncode, 0, res.stderr)
            zip_path = os.path.join(tmpdir, "yt-dlp-extension.zip")
            self.assertTrue(os.path.isfile(zip_path))

            with zipfile.ZipFile(zip_path, "r") as z:
                names = set(z.namelist())
                self.assertIn("setup.sh", names)
                self.assertIn("extension/manifest.json", names)
                self.assertIn("native-host/host.py", names)
                self.assertIn("scripts/install.sh", names)
                self.assertFalse(any("__pycache__" in n or n.endswith(".pyc") for n in names))

                setup_mode = (z.getinfo("setup.sh").external_attr >> 16) & 0o777
                host_mode = (z.getinfo("native-host/host.py").external_attr >> 16) & 0o777
                self.assertTrue(setup_mode & 0o100, "setup.sh should retain owner execute bit")
                self.assertTrue(host_mode & 0o100, "host.py should retain owner execute bit")


if __name__ == "__main__":
    unittest.main()
