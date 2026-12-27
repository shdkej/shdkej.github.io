import tempfile
import unittest
from pathlib import Path

from sync_obsidian import TOPICS, blob_id, plan, snapshot


class SyncTests(unittest.TestCase):
    def test_scope_and_placeholder(self):
        with tempfile.TemporaryDirectory() as tmp:
            vault = Path(tmp)
            for i, topic in enumerate(TOPICS[:7], 1):
                (vault / f"{i}.{topic}").mkdir()
            for name in ("1.Fundamental/Example.md", "2026-12.md", "2026-15.md", "Private.md", "5.Human/.secret.md"):
                (vault / name).write_text("sample")
            self.assertEqual(set(snapshot(vault)), {"Fundamental/Example.md", "2026-12.md"})
            (vault / "1.Fundamental/.Missing.md.icloud").touch()
            with self.assertRaisesRegex(ValueError, "iCloud"):
                snapshot(vault)

    def test_three_way_merge_and_opt_in_month_deletion(self):
        baseline = {"Idea/A.md": blob_id(b"old"), "2026-12.md": blob_id(b"month")}
        remote = {"Idea/A.md": ("100644", blob_id(b"server")), "2026-12.md": ("100644", baseline["2026-12.md"])}
        changes, saved = plan({"Idea/A.md": b"old"}, remote, baseline, False, [])
        self.assertEqual(changes, {})
        self.assertEqual(saved, baseline)
        with self.assertRaisesRegex(ValueError, "Git"):
            plan({"Idea/A.md": b"phone"}, remote, baseline, False, [])
        changes, saved = plan({"Idea/A.md": b"old"}, remote, baseline, False, ["2026-12"])
        self.assertEqual(changes, {"2026-12.md": None})
        self.assertNotIn("2026-12.md", saved)

    def test_moved_note_replaces_old_path(self):
        old = blob_id(b"old")
        remote = {"Health/A.md": ("100644", old), "Idea/B.md": ("100644", old)}
        baseline = {"Health/A.md": old, "Idea/B.md": old}
        for data in (b"old", b"moved and edited"):
            changes, saved = plan({"Idea/A.md": data}, remote, baseline, False, [])
            self.assertEqual(changes, {"Idea/A.md": data, "Health/A.md": None})
            self.assertEqual(saved, {"Idea/A.md": blob_id(data), "Idea/B.md": old})

    def test_move_keeps_git_edits_and_real_duplicates(self):
        old = blob_id(b"old")
        with self.assertRaisesRegex(ValueError, "Git.*Health/A.md"):
            plan({"Idea/A.md": b"old"}, {"Health/A.md": ("100644", "edited")}, {"Health/A.md": old}, False, [])
        remote = {"Health/A.md": ("100644", old)}
        with self.assertRaisesRegex(ValueError, "URL"):
            plan({"Idea/A.md": b"old", "Health/A.md": b"old"}, remote, {"Health/A.md": old}, False, [])
        with self.assertRaisesRegex(ValueError, "URL"):
            plan({"Idea/A.md": b"old"}, remote, {}, False, [])

    def test_move_back_after_interrupted_state_save(self):
        old = blob_id(b"old")
        stale = {"Health/A.md": old}
        moved = {"Idea/A.md": ("100644", old)}
        changes, saved = plan({"Idea/A.md": b"old"}, moved, stale, False, [])
        self.assertEqual((changes, saved), ({}, {"Idea/A.md": old}))
        changes, saved = plan({"Health/A.md": b"old"}, moved, saved, False, [])
        self.assertEqual(changes, {"Health/A.md": b"old", "Idea/A.md": None})

    def test_conflicting_slug_and_server_deletion(self):
        with self.assertRaisesRegex(ValueError, "URL"):
            plan({"Idea/ai.md": b"new"}, {"Human/AI.md": ("100644", "old")}, {}, True, [])
        with self.assertRaisesRegex(ValueError, "Git"):
            plan({"Idea/A.md": b"new"}, {}, {"Idea/A.md": blob_id(b"old")}, False, [])
