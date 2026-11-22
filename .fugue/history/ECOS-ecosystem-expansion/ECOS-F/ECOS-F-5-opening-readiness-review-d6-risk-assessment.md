# ECOS-F:5 Opening Readiness Review — D-6
# Risk Assessment (OR-8)

## Status

Inter-tranche review deliverable, produced under the ECOS-F:5 Opening
Readiness Review commission. Read-only: no tranche opened, no
architecture invented, no pause lifted. Evidence-backed only.

---

## Risks Retired by ECOS-F:4

| Risk | Evidence of Retirement |
|---|---|
| Generator scalability (1-class → 42-class realisation) | Single-class starting point matured to 42-class population; first zero-correction cohort delivered at ECOS-F:4:4 (OBS-4:4-A); only narrowly-scoped correction across the tranche (OBS-4:5-A, three-line generator amendment) |
| Contract generation fidelity | Register → Generation → Contract → Validator → Fixture → Certification verified coherent end-to-end (V-01 V-7 SOUND); 426 fields / 259 invariants reconciled non-sampled |
| Persistence verification | 42/42 classes verified individually per-class on all three certified providers (V-01 V-4) — not accepted via family-level inference |
| Provider equivalence | Demonstrated at realised-model level: 401/401 per provider; pairwise + three-way equivalence; 0 divergent outcomes (V-01 V-5 SOUND) |
| Reference enforcement | Declared Target = Generated Target = Runtime Validation Target across 124 edge instances; 0 divergences, 0 unresolved targets (V-01 V-3 SOUND) |
| Composition instability | 0 orphan structures, 0 impossible graphs, 0 unstable compositions, 0 recursive hazards (V-01 V-2 SOUND) |
| Byte stability / determinism | Empty-diff regeneration, deterministic reruns, byte-identical outputs (CP-1 C-2 PASS; V-01 determinism gates) |
| Revision envelope integrity | Envelope [1..11] enforced; version-violation fixtures correctly rejected (CP-1 C-3 PASS) |
| Repository-truth risk at scale | Non-sampled closing inspection; zero shadow implementations; documentation never counted as implementation (CP-1 F-3; V-01) |

## Risks Remaining for ECOS-F:5

| Risk | Basis | Severity for Opening |
|---|---|---|
| Semantic resolution | Ghost identifiers admit at layer-1 (OBS-V-01-D, designed boundary per ADR-0140 D-5); 9 untyped reference surfaces accept any target (OBS-V-01-B); identity fallback register-unmarked (OBS-V-01-E, fail-closed) | MEDIUM — defines F:5's core work; must be commissioned explicitly (condition C-2) |
| Runtime behaviour over a static substrate | Layer-1 is structural only; no runtime-semantic substrate exists yet (ADR-0140 D-5) | MEDIUM — this is the intended F:5 work, not a defect; but no certification boundary for it is recorded anywhere (condition C-1) |
| Graph traversal | Typed-reference graph has 4 components over 42 classes; FB bridge classes connect via untyped references only (OBS-V-01-A); cross-component traversal may depend on untyped surfaces | LOW–MEDIUM — scope-shaping; review recommended before or during charter evaluation (condition C-4) |
| Policy enforcement | Semantic-invariant execution must pass WBS gate G-7 under its owning authority; X-12 estate policy pack consumption deferred to F:5 by recorded determination (OG-4) | MEDIUM — X-12 disposition is due at the opening review/charter evaluation (condition C-3) |
| Orchestration / binary absence | Platform binary is outside ECOS-F scope through F:4 (charter exclusion); no runtime orchestrator exists | ACCEPTED — roadmap schedules runtime/platform surfaces in later tranches; F:5 must not presume it |
| Indirect gen/store coverage | `internal/contract/gen` and `internal/store` carry no direct unit tests; pinned indirectly by determinism gates (OBS-V-01-F, recorded for future consideration) | LOW — disclosed residual risk posture, accepted by V-01; relevant only if F:5 modifies those surfaces |
| Extended repository surfaces availability | TA-01 D-7, ADR-0137 and IA-01 pauses gate sharding/relationships, snapshot/preservation and optimistic-concurrency surfaces | LOW — binds F:5 only if the charter scopes those surfaces; lifts require separate authority acts (D-4) |

## OR-8 Output

```text
Risks retired:        9 substantive risk classes, each with
                      recorded non-sampled evidence
Risks remaining:      7 risk classes carried into F:5; none is
                      closure-blocking at the inter-tranche
                      position; 3 map directly to the conditions
                      raised in D-7 (C-1, C-2, C-3) and 1 to C-4
```

The remaining risks are the *subject matter* of ECOS-F:5, not
obstacles to it — with the single structural gap that no F:5
certification boundary exists to discipline that work (condition C-1).

## End Of D-6
