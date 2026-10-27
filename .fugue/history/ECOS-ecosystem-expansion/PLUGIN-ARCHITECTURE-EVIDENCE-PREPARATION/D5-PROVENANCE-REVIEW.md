# D5 — Provenance Review

| Field | Value |
|---|---|
| Work unit | Plugin Architecture Evidence Preparation Review |
| Deliverable | D5 · Provenance Review |
| Status | COMPLETE |
| Date | 2026-10-22 |
| Commission | AUTHORITY-COMMISSION_PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION-REVIEW — Area 5 |
| Boundaries | Evidence only. No design, no ADR authoring, no optimisation, no invention. DP-7: evidence ≠ acceptance. |
| Classification | **Present** · **Implied** (inference labelled) · **Missing** (absence by recorded search) · **Unknown** |

Paths are repository-relative. ECOS-D records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/`.

---

## 1. What provenance metadata a plugin could carry (evidence-derived)

| Provenance field | Where observed | Locator |
|---|---|---|
| `source_type` | `DiscoverySecurityMetadata` | `chorais/discovery_security_gate.py` L93–103 (classification L11–22) |
| `discovery_mechanism` | `DiscoverySecurityMetadata` — "Propagates through overlays, merges, and effective IR construction" | `chorais/discovery_security_gate.py` L93–103 |
| Trust metadata (trust_level, trust_reason, signature_status, signature_algorithm, tamper_status, loader_layer) | `DiscoverySecurityMetadata` | `chorais/discovery_security_gate.py` L93–103 |
| `federation_trust_anchor` | `DiscoverySecurityMetadata` | `chorais/discovery_security_gate.py` L93–103 |
| Registry-entry provenance marker | Present in the intake pipeline; **dropped** at the boundary adapter | `chorais/execution/registry_entry_boundary_adapter.py` L105–119 (ECOS-D:4) |
| Provider provenance event chain | `ProviderProvenanceEngine` HMAC-SHA256 event chain with verify | `chorais/providers/provenance.py` L48–58, L125–135, L173–185 |
| Fallback-fabricated provenance | `workspace` hardcoded in fallback entry synthesis | `chorais/execution/hub.py` L395–417 (ECOS-D:4 FB-2/FB-3) |

## 2. What provenance results carry

- **Present:** chord IR provenance tags `is_injected`, `tag_derived`, `strip_injected_values` (`chord/ir/types.py` L215–244; ECOS-D:7).
- **Present:** ADR-0100 Provenance Identity category — `canonical_hash` (ADR-0100 L35–111).
- **Present:** Lineage identity — `lineage_digest` sha256 (ADR-0100 L35–111).

## 3. What survives plugin boundaries

- **Persona exits:** injected values are stripped (`effective_builder` L2253; `raising.py` L106–118; hydration L781–794) — ECOS-D:7.
- **Assembly/cluster/scena envelope exits:** attach-only — **no strip caller** (grep-verified in ECOS-D:7; the C-2 gap).
- Two exit policies exist where the domain implies one (ECOS-D:7 P-1).
- **P-4 unification:** specified, not performed; timing is an open authority decision, deferred (AD-ECOS-D-CLOSURE-REVIEW-01 §P-4; ECOS-D:7 P-4).

## 4. Where the current asymmetries are

1. **Strip asymmetry by exit type:** persona exits strip injected values; assembly/cluster/scena envelope exits do not (C-2 gap) — the same provenance tag has different survival by exit path.
2. **Strictness asymmetry by path:** federated paths BLOCK on missing provenance (X.8.4.5 spec: "federated provenance missing → BLOCK"), while the local fallback *fabricates* provenance (`workspace`, hub.py L395–417).
3. **Propagation asymmetry:** the boundary adapter drops the provenance marker (`registry_entry_boundary_adapter.py` L105–119) while `DiscoverySecurityMetadata.discovery_mechanism` claims propagation "through overlays, merges, and effective IR construction" (`chorais/discovery_security_gate.py` L93–103) — a recorded boundary where propagation is not maintained.
4. **System asymmetry:** web plugins carry integrity-adjacent metadata (ETag derived from manifest hash) but no provenance fields (`docs/spec/test_plugin_hot_reload_x27.md`).

## 5. Registry provenance baseline

- **Present:** spec pair `docs/spec/registry/` — registry-provenance + registry-serialization (canonical interface/invariants pairs).

## 6. What remains unknown

1. Whether plugin-level provenance (origin distribution, install context) will become first-class.
2. Whether the provenance marker dropped at the boundary adapter is intentional — the register records the finding; intent is not recorded (PB register).
3. Whether P-4 unification lands in late ECOS-D, ECOS-I, or the successor ADR (open authority timing decision).

## Cross-references

PB-1…PB-3 (ECOS-D:7) are designated Plugin-Architecture ADR inputs; P-4 decision (a)/(b)-style framing lives in ECOS-D:4 §5 (intake) and ECOS-D:7 (strip unification).