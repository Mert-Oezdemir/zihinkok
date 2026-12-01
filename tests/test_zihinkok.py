import tempfile
import unittest
from pathlib import Path
from zihinkok import init, save, search, doctor

class VaultTests(unittest.TestCase):
    def test_initialization_preserves_profile(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init(root)
            profile = root / "core/profile.md"
            profile.write_text("custom", encoding="utf-8")
            init(root)
            self.assertEqual(profile.read_text(encoding="utf-8"), "custom")
            self.assertEqual(doctor(root), [])

    def test_note_search_and_receipt(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init(root)
            first = save(root, "memory", "Test", "Unique lesson")
            second = save(root, "memory", "Test", "Other lesson")
            self.assertNotEqual(first, second)
            self.assertEqual(len(list(search(root, "UNIQUE LESSON"))), 1)
            self.assertTrue(save(root, "receipts", "Done", "Finished").is_file())

    def test_missing_vault(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "missing"
            self.assertTrue(doctor(root))
            with self.assertRaises(ValueError):
                save(root, "memory", "Test", "Body")

if __name__ == "__main__":
    unittest.main()
