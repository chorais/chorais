# D8 — Governance Profile Review

| Field | Value |
|---|---|
| Work unit | Plugin Architecture Evidence Preparation Review |
| Deliverable | D8 · Governance Profile Review |
| Status | COMPLETE |
| Date | 2026-10-22 |
| Commission | AUTHORITY-COMMISSION_PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION-REVIEW — Area 8 |
| Boundaries | Evidence only. No design, no ADR authoring, no optimisation, no invention. DP-7: evidence ≠ acceptance. |
| Classification | **Present** · **Implied** (inference labelled) · **Missing** (absence by recorded search) · **Unknown** |

Paths are repository-relative. ECOS-D records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/`.

---

## 0. Referent confirmation (EPA-B → EBA-P)

The commission's "EPA-B" reference is **EBA-P**: `docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md` (+ `docs/adr/ADR-0093-amendment-review-registry-ownership.md`). Authority confirmed the typo interpretation 2026-10-22 ("EPA-B was a typo — yes consider EBA-P as the definitive meaning"); recorded in the commission receipt §3 and `00-COMMISSION-RECORD.md` §3. Not reopened.

## 1. EBA-P governance-relevant content (consumed, cited)

- §2 Host Responsibilities L105–156; §3 Boundary L156–185; §4 Engine Responsibilities — "Engine owns capability" L185–230 (scope note L224–228: a capability requiring its own authority owner within the host → the ADR-0092 six-authority question).
- §8 Onboarding Model L304–349; the amendment review restructured step 7 as **"Registry admission and resolution admitted"**.
- §9 Identity & Replay L349–388; §11 ECOS suitability L402–456 (capability discovery scales within the Host-owned registry; no fourth layer).

## 2. CR-08 parameterised governance carriage (Present)

`require_governance_carriage` — "Governance carriage (CR-08) is parameterised, not removed" (module docstring, `chorais/runtime/delegated_provider.py` L21–29):

| Path | Value | Locator |
|---|---|---|
| Host persona path | pinned **True** — a delegated artefact without an authored governance contract fails loudly | `chorais/runtime/persona_executor.py` L872–893 (call with True at L886–893) |
| CLI Mode B transport | passes **False** under AD-ECOS-D-5-CS-01 — the explicit operator-facing `--provider` invocation is the authorisation; the X.9 gate inside `invoke_provider` remains the enforcement instrument | `chorais/cli/provider_transport.py` L161–171 (docstring), L198–205 (call with False); `chorais/runtime/delegated_provider.py` L58–97 (`execute_delegated_provider_request`) |

Shared mechanism: one delegated-provider execution substrate — "no second pipeline, no shadow path" (`persona_executor.py` L872–882; ECOS-D:5).

## 3. ExecutionContext estate (Present — three contexts + envelope)

| Context | Locator |
|---|---|
| ExecutionContext (assembly execution state) | `chorais/execution/types.py` L70–80 |
| Core runtime ExecutionContext — immutable identity fields (`request_id`, `timestamp`, `persona_id`, `cluster_id`, `assembly_id`) raising `ExecutionContextMutationError`; mutable state containers (`execution_flags`, `memory_state`, `safety_state`, `provider_info`, `logs`, `metadata`); `registry`/`registry_hub` slots; legacy `execution_id`/`trace_id` | `chorais/runtime/context.py` L367–429 (`ExecutionContextBuilder` L568+) |
| Scena run context (immutable, X.8.1.N §5) | `chorais/scena/execution_envelope.py` L72–82 |
| ExecutionContextEnvelope (ECE) — pairs RGE + EffectiveIR governance + admissibility decision | `chorais/runtime/admissibility.py` L304–312 |

## 4. Posture / profile grammar (Present)

- `SafetyPostureCanonical`: forbidden_providers/operations, maximum_retry_limit, maximum_memory_MB, maximum_context_visibility, replay_restricted, trace_redaction_rules, safety_posture_level, floor_security_classes, ceiling_capabilities_forbidden — `chorais/runtime/orchestration_surface.py` L14702–14712.
- `GovernanceBand` with `band_hash` (L14757+); `SecurityClassFloorCeilingCanonical` (L24090+).
- BRANCH-0 X.5.7 posture/profile grammar — recorded baseline (historical CANON blocks not re-cited).
- Runtime admissibility spec: `docs/spec/runtime/runtime-admissibility.md`.

## 5. The authority's questions

| Question | Evidence | Classification |
|---|---|---|
| Can plugins declare governance requirements? | A metadata channel exists (`metadata_extensions` — seven enforced families, `chorais/execution/hub.py` L465–559; DE-3); governance constraints are observed on the orchestration surface, not as plugin metadata | Implied channel / Missing declared surface |
| Can plugins declare governance profiles? | No recorded surface | Missing |
| Can governance influence plugin selection? | Governance-block enforcement gates tool/operation availability by capability requirement ⊆ allowed (`chorais/runtime/admissibility.py` L1668–1694); deterministic-selection seeding from capability requirements (L452–482) — plugin-contributed objects pass through these gates | Present (indirect, class-level) |
| Can governance influence availability? | Default-deny (admissibility L1671); binding-trust mismatch BLOCK X8424 (X.8.4.2) | Present |
| Can plugins be executed under the specific user profile and permissions of the parent caller? | ExecutionContext identity fields are execution-domain (persona/cluster/assembly), not user/permission domain (`chorais/runtime/context.py` L380–385); no caller-profile/permission field in the reviewed dataclass; `safety_state`/`safety_context` are dicts without a recorded caller-permission schema (L392, L405) | Missing (declared field) / Unknown (whether caller identity is carried elsewhere, e.g. ECE/RGE governance metadata) |
| Can admissibility and admission concepts in EBA-P handle this? | Admission machinery exists at the registry layer (EBA-P §8 step 7 "Registry admission and resolution admitted") and at the execution layer (X.8.4.2/X.8.4.5 enforcement surfaces: `chorais/scena/execution_envelope.py`, `chorais/execution/runtime_evaluator_invocation.py`, `enforce_security_posture` per X.8.4.5) | Present machinery; plugin-governance-profile handling Unknown |

## 6. Evidence-quality note

`_compute_governance_band` contains "Placeholder: actual check would verify against bindings; pass" at the floor check (`chorais/runtime/orchestration_surface.py` L15032–15042).

## 7. What remains unknown

1. Whether the seven enforced metadata families (hub.py L465–559) include governance-facing keys — families recorded as enforced; per-family relevance not re-enumerated this session.
2. Whether caller-profile/permission carriage exists in ECE/RGE governance metadata.
3. Whether plugin governance profiles would ride the EBA-P onboarding admission step (§8 step 7) or a new surface.