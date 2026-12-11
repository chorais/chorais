# TDI-D9 — Contradiction Integration Report

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01
Deliverable: TDI-D9 (Contradiction Integration)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable determines the interaction between **Contradiction** and
**Tension**. The ratified doctrine is explicit and protected (CAV-6):
*Contradiction remains the authoritative conflict artefact; the
investigation shall not merge contradiction and tension.* The accepted
distinction (ADR-TENSION-001 §3, ratified): tension generalises what
contradiction specialises — all contradictions may possess tension; not
all tension requires contradiction.

## 2. The Two Constructs

| Property | Contradiction | Tension |
|---|---|---|
| Ontology | Authoritative conflict artefact — a record of record (persisted via `persistContradictionEntities`, promote.go:158; typed relationships lineage per ADR-0118 D-6) | Derived, recreatable analytical signal — not a record of record (ADR-0160 §7) |
| Existence | Explicit conflicting state, declared and persisted | Measured unresolved opposing influence, derivable at any time |
| Creation | Governance-promotion pipeline (relate → classify → promote) | Derivation surfaces reading recorded state |
| Mutability | Created, resolved, escalated by governance — never by tension | Never created, modified or deleted by anything; it is recomputed |
| Consumption | Governance (admissibility decisions); Synthesis (contradiction available to understanding, never hidden — SYNP4-T3) | Advisory signal: inform/highlight/prioritise/surface (ADR-0160 §9) |

## 3. Integration Determinations

### D9-1: Direction of influence

**Contradiction → Tension is the only permitted direction of record
influence.** A surfaced contradiction entity in scope is a **Valid,
unconditional derivation input** (TDI-D6 input 1) and deterministically
implies relationship tension at band **≥ MODERATE** (TDI-D7 §5 floor).

**Tension → Contradiction is prohibited.** Tension never:

- creates a contradiction entity;
- modifies, resolves, escalates or classifies a contradiction entity;
- substitutes for a contradiction entity;
- triggers contradiction persistence.

A CRITICAL tension assessment in a scope with **no** recorded contradiction
means precisely that: strong unresolved opposing influence that has not
(re-)entered the contradiction pipeline. It is an advisory observation
about recorded state — not a conflict artefact, and not an instruction to
manufacture one.

### D9-2: Contradiction does not exhaust tension

Tension exists without contradiction wherever unresolved opposing
influence arises from non-contradiction inputs:

- support/opposition balance across records without a surfaced contradiction
  entity (TDI-D6 input 2);
- confidence reversal beyond `ReversalDelta` that has not (yet) produced a
  contradiction entity (input 3; CE-3 — escalation to review, history
  preserved, but review ≠ contradiction);
- provenance divergence with retained chains (input 4; CE-7);
- understanding divergence (input 6);
- unsettled governance churn (input 5).

Conversely, contradiction subsumes into tension: every surfaced
contradiction contributes to the tension assessment of its scope.

### D9-3: Conflict-type mapping

The five recorded conflict types (Logical, Temporal, Source, Semantic,
Classification — as exercised in the I05 battery) map to tension
contributors as follows:

| Conflict type | Tension treatment |
|---|---|
| Logical | Full contributor; strongest weight basis; CE-2 competing trusted sources |
| Temporal | Contributor **only when temporal windows overlap** (CE-4 TemporalDistinct is distinction, not tension — TDI-D6 input 8) |
| Source | Contributor weighted by provenance-chain divergence (CE-7; chains retained, no collapse) |
| Semantic | Full contributor; supports/contradicts vocabulary opposition (CE-5) |
| Classification | Full contributor; governance-classification opposition feeds governance-tension axis when sourced from governance estate |

The mapping is a policy constant of the DerivationRevision.

### D9-4: Resolution semantics

When governance resolves a contradiction (accept/reject/escalate with
adjudication), the tension assessment of the scope changes **as a
derivation side-effect**: the contradiction remains a record (its
resolution is recorded), but the *unresolved* opposition it represented is
gone, so subsequent re-derivation yields a lower band — computed purely
from the new recorded state. There is no deletion, no expiry job, no
reconciliation process: tension falls because the inputs changed.

This is the derived-only doctrine working as designed (P-2): resolution
resolves tension as a consequence of recorded state, not as a maintenance
action against tension state (which does not exist).

### D9-5: Mass contradiction events

CE-8 (mass import, 1000+ relationships, subset contradicting): conflicts
surface per-record as contradiction entities (non-conflicting records
continue processing — evidenced in the I05 batch leg). Derivation is
unaffected by volume: each contradicting pair contributes its own
contributors in its own scope; no batch-level tension artefact is created.
Determinism holds at any cardinality because scoring is per-scope and pure.

## 4. The ≥ MODERATE Floor (formalisation)

Where a surfaced contradiction entity exists in scope, the relationship
tension assessment of that scope satisfies:

```
band(assessment) ≥ MODERATE        (policy constant, versioned by DerivationRevision)
```

Rationale: a persisted, authoritative conflict artefact is by definition
material unresolved opposition (until adjudicated) — an assessment below
MODERATE in the presence of a live contradiction entity would contradict
the programme's own records. The floor is implemented as a pure policy
function (score floor or post-scoring clamp), deterministically, so replay
(TDI-D5) reproduces it exactly.

## 5. Traceability

| # | Finding | Evidence | Determination | Implication |
|---|---|---|---|---|
| TR-D9-1 | Contradiction is the authoritative artefact; tension is derived signal | CAV-6; ADR-0160 §3, §7; contradiction entities persisted at promote.go:158 | §2 table; D9-1 direction of influence | One-way influence; no merging |
| TR-D9-2 | "Tension generalises / contradiction specialises" must be operationally true | Ratified distinction (ADR-TENSION-001 §3; I05 disposition) | D9-2: contradiction ⇒ tension contributor; tension exists without contradiction | Both halves of the maxim are enforced by the matrix |
| TR-D9-3 | Conflict types already recorded distinguish real opposition from temporal distinction | I05 CE-2/CE-4/CE-5/CE-7 evidence | D9-3 mapping table | Disjoint temporal windows excluded by condition |
| TR-D9-4 | Resolution must lower tension without any tension-side action | P-2 derived doctrine; I05 governance outcomes | D9-4: side-effect semantics; no deletion/expiry/reconciliation | Nothing to clean up — tension state does not exist |
| TR-D9-5 | Tension must not fabricate or trigger contradiction artefacts | D9-1 prohibition; CAV-4 (no governance triggering) | CRITICAL band with no contradiction = advisory observation only | No manufacturing of conflict records |
| TR-D9-6 | Mass events must not break determinism or processing | CE-8; I05 batch leg (1,198 duplicates reconciled) | D9-5: per-scope derivation; no batch artefacts | Volume independence |

## 6. Assumption Register (this deliverable)

| ID | Assumption | Status |
|---|---|---|
| A-1 | Tension remains deterministic | Verified: floor and conflict-type mapping are versioned policy constants; scoring is pure |
| A-2 | Replay requirements are achievable | Verified: contradiction entities are persisted records — their presence/absence is digest-visible |
| A-3 | All derivation providers share a common contract | Verified: Synaptic emits contradiction-derived contributors through the standard builder |
| A-4 | No authoritative persistence required | **Ratified** (ADR-0160 §7); the authoritative artefact in this pairing is the contradiction entity, which already exists |
| A-5 | Existing service boundaries remain valid | Verify at implementation: tension reads contradiction entities via store seam only — no Synaptic→reeval or reeval→Synaptic import |

## 7. Deliverable Tracking (TDI series)

See TDI-D1 §8 (consolidated matrix; all ten delivered, none yet accepted).
