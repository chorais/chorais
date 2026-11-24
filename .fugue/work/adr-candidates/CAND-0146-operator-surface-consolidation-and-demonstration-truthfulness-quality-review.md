# CAND-0146 — Quality Review Sidecar

**Candidate reviewed:** `CAND-0146-operator-surface-consolidation-and-demonstration-truthfulness.md`
(revision D1, architect re-draft, 2026-11-23)
**Inputs consumed (by reference):**
- Candidate ADR: `.fugue/work/adr-candidates/CAND-0146-operator-surface-consolidation-and-demonstration-truthfulness.md`
- Architecture Analysis Package: `.fugue/work/adr-candidates/CAND-0146-operator-surface-consolidation-analysis-package.md`
- Supporting: prior draft r1 (`CAND-0146-operator-surface-consolidation-into-sutarti-draft-r1.md`),
  ADR-0081 (`docs/adr/0081-cli-boundary-split.md`), authority determinations AD-DA-01/02/03
  (`.fugue/history/DEMO-ALIGNMENT/`)
**Reviewed:** 2026-11-23 · adr-quality (AS-T1-D3)

---

## Criterion Scores

### Q-01 Problem Clarity — 5
Problem precise, bounded, and demonstrably important (§3, §4): two operator surfaces with
divergent security postures, fabricated mounted values, fragmented security estate, and a
recorded boundary that no longer matches recorded practice. Failure indicators absent.

### Q-02 Context Sufficiency — 5
§3 provides ports, LOC figures, auth posture, endpoint specifics, the ADR-0081 tension, and the
security-fragmentation inventory inline. A maintainer without oral knowledge can reconstruct why
the decision was needed. Detailed locators live in the referenced analysis sidecar without
leaving gaps in the argument.

### Q-03 Alternatives Assessment — 5
Three genuine options (§6) plus four rejected alternatives (§11), including a distinct
deletion-only migration alternative. No strawmen: each rejection names a concrete consequence
that made it unacceptable.

### Q-04 Decision Justification — 4
The reasoning chain drivers → options → decision → consequences is followable and
evidence-backed. Reduction: D1 and D2 are stated as adopted direction with their rationale
distributed across §5 and §9 rather than argued per-decision (§7 D1/D2). A reader can follow the
chain but must assemble part of it themselves. Improvement path: add a one-line rationale under
D1/D2 explicitly cross-referencing the governing drivers.

### Q-05 Consequence Awareness — 5
§9 carries positive, negative/cost, and trade-off classes (including session-state and
behaviour-change costs); §10 carries five named risks with mitigations. No benefits-only bias.

### Q-06 Architectural Soundness — 5
The decision set directly resolves the stated problem: D1 collapses the dual-origin problem;
D4/D5/D6 make truthfulness enforceable rather than aspirational; D7 constrains the migration so
the cure cannot destroy capability; D8/D9 make the single origin governable. An experienced
architect would accept the fit.

### Q-07 Evidence Quality — 4
Key claims are specific and verifiable (ports, LOC counts, endpoint paths, call-site count) and
the classified evidence set (E-1/E-2/E-3 taxonomy with file:line locators) lives in the analysis
sidecar referenced in provenance. Reduction: the ADR body does not carry per-claim evidence
tags, so a reader must consult the sidecar to verify individual claims. Improvement path: tag
the load-bearing claims (§3 LOC figures, §10 certification-evidence risk) to sidecar row
identifiers.

### Q-08 Future Maintainability — 4
Sections 10, 13, and 14 give explicit revisit guidance (route inventory, session store
trigger, promotion conditions). Reduction: two terms are mildly opaque without the sidecar —
"governed execution path" (§7 D1) and "recorded demonstration posture" (§3). Improvement path:
define each in one clause at first use, or simplify to plain architectural language.

### Q-09 Traceability — 4
Traceable end-to-end: provenance cites the analysis package, prior draft (r1), ADR-0081, and the
authority determinations; the decision history (r1 → D1) is preserved and labelled. Reduction:
traceability from individual decision statements back to specific evidence rows is implicit
rather than itemised. Improvement path: as Q-07.

### Q-10 Governance Independence — 4
The architectural argument (problem, options, decisions D1–D9, consequences, risks,
alternatives) stands entirely without Fugue; §14 explicitly labels the programme linkage as
provenance metadata. Reduction: VR-7 and the promotion conditions reference a programme closure
process that would not exist without the governance framework — acceptable, since these are
validation gates rather than the argument, but recorded for honesty. Improvement path: none
required; retained as a known, bounded dependency.

## Total Score: 45 / 50 → **PASS — Strong ADR** (band 40–50)

The score is diagnostic; band applied exactly per AS-T1-D3 §18.

## Strength Assessment

- The truthfulness machinery is the standout: D4's mounting categories make "no fabricated
  value" decidable per mounted value, and D5's authority-flow direction (runtime → evidence →
  presentation, never reverse) is a testable architectural invariant, not a slogan.
- The decision set is internally complete: origin (D1), presentation (D2), retirement
  (D3), truthfulness (D4–D6), migration safety (D7), and governability (D8–D9) — no decision
  depends on an unstated companion decision.
- Additive migration (D7) plus the route-inventory follow-on (§13) closes the main way this
  kind of consolidation silently loses capability.

## Evidence Assessment

Classification coverage is strong in the analysis package (E-1 code evidence with locators,
E-2 governance artefacts, E-3 programme records); the ADR's inline claims are specific enough
to verify against it. No speculation-as-fact found. Unsupported claims found: none. The single
gap is the absent per-claim tagging in the body (Q-07/Q-09 reduction).

## Risk Assessment

The ADR's risk coverage is honest (security regression, certification-evidence integrity,
capability loss, demonstration breakage, single-worker sessions). Under-weighted: none
material. One watch item outside the ADR's scope but adjacent to it: the analysis package's
RBAC signature drift (~117 call sites) is a port-time execution risk the ADR correctly prices
as migration cost rather than a risk — appropriate, since it is deterministic work rather than
uncertainty.

## Missing Alternatives Assessment

No missing credible options identified. The four rejected alternatives include the two most
plausible counter-candidates (proxy-front consolidation; reverse consolidation). A fifth —
retiring both surfaces and building a third origin — was considered and omitted correctly: it
fails the reuse-before-rebuild driver and no analysis supported it.

## Reproducibility Assessment (DR-01)

**PASS.** A competent architect working only from this ADR plus the referenced analysis package
would reconstruct the same decision: the problem is bounded, the option space is genuinely
explored, the drivers are stated, and each decision follows from them. No oral knowledge is
required; the recorded-practice context (ALPHA-02 session log) is cited by reference and its
conclusion is restated inline in §3.

## Anti-Pattern Register

| # | Anti-Pattern | Finding |
|---|---|---|
| AP-01 | Solution Looking For Problem | Not found — bounded problem in §3/§4 precedes the decision |
| AP-02 | Single Option ADR | Not found — §6 (3 options) + §11 (4 rejections) |
| AP-03 | No Trade-Off Analysis | Not found — §9 trade-offs explicit |
| AP-04 | Benefits Only | Not found — costs, risks, trade-offs all present |
| AP-05 | Appeal To Authority | Not found — authority notes (§14) record authorisation status, not decision justification; checked specifically because the decision core arrived as an architect directive |
| AP-06 | Architectural Vagueness | Not found — D1–D9 are actionable; D4's categories are decidable |
| AP-07 | No Consequence Analysis | Not found — §9/§10 |
| AP-08 | Missing Evidence | Not found — claims specific; classified set in sidecar |
| AP-09 | No Revisit Guidance | Not found — §13 + §14 promotion conditions |
| AP-10 | Governance As Justification | Not found — governance references confined to provenance and labelled gates; the argument is architectural |

## Improvement Recommendations

| # | Location | Reason | Improvement path |
|---|---|---|---|
| 1 | §7 D1, D2 | Rationale distributed rather than per-decision (Q-04) | One-line rationale under each, cross-referencing §5 drivers |
| 2 | §3, §7, §10 | Per-claim evidence tags absent; sidecar consultation needed to verify (Q-07, Q-09) | Tag load-bearing claims to analysis-package row identifiers |
| 3 | §7 D1 ("governed execution path"), §3 ("recorded demonstration posture") | Two terms mildly opaque without sidecar (Q-08) | Define in one clause at first use or simplify |
| 4 | §14 | Programme-process references in gates (Q-10) | None required — recorded as a bounded, labelled dependency |

None of these recommendations blocks use of the candidate; all are refinements.

## Determination

**PASS — Strong ADR (45/50).** DR-01 PASS. No anti-patterns. The candidate is fit for
ratification consideration by external authority; readiness determination remains deferred to
evidence time (per authority, 2026-11-23).

---

*End of quality review. This sidecar evaluates; it neither accepts nor modifies the candidate.*
