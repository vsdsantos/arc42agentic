---
name: arc42-write-s01-introduction
description: "Writes arc42 Section 1 (Introduction and Goals): requirements overview, quality goals, and stakeholders."
---

# Write arc42 Section 1: Introduction and Goals

## Purpose

Describe the key requirements and drivers for the architects and development team:
- Business goals, major features, and functional requirements
- Architectural quality goals
- Relevant stakeholders and their expectations

## Files

```text
01-Introduction-and-Goals/
├── 01-01-Requirements-Overview.md
├── 01-02-Quality-Goals.md
└── 01-03-Stakeholders.md
```

## Questions for the user

### 1.1 Requirements overview
1. What is the system for? What is being built, and why?
2. What business goals and processes does it support?
3. What are the 5–10 most important features/use cases?
4. Are there existing requirements documents to reference?
5. Who uses the system, and what roles do they have?

### 1.2 Quality goals
1. What are the top 3–5 architectural quality attributes (e.g. performance, security, scalability, maintainability, availability)?
2. How is success measured? What concrete scenarios or metrics apply?
3. Which attributes matter most to stakeholders?
4. Are there trade-offs (e.g. performance vs. security)?

### 1.3 Stakeholders
Ask who needs to understand, approve, use, develop, operate, or make decisions about the architecture, and who needs the documentation (e.g. developers, architects, product owners, management, customers, new team members, auditors).

## Codebase analysis

Requirements may be inferred from README files, package metadata, and API endpoints. Tests, security libraries, and monitoring may suggest quality goals. Stakeholders usually cannot be inferred from code and require user input.

## Templates

### Requirements overview

```markdown
# Requirements Overview

## Summary
<1–3 sentences describing the system and its purpose>

## Business Goals
- <Goal>

## Key Functional Requirements
| ID | Requirement | Description |
|---|---|---|
| F1 | <Name> | <Brief description> |

## References
- <Link to requirements, issue tracker, or other source>
```

### Quality goals

```markdown
# Quality Goals

| Priority | Quality goal | Scenario |
|---|---|---|
| 1 | <e.g. performance> | <Measurable scenario and acceptance criterion> |

See [Section 10](../10-Quality-Requirements/) for detailed requirements and scenarios.
```

### Stakeholders

```markdown
# Stakeholders

| Role | Description | Architectural expectations |
|---|---|---|
| <Role> | <Brief description> | <What does this role expect?> |
```

## Best practices

Keep the requirements overview concise; emphasize business value; make goals measurable rather than using buzzwords; limit the priority list to 3–5 goals; consider indirect stakeholders; document concrete expectations; and link quality goals to the strategy in Section 4.

## Cross-references

- **Section 4:** Strategic approaches should address the quality goals.
- **Section 10:** Detailed scenarios for the goals.
- **Section 12:** Define domain terms used in the requirements overview.
