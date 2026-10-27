# D3 — Capability Advertisement Review

| Field | Value |
|---|---|
| Work unit | Plugin Architecture Evidence Preparation Review |
| Deliverable | D3 · Capability Advertisement Review (incl. authority's capability-operator analysis) |
| Status | COMPLETE |
| Date | 2026-10-22 |
| Commission | AUTHORITY-COMMISSION_PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION-REVIEW — Area 3 ("one of the most important areas") |
| Boundaries | Evidence only. The §4 analysis is an assessment of recorded evidence with labelled inferences — **not a design proposal and not an adoption**. DP-7: evidence ≠ acceptance. |
| Classification | **Present** · **Implied** (inference labelled) · **Missing** (absence by recorded search) · **Unknown** |

Paths are repository-relative. ECOS-D records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/`.

---

## 1. What capabilities currently are

- **Present:** 35 `capabilities()` implementations in 4 incompatible shapes across the estate (ECOS-D:3 census).
- **Present:** two disjoint catalogues — runtime string-sets (enforced) vs the ADR-0068 Proposed `capability.<verb>.<variant>` vocabulary (docs-only) (ECOS-D:3).
- **Present:** the hub reads declarative `metadata_extensions["capabilities_contract"]` (`chorais/execution/hub.py` L2521–2549) and a typed `PipeCapabilityContract` (hub.py L1627–1637).
- **Present:** `RuntimeRegistry` protocol exposes shape-only `capabilities()` (`chorais/execution/runtime_registry.py` L9–49).

## 2. How capabilities are advertised and consumed

**The constraint channel (`required_tool_capabilities`):**
- Exactly 2 production consumers, both in `chorais/runtime/admissibility.py`: deterministic-selection seeding (L452–482) and governance-block enforcement (L1668–1694; requirement ⊆ `allowed_tool_capabilities`; default-deny at L1671; permissive coercion `_to_string_set` L1939–1956).
- **Zero producers:** no chord-language authoring surface exists; the channel is enforced-but-unauthored (fixtures only) — ECOS-D:3 CA-1.

**Sibling constraint keys (same enforcement family):** `required_plugin_compatibility_classes`, `floor_security_classes`, `ceiling_capabilities_forbidden` on `SafetyPostureCanonical` (`chorais/runtime/orchestration_surface.py` L14702–14712). `required_plugin_compatibility_classes` is the plugin-relevant sibling (ECOS-D:3).

**The envelope channel (`ProviderCapabilityEnvelope`):** zero construction sites; the provider-path admissibility wiring site is unlocated — both **Unknown** (ECOS-D:3 CA-2 pair).

## 3. Can plugins advertise capabilities?

- **Implied (labelled):** yes, mechanically. An object supplied by a plugin can implement `capabilities()` (the 35 implementations include provider/registry objects reachable via the two plugin tiers), and `metadata_extensions["capabilities_contract"]` is read by the hub from plugin-contributed metadata (hub.py L2521–2549). Basis: ECOS-D:1 two-tier injection + ECOS-D:3 hub reading.
- **Missing:** no uniform plugin-level capability advertisement contract; no authoring surface (CA-1); no binding between runtime string-sets and the ADR-0068 Proposed catalogue.

## 4. Can capability expressions become plugin dependency expressions?

Authority's example: `Requires: vector-storage` instead of `Requires: qdrant-client`.

**Framing.** The commission asks whether this is Useful, Implementable, and Architecturally sound. What follows assesses recorded evidence against those three questions. Every statement beyond recorded evidence is labelled as inference. Adoption is an authority decision and is not made here.

### 4.1 Useful — assessment

- The constraint channel already expresses **class-level requirements** with subset-test enforcement (`chorais/runtime/admissibility.py` L1668–1694). Class-level expression is existing, enforced semantics; identity-level expression (`name@version`) is the existing grammar channel (ECOS-D:2 TR-9).
- **Inference (labelled):** a `vector-storage`-class requirement decouples the consumer from the provider identity. This matches the direction of the ratified Common Resolution Vocabulary (ADR-0099, binding baseline) and avoids the recorded identity-coupling costs in the dependency grammar (DE-4 range absence; DE-5 trait-clause exclusion). Usefulness follows from recorded enforcement plus these recorded costs.

### 4.2 Implementable — assessment

Machinery present:
- String-set subset enforcement (admissibility L1668–1694).
- Deterministic-selection seeding from capability requirements (admissibility L452–482).

Blockers recorded:
- Zero authoring surface (CA-1) — nothing writes `required_tool_capabilities` in production.
- Allow-list population state is part of the CA register (ECOS-D:3) — `allowed_tool_capabilities` population is not evidenced as populated.
- Permissive coercion `_to_string_set` at the enforcement edge (L1939–1956) — CA-5.
- 4 incompatible `capabilities()` shapes — no canonical advertisement shape.
- No vocabulary binding between runtime string-sets and the ADR-0068 Proposed catalogue (two disjoint catalogues, ECOS-D:3).

**Inference (labelled):** implementable within the existing enforcement machinery; each blocker above is a recorded gap the ADR would need to disposition.

### 4.3 Architecturally sound — boundary facts recorded

The following ratified boundaries constrain any capability-operator dependency channel:

1. **ADR-0100 A5** — no generic Trait→Identity resolver (binding). A capability requirement must not be resolved *into* an identity reference; it remains a constraint over a class.
2. **ADR-0100 §Decision 3 no-collapse rule** (binding) — a capability dependency must not collapse into the identity domain.
3. **ADR-0096 deterministic selection & identity freeze** (binding) — if capability requirements influence selection, they participate deterministically *before* freeze; the recorded seeding site (admissibility L452–482) already exhibits capability requirements participating in deterministic selection.
4. **DE-5 (ECOS-D:2)** — trait clauses were deliberately excluded from the chord dependency grammar (by design). A capability-operator dependency expression would therefore enter through a channel **other than** chord `depends_on`, or would require an authority decision to amend that recorded boundary.
5. **ADR-0095 semantic resolution domains** (binding) — resolution is identity-keyed across domains; capability-class constraint is not currently a resolution domain.

**Inference (labelled):** the recorded baseline is *consistent with* a capability-class requirement channel that (a) is authored outside the chord grammar, (b) participates in deterministic selection before freeze, and (c) never resolves into identity. Whether that is *sound for the ecosystem* is an authority determination; the evidence identifies exactly which ratified boundaries such a channel must respect.

### 4.4 Can capability operators drive dependency resolution?

- **Present:** capability requirements already influence deterministic selection (seeding, admissibility L452–482) and gate availability post-selection (governance block, L1668–1694).
- **Unknown:** whether capability operators can drive *resolution* in the ADR-0095 sense (registry resolution domains). No recorded mechanism resolves by capability class today; the fallback path resolves by name only (`chorais/execution/hub.py` L395–417).

## 5. Cross-references

CA-1…CA-6 (ECOS-D:3 §6) are designated Plugin-Architecture ADR inputs (AD-ECOS-D-CLOSE-REVIEW-01 §U-C Review / §Successor Posture). This deliverable adds no new register entries.

## 6. What remains unknown

1. The CA-2 pair: `ProviderCapabilityEnvelope` construction sites (zero found); provider-path admissibility wiring site (unlocated).
2. Whether `allowed_tool_capabilities` will be posture-declared, plugin-declared, or authority-declared.
3. Whether resolution-by-capability is wanted at all (authority question — §4.4).
4. Whether the ADR-0068 Proposed vocabulary becomes binding, is replaced, or is unified with runtime string-sets.