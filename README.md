# arc42agentic

An agent-based system for [arc42](https://docs.arc42.org/home/) architecture documentation that can be used with various tools and IDEs (e.g. via APM or in VS Code/GitHub Copilot) for **reviewing** and **writing**. The system checks arc42 documents against the formal and content requirements and helps create new documentation in an automated, structured, and cross-section manner.

## Overview

The agent system consists of **24 specialized agents** in five categories:

- **3 review orchestrators** coordinate the review process
- **12 section review agents** each review one arc42 section
- **7 conflict agents** analyze inconsistencies across sections
- **2 writing agents** create arc42 documentation interactively or from code

Four skills provide shared cross-cutting functionality:

- **[`arc42-review-format`](.agents/skills/arc42-review-format/SKILL.md)** — review modes, finding templates, and general rules referenced by all review agents.
- **[`arc42-orchestrator-format`](.agents/skills/arc42-orchestrator-format/SKILL.md)** — shared output format for the three orchestrators: traffic-light status, summary tables, conflict map, and consolidated report templates.
- **[`arc42-doc-layout`](.agents/skills/arc42-doc-layout/SKILL.md)** — detects different arc42 documentation layouts (multi-folder, flat files, single file) and defines the orchestrator delegation protocol.
- **[`arc42-knowledge-graph`](.agents/skills/arc42-knowledge-graph/SKILL.md)** — converts arc42 documentation into a knowledge graph (GraphML) that review agents can analyze in graph mode instead of reading the raw files. Includes a schema and build and validation scripts (`scripts/`).

Thirteen skills support documentation writing:

- **[`arc42-write-doc-layout`](.agents/skills/arc42-write-doc-layout/SKILL.md)** — directory structure and file conventions for writing arc42 documentation.
- **`arc42-write-s01` through `arc42-write-s12`** — 12 section-specific writing skills with guidance, questions, and templates for each arc42 section.

### Review modes

| Mode | Orchestrator | Description |
|---|---|---|
| **Full review** | `arc42-review` | Reviews all sections and performs conflict analysis |
| **Branch review** | `arc42-review-branch` | Reviews only files changed on a Git branch |
| **Conflict analysis only** | `arc42-review-conflict` | Performs only the cross-section consistency review |

### Analysis modes: graph or file

Each review can use either of two analysis modes. These are independent of the review modes above and apply to all orchestrators and agents.

| Analysis mode | Basis | Suitable for |
|---|---|---|
| **File mode** | The raw Markdown documentation files, as in the original workflow | One-off or small reviews, frequently changing documentation, or environments without Python |
| **Graph mode** | A GraphML knowledge graph containing entities (quality goals, building blocks, ADRs, risks, etc.) and typed relationships (`addresses`, `concretizes`, `threatens`, etc.), each with source file, anchor, and evidence | Repeated reviews, large documentation sets, and cross-section conflict analysis |

In graph mode, the graph provides structured facts and mappings between sections. Agents remain responsible for content evaluation, and every finding still cites its source. See [Using graph or file mode](#using-graph-or-file-mode).

![Knowledge graph of the biking example](.attachments/biking_knowledge.png)

## Supported documentation layouts

The system automatically detects three arc42 documentation layouts using the [`arc42-doc-layout`](.agents/skills/arc42-doc-layout/SKILL.md) skill:

| Type | Detection rule | Typical example |
|---|---|---|
| **Multi-folder** | Subfolders with numbered names | `01-Introduction-and-Goals/`, `02-Constraints/` |
| **Flat files** | Only `.md` files in the directory, numbered or containing keywords | `chap-01-Requirements.md`, `chap-02-Constraints.md` |
| **Single file** | One (or a few) `.md` files containing all chapters as `##` headings | `architecture.md`, `biking2-architecture.md` |

The orchestrator detects the layout, maps sections to files, and gives each section agent the corresponding file paths or (for a single-file layout) the extracted inline content. Section agents do not need to know the documentation layout; the skill handles it.

## Installation

### Option A — APM (recommended, IDE-independent)

Install the packages from [`matthiasnissen/arc42agentic-packages`](https://github.com/matthiasnissen/arc42agentic-packages):

```bash
apm install matthiasnissen/arc42agentic-packages/arc42agenticreview
apm install matthiasnissen/arc42agentic-packages/arc42agenticwrite
```

APM works in Terminal, Zed, Cursor, VS Code, and other APM-compatible tools. Get started with the [APM Quick Start](https://microsoft.github.io/apm/getting-started/quick-start/).

### Option B — VS Code (manual symlink)

Prerequisite: [VS Code](https://code.visualstudio.com/) with [GitHub Copilot](https://github.com/features/copilot).

VS Code/Copilot does not automatically discover agent files under `.agents/`. In this repository, the agents are therefore also available under `.github/agents/`.

If you copy only `.agents/` into another repository, you can link it to `.github/agents/` (macOS/Linux, from the repository root):

```bash
mkdir -p .github
ln -s .agents .github/agents
```

### Option C — Oh My Pi plugin

Install [Oh My Pi](https://github.com/can1357/oh-my-pi), then install this repository as a user-scoped plugin (Git is required):

```bash
omp plugin install github:vsdsantos/arc42agentic
```

In an existing session, run `/reload-plugins`. The plugin provides the 24 arc42 subagents and 17 skills, including the graph scripts. Check `/agents` and `/extensions` to see what was loaded. To develop from a local checkout, use `omp plugin link /path/to/arc42agentic`; changes to generated resources take effect after `/reload-plugins`.

Ask the main session to delegate to a named agent, for example: "Use `arc42-review` to review `docs/architecture` in file mode." Specify the documentation path and analysis mode up front: subagents cannot ask the user directly. To let a review orchestrator delegate to section and conflict agents, set `task.maxRecursionDepth` to at least `2` in OMP settings. Writing agents also run as subagents, so relay their questions and answers through the main session.

The canonical sources remain under `.agents/`. After changing an agent or skill, run `python3 tools/sync_omp_plugin.py` and commit the updated `agents/` and `skills/` resources. Run `python3 tools/sync_omp_plugin.py --check` to detect missing, stale, or obsolete generated files; remove obsolete generated files manually before regenerating.

## Usage

In GitHub Copilot, select the desired agent. Do not delegate through `@arc42-review`: Copilot currently supports only one level of delegation, otherwise the subagents run sequentially in the same context. For Oh My Pi, see [Option C](#option-c--oh-my-pi-plugin).

### Using graph or file mode

**Choose a mode.** Specify it in your prompt, for example:

- Graph mode: “Perform a full review in graph mode”, “with graph”, “graph-based”
- File mode: “Perform a full review in file mode”, “without graph”, “classic”

If the mode is unclear, the orchestrator asks. It tells all section and conflict agents which mode to use. If you call a section or conflict agent directly, it also asks for the mode.

**What happens in graph mode:**

1. The orchestrator looks for the graph at `<Repository-Root>/.arc42-graph/<documentation-folder>.graphml` (e.g. `.arc42-graph/arc-doc.graphml`), along with `<documentation-folder>.manifest.json` and `<documentation-folder>.extraction.json`.
2. It checks freshness using the SHA-256 hashes in the manifest. If the graph is up to date, it is reused without rebuilding.
3. If the graph is missing or outdated, it is rebuilt: the agent extracts entities and relationships into a JSON file, and `scripts/build_graph.py` creates the GraphML and manifest, adds communities, validates the result, and replaces old files only on success.
4. Section agents filter their section by community (`c-s01` through `c-s12`). Conflict agents use their conflict-dimension communities (`c-qs`, `c-sd`, `c-cc`, `c-cb`, `c-vc`, `c-ke`, `c-rq`) and read mappings from the edges. Edges with `evidence=inferred` are treated with caution; when in doubt, consult the source.

Force a rebuild by saying “rebuild the graph” or “ignore the cache” in your prompt.

**Prerequisites.** Building requires Python 3 (standard library only) and terminal execution. If either is unavailable, the agent writes the GraphML and manifest directly according to the schema and notes that validation was not run. File mode requires neither.

**Build and validate a graph manually.** This is useful for creating or checking a graph independently of a review. With an APM installation, skills are under `.github/skills/` instead of `.agents/skills/`. For an Oh My Pi installation, use the installed `arc42-knowledge-graph` skill directory shown in `/extensions` in place of `.agents/skills/arc42-knowledge-graph`:

```bash
# Convert an extraction (JSON) into a graph; --doc can be a directory or a single file
python3 .agents/skills/arc42-knowledge-graph/scripts/build_graph.py extraction.json --doc arc-doc --out-dir .arc42-graph

# Validate an existing graph against its schema, source files, and manifest
python3 .agents/skills/arc42-knowledge-graph/scripts/validate_graph.py .arc42-graph/arc-doc.graphml --doc arc-doc --manifest .arc42-graph/arc-doc.manifest.json
```

Example graphs and their extractions for DokChess are in [.arc42-graph_demo_results/](.arc42-graph_demo_results/).

**Branch review in graph mode.** `arc42-review-branch` does not rebuild the entire graph. It removes nodes for changed files from the extraction, re-extracts those files, and rebuilds with `build_graph.py --changed <file>:added|modified`. Affected nodes and edges are marked `changed=true`, so agents review only those and their neighbors.

### Starting a full review

Call the `arc42-review` agent in Copilot Chat and specify the analysis mode (see above). It:

1. Identifies all existing sections under `arc-doc/` (and, in graph mode, prepares the knowledge graph)
2. Delegates to the 12 section agents
3. Starts cross-section conflict analysis
4. Produces a consolidated report with traffic-light status

Review results for `arc-doc/` are available for both analysis modes and three models:

| Model | Graph mode | File mode |
|---|---|---|
| Opus 5.5 | [FullReviewResultGraphOpus55.md](FullReviewResultGraphOpus55.md) | [FullReviewResultFilesOpus55.md](FullReviewResultFilesOpus55.md) |
| GPT 6.1 Sol | [FullReviewResultGraphGPT61Sol.md](FullReviewResultGraphGPT61Sol.md) | [FullReviewResultFilesGPT61Sol.md](FullReviewResultFilesGPT61Sol.md) |
| Sonnet 5.5 | [FullReviewResultGraphSonnet55.md](FullReviewResultGraphSonnet55.md) | [FullReviewResultFilesSonnet55.md](FullReviewResultFilesSonnet55.md) |

Results vary by model and mode. An evaluation of the reviews is in [Review-Results-Evaluation.md](Review-Results-Evaluation.md), and an evaluation of the corresponding graphs is in [Graph-Evaluation.md](Graph-Evaluation.md).

The agent identifies all sections under `arc-doc/`:

![Section analysis](.attachments/ScreenshotReviewAll01.png)

It delegates to the 12 section agents:

![Parallel subagents](.attachments/ScreenshotReviewAll02.png)

It starts cross-section conflict analysis:

![Parallel conflict analysis](.attachments/ScreenshotReviewAll03.png)

### Starting a branch review

Call the `arc42-review-branch` agent. It:

1. Identifies changed files using `git diff`
2. Identifies affected arc42 sections (and incrementally updates the knowledge graph for changed files in graph mode)
3. Delegates only to the relevant section agents in **delta mode**
4. Starts relevant conflict analyses based on the changed sections
5. Produces a focused change-review report

A review result for the Conflict/ADR branch is available here: [BranchReviewConflicADROpus46.md](BranchReviewConflicADROpus46.md).

### Starting conflict analysis only

Call the `arc42-review-conflict` agent. It runs all 7 conflict dimensions and produces a conflict map of the documentation.

A review result is available here: [ConflictReviewResultOpus46.md](ConflictReviewResultOpus46.md).

![Conflict analysis](.attachments/ScreenshotConflictReview.png)

## Writing documentation

In addition to reviewing, the system provides two agents for **creating** arc42 documentation:

### Interactive documentation

Call the `arc42-write` agent. It guides you through all 12 arc42 sections:

1. Clarifies the target path and checks for existing documentation
2. Collects information for each section through focused questions
3. Creates structured Markdown files in arc42 format
4. Performs a final consistency check across all sections

For each section, the agent loads the corresponding writing skill (`arc42-write-s01` through `arc42-write-s12`), which contains section-specific questions, templates, and quality criteria.

### Generating documentation from source code

Call the `arc42-write-from-code` agent. It analyzes an existing codebase and derives arc42 documentation from it:

1. Scans the project structure, build system, dependencies, and APIs
2. Analyzes source modules, configuration, and deployment
3. Generates documentation, distinguishing code-derived information from assumptions
4. Asks focused questions about information that cannot be derived from code (business goals, stakeholders, strategic rationale)

Content that the user must supply is marked with `<!-- TODO: Please complete -->`; assumptions derived from code are marked with `<!-- DERIVED: Detected from code, please verify -->`.

## Agent reference

### Review orchestrators

| Agent | Description | Link |
|---|---|---|
| `arc42-review` | Main orchestrator: full review of all sections plus conflict analysis | [arc42-review](.agents/arc42-review.agent.md) |
| `arc42-review-branch` | Branch review: identifies changed files via Git diff and delegates selectively in delta mode | [arc42-review-branch](.agents/arc42-review-branch.agent.md) |
| `arc42-review-conflict` | Conflict-analysis orchestrator: coordinates all 7 conflict dimensions | [arc42-review-conflict](.agents/arc42-review-conflict.agent.md) |

### Section agents

Each section agent checks an arc42 section against the official criteria. All support **full mode** (checks everything) and **delta mode** (checks only changes).

| Agent | Section | Review scope | Link |
|---|---|---|---|
| `arc42-review-s01-introduction` | 1 — Introduction and goals | Requirements overview, quality goals, stakeholders | [arc42-review-s01-introduction](.agents/arc42-review-s01-introduction.agent.md) |
| `arc42-review-s02-constraints` | 2 — Constraints | Technical, organizational, and political constraints; conventions | [arc42-review-s02-constraints](.agents/arc42-review-s02-constraints.agent.md) |
| `arc42-review-s03-context` | 3 — Context and scope | Business and technical context; external interfaces | [arc42-review-s03-context](.agents/arc42-review-s03-context.agent.md) |
| `arc42-review-s04-solution-strategy` | 4 — Solution strategy | Fundamental decisions and solution approaches | [arc42-review-s04-solution-strategy](.agents/arc42-review-s04-solution-strategy.agent.md) |
| `arc42-review-s05-building-blocks` | 5 — Building block view | Static decomposition, black-box/white-box descriptions, hierarchy | [arc42-review-s05-building-blocks](.agents/arc42-review-s05-building-blocks.agent.md) |
| `arc42-review-s06-runtime` | 6 — Runtime view | Runtime scenarios and interactions between building blocks | [arc42-review-s06-runtime](.agents/arc42-review-s06-runtime.agent.md) |
| `arc42-review-s07-deployment` | 7 — Deployment view | Infrastructure, deployment, software-to-hardware mapping | [arc42-review-s07-deployment](.agents/arc42-review-s07-deployment.agent.md) |
| `arc42-review-s08-concepts` | 8 — Cross-cutting concepts | Cross-cutting approaches, patterns, domain models | [arc42-review-s08-concepts](.agents/arc42-review-s08-concepts.agent.md) |
| `arc42-review-s09-decisions` | 9 — Architecture decisions | ADRs and decision records (Nygard format) | [arc42-review-s09-decisions](.agents/arc42-review-s09-decisions.agent.md) |
| `arc42-review-s10-quality` | 10 — Quality requirements | Quality tree and quality scenarios | [arc42-review-s10-quality](.agents/arc42-review-s10-quality.agent.md) |
| `arc42-review-s11-risks` | 11 — Risks and technical debt | Risk list, technical debt, and mitigation | [arc42-review-s11-risks](.agents/arc42-review-s11-risks.agent.md) |
| `arc42-review-s12-glossary` | 12 — Glossary | Term definitions and terminology consistency | [arc42-review-s12-glossary](.agents/arc42-review-s12-glossary.agent.md) |

### Conflict agents

Conflict agents check **cross-section consistency** and identify contradictions between related sections. All support full and delta modes.

| Agent | Dimension | Sections | Review scope | Link |
|---|---|---|---|---|
| `arc42-review-conflict-quality-strategy` | Quality thread | S1 ↔ S4 ↔ S10 | Consistency of quality goals, strategy, and quality scenarios | [arc42-review-conflict-quality-strategy](.agents/arc42-review-conflict-quality-strategy.agent.md) |
| `arc42-review-conflict-strategy-decisions` | Strategy ↔ decisions | S4 ↔ S9 | Alignment and redundancy between strategy and ADRs | [arc42-review-conflict-strategy-decisions](.agents/arc42-review-conflict-strategy-decisions.agent.md) |
| `arc42-review-conflict-constraints-compliance` | Constraint compliance | S2 ↔ S4/S8/S9 | Constraints violated by strategies, concepts, or decisions | [arc42-review-conflict-constraints-compliance](.agents/arc42-review-conflict-constraints-compliance.agent.md) |
| `arc42-review-conflict-context-building-blocks` | Context ↔ building blocks | S3 ↔ S5 | Interface consistency between the context diagram and building-block view | [arc42-review-conflict-context-building-blocks](.agents/arc42-review-conflict-context-building-blocks.agent.md) |
| `arc42-review-conflict-views-consistency` | View consistency | S5 ↔ S6 ↔ S7 | Consistency of building blocks across building-block, runtime, and deployment views | [arc42-review-conflict-views-consistency](.agents/arc42-review-conflict-views-consistency.agent.md) |
| `arc42-review-conflict-concepts-decisions` | Concepts ↔ decisions | S8 ↔ S9 | Separation and consistency between concepts and decisions | [arc42-review-conflict-concepts-decisions](.agents/arc42-review-conflict-concepts-decisions.agent.md) |
| `arc42-review-conflict-risks-quality` | Risks ↔ quality | S11 ↔ S1/S10 | Whether risks threaten quality goals and have mitigations | [arc42-review-conflict-risks-quality](.agents/arc42-review-conflict-risks-quality.agent.md) |

### Writing agents

| Agent | Description | Link |
|---|---|---|
| `arc42-write` | Creates arc42 documentation interactively with the user | [arc42-write](.agents/arc42-write.agent.md) |
| `arc42-write-from-code` | Generates arc42 documentation from an existing codebase through reverse engineering | [arc42-write-from-code](.agents/arc42-write-from-code.agent.md) |

## Delegation flow

```text
Full review:
  arc42-review
    ├── arc42-review-s01-introduction  (full mode)
    ├── arc42-review-s02-constraints    ...
    ├── ...
    ├── arc42-review-s12-glossary
    ├── arc42-review-conflict-quality-strategy
    ├── arc42-review-conflict-strategy-decisions
    ├── arc42-review-conflict-constraints-compliance
    ├── arc42-review-conflict-context-building-blocks
    ├── arc42-review-conflict-views-consistency
    ├── arc42-review-conflict-concepts-decisions
    └── arc42-review-conflict-risks-quality

Branch review:
  arc42-review-branch
    ├── git diff → identify affected sections
    ├── arc42-review-s04-solution-strategy  (delta mode, changes only)
    ├── arc42-review-s09-decisions           (delta mode, changes only)
    ├── ...affected agents only...
    └── ...relevant conflict agents only...

Interactive writing:
  arc42-write
    ├── clarify target path and inspect existing documentation
    ├── for each section: load writing skill → questions → draft → feedback → file
    └── consistency check across all sections

Generate from code:
  arc42-write-from-code
    ├── codebase analysis (structure, build, dependencies, APIs, deployment)
    ├── for each section: load writing skill → derive from code → ask questions
    └── documentation with TODO/DERIVED markers
```

## Example documentation (`arc-doc/`)

The `arc-doc/` directory contains complete arc42 architecture documentation for the chess program **DokChess** as a reference example. The documentation was created by Stefan Zörner and is described in detail at [dokchess.de](https://www.dokchess.de/).

Stefan's documentation was downloaded and converted to Markdown. I converted the documented decisions to Michael Nygard's ADR format.

The structure follows the [arc42 template](https://docs.arc42.org/home/) with 12 sections:

```text
arc-doc/
├── 00-Overview/                 Overview
├── 01-Introduction-and-Goals/      Requirements, quality goals, stakeholders
├── 02-Constraints/             Technical, organizational, conventions
├── 03-Context-and-Scope/           Business and technical context
├── 04-Solution-Strategy/           Structure, game strategy, integration
├── 05-Building-Block-View/               Levels 1 and 2, XBoard, engine, game rules
├── 06-Runtime-View/               Move calculation
├── 07-Deployment-View/            Windows infrastructure
├── 08-Cross-cutting-Concepts/                    Domain model, validation, logging, testability
├── 09-Architecture-Decisions/              Integration, position objects
├── 10-Quality-Requirements/     Quality tree, quality scenarios
├── 11-Risks-and-Technical-Debt/                     Frontend, effort, playing strength
├── 12-Glossary/                     Terms
└── images/                         Diagrams and figures
```

> The example documentation is licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) by Stefan Zörner / [dokchess.de](https://www.dokchess.de/). See [arc-doc/LICENSE.md](arc-doc/LICENSE.md).

## Test branches

The repository contains branches with deliberate changes to the arc42 documentation. They are used to test the **branch review functionality** (`arc42-review-branch`):

1. Switch to a test branch: `git checkout <branch-name>`
2. Start the branch review: `arc42-review-branch`
3. The agent automatically detects changes relative to `main` and reviews only affected files

This lets you try the delta review in practice and verify that agents work correctly in delta mode.

## Validation tools and tests

The scripts run without an LLM and use only the Python standard library. Scripts in skills (`scripts/`) are distributed with the APM packages; `tools/` is for development in this repository:

| Tool | Purpose |
|---|---|
| `.agents/skills/arc42-knowledge-graph/scripts/build_graph.py`, `validate_graph.py` | Build and validate graphs (see above) |
| `.agents/skills/arc42-review-format/scripts/check_review.py <report.md>` | Formally validates a review report: unique finding IDs, severity totals, links and line anchors, literal quotes, and suggestions. `--gold dokchess` also checks for the main contradictions in the example documentation |
| `tools/graph_scorecard.py <name>=<graphml> …` | Compares graphs against expected values for `arc-doc/` (DokChess-specific) |

Regression tests for the build and validation scripts and report checker:

```bash
python3 -m unittest discover -s tests
```

## License

This repository is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

| Component | Path | License |
|---|---|---|
| arc42agentic | `.agents/` | [CC BY-SA 4.0](LICENSE) |
| DokChess example documentation | `arc-doc/` | [CC BY-NC-SA 4.0](arc-doc/LICENSE.md) by Stefan Zörner / [dokchess.de](https://www.dokchess.de/) |

## Project structure

```text
arc42agentic/
├── README.md                 ← This file
├── LICENSE                   CC BY-SA 4.0
├── .agents/                  24 agent definitions (.agent.md) + 17 skills
│   ├── arc42-review.agent.md
│   ├── arc42-review-branch.agent.md
│   ├── arc42-review-conflict.agent.md
│   ├── arc42-review-s01-introduction.agent.md
│   ├── ...
│   ├── arc42-review-s12-glossary.agent.md
│   ├── arc42-review-conflict-quality-strategy.agent.md
│   ├── ...
│   ├── arc42-review-conflict-risks-quality.agent.md
│   ├── arc42-write.agent.md
│   ├── arc42-write-from-code.agent.md
│   └── skills/
│       ├── arc42-doc-layout/            Layout detection and delegation protocol
│       ├── arc42-review-format/          Finding formats and review modes
│       ├── arc42-orchestrator-format/    Traffic-light logic, output templates, conflict map
│       ├── arc42-knowledge-graph/        GraphML schema, build and validation scripts
│       ├── arc42-write-doc-layout/       Directory structure for writing
│       └── arc42-write-s01..s12/         12 section-specific writing skills
├── tools/                    Validation tools without LLM (report, graph scorecard)
├── tests/                    Regression tests (`python3 -m unittest discover -s tests`)
├── .arc42-graph_demo_results/ Example graphs and extractions for DokChess
└── arc-doc/                  Example documentation (DokChess, CC BY-NC-SA 4.0)
    ├── LICENSE.md
    ├── 01-Introduction-and-Goals/
    ├── ...
    ├── 12-Glossary/
    └── images/
```

## Further reading

- [arc42 — Documentation for software architecture](https://docs.arc42.org/home/)
- [DokChess — The example documentation](https://www.dokchess.de/)
- [arc42 template on GitHub](https://github.com/arc42/arc42-template)
- [arc42agentic-packages — APM packages for the agents](https://github.com/matthiasnissen/arc42agentic-packages)
