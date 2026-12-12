---
name: arc42-doc-layout
description: "Detects arc42 documentation layouts and defines the protocol for resolving documentation paths, mapping section files, and delegating content. Use for multi-folder, flat-file, or single-file documentation."
---

# arc42 Documentation Layout

This skill defines a shared protocol for **orchestrators** (detecting structure and delegating correctly) and **section/conflict agents** (receiving the supplied content).

## Part A — Orchestrators: detect structure and delegate

### Step 1: Resolve the documentation path

Use the documentation root from:
1. The user prompt (highest priority)
2. The repository-root `AGENTS.md`
3. If neither provides a path, ask the user

### Step 2: Detect the layout

Inspect the documentation directory and one level below it.

#### Multi-folder (Type A)

**Detection:** The directory contains section subfolders whose names begin with a two-digit number or contain arc42 section names.

Examples: `01-Introduction-and-Goals/`, `02-Constraints/`, `05-Building-Block-View/`.

This is the most common layout in arc42 repositories.

#### Flat files (Type B)

**Detection:** The directory contains only `.md` files, with no section subfolders. File names include a number or an arc42 section keyword.

Keywords may be in English or German, for example: `requirements`, `introduction`, `goals`, `constraints`, `context`, `strategy`, `solution`, `building-blocks`, `runtime`, `deployment`, `concepts`, `decisions`, `quality`, `risks`, `glossary`, `anforderungen`, `einfuehrung`, `ziele`, `randbedingungen`, `kontext`, `strategie`, `baustein`, `laufzeit`, `verteilung`, `qualitaet`, `risiken`.

Examples: `chap-01-requirements.md`, `chap-02-constraints.md`, `01-introduction.md`.

This layout is common for converted HTML or externally downloaded documentation.

#### Single file (Type C)

**Detection:** The directory (or an explicitly supplied path) contains one or a few `.md` files holding all arc42 chapters as `##` headings. Look for headings such as `## 1.`, `## Introduction`, or `## 2. Constraints`.

Examples: `biking2-architecture.md`, `architecture.md`.

This layout is common for AsciiDoc/Confluence exports or compact architecture documents.

### Step 3: Map sections to files

**Type A (multi-folder):** Use the actual section subfolders as paths. The following is a default mapping; adapt it to the structure found:

| Section | Standard folder |
|---|---|
| S1 | `01-Introduction-and-Goals/` |
| S2 | `02-Constraints/` |
| S3 | `03-Context-and-Scope/` |
| S4 | `04-Solution-Strategy/` |
| S5 | `05-Building-Block-View/` |
| S6 | `06-Runtime-View/` |
| S7 | `07-Deployment-View/` |
| S8 | `08-Cross-cutting-Concepts/` |
| S9 | `09-Architecture-Decisions/` |
| S10 | `10-Quality-Requirements/` |
| S11 | `11-Risks-and-Technical-Debt/` |
| S12 | `12-Glossary/` |

**Type B (flat files):** List all `.md` files and map them to sections using filename keywords:

| Filename keywords | Section |
|---|---|
| `requirement`, `introduction`, `goal`, `01`, `anforderung`, `einfuehrung`, `ziel` | S1 |
| `constraint`, `02`, `randbedingung` | S2 |
| `context`, `scope`, `03`, `kontext`, `abgrenzung` | S3 |
| `strategy`, `solution`, `04`, `strategie`, `loesung` | S4 |
| `building-block`, `component`, `05`, `baustein`, `komponente` | S5 |
| `runtime`, `06`, `laufzeit` | S6 |
| `deployment`, `infrastructure`, `07`, `verteilung`, `infrastruktur` | S7 |
| `concept`, `cross-cutting`, `08`, `konzept`, `querschnitt` | S8 |
| `decision`, `09`, `entscheidung` | S9 |
| `quality`, `10`, `qualitaet` | S10 |
| `risk`, `debt`, `11`, `risiko`, `schulden` | S11 |
| `glossary`, `12`, `glossar` | S12 |

**Type C (single file):** Read the file completely. Extract each section's text from its heading to the next heading at the same or higher level (`##` or `#`). Map headings to sections using the keyword table above.

### Step 4: Delegate

Explicitly give each section/conflict agent the file or content it needs.

For Types A and B, include:

```text
Files to review for your section:
- `<absolute-or-relative-path>/file.md`
- `<absolute-or-relative-path>/file2.md` (if applicable)

Read these files and perform your review.
```

For Type C, extract the relevant section and include it inline:

```text
Content to review for your section (from <filename>, section "<heading>"):

---
<extracted section content>
---

Review this content. The source is a single-file document, so references to other
sections may refer to other headings in the same file.
```

## Part B — Section and conflict agents: receive content

At the start of the task, determine what the caller supplied:

**Case 1: Explicit file paths**<br>
Read those files directly. Ignore any hard-coded default folders.

**Case 2: Inline content** (between `---` delimiters)<br>
Analyze the supplied content without reading files. Cross-references to other sections may point to content elsewhere in the same source document.

**Case 3: Neither paths nor content supplied (standalone call)**<br>
Read the repository-root `AGENTS.md` to determine the documentation root. Then apply the detection procedure in Part A. If no path can be determined, ask the user.

### Notes for single-file analysis

When given inline content from a single-file document:
- References such as “see Section 4” point to other sections in the same source document.
- Before reporting a missing subsection, check whether its content appears under a higher-level heading.
- A single-file document may have less granular headings; this is a property of the format, not a finding.
