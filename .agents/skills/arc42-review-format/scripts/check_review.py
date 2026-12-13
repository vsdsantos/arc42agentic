#!/usr/bin/env python3
"""Validate an arc42 review report against the documentation without an LLM.

Errors (exit code 1): duplicate finding IDs, severity totals differ from the summary,
or linked files are missing. Warnings: line anchors extend beyond the end of a file,
quotes have no literal match, or findings have no proposed change. With --gold dokchess,
the report is also checked for major contradictions in the DokChess sample documentation (A, B, C).
Standard library only.

Usage: python3 <skill-directory>/scripts/check_review.py <report.md> [...] [--doc arc-doc] [--gold dokchess]
"""
import argparse
import collections
import pathlib
import re
import sys

HEADING = re.compile(r"^#{3,5} \[?([A-Z]{1,3}\d{0,2}-\d{1,2})\]?\s*(.*)$")
SEVERITY = re.compile(r"(?:Severity|Schwere):?\*{0,2}:?\s*(🔴|🟡|🟢)", re.I)
SUMMARY_ROW = re.compile(r"^\|\s*(🔴|🟡|🟢)[^|]*\|(.*)\|\s*$")
LINK = re.compile(r"\]\(([^)\s]+)\)")
QUOTE = re.compile(r'(?:„([^“”]{12,300})[“”]|[“"]([^”"]{12,300})[”"])')
SUGGESTION = re.compile(r"(proposed change|recommendation|suggestion|Änderungsvorschlag|Lösungsvorschlag|Vorschlag)", re.I)
SEVERITY_ORDER = {"🔴": 0, "🟡": 1, "🟢": 2}
SEVERITY_NAME = {"🔴": "Critical", "🟡": "Warning", "🟢": "Note"}
DOC_SUFFIXES = {".md", ".markdown", ".adoc", ".asciidoc", ".rst"}

# Major contradictions in the DokChess sample documentation; not applicable to other documentation.
GOLD_DOKCHESS = {
    "A FIDE scope versus missing draw rules": [r"FIDE", r"50[- ]move|50-Z(ü|ue)ge|draw|Remis"],
    "B Z02 versus 8.4 (position validity)": [r"Z02", r"valid|zul(ä|ae)ssig"],
    "C F01 versus invalid book moves": [r"F01", r"book move|Buchz(ü|ue)g|library|Bibliothek|edge case|Extremfall"],
}


def norm(text):
    text = text.replace("“", '"').replace("”", '"').replace("„", '"').replace("‚", "'").replace("‘", "'").replace("’", "'")
    text = re.sub(r"[*_`]", "", text)
    return re.sub(r"\s+", " ", text).strip().lower()


def split_findings(lines):
    """Return [(id, title, [lines])]; a finding ends at the next heading."""
    findings, current = [], None
    for line in lines:
        m = HEADING.match(line)
        if m:
            current = (m.group(1), m.group(2).strip(), [])
            findings.append(current)
        elif line.startswith("#"):
            current = None
        elif current is not None:
            current[2].append(line)
    return findings


def summary_counts(text):
    heading = re.search(r"^## (?:Summary|Zusammenfassung)\s*$", text, re.M | re.I)
    if not heading:
        return None
    part = text[heading.end():].split("\n## ", 1)[0]
    counts = {}
    for line in part.split("\n"):
        m = SUMMARY_ROW.match(line)
        if m:
            numbers = re.findall(r"\d+", m.group(2).split("|")[-1])
            if numbers:
                counts[m.group(1)] = int(numbers[0])
    return counts or None


def doc_corpus(doc):
    files = [doc] if doc.is_file() else [p for p in doc.rglob("*") if p.is_file() and p.suffix.lower() in DOC_SUFFIXES]
    return files, norm(" ".join(p.read_text(encoding="utf-8", errors="ignore") for p in files))


LEGACY_PATHS = {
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


def normalize_legacy_path(path):
    return "/".join(LEGACY_PATHS.get(part, part) for part in path.split("/"))


def check(report_path, doc, gold, out):
    root = report_path.parent
    text = report_path.read_text(encoding="utf-8")
    lines = text.split("\n")
    errors, warnings = [], []
    findings = split_findings(lines)

    ids = [f[0] for f in findings]
    for fid, n in collections.Counter(ids).items():
        if n > 1:
            errors.append("Finding ID %s appears %d times" % (fid, n))

    sev_of = {}
    for fid, _, body in findings:
        found = SEVERITY.findall("\n".join(body))
        if not found:
            errors.append("%s: no severity specified" % fid)
        else:
            sev_of[fid] = found[0]
        if not SUGGESTION.search("\n".join(body)):
            warnings.append("%s: no proposed change or recommendation" % fid)
    counted = collections.Counter(sev_of.values())
    summary = summary_counts(text)
    if summary is None:
        warnings.append("Summary table with severity levels not found")
    else:
        for sym in SEVERITY_ORDER:
            if summary.get(sym) != counted.get(sym, 0):
                errors.append("Summary lists %s as %s, but counted %d" % (SEVERITY_NAME[sym], summary.get(sym), counted.get(sym, 0)))

    docs, corpus = doc_corpus(doc)
    line_counts = {}
    link_total = anchor_total = 0
    prose = "\n".join(l for l in lines if not l.startswith(">"))
    for target in LINK.findall(prose):
        if re.match(r"^(https?:|mailto:|#)", target):
            continue
        path, _, anchor = target.partition("#")
        link_total += 1
        normalized_path = normalize_legacy_path(path)
        file = (root / normalized_path.replace("%20", " ")).resolve()
        if not file.exists():
            if path.startswith(".arc42-graph"):
                warnings.append("Graph artifact not found: %s" % path)
            else:
                errors.append("Link to missing file: %s" % path)
            continue
        m = re.fullmatch(r"L(\d+)", anchor)
        if m and file.is_file():
            anchor_total += 1
            if file not in line_counts:
                line_counts[file] = len(file.read_text(encoding="utf-8", errors="ignore").split("\n"))
            if int(m.group(1)) > line_counts[file]:
                warnings.append("Line anchor is beyond end of file: %s#%s (file has %d lines)" % (path, anchor, line_counts[file]))

    quote_total, quote_bad = 0, []
    for line in lines:
        if line.startswith(">"):
            continue
        for match in QUOTE.finditer(line):
            q = match.group(1) or match.group(2)
            for part in re.split(r"\[…\]|\.\.\.|…", q):
                if len(part.strip()) < 10:
                    continue
                quote_total += 1
                if norm(part).strip(" .,;:") not in corpus:
                    quote_bad.append(part.strip())
    for q in quote_bad:
        warnings.append("Quote has no literal match: “%s”" % q[:90])

    out.append("== %s" % report_path.name)
    out.append("Findings: %d (%s), links: %d, line anchors: %d, quotes: %d" % (
        len(ids), ", ".join("%s %d" % (SEVERITY_NAME[s], counted.get(s, 0)) for s in SEVERITY_ORDER), link_total, anchor_total, quote_total))
    for e in errors:
        out.append("  [ERROR] " + e)
    for w in warnings:
        out.append("  [WARNING] " + w)
    if gold:
        for name, patterns in gold.items():
            hits = [(fid, sev_of.get(fid)) for fid, title, body in findings
                    if all(re.search(p, title + "\n" + "\n".join(body), re.I) for p in patterns)]
            hits = [h for h in hits if h[1]]
            if hits:
                best = min(hits, key=lambda h: SEVERITY_ORDER[h[1]])
                out.append("  [GOLD] %s: %s (%s)" % (name, SEVERITY_NAME[best[1]], ", ".join(h[0] for h in hits[:4])))
            else:
                out.append("  [GOLD] %s: not found" % name)
    return len(errors)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("reports", nargs="+", help="Review reports (.md)")
    ap.add_argument("--doc", default="arc-doc", help="Documentation path (default: arc-doc)")
    ap.add_argument("--gold", choices=["dokchess"], help="Search for major contradictions in the sample documentation")
    args = ap.parse_args()
    doc = pathlib.Path(args.doc)
    if not doc.exists():
        sys.exit("Documentation path not found: %s" % args.doc)
    out, failed = [], 0
    for r in args.reports:
        failed += check(pathlib.Path(r), doc, GOLD_DOKCHESS if args.gold else None, out)
    print("\n".join(out))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
