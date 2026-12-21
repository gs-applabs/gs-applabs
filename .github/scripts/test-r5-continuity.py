"""Exercise the actual reusable continuity workflow, not a copied implementation."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import textwrap
import unittest

PIN = "HEAD"  # Exercise the actual candidate workflow, not an earlier version.
WORKFLOW = ".github/workflows/r5-continuity-reusable.yml"
ROOT = Path(__file__).resolve().parents[2]

def git_at(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()

def gate_from_workflow(ref):
    data = git_at(ROOT, "show", f"{ref}:{WORKFLOW}")
    prefix = "          python3 - <<'PY'\n"
    end = "\n          PY"
    if data.count(prefix) != 1 or end not in data:
        raise ValueError("Reusable workflow extraction contract changed")
    return textwrap.dedent(data.split(prefix, 1)[1].split(end, 1)[0]) + "\n"

GATE = gate_from_workflow(PIN)

class ContinuityGateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        git_at(self.root, "init", "-q", "--initial-branch=main")
        git_at(self.root, "config", "user.name", "Continuity fixture")
        git_at(self.root, "config", "user.email", "fixture@example.invalid")
        git_at(self.root, "config", "commit.gpgsign", "false")
        self.put("AGENTS.md", "R5-CONTINUITY docs/roadmap/R5.0/MASTER-ROADMAP.md docs/roadmap/R5.0/TASKS.json ROADMAP.md\n")
        self.put("ROADMAP.md", "# Existing evidence journal\n")
        self.put("src/Example.cs", "class Example {}\n")
        self.base = self.commit("baseline")

    def put(self, path, text):
        p = self.root / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def commit(self, message):
        git_at(self.root, "add", "-A")
        git_at(self.root, "commit", "-qm", message)
        return git_at(self.root, "rev-parse", "HEAD")

    def record(self, **overrides):
        record = dict(id="fixture-01", baseline=self.base,
                      requirements=["TEST-ONLY"], existing="fixture baseline",
                      delta="fixture source change", paths=["src/Example.cs"],
                      preserve=["fixture compatibility"], design="nonvisual fixture",
                      tests="fixture; actual app checks not applicable",
                      limitations="synthetic test; no app acceptance")
        record.update(overrides)
        return record

    def append(self, record):
        with (self.root / "ROADMAP.md").open("a", encoding="utf-8") as f:
            f.write("<!-- R5-CONTINUITY " + json.dumps(record) + " -->\n")

    def change_source(self):
        self.put("src/Example.cs", "class Example { int Value; }\n")

    def check(self, after, *, before=None, event="push", expected_error=None):
        env = dict(os.environ, R5_BEFORE=before or self.base,
                   R5_AFTER=after, R5_EVENT=event, R5_JOURNAL="ROADMAP.md")
        result = subprocess.run([sys.executable, "-c", GATE], cwd=self.root,
                                env=env, capture_output=True, text=True, timeout=15)
        log = result.stdout + result.stderr
        if expected_error is None:
            self.assertEqual(result.returncode, 0, log)
            self.assertIn("structure PASS", log)
        else:
            self.assertNotEqual(result.returncode, 0, log)
            self.assertIn(expected_error, log)

    def test_documentation_only_allowed(self):
        self.put("README.md", "Documentation only\n")
        self.check(self.commit("docs"))

    def test_unrecorded_source_rejected(self):
        self.change_source()
        self.check(self.commit("source without evidence"),
                   expected_error="New R5-CONTINUITY record required for: src/Example.cs")

    def test_recorded_source_allowed(self):
        self.change_source()
        self.append(self.record())
        self.check(self.commit("recorded change"))

    def test_wrong_path_rejected(self):
        self.change_source()
        self.append(self.record(paths=["src/Other.cs"]))
        self.check(self.commit("wrong path"), expected_error="src/Example.cs")

    def test_second_changed_file_not_covered(self):
        self.change_source()
        self.put("src/Other.cs", "class Other {}\n")
        self.append(self.record())
        self.check(self.commit("partial coverage"), expected_error="src/Other.cs")

    def test_visual_asset_requires_evidence(self):
        self.put("assets/new.svg", "<svg xmlns='http://www.w3.org/2000/svg'/>")
        self.check(self.commit("visual change"), expected_error="assets/new.svg")

    def test_package_configuration_requires_evidence(self):
        self.put("package.json", '{"name":"fixture"}\n')
        self.check(self.commit("dependency change"), expected_error="package.json")

    def test_source_deletion_requires_evidence(self):
        (self.root / "src/Example.cs").unlink()
        self.check(self.commit("source deletion"), expected_error="src/Example.cs")

    def test_source_rename_requires_both_paths(self):
        (self.root / "src/Example.cs").rename(self.root / "src/Renamed.cs")
        self.append(self.record(paths=["src/Renamed.cs"]))
        self.check(self.commit("partial rename"), expected_error="src/Example.cs")

    def test_missing_preservation_field_rejected(self):
        self.change_source()
        self.append(self.record(preserve=[]))
        self.check(self.commit("omitted decisions"), expected_error="invalid preserve")

    def test_missing_design_rationale_rejected(self):
        self.change_source()
        self.append(self.record(design=""))
        self.check(self.commit("omitted design"), expected_error="missing design")

    def test_invalid_baseline_rejected(self):
        self.change_source()
        self.append(self.record(baseline="a" * 40))
        self.check(self.commit("unknown SHA"), expected_error="baseline is not an exact prior ancestor")

    def test_duplicate_record_rejected(self):
        self.change_source()
        self.append(self.record())
        self.append(self.record())
        self.check(self.commit("duplicate ID"), expected_error="Invalid/duplicate continuity ID")

    def test_prior_record_removal_rejected(self):
        self.change_source()
        self.append(self.record())
        first = self.commit("recorded baseline")
        self.put("ROADMAP.md", "# Deleted old evidence\n")
        self.check(self.commit("delete evidence"), before=first,
                   expected_error="Prior continuity evidence is append-only")

    def test_prior_record_rewrite_rejected(self):
        self.change_source()
        self.append(self.record())
        first = self.commit("recorded baseline")
        self.put("ROADMAP.md", "# Existing evidence journal\n")
        self.append(self.record(tests="fictional rewritten result"))
        self.check(self.commit("rewrite evidence"), before=first,
                   expected_error="Prior continuity evidence is append-only")

    def test_missing_instruction_reference_rejected(self):
        self.put("AGENTS.md", "Instructions removed\n")
        self.check(self.commit("instruction loss"), expected_error="Missing AGENTS.md continuity reference")

    def test_pull_request_uses_merge_base(self):
        git_at(self.root, "checkout", "-qb", "candidate")
        self.change_source()
        self.append(self.record())
        candidate = self.commit("candidate change")
        git_at(self.root, "checkout", "-q", "main")
        self.put("src/BaseOnly.cs", "class BaseOnly {}\n")
        target = self.commit("parallel base change")
        self.check(candidate, before=target, event="pull_request")

    def test_two_commits_can_use_existing_ancestor(self):
        self.put("README.md", "Intermediate documentation\n")
        mid = self.commit("intermediate")
        self.change_source()
        self.append(self.record(baseline=mid))
        self.check(self.commit("scoped change"))


    def test_nested_runtime_json_requires_evidence(self):
        self.put("wpf/App/Locales/el.json", '{"text":"fixture"}')
        self.check(self.commit("locale change"), expected_error="wpf/App/Locales/el.json")

    def test_nested_config_requires_evidence(self):
        self.put("src/App/settings.config", "<configuration/>")
        self.check(self.commit("runtime config"), expected_error="src/App/settings.config")

    def test_nested_package_manifest_requires_evidence(self):
        self.put("frontend/package.json", '{"name":"fixture"}')
        self.check(self.commit("nested dependency change"), expected_error="frontend/package.json")

    def test_instruction_edit_with_tokens_requires_evidence(self):
        self.put("AGENTS.md", "R5-CONTINUITY docs/roadmap/R5.0/MASTER-ROADMAP.md docs/roadmap/R5.0/TASKS.json ROADMAP.md\nchanged decision\n")
        self.check(self.commit("instruction edit"), expected_error="AGENTS.md")

    def test_claude_instruction_requires_evidence(self):
        self.put("CLAUDE.md", "new instruction\n")
        self.check(self.commit("Claude instructions"), expected_error="CLAUDE.md")

    def test_gate_caller_change_requires_evidence(self):
        self.put(".github/workflows/r5-continuity.yml", "name: altered\n")
        self.check(self.commit("gate caller change"), expected_error=".github/workflows/r5-continuity.yml")

    def test_gate_implementation_change_requires_evidence(self):
        self.put(".github/workflows/r5-continuity-reusable.yml", "name: altered\n")
        self.check(self.commit("gate change"), expected_error=".github/workflows/r5-continuity-reusable.yml")

    def test_malformed_marker_rejected_even_without_source_changes(self):
        self.put("ROADMAP.md", "# Journal\n<!-- R5-CONTINUITY {broken\n")
        self.check(self.commit("broken marker"), expected_error="Malformed R5-CONTINUITY record")

    def test_non_string_id_rejected(self):
        self.append(self.record(id=17))
        self.check(self.commit("invalid record id"), expected_error="Invalid/duplicate continuity ID")

    def test_non_string_baseline_rejected(self):
        self.change_source()
        self.append(self.record(baseline=17))
        self.check(self.commit("invalid baseline type"), expected_error="baseline is not an exact prior ancestor")

    def test_editorial_fixture_outside_runtime_roots_not_globally_blocked(self):
        self.put("corpus/example.json", '{"id":"fixture"}')
        self.check(self.commit("editorial fixture"))

    def test_instruction_and_config_change_with_record_allowed(self):
        self.put("CLAUDE.md", "read AGENTS.md\n")
        self.put("src/App/settings.json", '{"fixture":true}')
        self.append(self.record(paths=["CLAUDE.md","src/App/settings.json"]))
        self.check(self.commit("recorded instructions and config"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
