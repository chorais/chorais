# Registry Design Note: Trait / Capability Domain Model

Status: Mutable design baseline (ECOS-C:6 DESIGN-02) — evidence-derived; awaiting authority acceptance
Directive: ECOS-C:6 — Semantic Resolution Foundation Architecture & ADR Formation
Evidence base: ECOS-C:1–ECOS-C:5 records + AD-ECOS-C-5
Vocabulary: ADR-0095 (proposed — domain definitions) · ADR-0099 (proposed — terms)
Scope: The four semantic domains, their boundaries, ownership, and separation concerns.

---

## 1) Purpose and mutability

This document is the mutable architectural baseline for the four semantic resolution domains. It formalises the separation ECOS-C evidenced and AD-ECOS-C-5 accepted (row 5: capabilities, traits, constraints, identity are demonstrated-distinct, independent architectural domains). Any change that merges or re-scopes the domains is an authority act expressed in a dedicated ADR (ADR-0095 §Decision 4).

## 2) The four domains

| Domain | Question answered | Evidenced role | Primary evidence |
|---|---|---|---|
| **Capability** | What can this thing do? | Declared-support model consumed as appropriateness evidence | protocol verb `runtime_registry.py` L17–19; 35 `capabilities()` sites; ECOS-C:2 SR-3 |
| **Trait** | What properties does this thing possess? | Describable property consumed by trust/precedence/federation/lifecycle evaluation | T1–T13 families; ECOS-C:3 TR-3 |
| **Constraint** | What requirements are imposed? | Policy instrument narrowing candidate space or gating outcomes | envelope allowed-sets; X.9 schema checks; `admissibility.py` L395–435 |
| **Identity** | What thing was selected? | Addressing and freeze substrate | name@version keys; `CapabilityIdentity` (`persona/capability_resolution.py` L63–68); uuid5 `execution_id` |

## 3) Domain inventories (evidenced)

**Capabilities:** declared via the runtime registry protocol verb; consumed across persona resolution (selection_profile `deterministic.lexical`, `persona/capability_resolution.py` L450–453, L157–266, L393–410), provider selection (named-phase chain, `orchestration_surface.py` L8817–8830), and admissibility (nine checks, `admissibility.py` L395–480). Capability-ranked lookup at lookup time: not located (U-C2-1).

**Traits:** thirteen families T1–T13 (ECOS-C:3 TR-3), each with source, owner, consumer, and resolution usage recorded; includes `SafetyPostureCanonical` resource-limit traits (`orchestration_surface.py` L14701–14715); capacity-form traits absent (U-C3-4). Consumed by trust, precedence, federation, and lifecycle evaluators; also surfaced operator-side as `registry query` filters (`cli/main.py` L638–675).

**Constraints:** scena envelope allowed-sets, forbidden sets, ceilings; X.9 schema checks; governance evaluator; admissibility gates. Constraints validate *selections* against the envelope — a different role from capability declaration in the same decision.

**Identity:** category name@version keys (identity-then-validate substrate, `base_registry.py` L192–246); chord `namespace.Name@version`; scena `run_id` (ADR-0058); stage `depends_on` (`runtime/scena_executor.py` L562–566); `CapabilityIdentity` (capability_id + version + family + namespace + source); frozen `execution_id = uuid5(scena_id|effective_ir_hash)` (`admissibility.py` L224–234).

## 4) Interaction model (how the domains meet in one decision)

The evidenced decision pattern (ECOS-C:2 SR-1 Hybrid; ECOS-C:3 TR-10):

```
Candidate set (identity-addressed entries)
   → narrowed by traits + constraints (filtering/gating)
   → appropriateness checked against capabilities
   → deterministic selection by a domain engine (recorded policy + tie-break)
   → identity freeze (canonical identity + deterministic envelope)
   → execution / replay / audit against the frozen identity
```

The domains participate in one pipeline (ADR-0098) but remain distinct semantic domains; the freeze stage is where semantic selection becomes identity (ADR-0096).

## 5) Boundary rules

1. Per-role classification: a surface or artefact may carry several domain roles; classification is per-role-per-use, never per-artefact (SR-5 precedent: version metadata is a semantic input with an enforcement backing).
2. Capabilities declare; traits describe; constraints impose; identity addresses and freezes (ADR-0095 §Decision 3).
3. Selection, ranking (where evidenced), and gating are acts performed by named surfaces upon traits/capabilities — the properties themselves do not select (ECOS-C:4 F1–F9: the hub holds no selection/ranking verb).
4. No collapse: any merge/rename/re-scope of domains requires a dedicated ratifying ADR (VT-4).

## 6) Separation concerns per frame (why the separation is load-bearing)

| Frame | Concern | Evidence |
|---|---|---|
| Cognition | Capability binding selects among resolved capability IDs; `CapabilityLineage` freezes identity — conflating them would destroy lineage integrity and replayability | `persona/capability_resolution.py` L393–410 vs L73–94; ECOS-C:5 FS-3 |
| Registry resolution | Evaluators consume traits; compatibility consumes capabilities; the identity substrate addresses — the identity-then-validate model presupposes the separation | SR-1/SR-5; ECOS-C:4 §4.4 |
| Governance | Constraints are enforcement instruments distinct from capability declarations; the nine capability checks validate selections against the envelope | `admissibility.py` L395–435 |
| Plugin architecture (ECOS-D frame) | Future dependency semantics would express requirements against capabilities/traits distinctly from identity; the four-domain separation is the material ECOS-D consumes | TR-9 forms (identity, trait, hybrid); U-C3-2 grammar unsurveyed |

## 7) Ownership boundaries

Ownership follows the evidence (C-R6 separation maintained): producers own declarations (providers, loaders); evaluators own interpretation/enforcement of traits and constraints; domain engines own selection; freeze domains own identity freezing (orchestration/persona/admissibility); the hub owns none of the semantic acts — it carries, hosts enforcement, converges, and terminates typed (ADR-0097).

## 8) Open bounds (carried, unchanged)

U-C2-1 (lookup-time ranking), U-C3-2 (chord dependency grammar unsurveyed), U-C3-4 (capacity traits absent), U-C2-3 (full consumer set of `required_tool_capabilities`).

---

*Mutable baseline — ECOS-C:6 DESIGN-02. Amendments via governance; decision records live in ADR-0095/ADR-0099 (proposed, awaiting ratification). Cognition estate consumed as evidence/reference only (Cognition Protection Rule).*