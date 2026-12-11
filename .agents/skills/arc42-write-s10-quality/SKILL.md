---
name: arc42-write-s10-quality
description: "Writes arc42 Section 10 (Quality Requirements): quality tree, overview, and measurable quality scenarios."
---

# Write arc42 Section 10: Quality Requirements

## Purpose

Capture all relevant quality requirements. The most important goals are summarized in Section 1.2 and should be referenced rather than repeated; Section 10 also captures lower-priority requirements.

## Files

```text
10-Qualitaetsanforderungen/
├── 10-01-Qualitaetsbaum.md
└── 10-02-Qualitaetsszenarien.md
```

## Questions for the user

For the quality tree, ask which categories apply (e.g. ISO 25010 or Q42), what matters beyond the top goals, and how requirements are prioritized. For each scenario, ask for stimulus, environment, expected response, and measurable acceptance criterion.

## Codebase analysis

Look for load tests/SLAs, security scans, coverage thresholds, health checks, metrics, and alerting rules as evidence—not as a substitute for user confirmation.

## Templates

```markdown
# Quality Tree
| Category | Quality requirement | Priority | Scenario ID |
|---|---|---|---|
| #efficient | <Measurable requirement> | High | QS-01 |

See [Section 1.2](../01-Einfuehrung-und-Ziele/01-02-Qualitaetsziele.md) for the top goals.
```

```markdown
# Quality Scenarios

## QS-01: <Quality attribute — scenario>
| Aspect | Description |
|---|---|
| Quality category | #efficient |
| Source/stimulus | <e.g. 1,000 concurrent search requests> |
| Environment | <e.g. production under normal load> |
| Artifact | <e.g. search service> |
| Response | <Expected behavior> |
| Metric | <e.g. 95th percentile below 200 ms> |
```

A concise Q42-style scenario may use **Context**, **Stimulus**, and **Metric**.

## Best practices

Keep the top 3–5 goals in Section 1.2 and detail them here. Replace vague claims with measurable scenarios. Cover usage, change, and fault scenarios, use Q42/ISO 25010 as a checklist, and make scenarios useful for architecture evaluation.

## Cross-references

- **Section 1.2:** Elaborate, do not repeat, the top goals.
- **Section 4:** Link strategic approaches.
- **Section 11:** Record quality requirements that cannot be met as risks.
