# ADR-0098: Semantic Resolution Participation Model

**Status:** Ratified — AD-ECOS-C-R4, 2026-10-21
**Date:** 2026-10-20
**Anchor:** DECOR-ECOS.3 (ECOS-C Tranche Activation)
**Tranche:** ECOS-C — Registry Unification & Semantic Resolution (ECOS-ecosystem-expansion)
**Directive candidate:** ADR-ECOS-C-04 (ECOS-C:6 — Semantic Resolution Foundation Architecture & ADR Formation)
**Consumes:** ECOS-C:1–ECOS-C:5 work-unit records · AD-ECOS-C-5 (primary evidence: ECOS-C:2 §4.4 SR-4 / §4.6 SR-6 / §4.7 SR-7; ECOS-C:4 §4.4 RH-4; ECOS-C:1:A RA-1–RA-3; ECOS-C:1:B RC-6)
**Related:** [ADR-0095 Semantic Resolution Domains](./ADR-0095-semantic-resolution-domains.md) · [ADR-0096 Deterministic Selection & Identity Freeze](./ADR-0096-deterministic-selection-identity-freeze.md) · [ADR-0097 RegistryHub Architectural Role](./ADR-0097-registryhub-architectural-role.md) · [ADR-0099 Common Resolution Vocabulary](./ADR-0099-common-resolution-vocabulary.md) · [Registry Semantic Resolution Model](../design/resolution/registry-semantic-resolution-model.md)

---

## Context

ECOS-C established *what* semantic information participates in resolution (ECOS-C:2 SR-2, fifteen input families), *who* makes semantic decisions (SR-4, five roles), *where* semantic decisions bind (ECOS-C:1:B RC-6, layered combination), and *how* the four semantic domains participate (ECOS-C:4 RH-4). The ECOS-C:6 directive requires a formalised participation model: which domains participate at which lifecycle stages, which surfaces produce, carry, interpret, arbitrate, and enforce, and where authoritative resolution becomes binding.

## Evidence basis (VT-6)

- **Access pipeline** (ECOS-C:1:A RA-1): resolution begins at hub accessors — canonicalize → get_registry → `registry.get_entry` → `_assert_entry_valid` → X.8.2 evaluators → X.9 hooks (`execution/hub.py` L377–417); the decision chain is layered with no single-point authority (RA-1).
- **Evaluator order** (ECOS-C:2 SR-4): governance → security → precedence → federation → compatibility → replay_sealing (`execution/evaluators/pipeline.py` L54–61).
- **Binding point** (ECOS-C:1:B RC-6): authoritative resolution becomes binding through a layered combination — registration guards (`registry/base_registry.py` L134–158), evaluator pipeline, X.9 last rejection-capable gate (`execution/hub.py` L419–463), and coercion arbitration (RuntimeError unless the DOMINANT shim; `hub.py` L406–411).
- **Roles** (ECOS-C:2 §4.4 SR-4): Producer, Carrier, Interpreter, Arbitrator, Enforcer; a surface may hold multiple roles; trust/precedence/governance/security are enforcement layers while version/namespace are semantic inputs with enforcement backings (SR-5).
- **Domain participation** (ECOS-C:4 §4.4 RH-4): capabilities interpreted by evaluators + domain selection; traits by trust/precedence/federation/lifecycle evaluators; constraints narrow/gate; identity addresses and freezes.
- **Lifecycle frame** (ECOS-C:2 §4.6 SR-6): the seventeen-stage Authority Context lifecycle (Registration, Discovery, Lookup, Resolution, Instantiation, Activation, Execution Routing, Caching, Eviction, Persistence, Recovery, Replay, Version Selection, Namespace Enforcement, Trust Enforcement, Ownership Separation, Provenance Recording), with stage-participation rows recorded.
- **Information flow** (ECOS-C:2 §4.7 SR-7): semantic information originates at producers, is enriched at registration/contract layers, is interpreted by evaluators and domain engines, is enforced by guards/evaluators/hooks, and terminates in typed outcomes or frozen records.

## Interpretation (VT-6)

The estate's resolution model is a single enforcement-scaffolded pipeline over a shared contract layer, entered from multiple surfaces and bound by layered combination — not by any single authority point. Mapping the four ADR-0095 domains onto the seventeen lifecycle stages yields the participation model below. Unknowns are marked rather than smoothed over: activation and eviction depth are unevidenced (U-C2-2), and lookup-time capability ranking is unevidenced (U-C2-1) — "Resolution" stage participation is by interpretation/enforcement of consumed semantics, not by ranking.

## Decision (VT-6)

1. **The participation model below is adopted as the architectural baseline.** It formalises evidenced participation; it creates no new mechanism and modifies no runtime path.

   **Domain participation by lifecycle stage** (participation classes: **P** = produces/carries inputs, **I** = interpreted/consulted, **E** = enforced/gated, **F** = frozen/recorded, **—** = no evidenced participation; "bounded" marks recorded unknowns):

   | Lifecycle stage | Capability | Trait | Constraint | Identity | Evidence |
   |---|---|---|---|---|---|
   | Registration | I (declared support registered; mandatory semantic domains checked) | P (trait families registered as metadata) | E (registration guards) | P (name@version keys assigned) | `base_registry.py` L104–114, L134–158; ECOS-C:2 I2 |
   | Discovery | P (capabilities() verb; query surfaces) | P (trait-shaped filters) | — | — (identity not committed) | `runtime_registry.py` L17–19; `cli/main.py` L638–675 |
   | Lookup | I (validation inputs downstream) | I | — | E (identity-keyed addressing) | `base_registry.py` L192–246; U-C2-1 bounds ranking |
   | Resolution | I | I | E | I/F | hub pipeline; evaluator order; RC-6 |
   | Instantiation | I (execution compatibility) | I | E | I | ECOS-C:2 SR-3 |
   | Activation | bounded — U-C2-2 (not located) | bounded | bounded | bounded | ECOS-C:2 §7 |
   | Execution Routing | I (`_pipe_caps`) | I | E | E (pipe routing by identity) | `hub.py` L1625–1629, L1847–2253 |
   | Caching | — | — | — | P (identity-keyed, with trace) | H10 |
   | Eviction | bounded — U-C2-2 (not located) | bounded | bounded | bounded | ECOS-C:2 §7 |
   | Persistence | — | — | — | F (frozen artefacts; single durable site) | `scena/registry.py` L376–380; U-C4-1 |
   | Recovery | — | — | — | F (frozen artefacts consumed) | RH-6; U-C1B-1 |
   | Replay | I (equivalence of consumed semantics) | I | E (equivalence gates) | F (re-derivation with `selected_*` UNSET) | `replay_harness.py` L518–562 |
   | Version Selection | I | I (version as trait-family input) | E (compatibility evaluator) | I/F | SR-5 dual-role |
   | Namespace Enforcement | — | I | E | E | X.6 `RegistryCategory` L39–49; protected-core note |
   | Trust Enforcement | I (trust as appropriateness input) | I (trust traits) | E (federation/security) | — | `discovery_security_gate.py` L7–11; `hub.py` L556–560 |
   | Ownership Separation | — | I | E (category/ownership boundaries) | E | C-R6; category allowlists |
   | Provenance Recording | — | — | — | F (provenance chains, canonical hash) | H8; `canonical_hash()` L136–183 |

2. **Role classification is adopted per surface** (SR-4 vocabulary; multiple roles permitted):

   | Surface | Producer | Carrier | Interpreter | Arbitrator | Enforcer |
   |---|---|---|---|---|---|
   | Category registries (11-family) | ✓ | ✓ | — | — | registration-time only (guards) |
   | RuntimeRegistryHub | — | ✓ (metadata, identity access) | — | — | host of enforcement (H4/H5) — enforcement authority not evidenced at hub |
   | Evaluator pipeline (fixed order) | — | — | ✓ | — | ✓ |
   | X.9 hooks | — | — | — | — | ✓ (last rejection-capable gate) |
   | Registration guards | — | — | — | — | ✓ (ingestion boundary) |
   | Domain selection engines (persona, provider chain, admissibility) | — | — | ✓ | ✓ (deterministic policies) | ✓ (admissibility gates) |
   | CLI surfaces | — | ✓ (transport; RegistryLoader primary) | — | — | — |
   | Chord stdlib loader | ✓ | ✓ (governed handoff C4) | — | — | load-order determinism |
   | Legacy path + shim | — | ✓ (coerced carrier) | — | — | coercion arbitration (DOMINANT shim) |

3. **The binding point is the layered combination** (RC-6): registration guards → evaluator pipeline in fixed order → X.9 hooks → typed termination. No single binding authority is evidenced (RA-1); this ADR records the layered structure as the architecture.
4. **Domain separation carries through participation:** the domains participate in shared stages but never merge into one semantic domain (ADR-0095 §Decision 4, VT-4).
5. **Bounded stages stay bounded:** activation and eviction remain recorded unknowns (U-C2-2); the model marks them rather than inventing participation.

## Boundaries and non-goals

- No new pipeline, evaluator, hook, or policy is designed or proposed; no runtime modification is authorised.
- No ranking semantics are introduced; lookup-time capability ranking remains unevidenced (U-C2-1).
- No RegistryHub role change (ADR-0097 governs); no plugin or provider architecture is defined (ECOS-D boundary).
- Cognition estate untouched (VT-5); blueprint domain untouched (AD-ECOS-C-5 Undefined Domain Concept).

## Consequences

- **Positive:** future tranches can reason about resolution behaviour stage-by-stage against a ratified model; the layering (guards → evaluators → hooks → typed termination) is documented as the conformance target for any future change to resolution behaviour.
- **Costs/risks:** none at runtime — documentation only. The matrix records interpretation of evidenced behaviour; where evidence is silent (activation, eviction) the model records "bounded" rather than asserting participation.
- **Open bounds carried, unchanged:** U-C2-1, U-C2-2, U-C4-1, U-C1B-1, U-C1-1, U-C1A-2, U-C4-2.

## Alternatives considered

- **A single binding authority reading (e.g. "the hub binds"):** rejected — RA-1 and RC-6 evidence a layered decision chain; a single-point reading would misstate the enforcement architecture.
- **A stage matrix without role classes:** rejected — stage participation and surface roles are different classifications (C-R6); one without the other loses the who/where distinction the evidence supports.
- **Smoothing over unknown stages:** rejected — recording unevidenced participation would violate the evidence discipline (VT-1) and inflate posture beyond AD-ECOS-C-5.

## Conformance

1. Every matrix row traces to ECOS-C:1–5 evidence or AD-ECOS-C-5 (VT-1).
2. The four domains remain distinct in every row (VT-4).
3. Owner/interpreter/enforcer classifications never collapse (C-R6).

---

**Filed:** ECOS-C:6 (ECOS-C — Registry Unification & Semantic Resolution), 2026-10-20; entered as Proposed. Status Ratified — AD-ECOS-C-R4, 2026-10-21. Ratified without amendments; added to the ECOS-C architectural baseline; ADR-0095–0100 now fully ratified.