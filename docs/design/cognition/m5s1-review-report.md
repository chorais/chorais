# M.5.1 Review Report — Persona Materialisation

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-01 |
| Tranche | HITL-3 / Batch M — M.5 (Cognition Activation), stage M.5.1 review |
| Status | REVIEW COMPLETE — RECOMMENDATION: **ACCEPT WITH OBSERVATIONS** |
| Mode | Investigation and assessment only — no code, test, documentation, or ADR mutation performed by this review. |

> **Path convention.** All paths are repository-relative; line references verified against the
> working tree on 2026-10-01. Review basis: `m5s1-implementation-report.md`; authorisation:
> M.5 Authorisation Package; discovery artefacts: `m5-discovery-report.md`,
> `m5-decor-analysis.md`, `m5-conflict-register.md`, `m5-ebap-conformance-assessment.md`,
> `m5-candidate-structure.md`.

---

## 1. Review Basis

Materials reviewed, with every load-bearing claim re-verified against the current tree:

| Artefact | Location |
|---|---|
| M.5.1 Implementation Report | `docs/design/cognition/m5s1-implementation-report.md` |
| M.5.1 test suite (23 tests) | `tests/test_hitl_3_batch_m_m5s1_materialisation.py` |
| Mutation surface 1 (adapter derivation) | `cognition/registry/chord_adapter.py` |
| Mutation surface 2 (hydration feed) | `chorais/cli/runtime_cli.py` |
| Validation artefacts | `tests/results/HITL-3/Batch-M/testsuite-m5s1*.json` |
| Session log entry | `conversation_history/HITL-3/Batch-M/session-log.md` §19 |

Verification method: direct read of both mutation surfaces and their consumers; the
derivation helpers (`_derive_weights` :50–77, `_derive_behaviour_config` :80–98,
`_derive_hooks_config` :101–121, `_derive_memory_spec` :124–154), the rebuilt persona
builders (`_persona_model_payload` :157–196, `_persona_model_payload_from_ir` :234–262),
the untouched cluster builders (`_cluster_model_payload` :198–215,
`_cluster_model_payload_from_ir` :265–279), and the hydration feed
(`_load_effective_ir_parts` :190–239, `_scena_persona_effective_ir` :258–280,
`run_runtime_pipeline` hydrate call :368–375) were all inspected in place.

---

## 2. M.5.1 Acceptance Questions

### 2.1 Has hydration fidelity been repaired? (CR-16 / WS-G #12)

**Yes — verified.** The sole production hydration caller now feeds the scena's
co-declared persona through the effective builder:

- `chorais/cli/runtime_cli.py:368–375` — `run_runtime_pipeline` passes
  `persona_effective_ir=_scena_persona_effective_ir(effective_ir, file_ir)` to
  `RuntimeHydrationLayer.hydrate` (the K.4 kwarg), closing the CR-16 seam where the
  authored cognition previously died at hydration.
- `_scena_persona_effective_ir` (:258–280) matches the scena's first persona `uses`
  dependency against co-declared personas via `canonical_entity_key` and returns `None`
  when absent — external persona references keep the exact Batch I payload-only shape
  (asserted by `test_external_persona_keeps_batch_i_payload_only_shape`).
- The public contract `load_effective_ir` is preserved through the
  `_load_effective_ir_parts` refactor (asserted by
  `test_load_effective_ir_public_contract_preserved`).

This executes the pre-recorded MP-6 disposition exactly as written
(`m3-mutation-proposals.md`). No hydration-layer semantics were altered.

### 2.2 Has adapter hardcoding been reduced, removed, or otherwise addressed? (R11 #5 / WS-G #11)

**Removed on the persona path — verified.** The four fabricated persona-payload constants
(weights `{"base": 1.0}`, `default` behaviour mode with `{"user_intent": "analysis"}` trigger,
`pre_persona`/`post_persona` hooks, `working_set` memory) no longer exist in either persona
builder. Both builders now derive from the declared cognition fields and omit the surface
when undeclared (`chord_adapter.py:184–194` and `:251–261` conditional carriage):

- Derivation is engine-contract-anchored (D-1…D-4 rules map each derived shape onto the
  consuming engine's live contract: `weights/engine.py:120–147`,
  `behaviour/engine.py:53–81`, `hooks/runtime.py:124–151`, `memory/manager.py:119–143`).
- Semantic violations fail loudly at materialisation (`ChordAdapterError`, a `ValueError`
  subclass) — the M-S9 repair family.

**Correctly NOT addressed:** the cluster builders retain the same defect class
(`_cluster_model_payload:209–215`, `_cluster_model_payload_from_ir:275–277` — verified
byte-identical fabrication). This is the §16.25.2 cluster deferral operating as ruled;
recorded as O-1, not an M.5.1 defect.

### 2.3 Can a valid stdlib persona now be materialised into a complete cognition representation?

**Yes.** Three materialisation paths are proven by the M.5.1 suite: the stdlib-IR path
(`TestGoldenIRPathMaterialisation`), the delegated resolution path
(`TestGoldenDelegatedPathMaterialisation`), and the chord effective path
(`TestGoldenEffectivePathMaterialisation`). A declared persona (e.g. the stdlib analyst,
`standard_library/personas/core/analyst/1.0.0/analyst.chord`) materialises with derived
weights (`logical_structure` 1.0 / `consistency_checking` 0.9 / `argument_decomposition`
0.8), derived `active_modes` behaviour carriage, verbatim declared hooks, and derived
memory fields — and the derived surfaces compose through the live subsystem engines
without error (`TestEngineCompatibility*`).

### 2.4 Has materialisation improved without altering grammar, runtime ownership, or EBA-P boundaries?

**Verified on all three axes.** The mutation inventory (§3 of the implementation report)
contains exactly two production files plus one test file; grammar/EBNF, ProviderIR,
ProvenanceIR, stdlib sources, delegation contracts, registry resolution, orchestrator,
provider surfaces, memory engines, arbiter, prompt builder and renderer are untouched.
Runtime ownership is unchanged: Chorais still owns identity/governance/registry; the
adapter remains Boundary translation; the engine still owns capability. Detail in §3/§4
below.

### 2.5 Did any new conflicts emerge?

**No new conflicts.** Six observations were recorded (O-1…O-6, §7 of the implementation
report); all are pre-existing conditions surfaced — not created — by the stage, and all
carry deferrals that respect existing rulings (§16.25.2, DP-6, standing retirement
principle). The known tension between declared typed triggers and the engine's
string-equality trigger model is not new (M.3 finding); M.5.1 resolved it correctly by
non-inventing carriage (D-2, §2.6 of the implementation report) rather than by
fabricating projection semantics.

---

## 3. Mandatory EBA-P Review

Re-confirmed against ADR-0093 as amended:

| Layer | Owner of | M.5.1 position | Verdict |
|---|---|---|---|
| **Host owns authority** | identity, governance, registry, orchestration, persistence, replay | Identity, governance metadata, and registry resolution untouched; hydration feed is a host-side (Chorais CLI/runtime) concern; no authority surface moved | ✅ intact |
| **Boundary owns translation** | contracts, validation, transport, materialisation, versioning | `chord_adapter.py` IS the boundary translation surface: declared Chord semantics → engine-native `Mapping[str, Any]` primitives (R-G primitive boundary via `_map_fields` preserved); the derivation helpers sharpen exactly this responsibility — translation derived from declared source rather than fabricated | ✅ intact (strengthened) |
| **Engine owns capability** | execution, resolution, transformation, reasoning, engine-specific behaviour | Engines consume their own contracts unchanged; no engine semantics were redefined; behaviour *consumption* was not activated | ✅ intact |

**No implemented change moved responsibility across those boundaries.** The one nuance
worth stating: derivation places *materialisation fidelity* logic inside the Boundary
layer (correct — materialisation is Boundary-owned per ADR-0093), and deliberately does
not place it in the engines (the engines keep consuming their contracts verbatim).
D-2's non-projection of typed triggers means the engine's trigger model is unchanged —
behaviour activation remains engine capability for a future ruling.

---

## 4. Mandatory Registry Review

Re-confirmed against the ADR-0093 registry amendment:

| Registry concern | M.5.1 position |
|---|---|
| Registry ownership (Host) | Unchanged — no registry surface modified |
| Capability registry / discovery / admission | Unchanged — no new capability category, no admission logic |
| Entity lookup / precedence | Unchanged — `cognition/registry/resolve.py` untouched; the adapter change is downstream translation of an already-resolved declaration |
| Reference ownership | Unchanged — `canonical_entity_key` consumed, not redefined |

**Zero unauthorised registry changes.** The hydration feed resolves the persona through
the existing single resolver path; the adapter mutates neither discovery nor precedence
nor admission.

---

## 5. Validation Review

### 5.1 What was proven

- Scoped validation green: 190 passed + 21 subtests across 16 files spanning every
  touched surface and its direct consumers (implementation report §5.1).
- Batch-M stage regression wave green: 592 passed + 409 subtests — the delegated bridge
  (S5/S7 golden+dark), determinism-identity (S4), and provider-authority (S8) surfaces
  all green with derived persona surfaces flowing through resolution (§5.2).
- Full-suite regression green under the ratified terminal configuration, two-run chain:
  run 1 17,951/17,952 (single x499 contention failure), rerun **17,956/17,956 + 17
  standing skips** (§5.3).
- Test-count accounting exact: 17,933 → 17,956 = **+23**, precisely the new suite; zero
  tests removed, zero weakened (§5.3).
- Rollback path documented as reverse-apply per the ratified S5 git-HEAD-drift caveat;
  no destructive git operations (§6).

### 5.2 What remains assumed

- That the derived surfaces compose correctly for *arbitrary* valid personas beyond the
  tested analyst/delegated fixtures (engine-compatibility is proven per-surface; broad
  persona-population coverage arrives with M.5.2's any-stdlib-persona acceptance test).
- That hydration fidelity holds for scena fixtures beyond the Batch I/K.4 shapes (O-5
  records that only newly co-declared files gain the embedded persona).

### 5.3 What remains untested

- Provider execution (M.5.3), consensus/arbitration activation on real outputs (M.5.4),
  trigger evaluation semantics (behaviour-activation ruling), cluster path (§16.25.2),
  memory write-path (DP-3). None of these are M.5.1 scope.

### 5.4 What requires follow-up

| Item | Disposition |
|---|---|
| **D-2** — behaviour trigger carriage | Implemented position is evidence-correct (non-inventing carriage; alternatives would fabricate or deactivate). Activation of trigger evaluation is a future behaviour-activation ruling. **Presented for tech-lead ratification — not self-granted.** |
| **D-5** — governance-spec parity for the IR path | Recorded as O-4; correctly not implemented in M.5.1 (outside authorised scope). Natural candidate for a small follow-on mutation with explicit ruling. **Presented for tech-lead ratification.** |
| **D-x499** — run-1 contention classification | Two-run chain (standalone 5/5; identical-config rerun fully green) matches the ratified L-R3 protocol and the S2/S8 precedent. **Presented for tech-lead ratification.** |
| O-2 — five adapter-adjacent fabricated-constant surfaces in cognition tooling | Deferred; natural DP-6/M.5.5 candidates under the standing retirement principle (caller/purpose/connection evidence before any disposition). |
| O-3 — `verification.txt` pins the retired fabricated shape | Inert (no producer/test consumer); amend only if a future consumer appears. |

---

## 6. Tranche Decision

**ACCEPT WITH OBSERVATIONS.**

Evidence: all five acceptance questions answered affirmatively with verified file:line
evidence (§2); EBA-P boundaries intact with the Boundary layer strengthened (§3); zero
registry changes (§4); validation green with exact +23 accounting and a two-run full-suite
chain (§5); no new conflicts; six observations recorded with ruling-consistent deferrals;
three ratification items (D-2, D-5, D-x499) properly presented rather than self-granted.

The observations are recorded and none is blocking. The acceptance is conditional on
nothing; the ratification items ride the normal pause-review flow.

**Tranche status update:** M.5.1 — COMPLETE, ACCEPTED (with observations O-1…O-6;
ratification items D-2/D-5/D-x499 open for tech-lead ruling at the M.5.2 pause).

---

## 7. M.5.2 Authorisation

Per the directive's conditional authorisation ("If and only if M.5.1 is accepted,
M.5.2 is authorised"), M.5.1 is accepted and **M.5.2 (Prompt Projection and Provider
Request Assembly) commences** under the directive's binding constraints:

- Objective: Persona → materialised cognition model → prompt builder → prompt projection
  → provider request, for any valid stdlib persona — **requests only**.
- DP-1 binding: provider authority remains owned by `invoke_provider`; no execution path,
  no transport path, no retries, no fallback, no provider invocation, no shadow execution.
- Activation and hardening of the existing projection chain — no prompt-architecture
  redesign, no persona redesign, no provider-architecture redesign.
- Critical acceptance test: any valid stdlib persona produces a provider-ready request
  artefact preserving D-8 identity, D-7 replay metadata, governance metadata, routing
  metadata, and query lineage — without provider execution.

Execution of M.5.2 is recorded separately in the M.5.2 implementation report
(`m5s2-implementation-report.md`) and session log §20. **Pause upon M.5.2 completion —
no self-authorisation of M.5.3.**

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu) — HITL-3 / Batch M tranche review
**Scope:** M.5.1 acceptance review and M.5.2 authorisation acknowledgment; no mutations performed by this review.
