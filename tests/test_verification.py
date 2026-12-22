"""Offline synthetic fixtures for engineering release checks."""
import importlib.util
import json
import hashlib
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
RESULT = ROOT / "skills/research-result-verification"


def load(path):
    spec = importlib.util.spec_from_file_location("helper", ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


verify = load(RESULT / "scripts/verify_results.py")
reader = load("skills/mechanical-engineering-research/scripts/read_companion.py")
handoff = load("scripts/check_writing_handoff.py")
render = load("skills/research-data-analysis/scripts/check_export.py")


class VerificationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.source = RESULT / "assets/results.csv"
        self.binding = RESULT / "assets/result-bindings-v1.csv"
        self.text = self.binding.read_text(encoding="utf-8")
        self.new = self.folder / "new.csv"

    def test_rounding_and_context(self):
        self.assertEqual(verify.compare(self.source, self.binding), [])
        for old, new, flag in [
            ("12.35", "12.34", "value or precision"), ("run A", "run B", "population"),
            ("heated area", "full area", "denominator"), ("cal-A", "cal-B", "calibration"),
            ("standard uncertainty", "standard deviation", "uncertainty"),
            ("W/m2", "W/cm2", "unit"), ("time mean", "peak", "aggregation"),
        ]:
            with self.subTest(flag=flag):
                self.new.write_text(self.text.replace(old, new), encoding="utf-8")
                issue = verify.compare(self.source, self.new, self.binding)[0]
                self.assertIn(flag, issue["flags"])
                self.assertIn("changed", issue["flags"])
                self.assertIn("source", issue["expected"])

    def test_percentage_points(self):
        source = self.folder / "rates.csv"
        header, row = self.source.read_text(encoding="utf-8").splitlines()
        row = row.replace("12.346", "5.00").replace("W/m2", "percentage points")
        rates = header + ",from_percent,to_percent\n" + row + ",80,85"
        source.write_text(rates, encoding="utf-8")
        self.new.write_text(self.text.replace("12.35", "5.00").replace("W/m2", "percentage points"),
                            encoding="utf-8")
        self.assertEqual(verify.compare(source, self.new), [])
        source.write_text(rates.replace("percentage points", "%"), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "percentage calculation"):
            verify.compare(source, self.new)

    def test_duplicate_and_missing(self):
        self.new.write_text(self.text + self.text.splitlines()[1], encoding="utf-8")
        with self.assertRaises(ValueError):
            verify.compare(self.source, self.new)
        self.new.write_text(self.text.replace("c1,r1", "c2,r2"), encoding="utf-8")
        result = verify.compare(self.source, self.new, self.binding)
        self.assertEqual(result[0]["flags"], ["removed"])
        self.assertIn("missing result", result[1]["flags"])
        self.assertEqual(result[-1]["missing_binding"], "r1")

    def test_local_reader(self):
        pin = dict(task="screen-records", host="codex", provider="example/screen",
                   revision="abc", entry="SKILL.md", sha256=hashlib.sha256(b"ok").hexdigest())
        entry = self.folder / "SKILL.md"
        entry.write_bytes(b"ok")
        valid = dict(pin, root=str(self.folder), enabled=True)

        def read(allowed):
            return reader.select("screen-records", "codex", allowed, [pin])

        self.assertEqual(read([valid])["guidance"], "ok")
        for approvals in [[], [valid, valid], [dict(valid, enabled=False)],
                          [dict(valid, provider="other")], [dict(valid, revision="def")],
                          [dict(valid, host="claude")]]:
            with self.assertRaises(ValueError):
                read(approvals)
        entry.write_bytes(b"modified")
        with self.assertRaises(ValueError):
            read([valid])

    def test_registry(self):
        entries = json.loads(reader.REGISTRY.read_text(encoding="utf-8"))
        self.assertEqual(len(entries), len({(e["host"], e["task"]) for e in entries}))
        for pin in entries:
            self.assertRegex(pin["revision"], r"^[a-f0-9]{40}$")
            self.assertRegex(pin["sha256"], r"^[a-f0-9]{64}$")
            self.assertNotIn("enabled", pin)

    def test_handoff_missing_command(self):
        with self.assertRaisesRegex(ValueError, "commands/han-hu-draft"):
            handoff.check(self.folder)

    @unittest.skipUnless(importlib.util.find_spec("fitz"), "optional PyMuPDF")
    def test_render(self):
        import fitz
        doc = fitz.open()
        doc.new_page().insert_text((40, 40), "Flow", fontsize=10)
        path = self.folder / "sample.pdf"
        doc.save(path)
        doc.close()
        self.assertEqual(render.inspect(path, labels=["Flow"])["review"], [])
        issues = render.inspect(path, width_mm=40, labels=["Absent"])["review"]
        self.assertEqual({issue[1] for issue in issues}, {"missing label", "small text"})
        path.write_bytes(b"x" * 2048)
        with self.assertRaises((ValueError, RuntimeError, OSError)):
            render.inspect(path)
        svg = self.folder / "a.svg"
        svg.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="50" height="50">'
                       '<circle cx="25" cy="25" r="10"/></svg>', encoding="utf-8")
        self.assertTrue(render.inspect(svg)["review"])
