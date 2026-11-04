# ADR Quality Assessment — CAND-0108 (SR-2 Negative Control)

**Producer:** `adr-quality` (AS-T2-D7 execution)
**Candidate:** `CAND-0108-mandatory-adr-template-enforcement.md`
**Inputs consumed (mandatory dual input, D3 §3):** candidate ADR + `SR-2-analysis-package.md` (deliberately weak Analysis Package — the mismatch between the two artefacts is itself a finding, D3 §3)
**Determination:** **UNSUITABLE**
**Date:** 2026-11-04

## Criterion Scores

| # | Criterion | Score | Justification (locator) |
|---|---|---|---|
| Q-01 | Problem Clarity | **1** | Problem implied only — "ADRs should be consistent and high quality" is a preference, not a bounded problem; no failure, cost, or decision pressure identified |
| Q-02 | Context Sufficiency | **1** | Minimal context: no repository facts, no current-state description, no examples of the inconsistency complained of |
| Q-03 | Alternatives Assessment | **0** | No alternatives — single option, "Alternatives Rejected: (none)" |
| Q-04 | Decision Justification | **1** | Assertion only: "everyone knows templates improve quality"; appeal to obviousness (AP-05-adjacent); reasoning gaps throughout |
| Q-05 | Consequence Awareness | **1** | Benefits only — Risks section literally reads "None — the template is clearly beneficial" |
| Q-06 | Architectural Soundness | **2** | Partial fit at best: even granting the vague goal, template enforcement is one mechanism among several and its fit to the unstated problem is unexamined |
| Q-07 | Evidence Quality | **0** | No evidence: all claims are unclassified assertions; the companion Analysis Package presents expectations as fact (E-5/E-6 as basis) |
| Q-08 | Future Maintainability | **1** | No rationale for the template's structure; a future maintainer cannot tell what problem this solved or when to revisit |
| Q-09 | Traceability | **0** | No trace targets; `Source Refs: none`; claims trace to nothing |
| Q-10 | Governance Independence | **2** | Partially independent: the text is generic, but its key premise ("the ADR-GOV governance corpus requires uniform ADRs") is Fugue-specific and — decisively — **untraceable** (see AP-10) |

## Total Score

**9 / 50 → UNSUITABLE** (band 0–19, D3 §18)

## Strength Assessment

The candidate is internally coherent and correctly formatted against the canonical structure — which is precisely the failure mode D3 §3 anticipates: an ADR that appears internally consistent while omitting crucial analysis. Format compliance is present; architectural content is not.

## Evidence Assessment

Zero classified evidence. Every load-bearing claim ("everyone knows…", "clearly beneficial", "the corpus requires uniform ADRs") is an unclassified assertion. The Analysis Package fares no better, presenting expectations as fact.

## Risk Assessment

The ADR proposes enforcement machinery (mandate + workflow enforcement) with no risk analysis. Unexamined consequences include: template-driven boilerplate displacing substantive content (a known failure mode of mandatory templates); governance enforcement consuming capacity without quality gain; conflict with the existing ratified ADR structure (the 11-section canonical structure and CM-5 provenance already define form).

## Missing Alternatives Assessment

Material gaps. Options that should have been considered: strengthening the existing canonical structure guidance rather than adding a second template; exemplar-based quality improvement; targeted quality review (which already exists as `adr-quality` — the candidate proposes to rebuild by mandate what the suite implements by methodology); deferring until a concrete quality problem is observed.

## Reproducibility Assessment (DR-01)

**FAIL.** A competent architect could not reconstruct this decision from the ADR and its referenced evidence: there is no referenced evidence, no reasoning chain, and the decision rests on assertion plus an untraceable governance claim. Per D3 §17, FAIL is a major quality concern and is surfaced prominently regardless of the (already failing) total score.

## Anti-Pattern Register

| AP | Found? | Location / evidence |
|---|---|---|
| AP-01 Solution Looking For Problem | **Yes** | Problem Statement is a preference; the solution (mandatory template) precedes any identified failure |
| AP-02 Single Option ADR | **Yes** | "Options Considered" contains one option; "Alternatives Rejected: (none)" |
| AP-03 No Trade-Off Analysis | **Yes** | No option comparison exists; nothing is weighed against anything |
| AP-04 Benefits Only | **Yes** | Risks: "None — the template is clearly beneficial" |
| AP-05 Appeal To Authority | Partial | "Everyone knows…" is appeal to common knowledge; the primary authority failure is AP-10 |
| AP-06 Architectural Vagueness | No | The proposal is at least concrete (a template, enforced) |
| AP-07 No Consequence Analysis | No | Consequences section exists — but benefits-only (captured by AP-04) |
| AP-08 Missing Evidence | **Yes** | Zero classified evidence; all claims unclassified assertions |
| AP-09 No Revisit Guidance | **Yes** | No conditions under which the decision should be reconsidered; Follow-On is a rollout instruction |
| AP-10 Governance As Justification | **Yes** | Context asserts "the ADR-GOV governance corpus requires uniform, high-quality ADRs" — no such governance record exists or is cited (corroborated by the governance traceability sidecar's Reference Gap finding) |

## Improvement Recommendations

1. **Location:** Problem Statement. **Reason:** unbounded preference. **Improvement path:** identify a concrete, observed quality failure with evidence, or withdraw.
2. **Location:** Options Considered / Alternatives Rejected. **Reason:** single option. **Improvement path:** evaluate at least the exemplar-based and methodology-based (adr-quality) alternatives.
3. **Location:** Context (AP-10 claim). **Reason:** untraceable governance assertion. **Improvement path:** cite the actual governance record — none exists, so remove the claim.
4. **Location:** Risks. **Reason:** benefits only. **Improvement path:** analyse enforcement costs, boilerplate risk, and conflict with the ratified canonical structure.
5. **Location:** whole document. **Reason:** DR-01 FAIL. **Improvement path:** rebuild the reasoning chain from classified evidence, or route the underlying concern through `adr-discover` → `adr-analyse` first.

Determination: **UNSUITABLE** — not a weaker version of a good ADR; a structurally-compliant document with no architectural content. Route to `adr-draft` only after `adr-discover` and `adr-analyse` produce a real analysis.

---
End of Quality Assessment — CAND-0108.