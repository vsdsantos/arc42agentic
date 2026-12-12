# Evaluation of the Six arc42 Reviews of `arc-doc/`

This evaluation covers the six full reviews in the repository root: three Graph Mode reviews (`FullReviewResultGraph*.md`) and three File Mode reviews (`FullReviewResultFiles*.md`) by Opus 5.5, GPT 6.1 Sol, and Sonnet 5.5. The ranking is based solely on report content, not filenames. The criteria are correctness, completeness, and precision; traceability is included in precision. The evaluation also asks whether Graph Mode offers an advantage over File Mode. The corresponding graphs are discussed in [Graph Evaluation](Graph-Evaluation.md).

**Method.** Key claims were checked against the source files in `arc-doc/`. The `check_review.py` script from the `arc42-review-format` skill was also run to verify:
- finding IDs are unique and severity counts match the summary;
- local links exist and `#L` line anchors are within file bounds;
- quoted text can be found literally in `arc-doc/`.

Reproduce with `python3 .agents/skills/arc42-review-format/scripts/check_review.py FullReviewResult*.md --doc arc-doc --gold dokchess`. The `--gold` matching for major findings is keyword-based and was manually verified.

**Limitations.**
- There is only one run per model and mode.
- The reference findings are specific to DokChess and come from my own reading of `arc-doc/`, not an independent source.
- The runs differ not only by mode, but also by timing, agent versions, and model variance.
- Effort and runtime were not measured.

## Reference baseline: What is actually true in `arc-doc/`

**Major findings confirmed in the source**

- **A, FIDE rules:** [01-01](arc-doc/01-Introduction-and-Goals/01-01-Requirements-Overview.md) promises “Full implementation of the FIDE chess rules.” [05-03](arc-doc/05-Building-Block-View/05-03-Game-Rules.md) says the 50-move rule and threefold repetition are not implemented. [11-02](arc-doc/11-Risks-and-Technical-Debt/11-02-Effort.md) claims there are “no [consequences] for correctness.”
- **B, Z02 versus 8.4:** Scenario Z02 in [10-02](arc-doc/10-Quality-Requirements/10-02-Quality-Scenarios.md) requires the engine to detect an invalid position and end the game. [08-04](arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md) says position validity is not checked. Errors may only surface later in the game.
- **C, book moves versus F01:** [08-04](arc-doc/08-Cross-cutting-Concepts/08-04-Validation.md) says the opening book is not checked for content and that “in the worst case, the engine responds with an invalid move.” F01 promises a legal move unconditionally.

**Other individually confirmed findings**

- **Alpha-beta is missing from 5.7:** [04-01](arc-doc/04-Solution-Strategy/04-01-Introduction.md) and [04-03](arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md) mention alpha-beta. [05-07](arc-doc/05-Building-Block-View/05-07-Move-Search.md) lists only `MinimaxAlgorithmus` and `MinimaxParalleleSuche`.
- **E01/E02 overlap:** E01 allows five seconds for every move; E02 allows ten seconds for the first move. Their scopes are not distinguished.
- **E02 “thinking” feedback:** This behavior is not described anywhere.
- **W05 versus ADR 9.2:** Replacing the board representation in one week conflicts with “A later change would affect the entire system.”
- **Material evaluation versus F04:** [04-03](arc-doc/04-Solution-Strategy/04-03-Game-Strategy.md) describes only material evaluation yet claims the simple implementations satisfy the scenarios. F04 requires a mate in two.
- **Other findings:** Draw offers in S3 versus S5.2; the goal name “Attractive playing strength”; missing `setSuche` in [05-04](arc-doc/05-Building-Block-View/05-04-Engine.md); a protected method in the 5.7 black-box diagram; ADR link labels; several typos; “Fisher” versus “Fischer” in [00-00](arc-doc/00-Overview/00-00-Overview.md); and the opening-book lookup in S6 versus S7.

**Review claims proven false**

- **ADR 09-01 body is in English:** Its body text is German, merely written without umlauts; only the headings are English. Claimed in [FullReviewResultFilesOpus55.md](FullReviewResultFilesOpus55.md).
- **The opening book depends on move search:** In diagram 5.6, it is connected to the engine port, not move search. Also claimed in [FullReviewResultFilesOpus55.md](FullReviewResultFilesOpus55.md).

The other five reviews contain no claim proven false.

## Coverage of major findings

| Review | A: FIDE | B: Z02 versus 8.4 | C: book move versus F01 | Severity calibration |
|---|---|---|---|---|
| [FullReviewResultGraphOpus55.md](FullReviewResultGraphOpus55.md) | Critical (S11-02, linked to 1.1) | Critical (KRQ-01) | Critical as a missing risk, referring to F01 (S11-01, KRQ-01) | 3 of 6 critical findings overstated (S03-01, S10-01, S10-02) |
| [FullReviewResultGraphGPT61Sol.md](FullReviewResultGraphGPT61Sol.md) | Critical (S01-01) | Critical (KRQ-01) | Critical as a contradiction with F01 (KRQ-04) | Very good: exactly A, B, and C are critical, with justified severity levels |
| [FullReviewResultGraphSonnet55.md](FullReviewResultGraphSonnet55.md) | Warning only (“tension,” S11-03) | Critical (S8-01) | Critical as a missing risk (S11-01, KRQ-01) | B and C each counted three times as critical; playing strength (S10-01) overstated |
| [FullReviewResultFilesOpus55.md](FullReviewResultFilesOpus55.md) | Critical (KRQ-03) | Warning only, as a risk gap (KRQ-05) | Warning only | Playing strength (S10-01) overstated |
| [FullReviewResultFilesGPT61Sol.md](FullReviewResultFilesGPT61Sol.md) | Critical (KRQ-01) | Missing | Missing | Good |
| [FullReviewResultFilesSonnet55.md](FullReviewResultFilesSonnet55.md) | Warning only | Critical, but only as a missing risk (S11-01) | Critical, but only as a missing risk (S11-01) | Playing strength (S10-01) overstated; A only a warning despite a critical risk gap |

## Secondary findings

| Secondary finding | Opus Graph | Opus File | GPT Graph | GPT File | Sonnet Graph | Sonnet File |
|---|---|---|---|---|---|---|
| Alpha-beta missing from 5.7 | yes | no | no | no | no | no |
| E01/E02 overlap | yes | no | no | yes | yes | yes |
| E02 “thinking” feedback not described | no | no | no | yes | partial | yes |
| W05 versus ADR 9.2 | yes | no | partial | no | yes | no |
| Goal named “Attractive playing strength” | yes | yes | yes | yes | yes | yes |
| Draw offers (S3 versus S5.2) | yes | yes | yes | yes | yes | yes |
| Typos, “Fisher,” ADR link title | yes | no | no | no | no | no |
| Material evaluation versus F04 | no | no | no | yes | no | yes |
| Protected method in 5.7 | no | no | no | no | no | yes |
| Findings out of 9 | 6 | 2 | 2 | 5 | 4 | 6 |

None of the reviews found that `setSuche` is missing from 5.4.

## Metrics and precision

| Metric | Opus Graph | Opus File | GPT Graph | GPT File | Sonnet Graph | Sonnet File |
|---|---:|---:|---:|---:|---:|---:|
| Findings | 86 | 75 | 50 | 48 | 58 | 78 |
| Critical / warning / note | 6 / 72 / 8 | 2 / 63 / 10 | 3 / 39 / 8 | 1 / 42 / 5 | 4 / 50 / 4 | 2 / 66 / 10 |
| Words | 10,821 | 7,158 | 6,837 | 6,826 | 4,653 | 13,772 |
| Links, of which broken | 134, 0 | 153, 0 | 111, 0 | 122, 0 | 89, 0 | 147, 0 |
| `#L` line anchors, of which beyond EOF | 125, 2 | 50, 0 | 0 | 80, 0 | 0 | 104, 0 |
| Quoted passages | 180 | 45 | 24 | 17 | 37 | 87 |
| Of which without a literal match* | 11 (6%) | 17 (38%) | 7 (29%) | 5 (29%) | 3 (8%) | 15 (17%) |
| Findings without a proposal | 0 | 0 | 0 | 0 | 11 | 0 |
| Totals match | yes | yes | yes | yes | yes | yes |

\* Spot checks found typographic differences, shortened quotations, and paraphrases in quotation marks. For example, “any XBoard frontend” paraphrases the source wording “any graphical frontend that supports the … XBoard protocol.” The percentages are therefore an upper bound on inaccurate quotations, but are useful for comparison.

Opus Graph includes suggested numerical targets, such as an 80% win rate or two person-days, without marking them as assumptions. GPT Graph uses `TODO` in 37 places. Sonnet Graph explicitly presents values as proposals for discussion.

## Ranking

1. **[FullReviewResultGraphOpus55.md](FullReviewResultGraphOpus55.md)**
   - Correctness: No false claims, but three of the six critical findings are overstated, and six new ADRs are requested.
   - Completeness: Highest. Covers A, B, and C, as well as alpha-beta in 5.7, W05 versus ADR 9.2, E01/E02, typos, “Fisher,” and the S6/S7 opening-book lookup.
   - Precision: Best. Each finding has a quotation and line anchor; of 125 anchors, two are off by one line; only 6% of quotations are inaccurate.
   - Weaknesses: 86 findings, including 72 warnings (noise), and example values that are not marked as assumptions.
2. **[FullReviewResultGraphGPT61Sol.md](FullReviewResultGraphGPT61Sol.md)**
   - Correctness: Best. Exactly A, B, and C are rated critical. The review explains why it downgraded five specialist-agent notes and explicitly says missing graph edges are not evidence.
   - Completeness: Covers A, B, and C fully, but only 2 of 9 secondary findings.
   - Precision: No invented values (`TODO`); verification against the source files is stated. However, there are no line anchors and 29% of quotations are inaccurate.
3. **[FullReviewResultGraphSonnet55.md](FullReviewResultGraphSonnet55.md)**
   - Covers B and C, but treats A only as a warning (“tension”). It does not challenge the statement in 11.2 that there are “no consequences for correctness.”
   - Counts B and C as three critical findings with the same root cause; playing strength is overstated.
   - Additional observations such as E01/E02 and Bitboard in the glossary are supported. Proposals are terse; eleven findings have no proposal, and there are no line anchors.
4. **[FullReviewResultFilesGPT61Sol.md](FullReviewResultFilesGPT61Sol.md)**
   - Very thorough and free of false claims, with a useful additional observation (material evaluation versus F04) and 80 line anchors.
   - However, it misses B and C, the most obvious contradictions.
5. **[FullReviewResultFilesSonnet55.md](FullReviewResultFilesSonnet55.md)**
   - Detailed and accurate on points such as the cancellation event contract and a protected method in a diagram; includes 104 line anchors.
   - Treats B and C only as a risk gap in S11 and rates the FIDE contradiction as a warning. Overstates the measurability of playing strength.
6. **[FullReviewResultFilesOpus55.md](FullReviewResultFilesOpus55.md)**
   - Two findings are demonstrably false (English body text in 09-01; opening book connected to move search).
   - Claims that section diagrams were reviewed, but says the conflict analysis did not evaluate diagrams. 38% of quotations have no literal match. B is only a warning, and C is only a warning about missing validation.

The top two are close. Those who value calibration more than depth may rank GPT Graph first.

## Does Graph Mode offer an advantage?

**Short answer:** Yes, for cross-section contradictions. It offers no advantage for local details or line-level evidence, and can be worse in those areas. Cost savings were not evaluated.

| Measure | Graph Mode | File Mode | Assessment |
|---|---|---|---|
| Major findings A, B, C rated at least as warnings (3 models × 3) | 9 of 9 | 7 of 9 | Graph advantage |
| Major findings rated **critical** | 8 of 9 | 4 of 9 | Graph advantage |
| B rated critical as a contradiction | 3 of 3 | 0 of 3 | Clear graph advantage |
| C rated critical (as a contradiction or missing risk) | 3 of 3 | 1 of 3 | Graph advantage |
| A (FIDE) rated critical | 2 of 3 | 2 of 3 | Equal |
| Demonstrably false claims | 0 | 2 (one review) | Slight graph advantage |
| Quotations without a literal match | Opus 6%, GPT 29%, Sonnet 8% | Opus 38%, GPT 29%, Sonnet 17% | Graph advantage for Opus and Sonnet; equal for GPT |
| Secondary findings out of 9 | 6 / 2 / 4 | 2 / 5 / 6 | Model-dependent; similar overall (12 versus 13) |
| `#L` line anchors | Opus 125, GPT 0, Sonnet 0 | Opus 50, GPT 80, Sonnet 104 | Graph disadvantage for GPT and Sonnet |
| Share of justified critical findings | 9 of 13 (69%) | 3 of 5 (60%) | No clear difference |

(Model order in the rows: Opus, GPT, Sonnet.)

**Where the advantage comes from.** B and C are not contradictions between adjacent paragraphs. Section 8.4 says position validity and book contents are not checked, while section 10.2 contains promises (Z02, F01) that depend on those checks. In File Mode, agents saw the relevant passages but rated them as a missing risk in S11 or as warnings, or missed the connection. In Graph Mode, all three graphs include the wording from 8.4 (“but not whether the position is valid,” “in the worst case … an invalid move”) as a description of the validation concept, alongside scenarios Z02 and F01 in conflict dimension `c-rq`. All three reviews derive a critical contradiction for B. For C, GPT identifies a contradiction with F01, while Opus and Sonnet identify a critical missing risk. The most plausible explanation is that extraction preserves the limitations in the source wording and the conflict dimension groups related entities. That is the intended benefit of the graph.

**Where no advantage is visible.**
- A is a contradiction between a few clearly visible passages. It is found equally often in both modes (2 of 3 critical findings each).
- File Mode more often found local observations in individual texts or diagrams (material evaluation versus F04, a protected method in 5.7, and “thinking” feedback) for GPT and Sonnet. The graph summarizes content, which can lose detail. Opus shows the reverse: its graph review found six secondary findings versus two.
- Graph density alone does not determine the result: the GPT graph is the sparsest (see [Graph Evaluation](Graph-Evaluation.md)), yet its findings are the best calibrated and it identifies B and C.

**Disadvantages of Graph Mode.**
- GPT and Sonnet no longer provide line anchors in their graph reviews (their File Mode reviews provide 80 and 104). Graph provenance uses heading anchors. Line-level evidence must be explicitly requested. Opus provides it in Graph Mode as well.
- Building the graph adds a step involving a 100–139 KB extraction file and Python. Whether the effort is worthwhile is unknown. The runs measure neither cost nor duration, and do not test the expected reuse benefit (repeated reviews or branch reviews).

**Strength of evidence.** The same pattern for B and C appears across three different models, making it less likely to be an accident in a single run. However, one run per model and mode, differing agent versions, and reference findings from the same source do not constitute proof. Generalization would require repeated runs and a second documentation set.

**Recommendation.** Use Graph Mode for cross-section conflict analysis, while allowing section agents to consult the source when needed. Require line anchors and a quotation line for each finding in the review format (see `arc42-review-format`), and use `check_review.py` as a cross-check.

## Overall conclusion

The three Graph Mode reviews rank highest because they identify the critical contradictions B and C more reliably and contain no claims proven false. The difference is due to coverage, calibration, and evidence quality, not mode alone: among the graph reviews, calibration favors GPT while depth and line-level evidence favor Opus. Remaining weaknesses include severity inflation by Opus and Sonnet, the many warnings in Opus Graph, and missing line-level evidence in GPT Graph and Sonnet Graph.
