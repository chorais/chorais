# TDI-D6 — Tension Derivation Matrix

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01
Deliverable: TDI-D6 (Derivation Matrix)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable adjudicates the eight authorised candidate derivation
inputs (TDI-6) as **Valid / Conditional / Rejected**, using the ratified
definition (ADR-0160 §2), the TD5 derivation model, and the operational
evidence of the I05 battery (CE-1..CE-8). The matrix binds the provider
contract: a Rejected input cannot enter any TensionSignal (TDI-D3 §3).

The governing distinction comes from the ratified definition: tension is
**unresolved opposing influence between records of record**. An input is
Valid where it evidences unresolved opposition; Conditional where it does
so only under stated conditions; Rejected where it evidences certainty,
absence, or an adjudicated (i.e. resolved) state.

## 2. Matrix of Record

| # | Derivation input | Verdict | Conditions | Evidence |
|---|---|---|---|---|
| 1 | **Contradiction** (surfaced contradiction entities, opposing assertions in graph) | **Valid** | None — a surfaced contradiction is by definition unresolved opposing influence | I05 CE-2 (competing trusted sources, both retained, conflict exposed); I05 CE-5 (supports vs contradicts between identical entities); contradiction entities are first-class artefacts (promote.go:158; ADR-0118 D-6 lineage) |
| 2 | **Support/Opposition Balance** (multiple supporting vs opposing records in one scope) | **Valid** | Requires ≥ 2 records with opposing sides in the same scope; balance alone (all-support or all-oppose) is certainty, not tension | TD1 sufficient conditions; TD5 §3 derivation matrix; SG findings: relationship influence operates through type/direction/acceptance-state (D04-I6 determination 8) |
| 3 | **Confidence Reversal** (new evidence reverses prior confidence beyond reversal threshold) | **Valid** | Delta must cross the versioned reversal threshold; below-threshold movement is ordinary revision, not opposition | I05 CE-3 (0.92 → 0.12, delta 0.80 escalated to governance review, history preserved); `ReversalDelta` policy constant (synaptic.go:86; graph.go:133) |
| 4 | **Provenance Divergence** (identical relationship, divergent provenance chains) | **Valid** | Chains must be retained in record (no collapse); divergence alone with corroborated content may lower band — condition: chain divergence without content divergence is MODERATE-band ceiling | I05 CE-7 (ALPHA/BETA provenance conflict retained); CE-1 (conflicting evidence sets, disagreement recorded) |
| 5 | **Governance Churn** (repeated review/escalation of the same subject) | **Conditional** | Valid as tension only while review outcomes remain unsettled (subject repeatedly re-entering review without adjudication); once adjudicated, opposition is resolved and the input expires | TD1: governance review status is not itself tension (non-characteristics); TD4: ADR-0160 §3 distinguishes review from tension; TI-1..TI-4 governance interactions |
| 6 | **Understanding Divergence** (competing candidate digests over one formation scope) | **Valid** | Divergence-of-record only (digest comparison over formed understandings); engram candidates are never directly consumed (DESIGN-04 D-6) | I05 influence legs (candidate digests `0a645d04…` vs `d3a46e3d…` under changed declared inputs); `Formulate`/`replay.go` digest discipline (synthesis.go:164) |
| 7 | **Revision Instability** (frequent revision chains on the same subject) | **Conditional** | Revision *frequency* alone is maintenance activity, not opposition; valid only when revisions alternate in a property that would otherwise generate tension (e.g. alternating confidence directions, alternating classification) | Relationships are never silently overwritten — revisions retain provenance (R1→R2→R3, I05 §6); TD5: revision history Conditional |
| 8 | **Temporal Instability** (conflicting temporal characterisations) | **Conditional** | Valid only when temporal windows **overlap**; disjoint windows are distinct temporal facts, not unresolved opposition (they are recordable as temporal distinction without tension) | I05 CE-4 (2023 depends_on vs 2026 independent_of → TemporalDistinct, escalation NOT triggered — disjoint windows are not logical contradiction) |

### Rejected-without-condition inputs (none)

No authorised candidate is rejected outright. However, the following
**non-authorised inputs are affirmatively rejected** and cannot enter a
signal:

| Non-authorised input | Rejection basis |
|---|---|
| Exact duplicate volume | Duplicates are reconciled, not opposed — I05 batch leg reconciled 1,198 duplicates through `ExactDuplicateDelta` (graph.go:129) without contradiction; volume is certainty about sameness |
| Low confidence alone | Uncertainty alone is insufficient to establish tension (ADR-0160 §3: distinction from uncertainty) |
| Incompleteness / missing records | Incompleteness is not tension (ADR-0160 §3) |
| Lens / MPV / conditioning state | C-4 protection; provider-LLM and conditioning surfaces are outside the primitive |
| Adjudicated outcomes (accepted/rejected relationship after governance) | A governance decision resolves opposition; resolved state is not unresolved influence (unless new opposing evidence arrives — then it is input 1 or 2 again) |

## 3. Weight Functions (design sketch)

Each Valid/Conditional input maps to a deterministic weight function over
recorded state, versioned by DerivationRevision. Indicative shapes (final
constants are an implementation-commission concern):

| Input | Indicative weight basis |
|---|---|
| Contradiction | Conflict type severity × evidence-set cardinality (Logical/Temporal/Source/Semantic/Classification as recorded on contradiction entities) |
| Support/Opposition Balance | Opposition share of declared records in scope, tempered by acceptance states |
| Confidence Reversal | Delta magnitude relative to `ReversalDelta` |
| Provenance Divergence | Chain divergence depth × corroboration damping |
| Governance Churn | Review re-entry count × unsettled-outcome indicator |
| Understanding Divergence | Digest divergence over formation scope (divergence-of-record measure) |
| Revision Instability | Alternation count of tension-generating properties across the revision chain |
| Temporal Instability (overlapping windows) | Overlap extent × characterisation distance |

Conditional inputs evaluate to weight `0.0` (contributor refused by the
builder) whenever their stated conditions are unmet — including CE-4-style
disjoint temporal windows and adjudicated governance subjects.

## 4. Axis Mapping

| Input | Axis (TD1 taxonomy) |
|---|---|
| Contradiction, Support/Opposition Balance, Confidence Reversal, Provenance Divergence, Revision Instability, Temporal Instability | Relationship (when sourced from relationship records) / Assertion (when sourced from assertion-stage objects) |
| Governance Churn | Governance |
| Understanding Divergence | Understanding |

An input may legitimately serve two axes (e.g. Confidence Reversal from an
assertion-stage submission is Assertion tension; from an accepted
relationship record it is Relationship tension). The axis is a property of
the contributor's record type, decided by the provider at emission — the
plane does not re-classify.

## 5. Traceability

| # | Finding | Evidence | Determination | Implication |
|---|---|---|---|---|
| TR-D6-1 | Surfaced contradictions are the strongest and simplest tension evidence | CE-2/CE-5; contradiction entities first-class (promote.go:158) | Input 1 Valid unconditionally | Surfaced contradiction implies ≥ MODERATE relationship tension (formalised in TDI-D9) |
| TR-D6-2 | Reversal beyond a versioned threshold is unresolved opposition | CE-3 (delta 0.80 → review, history preserved); `ReversalDelta` (graph.go:133) | Input 3 Valid above threshold | Below-threshold movement must not emit contributors |
| TR-D6-3 | Disjoint temporal windows are distinction, not opposition | CE-4 (TemporalDistinct — no escalation) | Input 8 Conditional on window overlap | Builder must refuse disjoint-window temporal contributors |
| TR-D6-4 | Provenance divergence without collapse is real opposition | CE-7 (ALPHA/BETA chains retained) | Input 4 Valid; chains retained in record | No provenance collapse in any derivation path |
| TR-D6-5 | Duplicates and low confidence are certainty/uncertainty, not tension | Batch leg 1,198 duplicates reconciled; ADR-0160 §3 uncertainty distinction | Rejected (non-authorised inputs table) | Duplicates and bare low confidence cannot enter signals |
| TR-D6-6 | Engram candidates must not feed derivation | DESIGN-04 D-6 (engram candidates never directly consumed) | Input 6 Conditional on divergence-of-record only | Understanding tension derives from formed understandings |
| TR-D6-7 | Adjudicated state is resolved state | ADR-0160 §3 (review ≠ tension); I05 governance outcomes | Governance Churn expires on adjudication; adjudicated outcomes rejected | Churn cannot outlive its unsettled condition |

## 6. Assumption Register (this deliverable)

| ID | Assumption | Status |
|---|---|---|
| A-1 | Tension remains deterministic | Verified: all weight bases are functions of recorded state + versioned constants |
| A-2 | Replay requirements are achievable | Verified: every weight input is a record digest or policy constant |
| A-3 | All derivation providers share a common contract | Verified: the matrix is enforced inside the shared builder (TDI-D3 §3) |
| A-4 | No authoritative persistence required | **Ratified** (ADR-0160 §7) |
| A-5 | Existing service boundaries remain valid | Verify at implementation: matrix enforcement must live in the tension plane, not in provider copies |

## 7. Deliverable Tracking (TDI series)

See TDI-D1 §8 (consolidated matrix; all ten delivered, none yet accepted).
