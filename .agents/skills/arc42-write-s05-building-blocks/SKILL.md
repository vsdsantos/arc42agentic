---
name: arc42-write-s05-building-blocks
description: "Writes arc42 Section 5 (Building Block View): static decomposition, black-box/white-box descriptions, interfaces, and hierarchy."
---

# Write arc42 Section 5: Building Block View

## Purpose

Show the static decomposition of the system into blocks (modules, components, subsystems, classes, packages, libraries, frameworks) and their dependencies. This is a mandatory core section.

Build the view hierarchically:
- **Level 1:** White box of the overall system, decomposed into black boxes.
- **Level 2:** White-box refinement of selected Level 1 blocks.
- **Level 3+:** Further refinement only when needed.

## Files

```text
05-Building-Block-View/
├── 05-01-Level-1.md
└── 05-02-Level-2-<block-name>.md (optional)
```

## Questions for the user

For Level 1, ask what the major blocks are, each block's responsibility, their dependencies and important interfaces, and why the system is decomposed this way. For Level 2, ask which blocks are sufficiently complex/risky to refine and how they are structured internally.

## Codebase analysis

Use top-level packages, build modules, monorepo packages, or service directories to identify blocks; package names and main classes to infer responsibilities; imports/module dependencies/API calls to map dependencies; and public interfaces/APIs/shared DTOs to find interfaces. Subpackages may suggest Level 2 blocks.

## Templates

```markdown
# Building Block View — Level 1

## System White Box
### Overview Diagram
<!-- Show the system's decomposition into major blocks. -->

### Rationale
<Why was the system decomposed this way?>

### Contained Building Blocks
| Block | Responsibility | Interfaces |
|---|---|---|
| <Block> | <What does it do?> | <Key interfaces> |

### <Block> (Black Box)
**Purpose/responsibility:** <Description>
**Interfaces:** <Important interfaces and descriptions>
**Code location:** `<repository path>`
```

For a Level 2 white box, show the selected block's internal diagram, rationale, and contained blocks with responsibilities.

## Best practices

Level 1 is mandatory. Refine blocks hierarchically and selectively. Keep external interfaces consistent with Section 3; give each important black box a clear responsibility; hide internals in black-box descriptions; justify each white-box decomposition; explain source-code locations; and favor cohesive block boundaries. Tables are usually more concise than prose.

## Cross-references

- **Section 3:** External interfaces must match Level 1.
- **Section 6:** Runtime scenarios use these blocks.
- **Section 7:** Map these blocks to infrastructure.
- **Section 8:** Explain shared block patterns.
