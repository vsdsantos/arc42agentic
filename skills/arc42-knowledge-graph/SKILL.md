---
name: arc42-knowledge-graph
description: "Converts arc42 architecture documentation in any layout into a GraphML knowledge graph for section and conflict reviews. Defines entity types, relations, provenance, communities, validation, and incremental updates."
---

# arc42 Knowledge Graph

This skill describes how to convert arc42 documentation (in any layout supported by `arc42-doc-layout`) into a **GraphML knowledge graph**. The graph captures information that arc42 review agents would otherwise have to reconstruct by reading multiple Markdown files, especially cross-section traceability.

## Purpose

The graph makes mapping matrices and cross-reference tables structural queries over nodes and edges instead of manual text analysis. Section agents also benefit from metadata such as ADR status, priority, category, and measurability being available as node attributes.

The graph does **not** make review judgments (contradiction, gap, redundancy). Agents remain responsible for evaluating the content and must still cite concrete source files and text.

## Related skills

- **`arc42-doc-layout`** locates section files regardless of layout.
- **`arc42-review-format`** defines findings that use graph provenance.
- **`arc42-orchestrator-format`** defines summaries that can use graph communities/edges.

## Schema and tooling

The authoritative machine-readable contract for entity and relation types, required attributes, enumerations, edge signatures, evidence rules, communities, and manifest structure is [`schema.json`](schema.json). If this document and the schema disagree, the schema takes precedence.

Validate a graph using the standard-library-only script:

```bash
python3 <skill-directory>/scripts/validate_graph.py <repo>/.arc42-graph/<name>.graphml --doc <documentation-path> --manifest <repo>/.arc42-graph/<name>.manifest.json
```

Exit code `1` means at least one error (e.g. invalid type, edge signature, enum value, missing required attribute, dangling edge, stale hash). Warnings and informational messages do not fail validation, but should be reviewed. `graph-duenn` flags suspiciously sparse graphs (e.g. few `contains` edges, risks without `mitigates`, or unlinked glossary terms); check whether the extraction omitted source relationships.

If Python or terminal execution is unavailable, create the GraphML and manifest according to `schema.json`, including communities, `member_of` edges, edge IDs, and hashes. State clearly that automated validation was not run.

### Build script and extraction format

Do **not** write GraphML directly. Extract nodes and semantic edges into JSON using the `extraction` format in `schema.json`, then run:

```bash
python3 <skill-directory>/scripts/build_graph.py <extraction>.json --doc <documentation-path> --out-dir <repo>/.arc42-graph
```

The script adds section/conflict communities, `member_of` edges, edge IDs, SHA-256 hashes, and the manifest; validates the result; and replaces existing output only on successful validation. Fix extraction errors and run it again.

`label`, `description`, and `source_anchor` follow the source documentation's language. Machine identifiers, relation labels, enum values (including existing values such as `hoch`/`mittel`/`niedrig`), and evidence values are defined by `schema.json` and remain stable. `--doc` accepts a directory (multi-folder or flat files) or a single file. Supported extensions are defined by `doc_extensions` in the schema.

Example extraction:

```json
{
  "nodes": [
    {
      "id": "s01-qg-efficiency",
      "type": "QualityGoal",
      "label": "Fast move responses (efficiency)",
      "section": "1.2",
      "priority": "5",
      "description": "Move calculation is fast because the engine is demonstrated live.",
      "source_file": "01-Introduction-and-Goals/01-02-Quality-Goals.md",
      "source_anchor": "## 1.2 Quality Goals"
    }
  ],
  "edges": [
    {
      "source": "s04-sa-reactive",
      "target": "s01-qg-efficiency",
      "label": "addresses",
      "evidence": "explicit",
      "description": "The strategy table explicitly associates reactive move calculation with efficiency."
    }
  ]
}
```

Do not include `Community` nodes or `member_of` edges in the extraction; the build script generates them.

## Storage and naming

Resolve the documentation path from the user prompt, then `AGENTS.md`, then ask if needed. Store generated graph artifacts outside the documentation directory:

```text
<repository-root>/.arc42-graph/<documentation-folder>.graphml
<repository-root>/.arc42-graph/<documentation-folder>.manifest.json
<repository-root>/.arc42-graph/<documentation-folder>.extraction.json
```

For `arc-doc/`, for example, use `.arc42-graph/arc-doc.graphml` and `.arc42-graph/arc-doc.manifest.json`. The build script saves the extraction file after each successful run; it is the basis for incremental updates.

The manifest maps each source path (relative to the documentation root) to its SHA-256 hash and generated node/edge IDs. Its structure is `doc_path`, `graph`, and `files`, as specified in `schema.json`. Every edge needs a unique `id` (a stable form such as `<source>--<label>--<target>` is recommended). Never replace an existing graph unless the new graph validates successfully.

## End-to-end process

1. **Detect layout:** Apply Part A of `arc42-doc-layout` to identify layout type (A/B/C) and map files to sections.
2. **Extract entities:** Read each section file and extract the applicable nodes from the table below. Every node needs `source_file` and `source_anchor`.
3. **Extract cross-section relations:** Look for explicit cross-references (Markdown links, ADR references, mapping tables). Add inferred topical/keyword relationships only when no explicit relationship exists, and mark them `evidence=inferred`.
4. **Write extraction JSON:** Combine nodes and edges using `schema.json`. Do not extract communities or `member_of` edges.
5. **Build and validate:** Run `scripts/build_graph.py`. Fix all errors until exit code `0`; review warnings.
6. **Optional re-validation:** Run `scripts/validate_graph.py` independently after manual edits or incremental updates.

## GraphML attributes

The graph uses a shared key set, like a property graph.

### Node attributes (`for="node"`)

| Key | Attribute | Type | Meaning |
|---|---|---|---|
| `d0` | `label` | string | Entity display name |
| `d1` | `type` | string | Controlled entity type, e.g. `QualityGoal`, `ArchitectureDecision`, `Community` |
| `d2` | `section` | string | arc42 section number/folder, e.g. `1.2`, `9`, `10.2`, `05-Building-Block-View` |
| `d3` | `description` | string | Summary/definition sufficient for an agent to review without opening the source |
| `d4` | `status` | string | ADR status when applicable; otherwise empty |
| `d5` | `priority` | string | Rank, severity, or hierarchy level |
| `d6` | `category` | string | Type-specific sub-classification |
| `d7` | `source_file` | string | Source path relative to the documentation root |
| `d8` | `source_anchor` | string | Actual source heading or ID for citation and lookup |
| `d9` | `changed` | boolean | Delta mode: `true` when the node was added or changed |
| `d10` | `change_type` | string | Delta mode: `added`, `modified`, `deleted`, or `unchanged` |

### Edge attributes (`for="edge"`)

| Key | Attribute | Type | Meaning |
|---|---|---|---|
| `e0` | `label` | string | Relation type from the controlled vocabulary |
| `e1` | `description` | string | Instance-specific explanation that can support a finding |
| `e2` | `evidence` | string | `explicit`, `structural`, or `inferred` |
| `e3` | `changed` | boolean | Delta mode: `true` when the edge is new/changed |

Use the same edge keys for membership edges with `label=member_of`.

## Entity extraction by section

Documentation structure varies: entries can be table rows, list items, paragraphs, headings, diagrams, or another format. Extract only what the source actually says. Missing sections or relationships must not be invented.

| Section | Type | Extract | Required attributes beyond base keys |
|---|---|---|---|
| S1 | `Requirement` | Each requirement overview entry/paragraph | `description` |
| S1 | `QualityGoal` | Each quality-goal entry | `description`, `priority` (table order) |
| S1 | `Stakeholder` | Each stakeholder entry | `description` (expectations), `category` (role group) |
| S2 | `Constraint` | Each constraint/convention | `description`, `category` |
| S3 | `ExternalPartner` | Each external communication partner | `description`, `category` |
| S4 | `StrategyApproach` | Each distinct approach or technology choice | `description`; `priority` only when explicitly mapped to a goal |
| S5 | `BuildingBlock` | Each black/white box at every level | `description`, `priority` (level), `category` (`blackbox`/`whitebox`) |
| S5 | `InternalInterface` | Each named internal interface described independently | `description` |
| S6 | `RuntimeScenario` | Each scenario or walkthrough | `description`, `category` |
| S7 | `InfrastructureNode` | Each infrastructure node | `description`, `priority` (level) |
| S8 | `CrossCuttingConcept` | Each cross-cutting concept | `description`, `category` |
| S8 | `DomainModelElement` | Each domain-model class/term | `description` |
| S9 | `ArchitectureDecision` | Each ADR | `description` (Context, Decision, Consequences), `status`, actual ADR title/number as `source_anchor` |
| S10 | `QualityScenario` | Each quality scenario | `description` (stimulus/context/metric), `category` |
| S11 | `Risk` | Each risk or technical debt item | `description` (include mitigation if not separate), `priority` only if assessed by source, `category` |
| S11 | `Mitigation` | Only substantial/reused mitigations; otherwise include in risk description | `description` |
| S12 | `GlossaryTerm` | Each glossary entry | `description` (definition) |
| Optional S0 | `System` | Documented system, if an overview exists | `description` |
| Always | `Community` | One per section (required), optionally one per conflict dimension | `description` |

Do not estimate risk priority; when it is not stated, use the schema's “not specified” value. Put probability and impact in `description`. Use `contains` only between building blocks, not from `System`.

**ID convention:** `s<section>-<short-type>-<slug>`, e.g. `s01-qg-analyzability`, `s09-adr-01-frontend-integration`, `s05-bb-engine`, `s11-risk-02-effort`. Stable IDs derived from section, type, and title are required for incremental updates.

## Relation types

These relations capture traceability used by conflict agents:

| Label | Source → target | Meaning |
|---|---|---|
| `addresses` | `StrategyApproach` → `QualityGoal` | Approach addresses goal |
| `concretizes` | `QualityScenario` → `QualityGoal` | Scenario measures/refines goal |
| `realizes` | `ArchitectureDecision` → `StrategyApproach` | Decision implements strategy |
| `supersedes` | `ArchitectureDecision` → `ArchitectureDecision` | Successor ADR |
| `constrains` | `Constraint` → strategy/concept/decision/block | Constraint limits an element |
| `communicates_with` | `ExternalPartner` ↔ `BuildingBlock` | External partner served by block |
| `contains` | `BuildingBlock` → `BuildingBlock` | White-box refinement |
| `provides` / `consumes` | `BuildingBlock` ↔ `InternalInterface` | Interface use |
| `involves` | `RuntimeScenario` → `BuildingBlock` | Block participates in scenario |
| `deployed_on` | `BuildingBlock` → `InfrastructureNode` | Software/infrastructure mapping |
| `refines` | `InfrastructureNode` → `InfrastructureNode` | Infrastructure-level refinement |
| `affects` | `CrossCuttingConcept` → `BuildingBlock` | Concept applies to block |
| `models` | `CrossCuttingConcept` → `DomainModelElement` | Concept describes model element |
| `based_on` | `CrossCuttingConcept` → `ArchitectureDecision` | Concept is based on decision |
| `requires_concept` | `ArchitectureDecision` → `CrossCuttingConcept` | Decision requires concept |
| `threatens` | `Risk` → `QualityGoal` | Risk threatens goal |
| `mitigates` | `Risk`/`Mitigation` → strategy/scenario/block | Mitigation affects target |
| `contradicts` | `Risk`/`Mitigation` → `QualityScenario` | Mitigation contradicts scenario |
| `defines_term_for` | `GlossaryTerm` → any | Term defines/references entity |
| `references` | any → any | Explicit cross-reference without a more specific type |
| `member_of` | any → `Community` | Section or conflict-dimension membership |

Only mark `evidence=explicit` when the source has a direct reference or mapping table; preserve its wording in the edge description. Use `structural` for containment/hierarchy/membership. Use `inferred` for topical/lexical matches only; agents must treat them cautiously and verify critical findings against the source. Mere use of a term is not an explicit `defines_term_for` relationship. `schema.json` defines allowed evidence values per relation.

## Communities

Create one section community for every existing section (S0 is optional; S1–S12 are expected where present). Add a structural `member_of` edge from every entity to its section community.

It is also recommended to create a community for each conflict dimension:

| ID | Sections | Agent |
|---|---|---|
| `c-qs` | S1, S4, S10 | `arc42-review-conflict-quality-strategy` |
| `c-sd` | S4, S9 | `arc42-review-conflict-strategy-decisions` |
| `c-cc` | S2, S4, S8, S9 | `arc42-review-conflict-constraints-compliance` |
| `c-cb` | S3, S5 | `arc42-review-conflict-context-building-blocks` |
| `c-vc` | S5, S6, S7 | `arc42-review-conflict-views-consistency` |
| `c-ke` | S8, S9 | `arc42-review-conflict-concepts-decisions` |
| `c-rq` | S1, S10, S11 | `arc42-review-conflict-risks-quality` |

An entity can belong to its section community and one or more conflict communities.

## Provenance and citations

Every significant node and edge must retain source provenance:

- `source_file`: path relative to the documentation root (for single-file layouts, the file path).
- `source_anchor`: the actual source heading or ID, not a paraphrased label.
- `description`: preferably include a short verbatim or near-verbatim quote, not only a paraphrase, so agents can cite it.

## Faithful extraction

1. Preserve negations, exclusions, qualifications (“only”, “not”, “initially”, “in the extreme case”, “if detected”), open issues, and guarantees in the description. Do not flatten them into neutral summaries.
2. Preserve source characters in labels/descriptions/anchors. IDs may be ASCII. Do not transliterate umlauts or `ß`.
3. Use the actual source heading/ID for `source_anchor`.
4. Create a separate node for each distinct mapping entry. Do not merge similarly worded entries mapped to different goals.
5. Assign evidence honestly. A diagram is explicit only if you actually inspected it. Do not mark an edge explicit when its node combines unrelated source claims.
6. Treat deployable artifacts (e.g. JARs and startup scripts) as `InfrastructureNode`s and map the containing block with `deployed_on`.

## Freshness checks

Use `validate_graph.py --doc ... --manifest ...` to compare source hashes:

- `manifest-hash` or `manifest-datei` error: a source file changed or was deleted; the graph is stale.
- `manifest-abdeckung` warning: a source file is missing from the manifest; the graph is stale.
- No such issues and exit code `0`: the graph is current and may be reused.
- Other schema/edge errors indicate a broken graph; rebuild it.

## Incremental updates (delta/branch review)

Use `.arc42-graph/<name>.extraction.json` from the last successful build. Do not write GraphML or the manifest directly.

1. Identify changed files with `git diff --name-status origin/main...HEAD -- <documentation-path>/`.
2. Remove nodes whose `source_file` is changed/deleted, plus all edges connected to those nodes. The manifest also records generated IDs per file.
3. Re-extract changed/new files and append their nodes/edges. Keep edges from unchanged nodes when their target IDs still exist.
4. Build with one `--changed` flag per changed file:

   ```bash
   python3 <skill-directory>/scripts/build_graph.py <repo>/.arc42-graph/<name>.extraction.json --doc <documentation-path> --out-dir <repo>/.arc42-graph --changed <file>:modified --changed <file2>:added
   ```

   The script sets `changed=true`/`change_type` on nodes and `changed=true` on incident edges. Dangling edges to deleted content are errors; record them as “reference to deleted content” findings before removing or redirecting them.
5. Deleted files have no remaining nodes and are not passed via `--changed`; report them to review agents from the Git diff.
6. The script regenerates the manifest and hashes.

This lets branch reviews focus on changed nodes and their one- or two-edge neighborhood. Without `--changed`, the graph has no delta markers.

## Use by review agents

The graph is produced here and consumed by `arc42-review*.agent.md` in graph mode. Agents filter by entity and edge types relevant to their section/dimension; use the per-agent mapping in `schema.json` and the agent definitions. Never treat graph absence alone as proof that source documentation is absent.

## Constraints

- The graph contains facts and cross-references, not precomputed judgments such as “contradiction” or “gap.”
- Inferred edges are hints, not a substitute for checking source text when making critical findings.
- Rebuild or incrementally update after documentation content changes. Never silently reuse a stale graph; validate its manifest first.
- Descriptions and citations follow the source document's language.
