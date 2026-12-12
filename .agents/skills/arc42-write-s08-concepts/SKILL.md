---
name: arc42-write-s08-concepts
description: "Writes arc42 Section 8 (Cross-cutting Concepts): shared solution approaches, patterns, rules, domain models, and technical concepts."
---

# Write arc42 Section 8: Cross-cutting Concepts

## Purpose

Describe general principles and approaches used consistently across multiple architectural parts. These concepts support conceptual integrity (consistency and homogeneity). This is a core section; document only concepts relevant to the system.

Common topics include domain model, persistence/data access, UI/UX, business rules/validation, error handling, logging/monitoring, security/authorization, integration, testability, build/deployment, and configuration.

## Files

Create one file per relevant concept under `08-Cross-cutting-Concepts/`, e.g. `08-01-domain-model.md`.

## Questions for the user

Ask about the domain model, persistence, error handling, logging/monitoring, security, testing, shared UI/UX, and cross-cutting architecture patterns (e.g. CQRS, event sourcing, Saga).

## Codebase analysis

Inspect entities/domain packages, repositories/ORM/migrations, global exception handlers, logging configuration, security policies, test structure, and recurring code patterns.

## Templates

```markdown
# <Concept>

## Problem
<What cross-cutting problem does this concept address?>

## Solution
<How is it addressed? What approach or pattern is used?>

## Implementation and scope
<Key implementation details and which blocks are affected>

## Alternatives
<Alternatives considered and rationale, if relevant>
```

For a domain model, add a diagram, core entities, relationships, and invariants/business rules.

## Best practices

Explain **how** a concept works, not just what it is. Use examples where helpful; document a domain/data model when relevant; link concepts to affected blocks; and distinguish concepts (**how**) from decisions (**what/why**).

## Cross-references

- **Section 5:** Concepts explain shared patterns used by blocks.
- **Section 4:** Concepts elaborate strategy approaches.
- **Section 9:** Keep concepts distinct from ADRs.
- **Section 12:** Add domain terms to the glossary.
