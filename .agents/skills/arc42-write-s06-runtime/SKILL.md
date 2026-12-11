---
name: arc42-write-s06-runtime
description: "Writes arc42 Section 6 (Runtime View): important scenarios, interactions between building blocks, and sequence diagrams."
---

# Write arc42 Section 6: Runtime View

## Purpose

Describe concrete behavior and interactions between system blocks through scenarios: key use cases, critical external interfaces, operations (start/stop/configuration), and error/exception scenarios. This is a core arc42 section.

## Files

Use one numbered file per scenario under `06-Laufzeitsicht/`, or consolidate scenarios in `06-01-Szenarien.md`.

## Questions for the user

Ask for the top 3–5 use cases, how blocks interact on the happy path, critical failure scenarios, startup/shutdown order, asynchronous processes, and behavior at critical external interfaces (timeouts, retries, fallbacks).

## Codebase analysis

Use controllers/use-case classes/command handlers for use cases; service calls and event pipelines for interactions; exception handlers and retry/circuit-breaker policies for errors; bootstrap/lifecycle hooks for startup/shutdown; and schedulers/queue listeners for asynchronous processes.

## Template

```markdown
# Runtime View

## Scenario: <Name>
### Description
<What happens, who is involved, and what is the result?>

### Flow
<!-- Sequence diagram or numbered steps showing blocks and interactions. -->

### Notable aspects
- <Important behavior, error handling, or performance aspect>
```

## Best practices

Use blocks from Section 5; choose 3–8 representative, architecture-relevant scenarios; prefer a schematic overview over exhaustive detail; include a mix of happy-path, failure, and operational scenarios; and use sequence diagrams or numbered steps.

## Cross-references

- **Section 5:** Runtime scenarios use the defined building blocks.
- **Section 3:** Describe interactions with external partners.
- **Section 8:** Reference cross-cutting behavior such as error handling and logging.
