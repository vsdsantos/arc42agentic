---
name: arc42-write-doc-layout
description: "Defines the directory structure, file naming conventions, and layout detection rules used when creating arc42 documentation."
---

# arc42 Writing Layout

This skill defines the default directory structure and file naming conventions for creating arc42 documentation.

## Default multi-folder layout

```text
<doc-root>/
├── 00-Ueberblick/00-00-Overview.md
├── 01-Einfuehrung-und-Ziele/
│   ├── 01-01-Aufgabenstellung.md
│   ├── 01-02-Qualitaetsziele.md
│   └── 01-03-Stakeholder.md
├── 02-Randbedingungen/
│   ├── 02-01-Technisch.md
│   ├── 02-02-Organisatorisch.md
│   └── 02-03-Konventionen.md
├── 03-Kontextabgrenzung/
│   ├── 03-01-Fachlicher-Kontext.md
│   └── 03-02-Technischer-Kontext.md
├── 04-Loesungsstrategie/04-01-Strategie.md
├── 05-Bausteinsicht/
│   ├── 05-01-Ebene-1.md
│   └── 05-02-Ebene-2-<name>.md
├── 06-Laufzeitsicht/06-01-<scenario>.md
├── 07-Verteilungssicht/07-01-Infrastruktur.md
├── 08-Konzepte/08-XX-<concept-name>.md
├── 09-Entscheidungen/09-XX-<decision>.md
├── 10-Qualitaetsanforderungen/
│   ├── 10-01-Qualitaetsbaum.md
│   └── 10-02-Qualitaetsszenarien.md
├── 11-Risiken/11-XX-<risk>.md
├── 12-Glossar/12-01-Begriffe.md
└── images/
```

## File naming conventions

- Format: `<SS>-<NN>-<Name>.md`
  - `SS` = two-digit section number (01–12)
  - `NN` = two-digit sequence within the section
  - `<Name>` = descriptive short name in kebab-case without diacritics
- Examples: `08-03-error-handling.md`, `09-01-integration.md`
- Replace accented characters with ASCII equivalents and avoid special characters.
- Write the **documentation content in English** unless the user requests another language. Existing folder names and file paths may remain unchanged for compatibility.

## Detect an existing structure

Before creating files:
1. List existing folders and files in the target directory.
2. If a structure exists, add missing sections; do not overwrite existing files without asking.
3. If the directory is empty, create the complete structure.

## Section folder mapping

| Section | Standard folder | Skill |
|---|---|---|
| S0 | `00-Ueberblick/` | — |
| S1 | `01-Einfuehrung-und-Ziele/` | `arc42-write-s01-introduction` |
| S2 | `02-Randbedingungen/` | `arc42-write-s02-constraints` |
| S3 | `03-Kontextabgrenzung/` | `arc42-write-s03-context` |
| S4 | `04-Loesungsstrategie/` | `arc42-write-s04-solution-strategy` |
| S5 | `05-Bausteinsicht/` | `arc42-write-s05-building-blocks` |
| S6 | `06-Laufzeitsicht/` | `arc42-write-s06-runtime` |
| S7 | `07-Verteilungssicht/` | `arc42-write-s07-deployment` |
| S8 | `08-Konzepte/` | `arc42-write-s08-concepts` |
| S9 | `09-Entscheidungen/` | `arc42-write-s09-decisions` |
| S10 | `10-Qualitaetsanforderungen/` | `arc42-write-s10-quality` |
| S11 | `11-Risiken/` | `arc42-write-s11-risks` |
| S12 | `12-Glossar/` | `arc42-write-s12-glossary` |

## Alternative layouts

If requested, use a different layout.

### Flat files

```text
<doc-root>/
├── 01-introduction-and-goals.md
├── 02-constraints.md
└── 12-glossary.md
```

### Single file

```text
<doc-root>/
└── architecture.md
```

Use `## 1. Introduction and Goals` as the heading level for sections.
