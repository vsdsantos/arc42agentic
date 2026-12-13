---
name: arc42-review-format
description: "Shared output formats and review modes for arc42 review agents, including section findings, conflict analysis, full reviews, and delta reviews."
---

# arc42 Review Format

This skill defines shared formats and modes for all arc42 review agents. It covers two agent types, each with its own format: **section review agents** and **conflict-analysis agents**.

## Review modes

### Section review modes

Each section agent supports two modes:

**Full mode (default)**<br>
If called without change-specific context, review all files in the section.

**Delta mode (branch review)**<br>
If the caller supplies changed files and/or diffs:
- Read the named changed files in full.
- Review only the changes against the criteria below.
- Read unchanged section files only when needed as context.
- Clearly mark each finding as change-related.

### Conflict-analysis modes

Each conflict agent supports two modes:

**Full mode (default)**<br>
If called without change-specific context, review the complete conflict dimension.

**Delta mode (branch review)**<br>
If the caller supplies changed files and/or diffs:
- Still read all relevant files in the participating sections; both sides of the relationship are needed.
- Focus on whether the changes introduce new conflicts or worsen existing ones.
- Report only conflicts caused or affected by the changes.
- Clearly mark each finding as change-related.

## Output formats

### Section review finding

For each deviation:

~~~markdown
### [Finding ID] Title

**Severity:** 🔴 Critical / 🟡 Recommendation / 🟢 Note
**File:** [path/to/file.md](path/to/file.md#L12) (line anchor)
**Criterion:** Arc42 criterion that is not met
**Quote:** “Verbatim text from the file”

**Finding:** Description of the problem

**Proposed change:**
> Concrete, directly reusable text to insert or change.
~~~

### Conflict-analysis finding

Each conflict agent first provides its agent-specific overview matrix (e.g. mapping matrix or interface comparison), then findings in this format:

~~~markdown
### [PREFIX-nn] Title

**Conflict type:** K1/K2/K3/...
**Severity:** 🔴 Critical / 🟡 Warning / 🟢 Note
**Affected files:**
- `file1.md` — relevant statement
- `file2.md` — conflicting statement

**Description:** Explain the specific conflict.

**Proposed resolution:** Concrete way to resolve the conflict.
~~~

Each conflict agent defines its own prefix (e.g. KQS, KKB, KRC, KSE, KSV, KKE, KRQ).

## Shared rules

- For every finding, propose a **concrete, directly applicable change**.
- Use the documentation's language in proposed changes.
- Finding IDs must be unique and sequential.

### Calibrate severity

- 🔴 **Critical:** Only when two documented statements demonstrably contradict each other, or a documented guarantee is proven false. Support both with verbatim quotes.
- 🟡 **Recommendation/warning:** Missing or unclear information without a contradiction (e.g. missing measurement conditions or rationale).
- 🟢 **Note:** Optional improvement or unverified concern.
- A missing graph node or edge is not evidence that documentation is missing; check the source when in doubt.
- Request new ADRs, risks, or scenarios only when the documentation contains a decision, risk, or commitment that is missing from those sections. A concept may include rules and their rationale.

### Evidence and proposals

- Every finding includes a **verbatim quote** and, where possible, a line anchor (`#L<n>`). Mark omissions in shortened quotes with `[…]`; do not put paraphrases in quotation marks.
- Do not invent values, thresholds, owners, or dates. If a decision is missing, use `TODO` or explicitly label a value as a proposal for discussion.
- Link findings caused by the same issue (“See also …”) and identify the shared cause in the summary.
- Validate completed reports with `python3 <skill-directory>/scripts/check_review.py <report.md> --doc <documentation-path>` (totals, IDs, links, line anchors, and quotes).

## Related skill

- **`arc42-doc-layout`** detects documentation layouts and defines delegation. Orchestrators must load it so section agents receive correct paths or inline content.
