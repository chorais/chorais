# ECOS-E:14 — Runtime Alignment Findings Report

**Work Unit:** ECOS-E:14
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

E14-6 Runtime Alignment Defects. Every outstanding implementation
inventory item is dispositioned: **Remediate / Accept / Route / Retire**,
with evidence. No governance evaluation is performed.

## INV-E13-7 — Registry type/runtime acceptance divergence — REMEDIATED

**Finding:** `MemoryRegistry.register_*` runtime-accepted backend-style
providers (`MemoryBackend`) while its annotations admitted only
`MemoryAdapter`; E:13 tests carried `# type: ignore[arg-type]` comments.

**Remediation (E-S):** `chorais/memory/registry.py`:

- `MemoryAdapterLike = Union[MemoryAdapter, MemoryBackend]` module alias
  (exported in `__all__`), recording that the registry's declared adapter
  type is widened to match its runtime reality.
- `MemoryRegistry(BaseCategoryRegistry[MemoryAdapterLike,
  MemoryCapabilities])`; all `register*`/`_build_entry`/
  `_validate_configuration_requirements` parameters widened; `get()` and
  `select_backend()` return `MemoryAdapterLike`.

**Validation (E-T):** `test_fin_1_inv_e13_7_registry_accepts_both_provider_styles`
registers a legacy `MemoryAdapter` subclass and a backend-style provider in
one registry and retrieves both — **no type-ignore required**. The four
`# type: ignore[arg-type]` comments in `tests/memory/test_capability_runtime.py`
are removed; diagnostics clean on registry and tests.

**Ripple analysis:** capability_runtime stores adapters as `Any` and
duck-types; governance_surface narrows via `hasattr`; hub consumers are
unaffected. Diagnostics clean; full suites pass.

**Disposition: REMEDIATED + VALIDATED.**

## INV-9-8 — Wrong-key read fallback hazard — REMEDIATED

**Finding:** `MemoryRuntime.read_json` on a backend without `read_json`
fell back to retrieval with namespace/key filters; backends that ignore
filters (Redis/Qdrant shapes) could return a *different key's* entry, whose
value was returned as the requested key's value.

**Remediation (E-S):** `chorais/memory/memory_runtime.py` `read_json`
fallback — the retrieved top-1 candidate is used **only when its identity
matches** the requested namespace/key (`metadata` namespace+key, or the
`{namespace}:{key}` id convention); otherwise the read resolves to
not-found (`payload=None`), never another key's value.

**Validation (E-T):** `test_fin_2_inv_9_8_wrong_key_read_returns_not_found`
(filter-ignoring stub returns an unrelated entry → payload is None) and
`test_fin_2_inv_9_8_matching_identity_still_returns_value` (matching entry
→ correct value).

**Disposition: REMEDIATED + VALIDATED.**

## INV-9-8 (declaration leg) — Redis/Qdrant json-CRUD absence — ACCEPTED

Honest absence: neither provider declares `supports_json_crud` and neither
exposes the mechanics. Declaration and mechanics agree. See the
Misadvertisement Remediation Report.

## INV-E13-3 — Prose durability conditions unevaluable — REAFFIRMED

The file provider's prose `durability_conditions` are surfaced as
expression-only facts (E:12) and are **never adjudicated** by the E:13
condition evaluator. This is correct behaviour, not a defect: prose
expressions are outside the machine-evaluable condition grammar, and
adjudicating them would cross the facts/verdicts line. No change.

## INV-E13-5 — File provider delete mechanics-without-declaration — REMEDIATED

`supports_delete: True` declared on the file provider (see Misadvertisement
Remediation Report). The E:13 tests that pinned the loud-absence shape were
repointed to a dedicated stub, preserving their intent.

## INV-9-10 / INV-9-12 — Silent filter discard / silent delete success — VERIFIED HOLDING

Closed in E:13; E:14 re-verified the closures hold after remediation:

- filters without a truthy `supports_filters` declaration fail loudly
  (`E13-CON-003`) — never silently discarded;
- delete executes only through the capability gate and always reports an
  explicit, observable `deleted=True/False` outcome.

## Filter-key coverage asymmetry — ROUTED

All providers declare `supports_filters: True`; the honoured key space
differs per provider (SQLite/Redis/Qdrant: `source`-centric; Faiss:
`namespace`; InMemory/File: all three). A single boolean cannot express
coverage. **Disposition: ROUTE** to implementation inventory as a
vocabulary-expressiveness input for future capability-evolution
consideration (EVO concern; no ADR change).

## Continuity-class declaration gaps — ROUTED

SQLite/Redis/Qdrant/InMemory declare no `continuity_class` despite
substrate characteristics. Continuity facts are provider-authoritative
(Class C); E:14 does not invent provider facts. **Disposition: ROUTE** to
implementation inventory (provider-declaration refinement, non-urgent).

## Disposition summary

| Item | Disposition |
|---|---|
| INV-E13-7 | **Remediated + Validated** |
| INV-9-8 (hazard leg) | **Remediated + Validated** |
| INV-9-8 (declaration leg) | **Accepted** (honest absence) |
| INV-E13-3 | **Reaffirmed** (correct by design) |
| INV-E13-5 | **Remediated + Validated** |
| INV-9-10 / INV-9-12 | **Verified holding** (E:13 closures intact) |
| Filter coverage asymmetry | **Routed** (vocabulary expressiveness input) |
| Continuity declaration gaps | **Routed** (provider declaration refinement) |
