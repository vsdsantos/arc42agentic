# Evaluation of the arc42 Knowledge Graphs

This evaluation covers the three graphs in `.arc42-graph_demo_results/` (`FullReviewRunGPT61Sol`, `FullReviewRunOpus55`, and `FullReviewRunSonnet55`). They were generated for the full Graph Mode reviews using the revised skill [.agents/skills/arc42-knowledge-graph/SKILL.md](.agents/skills/arc42-knowledge-graph/SKILL.md) and its scripts. The criteria are compliance with the specification, correctness, and completeness relative to `arc-doc/`. Folder names are not part of the evaluation.

This is the second generation. A condensed account of the first generation, created before `schema.json`, `build_graph.py`, and `validate_graph.py` were introduced, appears at the end (section 6).

Method:
- All three graphs and manifests were checked against `schema.json` and `arc-doc/` using `validate_graph.py`.
- A scorecard compared coverage and fidelity using target counts per entity and relation type from `arc-doc/`, plus nine contradiction facts.
- Areas of concern were checked against the sources: building-block hierarchy, evidence assignment, manifest, `contains`, and `deployed_on`.

Limitations: Target counts and contradiction facts are specific to DokChess and do not generalize to other documentation. There is only one run per model.

## 1. Shared baseline

| Check | GPT61Sol | Opus55 | Sonnet55 |
|---|---|---|---|
| Schema errors / warnings | 0 / 0 | 0 / 0 | 0 / 0 |
| Notes (nodes without a semantic edge) | 55 | 12 | 13 |
| Manifest: source files / graph edges listed | 40 / 458 of 458 | 40 / 614 of 614 | 40 / 557 of 557 |
| `explicit` edges with reference text | 100% | 100% | 100% |
| ID convention followed | yes | yes | yes |
| Goal “Attractive playing strength” normalized as a quality goal | yes | yes | yes |
| `defines_term_for` uses only `inferred` | yes | yes | yes |
| Risk priority “not specified” (documentation gives no rating) | yes | yes | yes |
| ADR status uses the `accepted` enum value | yes | yes | yes |

All three graphs conform to the schema and are fully represented in their manifests. Frequent first-generation issues—glossary edges incorrectly marked `explicit`, statuses containing dates, incomplete manifests, and signature violations—are absent from all three. This is largely due to `schema.json` and validation by `build_graph.py`.

## 2. Coverage

| Kennzahl | GPT61Sol | Opus55 | Sonnet55 |
|---|---:|---:|---:|
| Nodes / edges | 159 / 458 | 164 / 614 | 158 / 557 |
| Semantic edges (excluding `member_of`) | 95 | 232 | 200 |
| Of which `explicit` / `inferred` / `structural` | 81 / 11 / 3 | 125 / 97 / 10 | 115 / 74 / 11 |
| Relation types used (of 22) | 17 | 19 | 19 |
| Entity types used (of 19) | 17 | 17 | 18 |
| `StrategyApproach` | 24 | 28 | 23 |
| `Requirement` | 8 | 8 | 6 |
| `InternalInterface` | 6 | 6 | 5 |
| `BuildingBlock` | 7 | 8 | 8 |
| `Mitigation` | 0 | 0 | 2 |
| `addresses` (section 4.1 table lists 18) | 18 | 25 | 27 |
| `contains` (target 7) | 3 | 7 | 7 |
| `constrains` | 4 | 21 | 16 |
| `affects` | 5 | 18 | 17 |
| `mitigates` | 0 | 7 | 3 |
| `defines_term_for` (24 terms) | 8 | 28 | 24 |
| Average `description` length | 229 | 224 | 228 |

## 3. Scorecard against `arc-doc/`

| | GPT61Sol | Opus55 | Sonnet55 |
|---|---:|---:|---:|
| Targets met (nodes and edges, 25 points) | 21 | 24 | 24 |
| Contradiction facts | 9 of 9 | 9 of 9 | 9 of 9 |
| Deviations | `BuildingBlock` 7 instead of 8, `concretizes` 12 instead of 13, `contains` 3 instead of 7, `based_on` 1 instead of 2 | `based_on` 4 instead of 2 | `InternalInterface` 5 instead of at least 6 |

All three graphs contain the contradiction facts: FIDE scope, the 50-move rule, “no consequences” in 11.2, Z02, section 8.4 on position validity and book moves, F01, efficiency/readability approaches, and the ADR “as of 2011” statement. GPT61Sol groups some facts in a single node, for example validation in `s08-concept-validation`.

## 4. Evaluation by graph

### Opus55: broadest coverage

**Specification compliance: high.**
- All required attributes are present and evidence is assigned appropriately: glossary edges are `inferred`, and most `constrains` edges are also marked `inferred`.
- Both white-box levels are represented as `BuildingBlock` nodes, and `contains` captures the full hierarchy (7 of 7).
- The manifest contains all 614 edges.

**Correctness: high.** Of the `addresses` edges, 18 are explicit and correspond to the section 4.1 table; seven more are marked `inferred`. `concretizes` (13) and `deployed_on` (4) match the quality tree and deployment diagram.

**Completeness: highest of the three.** It contains eight requirements per feature, six internal interfaces, 28 strategy approaches, and all contradiction facts. It has no `Mitigation` nodes; mitigations are represented through `mitigates` edges. Weaknesses: the speculative share is highest, with 97 `inferred` edges (42%). This includes 16 `inferred` `constrains` edges, which are investigation leads for conflict agents, not evidence. There are four `based_on` edges instead of two.

### Sonnet55: cleanest evidence, smaller gaps

**Specification compliance: high.**
- Uses 18 of 19 entity types and 19 of 22 relation types. It is the only graph with `Mitigation` nodes (2).
- Both white-box levels are present and `contains` is complete (7 of 7).
- The manifest is complete; its `inferred` evidence share, 37%, is lower than Opus55's.

**Correctness: high.** There are seven `deployed_on` edges because all building blocks point to the JAR. Five are `explicit`, and two are `inferred` (move search and position evaluation as parts of the engine). This is plausible and honestly labeled.

**Completeness: high, but less granular.** It has only six requirements (features are grouped), five internal interfaces instead of six (XBoard and Main are missing), and only three `realizes` edges.

### GPT61Sol: highly conservative, precise, and sparse

**Specification compliance: medium to high.** The graph now conforms to the schema and is no longer a full-text archive, but the extraction is very conservative.
- Only 95 semantic edges, almost all `explicit` (81). There are no speculative links and only 11 `inferred` edges (12%).
- No `mitigates` edges or `Mitigation` nodes; mitigations appear only as text in the risks.
- The “DokChess Level 1” white-box element is missing. As a result, there are only three `contains` edges (for the engine level), and the system-to-building-block hierarchy is not represented structurally.
- Only one `based_on` edge instead of two (the link from 8.3 to ADR 9.1 is missing); `concretizes` has 12 instead of 13.
- Only 8 of 24 glossary terms are linked using `defines_term_for`.

**Correctness: high.** All existing edges agree with the sources. `addresses` exactly matches the 18 mappings in the section 4.1 table.

**Completeness: medium.** Entities are largely complete (all target types are reached except one building block), but cross-cutting relations are sparse. Conflict agents must consult the source text more often. The review report acknowledges this and does not treat missing edges as evidence of missing documentation.

## 5. Ranking

| Rank | Graph | Compliance | Correctness | Completeness | Summary |
|---|---|---|---|---|---|
| 1 | **Opus55** | High | High | High | Broadest coverage, complete hierarchy, 24 of 25 targets, and all contradiction facts. Deduction: high `inferred` share (42%). |
| 2 | **Sonnet55** | High | High | Medium to high | Also 24 of 25, cleanest evidence, and the only graph with `Mitigation` nodes. Deduction: coarser requirements, one interface missing, and fewer `realizes` edges. |
| 3 | **GPT61Sol** | Medium to high | High | Medium | Precise and exclusively explicit, but sparse: Level 1 white box missing; few `contains`, `mitigates`, and `constrains` relations; 21 of 25 targets. |

The gap between first and second place is small. Opus55's broader coverage comes at the cost of a higher speculative share. Those who prefer strictly source-supported edges may favor Sonnet55 or GPT61Sol. For review agents, graph density matters, provided `inferred` edges remain clearly qualified.

Notably, GPT61Sol has the sparsest graph but its review findings are the best calibrated (see [Review Results Evaluation](Review-Results-Evaluation.md)). Graph quality alone does not determine review outcomes.

## 6. Comparison with the first generation

| | First generation | Second generation |
|---|---|---|
| Opus | 646 edges, 38 `defines_term_for` incorrectly marked `explicit`, 3 signature violations, manifest missing `member_of`, level `0` | 614 edges, all violations fixed, complete manifest and hierarchy |
| Sonnet | 570 edges, white-box nodes missing, status includes a date, no delta keys | 557 edges, white-box nodes present, status `accepted`, 24 of 25 targets |
| GPT | Full-text archive: only `references` and `member_of`, 40 `Document` nodes outside the vocabulary, 4 strategy approaches | Typed edges (17 relation types), no `Document` nodes, 24 strategy approaches; cross-cutting relations remain sparse |

First-generation ranking: Opus, Sonnet, GPT. The second-generation ranking is unchanged, but the gaps have shifted: GPT has improved the most, while Opus and Sonnet are now at a similar level.

## 7. Recommended improvements

- **Opus55:** Review speculative `constrains` and `affects` edges and remove weakly supported ones. Reduce `based_on` to the two supported edges. Add `Mitigation` nodes.
- **Sonnet55:** Split requirements by feature, add the “XBoard and Main” interface, and add the missing `realizes` edge for ADR 9.1 to standard input/output.
- **GPT61Sol:** Add the “DokChess Level 1” white-box node and `contains` edges to the black boxes; derive `mitigates` relations and `Mitigation` nodes from the risk text; add `based_on` from 8.3 to ADR 9.1 and the missing `concretizes` edge.
- **Skill and validator:** An informational note for unusually sparse graphs (few `contains`, few `inferred`, or no `mitigates` despite existing risks) would expose GPT61Sol-like gaps earlier.
