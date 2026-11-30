# ECOS-F:9:5 — D-4: State Progression Realisation

> Work unit: ECOS-F:9:5 — Lifecycle Machinery and Integration
> Realisation. Commission: AUTHORITY-ECOS-F-9-5-COMMISSION-01
> (EFFECTUAL UPON ISSUE, received verbatim 2026-11-27, filed
> unmodified in this directory). Deliverable D-4 — **the principal
> implementation target for M7-8** (Governed and Auditable Lifecycle
> Progression). Executor: Fugue agent · 2026-11-27. REALISATION
> CANDIDATE grade — PROPOSED, not ratified, binding nothing until
> Authority review.

## 1. Scope of realisation

Implements the governing state-progression specification adopted by
AUTHORITY-ECOS-F-9-3-REVIEW-01 (AD-4): **SPR-9-1 .. SPR-9-6** —
progression paths terminate only in:

- Record Outcome
- Re-Evaluation Outcome
- Governance Act

and no progression path permits unsupervised determination.

## 2. Progression audit (`internal/lifecycle/progression.go`)

`AuditProgression(leafID) (ProgressionAudit, error)` walks the
appended record chain from a leaf back through provenance and
classifies each element into a canonical stage
(`progressionStage`). The **five canonical stages**:

```
STIMULUS-RECORD → REVIEW-INSTANCE → REVIEW-TRANSITION:EVALUATED
                → ROUTING-RESULT → REVIEW-TRANSITION:CLOSED
```

CLI transcript: `AUDIT: chain 7 record(s); stages [STIMULUS-RECORD
REVIEW-INSTANCE REVIEW-TRANSITION:EVALUATED ROUTING-RESULT
REVIEW-TRANSITION:CLOSED]; complete=true monotonic=true`.

The audit reports:

- **complete** — every chain element classified; no unclassifiable
  record; the chain terminates in an accepted terminal element.
- **monotonic** — states and sequences never decrease along the
  chain (SPR-9-4).

## 3. Governing decisions realised (CR-9 cross-references)

| Decision | Realisation |
|---|---|
| **Closed kind-consistency mapping** | `kinds.go` `checkKindConsistency`: each record kind maps to exactly one lifecycle state. ROUTING-RESULT records and their routed transitions both carry `StateRouted` — a strict-advance requirement would fail on this legitimate pair, so monotonicity is realised as **non-decreasing** (ΔR-14). |
| **Monotonic states** | `stateOrder` defines the closed state order; `assertMonotonic` (review) and the audit both enforce it. |
| **Monotonic sequences** | `seqNext` (`kinds.go`) — sequence tokens advance monotonically; regression is a typed failure. |
| **Governed** | Every stage is an appended record produced by the surfaces of D-1..D-3; no stage self-authorises an effect. |
| **Auditable** | The chain is derivable purely from the persisted estate via CR-5 AppendOnlyLineage (T-INT-4); the audit consumes no out-of-band state. |

## 4. M7-8 posture

M7-8 requires "lifecycle progression is governed and auditable". At
:9:5 grade this is **materially supported**:

- Governed: progression occurs only through the record-producing
  surfaces; governance acts remain outside the machinery (D-3
  finding F-9-5-D3-1).
- Auditable: AuditProgression reconstructs and verifies any
  progression chain from the estate alone.

**M7-8 is not certified here** — certification belongs to :9:6 and
independent validation to :9:V-01 (M7-10). This deliverable provides
the implementation evidence for those stages.

## 5. Test anchors

- **T-PROG-1** Lifecycle progression corpus — demonstrates M7-8
  governed and auditable progression (`TestProgOneProgressionCorpus`).
- **T-PROG-2** Deterministic progression corpus — equivalent
  lifecycle inputs produce equivalent progression outcomes
  (`TestProgTwoDeterministicProgression`).
- **T-GOLD-3** Progression golden corpus — valid progression
  sequences (`TestGoldThreeProgressionGolden`).
- **T-DARK-5** Boundary violation corpus — SR-1..SR-7 / BX-9
  violations fail (`TestDarkFiveBoundaryViolation`).

## 6. Findings

**F-9-5-D4-1 — Non-decreasing monotonicity is the correct formal
reading of SPR-9-4.** The closed kind-consistency mapping (ROUTING-RESULT
record + routed transition → both StateRouted) makes strict advance
unachievable for a legitimate chain shape; non-decreasing order
preserves the anti-regression intent without excluding the canonical
chain. Flagged in the CR-9 register (ΔR-14) as an implementation
adaptation for authority review — no specification text modified.

*End of D-4.*
