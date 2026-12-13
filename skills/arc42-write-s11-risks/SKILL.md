---
name: arc42-write-s11-risks
description: "Writes arc42 Section 11 (Risks and Technical Debt): prioritized risks, technical debt, assessments, and mitigation."
---

# Write arc42 Section 11: Risks and Technical Debt

## Purpose

List identified technical risks and technical debt in priority order, with measures to avoid, minimize, or reduce them.

> “Risk management is project management for grown-ups.” — Tim Lister

## Files

Use one file per risk when there are many, or a consolidated register when there are few.

## Questions for the user

Ask about technical risks, known debt, risky external dependencies, team knowledge gaps, threatened quality goals, organizational risks, and planned or possible mitigations.

## Codebase analysis

Inspect outdated dependencies, missing tests/coverage, linter findings, security alerts, TODO/FIXME/HACK comments, and complexity/dependency-cycle reports. Treat these as leads to validate, not automatically established risks.

## Templates

```markdown
# Risks and Technical Debt

## Risks
| ID | Risk | Probability | Impact | Mitigation |
|---|---|---|---|---|
| R1 | <Description> | High/Medium/Low | High/Medium/Low | <Planned measure> |

## Technical Debt
| ID | Debt | Area | Remediation effort | Priority |
|---|---|---|---|---|
| TD1 | <Description> | <Affected block> | <Estimate> | <Priority> |
```

For an individual risk, describe the risk, probability and rationale, impact, affected quality goals, concrete measures and their status, and an owner if known.

## Typical risks and best practices

Consider vendor lock-in, single points of failure, performance bottlenecks, security gaps, missing tests, key-person dependency, end-of-life technology, and complexity. Search broadly with stakeholders; examine interfaces and processes as well as code; assess probability and impact; propose at least one actionable measure per risk; and prioritize.

## Cross-references

- **Section 1.2:** Quality goals threatened by risks.
- **Section 10:** Scenarios that cannot be met may imply risks.
- **Section 3:** External interfaces may be risk sources.
