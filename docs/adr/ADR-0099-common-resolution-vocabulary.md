# ADR-0099: Common Resolution Vocabulary

**Status:** Ratified — AD-ECOS-C-R5, 2026-10-21
**Date:** 2026-10-20
**Anchor:** DECOR-ECOS.3 (ECOS-C Tranche Activation)
**Tranche:** ECOS-C — Registry Unification & Semantic Resolution (ECOS-ecosystem-expansion)
**Directive candidate:** ADR-ECOS-C-05 (ECOS-C:6 — Semantic Resolution Foundation Architecture & ADR Formation)
**Consumes:** ECOS-C:1–ECOS-C:5 work-unit records · AD-ECOS-C-5 (primary evidence: ECOS-C:2 SR-1/SR-3/SR-4; ECOS-C:3 TR-5; ECOS-C:1:A RA-1/RA-2; ECOS-C:5 §4.7 O8-R1)
**Related:** [ADR-0095 Semantic Resolution Domains](./ADR-0095-semantic-resolution-domains.md) · [ADR-0096 Deterministic Selection & Identity Freeze](./ADR-0096-deterministic-selection-identity-freeze.md) · [ADR-0097 RegistryHub Architectural Role](./ADR-0097-registryhub-architectural-role.md) · [ADR-0098 Semantic Resolution Participation Model](./ADR-0098-semantic-resolution-participation-model.md) · [Resolution Alignment Guide](../design/resolution/ecos-resolution-alignment-guide.md)

---

## Context

ECOS-C's records used a small set of resolution terms — discovery, resolution, selection, ranking, filtering, freeze, replay, capability, trait, constraint, identity — that were applied consistently in evidence but never formally defined. The ECOS-C:6 directive requires a canonical terminology baseline so that future tranches align against ratified vocabulary rather than inferring meaning from session logs. This ADR defines each term from evidenced behaviour, records where a term is defined but its referent is unevidenced, and excludes terms the estate has not evidenced.

## Evidence basis (VT-6)

- **Identity-then-validate substrate** (ECOS-C:2 §4.1 SR-1): resolution is Hybrid — identity lookup locates an entry; semantic information determines whether it is appropriate for use (`registry/base_registry.py` L192–246).
- **Access and termination** (ECOS-C:1:A RA-1/RA-2): the accessor pipeline (`execution/hub.py` L377–417) and typed termination (L360–375, L337–358, unwrap L1767–1847).
- **Selection policies** (ECOS-C:2 §4.3; ECOS-C:3 TR-4): persona `selection_profile: "deterministic.lexical"` (`persona/capability_resolution.py` L450–453); provider named-phase chain (`runtime/orchestration_surface.py` L8817–8830); admissibility first-allowed fallback (`runtime/admissibility.py` L395–480).
- **Freeze chain** (ECOS-C:3 §4.5 TR-5): twelve-field frozen bundle with recorded tie-break inside `{deterministic: True, canonical_hash, trace_hash, replay_hash}` (`runtime/orchestration_surface.py` L8967–8999); replay re-derivation with `selected_*` UNSET and `ReplayEquivalenceReport` threshold 0.85 (`runtime/replay_harness.py` L518–562).
- **Discovery surfaces** (ECOS-C:5 §4.7 O8-R1; ECOS-C:3 TR-8): `registry query`/`inspect`/`check-consistency` with trait-shaped filters (`cli/main.py` L638–675); `capabilities()` verb (`runtime_registry.py` L17–19); provider entry-point scans; no unified model across all six O8 domains evidenced.
- **Ranking evidence status** (ECOS-C:2 §7 U-C2-1): capability-ranked lookup at lookup time is not located; selection is domain-distributed.
- **Domain terms** (ECOS-C:4 §4.4 RH-4/VT-4; ECOS-C:5 §4.10 FS-3; AD-ECOS-C-5 row 5): the four domains are demonstrated-distinct.
- **Blueprint status** (AD-ECOS-C-5 row 2): Undefined Domain Concept — no code referents; definition obligation rejected.

## Decision (VT-6)

The following definitions are adopted as the canonical resolution vocabulary. Each records its evidenced basis and its boundary ("not") to prevent drift.

1. **Discovery** — the surfaces and mechanisms by which capabilities and entries become findable before any identity commitment: query surfaces, inspection surfaces, capability verbs, and entry-point scans. *Not:* resolution (discovery does not return a committed entry for execution). Evidence: `cli/main.py` L638–675; `runtime_registry.py` L17–19; O8-R1 Partially Satisfied — no single unified discovery model is evidenced.
2. **Resolution** — the process by which an identity-keyed request becomes a validated, enforcement-cleared entry or a typed failure: the identity-then-validate substrate plus the layered enforcement pipeline. *Not:* discovery (pre-identity); not selection (domain-side choice). Evidence: SR-1; `hub.py` L377–417; RC-6.
3. **Selection** — a domain engine's choice among candidates under a recorded deterministic policy, producing a candidate identity. *Not:* lookup (identity-addressed); not freeze (the recording of a selection). Evidence: persona lexical policy; provider named-phase chain; admissibility first-allowed.
4. **Ranking** — ordering of candidates by scored preference. **Evidence status:** defined for vocabulary completeness; lookup-time capability ranking is **unevidenced** (U-C2-1). No runtime ranking semantics are asserted to exist by this ADR.
5. **Filtering** — narrowing a candidate set by property tests without scoring: evaluator gating, admissibility checks, and operator query filters. *Not:* ranking (no preference order); not enforcement alone (filtering narrows; enforcement may reject absolutely). Evidence: admissibility nine checks; `registry query` trait-shaped filters.
6. **Freeze** — the act of recording a selection as canonical identity under a deterministic envelope: `{deterministic: True, canonical_hash, trace_hash, replay_hash}` wrapping the frozen selection fields including the recorded tie-break. *Not:* selection; not persistence (storage of frozen artefacts). Evidence: TR-5; ADR-0096.
7. **Replay** — re-derivation of selections with all `selected_*` fields UNSET, evaluated for equivalence against the frozen record. *Not:* re-execution of side effects; not recovery. Evidence: `replay_harness.py` L518–562 (threshold 0.85).
8. **Capability** — a declared-support model: what a participant can do, consumed as appropriateness evidence. *Not:* a property (trait); not a requirement (constraint). Evidence: ADR-0095; protocol verb; 35 consumption sites.
9. **Trait** — a describable property of a participant, consumed by trust, precedence, federation, and lifecycle evaluation. *Not:* a capability; not a constraint. Evidence: ADR-0095; T1–T13.
10. **Constraint** — a policy instrument that narrows candidate space or gates outcomes: envelope allowed-sets, X.9 schema checks, governance limits. *Not:* a capability declaration; not identity. Evidence: ADR-0095; `admissibility.py` L395–435.
11. **Identity** — the addressing and freeze substrate: the name by which an entry is resolved and the frozen record of its selection (name@version keys, `CapabilityIdentity`, uuid5 `execution_id`). *Not:* a capability, trait, or constraint; identity is produced by selection and freeze. Evidence: ADR-0095; TR-5.

**Binding rules:**

1. **Precedence.** These definitions are the canonical baseline for ECOS and successor programme records; where earlier records use a term loosely, this ADR governs going forward.
2. **Excluded terms.** "Blueprint" is **not defined** by this ADR: it remains an Undefined Domain Concept per AD-ECOS-C-5 (U-C5-1), pending future authority interpretation. No synonym mapping is created here.
3. **Extension.** New terms enter the vocabulary through their own ADRs; this ADR's term set is closed as filed.

## Boundaries and non-goals

- No implementation, runtime modification, or behavioural change is authorised or proposed.
- No schema, grammar, query language, or CLI change is defined (operator discovery patterns remain evidenced behaviour, not designed features).
- Cognition estate untouched (VT-5); its terminology (binding, lineage, freeze) is consumed as evidence for these definitions and is not redefined here.

## Consequences

- **Positive:** future records gain a stable vocabulary with evidence-anchored boundaries; ambiguous uses (ranking vs filtering; discovery vs resolution) become conformance-checkable; the unevidenced status of ranking is preserved rather than implied away.
- **Costs/risks:** none at runtime — documentation only. Records predating this ADR may use terms loosely; this ADR governs going forward, not retroactively.

## Alternatives considered

- **Defining "ranking" as an evidenced capability:** rejected — the evidence records its absence at lookup time (U-C2-1); defining it as evidenced would misstate posture.
- **Including "blueprint" as a defined term:** rejected — AD-ECOS-C-5 rules the domain undefined; defining it here would contradict a ratified authority ruling.
- **A glossary without "not" boundaries:** rejected — the ECOS-C lessons (apparent duplication ≠ conflict; multiple paths ≠ multiple pipelines) show that boundary statements are where vocabulary earns its value.

## Conformance

1. Every definition traces to ECOS-C:1–5 evidence or AD-ECOS-C-5 (VT-1).
2. Future ECOS records apply these terms per ADR-0095 domain rules; vocabulary conformance is checkable against the definition list.
3. Evidence-status annotations (e.g. ranking) travel with the terms wherever they are used.

---

**Filed:** ECOS-C:6 (ECOS-C — Registry Unification & Semantic Resolution), 2026-10-20; entered as Proposed. Status Ratified — AD-ECOS-C-R5, 2026-10-21. Ratified without amendments; added to the ECOS-C architectural baseline; ADR-0095–0100 now fully ratified.