# CAND-0123 — Engram Model — ADR Quality Review

**Review Artefact:** CAND-0123-engram-model.md
**Review Method:** Established ECOS-F review framework — Q-01…Q-10 (0–5 each), DR-01, AP-01…AP-10
**Review Date:** 2026-11-11
**Reviewer Role:** Independent quality review (advisory); readiness determination excluded by commission
**Baseline Consumed:** ADR-0115, ADR-0116, ADR-0117, ADR-0118, ADR-0119, ADR-0120, ADR-0121 (all ratified)

---

# Scoring Summary

```text
Q-01   Problem Definition              5 / 5
Q-02   Evidence And Traceability       4 / 5
Q-03   Options Considered              5 / 5
Q-04   Rationale Quality               5 / 5
Q-05   Decision Clarity                5 / 5
Q-06   Consequences Completeness       5 / 5
Q-07   Risk Identification             5 / 5
Q-08   Alternatives Rejected           5 / 5
Q-09   Follow-On Discipline            5 / 5
Q-10   Governance Independence         5 / 5

TOTAL                             49 / 50

Result:   PASS
DR-01:    PASS
```

---

# Question Scores

## Q-01 — Problem Definition — 5/5

The Problem Statement poses the eight unratified questions verbatim from
the commission (what an Engram is, how it differs from Knowledge,
structure, lifecycle, governance, reproducibility, boundaries) and
grounds them in the ADR-0121 successor obligation. Decision Drivers
DD-1…DD-12 each trace to a ratified ADR, a register grade or a source
finding.

## Q-02 — Evidence And Traceability — 4/5

Every determination cites its source basis (F:5.x, F:4.13, F:1.9,
F:1.11, F:6 §13–15, ratified ADRs, register grades). The provenance
block cites all sources by reference only.

**Reason for 4/5:** the ADR's core semantic claims depend on reading
source documents by reference (`engram-model.md`, `perspective-model.md`
§F:4.13, `understanding-model.md`, `knowledge-ontology.md`). The ADR
quotes the load-bearing principles inline, but full verification of the
source-correction in Determination 5 and the F:5.7 composition claim
requires the primary sources. Consistent with the established series
precedent (CAND-0122 scored 4 on the same basis). Not ratification-
impacting; the inline quoting is sufficient for architectural review.

## Q-03 — Options Considered — 5/5

Six genuine options (OC-1…OC-6) spanning the real design space:
knowledge-artefact framing, derived-view framing, copy-holding framing,
relationship-subtype framing, minimal model, and the selected
responsibility-grade model. No strawmen; each option is architectural,
not editorial.

## Q-04 — Rationale Quality — 5/5

Every determination carries its reasoning chain: the rule, the source or
ratified basis, and the boundary consequence. The exactly-one-perspective
/ may-exist-without reconciliation in Determination 3 and the
reconstructability-conditional lens-provenance rule in Determination 4
are fully reasoned. Grades are recorded per determination, including the
two Provisional elevations with explicit elevation records.

## Q-05 — Decision Clarity — 5/5

Ten determinations, each with a single unambiguous ruling. The structure
table (Determination 5), lifecycle and preservation sets (Determination
6), and routing decisions (F5-OQ1 → CAND-0124; F5-OQ3/OQ4/OQ5 →
CAND-0126) are stated as decisions, not discussions.

## Q-06 — Consequences Completeness — 5/5

Benefits, Costs and Trade-offs are all present and substantive. Costs
include the widened responsibility surface and the referencing lookup
penalty acknowledged by the source; trade-offs include the earned-
reconstructability posture and the F5-OQ1 routing debt. No benefits-only
framing.

## Q-07 — Risk Identification — 5/5

Five risks (R-1…R-5) with concrete mitigations, each mapped to a
determination. R-3 (trust-metadata conflation) and R-4 (reconstruction
overclaim under probabilistic understanding) are genuine architectural
risks, not process risks.

## Q-08 — Alternatives Rejected — 5/5

Five alternatives (AR-1…AR-5), each distinct from the Options Considered
narrative, each rejected with a boundary-grounded reason citing ratified
ADRs or the commission's immutable constraints. AR-3 and AR-5 in
particular explain why rejection is structural rather than preferential.

## Q-09 — Follow-On Discipline — 5/5

Eight follow-on items with named owners for every routed concern. All
four dispositioned open questions (F5-OQ1, OQ3, OQ4, OQ5) appear with
their receiving successor; F5-OQ2 is recorded as resolved by
Determination 4. Deferred future concerns (F5-FC1…FC8, F4-OQ4, F4-FC4)
are carried forward without successor assumptions.

## Q-10 — Governance Independence — 5/5

The ADR reads as a standalone architectural document. No Fugue process
language appears as justification; the provenance block is metadata, not
argument. Removing all Fugue artefacts would not invalidate the
reasoning.

---

# DR-01 — Decision Reproducibility Test

```text
Test:   Can a competent architect, given this ADR and the ratified
        baseline alone, re-derive the same decisions?

Result: PASS
```

Verification of the load-bearing decisions:

```text
Engram identity as persistent
understanding trace, not knowledge
        → re-derivable from F:5.1/F:4.13/F:1.9
          plus ADR-0116/0117 constraints.

References-not-copies boundary
        → re-derivable from F:5.5 plus the
          ADR-0120 canonical-records principle.

Exactly-one-perspective when attributed,
may-exist-without
        → re-derivable from ADR-0121 D1 and
          F:4.13 Perspective Identity "None".

Version-recording obligations with
reconstructability-conditional lens
provenance
        → re-derivable from ADR-0121 reproducibility
          plus F:5.10 Full/Partial/Unavailable.

Trust-field correction (Fact Status →
Engram Acceptance State)
        → re-derivable from ADR-0117 plus the
          ADR-0118 Addendum-B correction precedent.

Evolution-as-understanding-event
        → re-derivable from F:5.2/F:5.7 and the
          Evolved-From replacement rationale.

Routing of F5-OQ1/OQ3/OQ4/OQ5
        → re-derivable from the commission's
          non-goals (understanding execution →
          CAND-0124; governance workflow →
          CAND-0126).
```

No decision requires information outside the ADR and the ratified
corpus.

---

# Anti-Pattern Register — AP-01 … AP-10

```text
AP-01   Solution In Search Of A Problem     Clean
AP-02   Single-Option ADR                   Clean
AP-03   Scope Creep                         Clean
AP-04   Benefits-Only Consequences          Clean
AP-05   Governance Coupling                 Clean
AP-06   Placeholder Sections                Clean
AP-07   Strawman Alternatives               Clean
AP-08   Silent Semantic Resolution          Clean
AP-09   Boundary Leakage                    Clean
AP-10   Provenance As Argument              Clean
```

Notes on the highest-risk checks:

- **AP-08 (Silent Semantic Resolution):** all four open questions are
  explicitly dispositioned — F5-OQ2 resolved with rationale, F5-OQ1/OQ3/
  OQ4/OQ5 routed with named owners. No Open question is silently closed.
- **AP-09 (Boundary Leakage):** the ADR does not define understanding
  execution, governance workflow, discovery behaviour, persistence
  mechanics, or storage technology. The Non-Goals section is explicit
  and matches the commission verbatim, including the carried-forward
  ADR-0121 deferrals (F4-OQ4, F4-FC4).
- **AP-03 (Scope Creep):** the trust-field correction and the
  Materialised terminology note are source corrections and
  clarifications, not new semantics; both are marked load-bearing with
  their precedents cited.

---

# Findings

## F-1 — Minor — Terminology Overlap: "Materialised"

```text
Location:     Determination 6 (lifecycle states and preservation modes)
Reason:       "Materialised" appears both as a lifecycle state and as a
              Materialisation classification value. Without
              clarification, a successor could conflate the lifecycle
              position with the persistence-behaviour classification,
              or treat materialised forms as authoritative.
Improvement   Add a load-bearing terminology note distinguishing the
Path:         lifecycle state from the persistence classification and
              reasserting ADR-0120 non-authoritativeness for the
              classification.
```

**Status: REMEDIATED DURING AUTHORING.** The clarifying note was added
to Determination 6 by the author before review closure and was verified
present in the candidate at close. No outstanding remediation remains.

## Observations (Non-Findings)

```text
O-1   F5-OQ1 routing to CAND-0124 is the single
      known open dependency carried into the
      successor wave. Recorded in Follow-On F-1
      and Risks R-1. Successor-facing guidance
      only; not ratification-blocking.

O-2   The preservation mode set and lifecycle
      state set are elevated from Provisional
      register grades with the elevation recorded
      (Determination 6, Risks R-5). Successors
      may request formal amendment rather than
      assume the sets are exhaustively final.

O-3   Engram-level relationship abstraction
      (F:1.8/F:1.10) is correctly consumed as a
      consequence rather than redefined; Synaptic
      ownership under ADR-0118 is preserved.
```

---

# Readiness Recommendation

```text
Quality Result:            49 / 50 — PASS
DR-01:                     PASS
Critical Findings:         None
Major Findings:            None
Minor Findings:            One — remediated during authoring
Outstanding Remediation:   None

Recommendation:            READY

The candidate is structurally complete and suitable for the next
established ECOS-F process stage. Per the authoring commission, no
readiness determination is performed under this commission; that
determination awaits its own commission.
```
