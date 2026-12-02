import importlib
import io
import unittest
from contextlib import redirect_stderr, redirect_stdout

from kitchen_batch import __version__, cli

MODULES = ["quantities", "catalog", "batches", "stock", "revisions", "server", "cli"]


class Smoke(unittest.TestCase):
    def test_modules_import(self):
        for name in MODULES:
            with self.subTest(module=name):
                importlib.import_module(f"kitchen_batch.{name}")

    def test_help_and_version(self):
        out = io.StringIO()
        with redirect_stdout(out), self.assertRaises(SystemExit) as c:
            cli.main(["--version"])
        self.assertEqual(c.exception.code, 0)
        self.assertIn(__version__, out.getvalue())
        out = io.StringIO()
        with redirect_stdout(out), self.assertRaises(SystemExit) as c:
            cli.main(["--help"])
        self.assertEqual(c.exception.code, 0)
        self.assertIn("serve", out.getvalue())

    def test_serve_is_a_stub(self):
        err = io.StringIO()
        with redirect_stderr(err):
            self.assertEqual(cli.main(["serve"]), 1)
        self.assertIn("not implemented yet: see #2", err.getvalue())


if __name__ == "__main__":
    unittest.main()
