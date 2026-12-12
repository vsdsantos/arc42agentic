---
name: arc42-write-s02-constraints
description: "Writes arc42 Section 2 (Constraints): technical, organizational, and political constraints and conventions."
---

# Write arc42 Section 2: Constraints

## Purpose

Document all conditions that limit architecture and implementation decisions. Constraints may apply beyond a single system and affect an entire organization.

## Files

```text
02-Constraints/
├── 02-01-Technical-Constraints.md
├── 02-02-Organizational-Constraints.md
└── 02-03-Conventions.md
```

## Questions for the user

### 2.1 Technical constraints

Ask about required languages/frameworks, operating systems/platforms, databases/middleware, runtime versions, hardware/infrastructure limits, mandated external systems/interfaces, and library or license requirements.

### 2.2 Organizational constraints

Ask about team size/distribution/experience, development processes, schedule/budget, regulatory requirements (e.g. GDPR, ISO 27001, PCI-DSS), and organization-wide architecture standards.

### 2.3 Conventions

Ask about coding standards/linting, documentation language/format, versioning/branching, naming, and testing requirements/coverage.

## Codebase analysis

Infer technical constraints from build files, compiler settings, and container images; conventions from editor/linter configuration and repository templates; licenses from `LICENSE` and dependency files; and CI/CD from workflow files. Organizational constraints usually require user input.

## Templates

Use tables that explain each constraint and its rationale:

```markdown
# Technical Constraints
| Constraint | Description | Rationale |
|---|---|---|
| Language: <name> | <Version/details> | <Why is it required?> |
```

```markdown
# Organizational Constraints
| Constraint | Description | Rationale |
|---|---|---|
| Team structure | <Description> | <Architectural impact> |
```

```markdown
# Conventions
| Convention | Description | Binding status |
|---|---|---|
| Coding standard | <Standard> | Required / Recommended |
```

## Best practices

Explain the architectural impact of each constraint, separate technical/organizational/political categories, include organization-wide constraints, state whether constraints are fixed or negotiable, and prefer simple tables.

## Cross-references

- **Section 4:** The strategy must stay within the constraints.
- **Section 8:** Concepts must respect constraints.
- **Section 9:** Decisions must not violate constraints.
