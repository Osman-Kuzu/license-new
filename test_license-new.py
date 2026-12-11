import subprocess, sys, tempfile, unittest
from pathlib import Path

class T(unittest.TestCase):
    def test_new(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "req.txt").write_text("requests==2.31.0\nflask==3.0.0\n", encoding="utf-8")
            (root / "old.txt").write_text("requests==2.31.0\n", encoding="utf-8")
            (root / "lic.txt").write_text("flask Apache-2.0\n", encoding="utf-8")
            r = subprocess.run([sys.executable, "license-new.py", str(root/"req.txt"), str(root/"old.txt"), str(root/"lic.txt")], capture_output=True, text=True, cwd=Path(__file__).parent)
        self.assertEqual(r.returncode, 1)
        self.assertIn("new: flask Apache-2.0", r.stdout)
        self.assertNotIn("requests", r.stdout)

if __name__ == "__main__":
    unittest.main()
