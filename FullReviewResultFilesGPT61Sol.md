# arc42 Documentation Review

**Documentation:** [arc-doc](arc-doc/) · **System:** DokChess · **Review date:** 05.10.2026  
**Analysis mode:** FILE MODE, full review. No knowledge graph, graph scripts, or previous review reports were used as an analysis source.

## Scope of Review

The documentation uses a multi-folder layout. All 38 section files were read in full by the twelve section agents responsible for them. The seven specialized conflict agents additionally reviewed all files in their respective section combinations. Referenced diagrams and screenshots were included in the relevant section and conflict reviews. The [architecture overview](arc-doc/00-Overview/00-00-Overview.md) provides context: DokChess is primarily an educational architecture example. The [license file](arc-doc/LICENSE.md) is not part of an arc42 section and was not assessed for legal compliance.

This is a documentation review, not a source-code, runtime, performance, or license-compliance assessment. Statements about implementation and test results are evaluated only to the extent that they are supported by the documentation. Unknown configurations, thresholds, and responsibilities are not filled in or presented as established facts.

The suggested wording proposes changes to the documentation. Where it formulates a new requirement, its implementation or deliberate inclusion in the intended scope must be confirmed. Bracketed placeholders must be completed with validated subject-matter information before adoption. Historical project information is not deficient merely because it is old; however, unclear mixing of historical and current status is identified.

**Overall status: 🔴** One critical conflict concerns the promised complete set of FIDE rules and the explicitly omitted draw rules. The remaining findings are recommendations or notes, not demonstrated implementation defects.

## Overview

| Section | Status | Findings |
|---------|--------|---------|
| 1. Introduction and Goals | 🟡 | 3 recommendations: verifiability of goals and complete stakeholder expectations. |
| 2. Constraints | 🟡 | 5 recommendations: Java version, hardware profile, formats, efficiency references, and publication scope. |
| 3. Context and Scope | 🟡 | 3 recommendations, 1 note: actual interface scope, data flows, and technical mapping. |
| 4. Solution Strategy | 🟡 | 2 recommendations: consistent playing-strength goal and distinction between search variants. |
| 5. Building Block View | 🟡 | 2 recommendations: rationale for decomposition and limited rule scope. |
| 6. Runtime View | 🟡 | 1 recommendation: explicitly show further input processing during a search. |
| 7. Deployment View | 🟡 | 2 recommendations, 1 note: rationale, explicit building-block mapping, and infrastructure limits. |
| 8. Concepts | 🟡 | 2 recommendations, 1 note: recovery after errors, cross-references, and FEN limitations. |
| 9. Architecture Decisions | 🟡 | 2 recommendations, 1 note: date and basis of decisions, benchmark evidence, and concurrency. |
| 10. Quality Requirements | 🟡 | 4 recommendations: playing-strength acceptance, measurable test steps, timing, and error responses. |
| 11. Risks | 🟡 | 3 recommendations: prioritization, consequences of omitted rules, and success criteria. |
| 12. Glossary | 🟡 | 5 recommendations: key terms and more precise chess-rule definitions. |

## Section Reviews

### Section 1: Introduction and Goals

**Strengths:** The educational purpose, key functions, and distinction from maximum playing strength are clear. Five architecture-relevant quality goals are broadly prioritized and linked to Section 10. Three files were reviewed.

#### S01-01 Link quality goals to verifiable evidence

**Severity:** 🟡 Recommendation  
**File:** [01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md#L9)  
**Criterion:** Specify quality goals through verifiable scenarios.

**Finding:** Phrases such as “quickly,” “reasonable effort,” and “strong enough” are useful in an overview, but need traceable acceptance criteria in S10. Time limits are already provided there; acceptance of playing strength in particular remains open. See S10-01 through S10-03.

**Suggested change:**
> The quality goals are specified through the scenarios in Section 10. The time and effort limits stated there apply under the documented test conditions. Reference opponents, test cases, and acceptance criteria for playing strength remain to be defined.

#### S01-02 Add players as stakeholders

**Severity:** 🟡 Recommendation  
**Files:** [01-01-Requirements-Overview.md](arc-doc/01-Introduction-and-Goals/01-01-Requirements-Overview.md#L10), [01-03-Stakeholders.md](arc-doc/01-Introduction-and-Goals/01-03-Stakeholders.md#L9)  
**Criterion:** Relevant stakeholders and their expectations.

**Finding:** Casual players and human opponents are identified as the target audience and playing partners, but are missing from the stakeholder table.

**Suggested change:** Add a table row:
> | Human players, especially casual players | Expect games that follow the rules, understandable frontend feedback, and a level of playing strength that is challenging without overshadowing the example's educational purpose. The specific playing-strength target is defined in Section 10. |

#### S01-03 Clarify the organization's expectations

**Severity:** 🟡 Recommendation  
**File:** [01-03-Stakeholders.md](arc-doc/01-Introduction-and-Goals/01-03-Stakeholders.md#L12)  
**Criterion:** Document expectations rather than background information alone.

**Finding:** The training offering and employer relationship are described for oose, but no specific expectation for DokChess is stated. No responsibility for maintenance or decisions can be inferred from this.

**Suggested change:** Clarify the table row:
> | oose Innovative Informatik | Expectation for DokChess as a training example: [confirm the specific expectation]. This documentation does not assign responsibility for maintenance or architecture decisions. |

### Section 2: Constraints

**Strengths:** Technical and organizational constraints, as well as conventions, are separated and presented in tables. Building without an IDE, development tools, license, and hosting are explicitly identified. Three files were reviewed.

#### S02-01 Clarify the Java target version

**Severity:** 🟡 Recommendation  
**File:** [02-01-Technical-Constraints.md](arc-doc/02-Constraints/02-01-Technical-Constraints.md#L9)  
**Criterion:** Distinguish binding technical constraints from development milestones.

**Finding:** Java SE 6, 7, and 11 are listed as development milestones; the binding minimum or target version and any guarantee for later versions remain unclear.

**Suggested change:**
> The Java SE versions listed describe development milestones for DokChess. For the version documented here, Java SE [specify minimum version] is the minimum; it was tested with [add JDK/JRE version]. Later Java versions are welcome, but are not guaranteed without corresponding tests.

#### S02-02 Qualify the qualitative hardware constraint

**Severity:** 🟡 Recommendation  
**File:** [02-01-Technical-Constraints.md](arc-doc/02-Constraints/02-01-Technical-Constraints.md#L7)  
**Criterion:** Verifiability of technical constraints.

**Finding:** “A standard off-the-shelf laptop” explains the demonstration purpose, but does not define a reproducible hardware profile for efficiency tests.

**Suggested change:**
> Running on a standard off-the-shelf laptop is a qualitative goal for seminars and conferences. No minimum configuration is guaranteed here. A documented reference platform is used for the E01 and E02 timing measurements.

#### S02-03 Map standards to chess data types

**Severity:** 🟡 Recommendation  
**File:** [02-03-Conventions.md](arc-doc/02-Constraints/02-03-Conventions.md#L10)  
**Criterion:** Make conventions actionable.

**Finding:** Established open standards are required without identifying the relevant descriptions here. XBoard, Polyglot, and FEN are already documented in other sections; no blanket requirement for a new format is missing.

**Suggested change:**
> Protocol communication uses XBoard (Section 5.2), optional opening-book access uses Polyglot (Section 5.5), and test positions are specified in FEN (Section 8.7). For any other data types actually used, the selected standard is identified in the relevant building-block or concept description; no custom exchange formats are introduced.

#### S02-04 Link efficiency tests to requirements

**Severity:** 🟡 Recommendation  
**File:** [02-02-Organizational-Constraints.md](arc-doc/02-Constraints/02-02-Organizational-Constraints.md#L12)  
**Criterion:** Traceably connect requirements and test methods.

**Finding:** JUnit is intended to verify efficiency requirements, but the specific references are missing here.

**Suggested change:**
> JUnit tests verify the efficiency requirements E01 and E02 from Section 10.2. The relevant tests document the reference platform, search configuration, and measurement limits, and reference the corresponding scenario ID.

#### S02-05 Clarify the publication scope

**Severity:** 🟡 Recommendation  
**File:** [02-02-Organizational-Constraints.md](arc-doc/02-Constraints/02-02-Organizational-Constraints.md#L13)  
**Criterion:** Clear organizational constraints.

**Finding:** “The source code of the solution, or at least parts of it” leaves the promised publication scope open. This does not establish a license violation.

**Suggested change:**
> [Specify whether the complete DokChess source code or particular named parts] are published under the GNU General Public License Version 3.0. The publication scope and repository location are stated in the project description.

### Section 3: Context and Scope

**Strengths:** The business and technical black-box views distinguish opponents, clients, and libraries. XBoard, Polyglot, and read-only book access are described. Two files and both context diagrams were reviewed.

#### S03-01 Distinguish draw offers from the actually supported scope

**Severity:** 🟡 Recommendation  
**Files:** [03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L13), [05-02-XBoard-Protocol.md](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md#L42)  
**Criterion:** The context must not imply unsupported interface capabilities.

**Finding:** The context mentions draw offers as an exchange between opponents. S5, however, identifies draw offers and resignation by the opponent as unsupported features. Cross-section classification: KKB-01.

**Suggested change:**
> DokChess exchanges moves with its opponent. Draw offers and resignation by the other side are possible business interactions in a chess game, but are not supported by the XBoard implementation documented here.

#### S03-02 Clearly mark the endgame database as a future option

**Severity:** 🟡 Recommendation  
**Files:** [03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L28), [03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md#L21)  
**Criterion:** Distinguish current system scope from possible extensions.

**Finding:** The business text and diagram show the optional endgame connection. Only the technical context explicitly states that it is not implemented. No currently promised implementation is missing, but the labeling is inconsistent.

**Suggested change:**
> The endgame database is a possible future extension and is not connected in the current version. The corresponding link in the business context diagram does not represent an existing technical connection.

Also label the connection in the diagram “future, not implemented.”

#### S03-03 Add business data flows

**Severity:** 🟡 Recommendation  
**File:** [03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L5)  
**Criterion:** Inputs/outputs and direction of external relationships.

**Finding:** The business diagram shows connections without data-flow labels. The text includes examples, but no concise, complete mapping.

**Suggested change:** Add a table to the context:
> | Partner | From the outside to DokChess | From DokChess to the outside | Technical representation |
> | --- | --- | --- | --- |
> | Opponent, via a client | Opponent's move and supported control commands | Engine move and supported responses | XBoard over standard input/output |
> | Optional opening book | Matching book move or no match | Position as a search criterion for local read-only access | Polyglot file |
> | Endgame database | No current input | No current output | Not yet implemented |

#### S03-04 Explain the business and technical mapping of opponents

**Severity:** 🟢 Note  
**Files:** [03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L11), [03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md#L9)  
**Criterion:** Map business partners to technical counterparts.

**Finding:** Human and computer opponents are distinguished from a business perspective; technically, only an XBoard client appears. This does not establish a direct engine-to-engine connection. See KKB-02.

**Suggested change:**
> From a business perspective, the opponent may be a human or another engine. Technically, DokChess communicates with an XBoard-compatible client over standard input/output. For games against another engine, the client mediating the game still needs to be specified here; a direct engine-to-engine connection is not guaranteed.

### Section 4: Solution Strategy

**Strengths:** The strategy connects quality goals with design approaches and refers to building blocks, concepts, runtime, and ADRs. Interchangeability and the priority given to comprehensibility are explained clearly. Four files were reviewed.

#### S04-01 Use a consistent name for the playing-strength goal

**Severity:** 🟡 Recommendation  
**Files:** [04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md#L12), [01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md#L12)  
**Criterion:** Traceability from the strategy to quality goals.

**Finding:** S1 uses “Acceptable playing strength (functional suitability),” while S4 uses “Attractive playing strength (attractiveness).” The quality tree allows multiple mappings, but the goal name should still remain consistent.

**Suggested change:** Replace the strategy table row:
> | Acceptable playing strength (functional suitability; also attractiveness) | Integration of opening books; Minimax and suitable position evaluation; integration tests with tactical problems and mate scenarios as specified in F02–F04 |

#### S04-02 Distinguish the algorithm, search adapter, and default configuration

**Severity:** 🟡 Recommendation  
**Files:** [04-03-Game-Strategy.md](arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md#L8), [05-07-Move-Search.md](arc-doc/05-Building-Block-View/05-07-Move-Search.md#L16)  
**Criterion:** Clearly describe the strategic concurrency model.

**Finding:** S4 mentions a non-concurrent base Minimax alongside parallel and reactive processing. S5 already describes a blocking algorithm and a parallel search adapter. These layers are compatible, but the specific default configuration remains unclear. See KQS-02.

**Suggested change:**
> `MinimaxAlgorithmus` calculates a move synchronously and deterministically. `MinimaxParalleleSuche` implements the search interface, explores subtrees in parallel, and returns candidates through the observer. The default configuration of the DokChess version described here uses [specify the actual search implementation and search depth]. Parallel search and processing further XBoard input are separate properties.

### Section 5: Building Block View

**Strengths:** The decomposition from Level 1 down to the engine white box is traceable. Responsibilities, interfaces, packages, and limitations are mostly specified. Eight files and eight referenced diagrams were reviewed. The finding about draw offers is tracked under S03-01 and KKB-01 rather than repeated as an additional S5 finding.

#### S05-01 Explain the decomposition

**Severity:** 🟡 Recommendation  
**File:** [05-01-Level-1.md](arc-doc/05-Building-Block-View/05-01-Level-1.md#L5)  
**Criterion:** Rationale for the static allocation of responsibilities.

**Finding:** The four subsystems are shown and described, but the decomposition along these responsibilities is not explicitly explained.

**Suggested change:**
> The decomposition separates protocol communication, chess rules, move calculation, and opening knowledge. This allows protocol processing and opening-book access to change without mixing their technical details with the game rules or search strategy.

#### S05-02 Do not present the rule scope as complete

**Severity:** 🟡 Recommendation  
**File:** [05-03-Game-Rules.md](arc-doc/05-Building-Block-View/05-03-Game-Rules.md#L7)  
**Criterion:** Accurately describe the purpose and limitations of the building block.

**Finding:** The introductory statement about FIDE sounds comprehensive, while limited draw detection is documented later. The cross-cutting promise conflict is KRQ-01.

**Suggested change:**
> The subsystem implements the chess rules supported by DokChess. It determines legal moves and detects check, checkmate, and stalemate. Draw detection is limited: the 50-move rule and threefold repetition are not implemented. Accordingly, a complete implementation of all FIDE rules is not guaranteed.

### Section 6: Runtime View

**Strengths:** The central scenario shows validation, an opening-book query, asynchronous move candidates, search completion, and output. It consistently uses the subsystems from S5. One file and the sequence diagram were reviewed.

#### S06-01 Show input during a search in the scenario

**Severity:** 🟡 Recommendation  
**File:** [06-01-Move-Calculation.md](arc-doc/06-Runtime-View/06-01-Move-Calculation.md#L14)  
**Criterion:** Make architecture-relevant runtime behavior concrete.

**Finding:** The text requires a response to further input during long calculations. The diagram shows asynchronous candidates, but no additional client input. Candidate events alone do not demonstrate further protocol processing.

**Suggested change:**
> The engine returns candidate moves asynchronously. The flow shown does not include processing further XBoard input while a search is running. A supplementary scenario documents [specify a supported control command], its handling by the protocol subsystem, and the resulting engine action.

Add the supplementary sequence diagram only after confirming the actual flow; an abort path must not be inferred from asynchrony alone.

### Section 7: Deployment View

**Strengths:** The local Windows configuration identifies Arena, JRE, JAR, batch file, storage location, and standard input/output. The variant without an opening book and the wrapper issue are visible. One file and the deployment diagram were reviewed; cloud infrastructure is not required.

#### S07-01 Explain the purpose of the example configuration

**Severity:** 🟡 Recommendation  
**File:** [07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md#L5)  
**Criterion:** Rationale for the deployment shown.

**Finding:** Windows and Arena are given as an example. The educational purpose and limitations of this variant should be explicitly distinguished from a general platform commitment.

**Suggested change:**
> This diagram illustrates local use of DokChess on Windows with Arena on a PC. It explains the required runtime and startup artifacts and is not a complete description of all supported frontends or operating systems.

#### S07-02 Explicitly map building blocks to the JAR

**Severity:** 🟡 Recommendation  
**File:** [07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md#L16)  
**Criterion:** Map software building blocks to infrastructure.

**Finding:** “All modules” in the JAR is plausible, but only implicitly connected to the four subsystems from S5. No additional deployment level is needed for this.

**Suggested change:**
> DokChess.jar contains the XBoard protocol, game rules, engine, and opening subsystems. The batch file launches the JAR in the Java Runtime Environment on the Windows PC. This example variant does not use an external opening book.

#### S07-03 Be transparent about missing infrastructure metrics

**Severity:** 🟢 Note  
**File:** [07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md#L10)  
**Criterion:** Scope of infrastructure prerequisites.

**Finding:** CPU, memory, and specific version limits are not specified. This is not a critical deficiency for an example, but no performance evidence can be inferred from it.

**Suggested change:**
> No specific CPU or memory limits are specified for this example configuration. The environment for reproducible response-time tests is documented under E01 and E02.

### Section 8: Cross-cutting Concepts

**Strengths:** Dependencies, domain model, user interface, validation, error handling, logging, and testability are appropriately selected. Seven files and seven related images were reviewed. No blanket gap is inferred for cloud, security, or operational concepts from this local example.

#### S08-01 Limit continuation after unexpected exceptions

**Severity:** 🟡 Recommendation  
**File:** [08-05-Error-Handling.md](arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md#L9)  
**Criterion:** Handle error classes and consequences traceably.

**Finding:** Unexpected exceptions are considered programming errors, while XBoard catches all exceptions and DokChess continues “normally.” The documentation does not define the boundary up to which a consistent game state and safe continuation can be assumed.

**Suggested change, as a requirement to be confirmed:**
> Expected runtime errors are reported to the client using `tellusererror`. Whether to continue after unexpected exceptions must not be left solely to the user's judgment. A game is continued only if the game state is demonstrably consistent; otherwise, it is terminated or reinitialized. The specific handling and diagnosis of unexpected exceptions remain to be defined.

#### S08-02 Link concept implementations to building blocks

**Severity:** 🟡 Recommendation  
**Files:** [08-04-Validation.md](arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md#L5), [08-05-Error-Handling.md](arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md#L11), [08-06-Logging.md](arc-doc/08-Cross-cutting-Concepts/08-06-Logging.md#L13), [08-07-Testability.md](arc-doc/08-Cross-cutting-Concepts/08-07-Testability.md#L12)  
**Criterion:** Trace cross-cutting rules to the affected building blocks.

**Finding:** The concepts name subsystems, but link to their building-block descriptions less consistently than S8.1 and S8.2.

**Suggested change:** Add the following as a cross-reference in each relevant concept:
> Validation: see the [XBoard protocol](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md), [game rules](arc-doc/05-Building-Block-View/05-03-Game-Rules.md), and [opening](arc-doc/05-Building-Block-View/05-05-Opening.md) building blocks. Error handling: see the XBoard protocol and [engine](arc-doc/05-Building-Block-View/05-04-Engine.md). Logging: see the XBoard protocol. Testability: see the game rules, engine, and [move search](arc-doc/05-Building-Block-View/05-07-Move-Search.md).

When incorporating these into S8, make the links relative to the relevant section folder.

#### S08-03 Do not equate FEN with the complete game history

**Severity:** 🟢 Note  
**Files:** [08-02-Domain-Model.md](arc-doc/08-Cross-cutting-Concepts/08-02-Domain-Model.md#L27), [08-07-Testability.md](arc-doc/08-Cross-cutting-Concepts/08-07-Testability.md#L16)  
**Criterion:** Define domain data and its limitations precisely.

**Finding:** FEN is described as the “complete game situation.” It contains the current position and counters, not the entire game history. Which FEN counters the domain object retains internally remains unspecified.

**Suggested change:**
> FEN describes the current position, including the move counters represented in the notation, not the complete game history. A previous repetition cannot be fully determined from a single FEN representation. Which FEN fields the `Stellung` class models internally should be documented separately.

### Section 9: Architecture Decisions

**Strengths:** Both decisions have a status and date, and identify alternatives, influencing factors, and consequences. The protocol choice and immutable position objects are supported by traceable reasoning. Two files were reviewed; using an ADR structure other than a particular template would not be a deficiency.

#### S09-01 Distinguish the decision date from historical evidence

**Severity:** 🟡 Recommendation  
**File:** [09-01-Integration.md](arc-doc/09-Architecture-Decisions/09-01-Integration.md#L5)  
**Criterion:** Temporal validity and reliability of the decision basis.

**Finding:** The status is dated 10 March 2026, while the frontends studied date from 2011. There is no evidence for the assumption that the few frontends reviewed cover all relevant options. It remains unclear whether 2026 marks a renewed decision or merely a documentation update.

**Suggested change:**
> The frontend comparison data come from the 2011 survey. The status date, 10 March 2026, indicates [clarify whether this is decision confirmation or editorial revision]. The decision applies to the documented requirements context; it does not demonstrate current frontend compatibility or comprehensive market coverage.

#### S09-02 Do not treat prototype measurements as unsupported evidence of meeting thresholds

**Severity:** 🟡 Recommendation  
**File:** [09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md#L50)  
**Criterion:** Traceable assessment of the efficiency trade-off.

**Finding:** Mate search, Minimax, and mate in three are identified as the measurement context. However, the claims “approx. 30 percent” and “within the required limits” lack reference hardware, absolute runtimes, specific thresholds, and a reproducible test case.

**Suggested change:**
> In the prototype comparison for mate search, the immutable variant had a runtime approximately 30 percent longer. Without a documented test position, platform, absolute timings, and acceptance threshold, this measurement is not reproducible and therefore does not by itself demonstrate compliance with E01 or E02. Add these details; until then, treat it as a preliminary decision basis.

#### S09-03 Do not present the concurrency benefit as a guarantee

**Severity:** 🟢 Note  
**File:** [09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md#L49)  
**Criterion:** Scope of the consequences of a decision.

**Finding:** Immutable positions facilitate parallel processing; this does not mean that all shared resources or the stateful engine are thread-safe. No such defect has been demonstrated.

**Suggested change:**
> The immutability of `Stellung` facilitates concurrent search, but does not guarantee thread safety for the overall system. Shared resources in the specific search and engine configuration must be considered separately.

### Section 10: Quality Requirements

**Strengths:** The quality tree and table cover all five prioritized goals. Scenario IDs match the diagram. Time limits and some effort limits are already concrete. Two files and the quality tree were reviewed; F04 is explicitly mapped to the playing-strength goal.

#### S10-01 Distinguish tactical tests from playing-strength acceptance

**Severity:** 🟡 Recommendation  
**Files:** [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L19), [01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md#L12)  
**Criterion:** Testable scenarios and coverage of the quality goal.

**Finding:** F02–F04 describe useful tactical situations, but do not specify fixed starting positions and acceptance evaluation. Individual tactical tests also do not demonstrate that DokChess reliably beats weak opponents and challenges casual players. This is an evidence gap, not a demonstrated engine failure, and therefore not a critical finding.

**Suggested change:**
> F02–F04 use the defined set of positions [add FEN positions and expected outcomes] with [add search configuration]. For F04, the forced mate is checked against all relevant replies. The general playing-strength goal is additionally accepted using [specify reference opponents, time control, number of games, and success criteria]. Tactical tests and playing-strength acceptance are separate forms of evidence.

#### S10-02 Define success for comprehensibility and extensibility scenarios

**Severity:** 🟡 Recommendation  
**File:** [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L12)  
**Criterion:** Make expected responses and observable criteria concrete.

**Finding:** W01 has a time limit but no observable comprehension check. “Immediately” and “without detours” are subjective. W04 and P01 already contain objective prohibitions on changes; what is mainly missing is a baseline configuration and test steps, not a blanket additional time limit.

**Suggested change:**
> W01 is satisfied if, within 15 minutes, the test participant can correctly explain the four subsystems, their responsibilities, and the move-calculation flow. Tasks and permitted search times for W02 and W03 are defined before testing. W04 and P01 are tested against a documented baseline version; existing source files remain unchanged, and the new evaluator or protocol is actually used in an integration test.

#### S10-03 Verify time limits under reproducible conditions

**Severity:** 🟡 Recommendation  
**File:** [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L22)  
**Criterion:** Reproducible efficiency scenarios and a clearly defined measurement scope.

**Finding:** E01 requires five seconds; E02 requires ten seconds for the first move and a response within five seconds at the latest. The platform, search configuration, and start of measurement are missing. It must also be clarified whether E02 is an exception to E01 or a startup case with additional initialization costs.

**Suggested change:**
> E01 and E02 are tested on [specify hardware, operating system, and JVM] with [specify position set and search configuration]. E01 measures from acceptance of the opponent's move to output of the engine's move and applies to games in progress. E02 describes the separate startup case with [clarify the scope of initialization]; the ten-second limit applies to the first move and the five-second limit to the “thinking” response.

Adopt this distinction only if the exception is intended; otherwise align E01 and E02 to the same move-response boundary.

#### S10-04 Define error responses and state invariants

**Severity:** 🟡 Recommendation  
**File:** [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L24)  
**Criterion:** Error scenarios with observable responses.

**Finding:** Z01 and Z02 mention rejection or game termination, but specify neither a concrete external response nor evidence that processing continues “without error.” Test cases for invalid moves and positions are not identified.

**Suggested change:**
> Z01 uses [add an invalid move and starting position]. DokChess reports [confirm the intended XBoard response], leaves the position unchanged, and then accepts a specified legal move. Z02 uses [add an invalid starting position]; DokChess reports [confirm the error response] and does not start move calculation. The resulting protocol and game state are explicitly defined and tested.

### Section 11: Risks and Technical Debt

**Strengths:** The three risks identify causes, impacts, mitigations, and contingency plans. Cross-references to requirements and quality are present. Three files were reviewed.

#### S11-01 Prioritize risks

**Severity:** 🟡 Recommendation  
**Files:** [11-01-Frontend.md](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md#L3), [11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md#L3), [11-03-Playing-Strength.md](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md#L3)  
**Criterion:** Action-oriented risk assessment.

**Finding:** The risks are described, but are not visibly assessed or ordered by priority. A qualitative assessment is sufficient for this example; invented probabilities would add no value.

**Suggested change:**
> Assess the likelihood and impact of each risk qualitatively and derive a priority from them. State the assessment date and validity period. Sort the overview by priority; mark missing assessments as “not yet assessed.”

#### S11-02 Accurately describe the consequences of reducing the rule scope

**Severity:** 🟡 Recommendation  
**File:** [11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md#L23)  
**Criterion:** Accurately describe the effects of risk mitigations.

**Finding:** Omitting the 50-move rule and threefold repetition is presented as having no consequences for correctness. Individual moves may still be legal, but draw claims and game endings are not fully covered. The conflict with the requirements is KRQ-01.

**Suggested change:**
> Temporarily omitting the 50-move rule and threefold repetition reduces implementation effort, but limits the detection of draw claims. Game handling is therefore not fully FIDE-compliant. State this limitation explicitly in the feature scope.

#### S11-03 Connect mitigations to acceptance and project status

**Severity:** 🟡 Recommendation  
**Files:** [11-01-Frontend.md](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md#L19), [11-03-Playing-Strength.md](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md#L21)  
**Criterion:** Make mitigations testable and traceable.

**Finding:** A PoC and chess problems are suitable mitigations; success criteria and results or open status are missing. Given the historical dates, it must be clear whether the text describes a plan from that time or current open risks.

**Suggested change:**
> Evaluate the frontend PoC against K01 and documented integration steps. Playing-strength tests use the test cases and acceptance criteria defined in Section 10. For each mitigation, state its test status and result or “not yet performed.” Label historical plans as such rather than presenting them as a current list of mitigations.

### Section 12: Glossary

**Strengths:** The glossary is presented as a table, contains 24 entries, and covers important chess and computer-chess terms. Two files were reviewed. Translation lists are not needed without a multilingual usage context.

#### S12-01 Add key architecture and search terms

**Severity:** 🟡 Recommendation  
**Files:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md), [08-02-Domain-Model.md](arc-doc/08-Cross-cutting-Concepts/08-02-Domain-Model.md#L27), [05-07-Move-Search.md](arc-doc/05-Building-Block-View/05-07-Move-Search.md#L34)  
**Criterion:** Shared understanding of key domain terms.

**Finding:** Position, position evaluation, and search depth are central to the architecture, but are missing from the glossary.

**Suggested change:**
> | Position | Current game situation, including piece placement, the player to move, and relevant move rights. The domain model describes any additional state data stored by DokChess. |
> | Position evaluation | A numerical value expressing the advantage of a position from a defined player's perspective. |
> | Search depth | Number of half-moves a search examines ahead. |

#### S12-02 Do not define an endgame by piece types

**Severity:** 🟡 Recommendation  
**File:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L8)  
**Criterion:** A clear domain definition.

**Finding:** “Few piece types” is not a suitable general characteristic; the intended meaning is typically reduced material.

**Suggested change:**
> | Endgame | Late phase of a chess game, typically after many pieces have been exchanged and little material remains on the board. |

#### S12-03 Specify the time window for en passant

**Severity:** 🟡 Recommendation  
**File:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L10)  
**Criterion:** Explain rule terms unambiguously.

**Finding:** The definition does not specify that the capture is permitted only on the immediately following move.

**Suggested change:**
> | En passant | Special pawn rule: If an opposing pawn advances two squares from its starting rank and ends up beside one's own pawn, the latter may capture it on the very next move as if the opposing pawn had advanced only one square. |

#### S12-04 Clarify how the 50-move rule is counted

**Severity:** 🟡 Recommendation  
**File:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L5)  
**Criterion:** Distinguish full moves from half-moves.

**Finding:** “For 50 moves” does not clarify whether this means the moves of one player or both players.

**Suggested change:**
> | 50-move rule | Under the applicable FIDE conditions, a player may claim a draw if neither a pawn has moved nor a piece has been captured in the last 50 moves by each player; this corresponds to 100 half-moves. |

#### S12-05 Define when positions count as identical for repetition

**Severity:** 🟡 Recommendation  
**File:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L25)  
**Criterion:** Specify the prerequisites of the rule.

**Finding:** “The same position” is not explained. The player to move and the possible moves, especially castling and en passant rights, matter—not just piece placement.

**Suggested change:**
> | Threefold repetition | Under the applicable FIDE conditions, a player may claim a draw if the same position occurs at least for the third time. Piece placement and the player to move must be the same, as must the possible moves, especially castling and en passant rights. |

## Cross-section Conflicts

The following matrices distinguish contradictions from mapping, evidence, and structural issues. A warning does not automatically indicate an implementation defect. Repeated issues from section reviews are linked by finding IDs.

| Konfliktdimension | Status | Befunde |
|---|---|---|
| Quality thread (S1 ↔ S4 ↔ S10) | 🟡 | 3 warnings: mate evaluation unexplained, default configuration open, timing test not reproducible. |
| Strategy ↔ Decisions (S4 ↔ S9) | 🟢 | No conflicts; XBoard and immutable positions are consistently justified. |
| Constraint compliance (S2 ↔ S4/S8/S9) | 🟢 | No demonstrated violations; open efficiency evidence is addressed in S02-02, S09-02, and S10-03. |
| Context ↔ Building Blocks (S3 ↔ S5) | 🟡 | 2 warnings: draw offers and mapping of the computer opponent. |
| View consistency (S5 ↔ S6 ↔ S7) | 🟢 | No conflicts; optional book use and the example without a book are compatible. |
| Concepts ↔ Decisions (S8 ↔ S9) | 🟢 | 1 note: the decision not to use a DI framework could be made easier to find as a decision. |
| Risks ↔ Quality (S11 ↔ S1/S10) | 🔴 | 1 critical conflict, 3 warnings: rule completeness and partially open quality assurance. |

### 1. Quality Thread (S1 ↔ S4 ↔ S10)

| Quality goal from S1 | Strategy in S4 | Scenarios in S10 | Assessment |
|---|---|---|---|
| Accessible example | arc42 overview, domain model, German names | W01–W03, W05 | Covered in substance; clarify success evaluation, S10-02. |
| Experimentation platform | Interfaces, DI, immutable objects | W04, W05, P01 | Generally consistent. |
| Existing frontends | XBoard and Java | K01 | Generally consistent. |
| Acceptable playing strength | Opening book, Minimax, material evaluation | F02–F04 | Clarify tactical acceptance and terminal evaluations. |
| Fast responses | Search variants, reactive integration, timing tests | E01, E02 | Clarify configuration, measurement conditions, and startup case. |

#### KQS-01 The described evaluation does not explain the mate-in-two requirement

**Conflict type:** K2 – Strategy does not traceably support the quality requirement  
**Severity:** 🟡 Warning  
**Sections involved:** S4, S10  
**Affected files:** [04-03-Game-Strategy.md](arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md#L8), [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L21)

**Description:** S4 describes only material evaluation at terminal nodes, while also stating that the simple implementations meet the scenarios. F04 requires a forced mate in two. Material evaluation alone does not explain preferring mate; separate handling of terminal game outcomes is possible, but is not documented here. The review does not establish a search defect. F04 is correctly mapped in the quality tree.

**Suggested resolution:** After checking the actual search behavior, add:
> Explicitly describe how terminal game outcomes are handled for F04. If checkmate and stalemate are evaluated separately from the material heuristic, specify those values and the priority of checkmate over material gains. The mate-in-two test configuration examines the required four half-moves and checks the forced mate against the possible replies.

### KQS-02 Concurrency and the default configuration remain unclear

**Conflict type:** K2 – Incomplete strategy mapping  
**Severity:** 🟡 Warning  
**Sections involved:** S4, S10  
**Affected files:** [04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md#L13), [04-03-Game-Strategy.md](arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md#L8), [04-04-Integration.md](arc-doc/04-Solution-Strategy/04-04-Integration.md#L11), [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L22)

**Description:** The overview and integration describe reactive or concurrent processing, while the base implementation is not concurrent. S5 describes compatible algorithm and adapter layers. What remains unclear is which concrete wiring satisfies the quality commitments. This is a traceability gap, not a demonstrated contradiction between a synchronous core and an asynchronous adapter.

**Suggested resolution:** In addition to S04-02, add:
> E01 and E02 are tested using the default configuration [specify search implementation, adapter, search depth, and degree of parallelism]. The supplementary runtime scenario in Section 6 describes which additional XBoard commands are processed during a search.

### KQS-03 Efficiency goal and claimed satisfaction without reproducible evidence

**Conflict type:** K5 – Insufficient measurability  
**Severity:** 🟡 Warning  
**Sections involved:** S1, S4, S10  
**Affected files:** [01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md#L13), [04-03-Game-Strategy.md](arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md#L8), [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L22)

**Description:** Without a reference platform and test configuration, the efficiency strategy and the claim that the baseline meets the scenarios cannot be independently verified. Time limits already exist and need not be invented again. See S10-03.

**Suggested resolution:**
> The claim that E01 and E02 are satisfied refers to [add documented test run] under the conditions specified in Section 10.2. Until such evidence is documented, the strategy describes the intended approach, not demonstrated compliance.

### 2. Strategy ↔ Decisions (S4 ↔ S9)

| Strategy | Decision | Outcome |
|---|---|---|
| XBoard as the communication protocol | ADR 9.1 selects XBoard as primary and allows later extension | Consistent. |
| Immutable position | ADR 9.2 selects immutable position objects and explains the consequences | Consistent. |
| Interchangeable or parallel search | ADR 9.2 notes improved suitability for concurrency | No contradiction. |
| Polyglot and Reactive Extensions | No dedicated ADR in S9 | This alone does not constitute a conflict. |

**No KSE findings.** The strategic overview and decision rationale complement each other appropriately. Historical context and measurement evidence are handled locally under S09-01 and S09-02, not counted as strategy–ADR conflicts.

### 3. Constraint Compliance (S2 ↔ S4/S8/S9)

| Constraint | Downstream statements | Assessment |
|---|---|---|
| Standard laptop | Efficiency approaches, timeout tests, and prototype comparison | No demonstrated violation; reference platform and evidence remain open. |
| Windows and Java; other operating systems are welcome | Java program, XBoard, Windows batch startup | Compatible; other systems are not a binding commitment. |
| Free software preferred | Free frontends considered; no mandatory DI framework dependency | No demonstrated violation. |
| JUnit and efficiency tests | JUnit 4, testability, and time limits described | Consistent in the documentation. |
| Team, schedule, tools, Gradle, version control | No contradictory decision in S4/S8/S9 | No conflict; execution not reviewed. |
| GPLv3 and publication | No contradictory decision documented | This review makes no legal compliance claim. |
| arc42, German identifiers, Java/CheckStyle conventions | arc42 and German domain terms referenced | No conflict; CheckStyle execution not reviewed. |
| Established chess formats | XBoard, Polyglot, and FEN | Consistent. |

**No KRC findings.** Missing current measurement or license evidence is not equivalent to demonstrated constraint violations. Combined efficiency testing on target hardware is addressed by S02-02, S09-02, and S10-03. No claim is made that such tests have already been passed.

### 4. Context ↔ Building Blocks (S3 ↔ S5)

| Partner / Exchange | Context | Building-block view | Assessment |
|---|---|---|---|
| Human via graphical client | Human opponent and XBoard client | XBoard protocol with standard input/output | Consistent. |
| Computer opponent | Another chess engine as opponent | Generic client connection | Clarify technical mediation. |
| Draw offers | Mentioned as information exchange | Unsupported protocol feature | Scope is contradictory or misleading. |
| Optional opening book | Polyglot, read-only access | Opening building block and Polyglot adapter | Consistent. |
| Endgame database | Explicitly not implemented technically | No corresponding building block | Future option, not a missing current building block. |

#### KKB-01 Draw offers appear in the context as an available interaction

**Conflict type:** K3 – Contradictory interface description  
**Severity:** 🟡 Warning  
**Sections involved:** S3, S5  
**Affected files:** [03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L13), [05-02-XBoard-Protocol.md](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md#L42)

**Description:** The general business interaction is not distinguished from DokChess's implemented scope. As a result, S3 may imply a commitment that S5 explicitly excludes. See S03-01.

**Suggested resolution:** Use the text from S03-01 in S3 and add the following in S5:
> The business context identifies possible interactions in a chess game. However, the current technical scope supports neither draw offers nor resignation by the opponent through the protocol.

#### KKB-02 No clear technical mediation path is assigned to the computer opponent

**Conflict type:** K1 – Context partner without a clear technical mapping  
**Severity:** 🟡 Warning  
**Sections involved:** S3, S5  
**Affected files:** [03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L15), [03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md#L9), [05-02-XBoard-Protocol.md](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md#L7)

**Description:** The computer opponent exists in the business context, but is not explicitly classified either as a direct protocol partner or as an engine mediated by a client. A dedicated implemented connection must not be assumed.

**Suggested resolution:** Add to S3.2 and S5.2:
> The technical communication partner is an XBoard-compatible client. Playing against another engine uses [confirm the mediating client and flow]. A separate direct engine-to-engine interface is not described here and is therefore not guaranteed.

### 5. View Consistency (S5 ↔ S6 ↔ S7)

| Building block | Static view | Runtime | Deployment | Outcome |
|---|---|---|---|---|
| XBoard protocol | Client communication | Receiving and outputting moves | JAR, JVM, and frontend process | Consistent. |
| Game rules | Legal moves and rule validation | Validation and candidate moves | Included in the JAR | Consistent. |
| Engine | Stateful move calculation | Accepting a move and candidate events | Included in the JAR | Consistent. |
| Opening | Optional subsystem | No book match in the example, followed by search | Example without an external book | Compatible operating variants. |
| Move search | Engine module | Described at engine level | Included in the JAR | No separate lifeline required. |
| Position evaluation | Engine module | Evaluation described at engine level | Included in the JAR | Difference in granularity, not a contradiction. |

**No KSV findings.** The views may use different levels of granularity. An optional opening book in S5, a book miss in S6, and a deployment variant without an external book in S7 are not contradictory. Ten files and ten related diagrams were reviewed for this dimension.

### 6. Concepts ↔ Decisions (S8 ↔ S9)

| Concept | Relation to S9 | Outcome |
|---|---|---|
| Dependencies and DI | No dedicated ADR for not using a framework | Documented clearly; discoverability could be improved. |
| Domain model and immutable position | Direct reference to ADR 9.2 | Consistent; no unintended redundancy. |
| User interface and XBoard | ADR 9.1 | Consistent with the primary protocol and later extensibility. |
| Validation, error handling, logging, and testability | No dedicated ADR needed | Appropriate cross-cutting concepts. |

#### KKE-01 Make the decision not to use a framework easier to find

**Conflict type:** K2 – Structural/mapping issue  
**Severity:** 🟢 Note  
**Sections involved:** S8, S9  
**Affected file:** [08-01-Dependencies.md](arc-doc/08-Cross-cutting-Concepts/08-01-Dependencies.md#L12)

**Description:** In addition to the DI pattern, S8 documents an explicit decision against a framework and annotation-driven configuration, including alternatives. This decision is already traceable; a separate ADR is not a mandatory arc42 requirement. Expanding S9 would make it easier to find there.

**Suggested resolution:** Add this as a short decision in S9 or as a linked decision note:
> **Decision:** The DokChess core project uses neither a DI framework nor annotation-driven configuration. Dependencies are declared through Java interfaces; wiring is done in glue code or tests. **Rationale:** The core remains independent of a DI implementation, and integrators can configure the POJOs themselves. **Consequence:** Composition is the responsibility of the integrating application. Section 8.1 describes the implementation.

### 7. Risks ↔ Quality (S11 ↔ S1/S10)

| Goal / Requirement | Risk and mitigation | Assessment |
|---|---|---|
| Accessible example | No direct risk driver demonstrated | Not every goal needs to be repeated as a separate risk. |
| Experimentation platform | No specific threat demonstrated | No blanket coverage finding. |
| Frontend integration, K01/P01 | Frontend risk and PoC | K01 broadly addressed; P01 test scope remains open. |
| Playing strength, F02–F04 | Playing-strength risk and tactical tests | General goal not yet objectively accepted. |
| Response time, E01/E02 | Long waits as a risk impact | No explicit mitigation mapping. |
| Complete FIDE rules, F01 | Effort reduction by omitting two rules | Explicit conflict with the commitment. |

#### KRQ-01 Reduced rule scope conflicts with the promised complete set of FIDE rules

**Conflict type:** K3 – Risk mitigation conflicts with a requirement  
**Severity:** 🔴 Critical  
**Sections involved:** S1, S10, S11  
**Affected files:** [01-01-Requirements-Overview.md](arc-doc/01-Introduction-and-Goals/01-01-Requirements-Overview.md#L14), [11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md#L23), [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L18)

**Description:** S1 requires “Full implementation of the FIDE chess rules.” S11 explicitly excludes the 50-move rule and threefold repetition and describes this as having no consequences for correctness. F01 checks only the selection of legal moves, not complete handling of draws and game endings. The critical issue is the incompatible commitment, not an intentionally reduced example implementation in itself. S5 confirms the limited rule scope.

**Suggested resolution, consistent with the documented current state:** Replace the feature in S1:
> DokChess implements the chess rules described for the architecture example, including move legality, check, checkmate, and stalemate. The 50-move rule and threefold repetition are not implemented; a complete implementation of all FIDE rules is not guaranteed for this version.

Correct S11 using S11-02 and add to F01:
> F01 checks the legality of output moves within the explicitly documented rule scope. It is not evidence of full FIDE compliance.

If complete FIDE rules are to remain binding, the omitted rules must instead be implemented, along with additional scenarios and tests. Documentation alone does not close this implementation gap.

#### KRQ-02 Response-time risk has no explicitly mapped mitigation

**Conflict type:** K2 – Quality risk only partially mitigated  
**Severity:** 🟡 Warning  
**Sections involved:** S10, S11  
**Affected files:** [11-03-Playing-Strength.md](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md#L9), [11-03-Playing-Strength.md](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md#L21), [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L22)

**Description:** The risk identifies long waits, but the mitigation focuses on playing-strength tests. Timing tests are specified elsewhere; their mapping to this particular risk remains open. This does not imply that such tests are missing or failing.

**Suggested resolution:** Add to S11.3:
> To mitigate the response-time risk, we also test E01 and E02 on the documented reference platform. The specified response and feedback limits are acceptance criteria. Test status and results are reported alongside the playing-strength tests.

#### KRQ-03 Tactical tests only partially cover the general playing-strength commitment

**Conflict type:** K2 – Mitigation only partially covers quality goal  
**Severity:** 🟡 Warning  
**Sections involved:** S1, S10, S11  
**Affected files:** [01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md#L12), [11-03-Playing-Strength.md](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md#L12), [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L19)

**Description:** S11 recognizes that minimum playing strength is unclear. F02–F04 specify tactics, but not success against weak opponents or an appropriate challenge for casual players. The mitigation addresses the risk only partially. See S10-01.

**Suggested resolution:**
> Before acceptance, define reference opponents, time control, test-series size, and an acceptable outcome for the playing-strength goal. F02–F04 additionally test tactical abilities. Until acceptance criteria are defined, passing tactical tests alone does not close the playing-strength risk.

#### KRQ-04 Clarify the frontend PoC test scope relative to P01

**Conflict type:** K2 – Quality scenario not demonstrably covered by mitigation scope  
**Severity:** 🟡 Warning  
**Sections involved:** S10, S11  
**Affected files:** [11-01-Frontend.md](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md#L19), [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L17), [10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L26)

**Description:** The PoC is a suitable mitigation against failed integration and aligns with K01. However, successfully integrating an existing protocol does not demonstrate P01: extending the system with a protocol not yet implemented without changing existing sources. A single PoC need not satisfy both goals; separate evidence must be visible.

**Suggested resolution:**
> The frontend PoC tests integration through an existing protocol as specified by K01. Test extensibility under P01 [specify an additional PoC or a separate integration test]. A successful K01 PoC is not considered evidence for P01.

## Conflict Map

Each detailed conflict finding is counted once for every explicitly involved section, including the structural note KKE-01. Conflict-free dimensions produce no entry; local section findings are not counted again here.

| Section | Involved in conflicts |
|---|---|
| S10 – Quality Requirements | 7 |
| S11 – Risks | 4 |
| S4 – Solution Strategy | 3 |
| S1 – Introduction and Goals | 3 |
| S3 – Context and Scope | 2 |
| S5 – Building Block View | 2 |
| S8 – Concepts | 1 |
| S9 – Architecture Decisions | 1 |

## Summary

| Kategorie | Anzahl |
|---|---|
| 🔴 Critical findings | 1 |
| 🟡 Warnings / recommendations | 42 |
| 🟢 Notes | 5 |
| **Total** | **48** |

The total comprises **38 section findings** (34 recommendations, 4 notes) and **10 conflict findings** (1 critical, 8 warnings, 1 note). A local finding and its cross-section impact may describe the same change need; therefore, the total is not the number of independent defects or required individual changes. Links between finding IDs make such overlaps visible. Each section's status reflects its highest finding severity; the overall status is determined similarly from all findings.

### Recommended Actions

1. **Decide on the rule scope and document it consistently (KRQ-01).** Either explicitly describe the educational example as having limited draw detection or commit to implementing the complete rule set. Align S1, S5, S10, and S11, and correct the claim that omissions have no consequences.
2. **Define the test configuration and acceptance criteria (S09-02, S10-01 through S10-03, KQS-01 through KQS-03).** Document the reference platform, search implementation, search depth, test positions, and measurement scope. Provide separate evidence for tactical tests, general playing strength, and response time.
3. **Clarify asynchrony and recovery after errors (S04-02, S06-01, S08-01).** Distinguish the algorithm from the search adapter, show actual input during a search, and do not make blanket assurances about state consistency after unexpected errors.
4. **Clearly delimit external capabilities (S03-01 through S03-04, KKB-01/KKB-02).** Explicitly identify draw offers as unsupported, endgame databases as a future option, and the technical path for playing against computer opponents.
5. **Make historical evidence and risk status visible (S09-01, S11-01/S11-03).** Distinguish the decision date from the date of the underlying survey, and add mitigation status and qualitative prioritization.
6. **Improve navigation and domain definitions (S02-03, S05-01, S07-02, S08-02, S12-01 through S12-05).** Small cross-references and precise definitions would be more useful here than additional diagrams or blanket new chapters.

### Consolidation Decisions

- The critical rule conflict is tracked as KRQ-01. Its local wording issues in S5 and S11 remain recommendations, so the same critical conflict is not counted multiple times.
- The playing-strength finding from the S10 review was downgraded from critical to recommendation: missing acceptance criteria do not demonstrate an unusable engine or an incorrect tactical move.
- A suspected target-audience contradiction was not retained: basic chess knowledge and lack of advanced chess knowledge are compatible.
- Direct inspection of the image disproved the suspected missing F04 mapping. The bracket for “Acceptable playing strength” includes F02, F03, and F04.
- The non-concurrent algorithm and parallel adapter were not treated as a demonstrated contradiction. The remaining finding concerns the missing mapping to a default configuration.
- No standalone finding calls for additional organizational strategy details, every Q42 category, or blanket additional risk perspectives without demonstrated relevance to this example.
- The decision not to use a DI framework is already justified. A separate ADR is an optional structural improvement; therefore, KKE-01 is only a note.
- The S5 context finding about draw offers was not counted as an additional local repeat; it is covered by S03-01 and KKB-01.

## Appendix: Section Mapping of Reviewed Files

| Section | Source files | Count |
|---|---|---|
| S1 | [Requirements overview](arc-doc/01-Introduction-and-Goals/01-01-Requirements-Overview.md), [Quality goals](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md), [Stakeholders](arc-doc/01-Introduction-and-Goals/01-03-Stakeholders.md) | 3 |
| S2 | [Technical](arc-doc/02-Constraints/02-01-Technical-Constraints.md), [Organizational](arc-doc/02-Constraints/02-02-Organizational-Constraints.md), [Conventions](arc-doc/02-Constraints/02-03-Conventions.md) | 3 |
| S3 | [Business context](arc-doc/03-Context-and-Scope/03-01-Business-Context.md), [Technical context](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md) | 2 |
| S4 | [Introduction](arc-doc/04-Solution-Strategy/04-01-Introduction.md), [Top-level decomposition](arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md), [Game strategy](arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md), [Integration](arc-doc/04-Solution-Strategy/04-04-Integration.md) | 4 |
| S5 | [Level 1](arc-doc/05-Building-Block-View/05-01-Level-1.md), [XBoard protocol](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md), [Game rules](arc-doc/05-Building-Block-View/05-03-Game-Rules.md), [Engine](arc-doc/05-Building-Block-View/05-04-Engine.md), [Opening](arc-doc/05-Building-Block-View/05-05-Opening.md), [Engine level 2](arc-doc/05-Building-Block-View/05-06-Level-2-Engine.md), [Move search](arc-doc/05-Building-Block-View/05-07-Move-Search.md), [Position evaluation](arc-doc/05-Building-Block-View/05-08-Position-Evaluation.md) | 8 |
| S6 | [Move calculation](arc-doc/06-Runtime-View/06-01-Move-Calculation.md) | 1 |
| S7 | [Windows infrastructure](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md) | 1 |
| S8 | [Dependencies](arc-doc/08-Cross-cutting-Concepts/08-01-Dependencies.md), [Domain model](arc-doc/08-Cross-cutting-Concepts/08-02-Domain-Model.md), [User interface](arc-doc/08-Cross-cutting-Concepts/08-03-User-Interface.md), [Validation](arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md), [Error handling](arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md), [Logging](arc-doc/08-Cross-cutting-Concepts/08-06-Logging.md), [Testability](arc-doc/08-Cross-cutting-Concepts/08-07-Testability.md) | 7 |
| S9 | [Integration](arc-doc/09-Architecture-Decisions/09-01-Integration.md), [Position objects](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md) | 2 |
| S10 | [Quality tree](arc-doc/10-Quality-Requirements/10-01-Quality-Tree.md), [Quality scenarios](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md) | 2 |
| S11 | [Frontend](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md), [Effort](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md), [Playing strength](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md) | 3 |
| S12 | [Introduction](arc-doc/12-Glossary/12-01-Introduction.md), [Terms](arc-doc/12-Glossary/12-02-Terms.md) | 2 |
| **Total S1–S12** | Fully reviewed in FILE MODE | **38** |