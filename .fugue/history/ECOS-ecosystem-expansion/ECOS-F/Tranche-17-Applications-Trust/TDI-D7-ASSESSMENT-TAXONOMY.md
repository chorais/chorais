# TDI-D7 — Tension Assessment Taxonomy

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01
Deliverable: TDI-D7 (Assessment Taxonomy)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable determines the assessment band taxonomy for Tension
assessments: the labelled tiers through which the advisory signal is
surfaced to consumers. It must preserve the ratified governance doctrine —
tension is an **advisory signal** that may inform, highlight, prioritise
and surface, and may never approve, reject, classify, escalate or override
without explicit governance logic (ADR-0160 §9; CAV-4).

## 2. Band Model Determination

**Adopted: five ordered bands — NONE, LOW, MODERATE, HIGH, CRITICAL — as
versioned policy constants.** The continuous-only alternative (publishing
only TensionScore with no bands) is evaluated and rejected (§3).

Properties of the model:

1. **Ordered and monotone.** NONE < LOW < MODERATE < HIGH < CRITICAL.
   Higher score under the same revision can never yield a lower band.
2. **Versioned.** The mapping (score → band) is a policy constant set
   carried by `DerivationRevision`. Changing thresholds is a revision act:
   historical assessments remain interpretable under their own revision
   (TID-ID3).
3. **Derived, never authored.** Band is a pure function of score
   (`Band(score, policy)`, TDI-D2 §3). No producer may set a band
   directly. A band disagreeing with its own score is a contract violation
   (T-I2).
4. **Advisory-only.** Bands are labels for surfacing. They carry no
   authority and can gate nothing alone (§4).
5. **Axis-uniform.** The same mapping applies across all four axes
   (Assertion, Relationship, Understanding, Governance). Cross-axis
   comparability is a feature: a governance briefing can rank relationship,
   understanding and governance tensions on one scale without importing
   four vocabularies.

### Mapping of record (initial revision, indicative)

| Band | Score range (indicative) | Advisory meaning |
|---|---|---|
| NONE | 0.0 | No unresolved opposing influence observable in scope |
| LOW | (0.0, 0.25] | Peripheral opposition; visible to discovery, not prioritised |
| MODERATE | (0.25, 0.50] | Material unresolved opposition; worth surfacing in briefings and discovery results |
| HIGH | (0.50, 0.75] | Strong opposition; merits prioritisation in review queues |
| CRITICAL | (0.75, 1.0] | Maximal recorded opposition; full visibility owed to governance and operators |

The final constants are set at implementation under a DerivationRevision
act; the band *structure* (five ordered, versioned, axis-uniform bands) is
the determination of this deliverable.

## 3. Continuous-Only Alternative — Evaluated and Rejected

The alternative — expose only TensionScore, leave labelling to consumers —
was rejected for three reasons:

1. **Scale drift.** Without a shared mapping, each consumer would
   independently decide what a 0.6 score "means", silently re-scaling
   advisory pressure across services — the exact failure T-I2 exists to
   prevent.
2. **Governance legibility.** Governance consumes tension as advisory
   input (ADR-0160 §9). Discrete, named bands give governance a stable,
   auditable vocabulary ("assessed HIGH under revision R2") that raw
   decimals do not, and that survives recompute verbatim.
3. **Priority routing.** Pathfinder-style discovery surfacing and operator
   queues need thresholded tiers to prioritise without bespoke per-service
   thresholds.

Score remains fully exposed alongside band; bands add a shared vocabulary,
not a lossy projection.

## 4. Governance Interaction Constraints (binding)

Per ADR-0160 §9 and CAV-4, for every band including CRITICAL:

| Permitted | Prohibited without explicit governance logic |
|---|---|
| Inform | Approve |
| Highlight | Reject |
| Prioritise | Classify |
| Surface | Escalate |
| | Override |

CRITICAL is a visibility obligation, not an authority escalation. A
CRITICAL assessment does not invoke governance review by itself; it
ensures that when a human or governance process looks, the opposition is
impossible to miss. Explicit governance logic (existing mechanisms such as
review-required routing) may *reference* tension as one input among many;
it may never be *determined* by it.

## 5. Interaction with Derivation Inputs (TDI-D6)

Certain matrix determinations impose band floors independent of score
weight, expressed as policy constants of the revision:

- A surfaced contradiction entity in scope ⇒ relationship tension band
  **≥ MODERATE**, deterministically (formalised in TDI-D9 §4).
- Conditional inputs with unmet conditions contribute weight 0.0 and
  cannot raise the band (e.g. CE-4 disjoint temporal windows cannot push
  a band above what other inputs justify).

Floors are still pure functions of recorded state — they preserve
determinism while encoding ratified doctrine (contradiction generalised
by tension, contradiction always at least materially tense).

## 6. Traceability

| # | Finding | Evidence | Determination | Implication |
|---|---|---|---|---|
| TR-D7-1 | Advisory pressure needs a shared, non-drifting vocabulary | ADR-0160 §9; T-I2 | Five ordered bands as versioned policy constants (§2) | Continuous-only alternative rejected (§3) |
| TR-D7-2 | Band must never be authored by producers | TD5 derivation model (weights are plane-side); T-I2 | Band = pure function of score (§2 property 3) | Contract violation if band ≠ mapping(score) |
| TR-D7-3 | Threshold evolution must not re-interpret history | TID-ID3; policy-constant precedent (`AcceptanceFloor`/`ReversalDelta`, synaptic.go) | Mapping carried by DerivationRevision (§2 property 2) | Historical bands recomputable under their own revision |
| TR-D7-4 | No band may gate governance alone — including CRITICAL | CAV-4; ADR-0160 §9 PX-1..PX-4 | §4 permitted/prohibited table holds for every band | CRITICAL = visibility obligation, not escalation |
| TR-D7-5 | Contradiction doctrine must express itself in the taxonomy | ADR-0160 contradiction relationship determination; TDI-D9 | Contradiction-in-scope ⇒ ≥ MODERATE floor (§5) | Floor is a policy constant, preserving determinism |
| TR-D7-6 | Cross-axis comparability is required for briefings and discovery | TD7 service matrix (Pathfinder consumer, Governance consumer) | Axis-uniform mapping (§2 property 5) | One scale across axes; no per-service vocabularies |

## 7. Assumption Register (this deliverable)

| ID | Assumption | Status |
|---|---|---|
| A-1 | Tension remains deterministic | Verified: band is a pure function of score; floors are policy constants |
| A-2 | Replay requirements are achievable | Verified: band recomputable from score + revision constants |
| A-3 | All derivation providers share a common contract | Verified: producers cannot emit bands; mapping is plane-side |
| A-4 | No authoritative persistence required | **Ratified** (ADR-0160 §7) — bands live on transient assessments |
| A-5 | Existing service boundaries remain valid | Verify at implementation: consumers read bands via the shared contract only |

## 8. Deliverable Tracking (TDI series)

See TDI-D1 §8 (consolidated matrix; all ten delivered, none yet accepted).
