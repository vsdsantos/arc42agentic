---
name: arc42-write-s04-solution-strategy
description: "Writes arc42 Section 4 (Solution Strategy): fundamental design and technology decisions, top-level decomposition, and approaches to quality goals."
---

# Write arc42 Section 4: Solution Strategy

## Purpose

Briefly summarize the fundamental design decisions and approaches shaping the system: technology choices, top-level decomposition/architecture pattern, approaches to key quality goals, and relevant organizational decisions.

## Files

Default: `04-Solution-Strategy/04-01-Introduction.md`. For extensive strategies, split into focused files such as technology decisions, architecture approach, quality-goal approaches, and organizational approaches.

## Questions for the user

Ask which architecture pattern was chosen and why; which technologies form the foundation; how each Section 1.2 quality goal is addressed; how the system is decomposed (by domain, layer, or feature); and which organizational decisions influence the architecture (e.g. team topology).

## Codebase analysis

Use package/module structure to infer architectural patterns and decomposition; build files to identify technologies; and libraries (e.g. caching, circuit breakers, testing frameworks) as possible evidence of quality approaches. Verify assumptions with the user.

## Template

```markdown
# Solution Strategy

## Technology Decisions
| Technology | Choice | Rationale |
|---|---|---|
| Language | <e.g. Kotlin> | <Why?> |

## Top-level Decomposition
<Architecture pattern, decomposition strategy, rationale, and alternatives considered>

## Approaches to Quality Goals
| Quality goal | Approach | Details/reference |
|---|---|---|
| <Goal from S1.2> | <Strategic approach> | <Concept or decision> |

## Organizational Decisions
- <Relevant process or team decision>
```

## Best practices

Keep the strategy concise (keywords or tables), link each approach to a Section 1.2 goal, refer to detailed explanations in Sections 5/8/9, provide rationale and briefly mention alternatives, and let the section evolve iteratively.

## Cross-references

- **Section 1.2:** Goals that the strategy must address.
- **Section 5:** Structural details.
- **Section 8:** Detailed solution concepts.
- **Section 9:** ADRs for fundamental decisions.
- **Section 2:** Constraints the strategy must respect.
