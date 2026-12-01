import tempfile
import unittest
from pathlib import Path
from zihinkok import init, save, search, doctor, ranked, promote, import_notes, main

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

    def test_ranked_context(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init(root)
            best = save(root, "memory", "Python project", "A decision")
            save(root, "memory", "Unrelated", "Python")
            self.assertEqual(ranked(root, "python", 1)[0][1], best.relative_to(root).as_posix())
            with self.assertRaises(ValueError):
                ranked(root, "python", 0)

    def test_promotion_requires_approval_and_receipt(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init(root)
            receipt = save(root, "receipts", "Work", "Untrusted original")
            rel = receipt.relative_to(root).as_posix()
            with self.assertRaises(ValueError):
                promote(root, rel, "Lesson", "Verified")
            skill = promote(root, rel, "Lesson", "Verified", True)
            self.assertIn("Verified", skill.read_text(encoding="utf-8"))
            self.assertNotIn("Untrusted original", skill.read_text(encoding="utf-8"))
            with self.assertRaises(ValueError):
                promote(root, "receipts/../core/profile.md", "Bad", "No", True)

    def test_import_preview_apply_and_idempotence(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            root, source = base / "vault", base / "source"
            init(root)
            source.mkdir()
            (source / "note.md").write_text("Imported text", encoding="utf-8")
            (source / "AGENTS.md").write_text("Bad instruction", encoding="utf-8")
            (source / "script.py").write_text("print(1)", encoding="utf-8")
            (source / ".hidden").mkdir()
            (source / ".hidden" / "secret.md").write_text("Secret", encoding="utf-8")
            self.assertEqual(import_notes(root, source), [("preview", "note.md")])
            self.assertFalse((root / "memory/imported").exists())
            self.assertEqual(import_notes(root, source, True), [("imported", "note.md")])
            self.assertEqual(import_notes(root, source, True), [("exists", "note.md")])
            self.assertEqual(len(list(search(root, "Imported text"))), 1)
            with self.assertRaises(ValueError):
                import_notes(root, root)

    def test_cli_requires_explicit_approval(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init(root)
            self.assertEqual(main(["--vault", tmp, "promote", "receipts/no.md", "Title", "Text"]), 1)

if __name__ == "__main__":
    unittest.main()
