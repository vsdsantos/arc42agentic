---
name: arc42-write-doc-layout
description: "Defines the directory structure, file naming conventions, and layout detection rules used when creating arc42 documentation."
---

# arc42 Writing Layout

This skill defines the default directory structure and file naming conventions for creating arc42 documentation.

## Default multi-folder layout

```text
<doc-root>/
├── 00-Overview/00-00-Overview.md
├── 01-Introduction-and-Goals/
│   ├── 01-01-Requirements-Overview.md
│   ├── 01-02-Quality-Goals.md
│   └── 01-03-Stakeholders.md
├── 02-Constraints/
│   ├── 02-01-Technical-Constraints.md
│   ├── 02-02-Organizational-Constraints.md
│   └── 02-03-Conventions.md
├── 03-Context-and-Scope/
│   ├── 03-01-Business-Context.md
│   └── 03-02-Technical-Context.md
├── 04-Solution-Strategy/04-01-Introduction.md
├── 05-Building-Block-View/
│   ├── 05-01-Level-1.md
│   └── 05-02-Level-2-<name>.md
├── 06-Runtime-View/06-01-<scenario>.md
├── 07-Deployment-View/07-01-Infrastructure.md
├── 08-Cross-cutting-Concepts/08-XX-<concept-name>.md
├── 09-Architecture-Decisions/09-XX-<decision>.md
├── 10-Quality-Requirements/
│   ├── 10-01-Quality-Tree.md
│   └── 10-02-Quality-Scenarios.md
├── 11-Risks-and-Technical-Debt/11-XX-<risk>.md
├── 12-Glossary/12-02-Terms.md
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
| S0 | `00-Overview/` | — |
| S1 | `01-Introduction-and-Goals/` | `arc42-write-s01-introduction` |
| S2 | `02-Constraints/` | `arc42-write-s02-constraints` |
| S3 | `03-Context-and-Scope/` | `arc42-write-s03-context` |
| S4 | `04-Solution-Strategy/` | `arc42-write-s04-solution-strategy` |
| S5 | `05-Building-Block-View/` | `arc42-write-s05-building-blocks` |
| S6 | `06-Runtime-View/` | `arc42-write-s06-runtime` |
| S7 | `07-Deployment-View/` | `arc42-write-s07-deployment` |
| S8 | `08-Cross-cutting-Concepts/` | `arc42-write-s08-concepts` |
| S9 | `09-Architecture-Decisions/` | `arc42-write-s09-decisions` |
| S10 | `10-Quality-Requirements/` | `arc42-write-s10-quality` |
| S11 | `11-Risks-and-Technical-Debt/` | `arc42-write-s11-risks` |
| S12 | `12-Glossary/` | `arc42-write-s12-glossary` |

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
