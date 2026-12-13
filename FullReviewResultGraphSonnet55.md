# arc42 Documentation Review (Graph Mode, `arc-doc/`)

No graph existed, so one was rebuilt. It is located at [.arc42-graph_demo_results/FullReviewRunSonnet55/arc-doc.graphml](.arc42-graph_demo_results/FullReviewRunSonnet55/arc-doc.graphml), with its manifest and extraction in the same directory. It has 158 nodes and 557 edges; validation completed with 0 errors and 0 warnings. The diagrams (level 1, level 2 Engine, walkthrough, deployment, quality tree) were evaluated, so the corresponding edges are `explicit`.

## Executive Summary

| Section | Status | Findings |
|---|---|---|
| 1. Introduction and Goals | 🟡 | Stakeholders are incomplete (players, demo operators), and roles and expectations are vague |
| 2. Constraints | 🟡 | Java and Git/SVN versions are mixed together, reference hardware is missing, and licensing and publication scope are unresolved |
| 3. Context and Scope | 🟡 | Draw offers are not distinguished from supported features, the diagram has no data flows, and endgame integration status is unclear |
| 4. Solution Strategy | 🟡 | The goal name “Attractive Playing Strength” differs from 1.2; efficiency and readability are in tension; reactivity is conflated with search acceleration |
| 5. Building-Block View | 🟡 | Draw offers conflict with XBoard scope; asynchronous interface contract has unresolved edge cases |
| 6. Runtime View | 🟡 | Only the normal case is covered: no cancellation or error path, and Engine internals are implicit |
| 7. Deployment View | 🟡 | No rationale, environment distinction, or resource requirements |
| 8. Concepts | 🔴 | The concept does not meet Z02 (invalid position); the `onError` path is imprecise; response-time tests are not reproducible |
| 9. Decisions | 🟡 | ADR date is 2026 despite a 2011 survey; the basis for the “30%” measurement is not substantiated |
| 10. Quality Requirements | 🔴 | Playing-strength goal cannot be fully tested, E01/E02 overlap, and criteria are subjective |
| 11. Risks | 🔴 | Validation risk is missing, risks are not assessed or prioritized, and deferred rules are not recorded as technical debt |
| 12. Glossary | 🟡 | Definitions are missing (en passant, endgame, Minimax, Engine), and Bitboard and Position are not defined |

## Section Reviews

### Section 1: Introduction and Goals

#### S01-01 Stakeholders are missing
**Severity:** 🟡 Recommendation
**File:** [01-03-Stakeholders.md](arc-doc/01-Introduction-and-Goals/01-03-Stakeholders.md)

**Finding:** Players are missing despite the requirement “play against human opponents.” People responsible for installation and live demonstrations are not included.

**Suggested change:**
> | Casual players | Expect rule-compliant play, an appropriate challenge, and short response times through an existing chess frontend. |
> | Live demonstration operators | Expect clear installation and configuration steps and reliable operation on a standard laptop. The author may fill this role. |

#### S01-02 Roles and expectations are partly unspecified
**Severity:** 🟡 Recommendation
**File:** [01-03-Stakeholders.md](arc-doc/01-Introduction-and-Goals/01-03-Stakeholders.md)

**Finding:** `oose Innovative Informatik` has only an organization description, with no expectations for the architecture or documentation. Zörner's developer role remains implicit.

**Suggested change:**
> | Stefan Zörner – author, developer, and presenter | Needs compelling examples for his book and understandable architecture and implementation descriptions for further development, workshops, and presentations. |
> | oose Innovative Informatik – training company | Expects technically clear and reliably demonstrable examples for seminars, workshops, and coaching. |

#### S01-03 Status of further requirements documents
**Severity:** 🟢 Note
**File:** [01-01-Requirements-Overview.md](arc-doc/01-Introduction-and-Goals/01-01-Requirements-Overview.md)

**Finding:** References to separate requirements documents are missing. If a specification exists, link to it.

### Section 2: Constraints

#### S02-01 Applicability of historical and later requirements is unclear
**Severity:** 🟡 Recommendation
**File:** [02-01-Technical-Constraints.md](arc-doc/02-Constraints/02-01-Technical-Constraints.md), [02-02-Organizational-Constraints.md](arc-doc/02-Constraints/02-02-Organizational-Constraints.md)

**Finding:** `s02-c-java`, `s02-c-zeitplan`, and `s02-c-versionsverwaltung` mix requirements with later developments (Java SE 6/7/11, SVN/Git) without mapping them to versions.

**Suggested change:**
> Dates through February 2012 apply to DokChess 1.0. That version used Java SE 6; later development states used Java SE 7 and 11, and Git on GitHub instead of Subversion on SourceForge. Supporting future Java versions is a compatibility goal, not a verified guarantee.

#### S02-02 Hardware limit cannot be verified
**Severity:** 🟡 Recommendation
**File:** [02-01-Technical-Constraints.md](arc-doc/02-Constraints/02-01-Technical-Constraints.md)

**Finding:** “Commercially available standard laptop” is not a reproducible test baseline, especially since efficiency tests depend on hardware according to 8.7.

**Suggested change:**
> Verify efficiency requirements on a documented reference configuration (CPU, cores, memory, operating system, JVM version, JVM memory limit). The specific configuration still needs to be defined.

#### S02-03 Publication scope and licensing implications are unresolved
**Severity:** 🟡 Recommendation
**File:** [02-02-Organizational-Constraints.md](arc-doc/02-Constraints/02-02-Organizational-Constraints.md)

**Finding:** “or at least parts” leaves the publication scope open. Implications for third-party software distributed under GPLv3 are missing.

**Suggested change:**
> Define the binding scope of the open-source release component by component. Before including third-party software in a distribution, check whether its license is compatible with GPLv3. Distinguish separately installed frontends from distributed components.

#### S02-04 Consequences and degrees of freedom are only partly explained
**Severity:** 🟡 Recommendation
**File:** [02-02-Organizational-Constraints.md](arc-doc/02-Constraints/02-02-Organizational-Constraints.md)

**Finding:** The binding nature of team, tools, and tests is unclear. Only the IDE-independent Gradle build is explicitly stated as mandatory.

### Section 3: Context and Scope

#### S03-01 Draw offers lack an implementation-scope distinction
**Severity:** 🟡 Recommendation
**File:** [03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md)

**Finding:** The context mentions draw offers, while [5.2](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md) excludes their support.

**Suggested change:**
> The implemented information exchange primarily covers game moves. Draw offers are not supported by the current XBoard implementation (see section 5.2).

#### S03-02 Data flows and extension status are missing from the diagram
**Severity:** 🟡 Recommendation
**File:** [03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md)

**Finding:** The diagram has unlabeled, undirected connections. Endgame databases appear on the same footing as implemented integrations, even though they are not implemented.

**Suggested change:**
> Label and direct the connections: opponent → DokChess: opponent moves; DokChess → opponent: DokChess moves; DokChess → opening book: position; book → DokChess: candidate moves. Show endgame integration as a dashed line labeled “extension option, not implemented.”

#### S03-03 Business-to-technical mapping is incomplete
**Severity:** 🟡 Recommendation
**File:** [03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md)

**Finding:** Only human players are explicitly mapped to the frontend. According to 8.3, the computer opponent also interacts through the frontend.

**Suggested change:**
> Human and computer opponents are mediated by a preceding XBoard client (standard input/output). Business opening knowledge is provided through optional Polyglot book files, which are accessed read-only. No technical channel for endgame knowledge has been implemented.

#### S03-04 Interface risks and quality requirements are not mapped
**Severity:** 🟡 Recommendation
**File:** [03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md)

**Finding:** The frontend integration risk (11.1), interface scenarios (K01, E01, E02, Z01), and missing semantic validation of book files (8.4) are not mentioned in section 3.

### Section 4: Solution Strategy

#### S04-01 Playing-strength quality goal has a different name
**Severity:** 🟡 Recommendation
**File:** [04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md)

**Finding:** The table says “Attractive Playing Strength (Attractiveness),” while 1.2 says “Acceptable Playing Strength (Functional Suitability).”

**Suggested change:** Align the goal name with “Acceptable Playing Strength (Functional Suitability).”

#### S04-02 Efficiency approach is not reconciled with the priority on readability
**Severity:** 🟡 Recommendation
**File:** [04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md), [04-02-Top-Level-Decomposition.md](arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md)

**Finding:** “Efficient implementation of the domain model” (4.1) conflicts with “at the expense of efficiency” (4.2). The trade-off remains unexplained.

**Suggested change:**
> Replace with “Domain model prioritizing understandability; verify efficiency through integration tests with timing limits (see sections 4.2 and 10.2).”

#### S04-03 Reactivity is conflated with search acceleration
**Severity:** 🟡 Recommendation
**File:** [04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md), [04-04-Integration.md](arc-doc/04-Solution-Strategy/04-04-Integration.md)

**Finding:** In 4.1, Reactive Extensions are associated with fast calculation, but in 4.4 with responsiveness. According to 4.3, the base implementation is not concurrent.

**Suggested change:**
> Reactive Extensions keep the integration responsive while moves are being calculated and deliver better moves as events. Search is accelerated using Alpha-Beta; a parallel Minimax is included as a replaceable example.

#### S04-04 Organizational strategy is not connected
**Severity:** 🟢 Note
**File:** [04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md)

**Finding:** Section 4 does not explain or reference the risk-driven, iterative approach from 2.2.

### Section 5: Building-Block View

#### S05-01 Protocol scope is not reconciled with the business context
**Severity:** 🟡 Recommendation
**File:** [05-02-XBoard-Protocol.md](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md)

**Finding:** Section 3.1 mentions draw offers, while 5.2 excludes them and nevertheless describes the scope as sufficient.

**Suggested change:**
> The information exchange described in section 3.1 also includes draw offers. These are not supported by the current XBoard subsystem.

#### S05-02 Asynchronous interface contract leaves edge cases open
**Severity:** 🟡 Recommendation
**File:** [05-04-Engine.md](arc-doc/05-Building-Block-View/05-04-Engine.md), [05-07-Move-Search.md](arc-doc/05-Building-Block-View/05-07-Move-Search.md)

**Finding:** The following remain unresolved: completion without candidate moves, events after cancellation, overlapping search requests, and use of results from a cancelled search for a changed position.

#### S05-03 Make the rationale for decomposition easier to find
**Severity:** 🟢 Note
**File:** [05-01-Level-1.md](arc-doc/05-Building-Block-View/05-01-Level-1.md)

**Finding:** The rationale is in 4.2, but 5.1 does not refer to it.

### Section 6: Runtime View

#### S06-01 Response to input during move calculation is missing
**Severity:** 🟡 Recommendation
**File:** [06-01-Move-Calculation.md](arc-doc/06-Runtime-View/06-01-Move-Calculation.md)

**Finding:** The walkthrough justifies the asynchronous call by the need to remain responsive, but shows only an uninterrupted search. Immediate move selection (4.4) and `sucheAbbrechen` (5.7) are not covered.

**Suggested change:**
> Add a “Input during ongoing move calculation” scenario: forward input to the Engine, cancel the move search, and output the selected move. Specify the case where no candidate has yet been returned and how late events are handled.

#### S06-02 Error path at the external interface is missing
**Severity:** 🟡 Recommendation
**File:** [06-01-Move-Calculation.md](arc-doc/06-Runtime-View/06-01-Move-Calculation.md)

**Finding:** Validation is shown only for a legal move, while [8.4](arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md) describes “Illegal move.”

**Suggested change:**
> Alternative flow “Illegal opponent move”: XBoard checks the move using the chess rules, responds with “Illegal move,” and does not forward the move to the Engine. No move calculation is started.

#### S06-03 Collaboration inside the Engine is implicit
**Severity:** 🟡 Recommendation
**File:** [06-01-Move-Calculation.md](arc-doc/06-Runtime-View/06-01-Move-Calculation.md)

**Finding:** Move Search and Position Evaluation are mentioned only in the text (“examines and evaluates”) and are missing from the diagram.

**Suggested change:**
> Level 2 refinement: If the opening book returns no move, the Engine delegates to Move Search. It explores the game tree to the search depth using the chess rules and evaluates positions with Position Evaluation. Better candidates are delivered through `onNext`, and completion through `onComplete`.

### Section 7: Deployment View

#### S07-01 Rationale for the deployment structure is missing
**Severity:** 🟡 Recommendation
**File:** [07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md)

**Finding:** The choice of a local, single-machine structure is not justified.

**Suggested change:**
> This variant places the frontend and Engine on one Windows PC and enables local gameplay without a server or network services. Communication takes place locally through standard input and output.

#### S07-02 Development, test, and runtime environments are not distinguished
**Severity:** 🟡 Recommendation
**File:** [07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md)

**Finding:** The diagram describes gameplay. Development and test environments are not mapped.

#### S07-03 Resource requirements are missing
**Severity:** 🟡 Recommendation
**File:** [07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md)

**Finding:** CPU and memory requirements are missing, particularly relevant for parallel move search.

### Section 8: Concepts

#### S8-01 Invalid starting positions: concept does not meet Z02
**Severity:** 🔴 Critical
**File:** [08-04-Validation.md](arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md), [08-05-Error-Handling.md](arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md)

**Finding:** When constructing a position, 8.4 checks “not, however, whether the position is legal.” Section 8.5 handles invalid positions only “if detected” and continues “normally.” [Z02](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md) requires the Engine to detect the situation and end the game.

**Suggested change:**
> Known deviation from Z02: The described approach guarantees neither detection of an illegal starting position nor termination of the game. To meet Z02, semantically validate the position before move calculation; if it is invalid, the XBoard subsystem reports the error and prevents further move calculations.

#### S8-02 Asynchronous error handling is imprecise
**Severity:** 🟡 Recommendation
**File:** [08-05-Error-Handling.md](arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md)

**Finding:** The document does not describe how `onError` becomes a protocol message or what state remains after move calculation fails.

**Suggested change:**
> The XBoard subsystem routes synchronous runtime exceptions and asynchronous `onError` signals through the same reporting path to `tellusererror`. An `onError` terminates the affected move calculation. A book error allows the game to continue without an opening book; an invalid position requires a new, valid starting position.

#### S8-03 Response-time tests are not specified reproducibly
**Severity:** 🟡 Recommendation
**File:** [08-07-Testability.md](arc-doc/08-Cross-cutting-Concepts/08-07-Testability.md)

**Finding:** “The success of these tests depends on the hardware used.” The reference environment, search configuration, and measurement of the “thinking” notification (E02) are missing.

**Suggested change:**
> Map response-time tests to E01 and E02 and document the FEN input position, search configuration, hardware, JVM version, and start and end of measurement. Test the “thinking” notification (5 s) and first move (10 s) separately.

### Section 9: Architecture Decisions

#### S09-01 Historical evaluation basis is not contextualized against the decision date
**Severity:** 🟡 Recommendation
**File:** [09-01-Integration.md](arc-doc/09-Architecture-Decisions/09-01-Integration.md)

**Finding:** The ADR says `Accepted (2026-03-10)` but the frontend survey is “as of 2011.” It is unclear whether this is a retrospective record or a new assessment.

**Suggested change:**
> The comparison table describes the survey as of 2011. No reassessment as of the status date 2026-03-10 is documented; no current compatibility guarantee can be inferred from it.

#### S09-02 Performance rationale cannot be verified
**Severity:** 🟡 Recommendation
**File:** [09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md)

**Finding:** The “approximately 30 percent” and “required limits” lack starting positions, absolute runtimes, hardware, JVM, measurement method, and thresholds.

**Suggested change:**
> The result is indicative, not reproducible evidence. Add measurement data and the corresponding quality scenario with a threshold.

### Section 10: Quality Requirements

#### S10-01 Playing-strength goal cannot be fully tested
**Severity:** 🔴 Critical
**File:** [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md)

**Finding:** F02–F04 test individual tactical abilities, not the goal of “reliably beating weak opponents and at least challenging casual players” (1.2).

**Suggested change:**
> F05: DokChess plays 100 games each against predefined reference opponents representing weak players and casual players (equal time budgets, balanced color distribution). Acceptance: at least 80% of possible points against weak opponents and 40% against casual players. Record the opponents, versions, settings, and results.

The thresholds are proposals for discussion, not existing requirements.

#### S10-02 Time limits and measurement conditions are ambiguous
**Severity:** 🟡 Recommendation
**File:** [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md)

**Finding:** E01 generally requires five seconds, while E02 allows ten seconds for the first move. Hardware, runtime environment, search configuration, and measurement start are missing.

**Suggested change:**
> E01 applies from the second Engine move onward; only E02 applies to the first move. Measure from full receipt of the opponent's move to full output of the response, using a versioned measurement profile.

#### S10-03 Analyzability is assessed partly subjectively
**Severity:** 🟡 Recommendation
**File:** [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md)

**Finding:** “Understand,” “immediately,” and “without detours” (W01–W03) do not provide an unambiguous pass/fail decision.

**Suggested change:**
> W01 passes if the test person correctly explains the main building blocks, their responsibilities, and the move-calculation process within 15 minutes. W02: find example content within one minute. W03: identify the package and implementation class within five minutes.

#### S10-04 Change effort is only partly limited
**Severity:** 🟡 Recommendation
**File:** [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md)

**Finding:** W04 and P01 have no effort limit, and W05 does not clarify whether “one week” means elapsed time or person-effort.

#### S10-05 Functional and failure scenarios are not reproducible
**Severity:** 🟡 Recommendation
**File:** [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md)

**Finding:** F01–F04 and Z01/Z02 have no reference positions or acceptable results. Z01 requires an error message, unchanged state, and continued play with a legal move; Z02 requires an error message without move calculation.

### Section 11: Risks and Technical Debt

#### S11-01 Known validation risks are missing
**Severity:** 🔴 Critical
**File:** [11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md)

**Finding:** No risk covers the validation gaps in [8.4](arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md): illegal positions can cause runtime errors, and malformed opening books can produce illegal moves.

**Suggested change:**
> Risk “Insufficiently validated input”: Illegal starting positions and malformed opening data can cause runtime errors or illegal Engine moves (see 8.4). Measures: check starting positions for plausibility before search, verify book moves against the rules and fall back to move search when invalid; add negative tests for both input channels.

#### S11-02 Risk assessment and prioritization are missing
**Severity:** 🟡 Recommendation
**File:** [11-01-Frontend.md](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md), [11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md), [11-03-Playing-Strength.md](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md)

**Finding:** None of the three risks is assessed. Owners, mitigation status, and review dates are missing.

**Suggested change:**
> Assess the likelihood and impact of each risk as low, medium, or high; derive a priority; and document an owner, mitigation status, review date, and residual risk for each entry.

#### S11-03 Deferred rules are not recorded as technical debt
**Severity:** 🟡 Recommendation
**File:** [11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md)

**Finding:** The fifty-move rule and threefold repetition are deferred without a plan for later implementation. This conflicts with “Complete implementation of the FIDE chess rules” (1.1).

**Suggested change:**
> Technical debt: The fifty-move rule and threefold repetition are not implemented for now (this affects draw detection, not the legality of individual moves). Track implementation as a separate work item; define an owner, target date, or accepted scope exception.

#### S11-04 Measures have no verifiable completion criteria
**Severity:** 🟡 Recommendation
**File:** [11-01-Frontend.md](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md), [11-03-Playing-Strength.md](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md)

**Finding:** The proof of concept has no acceptance criteria, and the chess-puzzle tests specify no response to insufficient results.

**Suggested change:**
> The frontend proof of concept is complete when integration and testing meet K01 and a game can be played through to termination. For 11.3, automate checks for F02–F04 and E01–E02; if they fail, adjust the search strategy or evaluation.

#### S11-05 Scope of risk identification is not traceable
**Severity:** 🟡 Recommendation
**File:** [11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md)

**Finding:** Systematic risk identification involving stakeholders is not documented. The partial XBoard implementation in 5.2 is not assessed as technical debt or an accepted scope boundary.

### Section 12: Glossary

#### S12-01 Time condition for en passant is missing
**Severity:** 🟡 Recommendation
**File:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md)

**Suggested change:**
> En passant is a special pawn capture immediately after an opposing pawn advances two squares from its starting position. An adjacent pawn may capture it as if it had advanced only one square.

#### S12-02 Endgame definition confuses piece count with piece types
**Severity:** 🟡 Recommendation
**File:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md)

**Suggested change:**
> An endgame is the late phase of a chess game, typically with significantly reduced material.

#### S12-03 Minimax implies unrestricted optimality
**Severity:** 🟡 Recommendation
**File:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md)

**Suggested change:**
> Minimax evaluates a game tree assuming the best possible opponent responses. DokChess searches to a fixed depth and selects the move rated best by its evaluation function; global optimality is not guaranteed.

#### S12-04 Two meanings of Engine are not distinguished
**Severity:** 🟡 Recommendation
**File:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md)

**Finding:** Section 1.1 calls the whole system a chess engine, while 5.4 uses the term for an internal building block.

**Suggested change:**
> Chess engine refers to software that calculates chess moves, here DokChess as a whole. “Engine subsystem” refers to the internal building block in section 5.4.

#### S12-05 Move and position need clear definitions
**Severity:** 🟡 Recommendation
**File:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md)

**Finding:** “Half-move” uses “move” for a pair of moves, while the `Zug` class represents a single action. “Position” is missing as a glossary entry.

**Suggested change:**
> Half-move: A single player's action; the `Zug` class represents a half-move. Position: Piece placement including the side to move, castling rights, and any en passant capture opportunity (see section 8.2).

#### S12-06 Bitboard is missing
**Severity:** 🟡 Recommendation
**File:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md)

**Finding:** W05 uses “Bitboard representation” without a glossary entry.

**Suggested change:**
> Bitboard: A representation of a set of chessboard squares using 64 bits, one per square.

#### S12-07 English image labels have not been translated
**Severity:** 🟡 Recommendation
**File:** [12-01-Introduction.md](arc-doc/12-Glossary/12-01-Introduction.md)

**Finding:** The images use English terms, contrary to language convention 2.3. The images have no graph nodes.

**Suggested change:**
> Teile: Bauer = pawn, Läufer = bishop, Springer = knight, Turm = rook, Dame = queen, König = king. Brett: Feld = square, Reihen = ranks (1–8), Linien = files (a–h).

## Cross-Section Conflicts

| Conflict dimension | Status | Findings |
|---|---|---|
| Quality thread (S1 ↔ S4 ↔ S10) | 🟡 | E01/E02 overlap, and tactical tests do not substantiate the playing-strength promise |
| Strategy ↔ Decisions (S4 ↔ S9) | 🟡 | DI/decomposition/Reactive Extensions and the Polyglot choice lack ADRs |
| Constraint compliance (S2 ↔ S4/S8/S9) | 🟢 | No violation. Note only: evidence for Gradle/CheckStyle/GPLv3 is missing |
| Context ↔ Building Blocks (S3 ↔ S5) | 🟡 | Draw offers, endgame status |
| View consistency (S5 ↔ S6 ↔ S7) | 🟢 | No conflicts |
| Concepts ↔ Decisions (S8 ↔ S9) | 🟡 | Omitting a DI framework and logging are decisions, but appear only in S8 |
| Risks ↔ Quality (S11 ↔ S1/S10) | 🔴 | Validation risk is missing, modifiability has no risk assessment, and measure 11.3 only partly addresses the trade-off |

### 1. Quality Thread (S1 ↔ S4 ↔ S10)

| Quality goal (rank) | Strategy approach (S4) | Scenario (S10) | Status |
|---|---|---|---|
| Analyzability (1) | arc42 overview, domain model, German identifiers, Javadoc | W01, W02, W03, W05 | ✅ |
| Modifiability (2) | Java, interfaces, immutable objects, DI, tests | W04, W05, P01 | ✅ |
| Interoperability (3) | XBoard, portable Java | K01 | ✅ |
| Playing strength (4) | Opening books, Minimax, tactical tests | F02, F03, F04 | ⚠️ Full-game strength is not substantiated |
| Efficiency (5) | Reactive Extensions, Alpha-Beta, efficient domain model, time limits | E01, E02 | ⚠️ Overlapping time limits |

#### KQS-01 Different time limits for the first response
**Conflict type:** K5 – ambiguous acceptance criteria
**Severity:** 🟡 Warning
**Affected files:**
- [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md) — E01: “within five seconds”; E02: the first response move “within a maximum of ten seconds.”
- [04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md) — “integration tests with time limits.”

**Description:** A response after eight seconds meets E02 but violates E01. No initialization exception is defined.

**Suggested resolution:**
> After the first response under E02, the Engine responds to every opponent move during a game with a move within five seconds.

#### KQS-02 Tactical tests do not substantiate playing strength
**Conflict type:** K5 – measurability gap
**Severity:** 🟡 Warning
**Affected files:**
- [01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md) — “reliably beat weak opponents and at least challenge casual players.”
- [04-02-Top-Level-Decomposition.md](arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md) — claims that acceptable playing strength is demonstrated by running through the scenarios.
- [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md) — F02, F03, F04.

**Description:** The scenarios have testable tactical outcomes but no criterion for performance over full games.

**Suggested resolution:**
> The assigned quality scenarios test minimum tactical abilities. They do not yet demonstrate that DokChess reliably beats weak opponents and challenges casual players.

Additionally, add a full-game scenario with defined opponents, time budget, sample size, and success threshold.

### 2. Strategy ↔ Decisions (S4 ↔ S9)

| Strategic approach (S4) | Decision (S9) | Status |
|---|---|---|
| XBoard integration over stdin/stdout | ADR 09-01 (`realizes`) | ✅ |
| Immutable domain objects | ADR 09-02 (`realizes`) | ✅ substantiated for `Stellung` |
| Readability over efficiency | ADR 09-02 (referenced from 4.2) | ✅ assessed trade-off |
| Interfaces, decomposition, Dependency Injection | no ADR | 🔲 |
| Reactive Extensions | no ADR | 🔲 |
| Opening books, Polyglot | no ADR | 🔲 |

#### KSE-01 Core structural and concurrency decisions lack ADRs
**Conflict type:** K4 – strategy without a decision record
**Severity:** 🟡 Warning
**Affected files:**
- [04-02-Top-Level-Decomposition.md](arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md) — “All parts are abstracted by interfaces, and implementations are assembled using Dependency Injection.”
- [04-04-Integration.md](arc-doc/04-Solution-Strategy/04-04-Integration.md) — integration using “Reactive Extensions.”

**Description:** `s04-sa-zerlegung`, `s04-sa-dependency-injection`, `s04-sa-schnittstellen-kernabstraktionen`, and `s04-sa-reactive-extensions` have no incoming `realizes` edge. Alternatives and trade-offs are missing. This is a documentation gap, not missing implementation.

**Suggested resolution:** Add two ADRs:
> Decouple the four main components through interfaces and assemble them using Dependency Injection so implementations remain independently replaceable and testable.
> Use Reactive Extensions to integrate the Engine so DokChess remains responsive while calculating moves.

#### KSE-02 Polyglot format choice lacks a decision trade-off
**Conflict type:** K4 – strategy without a decision record
**Severity:** 🟡 Warning
**Affected files:**
- [04-03-Game-Strategy.md](arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md) — “The ‘Polyglot Opening Book’ file format was implemented for integrating opening books.”

**Description:** The format selection is not justified, and no ADR addresses it.

**Suggested resolution:**
> DokChess initially integrates opening books in the Polyglot Opening Book format. Encapsulate the format integration behind a replaceable adapter.

### 3. Constraint Compliance (S2 ↔ S4/S8/S9)

Checked: 15 constraints, 16 `constrains` edges (3 explicit, 13 inferred). No substantiated violation.

#### KRC-01 Process, build, and convention requirements are not consistently traceable
**Conflict type:** K2/K3 – unchecked constraints, no substantiated violation
**Severity:** 🟢 Note
**Affected files:**
- [02-02-Organizational-Constraints.md](arc-doc/02-Constraints/02-02-Organizational-Constraints.md) — “buildable using Gradle alone, without an IDE”; GPLv3.
- [02-03-Conventions.md](arc-doc/02-Constraints/02-03-Conventions.md) — CheckStyle.
- [08-07-Testability.md](arc-doc/08-Cross-cutting-Concepts/08-07-Testability.md) — no Gradle/CheckStyle execution or license review.

**Description:** Seven constraints have no outgoing `constrains` edge (team, schedule, process model, development tools, version control, open source, coding conventions).

**Suggested resolution:**
> For each release, document the IDE-independent Gradle build, unit and integration tests, and CheckStyle check. The release evidence identifies the source code provided under GPLv3 and the license terms of integrated dependencies.

### 4. Context ↔ Building Blocks (S3 ↔ S5)

| External partner | Context (S3) | Building-block view (S5) | Status |
|---|---|---|---|
| Human opponent | Moves and draw offers | XBoard Protocol, no draw offers | 🟡 |
| Computer opponent | Same exchange | XBoard Protocol (inferred) | 🟡 |
| XBoard client | External frontend | Standard input/output → XBoard | ✅ |
| Openings / Polyglot | Optional, read-only | Opening subsystem, PolyglotOpeningBook | ✅ |
| Endgames | Optional in S3.1, not implemented in S3.2 | No integration | 🟡 |

#### KKB-01 Draw offers are included in the context but excluded from the building block
**Conflict type:** K1 – context interface is only partly covered
**Severity:** 🟡 Warning
**Affected files:**
- [03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md) — “for example, through their moves or through draw offers.”
- [05-02-XBoard-Protocol.md](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md) — “draw offers and resignation by the other side” are unsupported, while the text also claims the implementation “is sufficient for DokChess’s requirements.”

**Suggested resolution:**
> The currently supported information exchange includes game moves. Draw offers are not supported by the current XBoard integration. This limitation applies to both human and computer opponents.

#### KKB-02 Endgame partner is not labeled as an extension option
**Conflict type:** K1 – context interface has no building-block mapping
**Severity:** 🟡 Warning
**Affected files:**
- [03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md) — “Endgames (external system).”
- [05-01-Level-1.md](arc-doc/05-Building-Block-View/05-01-Level-1.md) — no interface.

**Description:** [3.2](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md) explains that implementation was omitted, but 3.1 and the diagram do not distinguish current scope from a possible extension.

**Suggested resolution:**
> Endgame books are a possible extension, not an optional integration that is currently available. No interface for them is provided in the building-block view; see section 3.2, “On Endgames.”

### 5. View Consistency (S5 ↔ S6 ↔ S7)

| Building block | S5 | S6 | S7 | Status |
|---|---|---|---|---|
| DokChess | White-box 5.1 | Subsystems involved | DokChess.jar (E) | ✅ |
| XBoard Protocol | 5.2 | Move calculation (E) | DokChess.jar (E) | ✅ |
| Chess Rules | 5.3 | Move calculation (E) | DokChess.jar (E) | ✅ |
| Engine | 5.4 | Move calculation (E) | DokChess.jar (E) | ✅ |
| Opening | 5.5 | Move calculation (E) | DokChess.jar (E), optional use | ✅ |
| Move Search | 5.7 | within Engine (I) | DokChess.jar (I) | ✅ plausible |
| Position Evaluation | 5.8 | within Engine (I) | DokChess.jar (I) | ✅ plausible |

No substantiated conflicts under K1–K6. Arena, JRE, and the startup script are external software or infrastructure. S7 intentionally shows a configuration without an opening book. `ziehen` changes the Engine state, while `ermittleDeinenZug` does not execute moves; this is not a contradiction.

### 6. Concepts ↔ Decisions (S8 ↔ S9)

| Element | Mapping | Reference |
|---|---|---|
| 8.1 Dependencies | Partly: omitting a framework is a decision | KKE-01 |
| 8.2 Domain model | Yes | `based_on` → ADR 09-02 |
| 8.3 User interface | Yes | `based_on` → ADR 09-01 |
| 8.4 / 8.5 / 8.7 | Yes | No ADR required |
| 8.6 Logging | Partly: deliberate omission is a decision | KKE-02 |

#### KKE-01 Framework omission is documented only in the dependencies concept
**Conflict type:** K2/K4
**Severity:** 🟡 Warning
**Affected files:**
- [08-01-Dependencies.md](arc-doc/08-Cross-cutting-Concepts/08-01-Dependencies.md) — “DokChess does not use a dedicated DI framework.”

**Description:** Setter injection belongs in S8. Deliberately omitting a DI framework and annotation-driven configuration is a system-wide decision (Spring/CDI are named as alternatives) that is missing from S9.

**Suggested resolution:** Add an ADR to S9 with the following core:
> DokChess does not mandate a DI framework and does not use annotation-driven configuration. Default wiring is performed in glue code and unit tests. Extensions may choose a DI framework; default wiring must be maintained manually.

#### KKE-02 Omission of internal logging and tracing remains in S8
**Conflict type:** K2/K4
**Severity:** 🟡 Warning
**Affected files:**
- [08-06-Logging.md](arc-doc/08-Cross-cutting-Concepts/08-06-Logging.md) — “Because of its availability, implementation of communication protocol tracing within DokChess was omitted.”
- [09-01-Integration.md](arc-doc/09-Architecture-Decisions/09-01-Integration.md) — mentions debugging support through Arena but does not decide on omitting logging.

**Suggested resolution:** Add an ADR to S9 with the following core:
> DokChess omits fine-grained internal logging, an integrated logging library, and its own XBoard communication tracing. Unit tests and logging by the preceding client are used for diagnostics. Internal operations cannot be traced through DokChess runtime logs, and communication traces depend on the client.

### 7. Risks ↔ Quality (S11 ↔ S1/S10)

| Quality goal (rank) | Threatening risks | Measures | Status |
|---|---|---|---|
| Analyzability (1) | 11.1, 11.3 | Proof of Concept; chess-puzzle tests do not verify understandability | ⚠️ |
| Modifiability (2) | none | none | ⚠️ Suspected gap |
| Interoperability (3) | 11.1 | Proof of Concept | ✅ |
| Playing strength (4) | 11.2, 11.3 | Scope reduction, chess-puzzle tests | ✅ |
| Efficiency (5) | 11.3 | Timing checks outside S11, not mapped | ⚠️ |

#### KRQ-01 Known validation risks are missing from the risk register
**Conflict type:** K4
**Severity:** 🔴 Critical
**Affected files:**
- [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md) — F01 (legal move), Z02 (detect an illegal starting position and end the game).
- [08-04-Validation.md](arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md) — no semantic position check; “In the worst case, the Engine responds with an illegal move.”
- [08-05-Error-Handling.md](arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md) — “DokChess then continues to operate ‘normally.’”
- [11-01-Frontend.md](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md), [11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md), [11-03-Playing-Strength.md](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md) — no validation risk.

**Description:** These known threats to F01 and Z02 are missing from S11. Chess-puzzle tests do not demonstrably address them.

**Suggested resolution:**
> Add the risk “Illegal input and book moves,” which threatens F01 and Z02. Measures: semantically validate starting positions before move calculation and end the game if invalid; check book moves for legality before output; add negative integration tests for both cases. Update 8.4 and 8.5 accordingly.

#### KRQ-02 Modifiability has no dedicated risk assessment
**Conflict type:** K1
**Severity:** 🟡 Warning
**Affected files:**
- [01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md) — modifiability, rank 2.
- [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md) — W04, W05, P01.
- [09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md) — interface changes affect the entire system.

**Description:** There is no incoming `threatens` edge. The widely used position interface makes W05 a plausible residual risk (suspected, not proven).

**Suggested resolution:**
> Add the risk “Replaceability of core components not demonstrated” (threatens W04, W05, P01). Measures: conduct example replacement exercises and record effort; use compliance with scenario limits as an acceptance criterion.

#### KRQ-03 Risk mitigation only partly addresses the trade-off
**Conflict type:** K2
**Severity:** 🟡 Warning
**Affected files:**
- [11-03-Playing-Strength.md](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md) — threatens playing strength, accessibility, and efficiency, but the mitigation primarily addresses playing strength.
- [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md) — W01, E01, E02.

**Suggested resolution:**
> Extend risk mitigation 11.3: chess-puzzle tests verify F02–F04, and the timing tests in 8.7 verify E01/E02 on defined reference hardware. Check changes intended to improve playing strength for understandability using W01; document any remaining trade-offs.

K3 (contradictory measures) is not substantiated. K5 cannot be assessed because all risks have `priority=not specified`.

## Conflict Map

| Section | Involved in conflicts |
|---|---|
| S9 — Architecture Decisions | 5 |
| S10 — Quality Requirements | 5 |
| S4 — Solution Strategy | 4 |
| S8 — Concepts | 4 |
| S11 — Risks | 3 |
| S1 — Introduction and Goals | 2 |
| S3 — Context and Scope | 2 |
| S5 — Building-Block View | 2 |
| S2 — Constraints | 1 |

## Summary

| Category | Count |
|---|---|
| 🔴 Critical findings | 4 (S8-01, S10-01, S11-01, KRQ-01) |
| 🟡 Warnings / recommendations | 50 |
| 🟢 Notes | 4 |

Findings S8-01, S11-01, and KRQ-01 share the same root cause: missing validation of positions and book moves against Z02/F01.

### Recommendations
1. **Close the validation gap:** Decide whether DokChess validates illegal positions and book moves. Then update 8.4/8.5, reconcile Z02/F01, and add a risk to section 11 (S8-01, S11-01, KRQ-01).
2. **Make quality scenarios measurable:** Add a playing-strength game scenario, disentangle E01/E02, and define reference hardware and test positions (S10-01/02/05, S02-02, S8-03).
3. **Assess risks:** Add likelihood, impact, and priority. Record modifiability as a risk and extend 11.3 to all threatened goals (S11-02, KRQ-02/03).
4. **Add missing ADRs:** Document DI/decomposition, Reactive Extensions, Polyglot format, omitting a DI framework, and omitting logging (KSE-01/02, KKE-01/02).
5. **Clarify draw offers and endgames:** Align the scope in 3.1 and 5.2 and label endgames as an extension option (S03-01, S05-01, KKB-01/02).
6. **Align goal names and dates:** Make “Attractive Playing Strength” consistent with 1.2 and clarify the ADR date and measurement basis (S04-01, S09-01/02).
7. **Extend the runtime view:** Add cancellation and error paths and the level 2 collaboration (S06-01/02/03, S05-02).
8. **Update the glossary and stakeholders** (S12-01 through S12-07, S01-01/02).
