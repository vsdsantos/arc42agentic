"""Regression tests for graph scripts and review validation. Run with: python3 -m unittest discover -s tests -v"""
import collections
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / ".agents" / "skills" / "arc42-knowledge-graph"
CHECK_REVIEW = ROOT / ".agents" / "skills" / "arc42-review-format" / "scripts" / "check_review.py"
sys.path.insert(0, str(SKILL / "scripts"))
import validate_graph as vg  # noqa: E402
sys.path.insert(0, str(CHECK_REVIEW.parent))
import check_review as review_checker  # noqa: E402

DOC = ROOT / "arc-doc"
RUNS = sorted((ROOT / ".arc42-graph_demo_results").glob("FullReviewRun*"))
SCHEMA = json.loads((SKILL / "schema.json").read_text(encoding="utf-8"))


def run(*args):
    return subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True, cwd=ROOT)


def build(extraction, out_dir, *extra, doc=DOC, name="t"):
    path_mapping = {
        "00-Ueberblick": "00-Overview",
        "01-Einfuehrung-und-Ziele": "01-Introduction-and-Goals",
        "02-Randbedingungen": "02-Constraints",
        "03-Kontextabgrenzung": "03-Context-and-Scope",
        "04-Loesungsstrategie": "04-Solution-Strategy",
        "05-Bausteinsicht": "05-Building-Block-View",
        "06-Laufzeitsicht": "06-Runtime-View",
        "07-Verteilungssicht": "07-Deployment-View",
        "08-Konzepte": "08-Cross-cutting-Concepts",
        "09-Entscheidungen": "09-Architecture-Decisions",
        "10-Qualitaetsanforderungen": "10-Quality-Requirements",
        "11-Risiken": "11-Risks-and-Technical-Debt",
        "12-Glossar": "12-Glossary",
        "01-01-Aufgabenstellung.md": "01-01-Requirements-Overview.md",
        "01-02-Qualitaetsziele.md": "01-02-Quality-Goals.md",
        "01-03-Stakeholder.md": "01-03-Stakeholders.md",
        "02-01-Technisch.md": "02-01-Technical-Constraints.md",
        "02-02-Organisatorisch.md": "02-02-Organizational-Constraints.md",
        "02-03-Konventionen.md": "02-03-Conventions.md",
        "03-01-Fachlicher-Kontext.md": "03-01-Business-Context.md",
        "03-02-Technischer-Kontext.md": "03-02-Technical-Context.md",
        "04-01-Einstieg.md": "04-01-Introduction.md",
        "04-02-Aufbau.md": "04-02-Top-Level-Decomposition.md",
        "04-03-Spielstrategie.md": "04-03-Game-Strategy.md",
        "04-04-Anbindung.md": "04-04-Integration.md",
        "05-01-Ebene-1.md": "05-01-Level-1.md",
        "05-02-XBoard-Protokoll.md": "05-02-XBoard-Protocol.md",
        "05-03-Spielregeln.md": "05-03-Game-Rules.md",
        "05-05-Eroeffnung.md": "05-05-Opening.md",
        "05-06-Ebene-2-Engine.md": "05-06-Level-2-Engine.md",
        "05-07-Zugsuche.md": "05-07-Move-Search.md",
        "05-08-Stellungsbewertung.md": "05-08-Position-Evaluation.md",
        "06-01-Zugermittlung.md": "06-01-Move-Calculation.md",
        "07-01-Infrastruktur-Windows.md": "07-01-Windows-Infrastructure.md",
        "08-01-Abhaengigkeiten.md": "08-01-Dependencies.md",
        "08-02-Domaenenmodell.md": "08-02-Domain-Model.md",
        "08-03-Benutzungsoberflaeche.md": "08-03-User-Interface.md",
        "08-04-Validierung.md": "08-04-Validation.md",
        "08-05-Fehlerbehandlung.md": "08-05-Error-Handling.md",
        "08-07-Testbarkeit.md": "08-07-Testability.md",
        "09-01-Anbindung.md": "09-01-Integration.md",
        "09-02-Stellungsobjekte.md": "09-02-Position-Objects.md",
        "10-01-Qualitaetsbaum.md": "10-01-Quality-Tree.md",
        "10-02-Qualitaetsszenarien.md": "10-02-Quality-Scenarios.md",
        "11-02-Aufwand.md": "11-02-Effort.md",
        "11-03-Spielstaerke.md": "11-03-Playing-Strength.md",
        "12-01-Einstieg.md": "12-01-Introduction.md",
        "12-02-Begriffe.md": "12-02-Terms.md",
    }

    with tempfile.TemporaryDirectory() as tmp:
        data = json.loads(pathlib.Path(extraction).read_text(encoding="utf-8"))
        for node in data.get("nodes", []):
            source_file = node.get("source_file")
            if source_file:
                for old, new in path_mapping.items():
                    source_file = source_file.replace(old, new)
                node["source_file"] = source_file
        normalized = pathlib.Path(tmp) / "extraction.json"
        normalized.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        normalized_extra = []
        for value in extra:
            text = str(value)
            for old, new in path_mapping.items():
                text = text.replace(old, new)
            normalized_extra.append(text)
        return run(
            SKILL / "scripts" / "build_graph.py",
            normalized,
            "--doc",
            doc,
            "--out-dir",
            out_dir,
            "--name",
            name,
            *normalized_extra,
        )


@unittest.skipUnless(RUNS and DOC.is_dir(), "Demo graphs or arc-doc are missing")
class DemoGraphs(unittest.TestCase):
    def test_committed_graphs_are_valid(self):
        for r in RUNS:
            with self.subTest(run=r.name):
                # Committed demo artifacts are historical; their source hashes predate the translated docs.
                rep, loaded = vg.run_checks(str(r / "arc-doc.graphml"), SCHEMA, None, str(r / "arc-doc.manifest.json"))
                self.assertIsNotNone(loaded)
                self.assertEqual(rep.count("error"), 0, rep.items)
                self.assertEqual(rep.count("warning"), 0, rep.items)

    def test_rebuild_reproduces_graph(self):
        for r in RUNS:
            with self.subTest(run=r.name), tempfile.TemporaryDirectory() as tmp:
                result = build(r / "arc-doc.extraction.json", tmp)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                old = vg.load_graph(str(r / "arc-doc.graphml"), SCHEMA, vg.Report())
                new = vg.load_graph(str(pathlib.Path(tmp) / "t.graphml"), SCHEMA, vg.Report())
                self.assertEqual((len(old[0]), len(old[1])), (len(new[0]), len(new[1])))

    def test_delta_marks_nodes_and_edges(self):
        r = RUNS[0]
        data = json.loads((r / "arc-doc.extraction.json").read_text(encoding="utf-8"))
        source = collections.Counter(n["source_file"] for n in data["nodes"]).most_common(1)[0][0]
        expected = sum(1 for n in data["nodes"] if n["source_file"] == source)
        with tempfile.TemporaryDirectory() as tmp:
            result = build(r / "arc-doc.extraction.json", tmp, "--changed", source + ":added")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            nodes, edges = vg.load_graph(str(pathlib.Path(tmp) / "t.graphml"), SCHEMA, vg.Report())
            changed = [d for d in nodes.values() if d.get("changed") == "true"]
            self.assertEqual(len(changed), expected)
            self.assertTrue(all(d.get("change_type") == "added" for d in changed))
            self.assertTrue(any(d.get("changed") == "true" for _, _, _, d in edges))

    def test_build_without_delta_has_no_delta_keys(self):
        with tempfile.TemporaryDirectory() as tmp:
            build(RUNS[0] / "arc-doc.extraction.json", tmp)
            self.assertNotIn('attr.name="changed"', (pathlib.Path(tmp) / "t.graphml").read_text(encoding="utf-8"))

    def test_invalid_change_type_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = build(RUNS[0] / "arc-doc.extraction.json", tmp, "--changed", "x.md:deleted")
            self.assertNotEqual(result.returncode, 0)

    def test_density_hint_for_sparse_graph(self):
        hints = {}
        for r in RUNS:
            rep, _ = vg.run_checks(str(r / "arc-doc.graphml"), SCHEMA)
            hints[r.name] = len(rep.items.get(("info", "graph-duenn"), []))
        sparse = [n for n in hints if "GPT" in n]
        dense = [n for n in hints if "GPT" not in n]
        self.assertTrue(all(hints[n] > 0 for n in sparse), hints)
        self.assertTrue(all(hints[n] == 0 for n in dense), hints)


class SingleFileDoc(unittest.TestCase):
    def test_single_file_documentation(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            (tmp / "doc.md").write_text("## 1 Introduction\n\nThe system is X.\n\n## 2 Constraints\n\nNo cloud.\n", encoding="utf-8")
            node = {"description": "d", "source_file": "doc.md"}
            extraction = {"nodes": [
                dict(node, id="s01-req-x", type="Requirement", label="X", section="1", source_anchor="## 1 Introduction"),
                dict(node, id="s02-con-cloud", type="Constraint", label="No cloud", section="2", source_anchor="## 2 Constraints", category="technisch"),
            ], "edges": []}
            (tmp / "ex.json").write_text(json.dumps(extraction), encoding="utf-8")
            result = build(tmp / "ex.json", tmp / "out", doc=tmp / "doc.md", name="doc")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            manifest = json.loads((tmp / "out" / "doc.manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(list(manifest["files"]), ["doc.md"])


class GraphValidation(unittest.TestCase):
    def test_explicit_evidence_accepts_capitalized_english_reference(self):
        nodes = {
            "s01-req-a": {"type": "Requirement"},
            "s01-req-b": {"type": "Requirement"},
        }
        edges = [(
            "s01-req-a--references--s01-req-b",
            "s01-req-a",
            "s01-req-b",
            {"label": "references", "evidence": "explicit", "description": "See Section 3."},
        )]
        report = vg.Report()

        vg.check_edges(nodes, edges, SCHEMA, report)

        self.assertEqual(report.count("warning"), 0, report.items)


class ReviewChecker(unittest.TestCase):
    def test_normalizes_legacy_paths_without_changing_english_paths(self):
        english_path = "arc-doc/12-Glossary/12-02-Terms.md"
        legacy_path = "arc-doc/12-Glossar/12-02-Begriffe.md"

        self.assertEqual(review_checker.normalize_legacy_path(english_path), english_path)
        self.assertEqual(
            review_checker.normalize_legacy_path(legacy_path),
            english_path,
        )

    def test_detects_unmatched_english_quotation(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            doc = tmp / "doc.md"
            doc.write_text("A source sentence appears here.\n", encoding="utf-8")
            report = tmp / "r.md"
            report.write_text(
                "# Review\n\nThis quote is unmatched: “This English-only wording is nowhere in the source.”\n",
                encoding="utf-8",
            )
            result = run(CHECK_REVIEW, report, "--doc", doc)
            self.assertIn("Quote has no literal match", result.stdout)

    def test_graph_reviews_pass(self):
        reports = sorted(ROOT.glob("FullReviewResultGraph*.md"))
        if not reports or not DOC.is_dir():
            self.skipTest("No review reports")
        result = run(CHECK_REVIEW, *reports, "--doc", DOC)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_detects_wrong_summary_and_duplicate_ids(self):
        report = (
            "# Review\n\n#### [S01-01] A\n\n**Severity:** 🔴 Critical\n\n**Proposed change:** x\n\n"
            "#### [S01-01] B\n\n**Severity:** 🟢 Note\n\n**Proposed change:** y\n\n"
            "## Summary\n\n| Category | Count |\n|---|---|\n| 🔴 Critical findings | 2 |\n| 🟡 Warnings | 0 |\n| 🟢 Notes | 1 |\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "r.md"
            path.write_text(report, encoding="utf-8")
            result = run(CHECK_REVIEW, path, "--doc", ROOT / "arc-doc")
            self.assertEqual(result.returncode, 1)
            self.assertIn("appears 2 times", result.stdout)
            self.assertIn("Summary lists Critical as 2", result.stdout)


if __name__ == "__main__":
    unittest.main()
