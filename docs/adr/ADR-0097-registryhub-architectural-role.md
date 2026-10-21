# ADR-0097: RegistryHub Architectural Role

**Status:** Ratified — AD-ECOS-C-R3, 2026-10-21
**Date:** 2026-10-20
**Anchor:** DECOR-ECOS.3 (ECOS-C Tranche Activation)
**Tranche:** ECOS-C — Registry Unification & Semantic Resolution (ECOS-ecosystem-expansion)
**Directive candidate:** ADR-ECOS-C-03 (ECOS-C:6 — Semantic Resolution Foundation Architecture & ADR Formation)
**Consumes:** ECOS-C:1, ECOS-C:1:A, ECOS-C:1:B, ECOS-C:2, ECOS-C:3, ECOS-C:4 work-unit records · AD-ECOS-C-5 (primary evidence: ECOS-C:4 §4.1–4.2 responsibility and non-responsibility matrices; ECOS-C:1:B RC-5/RC-7; ECOS-C:5 §4.4 O3-R4)
**Related:** [ADR-0095 Semantic Resolution Domains](./ADR-0095-semantic-resolution-domains.md) · [ADR-0098 Semantic Resolution Participation Model](./ADR-0098-semantic-resolution-participation-model.md) · [ADR-0099 Common Resolution Vocabulary](./ADR-0099-common-resolution-vocabulary.md) · [RegistryHub Participation Model](../design/registry/registryhub-participation-model.md)

---

## Context

The ECOS-C charter names RegistryHub in O3 ("RegistryHub as the definitive local registry entrypoint for a singular chorais instance"). Before that framing can be evaluated, the estate needs a ratified record of what RegistryHub already is. ECOS-C:4 censused every responsibility evidenced at the hub (thirteen families, H1–H13) and every responsibility explicitly not evidenced (nine families, F1–F9); ECOS-C:1:B classified the hub's convergence behaviour (RC-5/RC-7); ECOS-C:5 assessed O3-R4 as Partially Satisfied; AD-ECOS-C-5 ratified that posture and recorded RegistryHub's convergence role as Proven while its definitive status remains Not Yet Proven. This ADR formalises the evidenced role — no designation, no promotion.

## Evidence basis (VT-6)

**Evidenced responsibilities (ECOS-C:4 §4.1 H1–H13, key locators):**

| # | Responsibility | Key evidence |
|---|---|---|
| H1 | Category-registry composition layer — one registry per category, immutable after construction; plugin-injected categories via `extra_registries` | `execution/hub.py` L191–195, L314–318; builder `discovery.py` L854–856; `categories()` L2406–2410 |
| H2 | Identity-keyed access surface — canonicalize → get_registry → `get_entry` → validation | `execution/hub.py` L377–417; identity-then-validate substrate `registry/base_registry.py` L192–246 |
| H3 | Metadata/contract carriage — X.6/X.7 canonical entry and metadata contracts across the family | `canonical_registry_contract.py` L1–200 head (8-value `RegistryCategory` L39–49; `canonical_hash()` L136–183) |
| H4 | Evaluator-pipeline hosting — X.8.2 evaluators in fixed order | `execution/evaluators/pipeline.py` L54–61 (governance → security → precedence → federation → compatibility → replay_sealing) |
| H5 | X.9 enforcement choke point — last rejection-capable gate before return | `execution/hub.py` L419–463 |
| H6 | Precedence participation — six-layer contract enforced at entry return | `registry_precedence_overlay_contract.py` L17–63; `_enforce_entry_precedence` `hub.py` L516–526; X.8.6.5 `precedence_engine.py` L159–169 |
| H7 | Pipe execution routing family | `execution/hub.py` L1847–2253; chain semantics L2080–2149; `_pipe_caps` L1625–1629 |
| H8 | Provenance host (in-memory chains) | ECOS-C:4 §4.1 |
| H9 | Snapshot host (in-memory) | ECOS-C:4 §4.1 |
| H10 | Cache/trace coordination | ECOS-C:4 §4.1 |
| H11 | Diagnostics surface | ECOS-C:4 §4.1 |
| H12 | Convergence target for independently-entered resolution paths | ECOS-C:1:B RC-7 (convergence = combination: hub pipeline C1, governed coercion C2, CLI extraction C3, chord handoff C4) |
| H13 | Typed termination surface — typed errors, blocked-evaluator errors, unwrap | `execution/hub.py` L360–375, L337–358, L1767–1847 |

**Evidenced non-responsibilities (ECOS-C:4 §4.2 F1–F9):** no trait selection; no capability ranking; no persona-capability resolution; no provider selection; no dependency arbitration; no requirement matching; no trait-expression evaluation; no selection freeze; no registration hosting (zero `register`/`unregister`/`add_entry`/`ingest` definitions on `execution/hub.py`; corroborated by the ECOS-C:3 100-definition hub census finding no traits→identity verb).

**Convergence classification** (ECOS-C:1:B §RC-5): RegistryHub is a composite responsibility — category-registry composition + resolution-enforcement pipeline host + X.9 choke point + termination/unwrap + convergence target — and is explicitly **not** a registry-of-registries and **not** a discovery surface.

**Entry-surface context** (ECOS-C:1:A §RA-6): the hub mediates accessor resolution, but four surfaces resolve outside hub accessors — the legacy deprecated-by-contract path (`execution/factory.py` L37–43, live-wired), the chord stdlib domain (`chord/stdlib/loader.py` L645–649), the CLI RegistryLoader primary path (`cli/registry_loader.py` L161–189), and `_CliScenaRegistry` (`cli/runtime_cli.py` L230–234). RA-7 found no competing authoritative resolution model among them (C-R5-tested: governed handoff, deprecation, and shim patterns).

**Authority posture** (AD-ECOS-C-5): RegistryHub's convergence role is Proven; its definitive-local-entrypoint status is Not Yet Proven; O3-R4 stands Partially Satisfied; criterion (c) determination is reserved to authority.

## Interpretation (VT-6)

Read through the Single Resolution lens (C-R3, interpretive only), the evidence describes a hub whose significance is neither size nor centrality but the fact that the estate's independently-entered resolution paths compose into, and are enforced through, one substrate. The hub hosts evaluation and enforcement, carries metadata and identity access, converges entry surfaces, and terminates typed — while resolution, trust, precedence, and identity authority live in contracts, evaluators, registration guards, and freeze domains (ECOS-C:4 RH-7). The definitive-entrypoint framing of O3 remains partially evidenced: de-facto composition is evidenced; "confirmed definitive entrypoint" status is not (four outside-accessor surfaces; usage share unknown, U-C1-1).

## Decision (VT-6)

1. **RegistryHub is classified as a composite resolution substrate**, comprising: category-registry composition layer (one registry per category, immutable after construction); identity-keyed access surface; metadata/contract carriage; evaluator-pipeline host; X.9 final rejection-capable choke point; precedence-participation surface; pipe execution router; in-memory provenance/snapshot/cache/trace host; diagnostics surface; convergence target; typed-termination surface.
2. **RegistryHub is not:** a registry of registries; a discovery surface; a trait selector, ranker, or arbitrator; a persona or provider selector; a dependency arbiter; a requirement matcher; a registration host; a selection-freeze owner. Absence of these is recorded evidence (F1–F9), not a deficiency finding.
3. **Authority location is preserved per C-R6:** resolution, trust, precedence, and identity authority are not evidenced at the hub; they reside in the contract layer, evaluators, registration guards, and freeze domains. This ADR records that distribution and changes nothing.
4. **Definitive-entrypoint status is not settled by this ADR.** O3-R4 stands Partially Satisfied per AD-ECOS-C-5; the four outside-accessor surfaces remain classified estate facts; criterion (c) determination is reserved to authority. This ADR neither designates nor precludes any future designation.
5. **Convergence behaviour is recorded as the combination model** (RC-7): independently-entered paths participate in shared contracts, shared trust, shared precedence, and a shared enforcement pipeline with deterministic typed outcomes.

## Boundaries and non-goals

- No promotion, demotion, designation, or renaming of RegistryHub is made or proposed.
- No consolidation, refactoring, enhancement, or runtime modification is authorised or proposed.
- No new entry surfaces, contracts, or plugin architecture are defined (ECOS-D boundary).
- Cognition estate untouched (VT-5); no cognition-hub migration proposed in either direction.

## Consequences

- **Positive:** the charter's RegistryHub framing can now be evaluated against a ratified, evidence-derived role record rather than narrative history; ECOS-D–ECOS-H consume a stable responsibility/non-responsibility baseline.
- **Costs/risks:** none at runtime — documentation only. The non-responsibility record is binding context for future design: proposals that would move selection, ranking, arbitration, freeze, or registration into the hub are changes to this baseline and are authority acts with their own ADRs.
- **Open bounds carried, unchanged:** legacy-vs-hub usage share (U-C1-1); plugin-injected registries on the `get_entry` fallback path (U-C4-2); runtime enforcement site of the documented hub→stdlib actor fallback (U-C1A-2).

## Alternatives considered

- **Registry-of-registries classification:** rejected by evidence — the hub holds registries and enforces resolution; it provides no discovery or resolution service over the registries themselves (RC-5).
- **Discovery-surface classification:** rejected — discovery is registry-side and CLI-side (E1–E12 census; `registry query` filters), while the hub's accessors require committed identity.
- **Recording only the responsibilities without the absences:** rejected — the F1–F9 absences are load-bearing boundary evidence; omitting them would leave the role record over-specified.

## Conformance

1. Every responsibility and non-responsibility claim traces to ECOS-C:4 §4.1–4.2 and the underlying locators (VT-1).
2. Owner/host/consumer/authority remain separate classifications throughout (C-R6, VT-3 pattern).
3. No recommendation, designation, or O3 posture language appears in this record beyond the ratified AD-ECOS-C-5 posture restatement.

---

**Filed:** ECOS-C:6 (ECOS-C — Registry Unification & Semantic Resolution), 2026-10-20; entered as Proposed. Status Ratified — AD-ECOS-C-R3, 2026-10-21. Ratified without amendments; added to the ECOS-C architectural baseline; ADR-0095–0100 now fully ratified.