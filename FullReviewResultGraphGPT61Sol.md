# arc42 Documentation Review

## Review basis

- **Date:** 2026-10-06.
- **Scope:** Full review of all twelve arc42 sections and all seven conflict dimensions in [arc-doc](arc-doc/).
- **Analysis mode:** GRAPH MODE. Layout: multi-folder; 38 section files, one overview file, and one license file. No sections are missing.
- **Graph:** [.arc42-graph_demo_results/FullReviewRunGPT61Sol/arc-doc.graphml](.arc42-graph_demo_results/FullReviewRunGPT61Sol/arc-doc.graphml), with its [manifest](.arc42-graph_demo_results/FullReviewRunGPT61Sol/arc-doc.manifest.json) and [extraction](.arc42-graph_demo_results/FullReviewRunGPT61Sol/arc-doc.extraction.json).
- **Graph availability:** No graph existed at the expected path. It was rebuilt solely from the current documentation, including its diagrams. The build script and independent schema/manifest validation completed successfully: 159 nodes, 458 edges, 0 errors, 0 warnings. The 55 informational notes concern nodes without semantic connections, not documentation deficiencies.
- **Evidence:** 81 explicit, 366 structural, and 11 inferred edges. Inferred relations are not explicit commitments. Missing graph edges were not treated as evidence of missing documentation.
- **Method:** Twelve specialized section agents and seven specialized conflict agents, followed by consolidation and targeted source verification of contradictory or uncertain claims. The analysis remained graph-based; original text and diagrams were used for verification, not as the basis for a separate full file review.
- **Independence:** No existing review results were read, either from `.arc42-graph_demo_results` or the repository root. This report does not include source-code review or claim that functional tests were actually run.

**Overall status: 🔴.** Three directly supported issues take priority: a promise of complete FIDE rules despite explicitly omitted draw rules; Z02 despite the lack of starting-position validity checks; and F01 despite the possibility of invalid opening-book moves. These are contradictions in the documentation, not proven implementation defects.

### Section mapping

| Section | Source | Files |
|---|---|---:|
| S1 | [Introduction and Goals](arc-doc/01-Introduction-and-Goals/) | 3 |
| S2 | [Constraints](arc-doc/02-Constraints/) | 3 |
| S3 | [Context and Scope](arc-doc/03-Context-and-Scope/) | 2 |
| S4 | [Solution Strategy](arc-doc/04-Solution-Strategy/) | 4 |
| S5 | [Building Block View](arc-doc/05-Building-Block-View/) | 8 |
| S6 | [Runtime View](arc-doc/06-Runtime-View/) | 1 |
| S7 | [Deployment View](arc-doc/07-Deployment-View/) | 1 |
| S8 | [Cross-cutting Concepts](arc-doc/08-Cross-cutting-Concepts/) | 7 |
| S9 | [Architecture Decisions](arc-doc/09-Architecture-Decisions/) | 2 |
| S10 | [Quality Requirements](arc-doc/10-Quality-Requirements/) | 2 |
| S11 | [Risks and Technical Debt](arc-doc/11-Risks-and-Technical-Debt/) | 3 |
| S12 | [Glossary](arc-doc/12-Glossary/12-01-Introduction.md) | 2 |

## Overall summary

The statuses in this table follow the section-level findings. Cross-section contradictions are also listed in the conflict table and contribute to the overall status.

| Section | Status | Findings |
|---|---|---|
| 1. Introduction and Goals | 🔴 | The promise of complete FIDE coverage conflicts with documented exceptions; add stakeholder expectations. |
| 2. Constraints | 🟡 | Clarify date of applicability, binding force, hardware profile, and consequences. |
| 3. Context and Scope | 🟡 | Clarify data flows and computer-opponent integration; distinguish draw offers from supported scope. |
| 4. Solution Strategy | 🟡 | Use a consistent playing-strength goal; explain the efficiency trade-off and format choices. |
| 5. Building Block View | 🟡 | Explain the decomposition and narrow the description of FIDE support. |
| 6. Runtime View | 🟡 | Add cancellation and late search events as a runtime scenario. |
| 7. Deployment View | 🟡 | Explain the startup mechanism and reference environment. |
| 8. Cross-cutting Concepts | 🟡 | Add building-block references and clarify limits on continuing after errors. |
| 9. Architecture Decisions | 🟡 | Contextualize the historical frontend matrix and performance measurement basis. |
| 10. Quality Requirements | 🟡 | Improve measurability and reproducibility of selected scenarios. |
| 11. Risks and Technical Debt | 🟡 | Complete ratings, statuses, and verifiable mitigations. |
| 12. Glossary | 🟡 | Refine three definitions and add two central terms. |

## Section reviews

### Section 1: Introduction and Goals

The requirements overview, five roughly prioritized quality goals, and stakeholder table are present. All five goals have strategy approaches and quality scenarios. Additional requirements do not necessarily need to be added to the five prioritized quality goals.

#### [S01-01] Complete FIDE rules conflict with the described scope

**Severity:** 🔴 Critical  
**File:** [Requirements Overview](arc-doc/01-Introduction-and-Goals/01-01-Requirements-Overview.md)  
**Criterion:** An accurate and consistent requirements overview.

**Finding:** `s01-req-fide-regeln` requires “full implementation of the FIDE chess rules.” However, [Game Rules](arc-doc/05-Building-Block-View/05-03-Game-Rules.md) explicitly exclude draw detection other than stalemate, especially the 50-move rule and threefold repetition. The contradiction was verified in both source files.

**Proposed change:** If keeping the described implementation scope, replace the feature entry:
> FIDE chess rules are supported with documented exceptions: the 50-move rule and threefold repetition are not currently detected; other draw cases besides stalemate are also not covered (see section 5.3).

#### [S01-02] Add human players as stakeholders

**Severity:** 🟡 Recommendation  
**File:** [Stakeholders](arc-doc/01-Introduction-and-Goals/01-03-Stakeholders.md)  
**Criterion:** Identify relevant user groups and their expectations.

**Finding:** The four stakeholder nodes list architects, developers, Stefan Zörner, and oose. `s03-partner-mensch`, K01, and E02 describe human players, but this user group is absent from the stakeholder list.

**Proposed change:** Add a table row:
> | Human players | Play against DokChess; expectations for playing strength and game experience: TODO, clarify with the user group. |

#### [S01-03] State oose's expectations

**Severity:** 🟡 Recommendation  
**File:** [Stakeholders](arc-doc/01-Introduction-and-Goals/01-03-Stakeholders.md)  
**Criterion:** Distinguish a stakeholder's role from its expectations.

**Finding:** The description of oose identifies it as a training company and employer and mentions its seminars, but does not state any concrete expectation for the architecture or documentation.

**Proposed change:** Clarify the table row:
> | oose Innovative Informatik | Training company and Stefan Zörner's employer at the time of conception; expectations for DokChess as a training and architecture example: TODO, clarify. |

### Section 2: Constraints

Technical, organizational, and convention constraints are separated and described in tables. Windows is explicitly not mandatory; freely available third-party software is stated as a preference. Historical statements were not treated as automatically current mandatory requirements.

#### [S02-01] Clarify applicability date and binding force

**Severity:** 🟡 Recommendation  
**Files:** [Technical Constraints](arc-doc/02-Constraints/02-01-Technical-Constraints.md), [Organizational Constraints](arc-doc/02-Constraints/02-02-Organizational-Constraints.md)  
**Criterion:** State the binding force and period of applicability of constraints.

**Finding:** Java SE 6, 7, and 11 refer to different development stages; the schedule and version-control entries are framed historically. `s02-constraint-java`, `s02-constraint-zeitplan`, and `s02-constraint-versionsverwaltung` do not make clear which state applies to this review.

**Proposed change:** Add the following to the relevant entries:
> Applicable state: TODO, architecture version or reference date. Binding force: TODO, mandatory, target, preference, or historical state. Current Java runtime baseline: TODO, version/range; meaning of earlier development stages: TODO.

#### [S02-02] Make the hardware constraint more specific

**Severity:** 🟡 Recommendation  
**File:** [Technical Constraints](arc-doc/02-Constraints/02-01-Technical-Constraints.md)  
**Criterion:** Verifiable technical constraints.

**Finding:** `s02-constraint-hardware` specifies a “typical standard notebook” without a reference profile. The roughly 30% longer runtime in ADR 09-02 therefore cannot be tied to a defined environment.

**Proposed change:**
> Reference hardware: TODO, representative notebook or CPU/memory profile. Relevant resource or runtime limits: TODO. Until these are defined, the hardware statement is a qualitative goal, not a verifiable minimum profile.

#### [S02-03] State consequences and remaining degrees of freedom

**Severity:** 🟡 Recommendation  
**Files:** [Technical Constraints](arc-doc/02-Constraints/02-01-Technical-Constraints.md), [Organizational Constraints](arc-doc/02-Constraints/02-02-Organizational-Constraints.md), [Conventions](arc-doc/02-Constraints/02-03-Conventions.md)  
**Criterion:** Explain architectural consequences and remaining degrees of freedom.

**Finding:** Background and rationale are provided, but consequences for design and extensibility are not consistently stated. The prohibition on custom data formats is an example of a clear constraint without a systematic description of its consequences.

**Proposed change:** Add a “Consequences and remaining degrees of freedom” column and complete each entry with:
> Consequence: TODO, concrete effect on architecture or implementation. Flexibility: TODO, discretionary within the constraint, non-negotiable, or a preference only.

#### [S02-04] Distinguish build and test requirements from tool preferences

**Severity:** 🟡 Recommendation  
**File:** [Organizational Constraints](arc-doc/02-Constraints/02-02-Organizational-Constraints.md)  
**Criterion:** Distinguish technical and organizational constraints.

**Finding:** `s02-constraint-werkzeuge` and `s02-constraint-testwerkzeuge` combine tool choices with binding requirements such as “buildable with Gradle alone, without an IDE.” This is not a violation caused by where the entries appear in the table, but it makes mandatory requirements harder to distinguish from preferences.

**Proposed change:** State this as a technical requirement or add a corresponding cross-reference:
> The build must run with Gradle without an IDE. Tests use JUnit's annotation style. The specific efficiency limits to be checked are defined in TODO scenario/test references; organizational tool preferences remain separate.

#### [S02-05] Confirm coverage of other organizational constraints

**Severity:** 🟢 Note  
**File:** [Organizational Constraints](arc-doc/02-Constraints/02-02-Organizational-Constraints.md)  
**Criterion:** Make the scope of constraint gathering transparent.

**Finding:** Political constraints and constraints imposed by other organizational systems are not listed. Their omission does not establish whether such constraints exist.

**Proposed change:**
> Other political constraints or constraints imposed by organizational systems: TODO, check and list. If none are known, explicitly confirm that status and its reference date.

### Section 3: Context and Scope

Business and technical black-box contexts and six partner nodes are present. Endgame libraries are explicitly optional and not implemented, so the absence of an adapter is not a finding.

#### [S03-01] Specify data flows for all partners

**Severity:** 🟡 Recommendation  
**Files:** [Business Context](arc-doc/03-Context-and-Scope/03-01-Business-Context.md), [Technical Context](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md)  
**Criterion:** Describe the direction and content of information exchange.

**Finding:** Partners and connections are identifiable, but business inputs and outputs are not equally specific for all partners. The computer opponent is broadly assigned the same requirements as the human opponent.

**Proposed change:** Add an exchange table:
> | Partner | Input to DokChess | Output from DokChess |
> | Human or programmatic opponent | Opponent's move; other commands: TODO | Calculated moves; other responses: TODO |
> | Opening book | Matching book move, if available | Query for a position |
> | Endgame database, planned only | Win/draw/loss result, possibly a winning move | Query for a position |

#### [S03-02] Clarify the computer opponent's technical path

**Severity:** 🟡 Recommendation  
**Files:** [Business Context](arc-doc/03-Context-and-Scope/03-01-Business-Context.md), [Technical Context](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md)  
**Criterion:** Map business partners to technical channels.

**Finding:** `s03-partner-computergegner` is described. It is unclear whether an opponent program communicates with DokChess directly or through a frontend/engine manager. The existing XBoard interface does not establish this specific mapping. See also KKB-01.

**Proposed change:**
> Human opponents connect through an XBoard-compatible frontend. The technical path for a computer opponent remains to be confirmed: TODO, determine whether communication is direct over XBoard or mediated by a frontend/engine manager, and map it to the stdin/stdout port in section 5.2.

#### [S03-03] Distinguish draw offers from current scope

**Severity:** 🟡 Recommendation  
**Files:** [Business Context](arc-doc/03-Context-and-Scope/03-01-Business-Context.md), [XBoard Protocol](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md)  
**Criterion:** Keep business and technical interface scope consistent.

**Finding:** S3 mentions exchanging draw offers; S5.2 lists them as unsupported functionality. The word “for example” leaves it unclear whether S3 describes a current requirement or a general interaction possibility.

**Proposed change:**
> Draw offers may be part of the general business interaction. The current XBoard implementation does not support them (see section 5.2). Their status as a future requirement remains to be determined.

#### [S03-04] Link interface qualities

**Severity:** 🟢 Note  
**File:** [Technical Context](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md)  
**Criterion:** Make interface quality requirements discoverable.

**Finding:** K01 and E01/E02 document integration and response times, but the technical context does not link to them. The quality requirements themselves are present.

**Proposed change:**
> For quality requirements concerning frontend integration and response times, see K01, E01, and E02 in section 10.2.

#### [S03-05] Reference frontend risk status in the context

**Severity:** 🟢 Note  
**File:** [Technical Context](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md)  
**Criterion:** Link relevant integration risks.

**Finding:** The context points to risks concerning endgame knowledge, but not to `s11-risk-frontend`. The current status of frontend integration is not clear there.

**Proposed change:**
> The frontend integration risk is described in section 11.1. Current status and remaining impact: TODO, confirm whether open, mitigated, or resolved.

### Section 4: Solution Strategy

The strategy is concise, describes the top-level decomposition, and maps approaches to all five quality goals. XBoard and immutability are supported by ADRs. Organizational decisions or additional ADRs were not requested solely because graph edges were missing.

#### [S04-01] Use a consistent name for the playing-strength goal

**Severity:** 🟡 Recommendation  
**Files:** [Strategy Introduction](arc-doc/04-Solution-Strategy/04-01-Introduction.md), [Quality Goals](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md)  
**Criterion:** Use consistent names for quality goals.

**Finding:** S4 uses “Attractive playing strength (attractiveness),” while S1 uses “Acceptable playing strength (functional suitability).” The mapping is understandable, but the names and quality characteristics differ.

**Proposed change:** Replace the row label in S4 with:
> Acceptable playing strength (functional suitability)

#### [S04-02] Clarify the readability/efficiency trade-off

**Severity:** 🟡 Recommendation  
**Files:** [Strategy Introduction](arc-doc/04-Solution-Strategy/04-01-Introduction.md), [Top-Level Decomposition](arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md)  
**Criterion:** Explain trade-offs and the scope of approaches.

**Finding:** `s04-approach-domain-efficient` calls for an efficient domain model, while `s04-approach-domain-readability` prioritizes readability over efficiency. This is not necessarily contradictory if the optimization scope and acceptable limits are distinguished.

**Proposed change:**
> For domain-oriented data structures, readability takes precedence over efficiency. The parts to be deliberately optimized and the binding efficiency limits remain to be specified: TODO, define optimization scope and related scenarios.

#### [S04-03] Explain the choice of Polyglot

**Severity:** 🟡 Recommendation  
**File:** [Game Strategy](arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md)  
**Criterion:** Make fundamental technology decisions traceable.

**Finding:** Polyglot and the benefit of opening-book knowledge are mentioned. Selection criteria compared with other established opening formats are missing; the general standards constraint does not replace a rationale for this specific choice.

**Proposed change:**
> Polyglot is the implemented opening-book format. It was selected using TODO criteria; alternatives considered and reasons for choosing Polyglot: TODO. This choice follows the convention of using established chess data formats.

### Section 5: Building Block View

Four Level 1 subsystems and the Engine refinement, including their interfaces, are described. Domain types are linked. Planned endgame databases were not treated as missing building blocks.

#### [S05-01] Explain the decomposition

**Severity:** 🟡 Recommendation  
**File:** [Level 1](arc-doc/05-Building-Block-View/05-01-Level-1.md)  
**Criterion:** Explain the rationale for the static decomposition.

**Finding:** The four subsystems and their responsibilities are described, but the reason for separating these responsibilities remains implicit.

**Proposed change:**
> The decomposition follows separate responsibilities: XBoard encapsulates client communication, Game Rules determines legal moves and game states, Engine selects the next move, and Opening optionally provides book moves. This separates protocol communication, rules, move calculation, and opening knowledge so they can be replaced independently.

#### [S05-02] Narrow the description of the rules building block

**Severity:** 🟡 Recommendation  
**File:** [Game Rules](arc-doc/05-Building-Block-View/05-03-Game-Rules.md)  
**Criterion:** Describe the black-box responsibility accurately.

**Finding:** “Game Rules … according to FIDE” conflicts with the explicit limitation to check, checkmate, and stalemate. The open-issues list is present, but the introductory purpose should not obscure it. Related to S01-01.

**Proposed change:**
> For a given position, the subsystem determines all moves legal under the supported rules and detects check, checkmate, or stalemate. Other draw conditions, especially the 50-move rule and threefold repetition, are not currently detected.

### Section 6: Runtime View

The normal move flow is understandable from the walkthrough and sequence diagram. The participating building blocks, methods, and level of detail align with S5; no arbitrary minimum number of scenarios was assumed.

#### [S06-01] Add cancellation of an ongoing move calculation

**Severity:** 🟡 Recommendation  
**Files:** [Move Calculation](arc-doc/06-Runtime-View/06-01-Move-Calculation.md), [Engine](arc-doc/05-Building-Block-View/05-04-Engine.md)  
**Criterion:** Explain architecturally relevant exceptional flows.

**Finding:** `s06-scenario-zugermittlung` explains asynchronous processing by noting that further input can be handled. S5 specifies cancellation through `ziehen` and `figurenAufbauen`; S6 shows neither this flow nor how already emitted or late observer events are handled.

**Proposed change:** Add a runtime scenario:
> **Cancel an ongoing move calculation:** While the Engine asynchronously reports candidate moves, `ziehen` or `figurenAufbauen` is called. According to the Engine interface, these calls cancel the ongoing calculation. TODO, document how already emitted or late observer events are handled and which XBoard outputs are permitted after cancellation.

### Section 7: Deployment View

The Windows single-PC example describes Arena, the JRE, JAR, and batch file, and how they work together. All modules are in the JAR. The example does not require additional platforms or an opening book.

#### [S07-01] Explain the chosen deployment variant

**Severity:** 🟡 Recommendation  
**File:** [Windows Infrastructure](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md)  
**Criterion:** Explain infrastructure and packaging decisions.

**Finding:** ADR 09-01 explains the choice of Arena/XBoard. The use of a fat JAR and batch startup is described, but not its rationale.

**Proposed change:**
> Arena is used because it supports XBoard and debugging (decision 9.1). `dokchess.bat` starts `DokChess.jar` through the Java runtime. TODO, add the rationale for fat-JAR packaging and batch startup, along with alternatives considered.

#### [S07-02] Clarify target environment and performance context

**Severity:** 🟡 Recommendation  
**File:** [Windows Infrastructure](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md)  
**Criterion:** Make relevant infrastructure characteristics traceable.

**Finding:** A Windows PC and Java SE 11 or later are specified. Supported Windows versions/architectures and a hardware profile for performance claims are missing; a single-PC solution does not need additional cloud/cluster documentation.

**Proposed change:**
> Supported Windows versions and system architecture: TODO. Reference processor and memory: TODO, or explicitly state that they are unspecified. Response-time requirements E01/E02 are tested on TODO reference environment.

### Section 8: Cross-cutting Concepts

Seven relevant concepts are structured; the domain model, UI, and decisions are mostly linked. Critical validation contradictions with F01 and Z02 are addressed under KRQ-01 and KRQ-04, not presented as implementation defects.

#### [S08-01] Complete concept-to-building-block references

**Severity:** 🟡 Recommendation  
**Files:** [Validation](arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md), [Error Handling](arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md), [Testability](arc-doc/08-Cross-cutting-Concepts/08-07-Testability.md)  
**Criterion:** Link concepts to affected building blocks.

**Finding:** Building blocks are mentioned in prose but their black-box descriptions are not consistently linked. Existing references to the domain model and UI are traceable.

**Proposed change:** Add the following to the relevant concept texts and link to the corresponding S5 pages:
> 8.4: Responsibilities of the participating building blocks are described in 5.2 XBoard Protocol, 5.3 Game Rules, and 5.5 Opening. 8.5: Error handling primarily concerns XBoard Protocol (5.2) and Engine (5.4). 8.7: Game Rules (5.3) and Engine (5.4) are central subjects of the described functional and integration tests.

#### [S08-02] Clarify continuation behavior after errors

**Severity:** 🟡 Recommendation  
**Files:** [Validation](arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md), [Error Handling](arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md)  
**Criterion:** Provide a consistent and traceable error-handling concept.

**Finding:** S8.4 mentions possible engine errors for invalid positions. S8.5 says XBoard catches “all exceptions,” after which DokChess continues “normally.” It is unclear whether every error leaves the game state consistent; a protocol message does not describe the state.

**Proposed change:** Add the following as a rule to be confirmed:
> After `tellusererror`, continuation is permitted only for error types that leave the game and engine state consistent. TODO, define error classes, state validation, and cases that require reinitialization or termination.

### Section 9: Architecture Decisions

Both ADRs include a title, status, context, decision, consequences, and date; both have status `accepted`. Alternatives and rationale are present. No finding was raised for missing status. The strategy summarizes the decisions appropriately.

#### [S09-01] Contextualize the historical frontend matrix

**Severity:** 🟡 Recommendation  
**File:** [Frontend Integration](arc-doc/09-Architecture-Decisions/09-01-Integration.md)  
**Criterion:** Make the currency of the decision basis transparent.

**Finding:** `s09-adr-01-anbindung` lists investigated frontends “as of 2011,” while the ADR status is dated 2026-03-10. The historical investigation is not inherently wrong, but it does not demonstrate current compatibility.

**Proposed change:**
> The compatibility matrix documents the state investigated in 2011, not current support. Current relevant frontends and versions, plus the outcome and date of a new check: TODO. Until then, compatibility claims are limited to the documented historical investigation.

#### [S09-02] Make the performance trade-off reproducible

**Severity:** 🟡 Recommendation  
**File:** [Position Objects](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md)  
**Criterion:** Provide a traceable measurement basis for a decision.

**Finding:** `s09-adr-02-stellungsobjekte` reports a runtime increase of about 30% while still meeting limits, but gives no hardware, workload, runtime environment, or absolute values. A relationship to E01/E02 is not established.

**Proposed change:**
> The prototype comparison used TODO hardware and runtime environment, with TODO workload. Runtime for both variants: TODO absolute values. Applicable limit: TODO, reference the quality scenario or other threshold. Under these conditions, the measurement shows TODO result.

### Section 10: Quality Requirements

The quality tree and 15 scenarios are present. The tree also includes characteristics beyond the five prioritized goals, which is acceptable. W05 is assigned to multiple characteristics, including analyzability. Concrete limits include W01: 15 minutes; W05: one week; K01: ten minutes; E01: five seconds; and E02: ten seconds for the move and five seconds for feedback.

#### [S10-01] Give W02 and W03 verifiable limits

**Severity:** 🟡 Recommendation  
**File:** [Quality Scenarios](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md)  
**Criterion:** Make usage scenarios measurable.

**Finding:** `s10-qs-w02` requires “immediately,” and `s10-qs-w03` says “without detours or outside help.” Without defining these terms, acceptance cannot be assessed consistently.

**Proposed change:**
> W02: Find the example for an arc42 chapter within TODO minutes. W03: Find the module implementation within TODO minutes, without TODO specifically defined external assistance. Test participants and starting information: TODO.

#### [S10-02] Define change effort for W04 and P01

**Severity:** 🟡 Recommendation  
**File:** [Quality Scenarios](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md)  
**Criterion:** Specify modifiability in terms of effort or duration.

**Finding:** W04 and P01 have verifiable structural criteria but no effort limit. This does not make them invalid, but leaves the required degree of ease of extension open; W05 already has a time limit.

**Proposed change:**
> W04: Implementing and integrating the new position evaluation requires no more than TODO person-days with TODO prior knowledge. P01: Implementing and integrating the additional protocol requires no more than TODO person-days with TODO prior knowledge. Retain the existing criteria requiring no changes to existing code.

#### [S10-03] Specify tactical scenarios reproducibly

**Severity:** 🟡 Recommendation  
**File:** [Quality Scenarios](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md)  
**Criterion:** Reproducible acceptance criteria.

**Finding:** F02–F04 describe tactical outcomes, not specific positions, engine configurations, or execution conditions. The terms “weak player” and “meaningless” are also open to interpretation.

**Proposed change:**
> For F02–F04, use the defined starting positions TODO FEN test set and configuration TODO search depth/time budget/opening book. Success: TODO expected moves or continuations are achieved in TODO proportion of test cases under the stated conditions.

#### [S10-04] Give Z02 concrete error and termination criteria

**Severity:** 🟡 Recommendation  
**File:** [Quality Scenarios](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md)  
**Criterion:** Describe error handling as an acceptance criterion.

**Finding:** Z02 requires detecting an invalid starting position and ending the game, but defines neither the invalidity classes nor the observable termination response. The underlying contradiction with S8.4 is addressed separately under KRQ-01.

**Proposed change:** Once the intended scope has been decided:
> Z02: Input a starting position from TODO defined invalidity classes/test cases. Expected response: TODO defined error message and observable game termination. After termination, no further move may be output for this position; determine whether a new game may be started: TODO.

### Section 11: Risks and Technical Debt

Three risks are described. Each includes measures in its text; the absence of separate mitigation nodes does not mean that no mitigation plan exists. Ratings are not provided and have not been invented. Historical project dates are identifiable as such, but their completion status is missing.

#### [S11-01] Complete risk assessment and management details

**Severity:** 🟡 Recommendation  
**Files:** [Frontend Risk](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md), [Effort Risk](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md), [Playing-Strength Risk](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md)  
**Criterion:** Prioritized, current, and manageable risks.

**Finding:** All risk nodes have the priority “not specified.” Probability, impact, status, and ownership are missing; the contingencies concerning presentations in March/May 2011 are not classified as completed. A concise assessment is sufficient for this small project; an extensive management process is unnecessary.

**Proposed change:** Add the following for each risk:
> Probability: TODO; impact: TODO; priority: TODO; status: TODO; owner: TODO; next review date: TODO. Required resources or an explicit decision not to allocate a separate budget: TODO. Historical contingencies from 2011: TODO outcome and current relevance.

#### [S11-02] Make the frontend proof of concept actionable

**Severity:** 🟡 Recommendation  
**File:** [Frontend Risk](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md)  
**Criterion:** Verifiable mitigations and contingency triggers.

**Finding:** “Gain confidence through a proof of concept as early as possible” names a mitigation, but gives no scope, success criterion, result, or decision point for alternative UI solutions.

**Proposed change:**
> Proof of concept: TODO frontend, version, and protocol. Success criterion: TODO demonstrated workflow and quality threshold. Review date/result: TODO; owner: TODO. If the criterion is not met by TODO, decide between a text-based UI and a custom graphical frontend.

#### [S11-03] Qualify the correctness claim when rules are omitted

**Severity:** 🟡 Recommendation  
**File:** [Effort Risk](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md)  
**Criterion:** Accurately describe the consequences of risk mitigation.

**Finding:** After omitting the 50-move rule and threefold repetition, S11.2 claims “no [consequences] regarding the correctness of the engine’s play.” The legality of individual moves is not distinguished from completeness in handling games and draw decisions. An unhandled draw case does not prove that an individual move is illegal.

**Proposed change:**
> The 50-move rule and threefold repetition will initially not be implemented. Consequently, these draw cases will not be detected. This does not necessarily mean that individual generated moves are illegal; however, complete handling of the FIDE rules is not guaranteed. Accepted scope and status of any later implementation: TODO.

#### [S11-04] Connect playing-strength measures to acceptance

**Severity:** 🟡 Recommendation  
**File:** [Playing-Strength Risk](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md)  
**Criterion:** Verify the effectiveness of a mitigation.

**Finding:** The text explicitly states that the threshold for unacceptably weak playing strength is unclear. Tests and scenarios are planned, but the acceptance threshold and decision about the residual risk are missing.

**Proposed change:**
> Use F02–F04 and E01/E02 for assessment. Test positions/reference opponents, measurement method, and acceptance thresholds: TODO. Assessment result and decision about residual risk: TODO; owner and next review date: TODO.

#### [S11-05] Make the risk sources considered transparent

**Severity:** 🟡 Recommendation  
**Files:** [Frontend Risk](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md), [Effort Risk](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md), [Playing-Strength Risk](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md)  
**Criterion:** Make risk-identification coverage transparent.

**Finding:** Interface, effort, and playing-strength risks are present. It is not documented whether stakeholder, data, or other design risks were considered. This does not establish that any additional risks actually exist.

**Proposed change:** Add a brief review note:
> Risk sources considered: stakeholders, external interfaces, development process, data/data structures, and design/implementation. For each perspective: TODO identified risk or, after review, no additional risk identified. Review date and participants: TODO.

### Section 12: Glossary

The glossary contains 24 alphabetically ordered terms and definitions. A translation table is not required for the German-language documentation. Definitions of draw rules do not claim that they have been implemented.

#### [S12-01] Clarify the 50-move rule

**Severity:** 🟡 Recommendation  
**File:** [Glossary Terms](arc-doc/12-Glossary/12-02-Terms.md)  
**Criterion:** Unambiguous term definition.

**Finding:** The phrase “for 50 moves” in `s12-term-50-zuege` leaves open whether it means 50 half-moves in total.

**Proposed change:** Replace the definition:
> A player may claim a draw if, during the last 50 moves by each player—that is, 100 half-moves—no pawn has been moved and no piece has been captured.

#### [S12-02] Add the time limit for an en passant capture

**Severity:** 🟡 Recommendation  
**File:** [Glossary Terms](arc-doc/12-Glossary/12-02-Terms.md)  
**Criterion:** Complete definition of a special rule.

**Finding:** `s12-term-en-passant` describes the capture but not its restriction to the immediately following move.

**Proposed change:**
> A pawn may capture an opposing pawn en passant on the immediately following move if that pawn has advanced two squares from its starting position, passing over a square on which the capturing pawn could have captured it. The capturing pawn moves to the skipped square; the captured pawn is removed.

#### [S12-03] Describe the endgame by piece count, not piece types

**Severity:** 🟡 Recommendation  
**File:** [Glossary Terms](arc-doc/12-Glossary/12-02-Terms.md)  
**Criterion:** Clear and accurate definition.

**Finding:** “Few piece types” means few distinct kinds, not few pieces, making `s12-term-endspiel` ambiguous.

**Proposed change:**
> The late phase of a chess game, in which fewer pieces are usually on the board than in the middlegame. There is no fixed boundary marking the start of the endgame.

#### [S12-04] Add the central term “position”

**Severity:** 🟡 Recommendation  
**Files:** [Glossary Terms](arc-doc/12-Glossary/12-02-Terms.md), [Domain Model](arc-doc/08-Cross-cutting-Concepts/08-02-Domain-Model.md)  
**Criterion:** Define central domain terms consistently.

**Finding:** `s08-dm-stellung` is central to all modules but is not defined in the glossary.

**Proposed change:** Add alphabetically:
> | Position | The complete state of a chess game at a given moment: the arrangement of pieces on the board, the player to move, existing castling rights, and the possibility of an en passant capture. |

#### [S12-05] Add “position evaluation”

**Severity:** 🟡 Recommendation  
**Files:** [Glossary Terms](arc-doc/12-Glossary/12-02-Terms.md), [Position Evaluation](arc-doc/05-Building-Block-View/05-08-Position-Evaluation.md)  
**Criterion:** Explain related computer-chess terms.

**Finding:** Minimax and alpha-beta are defined, but the position evaluation central to both is missing.

**Proposed change:** Add alphabetically:
> | Position evaluation | A numerical assessment of a chess position from one player's perspective: 0 represents an equal position, positive values an advantage, and negative values a disadvantage. The absolute value indicates the size of the advantage or disadvantage. |

## Cross-section conflicts

| Conflict dimension | Status | Findings |
|---|---|---|
| Quality thread (S1 ↔ S4 ↔ S10) | 🟡 | Playing-strength goal cannot be fully accepted; additional quality characteristics are only a traceability note. |
| Strategy ↔ decisions (S4 ↔ S9) | 🟢 | Existing ADRs are aligned; an additional reactive-architecture ADR is only an optional note. |
| Constraint compliance (S2 ↔ S4/S8/S9) | 🟢 | No substantiated constraint violation; the term for exchange formats could be clarified. |
| Context ↔ building blocks (S3 ↔ S5) | 🟡 | The computer-opponent mapping and draw offers need clarification. |
| View consistency (S5 ↔ S6 ↔ S7) | 🟢 | No substantiated contradiction between building blocks, runtime, and deployment. |
| Concepts ↔ decisions (S8 ↔ S9) | 🟢 | Concepts implement ADRs; framework-neutral DI could optionally be documented separately. |
| Risks ↔ quality (S11 ↔ S1/S10) | 🔴 | Z02 and F01 conflict with validation limits; the FIDE scope conflicts with effort reduction. |

### 1. Quality thread (S1 ↔ S4 ↔ S10)

Community: `c-qs`. All five goals have corresponding strategies and scenarios.

| Quality goal, priority | Strategic approaches | Supporting scenarios | Result |
|---|---|---|---|
| Accessible example, 1 | arc42, domain model, German names, Javadoc | W01, W02, W03, W05 | Covered; W05's mapping is also evidenced in the quality tree. |
| Experimentation platform, 2 | Java, core interfaces, immutability, DI, tests | W04, W05, P01 | Covered. |
| Interoperability, 3 | XBoard, portable Java | K01 | Covered. |
| Playing strength, 4 | Opening, minimax/evaluation, tactical tests | F02, F03, F04 | Mapped, but the broad goal cannot be accepted reproducibly. |
| Efficiency, 5 | Reactive Extensions, alpha-beta, domain model, timing checks | E01, E02 | Concrete response-time limits are provided. |

#### [KQS-01] Explicitly classify additional quality characteristics

**Conflict type:** K4, traceability note, no substantiated goal contradiction  
**Severity:** 🟢 Note  
**Affected files:** [Quality Goals](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md), [Decomposition](arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md), [Quality Tree](arc-doc/10-Quality-Requirements/10-01-Quality-Tree.md), [Quality Scenarios](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md).

**Description:** F01 and Z01/Z02 concern additional characteristics in the quality tree. Their exclusion from the five prioritized goals is valid and does not make S1 incomplete. The specialist agent recommended mapping these to additional goals/strategies; consolidation limits this to an optional explanation. The specific Z02 contradiction is covered under KRQ-01.

**Proposed resolution:**
> Section 1.2 lists the five architecture-shaping quality goals, not every quality requirement. The quality tree additionally includes correctness and fault tolerance, with F01 and Z01/Z02. Their implementation and scope should be aligned with the validation concept in 8.4.

#### [KQS-02] Individual tactical cases do not substantiate the broad playing-strength goal

**Conflict type:** K5  
**Severity:** 🟡 Warning  
**Affected files:** [Quality Goals](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md), [Strategy Introduction](arc-doc/04-Solution-Strategy/04-01-Introduction.md), [Game Strategy](arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md), [Quality Scenarios](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md).

**Description:** `s01-qg-spielstaerke` requires reliably beating weak opponents and challenging casual players. F02–F04 test individual tactical abilities; reference opponents, game conditions, and success rates are missing. Therefore, the claim that the simple implementation meets the scenarios does not substantiate the entire goal.

**Proposed resolution:** Propose an additional acceptance scenario:
> DokChess plays TODO number of games against TODO defined reference opponents, using TODO time control and configuration. Success for the playing-strength goal: TODO defined score percentage. F02–F04 remain supplementary tactical tests, not the sole evidence for the game-level goal.

K1: all prioritized goals are covered. K2: the readability/efficiency trade-off is explicitly stated. K3: no substantiated priority reversal. Additional measurement specifications are provided in S10.

### 2. Strategy ↔ decisions (S4 ↔ S9)

Community: `c-sd`; 24 strategic approaches, two accepted ADRs.

| Strategic approach | Decision mapping | Result |
|---|---|---|
| XBoard / stdin/stdout | ADR 09-01, explicit mapping/reference | Aligned. |
| Immutable objects | ADR 09-02, explicit `realizes` edge | Aligned. |
| Modular structure, readability, parallel minimax | Thematic relation to ADRs; no additional explicit commitment | No substantiated contradiction. |
| Other approaches such as domain model, Javadoc, DI, tests, alpha-beta, Polyglot, and batch startup | Not each supported by a separate ADR | No automatic requirement for an ADR. |
| Reactive engine integration | Described in S4, no separate ADR | Optional documentation note. |

#### [KSE-01] Optionally document reactive integration as an architecture decision

**Conflict type:** K4, conditional documentation note  
**Severity:** 🟢 Note  
**Affected files:** [Integration](arc-doc/04-Solution-Strategy/04-04-Integration.md), [Position Objects](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md).

**Description:** S4 specifies Reactive Extensions for responsiveness without a separate ADR. An ADR is useful only if alternatives and relevant consequences were weighed. The specialist agent explicitly describes a case to consider, not a substantiated deficiency; therefore, this is not a warning.

**Proposed resolution:** If a separate evaluation is to be documented:
> Context: DokChess must be able to process additional commands while calculating a move. Decision: reactive engine integration using Reactive Extensions. Alternatives and reasons for the selection: TODO. Consequences for cancellation, event ordering, error handling, and performance: TODO. Status and date: TODO.

No direct strategy/ADR contradictions, problematic redundancy, outdated strategy references, or contradictory decision chain were substantiated. The approximately 30 percent runtime overhead is consistent with the stated readability trade-off.

### 3. Constraint compliance (S2 ↔ S4/S8/S9)

Community: `c-cc`; all 15 constraints were reviewed. “No contradiction” means documentation consistency, not technically verified compliance.

| Constraint | Category | Assessment against S4/S8/S9 |
|---|---|---|
| Moderate hardware | Technical | No documented contradiction; reference profile remains open. |
| Windows | Technical | Supported example environment; not required exclusively. |
| Java | Technical | Compliant; clarify the historical version baseline. |
| Freely available third-party software | Technical | Preference, not a strict licensing prohibition; no substantiated violation. |
| Team | Organizational | No contradiction; historical information. |
| Schedule | Organizational | No contradiction; historical dates. |
| Process model | Organizational | No contradiction. |
| Development tools | Organizational | No contradiction. |
| Version control | Organizational | No contradiction; applicability remains open. |
| Testing tools/processes | Organizational | JUnit/testing concept is appropriate. |
| Open-source publication | Organizational | No contradiction. |
| Architecture documentation | Convention | arc42 structure is present. |
| Java coding guidelines | Convention | No documented contradiction; code was not reviewed. |
| Language | Convention | German domain terms are appropriate. |
| Chess data formats | Convention | XBoard/FEN/Polyglot are appropriate; internal/external scope could be clarified. |

#### [KRC-01] Distinguish the internal domain model from exchange formats

**Conflict type:** K4, possible terminology ambiguity, no substantiated constraint violation  
**Severity:** 🟢 Note  
**Affected files:** [Conventions](arc-doc/02-Constraints/02-03-Conventions.md), [Decomposition](arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md), [Domain Model](arc-doc/08-Cross-cutting-Concepts/08-02-Domain-Model.md).

**Description:** S2 prohibits custom chess notations/exchange formats. S4/S8 use custom Java domain classes for module parameters. An in-memory object model is not automatically a custom serialized exchange format. The specialist analysis therefore found no substantiated violation; the scope could be stated more clearly.

**Proposed resolution:** Propose and confirm the following clarified convention:
> The prohibition on custom formats applies to external or persistent chess notations and exchange formats. Internal Java domain objects such as `Zug` and `Stellung` are distinct from these. Established formats such as XBoard, FEN, and Polyglot are used externally; confirm any additional formats and exceptions: TODO.

No specific technology, licensing, or platform violation was substantiated. Possible Spring/CDI usage in S8 does not document the selection of a mandatory dependency.

### 4. Context ↔ building blocks (S3 ↔ S5)

Community: `c-cb`.

| External partner | Mapping in S5 | Result |
|---|---|---|
| Human opponent | XBoard client / XBoard protocol, stdin/stdout | Generally consistent; clarify draw-related scope. |
| Computer opponent | Suitable generic port exists | Specific technical mediation remains open. |
| Opening library | Internal Opening adapter / file port | Consistent. |
| Endgame library | No implemented adapter | Deliberately not implemented; no conflict. |
| XBoard client | XBoard protocol | Consistent. |
| Polyglot book | Opening, read-only file access | Consistent. |

#### [KKB-01] Computer opponent not clearly mapped to an external port

**Conflict type:** K1  
**Severity:** 🟡 Warning  
**Affected files:** [Business Context](arc-doc/03-Context-and-Scope/03-01-Business-Context.md), [Technical Context](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md), [Level 1](arc-doc/05-Building-Block-View/05-01-Level-1.md), [XBoard Protocol](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md).

**Description:** S3 allows games against another engine; S3.2 primarily describes graphical frontends. S5 has stdin/stdout and an XBoard client port but does not explicitly map the computer opponent to them. Both text and diagrams were reviewed. What is missing is a clear mapping, not a demonstrably missing building block. Related to S03-02.

**Proposed resolution:**
> Computer-opponent integration: TODO determine whether an external engine communicates directly as an XBoard client or through a frontend/engine manager. Document the confirmed path here and in 5.2, including stdin/stdout; if another port is required, add it in 5.1.

#### [KKB-02] Draw offers are mentioned in the business context but are not technically supported

**Conflict type:** K4  
**Severity:** 🟡 Warning  
**Affected files:** [Business Context](arc-doc/03-Context-and-Scope/03-01-Business-Context.md), [XBoard Protocol](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md).

**Description:** `s03-partner-mensch` names draw offers as an example of information exchange; `s05-bb-xboard` lists “draw offers and resignation by the other side” as unsupported. Because of “for example,” the binding nature is unclear; this is therefore a warning rather than a critical functional contradiction.

**Proposed resolution:** If retaining the documented implementation:
> Current information exchange covers moves. Draw offers and resignation by the opponent are not currently supported (see 5.2). Whether these functions should be included in the future required scope remains to be decided.

No additional unknown external partners, substantiated terminology conflict, or shifted system boundary. “Openings” as external books and “Opening” as an internal adapter have different roles and are not a naming contradiction.

### 5. View consistency (S5 ↔ S6 ↔ S7)

Community: `c-vc`. **No substantiated conflicts under K1–K6.**

| Building block | S5 | S6 | S7 | Assessment |
|---|---|---|---|---|
| XBoard protocol | Level 1 | Input, coordination, output | In JAR | Consistent. |
| Game Rules | Level 1 | Validation and candidates | In JAR | Consistent. |
| Engine | Level 1 | State and asynchronous calculation | In JAR | Consistent. |
| Opening | Level 1 | Query, no match in the example | Module in JAR; no book file in example | Consistent; library is optional. |
| Engine white box | Level 2 | Explained under Engine lifeline | Included with all modules in JAR | Consistent. |
| Move search | Level 2 | Search activity described | Included with all modules in JAR | Consistent. |
| Position evaluation | Level 2 | Evaluation described | Included with all modules in JAR | Consistent. |

Evidence: [Level 1](arc-doc/05-Building-Block-View/05-01-Level-1.md), [Engine Level 2](arc-doc/05-Building-Block-View/05-06-Level-2-Engine.md), [Move Search](arc-doc/05-Building-Block-View/05-07-Move-Search.md), [Move Calculation](arc-doc/06-Runtime-View/06-01-Move-Calculation.md), [Deployment](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md).

No unknown building blocks, orphaned deployment mappings, contradictory interfaces, granularity violations, or responsibility shifts. According to S6, XBoard executes the move on the Engine; the Engine does not independently execute its own search results. Infrastructure artifacts are not additional S5 building blocks that need to be invented.

### 6. Concepts ↔ decisions (S8 ↔ S9)

Community: `c-ke`; seven concepts and two ADRs.

| Concept/decision | Classification | Result |
|---|---|---|
| Dependencies | DI rules, setters, framework-neutral wiring | Appropriate concept; separate ADR is optional. |
| Domain model | Shared immutable domain objects | Implements ADR 09-02, explicitly referenced. |
| User interface | Text-based XBoard, external frontends | Implements ADR 09-01, explicitly referenced. |
| Validation | Checks and stated validation limits | Concept; quality contradictions are addressed separately under KRQ. |
| Error handling | Exceptions, onError, tellusererror | Concept; continuation scope remains locally open under S08-02. |
| Logging | Client tracing instead of fine-grained logging | Justified concept; no requirement for an ADR substantiated. |
| Testability | JUnit, FEN, integration/efficiency tests | Concept. |
| ADR 09-01 | Choice of XBoard | Context, alternatives, and consequences provided. |
| ADR 09-02 | Choice of immutable positions | Context, alternatives, and consequences provided. |

#### [KKE-01] Optionally document framework-neutral DI in a separate ADR

**Conflict type:** K2/K4, optional structural note  
**Severity:** 🟢 Note  
**Affected files:** [Dependencies](arc-doc/08-Cross-cutting-Concepts/08-01-Dependencies.md), [Decisions](arc-doc/09-Architecture-Decisions/).

**Description:** S8.1 explains setter-based DI and the reasoned decision not to require a framework. The specialist agent recommends a separate ADR. A concept may contain such rules and their rationale; there is neither a contradiction nor necessarily a missing decision. Separating this into an ADR is useful if the selection history and alternatives should be preserved.

**Proposed resolution:** Optional ADR draft; do not present it as already accepted:
> **Framework-neutral dependency resolution.** Status: proposed; date: TODO. Context: loose coupling and alternative module implementations. Decision: no mandatory DI framework; dependencies are provided through Java interfaces and setters, and resolved by the consumer. Rationale: extenders retain the choice of DI implementation. Consequences: wiring in glue code or by the consumer; Spring/CDI remain optional. Alternatives considered and confirmation of scope: TODO.

No concept/ADR contradictions, problematic redundancy, or failure to implement the two existing ADRs were identified.

### 7. Risks ↔ quality (S11 ↔ S1/S10)

Community: `c-rq`, supplemented with neighboring S8 content where review evidence required it. The three risk nodes contain mitigations; missing `mitigates` edges do not establish that mitigations are absent.

| Quality goal/requirement | Risk and mitigation | Result |
|---|---|---|
| Quality goal/requirement | Risk and mitigation | Result |
|---|---|---|
| Accessible example | Playing-strength risk notes a conflict with a simple solution; scenarios/tests | Thematic, partly inferred coverage; outcome remains open. |
| Experimentation platform | General effort risk, no specific W04/W05 risk assessment | An assessment question, not a substantiated blind spot. |
| Interoperability | Frontend risk, proof of concept | Mitigation exists; current outcome remains open. |
| Playing strength | Playing-strength risk, tactical tests | Mitigation exists; acceptance threshold remains open. |
| Efficiency | Excessive wait times, tests; E01/E02 | Requirements and mitigation exist; no measurement result is substantiated. |
| Complete FIDE rules | Reduce effort by omitting draw rules | Explicit scope conflict. |
| Z02 | S8.4 excludes validity checking | Direct quality/concept contradiction. |
| F01 | S8.4 allows invalid book moves as an edge case | Direct quality/concept contradiction. |

#### [KRQ-01] Z02 conflicts with the missing starting-position validation

**Conflict type:** K4  
**Severity:** 🔴 Critical  
**Affected files:** [Quality Scenarios](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md), [Validation](arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md), [Playing-Strength Risk](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md).

**Description:** `s10-qs-z02` requires detecting an invalid starting position and ending the game. `s08-concept-validation` explicitly states: “not, however, whether the position is valid,” and mentions possible later engine errors. S11 does not treat this limitation as a distinct quality risk. Both decisive source passages were reviewed. Catching a runtime error is not automatically equivalent to a defined validity check with controlled game termination.

**Proposed resolution:** If Z02 remains binding, add the following target rule to S8.4 and demonstrate its implementation:
> When setting up a position, DokChess checks TODO defined validity criteria in addition to protocol conformance. An invalid starting position causes controlled game termination, and the error is reported through TODO protocol response. Z02 is demonstrated using the defined invalid test positions. Implementation status, owner, and date: TODO.

Alternatively, explicitly document the limited current scope in Z02 and S11 rather than presenting detection as implemented.

#### [KRQ-02] Effort reduction conflicts with complete FIDE scope

**Conflict type:** K3  
**Severity:** 🟡 Warning  
**Affected files:** [Requirements Overview](arc-doc/01-Introduction-and-Goals/01-01-Requirements-Overview.md), [Effort Risk](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md).

**Description:** `s11-risk-aufwand` identifies omitted draw rules as a deliberate mitigation, while S1 promises complete FIDE rules. The critical scope contradiction is already covered by S01-01; this finding addresses its risk-mitigation aspect without repeating the critical rating. F01 alone is not a test of complete draw handling.

**Proposed resolution:**
> The current scope excludes the 50-move rule and threefold repetition; the corresponding draw cases are not detected. This reduces implementation effort but does not meet the original claim of complete FIDE rules. Accepted scope decision, period of applicability, and any target date for additions: TODO. Update the requirements overview and black-box description accordingly.

#### [KRQ-03] Review modifiability risks in the next assessment

**Conflict type:** K1, limited suspected issue  
**Severity:** 🟢 Note  
**Affected files:** [Quality Goals](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md), [Quality Scenarios](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md), [Effort Risk](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md).

**Description:** W04/W05 have no apparent dedicated risk assessment. This establishes neither an actual risk nor an obligation to invent a risk for every quality goal. The specialist agent raises a potential issue; consolidation therefore treats it as an assessment note.

**Proposed resolution:**
> In the next risk assessment, determine whether integrating new evaluations without changing existing code and replacing the board representation within one week are at risk. Review result: TODO risk with assessment/mitigation, or no relevant risk identified after review.

#### [KRQ-04] Invalid book moves conflict with F01

**Conflict type:** K4  
**Severity:** 🔴 Critical  
**Affected files:** [Validation](arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md), [Quality Scenarios](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md), [Risks](arc-doc/11-Risks-and-Technical-Debt/).

**Description:** Added during consolidation based on `s08-concept-validation` and `s10-qs-f01`, and verified against both sources: F01 promises one of the legal moves when legal moves are available. S8.4 does not validate book contents and explicitly states: “In the worst case, the engine responds with an invalid move.” User responsibility for book quality is not a precondition defined in the scenario. The documented detection of invalid opponent moves through Z01 does not validate the engine's own book moves.

**Proposed resolution:** If F01 is retained, introduce and test the following new target rule:
> Before use, a move returned by the opening book is checked against the legal moves for the current position. An illegal book move is discarded; the engine instead calculates a legal move without that book entry. Implementation status: TODO. Additionally, test F01 with a syntactically readable book that contains an illegal move for one position.

Alternatively, explicitly limit F01 to prevalidated books and document the remaining correctness risk in S11. This would be a deliberate restriction, not evidence that the original unconditional commitment is met.

K2: All three existing risks have mitigations; no finding is raised on the claim that mitigation is missing. K5: No inconsistent risk prioritization can be substantiated because priorities are not specified. Inferred edges remain identified as thematic mappings.

## Conflict map

All eleven conflict/note findings from the conflict analyses are counted, not the local section findings. Participation in a note alone does not mean that a contradiction has been substantiated. For KRQ-02, S10 was reviewed only to clarify scope and is therefore not counted as a conflict participant.

| Section | Involved in conflicts/notes |
|---|---:|
| S10 — Quality Requirements | 5 |
| S1 — Introduction and Goals | 4 |
| S4 — Solution Strategy | 4 |
| S8 — Concepts | 4 |
| S11 — Risks | 4 |
| S3 — Context and Scope | 2 |
| S5 — Building Block View | 2 |
| S9 — Architecture Decisions | 2 |
| S2 — Constraints | 1 |

The participants are: KQS-01/02 each S1/S4/S10; KSE-01 S4/S9; KRC-01 S2/S4/S8; KKB-01/02 S3/S5; KKE-01 S8/S9; KRQ-01 S8/S10/S11; KRQ-02 S1/S11; KRQ-03 S1/S10/S11; KRQ-04 S8/S10/S11.

## Summary

| Category | Count |
|---|---:|
| 🔴 Critical findings | 3 |
| 🟡 Warnings / recommendations | 39 |
| 🟢 Notes | 8 |
| **Total** | **50** |

39 local section findings (1 critical, 35 recommendations, 3 notes) and eleven conflict findings (2 critical, 4 warnings, 5 notes). The counts represent finding IDs, not 50 independent causes. For example, S01-01, S05-02, S11-03, and KRQ-02 describe different documentation locations for the same FIDE scope issue; S03-02/KKB-01 and S03-03/KKB-02 also overlap.

### Recommendations for action

1. **Align the FIDE scope:** Bring the requirements overview, rules building block, and effort risk into agreement on the same binding functional scope; distinguish the legality of individual moves from complete handling of draws/games (S01-01, S05-02, S11-03, KRQ-02).
2. **Decide Z02:** Make validity checking and controlled termination binding target behavior and demonstrate it, or explicitly narrow the scenario and accepted risk (KRQ-01, S10-04).
3. **Protect F01 against faulty books:** Validate book moves before use and document the fallback, or deliberately narrow the scenario preconditions; do not present its status as already implemented (KRQ-04).
4. **Add cancellation and error flows:** Describe late search events, permitted outputs, and consistent continuation after errors (S06-01, S08-02).
5. **Make quality acceptance more concrete:** Define reproducible tactical tests, reference opponents, measurement environment, and change effort (KQS-02, S09-02, S10-01 through S10-03).
6. **Clarify the time baseline and integration scope:** Classify historical constraints/ADRs/risks, clarify the computer opponent and draw offers, and complete risk assessments. Add further ADRs only where they provide actual value.

### Consolidation and limitations

- The specialist agents' recommendations were reviewed, not adopted uncritically. KQS-01 was reduced to a note because S1 lists only prioritized goals. KSE-01 and KKE-01 do not establish a general requirement for additional ADRs. KRC-01 does not substantiate a violation by internal Java objects. KRQ-03 does not establish an actual modifiability risk. These five findings are therefore counted as notes.
- KRQ-04 was added during consolidation because the explicit limitation in the graph directly conflicts with F01, and both source documents confirm the contradiction.
- Schema and hash validation establish the graph's currency and formal consistency, not exhaustive semantic extraction. The specialist reviews found that W05 is also mapped to analyzability in the quality tree despite the missing graph edge, and that S8.3 explicitly refers to ADR 09-01 despite the missing `based_on` edge. These source-level facts were considered and not counted as documentation deficiencies.
- An `involves` edge to move search is marked explicit, while S6 describes the search activity without explicitly naming the Level 2 module. The view matrix uses it only as a functional mapping; no conflict was inferred from it.
- No limits, risk levels, owners, budgets, current frontend versions, or measurement results were invented. TODOs in the directly reusable proposals mark details that still need a decision; they do not claim completed implementation.
- This review assesses the documentation only. Determining whether the described commitments are met by the current program requires separate implementation and functional tests; such tests were not part of this assignment.