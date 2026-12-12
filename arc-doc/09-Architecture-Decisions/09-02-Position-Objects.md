# 09-02 Mutable or Immutable Position Objects

## Status

Accepted (2026-03-10)

## Context

Chess positions must be exchanged between multiple DokChess modules. The central question is whether the `Stellung` data structure should be mutable or immutable.

This decision has broad impact because all modules depend on the position interface. Changing it later would affect the entire system.

Relevant factors:

- Constraints ([→ 2.1 Technical Constraints](../02-Constraints/02-01-Technical-Constraints.md))
- Java as the implementation language
- Moderate hardware requirements
- Relevant quality attributes ([→ 1.2 Quality Goals](../01-Introduction-and-Goals/01-02-Quality-Goals.md))
- Quality goal: inviting experimentation platform (modifiability)
- Quality goal: acceptable playing strength (functional suitability)
- Quality goal: respond quickly to moves (efficiency)
- Risks: excessive implementation effort ([→ 11.2](../11-Risks-and-Technical-Debt/11-02-Effort.md)), insufficient playing strength ([→ 11.3](../11-Risks-and-Technical-Debt/11-03-Playing-Strength.md))

Assumptions:

- A domain object model (square, piece, move, position) can be implemented with acceptable performance.
- Concurrent algorithms should be possible in the future.

Alternatives considered:

- **Option 1 (mutable):** Methods modify the state, allowing operations such as `fuehreZugAus(...)` and `nimmLetztenZugZurueck()`.
- **Option 2 (immutable):** `fuehreZugAus(...)` returns a new `Stellung` object, leaving the original unchanged.

| | (1) Mutable | (2) Immutable |
| --- | --- | --- |
| Implementation effort | (−) Higher | (+) Lower |
| Efficiency (memory usage) | (+) More efficient | (−) Higher usage |
| Efficiency (execution time) | (o) Neutral | (−) Slower |
| Suitability for concurrent algorithms | (−) Poor | (+) Good |
| *Table: Comparison of the options* | | |

## Decision

DokChess uses **immutable position objects (Option 2)** for `Stellung`.

Rationale:

- Simpler implementation without undo logic for the search tree
- Better suitability for concurrent execution
- The efficiency impact was tested in advance: in a prototype comparison (checkmate search, Minimax, mate in 3), the immutable option took about 30% longer but still met the required limits

## Consequences

Positive:

- Less implementation effort in the search logic because moves do not need to be explicitly undone
- A more robust foundation for future concurrency
- Clearer usage semantics: previous positions remain available as values

Negative:

- Higher memory use from frequently creating new positions
- More garbage-collector activity and potentially slower execution
- Measured efficiency loss compared with Option 1 (about 30% slower in the prototype)

Implications for further development:

- Performance optimizations remain relevant (efficient copying, and later parallelization).
- DokChess 2.0 has already partly addressed the chosen approach through a parallel Minimax.
