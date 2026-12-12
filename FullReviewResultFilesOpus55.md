# arc42 Documentation Review

**Documentation:** `arc-doc/` (DokChess)
**Structure type:** Multi-folder (Type A), sections S1–S12 all present, plus `00-Overview/`
**Analysis mode:** FILE MODE (analysis directly on the Markdown files, no knowledge graph)
**Review mode:** Full review (all 12 sections + 7 conflict dimensions)

## Overall Summary

| Section | Status | Findings |
|---------|--------|---------|
| 1. Introduction and Goals | 🟡 | No references to requirements documents; business goal implicit; players and frontend developers missing as stakeholders. |
| 2. Constraints | 🟡 | Hardware, Windows, Java, and licensing requirements are vague; consequences/degrees of freedom and specific chess formats are missing. |
| 3. Context and Scope | 🟡 | Data flows are unlabeled; draw offers conflict with S5; the endgame database appears to be an implemented interface. |
| 4. Solution Strategy | 🟡 | The quality goal “playing strength” is named inconsistently; reactive execution vs. parallel Minimax is not clearly distinguished. |
| 5. Building Block View | 🟡 | Draw offers are inconsistent with S3; responsibility for the opening book is unclear in the Level-2 diagram. |
| 6. Runtime View | 🟡 | Only the success scenario is covered; the error path and search interruption are missing. |
| 7. Deployment View | 🟡 | Motivation, building-block mapping, and reference to performance scenarios are missing. |
| 8. Cross-cutting Concepts | 🟡 | FEN vs. position model, unchecked opening moves, blanket error recovery, and missing references to S5/S9. |
| 9. Architecture Decisions | 🟡 | ADR 9.1 relies on outdated information (as of 2011); the runtime claim in ADR 9.2 is not substantiated against E01/E02. |
| 10. Quality Requirements | 🔴 | Playing strength is not measurable; measurement conditions and acceptance criteria for several scenarios are unspecified. |
| 11. Risks and Technical Debt | 🟡 | No prioritization; outdated risks; omitted draw rules; missing input/data risks. |
| 12. Glossary | 🟡 | Key terms (move, position, move search, etc.) are missing; several definitions are technically imprecise. |

## Section Reviews

### Section 1: Introduction and Goals

Reviewed: [01-01-Requirements-Overview.md](arc-doc/01-Introduction-and-Goals/01-01-Requirements-Overview.md), [01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md), [01-03-Stakeholders.md](arc-doc/01-Introduction-and-Goals/01-03-Stakeholders.md)

Quality goals, prioritization, and a reference to Section 10 are present. The five goals are within the specified scope; the quality tree maps concrete scenarios to them.

#### S01-01 Requirements are not linked to external requirements

**Severity:** 🟡 Recommendation
**Location:** [01-01-Requirements-Overview.md](arc-doc/01-Introduction-and-Goals/01-01-Requirements-Overview.md), section “Key Features”
**Criterion:** Requirements overview: references to existing requirements documents

**Problem:** The functional requirements are listed briefly without a reference to an underlying requirements document. It is unclear whether such a document exists.

**Suggested change:**
> The requirements are summarized in this section. Further requirements are described in the document “...”.
>
> If no separate requirements document exists: “There is no separate requirements document; the key requirements are summarized in this section.”

#### S01-02 Business goal remains implicit

**Severity:** 🟡 Recommendation
**Location:** [01-01-Requirements-Overview.md](arc-doc/01-Introduction-and-Goals/01-01-Requirements-Overview.md), section “What is DokChess?”
**Criterion:** Requirements overview: highlight business goals

**Problem:** The purpose as an illustrative example is described, but its value for the book, seminars, and workshops is not identified as a business goal; that connection appears only in the stakeholder section.

**Suggested change:**
> **Business goal:** DokChess provides an understandable, practical example for teaching architecture design and architecture documentation in a book, seminars, and workshops.

#### S01-03 Engine user groups are missing from the stakeholder list

**Severity:** 🟡 Recommendation
**Location:** [01-03-Stakeholders.md](arc-doc/01-Introduction-and-Goals/01-03-Stakeholders.md), stakeholder table
**Criterion:** Stakeholders: cover relevant user groups and their expectations

**Problem:** The list mainly covers the documentation’s target audience, the author, and the company. Chess players and chess frontend developers are missing, although the assignment mentions playing against humans and frontend integration.

**Suggested change:**
> | Casual players | Want to play against DokChess and experience an understandable, appropriate challenge. |
> | Chess frontend developers | Want to integrate DokChess with reasonable effort and communicate with it through a supported protocol. |

**Count:** 🔴 0 · 🟡 3 · 🟢 0

### Section 2: Constraints

Reviewed: [02-01-Technical-Constraints.md](arc-doc/02-Constraints/02-01-Technical-Constraints.md), [02-02-Organizational-Constraints.md](arc-doc/02-Constraints/02-02-Organizational-Constraints.md), [02-03-Conventions.md](arc-doc/02-Constraints/02-03-Conventions.md)

The section is well structured: technical and organizational constraints and conventions are separated and explained in tables. The findings mainly concern unclear scopes and missing consequences.

#### S02-01 Hardware requirement is unspecified

**Severity:** 🟡 Recommendation
**Location:** [02-01-Technical-Constraints.md](arc-doc/02-Constraints/02-01-Technical-Constraints.md), “Moderate Hardware”
**Criterion:** Technical constraints must be understandable and verifiable.

**Problem:** “A standard notebook commonly available on the market” does not define minimum requirements; the constraint cannot be verified.

**Suggested change:**
> | Moderate hardware | The solution must run on a notebook with at least [processor model or performance class], [memory], and [operating system]. Compliance is verified using the scenario [specific execution scenario]. |

#### S02-02 Windows support is not scoped

**Severity:** 🟡 Recommendation
**Location:** [02-01-Technical-Constraints.md](arc-doc/02-Constraints/02-01-Technical-Constraints.md), “Operation on Windows desktop operating systems”
**Criterion:** Clearly document platform and operating-system constraints.

**Problem:** Neither Windows versions nor architecture are specified. “Desirable but not mandatory” leaves it unclear whether Linux/macOS are tested.

**Suggested change:**
> | Operating systems | Windows [versions] in the [32-/64-bit] variant are officially supported. Linux and macOS are [not supported / may run but are not tested / also tested]. Platform support is verified using [build and test procedures]. |

#### S02-03 Java versions and compatibility target are ambiguous

**Severity:** 🟡 Recommendation
**Location:** [02-01-Technical-Constraints.md](arc-doc/02-Constraints/02-01-Technical-Constraints.md), “Implementation in Java”
**Criterion:** Technical constraints should clearly limit the solution space.

**Problem:** Historical versions (Java SE 6, 7, 11) are mixed with the open-ended goal of “newer Java versions.” The minimum version and test matrix are missing.

**Suggested change:**
> | Implementation in Java | The solution is developed with Java [version]. The minimum runtime is Java [version]; Java [versions] are supported and tested. Earlier Java versions are [not supported / relevant only to historical releases]. |

#### S02-04 Third-party software and licensing requirement is not sufficiently binding

**Severity:** 🟡 Recommendation
**Location:** [02-01-Technical-Constraints.md](arc-doc/02-Constraints/02-01-Technical-Constraints.md), “Third-party software freely available”
**Criterion:** Constraints and their consequences should be clear.

**Problem:** “Should ideally” expresses only a preference; license compatibility with the GPLv3 release is not addressed.

**Suggested change:**
> | Third-party software and licenses | Dependencies must [be free to use / be available under a specified license]. Their licenses must be compatible with publication under GPLv3. Exceptions require documented approval by [role]. |

#### S02-05 Organizational and political constraints are not scoped

**Severity:** 🟡 Recommendation
**Location:** [02-02-Organizational-Constraints.md](arc-doc/02-Constraints/02-02-Organizational-Constraints.md), entire table
**Criterion:** Address organizational/political constraints or explicitly document them as not applicable.

**Problem:** It remains unclear whether requirements from the training company, event organizers, or other systems are absent or merely undocumented.

**Suggested change:**
> The following additional organizational or political constraints apply: [requirements]. If there are no additional constraints: “No additional organizational or political constraints are known at the time of design.”

#### S02-06 Consequences and remaining degrees of freedom are missing

**Severity:** 🟡 Recommendation
**Location:** Explanation columns in all three S2 files
**Criterion:** Make the consequences of constraints and degrees of freedom clear.

**Problem:** The explanations provide background but do not indicate which decisions are fixed and which remain open.

**Suggested change:**
> Add a “Consequences and degrees of freedom” column for each constraint. Example: “The Java runtime and supported operating systems are binding. Within these limits, the choice of development environment and the engine’s internal decomposition remains open.”

#### S02-07 Chess-specific standards remain unnamed

**Severity:** 🟡 Recommendation
**Location:** [02-03-Conventions.md](arc-doc/02-Constraints/02-03-Conventions.md), “Chess-specific data formats”
**Criterion:** Conventions must be concrete enough to apply.

**Problem:** “Established standards” are not identified.

**Suggested change:**
> | Chess-specific data formats | FEN is used for positions, PGN for games, Polyglot for opening books, and XBoard/WinBoard for frontend communication. Custom formats are introduced only if no suitable open standard exists; any deviation must be justified. |

#### S02-08 Rule for German Java identifiers is open to interpretation

**Severity:** 🟢 Note
**Location:** [02-03-Conventions.md](arc-doc/02-Constraints/02-03-Conventions.md), “Language (German vs. English)”
**Criterion:** State naming conventions unambiguously.

**Problem:** The exception “unless the Java coding conventions prevent this” is not specified.

**Suggested change:**
> | Language and identifiers | Documentation and domain-specific identifiers are written in German. Names from Java and third-party libraries, as well as identifiers mandated by external protocols or standards, are retained unchanged. |

**Count:** 🔴 0 · 🟡 7 · 🟢 1

### Section 3: Context and Scope

Reviewed: [03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md), [03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md)

#### S03-01 Business data flows remain unspecified

**Severity:** 🟡 Recommendation
**Location:** [03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md)
**Criterion:** Specify the business inputs/outputs for each communication partner.

**Problem:** The connections in the diagram are neither labeled nor directed; an overview of inputs and outputs is missing.

**Suggested change:**
> | Communication partner | Inputs to DokChess | Outputs from DokChess |
> | --- | --- | --- |
> | Human opponent | Opponent moves | DokChess moves |
> | Computer opponent | Opponent moves | DokChess moves |
> | Opening book | Opening moves for the current position | Query containing the current position |
>
> Label the connections in the diagram accordingly.

#### S03-02 Business and technical interfaces are only partially mapped to each other

**Severity:** 🟡 Recommendation
**Location:** [03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md)
**Criterion:** Map business inputs/outputs to technical channels.

**Problem:** The stdin/stdout channels are not named; the mapping of business interactions to XBoard or the Polyglot file is missing.

**Suggested change:**
> Moves between the opponent and DokChess are exchanged via the text-based XBoard protocol. An XBoard-compatible frontend sends the opponent’s moves to DokChess and receives the engine’s moves through standard input and standard output. Opening moves are obtained by reading a file in Polyglot format.

#### S03-03 Draw offers are mentioned as an exchange but are not supported

**Severity:** 🟡 Recommendation
**Location:** [03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md) ↔ [05-02-XBoard-Protocol.md](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md)
**Criterion:** Describe business interfaces consistently with the building blocks.

**Problem:** S3 lists draw offers as part of the exchange, while S5 lists them as an unsupported feature (see also S05-01, KKB-01).

**Suggested change:**
> “The human opponent and DokChess exchange moves. The current XBoard implementation does not support draw offers or their acceptance or rejection.”

#### S03-04 Endgame databases appear as connected partners in the diagram

**Severity:** 🟡 Recommendation
**Location:** [03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md), [03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md)
**Criterion:** Present the system boundary clearly and consistently.

**Problem:** The business diagram shows “endgames” without qualification, while the technical context states that no endgame database is connected.

**Suggested change:**
> Mark “endgame databases” in the diagram as “not implemented / possible extension” and show the connection as dashed. Add to the text: “Endgame databases are not currently among the connected external interfaces. They may be integrated as a future extension.”

#### S03-05 Interface risks are not visible in the context

**Severity:** 🟢 Note
**Location:** [03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md)
**Criterion:** Explicitly identify risks in the context.

**Problem:** The incomplete XBoard implementation (no time control or draw offers) is not mentioned here.

**Suggested change:**
> “The XBoard implementation does not support all protocol features. In particular, time control and draw offers are not supported; frontends or use cases that require these features are only partially compatible.”

**Count:** 🔴 0 · 🟡 4 · 🟢 1

### Section 4: Solution Strategy

Reviewed: [04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md), [04-02-Top-Level-Decomposition.md](arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md), [04-03-Game-Strategy.md](arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md), [04-04-Integration.md](arc-doc/04-Solution-Strategy/04-04-Integration.md)

#### S04-01 Quality goal is named inconsistently

**Severity:** 🟡 Recommendation
**Location:** [04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md), table
**Criterion:** Mapping of solution approaches to the quality goals in S1.2

**Problem:** The table lists “Attractive playing strength (attractiveness),” while S1.2 lists “Acceptable playing strength (functional suitability).”

**Suggested change:**
> Rename the table row to “Acceptable playing strength (functional suitability).”

#### S04-02 Reactive execution and parallel search are not clearly distinguished

**Severity:** 🟡 Recommendation
**Location:** [04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md), [04-03-Game-Strategy.md](arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md)
**Criterion:** Describe solution approaches in an understandable way

**Problem:** S4.1 mentions Reactive Extensions for “concurrent calculation”; S4.3 describes the basic Minimax search as non-concurrent and parallel Minimax as an alternative. It is unclear what “concurrent” refers to (see also KQS-04).

**Suggested change:**
> Efficiency row: “Reactive Extensions run move search concurrently with protocol processing; improved moves are reported as events. This keeps the engine responsive during calculation.”
>
> Add to S4.3: “Reactive execution should be distinguished from parallelization within the Minimax algorithm: the basic implementation searches sequentially; parallel Minimax is a separate alternative.”

**Count:** 🔴 0 · 🟡 2 · 🟢 0

### Section 5: Building Block View

Reviewed: all eight files under [05-Building-Block-View](arc-doc/05-Building-Block-View/05-01-Level-1.md). Level 1, the engine refinement, and the black-box descriptions are present.

#### S05-01 Draw offers appear in the context but are outside the XBoard scope

**Severity:** 🟡 Recommendation
**Location:** [03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L13), [05-02-XBoard-Protocol.md](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md#L42)
**Criterion:** Consistency of external interfaces with Section 3

**Problem:** See S03-03 / KKB-01—the same issue from the perspective of the building-block view.

**Suggested change:**
> In S3.1: “DokChess plays the role of one of the opponents. In the current implementation, moves are exchanged via the XBoard protocol; draw offers are not supported (see Section 5.2).”

#### S05-02 Responsibility for the opening book is unclear in the white box

**Severity:** 🟡 Recommendation
**Location:** [05-06-Level-2-Engine.md](arc-doc/05-Building-Block-View/05-06-Level-2-Engine.md#L6), [05-04-Engine.md](arc-doc/05-Building-Block-View/05-04-Engine.md)
**Criterion:** Consistent refinement and clear responsibilities

**Problem:** The text says the engine queries the opening book first; in the Level-2 diagram, the book is connected directly to “move search,” whose description does not mention it.

**Suggested change:**
> “The opening-book query is controlled by `DefaultEngine`: it first calls `Eroeffnungsbibliothek.liefereZug(Stellung)`. If the book returns no move, `DefaultEngine` starts the search. The book dependency therefore belongs to `DefaultEngine`, not the `Zugsuche` module.”
>
> Adjust the diagram: show the dependency on the opening book at the engine boundary rather than at the “Zugsuche” module.

**Count:** 🔴 0 · 🟡 2 · 🟢 0

### Section 6: Runtime View

Reviewed: [06-01-Move-Calculation.md](arc-doc/06-Runtime-View/06-01-Move-Calculation.md). The scenario is schematic and consistent with S5.

#### S06-01 Error path for asynchronous move calculation is missing

**Severity:** 🟡 Recommendation
**Location:** [06-01-Move-Calculation.md](arc-doc/06-Runtime-View/06-01-Move-Calculation.md)
**Criterion:** Error and exception scenarios

**Problem:** Only the success case is shown. The error path described in S8.5 (`onError` → `tellusererror` → continued operation) is missing.

**Suggested change:**
> Add the scenario “Error during move calculation”: An error occurs during the engine search and is reported to the XBoard protocol subsystem through `onError`. The subsystem sends a `tellusererror` message to the client. DokChess then remains available for further protocol commands.

#### S06-02 Search interruption by an immediate move is missing

**Severity:** 🟡 Recommendation
**Location:** [06-01-Move-Calculation.md](arc-doc/06-Runtime-View/06-01-Move-Calculation.md)
**Criterion:** Scenario selection; architecturally relevant interactions

**Problem:** The text emphasizes responsiveness during search, but the diagram shows no input received while a search is in progress.

**Suggested change:**
> Add the scenario “Force an immediate move during search”: While the engine is producing candidates, the client sends the corresponding XBoard command. The XBoard protocol subsystem terminates the current search, uses the best move found so far, executes it in the engine, and sends it to the client.

**Count:** 🔴 0 · 🟡 2 · 🟢 0

### Section 7: Deployment View

Reviewed: [07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md). The single-PC deployment is generally understandable.

#### S07-01 Motivation for the deployment structure is not explicit

**Severity:** 🟡 Recommendation
**Location:** [07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md), Section 7.1
**Criterion:** Motivation for the deployment structure

**Problem:** The connection to the technical constraints (Windows, standard notebook) remains implicit.

**Suggested change:**
> Deployment on a single Windows PC follows the technical constraints: DokChess is intended to be demonstrable on standard notebooks commonly available on the market and to support Windows desktop systems. Arena serves as an example frontend. Packaging the engine as a JAR with a startup script allows it to be launched through an XBoard-compatible frontend.

#### S07-02 Building-block mapping is only at the artifact level

**Severity:** 🟡 Recommendation
**Location:** [07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md), deployment diagram and paragraph “DokChess.jar contains ...”
**Criterion:** Map the building blocks in S5 to infrastructure elements

**Problem:** It is not explicit which subsystems run in the JAR or which building block communicates via stdin/stdout.

**Suggested change:**
> **Software-to-hardware mapping:** The XBoard protocol, game rules, and engine subsystems run as Java classes from *DokChess.jar* within the Java Runtime Environment. The XBoard protocol communicates with Arena via stdin/stdout. No opening book is connected in the illustrated installation.

#### S07-03 Performance goals lack an infrastructure reference

**Severity:** 🟡 Recommendation
**Location:** [07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md), “Software prerequisites on the PC”; [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md)
**Criterion:** Quality and performance characteristics of the infrastructure

**Problem:** E01/E02 require 5 and 10 seconds, respectively, but a reference configuration is missing.

**Suggested change:**
> Runtime scenarios E01 and E02 are target values for operation on a standard notebook commonly available on the market, running Windows with the reference configuration [CPU, RAM, Java version].

#### S07-04 Scope of the environments is unspecified

**Severity:** 🟢 Note
**Location:** [07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md), entire file
**Criterion:** Documentation of environments

**Problem:** It is not stated whether development/test environments differ.

**Suggested change:**
> This deployment view describes local use of DokChess with a Windows frontend. Separate development and test environments are outside the scope of this view.

#### S07-05 JAR contents are described imprecisely

**Severity:** 🟢 Note
**Location:** [07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md), paragraph “*DokChess.jar* contains ...”
**Criterion:** Technically precise explanation of artifacts

**Problem:** “Compiled Java source code” conflates source code and bytecode.

**Suggested change:**
> *DokChess.jar* contains the compiled Java classes for all modules and all required dependencies (an “uber-JAR”).

**Count:** 🔴 0 · 🟡 3 · 🟢 2

### Section 8: Cross-cutting Concepts

Reviewed: all seven files under [08-Cross-cutting-Concepts](arc-doc/08-Cross-cutting-Concepts/08-01-Dependencies.md). The material is logically structured, mostly concrete, and linked to the building-block view in several places.

#### S08-01 Inconsistency between the domain model and FEN

**Severity:** 🟡 Recommendation
**Location:** [08-02-Domain-Model.md](arc-doc/08-Cross-cutting-Concepts/08-02-Domain-Model.md), [08-07-Testability.md](arc-doc/08-Cross-cutting-Concepts/08-07-Testability.md)
**Criterion:** Conceptual consistency of the data model

**Problem:** The testability section describes FEN as a complete game state, including half-move and move numbers; the position model does not contain these counters. It is unclear whether an FEN round trip is lossless.

**Suggested change:**
> Either add the counters to the position model, or state: “DokChess only imports from FEN the position data used for move calculation. Half-move and move counters are not stored and are not returned losslessly by `toString()`.”

#### S08-02 Validity of opening moves remains unclear

**Severity:** 🟡 Recommendation
**Location:** [08-04-Validation.md](arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md)
**Criterion:** Validation; limits of the concept

**Problem:** The opening book does not validate its entries, so the engine could output an illegal move. No subsequent legality check is described.

**Suggested change:**
> “Before output, every move returned by the opening book is checked against the legal moves for the current position. If it is not among them, it is discarded and the engine calculates a move using search.”

#### S08-03 Error handling does not define recovery limits

**Severity:** 🟡 Recommendation
**Location:** [08-05-Error-Handling.md](arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md)
**Criterion:** Behavior after errors

**Problem:** The XBoard subsystem catches “all exceptions” and continues “normally,” without stating whether the game state remains consistent after unexpected errors.

**Suggested change:**
> “Expected, recoverable errors (e.g., an illegal move) leave the game state unchanged; DokChess continues the game. For unexpected errors, DokChess aborts the ongoing move calculation and reports the error through the XBoard protocol. It continues only if the game state is known to be consistent.”

#### S08-04 Building-block references are missing for validation and error handling

**Severity:** 🟢 Note
**Location:** [08-04-Validation.md](arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md), [08-05-Error-Handling.md](arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md)
**Criterion:** Links between building blocks and concepts

**Problem:** The named subsystems are not linked to S5.

**Suggested change:**
> In 8.4, link “game rules subsystem” and “opening subsystem” to `../05-Building-Block-View/05-03-Game-Rules.md` and `../05-Building-Block-View/05-05-Opening.md`, respectively; in 8.5, link “XBoard subsystem” and “engine subsystem” to `../05-Building-Block-View/05-02-XBoard-Protocol.md` and `../05-Building-Block-View/05-04-Engine.md`.

#### S08-05 Architecture decisions are not linked to Section 9

**Severity:** 🟢 Note
**Location:** [08-01-Dependencies.md](arc-doc/08-Cross-cutting-Concepts/08-01-Dependencies.md), [08-06-Logging.md](arc-doc/08-Cross-cutting-Concepts/08-06-Logging.md)
**Criterion:** Distinction between concepts and decisions

**Problem:** The decision not to use a DI framework or internal logging has no ADR in S9 (see KKE-01).

**Suggested change:**
> Add ADRs in S9 for the decision not to use a DI framework and the decision not to use internal logging/tracing, and reference them from 8.1 and 8.6, respectively.

**Count:** 🔴 0 · 🟡 3 · 🟢 2

### Section 9: Architecture Decisions

Reviewed: [09-01-Integration.md](arc-doc/09-Architecture-Decisions/09-01-Integration.md), [09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md). Both ADRs contain a title, status, context, decision, and consequences; alternatives and trade-offs are identified.

#### S09-01 Outdated basis for the protocol comparison

**Severity:** 🟡 Recommendation
**Location:** [09-01-Integration.md](arc-doc/09-Architecture-Decisions/09-01-Integration.md)
**Criterion:** Traceability of the decision context

**Problem:** The frontend comparison is marked “as of 2011,” while the decision is dated 10 March 2026. It is unclear whether the compatibility data was still valid at the time of the decision.

**Suggested change:**
> **Basis for the protocol comparison:** Frontend compatibility was checked on [date] using [versions].
>
> *If no current check is available:* “The table documents the historical state of the review in 2011 and does not demonstrate current frontend compatibility. The decision to use XBoard prioritizes cross-platform support through freely available frontends.”

#### S09-02 Runtime claim cannot be verified against the quality scenarios

**Severity:** 🟡 Recommendation
**Location:** [09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md)
**Criterion:** Justification of the trade-off

**Problem:** Approximately 30% more runtime is considered “within the limits,” without absolute measurements, a test environment, or a reference to E01/E02.

**Suggested change:**
> “In the prototype comparison for ‘mate in 3,’ the immutable version took [x] s and the mutable version [y] s on [hardware, Java version]. This met quality scenario [E01/E02] (at most [n] s). The relative runtime difference was approximately 30 percent.”

**Count:** 🔴 0 · 🟡 2 · 🟢 0

### Section 10: Quality Requirements

Reviewed: [10-01-Quality-Tree.md](arc-doc/10-Quality-Requirements/10-01-Quality-Tree.md), [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md). The quality tree is structured and maps scenarios to the goals in S1.2; measurability and repeatability are limited.

#### S10-01 Playing strength is not specified measurably

**Severity:** 🔴 Critical
**Location:** [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md), F02–F04; [01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md)
**Criterion:** Measurability of quality scenarios

**Problem:** F02–F04 describe individual tactical situations, but not measurable playing strength. “Weak player” is undefined, and the test scope and success rate are missing. Achievement of the quality goal cannot be assessed (see also KQS-01, S11-05, KRQ-04).

**Suggested change:**
> **F05:** DokChess plays 20 games each, with a fixed time control, against two versioned reference opponents (a weak opponent and an opponent at casual-player level). DokChess scores at least 70% of the possible points against the weak opponent and between 40% and 75% against the casual-player opponent. The reference opponents, versions, and configuration are documented.

*Check the thresholds against the desired playing strength before adopting them.*

#### S10-02 Performance values are not bounded reproducibly

**Severity:** 🟡 Recommendation
**Location:** [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md), E01–E02
**Criterion:** Repeatable performance measurements

**Problem:** Time limits are given without reference hardware, engine configuration, or a representative set of positions.

**Suggested change:**
> “Response times are measured on a documented reference platform with a fixed engine configuration, using a documented set of representative positions.”

#### S10-03 Analyzability scenarios contain vague criteria

**Severity:** 🟡 Recommendation
**Location:** [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md), W01–W03
**Criterion:** Specificity and measurability

**Problem:** W01’s “become clear” is not observable; W02’s “immediately” and W03’s “without detours” cannot be tested (see also KQS-03).

**Suggested change:**
> W01: “After no more than 15 minutes, the test participant can correctly name the key building blocks and explain how they interact, using the documentation.”
> W02: “An architect finds a concrete example for a randomly selected arc42 chapter in the documentation within two minutes, without assistance.”
> W03: Define a test criterion for finding the source code and mapping it to the module (e.g., “within five minutes”).

#### S10-04 Effort for protocol and strategy extensions remains unspecified

**Severity:** 🟡 Recommendation
**Location:** [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md), W04, P01
**Criterion:** Change scenarios with an effort metric

**Problem:** Only W05 limits the effort; W04 and P01 are purely qualitative.

**Suggested change:**
> Add to W04/P01: “An experienced Java developer can implement and integrate the change within no more than two working days; existing classes remain unchanged.”

#### S10-05 Error handling is not specified sufficiently

**Severity:** 🟡 Recommendation
**Location:** [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md), Z01–Z02
**Criterion:** Concrete acceptance criteria for error scenarios

**Problem:** “Continue without errors” and “ends the game” leave unclear how rejection is indicated and what state is guaranteed.

**Suggested change:**
> Z01: “The engine rejects the move with a documented error message, leaves the game state unchanged, and subsequently accepts a legal move.”
> Z02: “The engine rejects the position with a documented error message, does not start a search, and ends the game.”

**Count:** 🔴 1 · 🟡 4 · 🟢 0

### Section 11: Risks and Technical Debt

Reviewed: [11-01-Frontend.md](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md), [11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md), [11-03-Playing-Strength.md](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md)

#### S11-01 Risks are not prioritized

**Severity:** 🟡 Recommendation
**Location:** all three S11 files
**Criterion:** Order risks by priority

**Problem:** No priority, likelihood, or impact is specified.

**Suggested change:**
> For each risk, add priority, likelihood, impact, owner, and an early indicator; sort entries by priority (= likelihood × impact).

#### S11-02 Frontend risk no longer reflects the documented architecture

**Severity:** 🟡 Recommendation
**Location:** [11-01-Frontend.md](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md)
**Criterion:** Currency of the risks

**Problem:** The entry claims that protocol knowledge is missing, although XBoard has been selected (ADR 9.1) and implemented.

**Suggested change:**
> “The basic integration has been addressed by implementing the XBoard protocol. Remaining risks concern compatibility with specific frontends and protocol variants; we assess them against a defined list of supported frontends and documented integration tests.”

#### S11-03 Schedule risk refers to expired dates

**Severity:** 🟡 Recommendation
**Location:** [11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md)
**Criterion:** Current overall risk analysis

**Problem:** The triggers are dates from 2011/2012; the current status is missing.

**Suggested change:**
> “The original target dates (March 2011, May 2011, February 2012) have passed. Mark the entry as historical; reassess the effort based on the current project status and the next binding milestone.”

#### S11-04 Omitted draw rules conflict with the completeness goal

**Severity:** 🟡 Recommendation
**Location:** [11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md), [05-03-Game-Rules.md](arc-doc/05-Building-Block-View/05-03-Game-Rules.md)
**Criterion:** Document the effects of known problems

**Problem:** The 50-move rule and threefold repetition are missing, reportedly without affecting correctness—a contradiction of the requirement for complete FIDE rules (escalated in KRQ-03).

**Suggested change:**
> “The missing 50-move rule and threefold repetition currently prevent complete implementation of the FIDE rules and can lead to incorrect game results. We mark this as technical debt, set a priority and target date for implementation, and add tests for both draw conditions.”

#### S11-05 No verifiable measure for playing strength

**Severity:** 🟡 Recommendation
**Location:** [11-03-Playing-Strength.md](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md)
**Criterion:** Concrete, actionable measures

**Problem:** It is unclear when playing strength is inadequate; the measure defines no acceptance threshold.

**Suggested change:**
> “Before evaluation, we define measurable acceptance criteria: a specified test set with expected results, minimum performance against reference opponents (see F05), and the response times in E01/E02. We record the deviations that trigger corrective action.”

#### S11-06 Documented input and data risks are missing from the risk overview

**Severity:** 🟡 Recommendation
**Location:** S11 overall; [08-04-Validation.md](arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md)
**Criterion:** Risks from external interfaces and data

**Problem:** S8.4 documents runtime errors caused by illegal positions and invalid moves from faulty opening books; S11 does not list these risks.

**Suggested change:**
> **Risk: Invalid input or opening data disrupts gameplay.** Illegal positions can cause runtime errors; faulty opening data can produce invalid moves. We validate positions when they are initialized, check every book move against the legal moves, and add corresponding tests.

**Count:** 🔴 0 · 🟡 6 · 🟢 0

### Section 12: Glossary

Reviewed: [12-01-Introduction.md](arc-doc/12-Glossary/12-01-Introduction.md), [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md). Presented in tables and mostly alphabetized; terminology is imprecise in places.

#### S12-01 Column heading does not match the required format

**Severity:** 🟢 Note
**Location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L3)

**Problem:** The second column is titled “Explanation” instead of “Definition.”

**Suggested change:**
> `| Term | Definition |`

#### S12-02 Key terms from the domain model are missing

**Severity:** 🟡 Recommendation
**Location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md); [08-02-Domain-Model.md](arc-doc/08-Cross-cutting-Concepts/08-02-Domain-Model.md#L17)

**Problem:** `Zug` and `Stellung` are missing from the glossary.

**Suggested change:**
> `| Position | Current game situation, including the pieces on the board, the player to move, and the applicable castling and en passant rights. |`
> `| Move | A player's action that moves a piece from a starting square to a destination square; special moves such as castling and promotion follow the relevant chess rules. |`

#### S12-03 The 50-move rule is described ambiguously

**Severity:** 🟡 Recommendation
**Location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L5)

**Problem:** “For 50 moves” does not clarify whether individual plies or full moves are meant.

**Suggested change:**
> `| 50-move rule | A rule under which a player may claim a draw if neither a pawn has been moved nor a piece captured in the last 50 moves by each player. |`

#### S12-04 The time limit for an en passant capture is missing

**Severity:** 🟡 Recommendation
**Location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L10)

**Problem:** The capture must be made on the immediately following move, but this is not stated.

**Suggested change:**
> `| en passant | A special pawn capture: if a pawn advances two squares from its starting position and passes a square on which an opposing pawn could have captured it, that opposing pawn may capture it on the immediately following move as though it had advanced only one square. |`

#### S12-05 FEN is defined too narrowly as a position representation

**Severity:** 🟡 Recommendation
**Location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L12)

**Problem:** FEN encodes six fields, not just the piece placement (see S8.7).

**Suggested change:**
> `| FEN | Forsyth–Edwards Notation: a standardized text format for describing a chess position. It encodes piece placement, the player to move, castling rights, the en passant target square, and the half-move and move counters. |`

#### S12-06 “Hanging a piece” is defined too narrowly

**Severity:** 🟡 Recommendation
**Location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L7)

**Problem:** The definition is limited to moving onto an attacked square.

**Suggested change:**
> `| Hanging a piece | To hang a piece is to expose it with a move so that the opponent can capture it without giving adequate compensation. |`

#### S12-07 The endgame is defined imprecisely

**Severity:** 🟡 Recommendation
**Location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L8)

**Problem:** The definition says “few piece types” rather than a reduced number of pieces.

**Suggested change:**
> `| Endgame | Phase of a chess game that typically begins after many pieces have been exchanged, when only a few pieces remain on the board. There is no fixed boundary between the middlegame and endgame. |`

#### S12-08 Minimax does not state its assumption of optimal opponent moves

**Severity:** 🟡 Recommendation
**Location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L17)

**Problem:** The selection principle and limited search depth are not specified.

**Suggested change:**
> `| Minimax algorithm | A search algorithm that selects the move with the best expected outcome, assuming that both players choose their best move. DokChess searches the game tree to a fixed depth and evaluates the resulting positions. |`

#### S12-09 Alpha-beta search is described vaguely as an improvement

**Severity:** 🟡 Recommendation
**Location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L6)

**Problem:** “Significant improvement” is nonspecific.

**Suggested change:**
> `| Alpha-beta search | A method for accelerating the Minimax algorithm. It prunes search branches that can no longer affect the result and produces the same result as Minimax at the same search depth. |`

#### S12-10 The definition of a skewer does not precisely describe the tactic

**Severity:** 🟡 Recommendation
**Location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L23)

**Problem:** The relative value of the pieces is not stated.

**Suggested change:**
> `| Skewer | A tactical motif in which a more valuable opposing piece is attacked, with a less valuable piece behind it on the same file, rank, or diagonal. If the front piece moves out of attack, the piece behind it can be captured. |`

#### S12-11 Threefold repetition does not specify what counts as the same position

**Severity:** 🟡 Recommendation
**Location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L25)

**Problem:** The player to move and castling and en passant rights are not specified as conditions.

**Suggested change:**
> `| Threefold repetition | A rule under which a player may claim a draw when the same position occurs for at least the third time. The same player must be to move, with the same available moves, including castling rights and en passant availability. |`

#### S12-12 Chess960 entry is grammatically incorrect and imprecise

**Severity:** 🟢 Note
**Location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L22)

**Suggested change:**
> `| Chess960 | A chess variant in which the starting position of the pieces is randomly selected from 960 permitted arrangements. Also known as Fischer Random Chess. |`

#### S12-13 Important architecture terms are missing from the glossary

**Severity:** 🟢 Note
**Location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md); [05-05-Opening.md](arc-doc/05-Building-Block-View/05-05-Opening.md), [05-07-Move-Search.md](arc-doc/05-Building-Block-View/05-07-Move-Search.md), [05-08-Position-Evaluation.md](arc-doc/05-Building-Block-View/05-08-Position-Evaluation.md)

**Suggested change:**
> `| Opening book | A collection of stored opening positions and associated moves from which an engine can retrieve known moves. |`
> `| Position evaluation | A function that assigns a numerical value to a chess position from a player's perspective. |`
> `| Move search | A method that examines possible move sequences and selects a move based on position evaluations. |`

**Count:** 🔴 0 · 🟡 10 · 🟢 3

## Cross-section Conflicts

| Conflict dimension | Status | Findings |
|---|---|---|
| Quality thread (S1 ↔ S4 ↔ S10) | 🟡 | Playing strength is not demonstrated; Z01/Z02 lack a goal/strategy; W02 is not testable; concurrency is ambiguous. |
| Strategy ↔ decisions (S4 ↔ S9) | 🟡 | Reactive move calculation and search strategy lack ADRs; scope of immutability differs. |
| Constraint compliance (S2 ↔ S4/S8/S9) | 🟡 | Some ADRs are in English, contrary to the German documentation convention. |
| Context ↔ building blocks (S3 ↔ S5) | 🟡 | Draw offers are inconsistent; the engine-to-engine case is not clearly mapped to an interface. |
| View consistency (S5 ↔ S6 ↔ S7) | 🟢 | No conflicts; building blocks are consistent across all three views. |
| Concepts ↔ decisions (S8 ↔ S9) | 🟡 | DI wiring lacks an ADR; ADR 9.2 does not cover immutability of the entire domain model. |
| Risks ↔ quality (S11 ↔ S1/S10) | 🔴 | Omitted FIDE rules conflict with S1; risks to analyzability and modifiability are missing. |

### 1. Quality Thread (S1 ↔ S4 ↔ S10)

| Quality goal (S1.2) | Strategy approaches (S4) | Scenarios (S10) | Status |
|---|---|---|---|
| Accessible example (analyzability) | arc42 structure, domain model, German names, Javadoc | W01–W03 | ⚠️ W02 not measurable |
| Welcoming experimentation platform (modifiability) | Interfaces, immutable objects, DI, tests | W04–W05, P01 | ✅ |
| Use existing frontends (interoperability) | XBoard, replaceable protocol component | K01, P01 | ✅ |
| Acceptable playing strength | Opening book, Minimax, evaluation, alpha-beta | F02–F04 | ⚠️ Individual tactics only |
| Fast responses (efficiency) | Reactive integration, alpha-beta, timing tests | E01–E02 | ✅ |

#### [KQS-01] Scenarios do not demonstrate the intended playing strength

**Conflict type:** K5 · **Severity:** 🟡 Warning · **Sections:** S1, S4, S10
**Locations:** [01-01-Requirements-Overview.md](arc-doc/01-Introduction-and-Goals/01-01-Requirements-Overview.md), [01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md), [04-03-Game-Strategy.md](arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md), [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md) (F02–F04)

**Description:** F02–F04 test winning a piece, a knight fork, and mate in two, but not “reliably defeating weak opponents” or “challenging casual players.” S4.3 nevertheless claims that the scenarios demonstrate playing strength.

**Suggested resolution:** Add scenario F05 as proposed in S10-01 and reference it in S4.3 instead of inferring playing strength solely from individual tactical scenarios.

#### [KQS-02] Reliability scenarios lack a goal and strategy in the quality thread

**Conflict type:** K4 · **Severity:** 🟡 Warning · **Sections:** S1, S4, S10
**Locations:** [01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md), [04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md), [04-02-Top-Level-Decomposition.md](arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md), [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md) (Z01–Z02)

**Description:** Z01/Z02 are assigned to fault tolerance in the quality tree, but have neither a goal in S1.2 nor a strategic response in S4.

**Suggested resolution:** Either add to S1.2: “**Controlled error handling:** Illegal moves and positions are detected and handled so that no inconsistent game state arises.” And in S4: “Move inputs are checked for legality before being accepted into the game state. Illegal moves are rejected; illegal starting positions lead to a controlled termination of the game.” — or mark Z01/Z02 in the quality tree as lower-priority quality requirements outside the top goals.

#### [KQS-03] “Immediately” makes W02 unverifiable

**Conflict type:** K5 · **Severity:** 🟡 Warning · **Sections:** S1, S4, S10
**Locations:** [01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md), [04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md), [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md) (W02)

**Description:** For the highest-priority goal of analyzability, W02 has no time limit; the effectiveness of the documentation strategy cannot be evaluated.

**Suggested resolution:**
> **W02:** An architect randomly selects one of the twelve arc42 chapters and finds a concrete example of it in the documentation within two minutes, without assistance.

#### [KQS-04] Status of concurrent move calculation remains ambiguous

**Conflict type:** K2 · **Severity:** 🟡 Warning · **Sections:** S4, S10
**Locations:** [04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md), [04-03-Game-Strategy.md](arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md), [04-04-Integration.md](arc-doc/04-Solution-Strategy/04-04-Integration.md), [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md) (E01–E02)

**Description:** S4.1 mentions concurrent calculation, while S4.3 describes a non-concurrent basic search; it is unclear which variant satisfies E01/E02.

**Suggested resolution:**
> “The reactive integration keeps the command interface responsive during move calculation and reports better intermediate moves as events. The basic Minimax search itself is sequential. A parallel Minimax variant is included as a replaceable example; it is not a prerequisite for the responsiveness of the interface.”

**Count:** 🔴 0 · 🟡 4 · 🟢 0

### 2. Strategy ↔ Decisions (S4 ↔ S9)

| Strategic decision (S4) | Decision (S9) | Status |
|---|---|---|
| XBoard as protocol, alternative protocols can be added | ADR 9.1 | ✅ |
| Immutable position | ADR 9.2 | ✅ (scope: see KSD-03) |
| Minimax, material evaluation, alpha-beta, parallel Minimax | — | 🔲 KSD-02 |
| Reactive move calculation with events | — | 🔲 KSD-01 |
| Polyglot opening book | — | no independent conflict |

#### [KSD-01] Reactive move calculation lacks a documented architecture decision

**Conflict type:** K4 · **Severity:** 🟡 Warning · **Sections:** S4, S9
**Locations:** [04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md) (efficiency row), [04-04-Integration.md](arc-doc/04-Solution-Strategy/04-04-Integration.md)

**Description:** S4 describes a specific architectural approach (Reactive Extensions), but S9 documents neither the choice nor alternatives.

**Suggested resolution:** Add ADR “9.3 Reactive Move Calculation” and reference it from S4.4:
> **Decision:** DokChess calculates moves reactively. The engine remains responsive during move calculation; newly found better moves are emitted as events.
> Record alternatives (e.g., synchronous calls, threads with callbacks) and their effects on cancellation, response behavior, and testability.

#### [KSD-02] Search strategy and evaluation approach lack a documented ADR

**Conflict type:** K4 · **Severity:** 🟡 Warning · **Sections:** S4, S9
**Locations:** [04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md), [04-03-Game-Strategy.md](arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md)

**Description:** The central trade-off between playing strength, efficiency, and concurrency is outside the decision documentation.

**Suggested resolution:** Add ADR “9.4 Search Strategy” and reference it from S4.3:
> **Decision:** The basic engine uses Minimax with a fixed search depth and material-based position evaluation. Alpha-beta search and parallel Minimax are considered variants for improving efficiency and playing strength, respectively.

#### [KSD-03] Scope of immutability does not align

**Conflict type:** K4 · **Severity:** 🟢 Note · **Sections:** S4, S9
**Locations:** [04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md), [04-02-Top-Level-Decomposition.md](arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md), [09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md)

**Description:** S4 refers to immutability of all domain classes, while ADR 9.2 decides only on `Stellung` (see KKE-02).

**Suggested resolution:** Expand the scope in ADR 9.2 or clarify S4.2: “The `Stellung` class is immutable (see Decision 9.2). Immutability for other domain classes is specified separately.”

**Count:** 🔴 0 · 🟡 2 · 🟢 1

### 3. Constraint Compliance (S2 ↔ S4/S8/S9)

| Constraint (S2) | S4 | S8 | S9 | Status |
|---|---|---|---|---|
| Standard laptop | ✅ | ✅ | ✅ | Satisfied |
| Windows desktop | ✅ | ✅ | ✅ | Satisfied |
| Java | ✅ | ✅ | ✅ | Satisfied |
| Free third-party software | — | ✅ | ✅ | No conflict |
| JUnit tests | ✅ | ✅ | — | Satisfied |
| German arc42 terminology | ✅ | ✅ | ⚠️ | Deviation (KCC-01) |
| German identifiers | ✅ | ✅ | ✅ | No conflict |
| Open chess formats | ✅ | ✅ | ✅ | Satisfied |
| Team, schedule, Gradle, VCS, GPLv3 | — | — | — | Not addressed (no violation) |

#### [KCC-01] ADRs are not consistently documented in German

**Conflict type:** K3 – Convention violation · **Severity:** 🟡 Warning · **Sections:** S2, S9
**Locations:** [02-03-Conventions.md](arc-doc/02-Constraints/02-03-Conventions.md#L7); [09-01-Integration.md](arc-doc/09-Architecture-Decisions/09-01-Integration.md#L7) (“Context”), [line 46](arc-doc/09-Architecture-Decisions/09-01-Integration.md#L46) (“Decision”), [line 54](arc-doc/09-Architecture-Decisions/09-01-Integration.md#L54) (“Consequences”); [09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md#L7)

**Description:** S2 mandates German arc42 terminology; the ADRs use English headings, and 09-01 also contains English prose.

**Suggested resolution:** Change `Context` → `Kontext`, `Decision` → `Entscheidung`, and `Consequences` → `Konsequenzen` in both ADRs; translate the English prose in 09-01, for example:
> A key requirement is that DokChess work with existing chess frontends. The communication protocol used determines which frontends the engine is compatible with and how easily it can be adapted to future chess software.

**Count:** 🔴 0 · 🟡 1 · 🟢 0

### 4. Context ↔ Building Blocks (S3 ↔ S5)

| External partner | S3 | S5 | Status |
|---|---|---|---|
| Human opponent via XBoard client | Moves and draw offers | XBoard protocol with client | ⚠️ Draw offers unsupported |
| Computer opponent / other engine | Same exchange | Only “client,” GUI as example | ⚠️ Mapping unclear |
| Polyglot Opening Book | Optional, read-only | Opening subsystem | ✅ |
| Endgame database | Not implemented | No building block | ✅ |

#### [KKB-01] Draw offers included in the context but unsupported by the protocol

**Conflict type:** K4 – Data-flow inconsistency · **Severity:** 🟡 Warning · **Sections:** S3, S5
**Locations:** [03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L13), [05-02-XBoard-Protocol.md](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md#L42)

**Description:** The scope of the business-level exchange and protocol support do not match; this affects both human and computer opponents.

**Suggested resolution:** Clarify S3: “DokChess exchanges moves with the opponent in particular. Draw offers are not supported in the current implementation.” — or, if required, remove the limitation in S5.2 and implement/document draw offers.

#### [KKB-02] Interface for the engine-to-engine case is not clearly mapped

**Conflict type:** K1 · **Severity:** 🟡 Warning · **Sections:** S3, S5
**Locations:** [03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L17), [03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md#L9), [05-01-Level-1.md](arc-doc/05-Building-Block-View/05-01-Level-1.md#L15), [05-02-XBoard-Protocol.md](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md#L7)

**Description:** S3 names another engine as an opponent; S5 mentions only a “client,” with a GUI as an example.

**Suggested resolution:** Add to S5.2:
> In addition to a graphical interface, the XBoard client can also act as an intermediary to another XBoard-compatible engine. In this case, the XBoard protocol handles message exchange with the opposing engine through the frontend.

**Count:** 🔴 0 · 🟡 2 · 🟢 0

### 5. View Consistency (S5 ↔ S6 ↔ S7)

| Building block | S5 | S6 | S7 | Status |
|---|---|---|---|---|
| XBoard protocol | Subsystem | Validates, requests a move, outputs it | In `DokChess.jar` | ✅ |
| Game rules | Subsystem | Validates, provides candidates | In `DokChess.jar` | ✅ |
| Engine | Stateful subsystem | Calculates and executes a move | In `DokChess.jar` | ✅ |
| Opening | Optional | Queried first; no hit in the example | Deployment without library | ✅ |
| Search | Level-2 building block | Aggregated in the engine | In `DokChess.jar` | ✅ |
| Position evaluation | Level-2 building block | Aggregated in the engine | In `DokChess.jar` | ✅ |

No conflicts found. The embedded diagrams were not evaluated; the statements are based on the Markdown text.

**Count:** 🔴 0 · 🟡 0 · 🟢 0

### 6. Concepts ↔ Decisions (S8 ↔ S9)

| Element | Section | Mapping |
|---|---|---|
| Dependencies / DI | S8.1 | ⚠️ Contains a decision without an ADR |
| Domain model / immutability | S8.2 | ⚠️ Goes beyond ADR 9.2 |
| User interface, validation, error handling, logging, testability | S8.3–S8.7 | ✅ |
| Frontend integration | S9.1 | ✅ |
| Immutability of `Stellung` | S9.2 | ✅ (limited scope) |

#### [KKE-01] DI wiring is described as a concept but not documented as a decision

**Conflict type:** K2/K4 · **Severity:** 🟡 Warning · **Sections:** S8.1, S9
**Locations:** [08-01-Dependencies.md](arc-doc/08-Cross-cutting-Concepts/08-01-Dependencies.md#L8), [line 12](arc-doc/08-Cross-cutting-Concepts/08-01-Dependencies.md#L12), [line 15](arc-doc/08-Cross-cutting-Concepts/08-01-Dependencies.md#L15)

**Description:** Setter injection and the decision not to use a DI framework are concrete architectural decisions without an ADR.

**Suggested resolution:** Add an ADR:
> **Decision:** DokChess injects dependencies through Java interfaces and setter methods. A DI framework and annotation-driven configuration are not used. Wiring is done in the glue code (main class) and in tests.
> **Rationale:** The modules remain independent of any specific DI framework; extenders can use their own frameworks.
> **Consequences:** Wiring must be maintained explicitly at composition points.

#### [KKE-02] Immutability of the entire domain model is not covered by ADR 9.2

**Conflict type:** K4 · **Severity:** 🟡 Warning · **Sections:** S8.2, S9.2
**Locations:** [08-02-Domain-Model.md](arc-doc/08-Cross-cutting-Concepts/08-02-Domain-Model.md#L19), [line 34](arc-doc/08-Cross-cutting-Concepts/08-02-Domain-Model.md#L34), [09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md#L9), [line 44](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md#L44)

**Description:** S8.2 declares all domain objects immutable; ADR 9.2 makes a decision only about `Stellung`.

**Suggested resolution:** Add to ADR 9.2:
> **Scope:** The decision to use immutable objects applies to all domain-model classes, including `Figur`, `Feld`, `Zug`, and `Stellung`.

Alternatively, clarify S8.2: “The `Figur` class is immutable. The immutability defined in Decision 9.2 applies to `Stellung`.”

**Count:** 🔴 0 · 🟡 2 · 🟢 0

### 7. Risks ↔ Quality (S11 ↔ S1/S10)

| Quality goal (S1.2) | Threatening risks (S11) | Status |
|---|---|---|
| Analyzability | None | ⚠️ Gap (KRQ-01) |
| Modifiability | General effort only | ⚠️ Gap (KRQ-02) |
| Interoperability | 11.1 Frontend integration | ✅ |
| Playing strength | 11.3; 11.2 omits FIDE rules | ❌ Contradiction (KRQ-03) |
| Efficiency | 11.3 waiting times | ⚠️ Partial (KRQ-04) |

#### [KRQ-01] Risks to accessibility as an architecture example are missing

**Conflict type:** K1 · **Severity:** 🟡 Warning · **Sections:** S1, S10, S11
**Locations:** [01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md#L9), [01-03-Stakeholders.md](arc-doc/01-Introduction-and-Goals/01-03-Stakeholders.md#L5), [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L12), [11-03-Playing-Strength.md](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md#L5)

**Description:** The highest-priority goal has no associated risk or countermeasure in S11.

**Suggested resolution:** Add to S11:
> “Insufficient comprehensibility or findability of the architecture and its documentation threatens the value of DokChess as an illustrative example (W01–W03). To mitigate this risk, we assess comprehensibility in architecture walkthroughs with people from the target groups and revise areas where the design, documentation, and implementation cannot be understood without assistance.”

#### [KRQ-02] Risks to modifiability are not specified

**Conflict type:** K1 · **Severity:** 🟡 Warning · **Sections:** S1, S10, S11
**Locations:** [01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md#L10), [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L15), [11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md#L3), [11-01-Frontend.md](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md#L3)

**Description:** W04, W05, and P01 promise extensibility; the risk of excessive coupling has not been considered.

**Suggested resolution:** Add to S11:
> “Excessive coupling between game rules, position representation, evaluation strategy, and protocol can prevent the extensibility required by W04, W05, and P01. To mitigate this risk, we will prototype replacing an evaluation strategy and integrating an additional protocol without changing existing code early on, and record the effort required to replace the position representation for W05.”

#### [KRQ-03] Planned exceptions contradict complete FIDE rule implementation

**Conflict type:** K3 – Counterproductive measure · **Severity:** 🔴 Critical · **Sections:** S1, S10, S11
**Locations:** [01-01-Requirements-Overview.md](arc-doc/01-Introduction-and-Goals/01-01-Requirements-Overview.md#L14), [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L18) (F01), [11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md#L21)

**Description:** As a risk mitigation measure, the 50-move rule and threefold repetition are to be omitted — directly contradicting the commitment to complete FIDE rule implementation. The claim that this has “no consequences for correctness” is inaccurate, since both rules affect game endings.

**Suggested resolution:** Replace the text in S11.2 with:
> “The 50-move rule and threefold repetition will be implemented as part of the complete rule implementation and covered by rule tests. We will plan dedicated implementation and testing tasks for them.”

If they remain excluded: change S1.1 to “Implementation of FIDE chess rules except for the 50-move rule and threefold repetition” and narrow F01 accordingly.

#### [KRQ-04] Measures do not ensure playing strength and response time against clear criteria

**Conflict type:** K2 · **Severity:** 🟡 Warning · **Sections:** S1, S10, S11
**Locations:** [01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md#L12), [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L19), [11-03-Playing-Strength.md](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md#L9)

**Description:** The measure (chess problems as tests) defines neither an overall measure of playing strength nor a check of the response times in E01/E02.

**Suggested resolution:** Add the following measure to S11.3:
> “We define a reproducible playing-strength benchmark with specified reference opponents, time controls, and a minimum success rate. In addition, automated tests check the response times in E01 and E02 on a specified reference environment. Deviations are assessed before a live demonstration.”

#### [KRQ-05] Invalid starting positions are not considered as a distinct risk

**Conflict type:** K4 · **Severity:** 🟡 Warning · **Sections:** S10, S11
**Locations:** [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L25) (Z02), [11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md#L3), [11-01-Frontend.md](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md#L3)

**Description:** Z02 requires detecting illegal starting positions; S11 does not consider this risk at the system boundary (see S11-06).

**Suggested resolution:** Add to S11:
> “An illegal starting position may go undetected when received from the frontend and lead to incorrect gameplay. We validate starting positions before the game begins and add tests for invalid positions that cause the game to terminate in a controlled manner (Z02).”

**Count:** 🔴 1 · 🟡 4 · 🟢 0

## Conflict Map

| Section | Involved in conflicts |
|---|---|
| S10 — Quality Requirements | 9 |
| S1 — Introduction/Goals | 7 |
| S4 — Solution Strategy | 7 |
| S9 — Decisions | 6 |
| S11 — Risks | 5 |
| S3 — Context and Scope | 2 |
| S5 — Building Block View | 2 |
| S8 — Concepts | 2 |
| S2 — Constraints | 1 |

## Summary

| Category | Count |
|---|---|
| 🔴 Critical findings | 2 |
| 🟡 Warnings / recommendations | 63 |
| 🟢 Notes | 10 |

Of these, section reviews: 🔴 1 · 🟡 48 · 🟢 9 (58 findings); conflict analysis: 🔴 1 · 🟡 15 · 🟢 1 (17 findings). Total: 75 findings.

### Recommendations

1. **Clarify FIDE rule scope (🔴 KRQ-03, S11-04):** Either implement and test the 50-move rule and threefold repetition, or explicitly narrow the promise in S1.1 and F01; remove the claim in S11.2 that this has “no consequences for correctness.”
2. **Make playing strength measurable (🔴 S10-01, KQS-01, S11-05, KRQ-04):** Add scenario F05 with reference opponents and a success rate, and align S4.3 and the measure in S11.3 with it.
3. **Add missing ADRs (KSD-01, KSD-02, KKE-01, S08-05):** Document reactive move calculation, search strategy, and DI wiring as ADRs in S9; clarify the scope of immutability in ADR 9.2 (KSD-03, KKE-02).
4. **Align interfaces between S3 and S5 (S03-03, S05-01, KKB-01, KKB-02, S03-04):** Describe draw offers, the engine-to-engine case, and the endgame database consistently.
5. **Clarify concurrency (S04-02, KQS-04):** Clearly distinguish reactive integration from sequential or parallel search in S4.
6. **Define measurement conditions for quality scenarios (S10-02 through S10-05, KQS-03, S07-03, S09-02):** Add the reference environment, time limits, and observable postconditions.
7. **Update the risk register (S11-01 through S11-03, S11-06, KRQ-01, KRQ-02, KRQ-05):** Prioritize risks, mark historical risks as resolved, and add risks related to analyzability, modifiability, and invalid input.
8. **Strengthen validation and error handling (S08-02, S08-03, S06-01, S06-02, KQS-02):** Add legality checks for opening moves, recovery limits, and error/interruption scenarios in S6.
9. **Clarify constraints (S02-01 through S02-07):** Specify hardware, Windows/Java versions, licenses, formats, consequences, and degrees of freedom.
10. **Standardize ADR language and the glossary (KCC-01, S12-01 through S12-13):** Translate ADR headings into German, add missing terms, and correct imprecise definitions.
