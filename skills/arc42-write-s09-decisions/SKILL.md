---
name: arc42-write-s09-decisions
description: "Writes arc42 Section 9 (Architecture Decisions): significant ADRs in the Nygard format, including context, rationale, alternatives, and consequences."
---

# Write arc42 Section 9: Architecture Decisions

## Purpose

Document important, costly, critical, or risky architecture decisions with system-wide impact and their rationale. The recommended format is the Nygard Architecture Decision Record (ADR).

## Files

Use one numbered ADR per file under `09-Architecture-Decisions/`.

## Questions for the user

Ask what fundamental decisions were made (technology, architecture pattern, build vs. buy), the context, alternatives, selection criteria, positive and negative consequences, who decided and when, and which Section 4 decisions need an ADR.

## Codebase analysis

Build files and dependencies may reveal technology choices; package structure may suggest patterns; search for existing ADR directories/files; and use Git history to identify major changes. The rationale is rarely inferable from code and must be confirmed with the user.

## Nygard ADR template

```markdown
# ADR-<number>: <Decision title>

**Status:** proposed | accepted | deprecated | superseded
**Date:** <YYYY-MM-DD>

## Context
<Situation and relevant technical, political, social, and project forces>

## Decision
<What was decided, and how does it respond to those forces?>

## Consequences
### Positive
- <Consequence>
### Negative
- <Consequence>
### Neutral
- <Trade-off or neutral consequence>
```

## Typical topics and best practices

Technology/framework, architecture style, database, communication pattern, build-vs-buy, cloud provider, security strategy, testing, and deployment. Document only architecture-relevant decisions; explain criteria and rationale; record rejected alternatives and date; keep status current; number ADRs sequentially without reuse; and reference rather than duplicate Section 4.

## Cross-references

- **Section 4:** Strategy is the summary; ADRs provide details.
- **Section 2:** Decisions must respect constraints.
- **Section 8:** Distinguish ADRs (**what/why**) from concepts (**how**).
- **Section 5:** Decisions may shape system structure.
