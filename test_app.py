from pathlib import Path
import tempfile
import unittest
import app


class Tests(unittest.TestCase):
    def test_journey_and_recovery(self):
        with tempfile.TemporaryDirectory() as root:
            folder = Path(root)
            self.assertTrue(app.run(folder, "book a chair 540 600")["start"] == 540)
            self.assertTrue(app.run(folder, "book b chair 600 630")["start"] == 600)
            self.assertTrue(app.run(folder, "list chair") == [["a",540,600],["b",600,630]])
            self.assertTrue(app.run(folder, "cancel a") == "cancelled")
            original = app.run(folder, "show")
            app.run(folder, "backup")
            (folder / app.STATE).write_text("{")
            with self.assertRaises(ValueError):
                app.run(folder, "show")
            self.assertEqual(app.run(folder, "restore"), original)
            with self.assertRaises((ValueError, KeyError, TypeError, IndexError)):
                app.run(folder, "unknown-command")
            self.assertEqual(app.run(folder, "show"), original)


if __name__ == "__main__":
    unittest.main()
