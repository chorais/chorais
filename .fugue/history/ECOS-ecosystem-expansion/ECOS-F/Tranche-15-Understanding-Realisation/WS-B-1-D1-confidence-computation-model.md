# WS-B-1-D1 — Confidence Computation Model

<!-- PROMOTION METADATA (ADDENDUM-02 §4 — additive only, content unaltered) -->
<!-- Ratified By: ECOS Authority -->
<!-- Authority Act: AUTHORITY-ECOS-F-15-WS-B-1-REVIEW-DISPOSITION-01 (PASS WITH CONDITIONS; WS-B-1 COMPLETE · ACCEPTED) -->
<!-- Ratification Date: 2026-12-03 -->
<!-- Role: Authoritative Confidence Foundation deliverable (WS-B-1-D1) -->
<!-- Conditions: COND-B1-A (RA-C1..C5 active obligations), COND-B1-B (confidence class-owned), COND-B1-C (DP-UE-D sole Understanding Confidence path), COND-B1-D (F-1..F-11 traceable until dispositioned) -->
<!-- Promoted from: .fugue/work/tranche-candidates/ECOS-F-15/WS-B/WS-B-1/ (candidate original preserved) -->

**Parent Act:** AUTHORITY-ECOS-F-15-WS-B-COMMISSION-01 (§WS-B-1, AUTHORISED IMMEDIATELY)
**Gate:** DG-01 Confidence Behaviour Gate — **CLOSED** (AUTHORITY-ECOS-F-15-D13-DISPOSITION-01)
**Status:** ACTIVE-CANDIDATE — Authority review pending
**Date:** 2026-12-03
**Evidence classification:** All findings carry citations (file + locator). Where the corpus is silent this is stated as SILENT — never inferred into existence. Analyst recommendations are labelled RECOMMENDED and remain subject to Authority determination. Binding doctrine is cited by clause (CONF-x, DP-x, MUT-x) and never restated as analyst opinion.

---

## 1. Scope and binding constraints

This deliverable defines **how confidence values are produced, assigned and validated** for every confidence-bearing class in the estate, strictly within the DG-01 closure. It does not define evolution (D2) or thresholds (D3) and does not audit representation (D4).

The binding perimeter:

| Constraint | Source | Effect on this model |
|---|---|---|
| CONF-7 canonical 0.0–1.0 decimal | D13 §2 | Every computed value is a decimal in [0, 1]; no other internal form exists |
| CONF-8 integer prohibition | D13 §2 | 1–5/1–10/1–100 scales may exist only as presentation/export conversions |
| CONF-9 continuity | D13 §2 | Computation is continuous, not categorical; small deltas (0.61→0.63) are meaningful |
| DP-6 = HYBRID | D13 §8 | Producer supplies; admission validates; policy constrains; understanding may recommend. No actor has unilateral confidence authority |
| DP-7 = B (bounded behaviour) | D13 §9 | Behaviour categories (Conservative, Balanced, Exploratory, Evidence Weighted, Governance Weighted) bound all behaviour; new categories require explicit justification |
| Confidence participates, never decides | D13 §10 | Computation may rank, prioritise, weight, recommend, escalate; it may never accept, approve, authorise, promote or govern |
| Mutation boundaries | D13 pack D13-D1 §D1.4 (IA-05 §12.1/§6.5, IA-06 §11.3, IA-09/IA-09.16, IA-07 §12.5, IA-07 §12.4, ADR-0121 D3) | Understanding execution, stimulus events and re-evaluation never directly mutate confidence; usage alone never raises it; evolution is evidence-backed and policy-approved; thresholds select, never modify |

## 2. Ground truth: there is no computation today

The estate contains **no confidence computation machinery**. Verified:

- `lattice/internal/operator/craft.go` L69–82: `confidenceOf` parses a request-supplied value, rejects values outside [0,1], and otherwise admits the caller's value. It computes nothing.
- `lattice/internal/operator/session.go` L130–155: the only confidence mutation path in the estate is supersession via `CraftSuccessor` — wholesale successor replacement, not adjustment.
- IA-07 contract (`chorais/.fugue/history/ECOS-ecosystem-expansion/ECOS-F/implementation-architecture/IA-07-knowledge-evolution-contract.md` L963–965): "Confidence adjustment algorithms remain implementation-defined" (IA-07-O2).

WS-B-1 therefore defines a **green-field computation model** whose obligation is to bound and govern the implementation-defined space that IA-07-O2 leaves open — not to canonise a single formula where the corpus deliberately declined to.

## 3. Per-class computation surfaces

The corpus ratifies confidence as a *family of per-class-owned epistemic states* (ADR-0117 D7 — "Only Canonical Confidence is Assertion semantics. Every other confidence class is a derived, structural or process evaluation and belongs to its own steward and ADR"). Computation is defined per class, never globally.

| Class | Owner | Initial assignment (DP-6 mapping) | Computation posture |
|---|---|---|---|
| Canonical Confidence (FA-ASSERTION) | Lattice | Producer supplies at craft; admission validates | No runtime computation. Changes only via evidence-backed, policy-approved evolution (D2) |
| Perspective Confidence Profiles (FA-ASSERTION sub-structure) | Perspective steward (CAND-0122 reserved) | SILENT — semantics reserved to CAND-0122; sub-structure deferred in the register generator (`lattice/internal/registergen/generate.go` L2057–2060) | Out of WS-B-1 scope until CAND-0122 reconciliation; DP-1=B requires the class to exist simultaneously with canonical |
| Relationship Confidence | Synaptic | Synaptic-owned; "Synaptic evolves confidence. Lattice stores resulting knowledge" (synaptic-model §8; ADR-0118 D9) | Computation lives with Synaptic; Lattice never computes it |
| Engram Confidence (FA-ENGRAM) | Engram trust metadata (ADR-0122 D5) | Producer supplies at engram construction (today via `craft.go` ClassEngram L273–277); admission validates | Recorded understanding state; never Fact Status; never derived from source-assertion trust (engram-model L773) |
| Understanding Confidence | Understanding steward (D13 DP-5=B) | Understanding **may recommend** (DP-6); carrying structure SILENT in corpus — ECOS-UNDERSTANDING and FA-UNDERSTANDING-EVENT carry no confidence field (verified) | First-class class; carrying-structure definition routes to DG-03/WS-B-4 and WS-D per D13 §7 |
| Trust Confidence (FB-TRUST-POSTURE-RECORD) | Federation trust posture (ADR-0148 FT-2; ADR-0134 D3) | Derived from recorded evidence, never from silent decay (ADR-0134 D2) | Distinct ordinal fabric-plane discipline — see D4 finding F-6 on the CONF-9 tension |
| Maturity/Dissonance assessment Confidence (FF-MATURITY-ASSESSMENT, FF-DISSONANCE-ASSESSMENT) | Assessment records | Producer supplies | Assessment metadata; DP-4=B — confidence is one maturity factor, never maturity (IA-08-AC18; PSU-008.17) |

## 4. The admission boundary (the one place validation is mandated)

DP-6 assigns admission the validation role. RECOMMENDED admission rules, per CONF-7/8/9:

1. **Range rule:** value must parse as a decimal in [0.0, 1.0] inclusive. Values outside are **refused**, not clamped. Clamping would silently alter a producer's epistemic claim and violates the no-silent-conversion rule (CONF-10).
2. **Form rule:** value must be a decimal form. Integer forms (`"4"`) and non-numeric forms (`"high"`) are refused. Today the generated validator admits any non-empty scalar (D4 finding F-2) — closing this is a register-level amendment (Authority act), never a code edit to `latticecontracts_gen.go`.
3. **Canonical rendering rule:** RECOMMENDED — a valid decimal is persisted in canonical decimal form; alternative spellings of the same value (`"0.860"`, `"8.6e-1"`) are rendered canonically **at admission** so equal values are not stored as distinct strings. Because the current implementation persists the request string verbatim (`craft.go` L69–82, returns the request string), this is a behaviour change requiring explicit Authority disposition under CONF-10's no-silent-conversion rule. Options are tabled in D4/D5.
4. **Producer identity:** the supplying principal is recorded in attribution (DG-08 obligation) — a confidence value with no attributable supplier cannot satisfy DP-6's no-unilateral-authority rule.

## 5. The bounded behaviour model (DP-7 = B)

RECOMMENDED structure: each DP-7 category is a **named, reviewable parameter set**, not code:

- **Conservative** — low candidate-creation thresholds, high evidence weighting, suppresses weak recommendations.
- **Balanced** — neutral thresholds, evidence weighting dominant.
- **Exploratory** — low thresholds, permits weak-evidence candidates, flags them as such.
- **Evidence Weighted** — threshold positions scale with evidence volume/quality.
- **Governance Weighted** — governance-postured inputs dominate ordering; knowledge semantics unchanged.

Binding properties (all from D13):

- Categories influence **ranking, selection, ordering, prioritisation, escalation and recommendation** only (D13 §10).
- No category may become a discovery admission stage (DP-2=A).
- No category may directly trigger re-evaluation execution (DP-3=B) — threshold crossings create **candidates**.
- No category may determine maturity (DP-4=B) or acceptance (ADR-0118 D8).
- Category selection is policy-owned; switching category is a policy act, not a data mutation.

Additional categories require explicit justification (D13 §9) — the five above are the closed starting set.

## 6. What this model deliberately does not do

- It does not compute acceptance, governance posture, trust, maturity or visibility from confidence (D13 pack D13-D1 §D1.3 separation guarantees 1–9).
- It does not introduce confidence computation for Understanding Results at runtime — understanding **may recommend** Understanding Confidence (DP-6); the recommendation is carried as a candidate value and becomes durable only through DP-E's construction-time copy (D1 DP-E) once DG-03 resolves the carrying structure.
- It does not define evolution, decay or threshold mechanics — D2 and D3 respectively.

## 7. Open items routed from this deliverable

| Item | Routed to | Why |
|---|---|---|
| Canonical-rendering disposition | Authority (D4/D5 options) | CONF-10 forbids silent conversion; current code persists verbatim strings |
| Range/form validator amendment | Authority register act (GR-7) | Generated contract layer is DO-NOT-EDIT |
| Perspective Confidence Profiles | CAND-0122 reconciliation | DP-1=B simultaneity vs register deferral (generate.go L2057–2060) |
| Understanding Confidence carrying structure | DG-03 / WS-B-4 (+ WS-D per D13 §7) | ECOS-UNDERSTANDING and FA-UNDERSTANDING-EVENT carry no confidence field |
| Trust "ordinal" tension | D4 finding F-6 / Authority ruling | fb-governance-trust-bridge.yaml L235–237 vs CONF-9 |

*End of WS-B-1-D1.*
