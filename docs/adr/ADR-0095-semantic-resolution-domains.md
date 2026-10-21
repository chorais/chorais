# ADR-0095: Semantic Resolution Domains

**Status:** Ratified — AD-ECOS-C-R1, 2026-10-21
**Date:** 2026-10-20
**Anchor:** DECOR-ECOS.3 (ECOS-C Tranche Activation)
**Tranche:** ECOS-C — Registry Unification & Semantic Resolution (ECOS-ecosystem-expansion)
**Directive candidate:** ADR-ECOS-C-01 (ECOS-C:6 — Semantic Resolution Foundation Architecture & ADR Formation)
**Consumes:** ECOS-C:1–ECOS-C:5 work-unit records (evidence base) · AD-ECOS-C-5 (authority disposition, 2026-10-20)
**Related:** [ADR-0096 Deterministic Selection & Identity Freeze](./ADR-0096-deterministic-selection-identity-freeze.md) · [ADR-0097 RegistryHub Architectural Role](./ADR-0097-registryhub-architectural-role.md) · [ADR-0098 Semantic Resolution Participation Model](./ADR-0098-semantic-resolution-participation-model.md) · [ADR-0099 Common Resolution Vocabulary](./ADR-0099-common-resolution-vocabulary.md) · [Trait/Capability Domain Model](../design/resolution/trait-capability-domain-model.md)

---

## Context

ECOS-C's investigations repeatedly encountered four kinds of semantic information participating in capability resolution. Because no ratified vocabulary separated them, programme records risked reading capability declarations, property metadata, policy instruments, and resolved addresses as one undifferentiated "semantic" mass. ECOS-C:4 held the four apart under verification test VT-4; ECOS-C:5 classified the separation as load-bearing in four frames; AD-ECOS-C-5 accepted the four as demonstrated-distinct, independent architectural domains. This ADR formalises that evidenced separation so future tranches align against a ratified domain model instead of re-deriving it from session history.

## Evidence basis (VT-6)

Every claim below is inherited from the ECOS-C evidence chain; locators are recorded in the predecessor records.

- **Four domains held distinct under VT-4** (ECOS-C:4 §4.4 RH-4): capabilities are interpreted by evaluators plus domain selection; traits are interpreted by the trust, precedence, federation, and lifecycle evaluators; constraints narrow and gate; identity addresses and freezes.
- **Domain-differentiated consumption** (ECOS-C:2 §4.2 SR-2, §4.4 SR-4, §4.5 SR-5): fifteen semantic-input families (I1–I15); five surface roles (Producer / Carrier / Interpreter / Arbitrator / Enforcer); trust, precedence, governance, and security operate as enforcement layers while version and namespace operate as semantic inputs with enforcement backings.
- **Trait inventory** (ECOS-C:3 §4.3 TR-3): thirteen trait families (T1–T13) with per-trait source, owner, consumer, and resolution usage recorded; capacity-form traits absent (U-C3-4).
- **Capability consumption** (ECOS-C:2 §4.3 SR-3): protocol verb `runtime_registry.py` L17–19; 35 `capabilities()` consumption sites; persona `selection_profile: "deterministic.lexical"` (`persona/capability_resolution.py` L450–453); provider named-phase chain (`runtime/orchestration_surface.py` L8817–8830); admissibility first-allowed fallback with nine checks (`runtime/admissibility.py` L395–480).
- **Load-bearing separation per frame** (ECOS-C:5 §4.10 FS-3): cognition — capability binding selects among resolved capability IDs while `CapabilityLineage` freezes identity (`persona/capability_resolution.py` L393–410 vs L73–94); registry resolution — the identity-then-validate substrate presupposes the separation (SR-1/SR-5); governance — constraints are enforcement instruments distinct from capability declarations, with the nine capability checks validating *selections* against the envelope (`runtime/admissibility.py` L395–435); plugin architecture — future dependency semantics would express requirements against capabilities/traits distinctly from identity (TR-9; `CapabilityIdentity` composing capability_id + version + family + namespace + source, `persona/capability_resolution.py` L63–68).
- **Authority acceptance** (AD-ECOS-C-5 disposition row 5): capabilities, traits, constraints, and identity are accepted as demonstrated-distinct, independent architectural domains.

## Interpretation (VT-6)

The evidence supports the ECOS-C:6 directive's foundational position. The four domains answer four different questions about a resolution participant:

| Domain | Question answered | Evidenced role in resolution |
|---|---|---|
| **Capability** | What can this thing do? | Declared-support model consumed as appropriateness evidence by evaluators and domain selection |
| **Trait** | What properties does this thing possess? | Describable property consumed by trust, precedence, federation, and lifecycle evaluation |
| **Constraint** | What requirements are imposed? | Policy instrument that narrows candidate space or gates outcomes |
| **Identity** | What thing was selected? | Addressing and freeze substrate: the name by which an entry is resolved and the frozen record of its selection |

The domains participate in common resolution machinery (one pipeline, one contract layer, one enforcement chain) yet are not evidenced as the same semantic domain: no artefact class or code surface merges them, and the frames above show that conflating them would destroy evidenced properties (lineage integrity, replayability, envelope enforcement).

## Decision (VT-6)

1. **Four independent architectural domains are formalised** — Capability, Trait, Constraint, Identity — as defined in the Interpretation table. The formalisation records the evidenced separation; it creates no new mechanism.
2. **Participation without collapse.** The domains share resolution machinery but remain semantically distinct. Where one surface or artefact carries several domain roles (e.g. version metadata acting as semantic input with an enforcement backing, SR-5), classification is per-role-per-use, never per-artefact.
3. **Boundary rules.**
   - Capabilities are declared by providers and consumed as appropriateness evidence; they are not properties (traits) and not requirements (constraints).
   - Traits describe; they do not by themselves select, rank, or gate — selection, ranking (where evidenced), and gating are acts performed by named surfaces upon them.
   - Constraints are imposed by governance, scena envelopes, and policy surfaces; they narrow or gate but never declare support.
   - Identity is produced by selection and freeze; it addresses and freezes but declares neither support nor property.
4. **No collapse without a dedicated ratifying ADR.** Any future change that merges, renames, or re-scopes these domains is an authority act expressed in its own ADR; no such change is made or authorised here (directive VT-4).
5. **Vocabulary binding.** The terms Capability, Trait, Constraint, and Identity in this ADR are the canonical definitions carried into [ADR-0099](./ADR-0099-common-resolution-vocabulary.md) and the mutable design baseline [`trait-capability-domain-model.md`](../design/resolution/trait-capability-domain-model.md).

## Boundaries and non-goals

- No implementation work, runtime modification, refactoring, or behavioural change is authorised or proposed.
- No trait schema, dependency grammar, query language, or capability-advertisement format is defined.
- The HITL3-M cognition estate is consumed as evidence and reference pattern only (its capability-binding vs lineage-freeze distinction is one of the four load-bearing frames); no redesign, relocation, generalisation, or re-platforming of cognition systems is proposed (directive Cognition Protection Rule, VT-5).
- Blueprint-domain questions are out of scope: "blueprint" remains an Undefined Domain Concept per AD-ECOS-C-5 and is neither defined nor mapped here.

## Consequences

- **Positive:** future tranches (ECOS-D plugin dependency semantics; ECOS-E memory/persistence identity; ECOS-F knowledge resolution; ECOS-G flow registration) align against a ratified four-domain model rather than re-inferring separation from history; the ECOS-C:4 domain-distinction record becomes durable architecture.
- **Costs/risks:** none at runtime — this ADR changes no code. A documentation-alignment cost exists where earlier records used "semantic metadata" loosely; such usage is a conformance defect against ADR-0099 going forward.
- **Open bounds carried, unchanged:** capability-ranked lookup at lookup time unevidenced (U-C2-1); capacity-form traits absent (U-C3-4); chord-file dependency grammar unsurveyed (U-C3-2). These bound the domains' evidenced coverage and remain recorded unknowns.

## Alternatives considered

- **One merged "semantic metadata" domain:** rejected — contradicts the evidenced distinction (ECOS-C:4 VT-4) and would destroy the load-bearing properties recorded in FS-3 (cognition lineage integrity; registry identity-then-validate substrate; governance envelope enforcement).
- **Two domains (semantics vs policy):** rejected — capabilities and constraints play distinct roles within a single evidenced decision (the admissibility nine-check validation of selections against the envelope, `runtime/admissibility.py` L395–435), so collapsing them loses that distinction.
- **Deferring formalisation to a future tranche:** rejected — the ECOS-C:6 success condition requires stable architectural artefacts so future tranches stop inferring intent from session logs; the AD-ECOS-C-5 acceptance makes the separation authoritative enough to formalise now.

## Conformance

1. Every architectural claim traces to ECOS-C:1–5 evidence or AD-ECOS-C-5 (VT-1).
2. Future ECOS records use the four domain terms per ADR-0099; per-role classification is applied wherever a surface carries multiple domain roles.
3. Domain-collapse checks remain verification-test material (VT-4 pattern) in future classification records.

---

**Filed:** ECOS-C:6 (ECOS-C — Registry Unification & Semantic Resolution), 2026-10-20; entered as Proposed. Status Ratified — AD-ECOS-C-R1, 2026-10-21. Ratified without amendments; added to the ECOS-C architectural baseline; ADR-0095–0100 now fully ratified.