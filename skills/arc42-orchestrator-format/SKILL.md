---
name: arc42-orchestrator-format
description: "Defines the shared output formats for arc42 orchestrators: full review, branch review, and conflict analysis, including status logic, summary tables, conflict maps, and report templates."
---

# arc42 Orchestrator Output Format

This skill defines shared output formats for the three arc42 orchestrators: full review, branch review, and conflict analysis.

## Traffic-light status

Determine status consistently from the findings produced by specialist agents:

| Status | Condition |
|---|---|
| 🔴 | At least one critical finding |
| 🟡 | No critical findings, but at least one warning/recommendation |
| 🟢 | Notes only, or no findings |

Apply this logic to section summaries, conflict dimensions, and the overall status.

## Shared report components

### Section summary table

Used by full and branch reviews:

```markdown
| Section | Status | Findings |
|---|---|---|
| 1. Introduction and Goals | 🟢/🟡/🔴 | Brief summary |
| 2. Constraints | 🟢/🟡/🔴 | Brief summary |
```

List only sections actually reviewed. Summarize the main findings in one sentence and derive status from the specialist's findings.

### Conflict summary table

Used by any orchestrator that runs conflict analysis:

```markdown
| Conflict dimension | Status | Findings |
|---|---|---|
| Quality thread (S1 ↔ S4 ↔ S10) | 🟢/🟡/🔴 | Brief summary |
| Strategy ↔ decisions (S4 ↔ S9) | 🟢/🟡/🔴 | Brief summary |
| Constraint compliance (S2 ↔ S4/S8/S9) | 🟢/🟡/🔴 | Brief summary |
| Context ↔ building blocks (S3 ↔ S5) | 🟢/🟡/🔴 | Brief summary |
| View consistency (S5 ↔ S6 ↔ S7) | 🟢/🟡/🔴 | Brief summary |
| Concepts ↔ decisions (S8 ↔ S9) | 🟢/🟡/🔴 | Brief summary |
| Risks ↔ quality (S11 ↔ S1/S10) | 🟢/🟡/🔴 | Brief summary |
```

List only dimensions actually reviewed. Omit skipped dimensions (e.g. when a required section is absent).

### Summary block

Count all finding IDs across agents:

```markdown
| Category | Count |
|---|---:|
| 🔴 Critical findings | n |
| 🟡 Warnings / recommendations | n |
| 🟢 Notes | n |
```

Counts must match the report exactly. If multiple findings have the same root cause, list them in a note below (e.g. “FIDE scope: S01-01, S05-02, S11-02”) so the count is not mistaken for independent problems.

### Conflict map

Used in full reviews and conflict analyses; list only sections involved in at least one conflict, sorted by descending count:

```markdown
## Conflict Map

| Section | Number of conflicts |
|---|---:|
| S1 — Introduction and Goals | n |
| S2 — Constraints | n |
```

### Recommended actions

Provide a prioritized list of measures based on critical findings:

```markdown
### Recommended Actions
1. [Highest priority — based on critical findings]
2. ...
```

## Orchestrator templates

### Full review (`arc42-review`)

```markdown
# arc42 Documentation Review

## Overview
<Section summary table>

## Section Reviews
### Section 1: Introduction and Goals
<Section agent results>
...

## Cross-section Conflicts
<Conflict summary table>
### 1. Quality Thread (S1 ↔ S4 ↔ S10)
<Conflict agent result>
...

## Conflict Map
<Conflict map>

## Summary
<Summary block>

### Recommended Actions
1. ...
```

### Branch review (`arc42-review-branch`)

```markdown
# arc42 Branch Review

## Overview
**Branch:** `<branch-name>`
**Base:** `<base-branch>`
**Changed files:** <count>
**Affected sections:** <list>

## Changed Files
| File | Change type | Section |
|---|---|---|
| `path/to/file.md` | Added/Modified/Deleted | Section X |

## Section Reviews
### Section X: <name>
<Agent results focused on changes>
...

## Conflict Analysis
<Conflict summary table — triggered dimensions only>
### <Conflict dimension>
<Conflict agent result>
...

## Summary
<Summary block>

### Recommended Actions
1. ...
```

### Conflict analysis (`arc42-review-conflict`)

```markdown
# arc42 Cross-section Conflict Analysis

## Overview
<Conflict summary table with a conflict-count column>

**Total:** n conflicts (n critical, n warnings, n notes)

## Detailed Results
### 1. Quality Thread (S1 ↔ S4 ↔ S10)
<Conflict agent result>
...

## Critical Conflicts (Immediate Action Required)
<All critical findings from all agents>
<Conflict map>

### Recommended Resolution Order
1. ...
```
