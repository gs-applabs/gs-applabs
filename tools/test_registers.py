import copy
import json
import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_release_history as history  # noqa: E402
import platform_matrix as matrix  # noqa: E402

DATA = json.loads(matrix.SOURCE.read_text(encoding="utf-8"))
INVENTORY = json.loads(matrix.INVENTORY.read_text(encoding="utf-8"))
SNAPSHOT = json.loads(history.SNAPSHOT.read_text(encoding="utf-8"))


def result(**changes):
    row = {"product": "crawler", "distro": "debian", "desktop": "GNOME", "session": "Wayland",
           "architecture": "x86_64", "state": "tested-pass", "sourceCommit": "a" * 40,
           "artifactSha256": "b" * 64, "evidence": "https://example.invalid/run", "date": "2026-12-24"}
    row.update(changes)
    return row


class PlatformMatrix(unittest.TestCase):
    def reject(self, change):
        data = copy.deepcopy(DATA)
        change(data)
        with self.assertRaises(ValueError):
            matrix.validate(data, INVENTORY)

    def test_committed_matrix_and_outputs_are_current(self):
        matrix.validate(DATA, INVENTORY)
        for tool in ("platform_matrix.py", "build_release_history.py"):
            subprocess.run([sys.executable, str(Path(__file__).with_name(tool)), "--check"], check=True,
                           capture_output=True)

    def test_complete_result_is_accepted(self):
        data = copy.deepcopy(DATA)
        data["results"] = [result()]
        matrix.validate(data, INVENTORY)

    def test_tested_result_needs_exact_evidence(self):
        for field in ("sourceCommit", "artifactSha256", "evidence"):
            with self.subTest(field):
                self.reject(lambda d: d.update(results=[result(**{field: None})]))

    def test_result_outside_matrix_is_rejected(self):
        self.reject(lambda d: d.update(results=[result(architecture="arm64")]))

    def test_package_needs_every_lifecycle_step(self):
        self.reject(lambda d: d.update(packages=[{"product": "crawler", "lifecycle": {"install": "tested-pass"}}]))

    def test_unknown_capability_class_is_rejected(self):
        self.reject(lambda d: d["products"][0]["capabilities"][0].update({"class": "supported"}))

    def test_no_product_is_reported_as_having_linux(self):
        for product in DATA["products"]:
            self.assertNotIn("Package listed", matrix.linux_state(DATA, product)[0])


class ReleaseHistory(unittest.TestCase):
    def test_snapshot_matches_catalogue(self):
        history.validate(SNAPSHOT, history.catalogue())

    def test_stale_or_tampered_snapshot_is_rejected(self):
        for change in ({"tag": "v0.0.1"}, {"sha256": "x"}, {"size": 1}):
            data = copy.deepcopy(SNAPSHOT)
            data["products"]["GearWin"].update(change)
            with self.subTest(change), self.assertRaises(ValueError):
                history.validate(data, history.catalogue())

    def test_nothing_newer_than_the_catalogue_is_listed(self):
        for repo, item in SNAPSHOT["products"].items():
            ceiling = history.version(item["tag"])
            self.assertTrue(all(history.version(v["tag"]) <= ceiling for v in item["versions"]), repo)


if __name__ == "__main__":
    unittest.main()
