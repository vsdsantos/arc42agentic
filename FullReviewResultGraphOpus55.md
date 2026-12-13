# arc42 Documentation Review

**Documentation:** [arc-doc/](arc-doc/) (DokChess, layout: Multi-Folder, Sections 0–12)
**Review mode:** Full review
**Analysis mode:** GRAPH MODE
**Knowledge graph:** [.arc42-graph_demo_results/FullReviewRunOpus55/arc-doc.graphml](.arc42-graph_demo_results/FullReviewRunOpus55/arc-doc.graphml) with manifest [.arc42-graph_demo_results/FullReviewRunOpus55/arc-doc.manifest.json](.arc42-graph_demo_results/FullReviewRunOpus55/arc-doc.manifest.json). The graph was rebuilt because none existed previously. It contains 164 nodes and 614 edges, including 13 section and 7 conflict-dimension communities. `build_graph.py` completed with 0 errors, 0 warnings, and 12 notices. The notices concern nodes without a semantic edge, e.g. stakeholders.
**Diagrams evaluated during graph construction:** Quality tree (10.1), context diagrams (3.1/3.2), building-block views levels 1 and 2 (5.1/5.6), sequence diagram (6.1), deployment diagram (7.1), overview image (4.1)

## Executive Summary

| Section | Status | Findings |
|---------|--------|---------|
| 1. Introduction and Goals | 🟡 | Several points are unclear: the FIDE requirement has no reference, and the playing-strength goal is not operationalized. Players and demo operators are missing from the stakeholder list, and decision-making responsibility is undefined. |
| 2. Constraints | 🟡 | The hardware and Java/platform baselines are unspecified, and licensing implications are unclear. Historical and current constraints are mixed together; coding conventions and format standards are not specified. |
| 3. Context and Scope | 🔴 | Draw offers and support for “any XBoard frontend” are promised even though section 5.2 excludes them. Data flows, computer opponents, and the status of endgame-database integration are unclear. |
| 4. Solution Strategy | 🟡 | The playing-strength goal has a different name (“Attractive Playing Strength (Attractiveness)”). The efficiency-versus-understandability trade-off is not explained in the overview, and an organizational strategy is missing. |
| 5. Building-Block View | 🟡 | The protocol scope conflicts with section 3.1. The rationale for decomposition is missing at levels 1 and 2, and the transition from the Engine to Search is implicit. |
| 6. Runtime View | 🟡 | Only the success scenario is covered. Cancellation, error, and opening-book-hit paths are missing, while move search and position evaluation remain implicit. |
| 7. Deployment View | 🟡 | The rationale is missing, and environments and the hardware profile are not described. The startup requirements (`javaw.exe`, relative path) are problematic, and the book-file variant is missing. |
| 8. Cross-cutting Concepts | 🟡 | Rules for concurrency and recovery after errors are missing. The protocol channel is not protected from diagnostic output, and asynchronous test contracts are not described. |
| 9. Architecture Decisions | 🟡 | ADR 9.1 relies on the 2011 state of the art but was accepted in 2026. The 30% measurement in ADR 9.2 is not reproducible, and future plans for parallelization are mixed with its current state. |
| 10. Quality Requirements | 🔴 | The scopes of E01 and E02 are contradictory or unclear, and measurement conditions are missing. The playing-strength goal is supported only by isolated tactical scenarios. Several scenarios lack measurable criteria. |
| 11. Risks and Technical Debt | 🔴 | The correctness risk caused by missing validation is not recorded, and omitting the draw rules is downplayed as having “no consequences for correctness.” Assessment and current status are missing. |
| 12. Glossary | 🟡 | Homonyms (Engine, Opening, XBoard) are not distinguished. Position, Move, Bitboard, Material, and UCI are missing. Several rule definitions are imprecise, and there are editorial errors. |

## Section Reviews

### Section 1: Introduction and Goals

*Review scope: 17 nodes in community `c-s01`, plus scenario and reference edges. All three subsections are present. All five quality goals have explicitly assigned scenarios, and the reference to section 10 is valid.*

#### [S01-01] FIDE requirement lacks a binding reference

**Severity:** 🟡 Recommendation
**File:** [arc-doc/01-Introduction-and-Goals/01-01-Requirements-Overview.md](arc-doc/01-Introduction-and-Goals/01-01-Requirements-Overview.md#L14)
**Criterion:** 1.1 – Referencing and clearly describing essential requirements
**Quotation:** “Complete implementation of the FIDE chess rules”

**Finding:** Neither a rules edition nor a requirements document is referenced. “Complete” leaves unclear which game rules are the Engine's responsibility and which tournament rules belong to the frontend.

**Suggested change:** Add after the feature list:
> **Requirements reference and open scope:** The authoritative external reference is the FIDE Laws of Chess in the FIDE Handbook (https://handbook.fide.com/). The rules edition binding on DokChess and the boundary between the Engine, frontend, and tournament organizers still need to be defined. Until then, “complete implementation” should be understood as a goal, not as a verified statement of compliance.

#### [S01-02] General playing strength is not sufficiently operationalized

**Severity:** 🟡 Recommendation
**File:** [arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md#L12)
**Criterion:** 1.2 – Concrete, verifiable quality goals
**Quotation:** “DokChess is strong enough to reliably beat weak opponents and at least challenge casual players.”

**Finding:** F02–F04 test tactical abilities but not a win rate against defined opponents. The terms “weak opponents,” “reliably,” and “challenge” remain undefined.

**Suggested change:** Limit the explanation to the scope of the existing scenarios. Alternatively, add a full-game scenario; see S10-02 and KQS-03.
> DokChess demonstrates basic tactical abilities: it captures a piece that was left en prise without tactical compensation (F02), finds a winning knight fork (F03), and finds mate in two (F04). These abilities are evaluated using the quality scenarios in section 10.2; this does not guarantee a general win rate against human opponents.

#### [S01-03] Players and demonstration operators are missing as stakeholders

**Severity:** 🟡 Recommendation
**File:** [arc-doc/01-Introduction-and-Goals/01-03-Stakeholders.md](arc-doc/01-Introduction-and-Goals/01-03-Stakeholders.md#L7)
**Criterion:** 1.3 – Coverage of relevant user and operational roles
**Quotation:** “The following table presents DokChess's stakeholders and their respective intentions.”

**Finding:** Human players and the people who install and operate the Engine for seminars are missing. Both use cases are documented in sections 3.1 and 7.1.

**Suggested change:** Add two table rows:
> | Casual players | Expect games that follow the rules, understandable error messages for invalid input, and timely responses through a supported chess frontend. |
> | Demonstrators and demonstration operators | Expect a reproducible installation and frontend configuration, reliable startup, and clear troubleshooting guidance on the demo laptop. This role may overlap with the author or trainer role. |

#### [S01-04] Organizational expectations and decision-making responsibility remain unclear

**Severity:** 🟡 Recommendation
**File:** [arc-doc/01-Introduction-and-Goals/01-03-Stakeholders.md](arc-doc/01-Introduction-and-Goals/01-03-Stakeholders.md#L12)
**Criterion:** 1.3 – Role description, architecture expectations, and decision-making responsibility
**Quotation:** “Training company, Stefan Zörner's employer when DokChess was conceived”

**Finding:** The entry describes oose's relationship to the project but not its expectations for the architecture or documentation. It also remains unclear who is responsible for architecture decisions.

**Suggested change:**
> | oose Innovative Informatik | Training company and Stefan Zörner's employer when DokChess was conceived. Expects an architecture example that is pedagogically suitable, clearly documented, and can be demonstrated reliably in seminars. |
>
> **Decision-making responsibility:** The person responsible for architecture decisions and approving changes still needs to be identified.

---

### Section 2: Constraints

*Review scope: 15 constraints in community `c-s02`. The sections, explanatory tables, and three categories are present.*

#### [S02-01] Hardware limit remains unspecified

**Severity:** 🟡 Recommendation
**File:** [arc-doc/02-Constraints/02-01-Technical-Constraints.md](arc-doc/02-Constraints/02-01-Technical-Constraints.md#L7)
**Criterion:** Clearly document technical constraints and their consequences
**Quotation:** “Operation of the solution on a commercially available standard laptop”

**Finding:** Without a reference profile, it is unclear what resources the architecture may assume. See also KRC-01 and S07-03.

**Suggested change:**
> Demonstrations are intended to run on a standard laptop without additional specialized hardware. The reference profile, including processor, memory, and permitted resource usage, still needs to be defined. Until then, “moderate hardware” is not a quantitatively verifiable limit.

#### [S02-02] Binding platform and Java baseline is missing

**Severity:** 🟡 Recommendation
**File:** [arc-doc/02-Constraints/02-01-Technical-Constraints.md](arc-doc/02-Constraints/02-01-Technical-Constraints.md#L8)
**Criterion:** Clearly distinguish platform requirements from architectural freedom
**Quotation:** “at the time of conception”; “later Java SE 7 and Java SE 11”; “should also run on newer Java versions […]”

**Finding:** The historical development states do not map supported Windows and Java versions to releases. Future compatibility remains an undefined claim.

**Suggested change:**
> Windows support is mandatory; Linux and macOS are optional. For each DokChess release, document the Windows version, build JDK, and minimum Java runtime in a compatibility table. Newer Java versions are supported only after a successful compatibility check.

#### [S02-03] Free-of-charge status and licensing implications are not distinguished

**Severity:** 🟡 Recommendation
**File:** [arc-doc/02-Constraints/02-01-Technical-Constraints.md](arc-doc/02-Constraints/02-01-Technical-Constraints.md#L10), [arc-doc/02-Constraints/02-02-Organizational-Constraints.md](arc-doc/02-Constraints/02-02-Organizational-Constraints.md#L13)
**Criterion:** Binding nature and implications of technical and legal constraints
**Quotation:** “ideally, it should be freely available and free of charge”; “The source code of the solution, or at least parts of it […] GPLv3”

**Finding:** Being free of charge is phrased as a preference but appears under constraints. The scope of publication and license compatibility of integrated third-party software remain unclear.

**Suggested change:**
> Third-party software available at no cost is preferred; it is not mandatory. For each integrated or distributed component, verify usage and redistribution rights and compatibility with the GPLv3 release. Treat separately operated frontends independently. Explicitly specify which parts of the source code will be released under GPLv3.

#### [S02-04] Historical and current organizational constraints are mixed together

**Severity:** 🟡 Recommendation
**File:** [arc-doc/02-Constraints/02-02-Organizational-Constraints.md](arc-doc/02-Constraints/02-02-Organizational-Constraints.md#L8)
**Criterion:** Identify the scope of organizational constraints
**Quotation:** “Version 1.0 completion: February 2012”; “Initially (version 1.0), Subversion on SourceForge; later, Git on GitHub”

**Finding:** The table does not distinguish historical conditions from requirements that are still binding. It also contains the typo “Schulungsunternehmenin.”

**Suggested change:**
> The dates from December 2010 through February 2012 apply only to development of version 1.0 (evening talk at the training company in Hamburg). Subversion on SourceForge describes the original state; Git on GitHub describes the current state. For subsequent releases, state binding dates and the applicable toolchain separately.

#### [S02-05] Technical build requirement is categorized as organizational

**Severity:** 🟢 Note
**File:** [arc-doc/02-Constraints/02-02-Organizational-Constraints.md](arc-doc/02-Constraints/02-02-Organizational-Constraints.md#L10)
**Criterion:** Clearly distinguish constraint categories
**Quotation:** “However, the software must also be buildable using Gradle alone, without an IDE.”

**Finding:** The tooling row mixes organizational work tools with a technical build constraint. See also KRC-02.

**Suggested change:** Add to 2.1:
> **IDE-independent build:** The software must be buildable using Gradle alone. IDE-specific settings must not be a build prerequisite.

#### [S02-06] Coding conventions are not specified reproducibly

**Severity:** 🟡 Recommendation
**File:** [arc-doc/02-Constraints/02-03-Conventions.md](arc-doc/02-Constraints/02-03-Conventions.md#L8)
**Criterion:** Clearly document coding and naming conventions
**Quotation:** “Java Coding Conventions from Sun/Oracle, checked using CheckStyle”

**Finding:** The rule set, Checkstyle configuration, and project-specific exceptions are missing, especially the exception for German identifiers.

**Suggested change:**
> Use the Java Coding Conventions from Sun/Oracle as the basis. Define the binding rule set in a versioned Checkstyle configuration. Document the rule-set reference, Checkstyle version, and configuration path. Record project-specific exceptions, especially for German identifiers, explicitly in this configuration.

#### [S02-07] Exchange formats lack specific standards

**Severity:** 🟡 Recommendation
**File:** [arc-doc/02-Constraints/02-03-Conventions.md](arc-doc/02-Constraints/02-03-Conventions.md#L10)
**Criterion:** Specify conventions and remaining degrees of freedom in a traceable way
**Quotation:** “Topics: moves, positions, games, openings, … Under no circumstances should custom formats be developed.”

**Finding:** The prohibition on custom formats is clear. However, the permitted standards (e.g. XBoard, Polyglot, FEN) and their use are not specified.

**Suggested change:**
> | Topic | Standard | Use in DokChess |
> | --- | --- | --- |
> | Communication/moves | XBoard protocol (coordinate notation, e.g. e2e4) | Frontend integration (5.2) |
> | Positions | Forsyth-Edwards Notation (FEN) | Tests, Position constructor (8.7) |
> | Openings | Polyglot Opening Book | Opening book (5.5) |
>
> Custom exchange formats are excluded; internal data structures are not affected.

---

### Section 3: Context and Scope

*Review scope: 6 external partners in community `c-s03`, `communicates_with` edges, and context diagrams. The black-box boundary and XBoard and Polyglot integrations are generally consistent.*

#### [S03-01] Unsupported communication is promised

**Severity:** 🔴 Critical
**File:** [arc-doc/03-Context-and-Scope/03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L9), [arc-doc/03-Context-and-Scope/03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md#L9)
**Criterion:** Consistency between external interfaces and the building-block view
**Quotation:** “for example, through their moves or through draw offers”; “any graphical frontend […] that supports the so-called XBoard protocol”

**Finding:** Section 3 does not distinguish between the desired business exchange and what is implemented. [5.2](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md#L35) explicitly excludes draw offers, opponent resignation, time control, Permanent Brain, and chess variants. The unrestricted frontend promise is therefore unsupported. See also S05-01 and KKB-01.

**Suggested change:**
> From a business perspective, opponents exchange moves and possibly draw offers. However, the current implementation does not support draw offers, opponent resignation, time control, Permanent Brain, or chess variants (see section 5.2). An XBoard frontend can be used if it works with this limited feature set.

#### [S03-02] Business data flows remain unspecified

**Severity:** 🟡 Recommendation
**File:** [arc-doc/03-Context-and-Scope/03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L5)
**Criterion:** Describe communication partners with directional business inputs and outputs
**Quotation:** “The requirements for information exchange are the same.”

**Finding:** The diagram's connections are unlabeled. Flow directions and inputs/outputs are not stated systematically.

**Suggested change:**
> Business data flows: Opponent → DokChess: opponent's moves; DokChess → opponent: DokChess's moves. The opponent may be human or computer-controlled. For optional opening-book access, DokChess uses the current position as a lookup key and receives a known move or no matching entry. Label the connections in the context diagram with their direction and data content.

#### [S03-03] Technical mapping of opponents is incomplete

**Severity:** 🟡 Recommendation
**File:** [arc-doc/03-Context-and-Scope/03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md#L9)
**Criterion:** Map business partners to technical channels
**Quotation:** “Human players are ‘connected’ through a graphical frontend”

**Finding:** Computer opponents and direct command-line interaction are missing, although [8.3](arc-doc/08-Cross-cutting-Concepts/08-03-User-Interface.md#L7) describes both. Transport over stdin/stdout is also not mentioned. See also KKB-03.

**Suggested change:**
> Human opponents typically communicate with DokChess through an external graphical frontend. Alternatively, they can enter XBoard commands directly on the command line. Games against other engines are also mediated by the frontend; a direct engine-to-engine interface is not intended. DokChess receives line-based XBoard commands on stdin and sends responses on stdout. The XBoard Protocol subsystem (section 5.2) provides this system interface.

#### [S03-04] Endgame-database integration appears to be an existing option

**Severity:** 🟡 Recommendation
**File:** [arc-doc/03-Context-and-Scope/03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L28)
**Criterion:** Distinguish the current system boundary from planned extensions
**Quotation:** “Instead, one can be connected (optionally)”

**Finding:** The business diagram presents endgame databases like implemented partners. Only section 3.2 explains that integration is not implemented. See also KKB-02.

**Suggested change:**
> Endgame databases are a planned extension, not an optional integration that is currently available. No corresponding adapter was implemented for reasons of effort (see section 3.2 and risk 11.2). In the business context diagram, show the partner and connection as dashed and label them “not implemented; extension option.”

#### [S03-05] Frontend risk is missing from the context

**Severity:** 🟡 Recommendation
**File:** [arc-doc/03-Context-and-Scope/03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md#L9)
**Criterion:** Show risks from external dependencies in the context
**Quotation:** “whose development is not part of DokChess”

**Finding:** The frontend dependency is named, but the associated integration risk (11.1) is not linked. The existing risk reference concerns only endgame databases.

**Suggested change:**
> Interface risk: Graphical use depends on successful integration with an external XBoard frontend. Risk 11.1 describes early mitigation through a proof of concept; the supported protocol scope is documented in section 5.2.

#### [S03-06] Quality requirements are not assigned to interfaces

**Severity:** 🟡 Recommendation
**File:** [arc-doc/03-Context-and-Scope/03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md#L9)
**Criterion:** Account for quality requirements on external interfaces
**Quotation:** “Access is read-only.”

**Finding:** An access property is specified for Polyglot. No such details are given for frontend integration and response time, and K01 and E01 are not assigned.

**Suggested change:**
> Frontend integration is covered by quality scenario K01 in section 10.2: a compatible frontend should be configurable and testable within ten minutes without programming effort. E01 applies to move exchange. This response time is a quality requirement, not support for the unimplemented XBoard time-control feature.

---

### Section 4: Solution Strategy

*Review scope: 28 solution approaches in community `c-s04` and their `addresses` edges. The section is concise, describes technologies and top-level decomposition, and references S5/S8. All quality goals are covered.*

#### [S04-01] Playing-strength quality goal has a different name

**Severity:** 🟡 Recommendation
**File:** [arc-doc/04-Solution-Strategy/04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md#L12)
**Criterion:** Consistent mapping to the quality goals in 1.2
**Quotation:** “Attractive Playing Strength (Attractiveness)”

**Finding:** Section 1.2 calls this goal “Acceptable Playing Strength (Functional Suitability).” The strategy therefore uses a different name and quality category.

**Suggested change:** Replace the first column with:
> Acceptable Playing Strength (Functional Suitability)

#### [S04-02] Efficiency approach does not explain the trade-off

**Severity:** 🟡 Recommendation
**File:** [arc-doc/04-Solution-Strategy/04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md#L13), [arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md](arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md#L16)
**Criterion:** Consistent solution approaches in the context of prioritized quality goals
**Quotation:** “Efficient implementation of the domain model” vs. “Here, greater understandability was deliberately pursued at the expense of efficiency.”

**Finding:** The tension that was only inferred in the graph is confirmed by the source text. The table leaves unclear which efficiency optimization is intended despite prioritizing understandability.

**Suggested change:** Replace the table entry with:
> Understandable domain model, consciously accepting efficiency trade-offs in favor of analyzability (see section 4.2); verify adequate response times through integration tests using the limits in section 10.2.

#### [S04-03] Organizational strategy is not summarized

**Severity:** 🟡 Recommendation
**File:** [arc-doc/04-Solution-Strategy/04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md#L16)
**Criterion:** Relevant organizational decisions
**Quotation:** “The remainder of section 4 introduces key architectural aspects and points to further information.”

**Finding:** The approach described in [2.2](arc-doc/02-Constraints/02-02-Organizational-Constraints.md)—“risk-driven, iterative, and incremental”—is not reflected in the strategy.

**Suggested change:**
> Organizationally, development is risk-driven, iterative, and incremental, as described in section 2.2. Automated tests provide a safety net for the incremental replacement of algorithms and components (section 8.7).

---

### Section 5: Building-Block View

*Review scope: 14 nodes in community `c-s05` (8 building blocks, 6 interfaces), plus level 1 and 2 diagrams. Responsibilities, Java interfaces, and packages are described for all black boxes, and the Engine refinement is hierarchically consistent.*

#### [S05-01] Protocol scope conflicts with the business context

**Severity:** 🟡 Recommendation
**File:** [arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md#L34)
**Criterion:** Consistency of external interfaces with section 3
**Quotation:** “However, it is sufficient for the requirements placed on DokChess.” Excluded: “draw offers and resignation by the other side”

**Finding:** [3.1](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L9) explicitly includes the exchange of “draw offers.” The blanket claim that the support is sufficient obscures this discrepancy. See also S03-01 and KKB-01.

**Suggested change:**
> The implementation supports basic gameplay, but not all interactions described in the business context. In particular, draw offers described in section 3.1 are not currently supported. This discrepancy applies to both human and computer opponents.

#### [S05-02] Rationale for the level 1 decomposition is missing

**Severity:** 🟡 Recommendation
**File:** [arc-doc/05-Building-Block-View/05-01-Level-1.md](arc-doc/05-Building-Block-View/05-01-Level-1.md#L3)
**Criterion:** Rationale for the decomposition
**Quotation:** “As shown in the figure below, DokChess is decomposed into four subsystems.”

**Finding:** The diagram and table describe the decomposition but do not explain why the boundaries were drawn this way.

**Suggested change:**
> The decomposition separates external protocol communication, chess-rule validation, move calculation, and access to opening knowledge. This keeps the communication format and book format separate from move calculation itself (see section 4.2). The interfaces allow implementations to be replaced independently of their consumers; the opening book remains optional.

#### [S05-03] Selection and rationale for the Engine refinement are missing

**Severity:** 🟡 Recommendation
**File:** [arc-doc/05-Building-Block-View/05-06-Level-2-Engine.md](arc-doc/05-Building-Block-View/05-06-Level-2-Engine.md#L3)
**Criterion:** Relevance of the refinement and rationale for the internal decomposition
**Quotation:** “As shown in the following figure, the Engine is decomposed into Move Search and Position Evaluation.”

**Finding:** The document does not explain why the Engine is the component being refined or what benefit the separation provides.

**Suggested change:**
> The Engine is refined because the search method and evaluation function are key areas for experiments with playing strength. Move Search is responsible for exploring the game tree, while Position Evaluation compares the positions examined. This separation allows the evaluation function to be changed independently of the search algorithm (scenario W04). The other subsystems are not refined further.

#### [S05-04] Internal transition from Engine to Search remains implicit

**Severity:** 🟡 Recommendation
**File:** [arc-doc/05-Building-Block-View/05-06-Level-2-Engine.md](arc-doc/05-Building-Block-View/05-06-Level-2-Engine.md#L5)
**Criterion:** Description of important internal interfaces
**Quotation:** “Move Search is used only if the opening book has no recommendation.”

**Finding:** `Engine.ermittleDeinenZug` returns an `Observable`, while `Suche.zugSuchen` expects an Observer. Their relationship is not explained; the graph edge is only inferred. The Alpha-Beta search mentioned in 4.3 also does not appear as a class in 5.7.

**Suggested change:**
> The Engine uses Move Search through the `de.dokchess.engine.suche.Suche` interface. If the optional opening book returns no move, the current position is passed to `zugSuchen`. Search reports candidate moves and completion to an Observer; the Engine provides candidate moves to its caller through the `Observable` returned by `ermittleDeinenZug`. Move Search, in turn, uses `Spielregeln` and `Bewertung`.

---

### Section 6: Runtime View

*Review scope: 1 scenario in community `c-s06` with a sequence diagram. The scenario is appropriate and consistent with S5 at level 1.*

#### [S06-01] Cancellation of asynchronous move calculation is missing

**Severity:** 🟡 Recommendation
**File:** [arc-doc/06-Runtime-View/06-01-Move-Calculation.md](arc-doc/06-Runtime-View/06-01-Move-Calculation.md#L14)
**Criterion:** Describe architecturally relevant exceptional flows
**Quotation:** “Because DokChess should remain responsive to input, the call is made asynchronously.”

**Finding:** Input received while a search is running is not covered. According to [5.4](arc-doc/05-Building-Block-View/05-04-Engine.md#L17), `ziehen` and `figurenAufbauen` cancel an ongoing move calculation. It remains unclear how late-arriving candidates are handled.

**Suggested change:**
> ### Interrupting an ongoing move calculation
> 1. While the asynchronous search is running, the XBoard Protocol subsystem continues to accept input.
> 2. If an input requires calling `ziehen` or `figurenAufbauen`, the Engine cancels the current move calculation and applies the state change.
> 3. Open point: Document how candidates already received, and candidates arriving late from the cancelled search, are handled.

#### [S06-02] Error paths at the external interface are missing

**Severity:** 🟡 Recommendation
**File:** [arc-doc/06-Runtime-View/06-01-Move-Calculation.md](arc-doc/06-Runtime-View/06-01-Move-Calculation.md#L11)
**Criterion:** Show relevant error and exception scenarios
**Quotation:** “The move is recognized as legal in the example”

**Finding:** Only the success case is described. The error paths from 8.4 and 8.5 (`Illegal move`, `onError` → `tellusererror`) are not shown.

**Suggested change:**
> ### Move-calculation error paths
> 1. If the XBoard Protocol subsystem detects an illegal move using the chess rules, it reports `Illegal move` to the client. The move is not applied by the Engine.
> 2. If the Engine reports an error through `onError` during asynchronous move calculation, the XBoard Protocol subsystem communicates it to the client using `tellusererror`.
> 3. DokChess then continues running; the user decides whether it makes sense to proceed (sections 8.4 and 8.5).

#### [S06-03] Collaboration between Engine building blocks remains implicit

**Severity:** 🟡 Recommendation
**File:** [arc-doc/06-Runtime-View/06-01-Move-Calculation.md](arc-doc/06-Runtime-View/06-01-Move-Calculation.md#L19)
**Criterion:** Make runtime interactions between S5 building blocks traceable
**Quotation:** “It then examines and evaluates them”

**Finding:** Move Search and Position Evaluation appear neither as lifelines nor in the text; their `involves` edges are only inferred. Grammar: “it” should be “they.”

**Suggested change:**
> ### Refinement within the Engine
> If no suitable book move is available, the Move Search building block takes over the calculation. `MinimaxParalleleSuche` explores several subtrees in parallel; the Minimax algorithm uses the chess rules to determine legal moves and Position Evaluation at maximum search depth. Improved candidate moves are reported through `onNext`, and completion through `onComplete`.

#### [S06-04] Alternative using a book move is missing

**Severity:** 🟢 Note
**File:** [arc-doc/06-Runtime-View/06-01-Move-Calculation.md](arc-doc/06-Runtime-View/06-01-Move-Calculation.md#L17)
**Criterion:** Describe architecturally relevant alternatives
**Quotation:** “First, the Engine checks whether the opening book has a move to offer. In this example, it does not.”

**Finding:** The path for a book hit and the case where no book is configured are not explained. See also KSV-01.

**Suggested change:**
> **Opening-book alternative:** If an opening book is configured and returns a move, the Engine prefers it and does not start Move Search. Without a configured book, or if it returns `null`, Move Search performs the calculation.

---

### Section 7: Deployment View

*Review scope: 5 infrastructure nodes in community `c-s07` with a deployment diagram. All four subsystems are mapped to `DokChess.jar`. Geographic distribution or additional levels are unnecessary for a single-PC system.*

#### [S07-01] Rationale for the deployment structure is missing

**Severity:** 🟡 Recommendation
**File:** [arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md#L5)
**Criterion:** Explain the deployment structure
**Quotation:** “The deployment diagram […] shows DokChess running on Windows without an opening book.”

**Finding:** The co-location of the frontend and Engine, and bundling as a fat JAR, are not explained.

**Suggested change:**
> The local, single-PC structure keeps installation and operation simple: Arena and DokChess communicate through standard input and output, so no separate server or network connection is needed. The fat JAR bundles all DokChess modules and their dependencies, avoiding separate installation.

#### [S07-02] Development, test, and production environments remain unspecified

**Severity:** 🟡 Recommendation
**File:** [arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md#L10)
**Criterion:** Document relevant environments
**Quotation:** “Software requirements on the PC:”

**Finding:** Only use with Arena is described. Development, testing, and platforms other than Windows (section 2.1 lists Linux and Mac OS X as desirable) are missing.

**Suggested change:**
> **Environments:** The diagram describes the local runtime environment for playing and demonstrating with Arena on Windows. On Linux/macOS, use XBoard or another XBoard-compatible frontend and a shell startup script. Add the required JDK version, build and test tools, and differences from the runtime environment.

#### [S07-03] Hardware and performance characteristics are missing

**Severity:** 🟡 Recommendation
**File:** [arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md#L10)
**Criterion:** Infrastructure quality and performance characteristics
**Quotation:** “Java Runtime Environment SE 11 (or later)”

**Finding:** There is no reference configuration (CPU, RAM, JVM parameters) for the time scenarios E01 and E02. See also S02-01 and KRC-01.

**Suggested change:**
> **Hardware and performance:** Minimum CPU and RAM requirements have not yet been defined. To verify the quality scenarios in section 10, document the Windows and Java versions, CPU model, number of available cores, memory, JVM memory parameters, and search algorithm used.

#### [S07-04] Startup requirements do not adequately protect the communication channel

**Severity:** 🟡 Recommendation
**File:** [arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md#L13)
**Criterion:** Clearly describe operational prerequisites and communication channels
**Quotation:** “The JVM (javaw.exe) must be on the path”; “[…] because dokchess.bat references the JAR file using a relative path.”

**Finding:** The diagram assumes `stdin/stdout`. It does not clarify whether the GUI launcher `javaw.exe` provides these channels. Also, relative path resolution depends on the working directory, not the shared installation directory.

**Suggested change:**
> The startup script should use `java.exe` and pass standard input and output through unchanged for the XBoard protocol. Resolve `DokChess.jar` relative to the script directory (`%~dp0DokChess.jar`), not the frontend's working directory. Enclose paths in quotation marks.

#### [S07-05] Deployment with an optional book file remains unspecified

**Severity:** 🟢 Note
**File:** [arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md#L5)
**Criterion:** Distinguish deployment variants and external runtime artifacts
**Quotation:** “[…] on Windows without an opening book.”

**Finding:** The limitation is documented. However, the variant with a Polyglot book file (storage and configuration) is not described.

**Suggested change:**
> “Without an opening book” means without a configured Polyglot book file; the “Opening” subsystem from 5.5 is still included in the fat JAR. For the variant with a book file, specify its storage location, path configuration, and required read permissions.

---

### Section 8: Cross-cutting Concepts

*Review scope: 13 nodes in community `c-s08` (7 concepts, 6 domain-model elements). The section is structured appropriately and has explicit references to building blocks and decisions.*

#### [S08-01] Concurrency rules are missing

**Severity:** 🟡 Recommendation
**File:** [arc-doc/08-Cross-cutting-Concepts/08-02-Domain-Model.md](arc-doc/08-Cross-cutting-Concepts/08-02-Domain-Model.md#L33)
**Criterion:** Concepts explain HOW and ensure consistency across building blocks
**Quotation:** “The *Stellung* class is also immutable; the *fuehreZugAus()* method returns a new position”

**Finding:** The stateful Engine and parallel move search lack shared rules for state access, callback handling, and cancellation.

**Suggested change:**
> **Concurrency:** Parallel searches use immutable position objects. Changes to game state and processing of search results are serialized. Results are associated with the search request that produced them; results from cancelled or superseded requests must not change the game state.

#### [S08-02] Continuing after errors is not sufficiently defined

**Severity:** 🟡 Recommendation
**File:** [arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md](arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md#L7)
**Criterion:** Error handling describes the mechanism, responsibility, and consequences
**Quotation:** “additional error messages (*onError*) during asynchronous move calculation”; “DokChess then continues ‘normally’”

**Finding:** The state of the Engine and search request after an error is unclear. Continuing without an opening book is not the same as continuing with an invalid position, which also conflicts with Z02 (see KRQ-01). The GitHub link is also missing its closing parenthesis.

**Suggested change:**
> Protocol processing may continue after an error message; this does not guarantee a valid Engine state. Continued operation without an opening book is intended. For errors during asynchronous move calculation, specify the forwarding of `onError` to the XBoard subsystem, termination of the affected search request, and prerequisites for starting another search. Successful move calculation must not be assumed for an invalid position.

#### [S08-03] Diagnostic concept does not explicitly protect the protocol channel

**Severity:** 🟡 Recommendation
**File:** [arc-doc/08-Cross-cutting-Concepts/08-06-Logging.md](arc-doc/08-Cross-cutting-Concepts/08-06-Logging.md#L11)
**Criterion:** Cross-cutting rules ensure consistent behavior
**Quotation:** “Therefore, DokChess does not produce fine-grained logging output internally”

**Finding:** Extensions lack a rule separating diagnostic output from the text-based protocol channel (stdout).

**Suggested change:**
> **Rule for extensions:** Standard output is reserved exclusively for XBoard protocol messages. Additional diagnostic output must not use this channel. Record protocol lines through the frontend to investigate communication errors.

#### [S08-04] Test concept is too general for asynchronous contracts

**Severity:** 🟡 Recommendation
**File:** [arc-doc/08-Cross-cutting-Concepts/08-07-Testability.md](arc-doc/08-Cross-cutting-Concepts/08-07-Testability.md#L11)
**Criterion:** Link concepts to building blocks and concrete tests
**Quotation:** “In addition, there are tests that verify how modules work together”; “This is done using the *@Test* annotation and its timeout parameter”

**Finding:** There is no evidence for asynchronous result sequences, error forwarding, or search cancellation. A timeout alone does not test these contracts.

**Suggested change:**
> **Additional test requirements:** Integration tests for [Engine](../05-Building-Block-View/05-04-Engine.md), [Move Search](../05-Building-Block-View/05-07-Move-Search.md), and [XBoard Protocol](../05-Building-Block-View/05-02-XBoard-Protocol.md) verify result delivery, completion, error forwarding, and cancellation. They synchronize on observable events rather than fixed wait times. Link representative test classes directly here.

#### [S08-05] Protocol specification is not referenced unambiguously

**Severity:** 🟢 Note
**File:** [arc-doc/08-Cross-cutting-Concepts/08-03-User-Interface.md](arc-doc/08-Cross-cutting-Concepts/08-03-User-Interface.md#L22)
**Criterion:** Traceable further references
**Quotation:** “The protocol itself is described in detail in [Mann+2009]”

**Finding:** The short citation cannot be resolved because there is no bibliography. Editorial issues also include “teileweise,” “inder Regel,” “die Protokollbefehl,” and an extra closing parenthesis.

**Suggested change:**
> The XBoard protocol is described in the [Chess Engine Communication Protocol Specification](https://www.gnu.org/software/xboard/engine-intf.html). The implemented scope and known limitations of DokChess are documented in the [building-block view 5.2](../05-Building-Block-View/05-02-XBoard-Protocol.md).

---

### Section 9: Architecture Decisions

*Review scope: 2 ADRs in community `c-s09`. Both include title, status, date, context, decision, consequences, and alternatives. There is no substantive conflict with S4.*

#### [S09-01] Currency of frontend selection is not substantiated

**Severity:** 🟡 Recommendation
**File:** [arc-doc/09-Architecture-Decisions/09-01-Integration.md](arc-doc/09-Architecture-Decisions/09-01-Integration.md#L5)
**Criterion:** Context, decision criteria, and traceability
**Quotation:** “Accepted (2026-03-10)”; “Frontends evaluated (as of 2011)”; “The review of the few available frontends covers all relevant integration options.”

**Finding:** The decision accepted in 2026 relies on a 2011 survey. No reassessment is documented, and the small sample does not support the claimed completeness.

**Suggested change:**
> The considered frontends are a limited sample surveyed in 2011; no claim is made that they cover all integration options. The decision was made in 2011 and transcribed into this ADR format on 2026-03-10; it was not reassessed. Before adding supported frontends, verify the protocol choice against specific frontend versions.

#### [S09-02] Performance rationale is not reproducible

**Severity:** 🟡 Recommendation
**File:** [arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md#L50)
**Criterion:** Decision criteria and traceability
**Quotation:** “In a prototype comparison (mate search, Minimax, mate in 3), the immutable variant had a runtime approximately 30 percent longer, but still within the required limits.”

**Finding:** Absolute runtimes, hardware, JVM, and measurement method are missing, as are the limits that were checked. A relative difference does not prove that E01 is met.

**Suggested change:**
> The prototype comparison for mate search with Minimax (“mate in 3”) found runtimes approximately 30% longer for immutable positions. For a reliable result, document the test positions, search depth, code version, hardware, JVM configuration, measurement method, and absolute runtimes of both variants, and map them to scenarios E01/E02 in section 10.2.

#### [S09-03] Parallelization is mixed up as both a future consequence and an existing implementation

**Severity:** 🟡 Recommendation
**File:** [arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md#L68)
**Criterion:** Consequences and temporal traceability
**Quotation:** “Performance optimizations remain relevant (efficient copying, parallelization later).”; “partly addressed already in DokChess 2.0 through a parallel Minimax.”

**Finding:** Parallelization appears both as a future measure and as an existing implementation. There is no evidence that it compensates for the runtime penalty.

**Suggested change:**
> - Efficient copying and other performance optimizations remain relevant.
> - Since DokChess 2.0, a parallel Minimax example has been available (see section 4.3). It demonstrates using immutable positions in concurrent algorithms.
> - No quantitative evidence shows that parallelization compensates for the measured runtime penalty.

---

### Section 10: Quality Requirements

*Review scope: 15 scenarios in community `c-s10` with `concretizes` edges from the evaluated quality tree. The tree, categories, and usage, change, and failure scenarios are present. All five goals are assigned. F01, Z01, and Z02 are not linked to a top-level goal.*

#### [S10-01] Unclear performance limits and measurement conditions

**Severity:** 🔴 Critical
**File:** [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L22)
**Criterion:** Unambiguous, reproducibly measurable performance scenarios
**Quotation:** E01: “within five seconds”; E02: “at most ten seconds for its first move”

**Finding:** The first opponent move falls under both scenarios, and no exception is defined. The reference configuration and measurement boundaries are missing. See also KQS-02.

**Suggested change:**
> E01 applies from the second Engine move onward: no more than five seconds may elapse between fully receiving a legal opponent move and fully outputting a legal response. E02 applies only to the first Engine move after the game begins: at most ten seconds until the move is output and, if no move is yet available, at most five seconds until the frontend visibly indicates that the Engine is thinking. Specify and document the hardware, operating system, JVM, Engine and frontend versions, search parameters, and opening book before measurement.

#### [S10-02] Playing-strength goal is only partially specified

**Severity:** 🔴 Critical
**File:** [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L19)
**Criterion:** Fully specify the quality goals from 1.2
**Quotation:** F02: “captures the piece left ‘en prise’”; 1.2: “reliably beat weak opponents and at least challenge casual players”

**Finding:** F02–F04 measure isolated tactical abilities. They do not establish sufficient playing strength over full games against the stated opponent groups. See also S01-02 and KQS-03.

**Suggested change:**
> F05 – Playing strength: DokChess plays 40 games each against two versioned reference opponents representing a weak player and a casual player. With equal time budgets, alternating colors, and fixed openings, DokChess wins at least 80% of games against the weak opponent and scores at least 25% of the possible points against the casual player.

#### [S10-03] Analyzability cannot be assessed objectively

**Severity:** 🟡 Recommendation
**File:** [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L12)
**Criterion:** Concrete metrics and observable acceptance criteria
**Quotation:** W01: “understand […] within 15 minutes”; W02: “immediately”; W03: “without detours”

**Finding:** W01 gives a time limit but does not define successful understanding. W02 and W03 have no time limit. See also KQS-04.

**Suggested change:**
> W01: A person with basic UML and chess knowledge but no prior DokChess knowledge correctly identifies the key building blocks, their responsibilities, and the move-calculation process after no more than 15 minutes of reading, using a predefined checklist. W02: An architect familiar with arc42 finds example content for every specified chapter within 60 seconds, starting from the documentation overview. W03: An experienced Java developer finds the implementation corresponding to each specified module without assistance within two minutes.

#### [S10-04] Change effort and completion criteria are missing

**Severity:** 🟡 Recommendation
**File:** [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L15)
**Criterion:** Change scenarios with effort as a metric
**Quotation:** W04: “without modifying or translating existing code”; W05: “at most one week”; P01: “without changes to existing code”

**Finding:** W04 and P01 limit only the scope of changes, not the effort. W05 does not distinguish calendar time from person-effort.

**Suggested change:**
> Assume a person familiar with Java and the documented interfaces for W04, W05, and P01. W04, including integration and tests, takes no more than two person-days; P01 takes no more than five person-days. W05, including replacement and regression tests, takes no more than five person-days. A change is complete only when the new acceptance tests and all existing regression tests pass.

#### [S10-05] Functional scenarios need unambiguous test cases

**Severity:** 🟡 Recommendation
**File:** [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L18)
**Criterion:** Scenarios as reproducible acceptance criteria
**Quotation:** F02: “undefended and en prise”; F03: “wins a queen (or rook) for a knight”; F04: “plays safely to victory”

**Finding:** Starting positions, acceptable solution variants, and a common search configuration are missing.

**Suggested change:**
> Test F01–F04 against a versioned collection of FEN positions, expected results, and fixed search parameters; every case must pass. F04 requires checkmate no later than the second own move against every legal opponent defense.

#### [S10-06] Error responses are not sufficiently observable

**Severity:** 🟡 Recommendation
**File:** [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L24)
**Criterion:** Failure scenarios with concrete responses
**Quotation:** Z01: “continues playing without errors”; Z02: “detects the situation and ends the game”

**Finding:** State integrity, observable error messages, and the distinction between ending a game and stopping the process remain unclear. Z02 conflicts with 8.4, which says position legality is not checked (see KRQ-01).

**Suggested change:**
> Z01: After an illegal opponent move, the Engine reports “Illegal move”; the board position, side to move, and move counter remain unchanged. A subsequently entered legal opponent move is accepted and answered with a legal move. Z02: For an illegal starting position, the Engine reports the error, does not start move search, and ends only the affected game. The process remains responsive.

#### [S10-07] W05 does not independently substantiate analyzability

**Severity:** 🟢 Note
**File:** [arc-doc/10-Quality-Requirements/10-01-Quality-Tree.md](arc-doc/10-Quality-Requirements/10-01-Quality-Tree.md#L6)
**Criterion:** Traceable mapping between a quality attribute and scenario
**Quotation:** Diagram: “Analyzability” → “W05”

**Finding:** W05 measures total change effort and does not isolate successful analysis.

**Suggested change:**
> W05 primarily specifies modifiability. Its limited total effort provides only indirect evidence of analyzability. W01–W03 directly demonstrate the “Accessible Example” quality goal.

---

### Section 11: Risks and Technical Debt

*Review scope: 3 risks in community `c-s11`. All risks have `priority = not specified`. The risk list is structured and includes contingency planning and measures.*

#### [S11-01] Missing validation is not recorded as a risk

**Severity:** 🔴 Critical
**File:** [arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md); evidence: [arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md](arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md#L17)
**Criterion:** Include known technical risks from other sections
**Quotation:** “In the worst case, the Engine responds with an illegal move.”

**Finding:** Unchecked starting positions and book moves can cause errors or illegal responses. This correctness risk is missing from section 11. See also KRQ-01.

**Suggested change:** Add a new file, `11-04-Validation.md`:
> ## 11.4 Risk: Unchecked input data threatens game correctness
> As described in 8.4, starting positions and opening books are not semantically validated. Measures: check starting positions for validity before move calculation; check book moves against the legal moves for the current position and discard illegal candidates. Regression tests cover missing kings and illegal book moves. Completion criterion: Z02 is met and book data does not produce illegal responses under F01.

#### [S11-02] Omitted rules downplay technical debt

**Severity:** 🔴 Critical
**File:** [arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md#L29)
**Criterion:** Document the consequences of measures and technical debt correctly
**Quotation:** “Its absence has minor consequences for playing strength and none for the correctness of the Engine's play.”

**Finding:** Legal individual moves do not imply complete compliance with the rules. Missing draw detection conflicts with the requirement “Complete implementation of the FIDE chess rules” (1.1) and is documented as an open point in 5.3.

**Suggested change:**
> Omitting the fifty-move rule and threefold repetition reduces implementation effort but leaves technical debt: the Engine cannot detect these draw conditions itself and therefore does not fully implement the required rules (section 1.1). Measures: add the required game history and counters and create boundary tests for both rules. Until then, explicitly state this limitation for demonstrations and use.

#### [S11-03] No assessed prioritization

**Severity:** 🟡 Recommendation
**File:** [arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md), [arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md), [arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md)
**Criterion:** Rank risks by priority
**Quotation:** “If we fail to implement a working integration, we cannot use the solution with existing frontends.”

**Finding:** No risk is assessed for likelihood or impact. Owners and review dates are missing.

**Suggested change:**
> **Assessment and management:** For each risk, document likelihood, impact, justified priority, owner, mitigation status, and next review date. Mark pending assessments as “open.” Sort the overview by priority.

#### [S11-04] Historical context has no current status

**Severity:** 🟡 Recommendation
**File:** [arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md#L5), [arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md#L18)
**Criterion:** Distinguish current risks from historical ones
**Quotation:** “Nothing at all is known about communication protocols.”; “If no working version is available for the talks in March and May 2011 […]”

**Finding:** The 2011 baseline is not marked as historical, although XBoard integration (ADR 9.1) and deployment are now documented.

**Suggested change:**
> **Time frame:** The risk description refers to the design and presentations in 2011. **Current status:** XBoard integration has been implemented (ADR 9.1, section 5.2); the risk is largely mitigated. Residual risks: incomplete protocol coverage (5.2) and frontends that only integrate *.exe files (7.1).

#### [S11-05] Frontend measure lacks evidence and remaining scope

**Severity:** 🟡 Recommendation
**File:** [arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md#L20)
**Criterion:** Specify measures
**Quotation:** “A proof of concept will give us confidence as early as possible.”

**Finding:** The PoC scope, success criterion, and result are missing. See also KRQ-04.

**Suggested change:**
> The integration proof documents the frontend, operating system, and Java versions, as well as startup, protocol initialization, move exchange, and shutdown. K01 is the success criterion: integration without programming effort within ten minutes. For frontends requiring an EXE, provide a tested wrapper or state that they are unsupported.

#### [S11-06] Playing-strength tests detect problems but do not address them

**Severity:** 🟡 Recommendation
**File:** [arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md#L19)
**Criterion:** Actionable risk reduction
**Quotation:** “This at least allows us to find out early how the Engine is performing.”

**Finding:** Responses to failed tests are missing, as is a reference to the memory and GC drawbacks in ADR 9.2.

**Suggested change:**
> As a minimum, use F02–F04 and E01 from 10.2 with documented test positions, search configuration, and reference hardware. If tests fail, improve search or position evaluation deliberately (e.g. Alpha-Beta, section 4.3). The residual risk of immutable position objects includes increased memory use and GC load, as described in ADR 9.2.

#### [S11-07] Scope of risk identification is not traceable

**Severity:** 🟡 Recommendation
**File:** [arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md#L5)
**Criterion:** Consider stakeholder, interface, process, and data perspectives
**Quotation:** “There is no experience with chess programming.”

**Finding:** The stakeholders involved and the analyses underlying the risk list are not documented.

**Suggested change:**
> **Risk identification:** In the next risk review, involve the architecture/development leads and the person responsible for presentations. Review frontend interfaces, demonstration workflows, starting positions, game history, and book data. Record the date, participants, and new or accepted risks.

---

### Section 12: Glossary

*Review scope: 24 glossary terms in community `c-s12`, plus a cross-section terminology review. The glossary is concise and tabular.*

#### [S12-01] Ambiguous technical terms and building-block names

**Severity:** 🟡 Recommendation
**File:** [arc-doc/12-Glossary/12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L9)
**Criterion:** Disambiguate homonyms
**Quotation:** “Engine […] term for the part of a chess program that calculates moves.”

**Finding:** Several terms have multiple meanings: “Engine” refers both to DokChess as a whole and to subsystem 5.4. “Opening” is both a game phase and a building block; “XBoard protocol” is both a standard and a subsystem.

**Suggested change:**
> | Engine | Also chess engine: software that calculates chess moves, typically without its own graphical user interface. DokChess as a whole is a chess engine. Within its architecture, “Engine subsystem” refers to the stateful move-calculation building block in section 5.4. |
> | Opening | The first phase of a chess game. Distinguish this from DokChess's “Opening” subsystem in section 5.5. |
> | XBoard protocol | Text-based communication protocol between chess frontends and engines; also called the WinBoard protocol or Chess Engine Communication Protocol (CECP). The DokChess subsystem of the same name in section 5.2 implements this protocol. |

#### [S12-02] Position and move are not sufficiently distinguished

**Severity:** 🟡 Recommendation
**File:** [arc-doc/12-Glossary/12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L14)
**Criterion:** Define key domain terms; consistency with S8
**Quotation:** “Half-move […] In contrast to a sequence of a white and a black move, which, for example, is counted as one move when numbering games.”

**Finding:** In the [domain model](arc-doc/08-Cross-cutting-Concepts/08-02-Domain-Model.md#L25), `Zug` denotes one player's action. “Position” is missing from the glossary entirely.

**Suggested change:**
> | Position | Game state defined by piece placement, side to move, castling rights, and possibly an en passant opportunity. Represented in DokChess by the immutable `Stellung` class; see section 8.2. |
> | Move | In the DokChess domain model, one player's action (a half-move), described by source and destination squares and, where applicable, the promotion piece. In game notation, however, a move consists of one white and one black half-move. |

#### [S12-03] Relevant computer-chess terms are missing

**Severity:** 🟡 Recommendation
**File:** [arc-doc/12-Glossary/12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md)
**Criterion:** Select important technical and domain-specific terms
**Quotation:** “piece-centric Bitboard representation” (W05); “material only […]” (4.3); “UCI Protocol (Universal Chess Interface)” (ADR 09-01)

**Finding:** These terms are relevant to representation, evaluation, and protocol decisions but are not explained in the glossary.

**Suggested change:**
> | Bitboard | Representation of a set of chessboard squares using 64 bits, one per square. Multiple bitboards can represent the positions of particular piece types and colors. |
> | Material | A player's available pieces and their relative values. A material-only evaluation compares these values without considering piece positions. |
> | UCI | Universal Chess Interface. A text-based communication protocol between a chess frontend and an engine; an alternative to the XBoard protocol. Not implemented in DokChess according to ADR 09-01. |

#### [S12-04] Rule definitions leave key conditions unspecified

**Severity:** 🟡 Recommendation
**File:** [arc-doc/12-Glossary/12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L4)
**Criterion:** Technically unambiguous definitions
**Quotation:** “for 50 moves […]”; “may capture it en passant”; “if the same position occurs at least for the third time”

**Finding:** The counting unit for the fifty-move rule, the time window for en passant, and a definition of when positions are considered identical are missing.

**Suggested change:**
> | Fifty-move rule | The player to move may claim a draw if each player has made 50 consecutive moves (100 half-moves in total) without a pawn move or capture. |
> | En passant | A special pawn capture immediately after an opposing pawn advances two squares from its starting position. A pawn on an adjacent file captures it on the square it passed over. This right exists only for the immediately following half-move. |
> | Threefold repetition | The player to move may claim a draw when the same position has occurred for the third time. Positions are identical only if the piece placement, side to move, castling rights, and en passant possibilities are the same. The occurrences need not be consecutive. |

#### [S12-05] Endgame is defined by piece types rather than material

**Severity:** 🟡 Recommendation
**File:** [arc-doc/12-Glossary/12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L8)
**Criterion:** Technically accurate definition
**Quotation:** “only a few piece types remain on the board”

**Finding:** Having few piece types is not a sufficient characteristic of an endgame; the decisive factor is reduced material.

**Suggested change:**
> | Endgame | The late phase of a chess game, typically with significantly reduced material. The transition from middlegame to endgame is not sharply defined. |

#### [S12-06] Minimax and Alpha-Beta imply overly broad guarantees

**Severity:** 🟡 Recommendation
**File:** [arc-doc/12-Glossary/12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L16)
**Criterion:** Understandable algorithm definitions; consistency with the solution strategy
**Quotation:** “determining the best move […] from all options available to both players”; “without reaching a different result”

**Finding:** The Minimax definition mentions neither the max/min principle nor the fixed search depth in [4.3](arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md#L7). Alpha-Beta preserves the evaluation value but does not necessarily return the same move.

**Suggested change:**
> | Minimax algorithm | Search method for two-player zero-sum games: the current player maximizes the evaluation value and the opponent minimizes it. DokChess searches the game tree to a fixed depth and evaluates the resulting positions. |
> | Alpha-Beta search | An optimization of Minimax that skips subtrees once they can no longer affect the Minimax value. At the same search depth and with the same evaluation function, this value is preserved; move selection may differ when moves have equal value. |

#### [S12-07] En prise is described too narrowly

**Severity:** 🟡 Recommendation
**File:** [arc-doc/12-Glossary/12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L7)
**Criterion:** Technically complete definition
**Quotation:** “beginner's mistake […] when it is moved to a square attacked by the opponent”

**Finding:** A piece can also be left en prise by moving its defender or overlooking a threat.

**Suggested change:**
> | Leaving a piece en prise | Unintentionally allowing a material loss through a bad move or an overlooked threat, for example by leaving a piece undefended and under attack or moving its defender away. |

#### [S12-08] Skewer is not sufficiently distinguished from a pin

**Severity:** 🟡 Recommendation
**File:** [arc-doc/12-Glossary/12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L23)
**Criterion:** Unambiguous definitions of related tactical motifs
**Quotation:** “forces the front piece of the two to move away”

**Finding:** The definition does not explain that the piece behind the front piece becomes vulnerable after it moves.

**Suggested change:**
> | Skewer | A tactical motif in which a bishop, rook, or queen attacks an opposing piece with another piece behind it on the same rank, file, or diagonal. If the front piece, typically the more valuable one, moves away, the piece behind it may be captured. |

#### [S12-09] Editorial errors and ordering

**Severity:** 🟢 Note
**File:** [arc-doc/12-Glossary/12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L22)
**Criterion:** Clarity and alphabetical order
**Quotation:** “chess variant in which the starting position […]”; ordering: “Endgame,” “Engine,” “en passant”

**Finding:** The entry has a grammatical error, “en passant” is misordered, and [00-00-Overview.md](arc-doc/00-Overview/00-00-Overview.md#L5) spells “Fischer” as “Fisher.”

**Suggested change:**
> | Chess960 | A chess variant developed by Bobby Fischer in which the starting position is selected from 960 possible arrangements. Also known as Fischer Random Chess. |

Additionally, place “en passant” before “Endgame” and write “Robert (“Bobby”) Fischer” in the overview.

---

## Cross-Section Conflicts

| Conflict dimension | Status | Findings |
|---|---|---|
| Quality thread (S1 ↔ S4 ↔ S10) | 🟡 | Strategic support for Z01/Z02 is missing. Time limits E01/E02 have no enforcement mechanism, and playing strength is supported only by tactical tests. W02/W03 cannot be verified. |
| Strategy ↔ Decisions (S4 ↔ S9) | 🟡 | Module architecture/DI, Reactive Extensions, and the search and format choices have no ADR. The general immutability rule is only partly covered by ADR 9.2. |
| Constraint compliance (S2 ↔ S4/S8/S9) | 🟡 | No violation is substantiated. Evidence is missing for laptop suitability, an IDE-independent Gradle build, and the CheckStyle check. |
| Context ↔ Building Blocks (S3 ↔ S5) | 🟡 | Draw offers are promised but unsupported. The endgame option is not labeled, and mediation of computer opponents is only inferable. |
| View consistency (S5 ↔ S6 ↔ S7) | 🟢 | The book lookup in S6 is not assigned to a deployment variant (S7 says “without opening book”). |
| Concepts ↔ Decisions (S8 ↔ S9) | 🟡 | The decisions to omit a DI framework, logging, and tracing, as well as the error contract, appear only in the concepts section; each lacks an ADR. |
| Risks ↔ Quality (S11 ↔ S1/S10) | 🔴 | Error and legality risks (F01/Z02 vs. 8.4) are missing from S11. Modifiability has no risk assessment, and understandability and K01 are not secured. |

### 1. Quality Thread (S1 ↔ S4 ↔ S10)

**Mapping matrix**

| Quality goal (S1.2), rank | Strategy approach (S4) | Scenario (S10) | Status |
|---|---|---|---|
| Analyzability, 1 | arc42 structure, domain model, German names, Javadoc; understandability over efficiency¹ | W01, W02, W03, W05 | ⚠️ Acceptance criteria are partly imprecise |
| Modifiability, 2 | Java, core interfaces, immutable objects, DI, test coverage; decomposition, algorithm replacement¹ | W04, W05, P01 | ✅ |
| Interoperability, 3 | XBoard, portable Java | K01 | ✅ |
| Acceptable playing strength, 4 | Opening books, Minimax, position evaluation, tactical integration tests | F02, F03, F04 | ⚠️ No evidence against opponents |
| Efficiency, 5 | Reactive Extensions, Alpha-Beta, efficient domain model, timing tests; reactive integration¹ | E01, E02 | ⚠️ Timing contract is incomplete |
| – | Chess-rule implementation (4.2) | F01 | ✅ Baseline requirement from 1.1 |
| – | No validation/recovery strategy | Z01, Z02 | ⚠️ |

¹ `evidence=inferred`

#### [KQS-01] Error-case promises lack strategic support

**Conflict type:** K4
**Severity:** 🟡 Warning
**Sections involved:** S4 ↔ S10 (S1.1)
**Affected files:**
- [arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md](arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md#L7) — “an implementation of the chess rules”
- [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L26) — Z01 “continues playing without errors”; Z02 “detects the situation and ends the game”

**Description:** The existence of a rules module does not explain how illegal inputs are detected or state changes prevented.

**Suggested resolution:** Add to S4.2:
> To meet Z01 and Z02, validate opponent moves and starting positions before passing them to the chess-rules component. For an illegal opponent move, leave the game state unchanged; the protocol integration reports the error and accepts a new move. For an illegal starting position, do not start move calculation and end the game with an error message.

#### [KQS-02] Time limits lack a clear scope and enforcement mechanism

**Conflict type:** K4/K5
**Severity:** 🟡 Warning
**Sections involved:** S1 ↔ S4 ↔ S10
**Affected files:**
- [arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md#L13) — “moves are calculated quickly”
- [arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md](arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md#L7) — “with a fixed search depth”
- [arc-doc/04-Solution-Strategy/04-04-Integration.md](arc-doc/04-Solution-Strategy/04-04-Integration.md#L13) — “a user can, for example, force an immediate move”
- [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L24) — E01: five seconds; E02: ten seconds for the first move

**Description:** A fixed search depth does not limit runtime. Manually forcing a move does not guarantee automatic compliance with a deadline. It is also unclear whether E02 is intended as an exception to E01.

**Suggested resolution:** Add to S10 (see S10-01) and describe the approach in S4.4:
> The Engine automatically monitors the applicable time budget (E01/E02), keeps a legal fallback move available, and ends the search before the output deadline expires.

#### [KQS-03] Isolated tactical scenarios do not substantiate the playing-strength goal

**Conflict type:** K5
**Severity:** 🟡 Warning
**Sections involved:** S1 ↔ S4 ↔ S10
**Affected files:**
- [arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md#L12) — “reliably beat weak opponents and at least challenge casual players”
- [arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md](arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md#L17) — “DokChess achieves acceptable playing strength, as demonstrated by running the corresponding scenarios”
- [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L21) — F02–F04

**Description:** The claim in S4.2 goes beyond the evidence described.

**Suggested resolution:** Adjust S4.2 and add F05 as described in S10-02:
> F02–F04 test minimum tactical abilities; the opponent-related playing-strength goal is additionally assessed through scenario F05 (games against reference opponents).

#### [KQS-04] Discoverability promises cannot be checked reproducibly

**Conflict type:** K5
**Severity:** 🟡 Warning
**Sections involved:** S1 ↔ S4 ↔ S10
**Affected files:**
- [arc-doc/04-Solution-Strategy/04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md#L9) — “architecture overview structured according to arc42”; “module, class, and method names in German”
- [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L14) — W02 “immediately”; W03 “without detours or outside help”

**Description:** “Immediately” and “without detours” do not provide reproducible acceptance criteria for whether the strategy approaches are effective.

**Suggested resolution:** Specify W02/W03 as in S10-03 (60 seconds per chapter; two minutes per level 1 module).

---

### 2. Strategy ↔ Decisions (S4 ↔ S9)

**Mapping matrix**

| Strategic approach (S4) | Decision (S9) | Status |
|---|---|---|
| XBoard protocol; stdin/stdout instead of a custom GUI | ADR 09-01 | ✅ |
| Immutable position | ADR 09-02 | ✅ |
| Immutability of all domain classes | ADR 09-02 covers only `Stellung` | 🔲 KSE-04 |
| Parallel Minimax | ADR 09-02 (further development) | ✅ |
| Core abstractions, decomposition, Dependency Injection | – | 🔲 KSE-01 |
| Reactive Extensions, reactive integration | – | 🔲 KSE-02 |
| Polyglot; Minimax, material evaluation, Alpha-Beta | – | 🔲 KSE-03 |

#### [KSE-01] Pluggable module architecture has no documented decision

**Conflict type:** K4 – strategy without a decision record
**Severity:** 🟡 Warning
**Sections involved:** S4 ↔ S9
**Affected files:**
- [arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md](arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md#L12) — “All parts are abstracted by interfaces, and implementations are assembled using Dependency Injection”
- [arc-doc/09-Architecture-Decisions/09-01-Integration.md](arc-doc/09-Architecture-Decisions/09-01-Integration.md#L55) — “without changing the Engine itself”

**Description:** ADR 09-01 assumes pluggability but decides only on the protocol.

**Suggested resolution:** Add a proposed ADR to S9 and link to it from S4.2:
> **Status: Proposed. Context:** Protocols, opening formats, and chess algorithms should be independently replaceable and testable. **Decision:** Couple the four main components through interfaces and assemble them using Dependency Injection. **Consequences:** Replacement and isolated testing are easier; additional interfaces and explicit wiring are required.

#### [KSE-02] Reactive integration has no decision record of its own

**Conflict type:** K4
**Severity:** 🟡 Warning
**Sections involved:** S4 ↔ S9
**Affected files:**
- [arc-doc/04-Solution-Strategy/04-04-Integration.md](arc-doc/04-Solution-Strategy/04-04-Integration.md#L11) — “integrated using a reactive approach (‘Reactive Extensions’)”
- [arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md#L50) — “Better suitability for concurrent execution.”

**Description:** Immutability supports concurrency but does not justify choosing Reactive Extensions.

**Suggested resolution:**
> **Status: Proposed. Context:** Frontend commands must remain processable while moves are being calculated. **Decision:** Integrate the Engine using Reactive Extensions; report newly found better moves as events. Do not use a blocking integration. **Consequences:** Event ordering, search cancellation, and error forwarding need explicit rules (see S08-01, S08-02).

#### [KSE-03] Game strategy lacks traceable selection decisions

**Conflict type:** K4
**Severity:** 🟡 Warning
**Sections involved:** S4 ↔ S9
**Affected files:**
- [arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md](arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md#L5) — “Polyglot Opening Book”; “Minimax algorithm with fixed search depth”; evaluation “based solely on material”
- [arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md#L44) — only immutability is decided

**Description:** The format, search, and evaluation choices are not justified as decisions.

**Suggested resolution:**
> **Search strategy – Status: Proposed:** Use sequential Minimax with fixed search depth and material-only evaluation as an understandable reference; provide Alpha-Beta and parallel Minimax as replaceable extension examples.
> **Opening format – Status: Proposed:** Integrate opening knowledge through a replaceable Polyglot adapter, since Polyglot is the only commonly used non-proprietary format (5.5, convention 2.3).

#### [KSE-04] General immutability rule is only partly covered by the ADR

**Conflict type:** K4 – incomplete decision record
**Severity:** 🟢 Note
**Sections involved:** S4 ↔ S9
**Affected files:**
- [arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md](arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md#L23) — “Like all other domain classes, it is immutable”
- [arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md#L44) — “the immutable variant for `Stellung`”

**Description:** There is no contradiction, but the decision's scope is unclear. Also, the link titles in 4.2/4.4 differ from the ADR titles (“Are position objects mutable or not?” and “How does the Engine communicate with the outside world?” instead of “09-02 Position Objects…” and “09-01 Frontend Integration”).

**Suggested resolution:**
> The position is immutable; decision 9.2 documents this choice and its consequences. The other domain classes are also immutable; this broader design rule is described in section 8.2.

---

### 3. Constraint Compliance (S2 ↔ S4/S8/S9)

**Result:** No constraint violation is substantiated, but there are three evidence gaps. FEN notation and XBoard commands are standardized exchange syntax and do not violate the German naming convention. English ADR headings and transliterated umlauts in the ADRs also do not violate the naming convention.

| Constraint (S2) | S4 | S8 | S9 | Status |
|---|---|---|---|---|
| Moderate hardware | ❓ | ❓ | ❓ | 🟡 KRC-01 |
| Windows desktop operation | ✅ | ✅ | ✅ | ✅ |
| Implementation in Java | ✅ | ✅ | ✅ | ✅ |
| Third-party software available at no cost | ✅ | ✅ | ✅ | ✅ |
| IDE-independent Gradle build | ❓ | ❓ | — | 🟡 KRC-02 |
| JUnit annotation style | ✅ | ✅ | — | ✅ |
| arc42 template 6.0, German identifiers, open chess formats | ✅ | ✅ | ✅ | ✅ |
| Java Coding Conventions / CheckStyle | — | ❓ | — | 🟡 KRC-03 |

#### [KRC-01] Laptop suitability is not substantiated despite efficiency trade-offs

**Conflict type:** K4 – suspected implicit violation
**Severity:** 🟡 Warning
**Sections involved:** S2 ↔ S4 / S8 / S9
**Affected files:**
- [arc-doc/02-Constraints/02-01-Technical-Constraints.md](arc-doc/02-Constraints/02-01-Technical-Constraints.md#L7) — “operation of the solution on a commercially available standard laptop”
- [arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md](arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md#L16) — “at the expense of efficiency”
- [arc-doc/08-Cross-cutting-Concepts/08-07-Testability.md](arc-doc/08-Cross-cutting-Concepts/08-07-Testability.md#L39) — “The success of these tests depends on the hardware used.”
- [arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md#L50) — “approximately 30 percent longer runtime”; “Higher memory usage”

**Description:** Compliance cannot be checked using relative runtime figures without reference hardware.

**Suggested resolution:** Add to S8.7 and reference it in ADR 9.2:
> Compliance with S2.1 is tested on a documented, commercially available standard laptop. The evidence specifies the CPU, RAM, Windows and JVM versions, JVM memory limit, search algorithm and depth, measured response times, and maximum memory usage including the frontend.

#### [KRC-02] Mandatory IDE-independent Gradle build has no implementation plan

**Conflict type:** K4
**Severity:** 🟡 Warning
**Sections involved:** S2 ↔ S4 / S8
**Affected files:**
- [arc-doc/02-Constraints/02-02-Organizational-Constraints.md](arc-doc/02-Constraints/02-02-Organizational-Constraints.md#L10) — “However, the software must also be buildable using Gradle alone, without an IDE.”
- [arc-doc/08-Cross-cutting-Concepts/08-07-Testability.md](arc-doc/08-Cross-cutting-Concepts/08-07-Testability.md#L14) — integration tests under `src/integTest`

**Description:** S4, S8, and S9 do not name Gradle tasks, prerequisites, or how integration tests are included.

**Suggested resolution:** Add to S8.7:
> Under S2.2, DokChess must be buildable from a clean checkout using Gradle alone, without Eclipse or IntelliJ. The build documentation specifies the required JDK and Gradle versions and the commands for compilation, packaging, unit tests, and integration tests in `src/integTest`.

#### [KRC-03] Required CheckStyle check is not included in the test concept

**Conflict type:** K3 – convention compliance is unchecked
**Severity:** 🟡 Warning
**Sections involved:** S2 ↔ S8
**Affected files:**
- [arc-doc/02-Constraints/02-03-Conventions.md](arc-doc/02-Constraints/02-03-Conventions.md#L8) — “checked using CheckStyle”
- [arc-doc/08-Cross-cutting-Concepts/08-07-Testability.md](arc-doc/08-Cross-cutting-Concepts/08-07-Testability.md#L9) — only JUnit tests are described

**Description:** JUnit does not replace CheckStyle.

**Suggested resolution:** Add to S8.7:
> In addition to JUnit tests, CheckStyle checks Java source code according to S2.3. Version the rule configuration, tool version, and Gradle invocation; rule violations cause the check to fail.

---

### 4. Context ↔ Building Blocks (S3 ↔ S5)

| External partner | S3 | S5 | Status |
|---|---|---|---|
| Human opponent | Moves and draw offers | XBoard Protocol (inferred) | 🟡 Draw offers unsupported |
| Computer opponent | Alternative to human opponent | XBoard Protocol (inferred) | 🟡 Mediation not described |
| Openings | Optional knowledge provider | Opening (inferred) | ✅ |
| Endgames | Optional in business context, not implemented technically | – | 🟡 |
| XBoard client | External frontend | XBoard Protocol (explicit) | ✅ |
| Polyglot Opening Book | Optional, read-only file | Opening (explicit) | ✅ |

#### [KKB-01] Draw offers are promised but unsupported

**Conflict type:** K1 – context interface is only partly implemented
**Severity:** 🟡 Warning
**Sections involved:** S3 ↔ S5
**Affected files:**
- [arc-doc/03-Context-and-Scope/03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L13) — “through their moves or through draw offers”
- [arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md#L35) — unsupported: “draw offers and resignation by the other side”

**Description:** The responsible building block explicitly does not support the exchange described in S3. See also S03-01.

**Suggested resolution:**
> DokChess and its opponent primarily exchange moves. Draw offers are part of the business communication requirements but are not supported by the current implementation (see section 5.2, “Open Points”). This limitation also applies to computer opponents.

#### [KKB-02] Endgame partner is not labeled as a future option

**Conflict type:** K1 – context partner has no building-block mapping
**Severity:** 🟡 Warning
**Sections involved:** S3 ↔ S5
**Affected files:**
- [arc-doc/03-Context-and-Scope/03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L33) — “Instead, one can be connected (optionally)”
- [arc-doc/03-Context-and-Scope/03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md#L21) — “omitted for reasons of effort”
- [arc-doc/05-Building-Block-View/05-01-Level-1.md](arc-doc/05-Building-Block-View/05-01-Level-1.md#L5) — vier Subsysteme, kein Endspieladapter

**Description:** The presentation is inconsistent, but there is no implementation defect. See also S03-04.

**Suggested resolution:**
> Endgame databases are exclusively a future extension option. The current system has no technical integration, assigned building block, or external port at level 1.

#### [KKB-03] Technical mediation of computer opponents is only inferable

**Conflict type:** K1 – incomplete explicit interface mapping
**Severity:** 🟡 Warning
**Sections involved:** S3 ↔ S5
**Affected files:**
- [arc-doc/03-Context-and-Scope/03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L17) — “also play against another Engine”
- [arc-doc/03-Context-and-Scope/03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md#L11) — only “integration with human players”
- [arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md#L7) — “communication with a client”

**Description:** Only 8.3 confirms mediation through a frontend. The mapping is missing from S3 and S5. See also S03-03.

**Suggested resolution:** Add to S3.2 and S5.2:
> In games against another chess engine, an external chess frontend mediates communication. From DokChess's perspective, this frontend remains the XBoard client; no separate direct interface to the computer opponent is intended.

---

### 5. View Consistency (S5 ↔ S6 ↔ S7)

| Building block | S5 | S6 | S7 | Status |
|---|---|---|---|---|
| XBoard Protocol | 5.2 | explicit | DokChess.jar | ✅ |
| Chess Rules | 5.3 | explicit | DokChess.jar | ✅ |
| Engine | 5.4 | explizit | DokChess.jar | ✅ |
| Opening | 5.5 | explicit (`liefereZug : null`) | in JAR; operation without book | 🟢 KSV-01 |
| Move Search / Position Evaluation | 5.7 / 5.8 | inferred, behind Engine | through Engine/JAR | ✅ refinement |

There are no findings for K1–K3, K5, or K6: there are no unknown or orphaned building blocks, and responsibilities and abstraction levels are consistent.

#### [KSV-01] Optional book lookup is not assigned to a deployment variant

**Conflict type:** K4 – missing usage condition
**Severity:** 🟢 Note
**Sections involved:** S5 ↔ S6 ↔ S7
**Affected files:**
- [arc-doc/05-Building-Block-View/05-04-Engine.md](arc-doc/05-Building-Block-View/05-04-Engine.md#L7) — “the opening book, however, is optional”
- [arc-doc/06-Runtime-View/06-01-Move-Calculation.md](arc-doc/06-Runtime-View/06-01-Move-Calculation.md#L17) — “That is not the case in the example.”
- [arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md#L5) — “without an opening book”

**Description:** S6 shows a configured book with no match, while S7 shows operation without a book. Both are valid configurations, but are not labeled as such.

**Suggested resolution:** Replace the relevant text in S6:
> The walkthrough shows the variant with a configured opening book. The Engine first queries it through `liefereZug`; in the example, it returns `null`, after which move search begins. No opening book is configured in the Windows deployment in section 7.1, so that lookup is omitted.

In the sequence diagram, mark the lookup as `opt [opening book configured]`.

---

### 6. Concepts ↔ Decisions (S8 ↔ S9)

| Element | Section | Correctly mapped? | Result |
|---|---|---|---|
| Dependencies | S8.1 | Partly | Omitting a framework is a decision (KKE-01) |
| Domain model | S8.2 | Yes | `based_on` ADR 9.2 is explicit |
| User interface | S8.3 | Yes | `based_on` ADR 9.1 is explicit |
| Validation | S8.4 | Yes | Consistent with ADR 9.1 |
| Error handling | S8.5 | Yes, decision record is missing | KKE-03 |
| Logging/tracing | S8.6 | Partly | Deliberate omission is a decision (KKE-02) |
| Testability | S8.7 | Yes | – |

#### [KKE-01] Framework omission is decided only in the concept

**Conflict type:** K2 – misclassification
**Severity:** 🟡 Warning
**Sections involved:** S8 ↔ S9
**Affected files:**
- [arc-doc/08-Cross-cutting-Concepts/08-01-Dependencies.md](arc-doc/08-Cross-cutting-Concepts/08-01-Dependencies.md#L12) — “DokChess does not use a dedicated DI framework”; “no annotation-driven configuration”

**Description:** System-wide omission of a framework is a choice among alternatives. The corresponding ADR is missing.

**Suggested resolution:**
> **Title:** Framework-independent module wiring. **Status:** Proposed. **Context:** DokChess should support alternative module implementations and freely selected DI solutions. **Alternatives:** Manual wiring or mandatory integration of a DI framework. **Decision:** Use setter injection without requiring a DI framework or framework-specific annotations; wiring is limited to glue code and tests. **Consequences:** Spring or CDI can be added; the default wiring must be maintained manually. Implementation: section 8.1.

#### [KKE-02] Omission of internal logging and tracing appears in the concepts section

**Conflict type:** K2 – misclassification
**Severity:** 🟡 Warning
**Sections involved:** S8 ↔ S9
**Affected files:**
- [arc-doc/08-Cross-cutting-Concepts/08-06-Logging.md](arc-doc/08-Cross-cutting-Concepts/08-06-Logging.md#L10) — “no fine-grained logging output; solutions such as log4j are not used”; “implementation of communication protocol tracing […] was omitted”

**Description:** Two deliberate architecture decisions are stated here without ADRs.

**Suggested resolution:**
> **Title:** Diagnostics without internal logging or protocol tracing. **Status:** Proposed. **Decision:** DokChess implements neither fine-grained internal logging nor its own communication-protocol tracing, and does not include a logging library. **Consequences:** No additional dependencies; internal operations are less visible during runtime errors; communication diagnostics require a frontend. Section 8.6 describes the diagnostic approach.

#### [KKE-03] Cross-module error contract lacks a decision record

**Conflict type:** K4 – missing decision
**Severity:** 🟡 Warning
**Sections involved:** S8 ↔ S9
**Affected files:**
- [arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md](arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md#L7) — “Runtime Exceptions,” “onError”; Checked Exceptions “should be wrapped”
- [arc-doc/09-Architecture-Decisions/09-01-Integration.md](arc-doc/09-Architecture-Decisions/09-01-Integration.md#L50) — protocol choice only

**Description:** The error contract also applies to extensions and therefore determines cross-module interfaces.

**Suggested resolution:**
> **Title:** Unified error contract for subsystems. **Status:** Proposed. **Alternatives:** Checked exceptions, result objects, or runtime exceptions with an asynchronous error channel. **Decision:** Synchronous calls report errors using runtime exceptions; checked exceptions are wrapped. Asynchronous move calculation also reports through `onError`. The XBoard subsystem translates errors into `tellusererror`. **Consequences:** Extensions must follow this contract; displaying an error does not guarantee that the game state remains valid.

---

### 7. Risks ↔ Quality (S11 ↔ S1/S10)

| Quality goal, rank | Threatening risks | Measures | Status |
|---|---|---|---|
| Analyzability, 1 | 11.1¹, 11.3 | PoC; chess puzzles | ⚠️ Understandability is not specifically secured |
| Modifiability, 2 | – | – | ⚠️ Blind spot |
| Interoperability, 3 | 11.1¹ | PoC¹ | ⚠️ No evidence for K01 |
| Functional suitability, 4 | 11.2¹, 11.3 | Scope reduction; F02–F04 tests¹ | ⚠️ Legality risks are missing |
| Efficiency, 5 | 11.3 | Scenarios/tests¹ | ⚠️ Partly |

¹ `evidence=inferred`

#### [KRQ-01] Error and legality risks are missing despite documented limitations

**Conflict type:** K4 – implicit risk not documented
**Severity:** 🔴 Critical
**Sections involved:** S10 ↔ S11 (S8 as evidence)
**Affected files:**
- [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L19) — F01 “responds with one of these moves”; Z02 “detects the situation and ends the game”
- [arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md](arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md#L12) — “but not whether the position is legal”; “In the worst case, the Engine responds with an illegal move.”
- [arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md](arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md#L17) — “DokChess then continues ‘normally’”
- [arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md#L3) — considers only implementation scope

**Description:** The architecture itself documents that F01 and Z02 are at risk, but S11 does not treat this as a risk. Z02 (“ends the game”) directly conflicts with 8.4 (no legality check) and 8.5 (continues operation). See also S11-01.

**Suggested resolution:** Add to S11 (see S11-01) and mark Z02 “not met” until implemented:
> **Risk: Invalid input or book moves violate F01/Z01/Z02.** Measures: validate the position before starting a search, check every book move for legality, and verify Z01/Z02 with integration tests including state checks. Until implemented, Z02 in particular remains unmet.

#### [KRQ-02] High-priority modifiability has no risk assessment

**Conflict type:** K1 – blind spot
**Severity:** 🟡 Warning
**Sections involved:** S1 ↔ S10 ↔ S11
**Affected files:**
- [arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md#L10) — “can be implemented and integrated into the solution easily”
- [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L16) — W04, W05 “at most one week”

**Description:** The second-highest-priority goal has no associated risk. According to ADR 9.2, “all modules” depend on the position interface, which puts W05 at risk.

**Suggested resolution:**
> **Risk: Extensions require changes to existing code or exceed W05.** Modifiability and W04, W05, and P01 are affected. Measures: integrate an alternative evaluation and an additional protocol adapter without changing existing code; conduct the Bitboard replacement as a time-boxed experiment and record the effort.

#### [KRQ-03] Playing-strength tests do not sufficiently protect the most important quality goal

**Conflict type:** K2 – partially unmitigated quality risk
**Severity:** 🟡 Warning
**Sections involved:** S1 ↔ S10 ↔ S11
**Affected files:**
- [arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md#L5) — “competing goals”; the measure covers only playing-strength test cases
- [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L12) — W01 “within 15 minutes”

**Description:** Risk 11.3 explicitly also threatens accessibility, but the measures test only playing strength.

**Suggested resolution:** Add to 11.3:
> Test understandability independently of playing strength: people in the intended target group complete W01–W03 without assistance. Adopt playing-strength optimizations only if the understandability test continues to pass.

#### [KRQ-04] Integration PoC does not demonstrably support the ten-minute promise

**Conflict type:** K4
**Severity:** 🟡 Warning
**Sections involved:** S10 ↔ S11
**Affected files:**
- [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L18) — K01 “completed and tested within ten minutes”
- [arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md#L20) — “A proof of concept will give us confidence as early as possible.”

**Description:** The PoC result and residual risk for K01 are missing. See also S11-05.

**Suggested resolution:** Add to 11.1:
> **Residual risk:** Even with a working protocol integration, setup may fail to meet K01. Extend the PoC with a setup test using a representative frontend; document the frontend version, time required, and result.

---

## Conflict Map

| Section | Involved in conflicts |
|---|---|
| S4 — Solution Strategy | 10 |
| S9 — Architecture Decisions | 8 |
| S10 — Quality Requirements | 8 |
| S8 — Cross-cutting Concepts | 7 |
| S1 — Introduction and Goals | 6 |
| S5 — Building-Block View | 4 |
| S11 — Risks | 4 |
| S2 — Constraints | 3 |
| S3 — Context and Scope | 3 |
| S6 — Runtime View | 1 |
| S7 — Deployment View | 1 |

## Summary

| Category | Count |
|---|---|
| 🔴 Critical findings | 6 |
| 🟡 Warnings / recommendations | 72 |
| 🟢 Notes | 8 |

Breakdown: The section reviews contain 5 🔴, 53 🟡, and 6 🟢, for 64 findings total. The conflict analysis found 1 🔴, 19 🟡, and 2 🟢, for 22 conflicts total. Several findings describe the same issue from different perspectives and are cross-referenced:
- Draw offers: S03-01, S05-01, KKB-01
- Time limits: S10-01, KQS-02
- Playing strength: S01-02, S10-02, KQS-03
- Validation: S11-01, KRQ-01, S10-06

### Recommendations

1. **Record the validation risk and resolve Z02** (S11-01, KRQ-01, S10-06, S08-02): Add risk 11.4, “Unchecked input data.” Resolve the contradiction between Z02 (“detects … and ends the game”) and 8.4/8.5 (“does not check whether the position is legal,” “continues operating”). Either implement validation and document it in 8.4 or explicitly mark Z02 as unmet.
2. **Accurately report technical debt from omitted draw rules** (S11-02, S01-01): Replace the claim in 11.2 that there are “no [consequences] for correctness.” Make the conflict with “Complete implementation of the FIDE chess rules” (1.1) explicit.
3. **Align context promises with implementation scope** (S03-01, S05-01, KKB-01..03): Mark draw offers, resignation, time control, and chess variants as unsupported in 3.1/3.2. Label endgames as a future option only and describe computer opponents as being mediated by a frontend.
4. **Define the E01/E02 timing contract clearly** (S10-01, KQS-02, S07-03, KRC-01, S09-02): Define scope (first move vs. subsequent moves), measurement points, and reference hardware. Describe an automatic time-budget mechanism in S4.
5. **Operationalize playing strength over full games** (S10-02, KQS-03, S01-02): Add F05 with reference opponents and a win-rate criterion, and qualify the claim in 4.2 accordingly.
6. **Add the missing ADRs** (KSE-01..03, KKE-01..03): Create concise Nygard ADRs for module architecture/DI, Reactive Extensions, search and evaluation strategy, Polyglot format, omitting a DI framework, omitting logging, and the error contract. In ADR 9.1, distinguish the 2011 decision year from the 2026 transcription date (S09-01).
7. **Standardize terminology** (S04-01, S12-01, S12-02): Align “Attractive Playing Strength (Attractiveness)” in 4.1 with 1.2. Disambiguate glossary homonyms and add “Position” and “Move.”
8. **Close runtime and concept gaps** (S06-01..03, S08-01, S08-03): Add cancellation, error, and book-hit scenarios; define concurrency rules; and reserve stdout for the protocol.
9. **Update risk management** (S11-03..07, KRQ-02..04): Assess risks, mark their status relative to 2011, and add a modifiability risk (W04/W05/P01) and the residual K01 risk.
10. **Document evidence for constraints** (KRC-02, KRC-03, S02-06, S07-04): Document the IDE-independent Gradle build, CheckStyle configuration, and startup script using `java.exe` and a JAR path relative to the script.
