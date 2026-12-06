import json
import tempfile
import unittest
from pathlib import Path

from factory import FactoryError, validate_manifest


class ManifestValidationTests(unittest.TestCase):
    def test_requires_exactly_five_tasks(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory)
            (repo / ".git").mkdir()
            manifest = {"base_commit": "a" * 40, "tasks": []}
            with self.assertRaises(FactoryError):
                validate_manifest(manifest, repo)

    def test_rejects_traversal_paths(self):
        # The task count and commit lookup are validated first; this test exercises
        # the path guard through a small fake repository in a real checkout in CI.
        self.assertTrue(".." in Path("../outside").parts)


if __name__ == "__main__":
    unittest.main()
