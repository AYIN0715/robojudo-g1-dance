import hashlib
import json
from pathlib import Path
import tempfile
import unittest
import zipfile
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from restore_artifacts import restore


class RestoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.archive = self.root / "input.zip"
        self.data = b"test artifact"
        with zipfile.ZipFile(self.archive, "w") as z:
            z.writestr("original/file.bin", self.data)
            z.writestr("unlisted.txt", b"never extract")
        self.manifest = {
            "archive_sha256": hashlib.sha256(self.archive.read_bytes()).hexdigest(),
            "files": [{"member": "original/file.bin", "path": "artifacts/file.bin",
                       "size_bytes": len(self.data), "sha256": hashlib.sha256(self.data).hexdigest()}],
        }
        self.write_manifest()

    def write_manifest(self):
        (self.root / "artifact-manifest.json").write_text(json.dumps(self.manifest))

    def test_exact_and_idempotent(self):
        self.assertEqual(restore(self.root, self.archive), 1)
        self.assertEqual((self.root / "artifacts/file.bin").read_bytes(), self.data)
        self.assertFalse((self.root / "unlisted.txt").exists())
        self.assertEqual(restore(self.root, self.archive), 0)

    def test_archive_hash(self):
        self.manifest["archive_sha256"] = "0" * 64
        self.write_manifest()
        with self.assertRaises(ValueError):
            restore(self.root, self.archive)
        self.assertFalse((self.root / "artifacts").exists())

    def test_member_hash(self):
        self.manifest["files"][0]["sha256"] = "0" * 64
        self.write_manifest()
        with self.assertRaises(ValueError):
            restore(self.root, self.archive)

    def test_path_traversal(self):
        self.manifest["files"][0]["path"] = "../outside.bin"
        self.write_manifest()
        with self.assertRaises(ValueError):
            restore(self.root, self.archive)

    def test_refuse_overwrite(self):
        target = self.root / "artifacts/file.bin"
        target.parent.mkdir()
        target.write_bytes(b"different")
        with self.assertRaises(FileExistsError):
            restore(self.root, self.archive)
        self.assertEqual(target.read_bytes(), b"different")

    def test_symlink(self):
        (self.root / "artifacts").symlink_to(self.root, target_is_directory=True)
        with self.assertRaises(ValueError):
            restore(self.root, self.archive)


if __name__ == "__main__":
    unittest.main()
