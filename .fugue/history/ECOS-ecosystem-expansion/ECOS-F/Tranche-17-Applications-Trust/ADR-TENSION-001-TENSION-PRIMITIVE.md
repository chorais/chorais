# ADR-TENSION-001 — Formalisation of Tension Into Architectural Doctrine

**Status: RATIFIED — AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01 (2026-12-11). Promoted into the canonical architectural doctrine corpus as `docs/adr/ADR-0160-tension-primitive.md` (canonical numbering assigned at ratification). This file is preserved unchanged as the Historical Submission Record; the canonical ADR is the doctrine of record. Definition only. No implementation authority. No runtime modifications. No persistence authority. No package creation authorised.**

**Date:** 2026-12-11
**Source commission:** AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01 (+ TD-WS-01 workspace)
**Evidence base:** TD1–TD10 deliverables of this act; SYN-TP1; ECOS-F-12-0-d4 §2.2; ECOS-F-12-0-d5 tension register (TR-8); I05 battery evidence; runtime code audit.

---

## 1. Problem Statement

Tension appears across the programme — perspective conditioning, MPV, lens
analysis, relationship stewardship, contradiction handling, understanding
formation, governance escalation and provider explanation obligations — yet
no formal doctrine defines it. Four informal senses coexist (TD8): the
protected dormant concept `concept:tension` (Level-2, TR-8
DORMANT-BY-RECORD), architectural tension (T-6), programme tension (the F:12
register), and an unreconciled runtime disclosure sense
(`cmd/lrv/provider_llm.go:173`). Without a formal definition, any future
capability would silently conflate analysis-grade and operational meanings —
the hazard SYN-TP1 explicitly flagged ("any placement determination must
first disambiguate these senses or the extension would silently import F:12's
analysis-grade meaning into operational doctrine").

The primary question of record (TD-WS-01): *Is Tension a foundational
semantic primitive of the ECOS runtime, with Synaptic acting merely as one
derivation surface, or is Tension fundamentally a relationship-domain
concern owned by Synaptic itself?*

**Answer of record: Tension is a foundational semantic primitive. Synaptic
is one derivation surface among several.**

## 2. Definitions

**Tension** is a derived, recreatable analytical signal indicating that two
or more meaning-bearing elements of record exert materially opposing
influence over the same scope of relevance, where neither element has been
governance-adjudicated as inadmissible, and where the opposition is
measurable from recorded state alone by a deterministic derivation function.

Formally (TD1 §3): `{id, scope, elements (≥2), axis, magnitude,
provenance (inputs + derivation identity/revision), status:
resolved|unresolved}`.

Necessary conditions N-1..N-5; axes: Assertion, Relationship, Understanding,
Governance. Sufficient condition: N-1..N-5 satisfied and the derivation
function applied.

**Usage rule of record (NR-1/NR-5):** unqualified **Tension** in runtime and
WS-G records means this primitive; `concept:tension`, "architectural/design
tension (T-6)" and "programme tension" retain their F:12 meanings and
usage rules unchanged.

## 3. Non-Definitions

Tension is **not**:

- **Contradiction** — a declared, binary, surfaced conflict artefact between
  recorded claims (the I05 contradiction-entity form). Tension is the
  quantified, sub-conflict pressure beneath and beside that form. Tension
  generalises what contradiction specialises. Both artefact classes remain
  distinct.
- **Conflict** — a governance-level clash of rules, classifications or
  decisions.
- **Ambiguity** — multiple valid interpretations without opposing records of
  record.
- **Incompleteness** — missing elements; tension requires ≥ 2 present,
  opposing elements.
- **Uncertainty** — single-element confidence deficit; low confidence alone
  never creates tension.
- **Dissonance** — the distinct F:7:1 assessment surface (internal/assessment);
  adjacent concept, separate construct.
- **Governance review** — a process; repeated review is a tension *input*
  (Governance axis), not tension itself.
- **A relationship** — tension does not join records with declared
  semantics; it measures across them.
- **A state of any artefact** — no artefact *is* tense; state is
  tension-free by construction.
- **A governance determinant** — tension never influences, drives or blocks
  a governance decision (§9).

## 4. Taxonomy

```
Tension (operational primitive — derived analytical signal)
 ├─ Assertion Tension      — opposing evidence chains; confidence reversal
 ├─ Relationship Tension   — supports vs contradicts; provenance divergence;
 │                           sub-conflict pressure
 ├─ Understanding Tension  — divergent outcomes for one reasoning goal;
 │                           MPV posture disagreement; digest
 │                           divergence-of-record
 ├─ Governance Tension     — repeated unresolved review/escalation; held-open
 │                           competing sources
 └─ Definition Tension     — HISTORICAL ONLY (F:12 senses; not an
                             operational axis; TD8 reconciliation governs)
```

Derivation-surface ownership: Relationship → Synaptic (SYN-TP1 preserved);
Understanding → Synthesis; Assertion → knowledge-estate readers; Governance
→ derived over governance record state; the primitive itself → foundational
(`internal/tension` if implemented). No stewardship service owns tension.

## 5. Ownership

**May create/derive tension:** the domain services over their own record
state, through the primitive — Synaptic (relationship), Synthesis
(understanding; engram-adjacent only per DESIGN-04 D-6: candidates never
directly consumed, accepted engrams only when explicitly declared),
knowledge-estate readers (assertion), primitive/readers over governance
record state (governance axis). All derivation is data-only.

**May consume tension:** Governance (advisory, TD6 TI-1..TI-4); Pathfinder
and RegistryHub are possible future consumers (requires separate
authorisation); services deriving over their own state may consume their own
signals.

**Stewards tension:** **no service.** Tension is a foundational primitive
with no stewardship service of record — the same posture as the Repository
Index (derived, non-authoritative, rebuildable). Deriving services steward
*their derivation surface* only.

**Governance role:** consumer of advisory signals; sole resolver of the
underlying opposition (resolution is always a side effect of adjudicating
elements, never an act upon the signal).

**Boundaries preserved without deviation:** Synthesis ownership of
understanding/engram candidate creation (C-2, binding); Governance decision
authority (C-3, binding); Synaptic relationship plane (I05); ADR-0124 D-3
propose/decide; CF-PFR-2 remains NOT ESTABLISHED and shall not be silently
promoted by any tension work.

## 6. Architectural Placement

**Recommended runtime layer: `internal/tension`** (AP-2) — a new foundational
leaf package importing `internal/contract/gen` + `internal/store`
(+ `internal/registryseam` only if evidence-snapshot emission is separately
authorised). Consumers import it: `internal/synaptic`,
`internal/synthesis` (via `internal/generation` carriage types),
`internal/reeval`, and CLI surfaces as adoption proceeds.

Explicit assessment (per commission):

- **`internal/tension` — recommended.** Dependency direction strictly
  downward; matches the established derived-signal precedents (Repository
  Index IDX; Understanding Event Signal Envelopes); preserves the
  sibling-services-never-import-each-other structure; per-axis derivation
  functions are extensible without new packages; purely testable.
- **`internal/synaptic` — rejected as primitive home.** Would force
  assertion/understanding/governance domains to import a relationship
  service (dependency inversion); contradicts the evidence that tension
  arises outside the relationship plane. SYN-TP1's Synaptic determination is
  preserved as scoped to the relationship-tension *derivation surface*, not
  primitive placement.
- **`internal/knowledge` — rejected.** No such package exists; knowledge
  concepts are contract classes in `internal/contract/gen`. Any
  knowledge-estate package would privilege one derivation surface.
- **Governance-side (`internal/governance`/`internal/reeval`) — rejected.**
  The deciding side must not manufacture deciding evidence (ADR-0124 D-3).
- **`internal/assessment` — rejected** (dissonance is a distinct construct;
  co-location blurs the TD1 §4 boundary).

**No implementation is authorised by this ADR.** Creation of
`internal/tension` requires a future implementation act.

## 7. Persistence Doctrine

**Determination: P-2 — Derived; recreated on demand from authoritative
record state. Tension is never a persisted authoritative record, and no new
record class is created.**

Stored snapshots of derived tension, where operationally useful, are
evidence artefacts only (never authority) and, if emitted as records, enter
through the certified admission pipeline under separate authorisation.
Caching (P-3) is permitted only as a secondary optimisation of P-2.

Rationale: tension is fully recomputable (zero authoritative storage cost);
resolution becomes definitionally state-driven (a persisted tension could
outlive its cause or vanish while the opposition persists); recovery never
depends on derived state; no governance burden is created because governance
reviews records, not signals.

## 8. Replay Requirements

Two postures, mirroring the ratified two-tier replay model:

- **R1 — Deterministic recompute (default).** Derivation is a pure function
  of declared record state: same inputs + same derivation revision ⇒
  byte-stable magnitude. The derivation function identity + revision are
  carried in the tension provenance, keeping historical magnitudes
  explainable. Derivation functions must classify adjudicated opposition as
  resolved, and must fail closed on phantom, stale, drifted or
  visibility-restricted inputs (IMPLEMENTATION-04 negative-validation
  posture applies to derivation inputs). Derivation stays within declared
  scope — no corpus widening.
- **R2 — Witnessed disclosure (live provider surfaces).** A live provider's
  disclosed tension (the `provider_llm.go:173` obligation) is witnessed
  evidence within the materialised-request/response evidence set; no
  provider is required to be deterministic to participate in R2. The replay
  object is the witnessed disclosure as recorded.

Existing replay doctrine, fixtures and evidence are untouched; tension adds
no replay obligations to FX-A..FX-F or EX-SUN.

## 9. Governance Interaction

**Tension informs governance. It is an advisory signal. It never influences,
drives or blocks a governance decision.**

Permitted: TI-1 visibility; TI-2 routing hint (tension contributes signal;
the policy of record decides); TI-3 impact-assessment input (CE-6 posture);
TI-4 escalation prompt to human review.

Prohibited: PX-1 altering governance outcomes or classification space;
PX-2 gating/vetoing/deferring any decision, admission, promotion or handoff;
PX-3 appearing as a deciding element in any acceptance basis (considered-
context only); PX-4 tension manufactured by the deciding side.

Resolution discipline: governance is the only resolver; tension resolves as
a side effect of adjudicating underlying elements. There is no
"accept/reject tension" operation.

Justification for the advisory-only posture: ADR-0124 D-3 (binding); the
derived, non-authoritative nature of the signal (a recomputable cache must
not shape doctrine); closed stewardship boundaries (C-3); and the existing
contradiction doctrine, which already places classification with governance
and surfacing with the deriving service — tension sits strictly beneath that
line.

## 10. Future Extension Hooks

Implementation considerations (no approvals granted):

1. **TENSION-IMPLEMENTATION-01** — axis-scoped realisation of
   `internal/tension`; relationship axis first (wrapping existing synaptic
   machinery; SYN-TP1 conditions 1–5 verbatim), then understanding axis
   (mechanically realising the provider disclosure obligation), then
   governance and assertion axes.
2. **New axes** (future record classes) are new derivation functions, not
   new packages; each requires its own authorisation.
3. **Evidence-snapshot emission** (if ever wanted as persisted evidence
   records) requires its own act and admission-pipeline integration.
4. **TR-8 linkage (recorded, not silent):** this ADR realises the
   future-capability observation preserved in TR-8 under a separately
   commissioned definition act. TR-8 remains DORMANT-BY-RECORD; the Level-3
   gate is not reopened; criterion E is not resolved by this ADR. This ADR
   is recorded as the recipient of the TEN-03 definition-side review concern.
5. **Engram boundary:** any engram-adjacent tension derivation must preserve
   DESIGN-04 D-6 (candidates never directly consumed) and the C-2 ownership
   model.
6. **CF-PFR-2 discipline:** discovery-influence remains NOT ESTABLISHED; no
   tension work may silently promote it.
7. **No modification** to `cmd/lrv`, lens behaviour, MPV or conditioning
   behaviour beyond what a separately authorised implementation act states;
   disclosure-prose becomes a mechanical contract only when that act says so.

---

**Acceptance criteria cross-reference (per commission):** ADR-T1 (§2) ·
ADR-T2 (§3) · ADR-T3 (§5, TD7) · ADR-T4 (§6, TD2) · ADR-T5 (§7, TD4) ·
ADR-T6 (§8, TD4 §5) · ADR-T7 (§9, TD6) · ADR-T8 (TD10:
IMPLEMENTATION RECOMMENDED) — all satisfied within this candidate ADR and
its supporting deliverables.
