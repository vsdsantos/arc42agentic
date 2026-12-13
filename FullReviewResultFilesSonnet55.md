# arc42 Documentation Review

**Documentation:** `arc-doc/` (multi-folder structure, Sections 1–12 all present, plus `00-Overview`)
**Analysis mode:** FILE MODE (raw Markdown files, no knowledge graph)
**Review mode:** Full review (12 section reviews + 7 conflict dimensions)

## Overall Summary

| Section | Status | Findings |
|---------|--------|---------|
| 1. Introduction and Goals | 🟡 | End-user/demo roles missing from stakeholders; playing-strength claim overstated; scenario mapping only indirect |
| 2. Constraints | 🟡 | Binding force and consequences unclear; Java version, hardware/Windows, GPLv3 scope, and chess formats unspecified |
| 3. Context and Scope | 🟡 | Data flows are not directed; draw offers and endgame integration conflict with implementation status; computer-opponent channel and quality references missing |
| 4. Solution Strategy | 🟡 | Playing-strength goal differs from S1; organizational approach incomplete |
| 5. Building Block View | 🟡 | Rationale for decomposition missing; move-calculation abort/edge-case contract unclear |
| 6. Runtime View | 🟡 | Only one normal scenario; aborts, error paths, search without move candidates, and engine internals are missing |
| 7. Deployment View | 🟡 | Motivation, environment scope, and hardware/performance framework missing |
| 8. Cross-cutting Concepts | 🟡 | Asynchronous error handling, input validation, linking, and test rules are imprecise |
| 9. Architecture Decisions | 🟡 | Historical evaluation basis (2011) despite 2026 date; performance trade-off lacks measurement evidence |
| 10. Quality Requirements | 🔴 | Acceptable playing strength not sufficiently operationalized; several scenarios lack measurement conditions |
| 11. Risks and Technical Debt | 🔴 | Known error consequences from 8.4 missing; no prioritization; historical risks not contextualized |
| 12. Glossary | 🟡 | Several definitions imprecise or ambiguous; key terms missing |

## Section Reviews

### Section 1: Introduction and Goals

**Review mode:** Full review, FILE MODE, read-only.

All three subsections are present. The requirements overview concisely describes the functional scope and educational purpose. The five quality goals are architectural qualities, and their order indicates priority. The cross-reference to Section 10 works and leads to concrete, partly measurable scenarios. No critical deficiencies were identified.

#### [S01-01] End users and people responsible for demonstrations are missing

**Severity:** 🟡 Recommendation  
**File/location:** [arc-doc/01-Introduction-and-Goals/01-03-Stakeholders.md](arc-doc/01-Introduction-and-Goals/01-03-Stakeholders.md#L7), stakeholder table  
**Criterion:** 1.3 – Completeness of relevant stakeholder groups

**Finding:** Human chess players are explicitly named as users in the requirements, but are missing from the table. The setup and delivery of live demonstrations are also not explicitly assigned to any role. A separate production operation need not be assumed for this case study.

**Suggested change:**
> Add the following table rows:  
> | Chess players | Use DokChess through a graphical chess frontend; expect rule-compliant play, understandable error messages, and short response times. |  
> | Workshop and presentation facilitators | Set up the engine and frontend for demonstrations; need documented prerequisites, configuration steps, and troubleshooting guidance. |

#### [S01-02] Expectations and decision-making responsibility remain unclear

**Severity:** 🟡 Recommendation  
**File/location:** [arc-doc/01-Introduction-and-Goals/01-03-Stakeholders.md](arc-doc/01-Introduction-and-Goals/01-03-Stakeholders.md#L9), existing stakeholder rows  
**Criterion:** 1.3 – Expectations for architecture and documentation; role description

**Finding:** The table mainly describes interests and motivation. Concrete documentation expectations and responsibility for architecture decisions remain unclear, particularly for the development team, Stefan Zörner, and oose. Section 2 identifies Stefan Zörner as a key member of the development team without clearly assigning decision-making responsibility.

**Suggested change:**
> Add to “Developers”: “Need understandable module boundaries, interfaces, and extension points, as well as the rationale for key architecture decisions.”  
> Add to “Stefan Zörner”: “Author and member of the development team; needs a consistent, understandable architecture example for the book, workshops, and presentations.”  
> Add to “oose Innovative Informatik”: “Expects examples that are educationally suitable and reproducible in training.”  
> Add below the table: “Open: The person responsible for architecture decisions and approving documentation changes has yet to be determined.”

#### [S01-03] Playing-strength claim goes beyond the referenced scenarios

**Severity:** 🟡 Recommendation  
**File/location:** [arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md#L12), “Acceptable Playing Strength”  
**Criterion:** 1.2 – Concrete, measurable quality goals and corresponding scenarios

**Finding:** “Reliably defeating weak opponents” promises game wins against an undefined class of opponent. The referenced scenarios F02–F04 specify individual tactical abilities, not a win rate or playing-strength class. They therefore do not fully operationalize the claim.

**Suggested change:**
> Replace the explanation with: “DokChess exploits typical tactical opportunities: it captures undefended attacked pieces, uses knight forks to win material, and finds an available mate in two. Scenarios F02–F04 in Section 10.2 are authoritative; no guaranteed win rate against specific opponents is promised.”

#### [S01-04] Mapping of quality goals to scenarios is only indirectly visible

**Severity:** 🟢 Note  
**File/location:** [arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md#L15), reference to Section 10  
**Criterion:** 1.2 – Scenarios and verifiable specification of quality goals

**Finding:** Scenarios are not missing: they are present in Section 10, and the quality tree describes their mapping. However, the mapping remains nonspecific in Section 1; phrases such as “quickly” and “reasonable effort” become verifiable only when the reader consults Section 10.

**Suggested change:**
> Add: “The following scenarios provide concrete criteria: W01–W03 for analyzability, W04–W05 for modifiability, K01 for interoperability, F02–F04 for playing strength, and E01–E02 for response times. Example targets include 15 minutes to get started with the architecture, ten minutes to configure the frontend, and five seconds for a move response under E01.”

#### [S01-05] Requirements sources are not referenced

**Severity:** 🟢 Note  
**File/location:** [arc-doc/01-Introduction-and-Goals/01-01-Requirements-Overview.md](arc-doc/01-Introduction-and-Goals/01-01-Requirements-Overview.md#L14), “Key Features”  
**Criterion:** 1.1 – References to requirements documents and domain foundations

**Finding:** The concise feature overview contains no source references. In particular, the applicable rule version remains unspecified for the “complete implementation of the FIDE Laws of Chess.” No separate requirements document was found in the reviewed material; its existence is therefore not assumed.

**Suggested change:**
> Add: “The key functional requirements are summarized in this requirements overview. The domain foundation is the [FIDE Laws of Chess](https://handbook.fide.com/chapter/E012023); the applicable edition and its effective date for DokChess have yet to be determined. Verifiable quality requirements are described in [Section 10.2](../10-Quality-Requirements/10-02-Quality-Scenarios.md).”

**Finding count:** 🔴 Critical: **0** · 🟡 Recommendation: **3** · 🟢 Note: **2** · Total: **5**  
**Traffic-light status:** 🟡 **Yellow** – key content is present; further specification and additions are recommended.

### Section 2: Constraints

**Review mode:** Full review in FILE MODE. All three section files were read in full; the architecture overview was also considered. No files were modified.

**Formal result:** Section 2 is present. Technical and organizational constraints and conventions are clearly separated and presented in tables with explanations. The key topics are covered. The following findings concern clarification of the constraints and their consequences.

#### [S02-01] Consequences and degrees of freedom are not consistently explained

**Severity:** 🟡 Recommendation  
**File/location:** All three tables, especially [Technical](arc-doc/02-Constraints/02-01-Technical-Constraints.md#L5), [Organizational](arc-doc/02-Constraints/02-02-Organizational-Constraints.md#L5), and [Conventions](arc-doc/02-Constraints/02-03-Conventions.md#L5)  
**Criterion:** Explain consequences; make binding requirements and architectural degrees of freedom clear.

**Finding:** The tables mainly explain motivation and background. Architectural consequences can be inferred in some cases, but are not systematically stated. Binding constraints, preferences, and freely selectable solutions are not consistently distinguished.

**Suggested change:**
> Add below the tables: “The Java implementation, operation on Windows, IDE-independent Gradle build, and use of established chess formats are binding. Support for additional operating systems and free third-party software is desirable. The internal component decomposition and search and evaluation algorithms remain freely selectable, provided they meet the other requirements.”

#### [S02-02] Historical Java versions do not replace a valid compatibility requirement

**Severity:** 🟡 Recommendation  
**File/location:** [arc-doc/02-Constraints/02-01-Technical-Constraints.md](arc-doc/02-Constraints/02-01-Technical-Constraints.md#L9), “Implementation in Java” row  
**Criterion:** Document technical constraints and their scope unambiguously.

**Finding:** Java SE 6, 7, and 11 are listed as development history. The Java version required to build and run the documented state remains unspecified. “On newer Java versions” is also an unlimited compatibility intention without defined evidence.

**Suggested change:**
> “The Java SE 6, 7, and 11 references describe historical development states. The minimum runtime, build JDK, and tested Java versions for the state documented here still need to be specified. Compatibility with future Java versions is a goal, not an already demonstrated property.”

#### [S02-03] Hardware and Windows requirements remain unspecified

**Severity:** 🟡 Recommendation  
**File/location:** [arc-doc/02-Constraints/02-01-Technical-Constraints.md](arc-doc/02-Constraints/02-01-Technical-Constraints.md#L7), “Moderate Hardware” and “Operation on Windows desktop operating systems” rows  
**Criterion:** Describe platform and hardware constraints so their implications for the design are clear.

**Finding:** “A standard notebook commonly available on the market” is time-dependent; supported Windows versions and architectures are missing. In particular, the engine’s assumed resource limits cannot be determined unambiguously.

**Suggested change:**
> “Operation on a notebook is binding; a specific reference configuration still needs to be defined. It must state the CPU, memory, processor architecture, Windows version, and Java runtime. Until then, ‘standard notebook’ and ‘Windows desktop’ are target descriptions, not verifiable minimum requirements.”

#### [S02-04] Scope of the GPLv3 release remains open

**Severity:** 🟡 Recommendation  
**File/location:** [arc-doc/02-Constraints/02-02-Organizational-Constraints.md](arc-doc/02-Constraints/02-02-Organizational-Constraints.md#L13), “Open-source release” row  
**Criterion:** Capture organizational and legal requirements, including their consequences, unambiguously.

**Finding:** The license is specified, but the release scope is left open by the phrase “or at least parts.” It is unclear which project components are subject to the requirement and how separately obtained third-party software is distinguished.

**Suggested change:**
> “Publication of the project’s own source code under GPLv3 is planned. The binding scope remains open and must be specified in a list of the components to be published and any excluded parts. Separately obtained third-party software must be listed separately with its license and integration form.”

#### [S02-05] Required chess formats are not named or referenced

**Severity:** 🟡 Recommendation  
**File/location:** [arc-doc/02-Constraints/02-03-Conventions.md](arc-doc/02-Constraints/02-03-Conventions.md#L10), “Chess-specific data formats” row  
**Criterion:** Document relevant conventions concretely and unambiguously.

**Finding:** The prohibition on custom formats is clear. However, no specific standard or reference to its specification is provided for moves, positions, games, and openings. “Established standards” alone does not define the permitted formats.

**Suggested change:**
> “For each notation and exchange format used, document the selected standard, its specification reference, and the supported scope. The mapping to moves, positions, games, and opening data remains open. Custom replacement formats are excluded; open standards are preferred over proprietary ones.”

**Overall result:** 🔴 Critical: **0** · 🟡 Recommendation: **5** · 🟢 Note: **0**  
**Traffic-light status:** 🟡 **Yellow**. The section is structurally complete and understandable; several requirements need clarification so their binding force and architectural consequences are clear.

### Section 3: Context and Scope

**Review scope:** Full review in FILE MODE, including both context diagrams and a consistency check against Section 5. No files were modified.

The system boundary, business and technical context, and descriptions of communication partners are present. The implemented external interfaces generally align with the building-block view: standard input/output and the opening-book file. The following discrepancies remain:

#### [S03-01] Business data flows are missing from the context diagram

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/03-Context-and-Scope/03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L5), context diagram and partner descriptions  
**Criterion:** Specify business inputs/outputs for communication partners; show data flows rather than mere dependencies.

**Finding:** The diagram edges are undirected and unlabeled. The accompanying text gives examples of exchanges but does not systematically describe their direction and content. The information flow to the opening books also remains implicit.

**Suggested change:**
> Show the relationships in the diagram as directed, labeled information flows: opponent → DokChess: opponent moves; DokChess → opponent: DokChess moves. Opening knowledge → DokChess: book data for selecting known opening moves. For the planned endgame integration only: position as query; evaluation and, if applicable, next move as response. The latter flows indicate a future extension, not an existing interface.

#### [S03-02] Draw offers conflict with the implemented scope

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/03-Context-and-Scope/03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L13), “Human opponent”  
**Criterion:** Consistency of external interfaces with the building-block view.

**Finding:** Draw offers are mentioned as an example of the exchange without qualifying their status. The [XBoard black box](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md#L40) explicitly excludes draw offers and resignation by the other side. Business requirements and implemented functionality are not distinguished.

**Suggested change:**
> DokChess and its opponent primarily exchange moves. A chess game’s general business-level exchange also includes draw offers and resignation by an opponent; however, the current XBoard implementation does not support these two features (see Section 5.2).

#### [S03-03] Endgame integration is not identified as future scope

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/03-Context-and-Scope/03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L29), “Endgames” and context diagram  
**Criterion:** Clear system boundary; consistency across business context, technical context, and building-block view.

**Finding:** The business diagram presents endgames on the same level as existing partners. “Can (optionally) be connected” does not distinguish an existing option from a possible extension. The technical context explicitly states that integration has not been implemented; accordingly, it is absent from Section 5.

**Suggested change:**
> Endgame databases are a possible future extension. The current version of DokChess has no corresponding integration. Show this relationship in the business context diagram as dashed and label it “planned, not implemented.”

#### [S03-04] Mapping of opponents to the technical channel remains incomplete

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/03-Context-and-Scope/03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md#L9), “XBoard Client” and technical context diagram  
**Criterion:** Map business communication partners to technical channels; describe transmission media.

**Finding:** The text explains only the connection for human players. How communication with a computer opponent is technically mediated remains open. The diagram names XBoard but not the `stdin` and `stdout` channels documented in Section 5. By contrast, the opening-book format and read-only access are described.

**Suggested change:**
> The XBoard client is DokChess’s direct technical communication partner. Commands, including opponent moves, reach the engine through standard input (`stdin`); responses, including DokChess’s moves, are returned through standard output (`stdout`). Human players interact with the client. For engine-versus-engine games, mediation by a suitable client should be described; no direct engine-to-engine interface is documented here.

#### [S03-05] Compatibility claim is too broad; context risk is missing

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/03-Context-and-Scope/03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md#L11), “XBoard Client”  
**Criterion:** Delimit interface scope accurately and explicitly identify risks related to external dependencies.

**Finding:** “Any graphical frontend” that supports XBoard suggests unrestricted compatibility. Section 5 documents only a partial implementation, however. The explicitly documented [frontend integration risk](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md#L3) is not addressed in the context, and the listed frontends are not distinguished by whether compatibility has been verified.

**Suggested change:**
> XBoard/WinBoard, Arena, and Aquarium are potential frontends. Compatibility with the subset of XBoard implemented by DokChess is a prerequisite; protocol support alone is not proof of compatibility. Time controls, Permanent Brain, draw offers, resignation by the other side, and chess variants are not supported (Section 5.2). Risk: A client may require additional features. Integration should therefore be validated with a proof of concept (Section 11.1); tested frontends and versions should be listed separately.

#### [S03-06] Quality requirements are not mapped to external interfaces

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/03-Context-and-Scope/03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md#L9), technical interface descriptions  
**Criterion:** Account for quality requirements of external interfaces.

**Finding:** The existing quality scenarios are not mapped to the client interface. In particular, configurability, response times, feedback, and handling of invalid input are not referenced in the technical context, although they are specified in Section 10.

**Suggested change:**
> The quality scenarios in Section 10.2 apply to the XBoard client interface: K01 requires integration without programming within ten minutes; E01 requires a move response within five seconds. E02 requires a response within ten seconds for Black’s first move and a thinking notification within five seconds at the latest. Z01 requires rejection of invalid opponent moves while allowing the game to continue; Z02 requires detection of an invalid starting position followed by the end of the game.

**Findings by severity:** 🔴 Critical: **0** · 🟡 Recommendation: **6** · 🟢 Note: **0**  
**Traffic-light status:** 🟡 **Yellow**. The context boundary is present and generally consistent; data flows, functional scope, and technical interface conditions need clarification.

### Section 4: Solution Strategy

**Review mode:** Full review in FILE MODE. All four section files were read in full; Section 1.2, the technical and organizational constraints, and Concept 8.1 were also consulted.

The solution strategy is present and appropriately concise. It describes the fundamental technologies, top-level decomposition, and architectural approaches for all five quality goals. The rationale for replaceability, testability, and prioritizing understandability is provided. References to Sections 5 and 8 and other detailed sections are present. The following discrepancies and areas needing clarification remain:

#### [S04-01] Playing-strength goal differs from Section 1.2

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/04-Solution-Strategy/04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md#L12), table row on playing strength  
**Criterion:** Consistent mapping of solution approaches to the quality goals in Section 1.2

**Finding:** The table calls the goal “Attractive playing strength (attractiveness).” Section 1.2 instead defines “Acceptable playing strength (functional suitability).” Both the goal name and quality category therefore change. The mapped approaches are generally suitable for the original goal; retaining its wording would restore traceability.

**Suggested change:**
> Replace “Attractive playing strength (attractiveness)” in the first column with “Acceptable playing strength (functional suitability).”

#### [S04-02] Organizational solution approach remains incomplete

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/04-Solution-Strategy/04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md#L9), approaches to analyzability and modifiability  
**Criterion:** Relevant organizational decisions and their contribution to the quality goals

**Finding:** The strategy mentions arc42 documentation and tests but does not address the risk-driven, iterative, and incremental approach documented in Section 2.2. The open-source release as an organizational contribution to the experimentation platform is also omitted. A brief reference tied to the goal is sufficient; repeating all constraints is unnecessary.

**Suggested change:**
> Organizationally, DokChess is developed using a risk-driven, iterative, and incremental approach. The arc42 documentation is a key project deliverable and supports analyzability. Releasing the source code as open source under GPLv3 enables interested parties to conduct experiments and create extensions. The process model, test processes, and release are described in [Section 2.2](../02-Constraints/02-02-Organizational-Constraints.md).

#### [S04-03] Distinguish concurrent integration and parallel search more clearly

**Severity:** 🟢 Note  
**File:** [arc-doc/04-Solution-Strategy/04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md#L13), “Fast responses to moves” table row  
**Criterion:** Precise description and rationale for quality-goal approaches

**Finding:** “Reactive Extensions for concurrent calculation” does not clarify whether the search integration or the search algorithm itself is concurrent. Section 4.3 explicitly describes the basic implementation as non-concurrent; Section 4.4 justifies the reactive approach by maintaining responsiveness during move calculation. This is not a demonstrated contradiction, but the distinction should be made in the overview.

**Suggested change:**
> Replace the corresponding table item with: “Reactive integration of move calculation with Reactive Extensions: the engine remains responsive during the search; newly found better moves are provided as events → **(f)**. The basic Minimax search implementation itself is not concurrent (see Section 4.3).”

**Summary:** 🔴 Critical: **0** · 🟡 Recommendation: **2** · 🟢 Note: **1**  
**Traffic-light status:** 🟡 **Yellow**. The solution strategy meets the key requirements; the goal name and organizational aspects of the strategy should be clarified.

### Section 5: Building Block View

**Review mode:** Full review in FILE MODE, read-only.
**Review scope:** All eight files, including their diagrams. Context cross-check against Section 3; additionally, the overview, runtime scenario 6.1, and Concepts 8.4/8.5.

The required building-block view, including Level 1, is present. All four subsystems and both engine modules have responsibility and interface descriptions. The refinement is hierarchically consistent and limited to the engine. XBoard over standard input/output and the optional Polyglot file integration match the technical context. The unimplemented endgame-database integration is explicitly excluded there. Source-code mapping is provided through qualified class, interface, and package names.

#### [S05-01] Rationale for the decomposition is missing

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/05-Building-Block-View/05-01-Level-1.md](arc-doc/05-Building-Block-View/05-01-Level-1.md), Section “5.1 Level 1”; additionally [arc-doc/05-Building-Block-View/05-06-Level-2-Engine.md](arc-doc/05-Building-Block-View/05-06-Level-2-Engine.md), Section “5.6 Level 2: Engine”.  
**Criterion:** Whitebox descriptions explain the rationale for the chosen decomposition.

**Finding:** Both levels describe their building blocks and how they interact, but do not explicitly explain why these responsibility boundaries were chosen. In particular, the separation of move search and position evaluation is not justified as a design decision.

**Suggested change:** Add to Level 1:
> ### Rationale for the decomposition
> The decomposition separates client communication, chess rules, move calculation, and opening knowledge. This keeps changes to the XBoard protocol separate from move calculation. The game rules are shared by the protocol and engine. Opening books are connected optionally through a dedicated interface.

Add to Level 2:
> ### Rationale for the refinement
> The engine is refined because the search algorithm and evaluation function work together here. Separating them makes it possible to replace position evaluation independently of the search algorithm. Move search controls exploration; position evaluation supplies the comparison values.

#### [S05-02] Cancellation and edge-case contract for move calculation remains open

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/05-Building-Block-View/05-04-Engine.md](arc-doc/05-Building-Block-View/05-04-Engine.md), table “Engine interface methods”; [arc-doc/05-Building-Block-View/05-07-Move-Search.md](arc-doc/05-Building-Block-View/05-07-Move-Search.md), descriptions of `zugSuchen` and `sucheAbbrechen`.  
**Criterion:** Important internal interfaces are described minimally but sufficiently.

**Finding:** Candidate notifications, normal completion, and cancellation operations are documented. Section 6.1 explains selection of the last candidate; Concept 8.5 describes `onError`. However, it is not specified whether cancellation triggers a completion event or whether candidates can still arrive afterward. Event behavior for a position with no legal moves is also missing. As a result, the caller cannot tell when a candidate still belongs to the current engine state.

**Suggested change:** Add this as an explicitly open contract and finalize it after checking the implementation and/or tests:
> ### Move-calculation event contract
> Move candidates are reported asynchronously. On normal completion, the XBoard subsystem uses the last reported candidate as described in Section 6.1. Errors are signaled through `onError`, as described in Concept 8.5.
>
> Completion behavior on cancellation, handling of late candidates from a cancelled search, and the result of a search with no legal moves remain to be defined. These rules also apply to cancellations caused by `figurenAufbauen`, `ziehen`, and `schliessen` and must be coordinated between the engine and move search.

#### [S05-03] Black-box diagrams show protected implementation details

**Severity:** 🟢 Note  
**File:** [arc-doc/05-Building-Block-View/05-07-Move-Search.md](arc-doc/05-Building-Block-View/05-07-Move-Search.md), interface diagram; [arc-doc/05-Building-Block-View/05-08-Position-Evaluation.md](arc-doc/05-Building-Block-View/05-08-Position-Evaluation.md), interface diagram.  
**Criterion:** Black-box descriptions hide internal implementation details.

**Finding:** The diagrams include the protected methods `bewerteStellungRekursiv(Stellung, Farbe)` and `figurenWert(Figur)`. These are not part of the modules’ public usage contracts. It is not explained whether they are relevant as extension points.

**Suggested change:**
> The black-box diagrams show public interfaces, configuration methods, and implementation mappings. Remove the protected methods `bewerteStellungRekursiv` and `figurenWert` from them. If they are intended extension points, document them separately along with their extension contract.

**Summary:** 🔴 Critical: **0** · 🟡 Recommendation: **2** · 🟢 Note: **1** · Total: **3**  
**Traffic-light status:** 🟡 **Yellow**. The building-block view meets the basic requirements. The rationale for the decomposition and the asynchronous interface contract need further detail.

### Section 6: Runtime View

**Review scope:** Full review in FILE MODE, including the sequence diagram and consistency check against Section 5.

A clear, architecturally relevant scenario is present. The text and sequence diagram agree; all depicted subsystems are defined in Section 5. The number of scenarios is manageable. Additional detail is needed on concurrency, exception flows, and interactions within the engine.

#### [S06-01] Cancellation and state changes during move calculation are missing

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/06-Runtime-View/06-01-Move-Calculation.md](arc-doc/06-Runtime-View/06-01-Move-Calculation.md#L14), paragraph on the asynchronous call  
**Criterion:** Describe architecturally relevant interactions and notable runtime aspects.

**Finding:** Continued processing of input is cited as the reason for asynchronous execution, but is not shown. According to Section 5.4, `ziehen` and `figurenAufbauen` cancel an ongoing move calculation. It remains unclear how search cancellation, state changes, and any late-arriving notifications interact.

**Suggested change:**
> Add a “State change during search” scenario: While move calculation is in progress, the XBoard protocol subsystem requests a new position through `figurenAufbauen`. The engine cancels the existing move calculation and adopts the new position. Candidates from the cancelled search must not subsequently be executed or output as a response for the new position. The flow should identify the mechanism used to associate and suppress stale notifications.

#### [S06-02] Error paths at the protocol boundary are missing

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/06-Runtime-View/06-01-Move-Calculation.md](arc-doc/06-Runtime-View/06-01-Move-Calculation.md#L11), validation and subsequent move calculation  
**Criterion:** Describe error and exception scenarios as well as critical external interfaces.

**Finding:** Only a legal move followed by a successful search is shown. The error paths already described in Sections 8.4 and 8.5 are missing: `Illegal move` for illegal moves, and `onError` followed by output of `tellusererror` for asynchronous engine errors. In particular, the latter path is essential to the Observer-based interaction.

**Suggested change:**
> Error alternatives: If validation detects an illegal move, the XBoard protocol subsystem responds with `Illegal move`; the move is not executed. If asynchronous move calculation reports an error through `onError`, the XBoard protocol subsystem communicates it to the client using `tellusererror`. DokChess then processes further input; the user decides whether continuing is appropriate.

#### [S06-03] Search completion without move candidates is not described

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/06-Runtime-View/06-01-Move-Calculation.md](arc-doc/06-Runtime-View/06-01-Move-Calculation.md#L23), completion and execution of the last move  
**Criterion:** Present relevant exception and edge-case scenarios in an understandable way.

**Finding:** The completion description assumes that a move has previously been provided. Section 5.3, however, defines an empty set of legal moves for checkmate or stalemate. For this normal end state, it remains open how the search ends and how the XBoard protocol subsystem responds without a “last move.”

**Suggested change:**
> Add a “No legal moves” scenario: The game-rules component returns an empty move set for the current position. The terminal state is determined through `aufMattPruefen` or `aufPattPruefen`. Without move candidates, the XBoard protocol subsystem must not execute a last move or generate a `move` response. Add the actual engine completion signal and the specific protocol output for checkmate or stalemate.

#### [S06-04] Move search and position evaluation remain hidden

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/06-Runtime-View/06-01-Move-Calculation.md](arc-doc/06-Runtime-View/06-01-Move-Calculation.md#L19), candidate exploration and evaluation  
**Criterion:** Use building blocks at different levels of granularity and explain how they interact.

**Finding:** The scenario uses only the subsystem level. It does not name the move-search and position-evaluation modules defined in Sections 5.6–5.8. Consequently, parallel exploration of subtrees and the role of the evaluation function are hidden behind the general statement that the engine explores and evaluates candidates. This does not contradict the building-block view, but it is a significant explanatory gap.

**Suggested change:**
> If the opening-book query returns no result, the move-search module takes over within the engine. `MinimaxParalleleSuche` explores several subtrees in parallel. The Minimax algorithm uses the game rules to generate legal moves and position evaluation to evaluate positions at the specified search depth. Improved move candidates are signaled through `onNext`, search completion through `onComplete`, and both are passed by the engine to the XBoard protocol subsystem.

**Summary:** 🔴 Critical: **0** · 🟡 Recommendation: **4** · 🟢 Note: **0**  
**Traffic-light status:** 🟡 **Yellow**. The normal flow is understandable and consistent with the building blocks; significant concurrency and exception flows are missing.

### Section 7: Deployment View

**Review mode:** Full review, FILE MODE. Cross-check against Section 5; no files modified.

The deployment diagram shows a Windows PC, Arena, the Java runtime, a JAR, and a startup script, including communication through `stdin/stdout`. Installation steps and software prerequisites are described. The combined JAR is consistent with the building-block view; operation without an opening book matches its optional use. This local, single-PC system does not require additional locations or a second infrastructure level.

#### [S07-01] Rationale for the deployment structure is missing

**Severity:** 🟡 Recommendation  
**File/location:** [arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md#L5), introduction and deployment diagram  
**Criterion:** Explain the rationale for the deployment structure and infrastructure decisions.

**Finding:** The structure is shown, but the rationale for choosing it is not explained. The reference to Decision 9.1 concerns frontend integration; the reasons for using a shared computer and packaging the application as a fat JAR remain open.

**Suggested change:**
> DokChess and the frontend run on the same Windows PC. Communication through stdin/stdout therefore requires no network connection between these components. The fat JAR bundles the modules and their dependencies into one artifact; together with the startup script, this simplifies local installation. Arena is an example frontend, not part of DokChess.

#### [S07-02] Scope of the operating environment remains open

**Severity:** 🟡 Recommendation  
**File/location:** [arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md#L3), “7.1 Windows infrastructure”  
**Criterion:** Document the relevant environments, especially development, testing, and production use.

**Finding:** A Windows installation for use with Arena is described. It remains unclear whether this representation also applies to development and testing. Separate server environments are not necessary for the desktop engine, but the scope of the environment being described should be stated.

**Suggested change:**
> The following deployment view describes local use of DokChess with a Windows frontend. Development and test environments are not described here. Their operating systems, Java versions, and any different startup procedures remain to be documented; they are not assumed to match the environment shown.

#### [S07-03] Hardware and performance parameters are missing

**Severity:** 🟡 Recommendation  
**File/location:** [arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md#L10), “Software prerequisites on the PC”  
**Criterion:** Describe the infrastructure and its quality and performance characteristics.

**Finding:** The Java version and frontend are specified, but CPU, memory, and runtime configuration are missing. For a locally computing chess engine, this makes it harder to assess performance and reproduce measurements. A detailed network topology is not required.

**Suggested change:**
> Hardware and performance parameters: Minimum CPU and memory requirements and required JVM memory parameters have not yet been defined. Performance figures must therefore be documented together with the CPU model, available memory, Windows version, Java version, and JVM startup parameters. A measured reference configuration remains to be added.

#### [S07-04] Building-block mapping could be more explicit

**Severity:** 🟢 Note  
**File/location:** [arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md](arc-doc/07-Deployment-View/07-01-Windows-Infrastructure.md#L16), description of DokChess.jar  
**Criterion:** Provide an understandable mapping of the building blocks in Section 5 to infrastructure elements.

**Finding:** “All modules” in the combined JAR already provides a generally sufficient mapping. Explicitly naming the four subsystems would, however, better distinguish the included opening module from the external book file that is not used in this configuration. There is no contradiction with Section 5.

**Suggested change:**
> The XBoard protocol, game rules, engine, and opening subsystems from Section 5 are included in DokChess.jar and run within the Java runtime on the Windows PC. Arena runs as a separate frontend on the same computer. The depicted configuration does not include an external Polyglot book file; the engine runs without a configured opening book.

**Findings by severity:** 🔴 Critical: **0** · 🟡 Recommendation: **3** · 🟢 Note: **1**  
**Traffic-light status:** 🟡 **Yellow**. The local deployment structure is understandable; rationale, environment scope, and hardware/performance parameters should be added.

### Section 8: Cross-cutting Concepts

**Review mode:** Full review in FILE MODE. All seven concept files, including the domain-model diagrams, and the building-block view 5.1–5.8 were reviewed. No files were modified.

The concepts are appropriately structured as subsections 8.1–8.7 and limited to relevant topics. Both the domain and technical data models are present. Dependency injection and shared data types support conceptual integrity; the building-block view includes working cross-references to them. The following discrepancies remain:

#### [S08-01] Asynchronous error handling and continuation state are unspecified

**Severity:** 🟡 Recommendation  
**File/location:** [arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md](arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md#L7), paragraphs on `onError`, exception handling, and continuation  
**Criterion:** Concepts explain HOW and define cross-cutting rules.

**Finding:** The engine reports asynchronous errors through `onError`; at the same time, XBoard is supposed to catch “all exceptions.” The transition between these mechanisms remains open. Continuing “normally” also does not specify whether a failed search has ended or whether the engine state remains usable.

**Suggested change:**
> Synchronous runtime exceptions are handled at the XBoard processing boundary; asynchronous search errors are received by the `onError` handler and also output as `tellusererror`. After a search error, the affected search is considered terminated. A valid position must be available before another search begins. If loading an optional opening book fails, the engine can continue without that book. These continuation rules also apply to alternative implementations.

#### [S08-02] Handling of syntactically invalid input remains open

**Severity:** 🟡 Recommendation  
**File/location:** [arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md](arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md#L7), processing of XBoard commands  
**Criterion:** Validation describes validation boundaries, responsibilities, and error responses.

**Finding:** Unknown commands and illegal moves are described. However, no rule is provided for known commands with missing or invalid parameters. It is also unclear whether rejected input leaves the current game state unchanged. The explicitly documented absence of domain validation for positions and opening books is not an undocumented conceptual gap.

**Suggested change:**
> Before forwarding a command, the XBoard subsystem checks its syntax and required parameters. Syntactically invalid commands are rejected with a protocol-compliant `Error` response; illegal moves are rejected with `Illegal move`. Rejected input does not change the existing game state. Syntactically valid position descriptions continue to be accepted without a complete check of their chess legality.

#### [S08-03] Responsibilities for validation and error handling are not linked

**Severity:** 🟡 Recommendation  
**File/location:** [arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md](arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md#L5) and [arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md](arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md#L7), named subsystems  
**Criterion:** Link concepts to the affected building blocks in Section 5.

**Finding:** The subsystems are named but their interface descriptions are not linked. Unlike Concepts 8.1 and 8.2, these concepts therefore lack direct navigation to the responsible building blocks.

**Suggested change:**
> Add to 8.4: “Responsibilities are distributed across [XBoard Protocol](../05-Building-Block-View/05-02-XBoard-Protocol.md), [Game Rules](../05-Building-Block-View/05-03-Game-Rules.md), and [Opening](../05-Building-Block-View/05-05-Opening.md).”
> Add to 8.5: “Error handling connects the [Engine](../05-Building-Block-View/05-04-Engine.md), [Move Search](../05-Building-Block-View/05-07-Move-Search.md), and [XBoard Protocol](../05-Building-Block-View/05-02-XBoard-Protocol.md).”

#### [S08-04] Testing concept explains storage, but not targeted isolation and error checking

**Severity:** 🟡 Recommendation  
**File/location:** [arc-doc/08-Cross-cutting-Concepts/08-07-Testability.md](arc-doc/08-Cross-cutting-Concepts/08-07-Testability.md#L7), test organization and interaction tests  
**Criterion:** Testability explains concrete mechanisms and their cross-cutting application.

**Finding:** Directories, JUnit, FEN, and time limits are described clearly. It remains open how replaceable dependencies are used for isolation and how asynchronous errors and protocol responses should be tested. These interfaces in particular require more than a general statement that extensive testing is performed.

**Suggested change:**
> For isolated module tests, dependencies are replaced with controllable test implementations as described in [Concept 8.1](08-01-Dependencies.md). XBoard tests use injected input and output streams and check responses to unknown commands, invalid parameters, and illegal moves. Tests of asynchronous move calculation check move events, normal completion, error notifications, and cancellation. In particular, they verify that failed or cancelled searches do not emit further move events.

#### [S08-05] Logging concept conflates an operating rule with decision rationale

**Severity:** 🟢 Note  
**File/location:** [arc-doc/08-Cross-cutting-Concepts/08-06-Logging.md](arc-doc/08-Cross-cutting-Concepts/08-06-Logging.md#L10), omission of logging and internal tracing  
**Criterion:** Concepts describe HOW; decisions and their rationale remain distinguishable.

**Finding:** External protocol tracing is explained concretely. The statements about omitting logging libraries and internal tracing are primarily decision rationales. A clearly identifiable rule for extensions is missing, particularly with respect to standard output, which carries the protocol.

**Suggested change:**
> **Rule for implementations and extensions:** Standard output is reserved exclusively for XBoard protocol messages. Additional diagnostic output must not alter the protocol stream. Communication analysis uses the client’s protocol tracing.  
> **Decision rationale:** Internal communication tracing and a logging library are omitted to avoid additional dependencies and diagnostic code.

**Summary:** 🔴 Critical: **0** · 🟡 Recommendations: **4** · 🟢 Notes: **1**  
**Traffic-light status:** 🟡 **Yellow**. The essential concepts are present; error transitions, validation, and testing rules require clarification.

### Section 9: Architecture Decisions

**Review scope:** FILE MODE, full review of both decision documents. Section 4, the architecture overview, and the quality scenarios were also consulted. No files were modified.

Both ADRs have meaningful titles and contain **Status, Context, Decision, and Consequences**. The “Accepted” status is semantically valid; both decisions are dated. Architectural relevance, influencing factors, alternatives, selection rationale, and positive and negative consequences are documented. Neutral or follow-on consequences are also addressed. The decisions are consistent with Section 4. Its strategic summary with ADR references is not problematic duplication. No missing mandatory Nygard sections or critical deviations were found.

#### [S09-01] Historical evaluation basis with a current decision date

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/09-Architecture-Decisions/09-01-Integration.md](arc-doc/09-Architecture-Decisions/09-01-Integration.md#L35), “Frontends evaluated (as of 2011)”; Status and Decision  
**Criterion:** Currency and traceability of the decision basis.

**Finding:** The decision is dated 2026-03-10, but its frontend evaluation explicitly dates from 2011. It is unclear whether the date indicates a renewed technical confirmation or retrospective documentation of a historical decision. The rationale for cross-platform interoperability is traceable from the table of that time, but is not substantiated for the 2026 decision date. This does not demonstrate that the protocol choice is wrong, but it limits the evidential value of the rationale.

**Suggested change:**
> **Date of the evaluation basis:** The frontend selection and protocol comparison table document the state of investigation in 2011. No renewed review of current frontend versions and their protocol support as of the status date, 2026-03-10, is evidenced here. The claim about cross-platform interoperability therefore applies to the frontends evaluated at that time. Their operating-system and protocol support should be checked again before applying the decision to current deployment environments.

Additionally, explicitly state alongside the status whether the date indicates the original adoption, a renewed confirmation, or retrospective recording.

#### [S09-02] Performance trade-off without verifiable evidence of meeting the limits

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md#L52), “Decision,” rationale from the prototype comparison  
**Criterion:** Traceability of decision criteria and consequences.

**Finding:** The relative runtime penalty of about 30 percent is paired with the claim that the immutable variant “still remains within the required limits.” Absolute runtimes, hardware, JVM, specific test positions, and measurement evidence are missing. The relevant requirements are also not named: E01 requires a move response within five seconds; E02 defines additional limits for the first move and feedback. An isolated checkmate-search prototype does not automatically demonstrate compliance in the integrated system. Higher memory consumption is correctly identified as a disadvantage, but its magnitude is not assessed.

**Suggested change:**
> In a prototype comparison using Minimax and a mate-in-three task, the immutable variant required about 30 percent more runtime than the mutable variant. Absolute runtimes, test positions, hardware, JVM configuration, and memory consumption are not documented in this ADR. The result therefore describes a relative runtime penalty, but does not by itself demonstrate compliance with quality scenarios E01 and E02 in Section 10.2. Verifying the limits requires reproducible measurements of the integrated engine under the intended operating conditions.

Add or link to existing measurement evidence, if available, and substantiate the claim of meeting the limits with that evidence.

**Findings:** 🔴 Critical: **0** · 🟡 Recommendation: **2** · 🟢 Note: **0**  
**Traffic-light status:** 🟡 **Yellow**

### Section 10: Quality Requirements

**Review scope:** Full review in FILE MODE. Both section files, including the embedded quality tree, were reviewed; Section 1.2 and the architecture overview provided context. No files were modified.

The quality overview is present as a categorized tree and also includes requirements beyond the five central quality goals. Usage, modification, and failure scenarios are documented. All quality goals from Section 1.2 are referenced, but they are not consistently specified in sufficiently measurable terms.

The additional thresholds proposed below are suggestions for discussion, not requirements already evidenced in the documentation.

#### [S10-01] Acceptable playing strength is not sufficiently operationalized

**Severity:** 🔴 Critical  
**File:** [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md), F02–F04; related to [Section 1.2](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md), “Acceptable playing strength”  
**Criterion:** All central quality goals must be specified through robust acceptance scenarios.

**Finding:** Individual tactical capabilities do not demonstrate that DokChess reliably beats weak opponents and challenges casual players. A game scenario with defined opponent strength and a success threshold is missing. The tactical scenarios are also not unambiguously reproducible: for example, capturing an attacked piece or executing a knight fork may be wrong if it risks checkmate for oneself.

**Suggested change:**
> F02–F04 are tested against a versioned test corpus containing FEN positions, side to move, and permitted solutions. F02 contains only positions where winning material is tactically correct; F03 contains winning knight forks; F04 contains forced mates in two against every legal defense. All cases must pass under the conditions specified for E01.
>
> F05: DokChess plays against two versioned reference opponents whose classifications as weak and casual players are documented. With identical resources and time controls, 100 games are played against each opponent with balanced colors and specified openings. DokChess scores at least 80 percent of the available points against the weak opponent and at least 40 percent against the casual player; a draw counts as half a point.

#### [S10-02] Time limits lack unambiguous measurement conditions

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md), E01 and E02  
**Criterion:** Performance scenarios need a defined context, measurement boundaries, and verifiable acceptance criteria.

**Finding:** The time limits are specified numerically, but the reference environment, load conditions, and measurement start and end points are missing. E02 allows ten seconds for the first move, whereas E01 generally requires five seconds. It remains open whether this is an intentional exception. It is also unspecified whether the feedback must come from the engine or the frontend.

**Suggested change:**
> For E01 and E02, record the hardware, operating system, JVM version, engine configuration, frontend version, and concurrent load in a versioned measurement profile. Document test cases reproducibly, including the engine’s initial state.
>
> E01: From the second engine move onward, no more than five seconds may elapse between complete receipt of a legal opponent move and complete output of the response move.
>
> E02: For the first engine move, a ten-second limit applies instead, starting from complete receipt of the opening opponent move. The frontend displays a visible calculation status within five seconds. Both time limits must be met in every specified test case.

#### [S10-03] Findability in W02 and W03 is not measurable

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md), W02 and W03  
**Criterion:** Scenarios must include specific, verifiable metrics.

**Finding:** “Immediately” and “without detours” do not allow an unambiguous assessment. W01 already has a time limit, but W02 and W03 lack comparable criteria and a sufficiently defined starting point.

**Suggested change:**
> W02: Starting from the architecture overview, an architect familiar with arc42 but not previously familiar with the DokChess documentation finds a concrete example for every main arc42 section within two minutes, without assistance.
>
> W03: Starting from the description of an implemented module, an experienced Java developer with no prior knowledge of the DokChess source finds its implementing classes within five minutes. Documentation and IDE search are permitted, but no outside assistance. The test uses a module selection defined in advance.

#### [S10-04] Change effort for key extensions remains open

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md), W04, W05, and P01  
**Criterion:** Change scenarios should describe effort or duration and the intended change outcome measurably.

**Finding:** W04 and P01 limit changes to existing code, but not the effort involved. This only partially specifies the ease of extension required in Section 1.2. W05 specifies one week but does not distinguish work effort from calendar duration; the required regression testing is also undefined.

**Suggested change:**
> W04: An experienced Java developer integrates a new, previously specified position evaluation, including automated tests, within no more than two person-days. Existing code is neither changed nor recompiled; all existing regression tests pass.
>
> W05: Implementation, replacement of the representation, and regression tests require no more than five person-days from an experienced Java developer. All existing rule-compliance tests pass afterward.
>
> P01: An experienced Java developer implements and integrates an additional, previously specified frontend protocol, including integration tests, within no more than five person-days. Existing code remains unchanged; all existing protocol tests continue to pass. One person-day equals eight working hours.

#### [S10-05] Failure scenarios leave state and response unspecified

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md), Z01 and Z02  
**Criterion:** Failure scenarios must define observable responses and verifiable acceptance criteria.

**Finding:** Z01 defines neither the rejection response nor preservation of the game state. “Continue without errors” is not a concrete test criterion. Z02 leaves open which invalid positions must be detected and whether “ends the game” also terminates the engine process. Neither scenario specifies a response deadline.

**Suggested change:**
> Z01: For an illegal opponent move, the engine reports rejection according to the protocol in use within one second. The board position, side to move, and game history remain unchanged. A subsequently submitted legal move is accepted; the response meets F01 and E01.
>
> Z02: A versioned test corpus defines invalid starting positions and the expected error response for each. The engine detects each case within one second, reports the error according to the protocol in use, and ends the affected game without outputting a move. The engine process remains available and can then start a new game with a valid position.

#### [S10-06] Frontend compatibility lacks a defined acceptance configuration

**Severity:** 🟡 Recommendation  
**File:** [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md), K01  
**Criterion:** Interoperability scenarios need a defined application context and unambiguous success criteria.

**Finding:** K01 provides useful limits of ten minutes and no programming effort. However, “implemented and tested” does not define the scope of testing. Protocol support alone also does not guarantee compatibility with arbitrary frontend versions and configurations.

**Suggested change:**
> K01: For every frontend listed as supported, document the version, operating system, and protocol in a compatibility matrix. A user with basic knowledge of the frontend integrates the provided engine using the installation instructions, without programming, within ten minutes. Within that time, the user starts a game, submits a legal move, and receives a legal response move correctly displayed in the frontend.

**Findings:** 🔴 Critical: **1** · 🟡 Recommendation: **5** · 🟢 Note: **0**  
**Traffic-light status:** 🔴 **Red**. The basic structure and scenario coverage are present. The lack of robust acceptance criteria for the central quality goal “Acceptable playing strength” remains critical; other scenarios need more precise measurement and test conditions.

### Section 11: Risks and Technical Debt

Full review in FILE MODE. All three risk files were reviewed in full; the architecture overview, quality scenarios, validation, and XBoard building-block description were also consulted. No files were modified.

#### [S11-01] Known failure consequences are missing from the risk register

**Severity:** 🔴 Critical  
**File/location:** Section 11 overall; counterevidence: [08-04-Validation.md](arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md#L12)  
**Criterion:** Known issues and risks from other sections are addressed.

**Finding:** Section 8.4 documents possible engine errors caused by invalid starting positions, as well as illegal engine moves caused by faulty opening books. Both risks are missing from Section 11. They directly affect functionality and rule-compliant play, not merely playing strength.

**Suggested change:**
> **Risk: Insufficiently validated input data.** Invalid starting positions can trigger engine errors; faulty opening books can lead to illegal engine moves (see Section 8.4). Mitigations: Validate starting positions at the domain level before processing, and check book moves for rule compliance before using them. Negative tests must cover both failure classes. Until then, use only validated positions and opening books for demonstrations.

#### [S11-02] Prioritization and management overview are missing

**Severity:** 🟡 Recommendation  
**File/location:** Risk headings in [11-01-Frontend.md](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md#L3), [11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md#L3), and [11-03-Playing-Strength.md](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md#L3)  
**Criterion:** Risks are prioritized and useful for overall risk analysis.

**Finding:** The three individual descriptions form a recognizable risk list. Their numbering, however, does not demonstrate prioritization. Likelihood, impact assessment, and ownership are missing; management stakeholders therefore cannot weigh mitigations and resources transparently.

**Suggested change:**
> **Prioritized risk overview:** Preliminary order for discussion: 1. insufficient input validation, 2. failed frontend integration, 3. implementation effort, 4. insufficient playing strength. For each item, rate likelihood and impact as low/medium/high and name an owner and the next review date. Confirm or adjust the order based on this assessment.

#### [S11-03] Historical risks are not distinguished from the current state

**Severity:** 🟡 Recommendation  
**File/location:** [11-01-Frontend.md](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md#L5) and [11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md#L18)  
**Criterion:** The risk list reflects a traceable state of remediation.

**Finding:** Lack of protocol knowledge and upcoming presentations in March/May 2011 are described without temporal context. In contrast, the overview calls DokChess fully functional, and Section 5.2 describes an implemented XBoard integration. It is unclear whether these risks are historical, realized, reduced, or still open.

**Suggested change:**
> **Temporal context:** Risks 11.1 through 11.3 describe the original planning situation before the presentations in March and May 2011. Their current status is not established here. Add the date of the latest assessment, mitigation outcome, and remaining residual risk for each. Account for the implemented XBoard integration when reassessing Risk 11.1.

#### [S11-04] Deliberate rules gaps are not assessed as technical debt

**Severity:** 🟡 Recommendation  
**File/location:** [11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md#L23)  
**Criterion:** Technical debt and its consequences are identified.

**Finding:** Omitting the 50-move rule and position repetition is a deliberate limitation, but is documented neither as technical debt nor with a criterion for resolving it. “No [consequences] for correctness” is too broad: the legality of individual moves must be distinguished from the correct handling of draws and game termination.

**Suggested change:**
> **Technical debt: Incomplete draw handling.** The 50-move rule and position repetition are initially not implemented. This affects draw detection and handling, even if individual engine moves remain legal. Before claiming full rules support, clarify the responsibilities of the frontend and engine, implement the missing rules, and verify them with tests.

#### [S11-05] Risk mitigation lacks verifiable completion criteria

**Severity:** 🟡 Recommendation  
**File/location:** “Risk mitigation” in [11-01-Frontend.md](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md#L18) and [11-03-Playing-Strength.md](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md#L20)  
**Criterion:** Mitigations are concrete, actionable, and verifiable.

**Finding:** A proof of concept and chess problems are suitable approaches. However, concrete success criteria and results are missing. Existing scenarios K01, F02–F04, and E01–E02 are not explicitly mapped to them. Avoiding live demonstrations reduces presentation consequences, not the technical residual risk.

**Suggested change:**
> **Mitigation verification:** The frontend proof of concept is successful if a named reference frontend can be integrated and tested within ten minutes according to K01. Reproducible test positions are defined for F02–F04 to assess playing strength; response times are checked according to E01–E02 on documented reference hardware. Record test scope, results, and remaining deviations against the relevant risk.

#### [S11-06] Perspectives and coverage of risk identification are not traceable

**Severity:** 🟡 Recommendation  
**File/location:** Section 11 overall, especially [11-02-Effort.md](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md#L5)  
**Criterion:** Stakeholders, external interfaces, processes, data structures, and, where applicable, source code are considered as risk sources.

**Finding:** Experience gaps, frontend integration, and hobbyist development are considered. A systematic risk assessment involving different stakeholders and an examination of data structures and source code are not documented. The protocol limitations listed in Section 5.2 are also not assessed for remaining integration risks. This does not prove that the assessment was not performed, but its traceability is lacking.

**Suggested change:**
> **Risk-assessment coverage:** Review the risk list with developers, frontend users, and presentation owners. Areas to assess include XBoard, including unsupported features; schedule and release planning; position data and opening books; and risk-relevant implementation areas. Document the date, participants, results, and any areas intentionally excluded from the assessment.

**Finding count:** 🔴 Critical: **1** · 🟡 Recommendation: **5** · 🟢 Note: **0** · Total: **6**  
**Traffic-light status:** 🔴 **Red**. The section is present and includes useful mitigations; however, known failure consequences that directly affect functionality are missing.

### Section 12: Glossary

**Review scope:** Full review in FILE MODE, including terminology consistency across Sections 1–11 and a cross-check against the domain model. No files were modified; no knowledge graph was used.

The glossary is present, concise, and largely alphabetized. The following discrepancies mainly concern definition precision, completeness of terminology, and ambiguity.

#### [S12-01] Move and half-move are not clearly distinguished

**Severity:** 🟡 Recommendation  
**File/location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L15), “Half-move”  
**Criterion:** Consistency with the domain model.

**Finding:** The glossary distinguishes a half-move from a “move” as a pair of moves. The `Zug` class in [08-02-Domain-Model.md](arc-doc/08-Cross-cutting-Concepts/08-02-Domain-Model.md#L23), however, denotes a single player action. Without an explicit distinction, interfaces and search depths remain ambiguous.

**Suggested change:**
> **Half-move:** A single legal action by one player. DokChess expresses search depth in half-moves. **Move:** In the domain model and interfaces, a single player action, i.e. a half-move. In game move numbering, however, a move number denotes a pair consisting of White’s move and Black’s move.

#### [S12-02] “Engine” refers to both the overall system and a subsystem

**Severity:** 🟡 Recommendation  
**File/location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L9), “Engine”  
**Criterion:** Disambiguation of homonyms.

**Finding:** The definition describes only the program component that calculates moves. The [architecture overview](arc-doc/00-Overview/00-00-Overview.md#L9), however, also calls the entire DokChess system a “chess engine,” while the building-block view identifies a separate Engine subsystem.

**Suggested change:**
> **Engine / chess engine:** Chess software that calculates its own moves and is typically operated through an external frontend. DokChess as a whole is a chess engine. The subsystem called “Engine” within DokChess manages the current position and coordinates move calculation; protocol integration, game rules, and the opening book are separate subsystems.

#### [S12-03] XBoard and WinBoard are conflated as programs and protocol

**Severity:** 🟡 Recommendation  
**File/location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L27), “WinBoard protocol” and “XBoard protocol”  
**Criterion:** Unambiguous technical terms and synonyms.

**Finding:** The definition names “Winboard” as a protocol synonym without distinguishing the frontends with the same names. In [03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md#L11), XBoard and WinBoard refer to programs.

**Suggested change:**
> **XBoard protocol:** Text-based communication protocol between a chess frontend and an engine, also called the WinBoard protocol or Chess Engine Communication Protocol (CECP). Distinguish it from the graphical frontends XBoard and WinBoard. DokChess’s “XBoard Protocol” subsystem implements the protocol integration.

#### [S12-04] Key conditions for special rules are missing

**Severity:** 🟡 Recommendation  
**File/location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L5), “50-move rule,” [“en passant”](arc-doc/12-Glossary/12-02-Terms.md#L10), and [“position repetition”](arc-doc/12-Glossary/12-02-Terms.md#L25)  
**Criterion:** Clear, technically precise definitions.

**Finding:** The en passant definition omits the restriction to the immediately following move. The definition of position repetition does not account for the side to move and available moves; the 50-move rule does not explicitly state that the count applies to each player. This can lead to incorrect interpretations of the rules. Section 5.3 also identifies both draw rules as unimplemented.

**Suggested change:**
> **En passant:** A pawn may capture an opponent’s pawn that has just advanced two squares from its starting position as though it had advanced only one square. The capture is permitted only on the immediately following move. **50-move rule:** The player to move may claim a draw if each player has made 50 consecutive moves without a pawn move or capture, or if the player’s announced move will complete that condition. **Position repetition:** The player to move may claim a draw if the same position has occurred for the third time or will occur after the announced move. Positions are identical only if the same pieces occupy the same squares, the same player is to move, and the same moves are available, including castling and en passant rights. Neither draw rule is implemented in DokChess, as noted in Section 5.3.

#### [S12-05] Endgame is defined by piece types rather than material remaining

**Severity:** 🟡 Recommendation  
**File/location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L8), “Endgame”  
**Criterion:** Quality of domain definitions.

**Finding:** “Only a few piece types remain” is not a suitable defining characteristic: a position can contain only a few piece types but many pieces. The domain context instead describes endgames as having few pieces remaining.

**Suggested change:**
> **Endgame:** The late phase of a chess game, usually with substantially reduced material. The king typically plays an active role and pawn promotion becomes important; there is no fixed boundary between this and the preceding phase of the game.

#### [S12-06] Minimax suggests unrestricted optimality

**Severity:** 🟡 Recommendation  
**File/location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L17), “Minimax algorithm”  
**Criterion:** Consistency with the solution strategy and move search.

**Finding:** “Considering all options” obscures the limited search depth and evaluation function. [05-07-Move-Search.md](arc-doc/05-Building-Block-View/05-07-Move-Search.md#L9) explicitly states that only a limited game tree is explored; the selected move is not necessarily objectively optimal.

**Suggested change:**
> **Minimax algorithm:** A search algorithm for games with opposing player interests. It selects the move with the best evaluation under the assumption of optimal responses by the opponent. DokChess explores the game tree to a fixed search depth and evaluates the resulting positions; “best move” is therefore relative to the search depth and evaluation function.

#### [S12-07] Key domain and computer-chess terms are missing

**Severity:** 🟡 Recommendation  
**File/location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md)  
**Criterion:** Coverage of important terms and consistency with Section 8.

**Finding:** In particular, the glossary does not define “position” from the domain model, “material” from position evaluation, “bitboard” from quality scenario W05, or opening book, endgame database, and UCI from the context and architecture decisions. The existing domain model already usefully supplements the glossary, but is not linked from it.

**Suggested change:**
> Add alphabetically: **Bitboard:** Representation of a set of chessboard squares using 64 bits, one per square; piece-centric representations use such bit sets for piece types and colors. **Endgame database / tablebase:** Precomputed results for positions with a limited number of pieces; not integrated in DokChess. **Opening book:** Collection of known opening positions and corresponding moves, from which DokChess can optionally select a move instead of performing its own search. **Material:** The pieces present and their relative value; the basis of material-only evaluation. **Position:** The arrangement of pieces on the board, including the side to move, castling rights, and en passant availability; see the domain model in Section 8.2. **UCI:** Universal Chess Interface, an alternative text-based frontend-engine protocol; not currently implemented natively by DokChess.

#### [S12-08] English figure labels lack German equivalents

**Severity:** 🟡 Recommendation  
**File/location:** [12-01-Introduction.md](arc-doc/12-Glossary/12-01-Introduction.md#L11), piece and geometry illustrations  
**Criterion:** Translations and shared understanding of terms.

**Finding:** The illustrations use only English names. This conflicts with the goal in Section 2.3 of not making English chess terms an additional barrier for readers without chess experience; at the same time, Section 8.7 needs these names for FEN.

**Suggested change:**
> Add below the illustrations: “Piece names in German/English (FEN symbols): Bauer/Pawn (P), Läufer/Bishop (B), Springer/Knight (N), Turm/Rook (R), Dame/Queen (Q), König/King (K). In FEN, uppercase letters denote White’s pieces and lowercase letters denote Black’s. Board terms: Feld/Square, Reihe/Rank (1–8), Linie/File (a–h).”

#### [S12-09] Definition column has a different heading

**Severity:** 🟢 Note  
**File/location:** [12-02-Terms.md](arc-doc/12-Glossary/12-02-Terms.md#L3), table header  
**Criterion:** Table has the columns “Term” and “Definition.”

**Finding:** The second column is titled “Explanation.” Its content serves as definitions, but formally its heading differs from the stated review criterion.

**Suggested change:**
> Replace the table header with: `| Term | Definition |`

**Summary:** 🔴 Critical: **0** · 🟡 Recommendation: **8** · 🟢 Note: **1**  
**Traffic-light status:** 🟡 **Yellow**. The glossary is usable, but needs more precise definitions and targeted additions of key terms.

## Cross-section Conflicts

| Conflict dimension | Status | Findings |
|---|---|---|
| Quality thread (S1 ↔ S4 ↔ S10) | 🟡 | Ambiguous response-time limits E01/E02, non-objectively assessable analyzability (W02/W03), fault tolerance without a strategy, playing-strength scenarios without game-level evaluation |
| Strategy ↔ Decisions (S4 ↔ S9) | 🟡 | No ADRs for DI/reactive integration or for search algorithms/opening format; immutability in S4 is broader than ADR 9.2 |
| Constraint compliance (S2 ↔ S4/S8/S9) | 🟡 | English ADR section terms; missing evidence for Gradle/CheckStyle and licensing |
| Context ↔ Building blocks (S3 ↔ S5) | 🟡 | Draw offers in context vs. excluded in 5.2; computer opponent lacks a documented interface mapping |
| View consistency (S5 ↔ S6 ↔ S7) | 🟢 | No conflicts |
| Concepts ↔ Decisions (S8 ↔ S9) | 🟡 | Avoidance of a DI framework and logging are presented as decisions in the concepts; error contract lacks an ADR |
| Risks ↔ Quality (S11 ↔ S1/S10) | 🟡 | Effort reduction limits the rules scope; risks to experimentability, response time, input validation, and comprehensibility are missing |

### 1. Quality Thread (S1 ↔ S4 ↔ S10)

**Review scope:** FILE MODE, full review of the nine specified files, including the embedded quality tree.

#### Traceability Matrix

| Quality goal (S1.2, rough priority) | Strategy (S4) | Scenarios (S10) | Status |
|---|---|---|---|
| 1. Accessible example | arc42 documentation, domain model, German identifiers, Javadoc | W01–W03; W05 is also in the quality tree | ⚠️ Acceptance criteria partly unspecified |
| 2. Inviting experimentation platform | Interfaces, dependency injection, immutable objects, test coverage | W04, W05, P01 | ✅ Addressed and specified strategically |
| 3. Use existing frontends | XBoard, Java, integration through startup script | K01 | ✅ Addressed and specified strategically |
| 4. Acceptable playing strength | Opening book, Minimax, position evaluation, tactical integration tests | F02–F04 | ⚠️ Tactical capabilities are testable; success against opponents is not operationalized |
| 5. Fast responses to moves | Reactive integration, alpha-beta search, timed tests | E01, E02 | ⚠️ Overlapping time limits are not distinguished |
| Additional requirements: rule correctness and fault tolerance | Chess rules component; no explicit strategy for invalid input | F01, Z01, Z02 | ⚠️ F01 is covered at the domain level; strategic basis for Z01/Z02 is missing |

#### [KQS-01] Response time for the first engine move is ambiguous

**Conflict type:** K5  
**Severity:** 🟡 Warning  
**Affected files:**
- S1.2: [arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md), goal “Fast responses to moves.”
- S4.1: [arc-doc/04-Solution-Strategy/04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md), efficiency approaches and integration tests with time limits.
- S10.2: [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md), E01 and E02.

**Description:** E01 requires a move response within five seconds during a game. E02 allows the black engine ten seconds for its first response. Without an explicit exception, this case is also covered by E01. A response after eight seconds therefore passes E02 but violates E01. The requirements can be met simultaneously, but provide different acceptance limits.

**Proposed resolution:** Extend E01: “From the engine’s second move response onward, each response is provided within five seconds after receiving the opponent’s move. E02 applies to the first move response.” Extend E02: “The time limits start when the running engine receives the first opponent move.”

#### [KQS-02] Analyzability is not objectively assessable in part

**Conflict type:** K5  
**Severity:** 🟡 Warning  
**Affected files:**
- S1.2: [arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md), highest-priority goal “Accessible example.”
- S4.1: [arc-doc/04-Solution-Strategy/04-01-Introduction.md](arc-doc/04-Solution-Strategy/04-01-Introduction.md), documentation and naming approaches.
- S10.2: [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md), W01–W03.

**Description:** W01 sets a 15-minute limit. The additional scenarios W02 and W03 instead use “immediately” and “without detours,” without an objective limit. As a result, findability of documentation and implementations cannot be assessed reproducibly; W01 does not replace these specific tests.

**Proposed resolution:** Specify W02: “For each of three chapters selected in advance, a person familiar with arc42 finds the corresponding example content within two minutes.” Specify W03: “For each of three modules selected in advance, an experienced Java developer finds the corresponding implementation within five minutes and without outside assistance.”

#### [KQS-03] Fault-tolerance scenarios have no explicit strategic response

**Conflict type:** K4  
**Severity:** 🟡 Warning  
**Affected files:**
- S1.1: [arc-doc/01-Introduction-and-Goals/01-01-Requirements-Overview.md](arc-doc/01-Introduction-and-Goals/01-01-Requirements-Overview.md), complete implementation of the chess rules.
- S4.2/S4.4: [arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md](arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md) and [arc-doc/04-Solution-Strategy/04-04-Integration.md](arc-doc/04-Solution-Strategy/04-04-Integration.md), rules component and protocol integration.
- S10.1/S10.2: [arc-doc/10-Quality-Requirements/10-01-Quality-Tree.md](arc-doc/10-Quality-Requirements/10-01-Quality-Tree.md) and [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md), fault tolerance and Z01/Z02.

**Description:** Z01/Z02 require rejection of illegal moves without changing state, and ending the game for an invalid starting position. The quality tree assigns them to additional quality attributes, not one of the five main goals. Additional requirements are valid, but the mere existence of a rules component does not explain when validation occurs or how state and errors are handled.

**Proposed resolution:** Extend S4.4: “Fault tolerance is addressed as an additional quality requirement: the chess rules component validates input before it is applied to the game state. Illegal opponent moves are rejected without changing state, and the engine remains ready for input (Z01). An invalid starting position leads to a controlled end of the game (Z02).”

#### [KQS-04] Tactical scenarios do not substantiate the promised playing strength against opponents

**Conflict type:** K5  
**Severity:** 🟡 Warning  
**Affected files:**
- S1.2: [arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md), “reliably beating weak opponents” and challenging casual players.
- S4.2/S4.3: [arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md](arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md) and [arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md](arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md), claims of fulfillment referring to the quality scenarios.
- S10.2: [arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md), F02–F04.

**Description:** Winning material, executing a knight fork, and delivering mate in two are individually testable abilities. However, they operationalize neither “weak opponents” nor success over complete games. The claimed acceptable playing strength is therefore only partially substantiated by these scenarios.

**Proposed resolution:** If the reviewed content of S1.2 remains unchanged, clarify: “Acceptable playing strength here means reliably solving the tactical situations F02–F04; no specific win rate against human opponents is promised.” Adjust S4.2 accordingly: “Scenarios F02–F04 test selected tactical abilities, not general playing strength over complete games.”

**Count:** 🔴 Critical: **0** · 🟡 Warning: **4** · 🟢 Note: **0**  
**Traffic-light status:** 🟡 **Yellow**. All five main goals are addressed strategically. Significant gaps remain in acceptance limits and the strategic positioning of additional requirements. No additional K1, K2, or K3 finding: prioritizing comprehensibility over efficiency is explicitly documented as a trade-off.

### 2. Strategy ↔ Decisions (S4 ↔ S9)

**Review scope:** Full review of K1–K5 based on the six specified files. Both ADRs have the status “Accepted (2026-03-10).” Both ADRs align with S4 in their main points; no direct contradictions or unintended duplication were identified.

#### Traceability Matrix

| Strategic commitment (S4) | Related decision(s) (S9) | Status |
|---|---|---|
| XBoard over standard input/output; use of existing frontends | 09-01, Accepted | ✅ Aligned |
| Replaceable protocol integration without changing the engine | 09-01, Accepted | ✅ Aligned |
| Immutable position objects; comprehensibility over maximum efficiency | 09-02, Accepted | ✅ Aligned |
| Immutability of all domain classes | 09-02 explicitly justifies only `Stellung` | 🔲 Rationale gap, KSE-03 |
| General interface abstraction and dependency injection | No corresponding decision; 09-01 addresses only protocol extensibility | 🔲 Gap, KSE-01 |
| Reactive engine integration to remain responsive during search | No corresponding decision | 🔲 Gap, KSE-01 |
| Minimax, alpha-beta, and parallel Minimax | 09-02 supports concurrency but does not decide on search algorithms | 🔲 Gap, KSE-02 |
| Polyglot as the opening-book format | No corresponding decision | 🔲 Gap, KSE-02 |
| Java, understandable domain model, documentation and testing approaches | No separate decision in the reviewed S9 files | No independent conflict identified |

#### [KSE-01] Replaceability and reactive integration lack a documented decision basis

**Conflict type:** K4 – Strategy without a decision basis  
**Severity:** 🟡 Warning  
**Affected files:**
- S4: [arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md](arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md#L12) – interface abstraction for all components and assembly through dependency injection.
- S4: [arc-doc/04-Solution-Strategy/04-04-Integration.md](arc-doc/04-Solution-Strategy/04-04-Integration.md#L11) – Reactive Extensions for responsiveness during move calculation.
- S9: [arc-doc/09-Architecture-Decisions/09-01-Integration.md](arc-doc/09-Architecture-Decisions/09-01-Integration.md) – “Decision” describes protocol extensibility, not general integration mechanisms.

**Description:** Two fundamental architectural mechanisms are established as strategy but are not traceably decided in either ADR. The XBoard decision covers neither the general choice of dependency injection nor reactive engine integration. Documented alternatives, trade-offs, and consequences are missing for these cross-cutting commitments.

**Proposed resolution:** Add two ADRs and link to them from S4. Use these as the core decisions:
> **Replaceability:** Core components are abstracted behind interfaces and assembled through dependency injection. This allows implementations—especially those for game rules, position evaluation, protocol integration, and opening books—to be replaced and tested separately.
>
> **Reactive integration:** The engine is integrated through Reactive Extensions. Improved move suggestions are provided as events; communication remains responsive during move calculation and can request an immediate move.

Add the alternatives actually considered, consequences, and decision status; do not invent them retrospectively.

#### [KSE-02] Search algorithms and opening format lack selection rationale in S9

**Conflict type:** K4 – Strategy without a decision basis  
**Severity:** 🟡 Warning  
**Affected files:**
- S4: [arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md](arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md) – paragraphs on Polyglot, Minimax with fixed search depth, alpha-beta, and parallel Minimax.
- S9: [arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md) – “Decision” and “Consequences” justify immutability and mention parallel Minimax, but do not decide on the game strategy.

**Description:** S4 identifies specific technology and algorithm choices that are important to playing strength and extensibility. S9 explains neither the selection of the Polyglot format nor the choice and division of responsibilities among the search algorithms. Mentioning parallel Minimax as a potential evolution in 09-02 does not replace these decisions.

**Proposed resolution:** Add decisions on the opening format and search strategy, and reference them from S4. Use these as the core decisions:
> **Opening format:** DokChess integrates opening knowledge through a replaceable adapter for the Polyglot Opening Book format.
>
> **Search strategy:** The basic implementation uses Minimax with a fixed search depth and material-based evaluation. Alpha-beta and parallel Minimax are provided as alternative implementations to demonstrate replaceability and improvements in playing strength and/or efficiency.

For each, document the actual selection rationale, alternatives, and consequences.

#### [KSE-03] General immutability strategy exceeds the ADR’s scope

**Conflict type:** K4 – Strategy without a complete decision basis  
**Severity:** 🟢 Note  
**Affected files:**
- S4: [arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md](arc-doc/04-Solution-Strategy/04-02-Top-Level-Decomposition.md#L21) – immutability of the position “like all other domain classes,” with a reference to Decision 9.2.
- S9: [arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md) – “Context” and “Decision” explicitly limit the decision to `Stellung`.

**Description:** The statements do not contradict one another. However, the ADR justifies only part of the broader strategic commitment; its reference could be misread as providing rationale for all domain classes.

**Proposed resolution:** Add a “Scope” paragraph to 09-02:
> The specific alternatives analysis and prototype comparison apply only to `Stellung`. Beyond that, immutability is a design guideline for the domain classes: it facilitates the exchange of values between algorithms and the implementation of concurrent methods. The measurements for `Stellung` cannot be generalized to other classes.

**Count:** 🔴 Critical: **0** · 🟡 Warning: **2** · 🟢 Note: **1**  
**Traffic-light status:** 🟡 **Yellow**. No direct contradictions, but decision bases are missing or incomplete. K1: no contradiction; K2: no unintended duplication; K3: no substantiated strategy gap; K5: no decisions marked as “superseded.”

### 3. Constraint Compliance (S2 ↔ S4/S8/S9)

**Review mode:** FILE MODE, full analysis of all 16 specified files from S2, S4, S8, and S9.

**Legend:** ✅ Statements are compatible; no violation identified; 🟡 documented deviation; ❔ compliance not sufficiently evidenced; — no relevant statement. ✅ does not prove implementation.

| Constraint (S2) | Category | S4 Strategy | S8 Concepts | S9 Decisions | Overall status |
|---|---|---|---|---|---|
| Moderate hardware | Technical | ✅ Simple search, alpha-beta | ✅ Hardware-dependent time tests | ✅ Prototype within time limits | Compatible; reference hardware not specified |
| Windows desktop operating systems | Technical | ✅ Windows batch file | ✅ Arena on Windows | ✅ Windows explicitly considered | Compatible |
| Implementation in Java | Technical | ✅ Java program | ✅ Java interfaces, POJOs, JUnit | ✅ Java as a decision factor | Compatible; newer Java versions not evidenced |
| Third-party software freely available | Technical, preference | ✅ Existing frontends | ✅ Arena as an example | ✅ Arena and WinBoard/XBoard | Compatible; no open-source-only requirement |
| Team | Organizational | — | — | ✅ Reduced implementation effort | No contradiction; staffing needs not quantified |
| Schedule | Organizational | — | — | — | Historical milestones; no conflicting schedule |
| Process model and arc42 as project deliverable | Organizational | ✅ arc42, replaceable algorithms | ✅ Extensibility and tests | ✅ Prototype comparison | Compatible; process execution not evidenced |
| Development tools, especially IDE-independent Gradle build | Organizational | — | ❔ Test structure without build integration | — | Evidence gap, KRC-02 |
| Configuration and version control | Organizational | — | ✅ GitHub reference | — | No contradiction with the documented migration |
| JUnit for functional, integration, and efficiency tests | Organizational | ✅ Integration and timed tests | ✅ JUnit 4, integration tests, timeout annotation | — | Compatible |
| Open-source release under GPLv3 | Organizational | ❔ Reactive Extensions without license information | ❔ JUnit without license assessment | — | Evidence gap, KRC-03 |
| German arc42 Template 6.0: terminology and structure | Convention | ✅ German section structure | ✅ German section structure | 🟡 English ADR section terms | Deviation, KRC-01 |
| Java Coding Conventions, checked with CheckStyle | Convention | — | ❔ Check mechanism not described | — | Evidence gap, KRC-02 |
| German component, interface, and code identifiers | Convention | ✅ Explicitly specified | ✅ Figur, Feld, Zug, Stellung | ✅ German domain identifiers | Compatible |
| Established chess formats; no custom formats | Convention | ✅ XBoard, Polyglot | ✅ XBoard, FEN | ✅ XBoard instead of custom protocol | Compatible |

#### [KRC-01] English ADR section terms without a documented exception

**Conflict type:** K3 – Convention violation  
**Severity:** 🟡 Warning  
**Affected sections/files/locations:**
- S2: [02-03-Conventions.md](arc-doc/02-Constraints/02-03-Conventions.md#L7) — terminology and structure follow the German arc42 template.
- S9: [09-01-Integration.md](arc-doc/09-Architecture-Decisions/09-01-Integration.md#L7) and [09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md#L7) — headings “Context,” “Decision,” and “Consequences”; each has status “Accepted.”

**Description:** The decisions are written in German but use English section and status terms. This deviates from the prescribed German documentation terminology; no exception for ADRs is documented. The ADR format itself does not conflict with arc42. English protocol commands, Java API names, and FEN symbols do not violate the German domain-naming convention.

**Proposed resolution:** In both ADRs, replace “Context” with “Kontext,” “Decision” with “Entscheidung,” “Consequences” with “Konsequenzen,” and “Accepted (2026-03-10)” with “Akzeptiert (2026-03-10).”

#### [KRC-02] Gradle build and CheckStyle checks lack evidence of compliance

**Conflict type:** K2/K3 – Possible unverified organizational constraint and convention  
**Severity:** 🟢 Note  
**Affected sections/files/locations:**
- S2: [02-02-Organizational-Constraints.md](arc-doc/02-Constraints/02-02-Organizational-Constraints.md#L10) — build required to use Gradle alone; [02-03-Conventions.md](arc-doc/02-Constraints/02-03-Conventions.md#L8) — coding guidelines checked with CheckStyle.
- S8: [08-07-Testability.md](arc-doc/08-Cross-cutting-Concepts/08-07-Testability.md#L9) — JUnit 4; separate integration-test directory and timed tests, but no Gradle or CheckStyle integration.

**Description:** The testing concept is compatible with S2. However, it remains open how an IDE-independent build, including the separate integration tests and CheckStyle verification, is run. This proves neither a Gradle violation nor a failure to run CheckStyle; it is an evidence gap.

**Proposed resolution:** Add the following target text to S8.7 and then document the Gradle tasks actually used:
> The build must be executable using Gradle alone, without an IDE. The build configuration includes unit tests, integration tests from src/integTest, and CheckStyle verification against the Sun/Oracle Java Coding Conventions. Document the required JDK version and the specific commands here.

#### [KRC-03] License compatibility of included libraries is not traceable

**Conflict type:** K2 – Possible unverified organizational license constraint  
**Severity:** 🟢 Note  
**Affected sections/files/locations:**
- S2: [02-02-Organizational-Constraints.md](arc-doc/02-Constraints/02-02-Organizational-Constraints.md#L13) — release of source code, or at least parts of it, under GPLv3.
- S4: [04-04-Integration.md](arc-doc/04-Solution-Strategy/04-04-Integration.md#L11) — Reactive Extensions without specifying the implementation, version, or license.
- S8: [08-07-Testability.md](arc-doc/08-Cross-cutting-Concepts/08-07-Testability.md#L9) — JUnit 4 without a documented license assessment.

**Description:** The reviewed sections do not show which libraries are actually integrated or bundled, or how their license terms are considered. GPLv3 incompatibility is not established. Merely evaluating the commercial frontend Fritz for Fun is not a violation: S2 expresses a preference for freely available third-party software, and S9 selects freely available frontends.

**Proposed resolution:** Add the following rule and a completed dependency table to S8.1:
> For third-party libraries that are actually integrated or bundled, document the implementation, version, license, usage, and required license notices. Before release, check that the intended use is compatible with the DokChess components released under GPLv3. Distinguish separately launched frontends from integrated libraries.

**Count:** 🔴 Critical: **0** · 🟡 Warning: **1** · 🟢 Note: **2**  
**Traffic-light status:** 🟡 **Yellow**. No evidenced technical, organizational, or implicit constraint violation under K1, K2, or K4. The warning concerns documentation terminology; the two notes are evidence gaps, not substantiated constraint violations.

### 4. Context ↔ Building Blocks (S3 ↔ S5)

**Analysis mode:** FILE MODE, full review of both S3 files and all eight S5 files, including context and white-box diagrams.

#### Interface comparison

| External partner / interface | In context (S3) | In building-block view (S5) | Status |
|---|---|---|---|
| External partner / interface | Context view (S3) | Building-block view (S5) | Status |
| Human opponent | Exchanges moves and draw offers; integration through graphical XBoard client | XBoard protocol subsystem; commands over stdin, responses over stdout; draw offers excluded | 🟡 Functional scope contradiction |
| Computer opponent | Another engine as an alternative opponent; same information exchange | XBoard protocol as general client interface; computer opponent not explicitly mapped | 🟡 Mapping gap |
| XBoard client | External frontend using the XBoard protocol | External interaction point via standard input/output at the XBoard protocol subsystem | ✅ Consistent |
| Openings / Polyglot Opening Book | Optional external book file; read-only access | Opening subsystem with internal PolyglotOpeningBook adapter; reads binary file; optional use by engine | ✅ Consistent |
| Endgames / endgame databases | Domain-level extension possibility; technical integration explicitly unimplemented | No endgame interface or corresponding adapter described | ✅ Consistent with documented implementation scope |

#### [KKB-01] Draw offers are included in the context but excluded from the building-block view

**Conflict type:** K4 – Data-flow inconsistency regarding supported information exchange  
**Severity:** 🟡 Warning  
**Sections involved:** S3 – Context and Scope; S5 – Building Block View  
**Affected files and locations:**
- [arc-doc/03-Context-and-Scope/03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L13) — “Human opponent” lists moves and draw offers as information to be exchanged; “Computer opponent” carries over the same requirements.
- [arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md#L42) — “Open issues” explicitly excludes draw offers.

**Description:** S3 describes draw offers without qualification as part of communication with opponents. The responsible subsystem in S5 explicitly does not support this message type. Thus, the business-level and actually supported interface scopes do not match. There is no contradiction in the direction of data flow.

**Proposed resolution:** Replace the last sentence under “Human opponent” in S3.1:
> The opponents primarily exchange moves. Draw offers are generally part of the business-level communication in a chess game, but are not supported by the current DokChess implementation (see Section 5.2). This limitation also applies to games against a computer opponent.

#### [KKB-02] Computer opponent is not explicitly mapped to a technical interface

**Conflict type:** K1 – Context partner without explicit mapping in the building-block view  
**Severity:** 🟡 Warning  
**Sections involved:** S3 – Context and Scope; S5 – Building Block View  
**Affected files and locations:**
- [arc-doc/03-Context-and-Scope/03-01-Business-Context.md](arc-doc/03-Context-and-Scope/03-01-Business-Context.md#L15) — “Computer opponent” defines another engine as an external communication partner.
- [arc-doc/03-Context-and-Scope/03-02-Technical-Context.md](arc-doc/03-Context-and-Scope/03-02-Technical-Context.md#L9) — “XBoard Client” explains integration for human players only.
- [arc-doc/05-Building-Block-View/05-01-Level-1.md](arc-doc/05-Building-Block-View/05-01-Level-1.md#L8) — the Level 1 diagram shows standard input/output but does not map it to the computer opponent.
- [arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md#L7) — “Purpose/Responsibility” describes a general client without explaining mediation of a game against another engine.

**Description:** For the computer opponent in S3.1, it remains open how its communication crosses the system boundary and which Level 1 building block handles it. Mediation through an XBoard client is plausible but not explicitly documented. This finding concerns traceability of the mapping, not a proven lack of implementation.

**Proposed resolution:** If mediation through the XBoard client is intended, add the following under “XBoard Client” in S3.2:
> In games against a computer opponent, the external XBoard client mediates the exchange with the other engine. DokChess communicates only with this client; there is no direct interface to the opposing engine.

Add under “Purpose/Responsibility” in S5.2:
> Through stdin and stdout, the subsystem serves the external XBoard client both for games against human opponents and for games against computer opponents mediated by the client.

**Count:** 🔴 Critical: **0** · 🟡 Warning: **2** · 🟢 Note: **0**  
**Traffic-light status:** 🟡 **Yellow**. No additional undocumented external interfaces (K2), substantiated terminology conflicts (K3), or system-boundary shifts (K5) were identified. The missing endgame integration is explicitly justified in S3.2 and is therefore not an additional K1 finding.

### 5. View Consistency (S5 ↔ S6 ↔ S7)

**Analysis mode:** FILE MODE, full review of all ten specified Markdown files, including their embedded diagrams.

#### Building-block cross-reference

| Building block | Building Block View (S5) | Runtime View (S6) | Deployment View (S7) | Status |
|---|---|---|---|---|
| XBoard protocol | Defined in [5.2](arc-doc/05-Building-Block-View/05-02-XBoard-Protocol.md#L5) | Validates input, controls the engine, and outputs the selected move | Included in DokChess.jar; communication over stdin/stdout | ✅ Consistent |
| Game rules | Defined in [5.3](arc-doc/05-Building-Block-View/05-03-Game-Rules.md#L5) | Supplies legal moves for validation and move calculation | Assigned to DokChess.jar by the statement that it contains “all modules” | ✅ Consistent |
| Engine | Defined in [5.4](arc-doc/05-Building-Block-View/05-04-Engine.md#L5) | Manages the position and supplies move candidates asynchronously | In DokChess.jar within the Java runtime | ✅ Consistent |
| Opening / opening book | Defined in [5.5](arc-doc/05-Building-Block-View/05-05-Opening.md#L5); optional according to 5.4 | Queried but returns no move in the example | Module code included in the combined JAR; depicted operating variant explicitly has no opening book | ✅ Valid variant |
| Move search | Defined as an engine module in [5.7](arc-doc/05-Building-Block-View/05-07-Move-Search.md#L5) | Represented by the engine at subsystem level; search and ongoing candidates are described | Included as an internal module in the combined JAR | ✅ Consistent aggregation |
| Position evaluation | Defined as an engine module in [5.8](arc-doc/05-Building-Block-View/05-08-Position-Evaluation.md#L5) | Evaluation is described in the engine flow; no separate lifeline | Included as an internal module in the combined JAR | ✅ Consistent aggregation |

Arena or the XBoard client are external communication partners, not additional internal building blocks to be defined. The JVM, JAR, and startup script are the runtime environment or deployment artifacts.

#### Conflict-check results

| Check | Result | Rationale |
|---|---|---|
| K1: Undefined building block in runtime view | No conflict | All internal sequence-diagram lifelines correspond to the four subsystems in S5. “Opening book” refers to the documented interface of the “Opening” subsystem. |
| K2: Undefined building block in deployment view | No conflict | S7 introduces no unknown internal components. DokChess.jar explicitly bundles all modules and required dependencies. |
| K3: Orphaned building block | No conflict | All four subsystems appear in S6. Move search and position evaluation are part of the engine and are covered by the combined deployment. |
| K4: Inconsistent interface | No conflict | `liefereGueltigeZuege`, `ziehen`, `ermittleDeinenZug`, and `liefereZug` match S5. Move events and completion notifications align with the documented Observable/Observer communication; stdin/stdout are consistent between S5 and S7. |
| K5: Inconsistent abstraction level | No conflict | S6 explicitly identifies its representation as subsystem-level. S7 plausibly aggregates the modules into one deployment artifact. |
| K6: Responsibility violation | No conflict | The XBoard protocol handles validation and protocol output; game rules provide legal moves; the opening component provides book moves; the engine coordinates move calculation. |

**Conflicts found:** None.

**Count:** 🔴 Critical: **0** · 🟡 Warning: **0** · 🟢 Note: **0**  
**Traffic-light status:** 🟢 **Green**. The reviewed views are consistent at their stated abstraction levels. This assessment concerns the documentation; alignment with implementation or actual deployment was not checked.

### 6. Concepts ↔ Decisions (S8 ↔ S9)

**Review scope:** Full analysis of the seven S8 files and both S9 files. Statements about missing decisions refer to the reviewed Section 9.

#### Classification analysis

| Element | Section | Correct classification? | Related finding |
|---|---|---|---|
| Element | Section | Correct classification? | Reference |
|---|---|---|---|
| Dependencies between modules | S8, 8.1 | Partial: DI rules are a concept; avoiding a framework is a decision | KKE-01 |
| Chess domain model | S8, 8.2 | ✅ Correct: data model and usage semantics | Decision 9.2 justifies immutable position objects |
| User interface | S8, 8.3 | ✅ Correct: implementation of frontend integration | Decision 9.1 justifies XBoard |
| Plausibility checks and validation | S8, 8.4 | ✅ Correct: cross-cutting validation and feedback rules | Concepts 8.3 and 8.5 |
| Exception and error handling | S8, 8.5 | ✅ Correctly classified as a concept; decision basis is missing | KKE-03 |
| Logging, protocol logging, tracing | S8, 8.6 | Partial: diagnostic concept is conflated with justified decisions to omit functionality | KKE-02 |
| Testability | S8, 8.7 | ✅ Correct: test organization, test data, and timing checks | No separate decision necessarily required |
| Frontend integration | S9, 9.1 | ✅ Correct: alternatives, selection, rationale, and consequences | Implementation in S8, 8.3 |
| Immutable position objects | S9, 9.2 | ✅ Correct: alternatives, selection, rationale, and consequences | Implementation in S8, 8.2 |

#### [KKE-01] Decision to avoid a DI framework appears in the concept

**Conflict type:** K2 – Incorrect classification  
**Severity:** 🟡 Warning  
**Affected files:**
- S8: [08-01-Dependencies.md](arc-doc/08-Cross-cutting-Concepts/08-01-Dependencies.md#L12), paragraph beginning “DokChess does not use”: framework avoidance, wiring in source code, and exclusion of annotation-driven configuration.
- S9: [09-01-Integration.md](arc-doc/09-Architecture-Decisions/09-01-Integration.md) and [09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md): no corresponding decision.

**Description:** Setter injection, Java interfaces, and the separation between modules and wiring are correctly described in S8. The deliberate and reasoned choice not to use a DI framework, however, is an architectural decision worth documenting: it affects dependencies, configuration, and extensibility across all modules. The WHAT and WHY appear only in the concept.

**Proposed resolution:** Move the architectural decision and its rationale to S9; leave the implementation rules in S8. Suggested decision text:
> DokChess does not use a DI framework or annotation-driven DI configuration in its core. The modules remain plain POJOs; their dependencies are injected through setters in unit tests and glue code. This leaves the choice of DI implementation open for extensions. Wiring must be maintained in source code without framework support. Concept 8.1 describes the implementation rules.

#### [KKE-02] Avoidance of internal logging and tracing is justified only in S8

**Conflict type:** K2 – Incorrect classification  
**Severity:** 🟡 Warning  
**Affected files:**
- S8: [08-06-Logging.md](arc-doc/08-Cross-cutting-Concepts/08-06-Logging.md#L10): no fine-grained logging or logging library; rationale is avoiding dependencies.
- S8: [08-06-Logging.md](arc-doc/08-Cross-cutting-Concepts/08-06-Logging.md#L17): deliberate omission of internal communication tracing in favor of existing frontend tools.
- S9: [09-01-Integration.md](arc-doc/09-Architecture-Decisions/09-01-Integration.md#L54): good debugging support through Arena is listed as a consequence, but there is no decision to omit internal diagnostic instrumentation.

**Description:** S8 describes not only the diagnostic approach, but also justifies two system-wide decisions to omit functionality. These significantly affect dependencies and observability and go beyond a trivial logging convention. The decision to use XBoard does not automatically justify omitting internal diagnostic capabilities.

**Proposed resolution:** Document the decision to omit these capabilities, along with its rationale and consequences, in S9; keep the practical use of frontend protocol logging in S8. Suggested decision text:
> DokChess omits fine-grained internal logging, an additional logging library, and its own XBoard communication tracing. Tests are used for functional diagnosis; suitable frontend logging features are used to diagnose communication. This avoids additional library dependencies and diagnostic code in the core. As a consequence, internal processes are not logged in fine detail, and communication traces require a suitable external tool. Concept 8.6 describes the diagnostic approach.

#### [KKE-03] Cross-subsystem error contract lacks a documented architectural decision

**Conflict type:** K4 – Missing decision  
**Severity:** 🟡 Warning  
**Affected files:**
- S8: [08-05-Error-Handling.md](arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md#L7): runtime exceptions, additional `onError` notifications during asynchronous move calculation, and mandatory wrapping of checked exceptions.
- S8: [08-05-Error-Handling.md](arc-doc/08-Cross-cutting-Concepts/08-05-Error-Handling.md#L11): centralized translation of exceptions into `tellusererror`; continuation of operation in the final paragraph.
- S9: [09-01-Integration.md](arc-doc/09-Architecture-Decisions/09-01-Integration.md) and [09-02-Position-Objects.md](arc-doc/09-Architecture-Decisions/09-02-Position-Objects.md): no decision on the error contract.

**Description:** The concept establishes binding rules for all subsystems and extensions. In particular, the choice between checked and runtime exceptions, and between synchronous and asynchronous error reporting, shapes the public interfaces. None of the reviewed decisions justifies this choice. The concept is correctly classified; what is missing is a traceable architectural decision, not a transfer of the concept to S9.

**Proposed resolution:** Add a decision on the error contract and link it to Concept 8.5. Suggested decision draft, to be validated by domain experts before acceptance:
> DokChess signals synchronous subsystem errors through runtime exceptions; checked exceptions are wrapped at subsystem boundaries. Asynchronous move calculation additionally reports errors through `onError`. The XBoard subsystem translates errors into `tellusererror`. Consistent error signaling is intended to facilitate integration of replaceable modules. Callers must handle runtime errors; asynchronous callers must account for the error channel. Concept 8.5 describes the implementation and must define the error conditions under which safe operation can continue.

**Count:** 🔴 Critical: **0** · 🟡 Warning: **3** · 🟢 Note: **0**  
**Traffic-light status:** 🟡 **Yellow**. No direct contradictions between concepts and accepted decisions (K1), misclassified concepts in S9 (K3), or missing conceptual implementation of the two accepted decisions (K5) were identified. The findings concern two architectural decisions documented only in S8 and a missing decision basis for the cross-cutting error contract.

### 7. Risks ↔ Quality (S11 ↔ S1/S10)

**Review mode:** FILE MODE, full analysis of the eight specified files from S1, S10, and S11, including the embedded quality tree.

#### Traceability Matrix

| Quality goal or requirement | Threatening risks (S11) | Documented mitigations | Status |
|---|---|---|---|
| Accessible example; W01–W03, W05 | 11.3 identifies accessibility as a competing goal; 11.1 threatens credibility as a case study | Frontend proof of concept; playing-strength tests, but no assessment of comprehensibility | ⚠️ Partly covered |
| Inviting experimentation platform; W04, W05, P01 | No risk of difficult component or protocol replacement is described | No associated mitigation | ⚠️ Gap |
| Use existing frontends; K01 | 11.1: integration fails | Early proof of concept; own UI as a fallback | ✅ Risk and mitigation identified; own UI does not meet K01 |
| Acceptable playing strength; F02–F04 | 11.3: playing strength is inadequate | Specification through scenarios and chess problems as tests | ✅ Risk and early detection identified |
| Fast responses; E01, E02 | 11.3: excessive waiting times | Scenarios are specified; the mitigation then explicitly describes only playing-strength tests | ⚠️ No efficiency-specific mitigation |
| Complete FIDE rules; functional suitability | 11.2: implementation effort too high | Temporary omission of two draw rules | ❌ Mitigation limits the promised functional scope |
| Fault tolerance; Z01, Z02 | No corresponding risk described | No associated mitigation | ⚠️ Gap |

“Covered” here means that a risk and mitigation are documented, not that the mitigation’s effectiveness has been demonstrated.

#### [KRQ-01] Effort mitigation limits the promised rules scope

**Conflict type:** K3 – Counterproductive mitigation  
**Severity:** 🟡 Warning  
**Affected files:**
- S1: [Requirements](arc-doc/01-Introduction-and-Goals/01-01-Requirements-Overview.md#L12), “Key features”: complete implementation of the FIDE chess rules.
- S11: [Effort](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md#L22), “Risk mitigation”: initially omit the 50-move rule and position repetition; allegedly no consequences for correctness.

**Description:** The mitigation reduces the explicitly promised rules scope. “Initially” suggests a temporary measure, but specifies neither its end nor the remaining limitation to rules completeness. Omitting draw rules does not prove that individual moves are illegal; F01 is therefore not direct counterevidence. The substantiated conflict concerns the complete rules scope promised in S1.

**Proposed resolution:** Replace the statement about correctness being unaffected in S11:
> The 50-move rule and position repetition are omitted only in the initial demonstration version. This version does not yet meet the complete FIDE rules scope promised in S1. Both rules must be implemented and covered by tests for game history and draw handling before release as a fully rules-compliant engine.

#### [KRQ-02] Experimentability lacks its own risk assessment

**Conflict type:** K1 – Blind spot in the risk analysis  
**Severity:** 🟡 Warning  
**Affected files:**
- S1: [Quality Goals](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md#L10), “Inviting experimentation platform,” second goal in the rough priority order.
- S10: [Quality Scenarios](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L16), W04, W05, and P01.
- S11: [Effort](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md) and [Playing Strength](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md): no assessment of replaceability.

**Description:** New evaluations and protocols are intended to be integrable without changing existing code; a new position representation, including its replacement, should take no more than one week. The general risks concerning effort and playing strength do not cover potential coupling obstacles. The reviewed sections do not demonstrate that these demanding commitments are fully safeguarded.

**Proposed resolution:** Add the following risk entry to S11:
> Risk: Tight coupling prevents the promised experimentability. W04, W05, and P01 are affected. As a mitigation, introduce an alternative position evaluation, an alternative position representation, and another protocol adapter as examples. Verify integration without changing existing code according to W04/P01, and record the total effort for W05, including replacement; it must not exceed one week.

#### [KRQ-03] Response-time risk has no specifically assigned mitigation

**Conflict type:** K2 – Unmitigated quality risk  
**Severity:** 🟡 Warning  
**Affected files:**
- S1: [Quality Goals](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md#L13), “Fast responses to moves.”
- S10: [Quality Scenarios](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L23), E01 and E02.
- S11: [Playing Strength](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md#L8), long waiting times; “Risk mitigation” section.

**Description:** The response-time risk is explicitly identified. The mitigation generally refers to scenarios, but then specifies tests only for playing strength. No mitigation addresses E01’s five-second limit or E02’s first move and thinking feedback. Pre-recorded games avoid the live situation but do not meet the response-time requirements.

**Proposed resolution:** Extend the risk mitigation in 11.3:
> For E01 and E02, measure response times in a documented reference environment using a specified set of test positions. Move calculation receives a time budget and returns the best legal move found so far when the budget expires. Also test the first move and thinking feedback in the integrated frontend. Check changes jointly against E01/E02 and F02–F04 so that time limits do not inadvertently undermine the required playing strength.

#### [KRQ-04] Invalid input implies an undocumented risk

**Conflict type:** K4 – Implicit risk undocumented  
**Severity:** 🟡 Warning  
**Affected files:**
- S10: [Quality Scenarios](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L25), Z01 and Z02; [Quality Tree](arc-doc/10-Quality-Requirements/10-01-Quality-Tree.md), fault tolerance and error avoidance.
- S11: [Frontend Integration](arc-doc/11-Risks-and-Technical-Debt/11-01-Frontend.md) and [Effort](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md): no consideration of invalid input or state corruption.

**Description:** Z01 requires rejection of an illegal opponent move followed by error-free continuation; Z02 requires detection of an invalid starting position and termination of the game. The risk of insufficient validation or corrupted game state is not specifically covered by either the integration risk or the general implementation-effort risk.

**Proposed resolution:** Extend S11:
> Risk: Invalid moves or starting positions are accepted or improperly alter the game state. Z01 and Z02 are affected. Validate input before changing state. Integration tests check rejection of illegal moves, preservation of state, and subsequent continuation with a legal move. Invalid starting positions must be detected and cause the game to end.

#### [KRQ-05] Risks to the highest-priority illustrative goal remain unspecified

**Conflict type:** K4 – Implicit risk undocumented  
**Severity:** 🟡 Warning  
**Affected files:**
- S1: [Quality Goals](arc-doc/01-Introduction-and-Goals/01-02-Quality-Goals.md#L9), “Accessible example”; [Stakeholders](arc-doc/01-Introduction-and-Goals/01-03-Stakeholders.md), architects without deep chess knowledge.
- S10: [Quality Scenarios](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md#L13), W01–W03.
- S11: [Playing Strength](arc-doc/11-Risks-and-Technical-Debt/11-03-Playing-Strength.md#L5), ease of access as a competing goal; no corresponding assessment measure.

**Description:** S11 recognizes the trade-off between a simple solution, playing strength, and efficiency, but does not operationalize its comprehensibility aspect. Risks of incomprehensible documentation, missing arc42 examples, or unclear mapping to source code are absent. W01–W03 and stakeholders without deep chess knowledge make these risks particularly relevant.

**Proposed resolution:** Extend the risk description and mitigation in 11.3:
> Improvements in playing strength and efficiency can reduce the comprehensibility of the case study; outdated documentation can also make mapping to source code difficult. We test W01 with people who have basic UML and chess knowledge against the 15-minute limit. For W02, we test findability of example content for every arc42 section; for W03, we test mapping of described modules to source code. Architectural changes are reviewed together with their documentation.

**Count:** 🔴 Critical: **0** · 🟡 Warning: **5** · 🟢 Note: **0** · Total: **5**  
**Traffic-light status:** 🟡 **Yellow**. Risks and mitigations are partly mapped; relevant gaps remain, as does a trade-off concerning rules scope that is not sufficiently delimited. K5: No substantiated prioritization conflict identified. The findings concern documented consistency and prove neither actual implementation defects nor absence of safeguards outside the reviewed sections.

## Conflict Map

| Section | Involved in conflicts |
|---|---|
| S1 — Introduction and Goals | 8 |
| S4 — Solution Strategy | 8 |
| S10 — Quality Requirements | 8 |
| S9 — Architecture Decisions | 7 |
| S8 — Concepts | 5 |
| S11 — Risks | 5 |
| S2 — Constraints | 3 |
| S3 — Context and Scope | 2 |
| S5 — Building Block View | 2 |

## Summary

| Category | Section Reviews | Conflict Analyses | Total |
|---|---:|---:|---:|
| 🔴 Critical findings | 2 | 0 | **2** |
| 🟡 Warnings / recommendations | 49 | 17 | **66** |
| 🟢 Notes | 7 | 3 | **10** |

Status: 10 of 12 sections 🟡, 2 sections 🔴 (S10, S11); 6 of 7 conflict dimensions 🟡, 1 dimension 🟢 (S5 ↔ S6 ↔ S7). Overall status: 🔴.

### Recommended Actions

1. **Operationalize playing strength (S10-01, KQS-04, S01-03):** Make tactical scenarios F02–F04 reproducible through a versioned FEN test corpus, and either add a game scenario with reference opponents and a success threshold or narrow the S1/S4 commitment to tactical abilities.
2. **Add missing risks (S11-01, KRQ-04, KRQ-02, KRQ-03, KRQ-05):** Add insufficiently validated input data (positions, opening books) from 8.4, as well as risks to experimentability, response time, and comprehensibility, to Section 11; prioritize risks (S11-02) and provide temporal context for historical risks (S11-03).
3. **Present rules scope consistently (KRQ-01, S11-04, S12-04, S03-02, KKB-01):** Consistently identify the 50-move rule, position repetition, draw offers, and resignation as known limitations or technical debt in S1, S3, S11, and the glossary.
4. **Add missing ADRs (KSE-01, KSE-02, KKE-01, KKE-02, KKE-03):** Document dependency injection without a framework, reactive integration, search algorithms, the Polyglot format, omission of logging, and the error contract as decisions in Section 9; limit the concepts in S8 to HOW.
5. **Define the asynchronous event and error contract (S05-02, S06-01 to S06-03, S08-01, S08-02, S08-04):** Describe cancellation, late candidates, searches with no legal moves, and error paths consistently in S5, S6, and S8, and verify them with tests.
6. **Make quality scenarios measurable (S10-02 to S10-06, KQS-01, KQS-02):** Distinguish E01/E02 and define a measurement profile; give W02–W05, Z01/Z02, and K01 time, effort, and state criteria.
7. **Clarify historical status and reference environment (S09-01, S09-02, S02-02, S02-03, S07-02, S07-03):** Add the decision date versus the 2011 evaluation date, Java/Windows/hardware reference configuration, and measurement evidence for position objects.
8. **Resolve consistency and terminology (S04-01, KRC-01, S12-01 through S12-08, S03-04, KKB-02):** Adopt the goal name “Acceptable playing strength,” translate ADR section terms into German, improve glossary definitions and add missing terms, and document computer-opponent integration through the XBoard client.
9. **Address remaining recommendations and notes** (stakeholder additions, decomposition rationale, runtime scenarios, evidence for Gradle/CheckStyle/licenses) while revising the respective sections.
