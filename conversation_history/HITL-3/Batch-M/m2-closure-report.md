# Batch M — M.2 Closure Report (Unified IR Pipeline)

- **Tranche:** HITL-3 / Batch M
- **Phases:** M.2.0 (IR State-of-the-Union — CLOSED, ratified) → M.2.1 (IR unification implementation — COMPLETE)
- **Tech lead:** Calum (figurativelycthulhu) · **Executor:** Zed (GC)
- **Date:** 2026-09-28
- **Status: M.2 CLOSED — C-Q7 rerun received GREEN (17,443/17,443, 269.40s, §8.1); reconciliation clean vs recorded baseline (zero unexplained delta, §8.1); XM8 403/403 (epoch HITL-3-BATCH-M); x8133 fix + regression guard verified (§14.17.5). M.3 AUTHORISED TO COMMENCE — awaiting opening directive**
- **Standing rules in force:** M-S1 · M-S4 · M-S7 · M-S8 · M-S9 · C-Q1 · C-Q4 · C-Q6 · C-Q7
- **Records:** session log `conversation_history/HITL-3/Batch-M/session-log.md` §14.1–14.16;
  M.2.0 deliverables under `docs/design/ir/`; R-H draft `docs/design/ir/round-trip-contract-draft.md`.

---

## 1. Scope executed (M.2.1 ledger)

| Item | Ruling | Outcome | Record |
|---|---|---|---|
| P6 IR hygiene — `AsBlockIR` retired, `PipeCallIR` alias retired, `__all__` drift repaired | R-F | COMPLETE | §14.5.1 |
| P1 twin renames — pipeline_v2 `PersonaIR`→`PersonaResolutionRecord`, `AssemblyIR`→`AssemblyLoweringBundle` | R-B | COMPLETE | §14.5.2 |
| P3 on_error repair — D-1 semantic degradation fixed via `TRANSITION_KIND_TO_CANONICAL_TYPE` mapping table + 11 rebuild sites + `_normalise_predicate` goto branch + contract pins | R-C | COMPLETE | §14.5.3 |
| x8133 triage (C-Q4 interim) | C-Q4 | TRIAGED — monitor (§6 below) | §14.5.4 |
| R-A option (c) — unmask silent V2 exception paths (chord_runner, debug_cli) | R-A(c) | COMPLETE — V2 remains Broken/Shadow/Non-authoritative | §14.5.5 |
| Pre-R-D evidence snapshot checkpoint | M-S7 | CLOSED | §14.6 |
| R-D item 1 — chorus validation-preserving extraction (`_validate_chorus_semantics`; per-assembly builds retained as validation carrier per Q-M2.1-2; `ChorusEffectiveIR` retired from production path; bridge-retirement + raise-fidelity contract pins ×7) | R-D + R-D.1 | COMPLETE | §14.7–14.8 |
| R-D item (b) — `chord/ir/inheritance.py` whole-module retirement + sole consumer test | R-D | COMPLETE | §14.9 |
| R-D item (a) — mirror-family consolidation: 11 Effective mirror dataclasses → aliases to authored twins | R-D | COMPLETE | §14.10 |
| R-D item (c) — `EffectiveAssemblyIR` → `AssemblyEffectiveIR` rename (69 files; M-S8 inventory; collision- and substring-safe) | R-D | COMPLETE | §14.11 |
| R-E.1 — `ProviderRegistryEntry` ≡ `ProviderRegistryRecordV1` merge (canonical V1 record; public-name alias preserved for x140 freeze surface) | R-E | COMPLETE | §14.12 |
| R-E.2 — R3 `ProviderRegistry` retirement + R3-entangled cluster (`ProviderInvoker`, global accessors) + test references | R-E | COMPLETE | §14.12 |
| R-E.3 — R1 `ProviderRegistry(ABC)` deprecation recorded in code + docs | R-E | COMPLETE | §14.12 |
| R-E.4 — dead `ExecutablePlanBuilder.provider_registry` field deleted (never read; 4 construction sites updated) | R-E | COMPLETE | §14.12 |
| R-G — `ValueIR.provenance` Literal typing; `Mapping[str, Any]` cognition boundary contract documented; `value_ir_to_primitive` re-homed to `chord/ir/types.py`; derived provenance tagging in `merge_cognition_and_config`/`_merge_value` | R-G | COMPLETE | §14.13 |
| R-H — round-trip contract DRAFT package (field-survival matrix; chain-join J-subset + X-register; predicate mapping clauses P1–P5; unknown-resolution notes RS-U2/U3/U4 + N1–N3; C-Q6 review checklist) | R-H | DRAFT COMPLETE — **no enforcement; C-Q6 return** | §14.14 |

**Mutation gate:** all sanctioned mutations executed; no unauthorised mutation
occurred. M.2.1 mutations are CLOSED pending closure approval; any further IR
mutation requires new authorisation (M-S7).

---

## 2. Verification summary

- **Per-phase targeted suites:** all green at execution time (see §14.5–14.14
  records; e.g. R-C 5109 snapshot/golden regeneration verified to produce
  exactly the ratified mapping drift; R-D(1) 7 contract pins + 247 builder
  suites; R-D(c) 9732-pass full unit sweep; R-E 166+132; R-G 239 targeted +
  9732 sweep).
- **Final full sweep (post-R-G):** `tests/unit/` (complete tree) + Batch-M
  contract tests ×3 + Batch K/I runtime/hydration/CLI/diagnostics suites +
  `tests/examples/` + xm7 full-system + sdk golden files — **9732 passed,
  1 skipped** (pre-existing skip), 248 subtests.
- **Reconcile-lint guards:** `scripts/reconcile_grammar.py --check` PASS —
  persona pin 47, reserved words 104, mapKey 92, colon 79/79, orphans none,
  heredoc parity (single pre-existing informational warning, present since
  M.1).
- **XM8 lockdown (post-re-pin, §14.17.3):** re-pin EXECUTED — epoch advanced
  `ir_version` X.M.3 → `HITL-3-BATCH-M`, 38 sanctioned re-pins, 2 pruned
  (inheritance.py + pyc artefact); audit **403 pinned / 403 matching / 0 stale
  / 0 missing**; lockdown test 3 passed / 409 subtests. `scena_version`
  deliberately NOT advanced (§3.3).

---

## 3. Ratification flags for tech-lead decision

### 3.1 R-C interpretation note (kind-less transitions)

Recorded interpretation (§14.5.3), offered for closure ratification: the ruled
table row `default→always` is realised as the pre-existing predicate
fall-through; **kind-less transitions retain canonical type `"default"` and
never become `"always"`** at the canonical layer. This preserves condition
expressions on expansion-synthesised transitions (M-S9) and avoided mass
golden churn. The strict-table alternative (`default`→`always` re-typing)
remains a one-row change if the tech lead disagrees. The R-H draft §5.1
records this as contract clause P1's synthesised-kind row.

**Ratified (§14.15, 2026-09-28): APPROVED — authoritative R-C interpretation.**
Kind-less transitions → `"default"`, **never** `"always"`. This is the
authoritative interpretation of the mapping contract and is carried into all
future round-trip contract work (R-H draft §5.1 annotated).

### 3.2 phase8b9 residual failures — disposition question (NEW)

R-E.2 retired R3 and its test references from
`tests/phase8b9_integration_tests.py`. The file retains 13 passing tests and
**3 pre-existing failures, unrelated to R3** (proven: `CompatibilityStatus`
was never imported — NameError; cognition trace-handler `cli_source` result
drift; `ComplianceAuditor` drift `violation != compliant`). None of these code
paths were touched by any M.2.1 mutation; the file is unchanged since
2026-09-16 (pre-M.2.1) and M.1's user-run suite was 17,443/17,443 green —
M.1's user-run suite was 17,443/17,443 green —
therefore the file sits outside the governed suite's discovery set.

**Ratified (§14.15, 2026-09-28): Option (a) APPROVED** — leave as-is;
recorded as Known / Pre-existing / Out-of-scope / Deferred in the §9
deferred register. No further mutation; file untouched.

**Decision requested:** (a) leave the file as-is with failures recorded here
(no further mutation); (b) retire the whole legacy file (it tests non-R3
surfaces — Abyss store, governance analytics, cognition, mesh — without
authorisation to retire those tests); (c) authorise repair of the 3 stale
tests (touches cognition/governance expectations — M.3-adjacent). Zed's
recommendation: **(a)** for M.2 closure, with the file's disposition added to
the deferred register for a future hygiene tranche.

### 3.3 XM8 — retain, re-pin, advance epoch (proposal per M.1 precedent)

Audit result (`xm8-hash-audit.py`, 2026-09-28): **405 pinned · 367 matching ·
37 stale · 1 missing**. Every stale/missing entry was individually mapped to a
sanctioned M.2.1 mutation surface:

| Drift cluster | Sanctioned source |
|---|---|
| `chorais/execution/{engine,error_router,event_router,hook_manager,signal_manager,sync_engine,node_executor}.py`, `chorais/runtime/{assembly_executor,context,execution_engine,executable_plan}.py`, `chorais/scena/ast.py`, `chord/{emitter/common,expansion/engine,ir/normalizer,upgrade/minor_to_major,bootstrap/run_chord}.py` | R-D(c) rename (+ R-E.4 for executable_plan/run_chord) |
| `chorais/scena/{canonicalisation/passes/transition_normalisation,validated,validation/engine,validation/passes/*,expansion/context,expansion/model,expansion/passes/*}.py` | R-C kind propagation (11 rebuild sites) |
| `chorais/scena/canonical.py` | R-C comment amendment (type vocabulary) |
| `chorais/execution/registry.py` | R-E.3 deprecation docstring |
| `chord/ir/{types,effective_builder}.py` | R-D(a)(c) + R-F + R-G.1/3/4 |
| goldens ×5 | R-C/D ratified regeneration |
| missing: `chord/ir/inheritance.py` | R-D(b) deletion |

**No unexpected surface drift was detected.** Proposed closure action (to be
executed only on tech-lead approval, per the M.1 "RETAIN / RE-PIN / ADVANCE
EPOCH" precedent):

1. Re-pin the 37 stale hashes; prune the missing `chord/ir/inheritance.py`
   entry (deletion recorded, not an error).
2. Advance `locked_surfaces.ir_version` from `X.M.3` → `HITL-3-BATCH-M`
   (Batch M closure epoch, matching the M.1 grammar/ebnf pattern).
3. `scena_version` NOT advanced: the canonical-scena **schema** is unchanged
   (R-C amended vocabulary documentation, not schema shape); scena
   implementation files are re-pinned under the existing epoch.
4. Consequential re-pin of `tests/mvp/test_xm8_lockdown.py` itself (its
   assertion of `ir_version` goes stale when the epoch advances — the M.1
   "fifth consequential re-pin" pattern).
5. Record the rationale inside the manifest closure note: *"XM8 remains
   authoritative. The 37 stale entries and one pruned entry are the direct
   result of ratified M.2.1 IR unification work (R-B/R-C/R-D/R-E/R-F/R-G).
   No unexpected surface drift was detected. The manifest was updated rather
   than replaced."*

**APPROVED (§14.15, 2026-09-28); pyc-hygiene amendment APPROVED (Q-M2.1-5(a),
§14.17.1); EXECUTED (§14.17.3):** epoch advanced, 38 re-pins, 2 prunes;
post-write audit **403/403 match, 0 stale, 0 missing**; lockdown test green.
XM8 retained and authoritative.

---

## 4. Dispositions carried from sanctioned work

- **`docs/conversation-history/fixes-and-patches/fix_scenas.py:18`** —
  historical path-string reference to the renamed pipeline_v2 twins; left
  as-is (history preserved), per §14.5.2.
- **Orphaned `_fallback_scena_envelope` / `_fallback_runtime_envelope`**
  (`debug_cli.py`) — retained but uncalled after R-A(c) unmasking (retirement
  not authorised under R-A); recorded as orphaned helpers, disposition open.
- **`build_chorus_effective_ir`** — retained, test-only, docstring-annotated
  (§14.8); production path uses `_validate_chorus_semantics`.
- **`RuntimeContext.provider_registry`** — live surface, untouched by R-E.4
  (only the dead `ExecutablePlanBuilder` field was deleted).
- **Two private `_value_ir_to_primitive` method copies in
  `effective_builder.py`** — NOT consolidated in R-G (out of sanctioned
  scope); candidate noted for a future hygiene tranche.
- **EffectiveAssemblyIR construction as validation carrier** — sanctioned
  exception to "structural only" (Q-M2.1-2); future optimisation candidate
  (explicit GraphNormalizer validation surface) in the deferred register.

---

## 5. x8133 interim disposition (C-Q4)

Triaged (§14.5.4): single transient, unreproduced observation (order-
dependent); four reproduction attempts all green including a 9,509-test
user-run unit pass; static analysis found no determinism vector. **No product
change made.** Monitor at the C-Q7 user-run full suite (this closure); if it
recurs there, capture the traceback under M-S7 before any disposition. Final
C-Q4 disposition is recorded at Batch M closure (M.6).

**UPDATE (C-Q7 run, 2026-09-28): x8133 REPRODUCED** — full-suite 1× plus 2/12
isolated `-vv` runs (traces: `x8133-cq7-repro-run3.txt`,
`x8133-cq7-repro-run5.txt`). Root diverging field: `envelope_hash` inside
`replay_result` with identical ingress (all derived hashes cascade). Evidence
captured under M-S7; **Q-M2.1-4 ruling requested** (diagnose now
[recommended] / defer to Batch O-M.6).

**UPDATE (Q-M2.1-4 diagnosis EXECUTED, §14.17.4): ROOT CAUSE ISOLATED.**
Hub-construction wall-clock leaks into the replay identity hash chain:
`RuntimeRegistryHub.__init__` → `_collect_boundary_diagnostics()` writes a
`RegistryGovernanceMetadata` shell into EVERY entry's
`metadata_extensions["governance_contract"]` (hub.py:2774-2775) with
`RegistryLifecycleMetadata` stamps defaulted to `datetime.now()`
(governance_metadata_bridge.py:111-117). The stamped dataclass reaches
`_compute_scena_hash` (via `_stable_meta` dataclass pass-through —
non-Mapping values are unsorted/unprotected) AND every `_entry_hash`
(24/24 instrumented entry hashes diverged). `_to_utc_iso(timespec="seconds")`
makes the leak second-granularity → divergence only when two hub constructions
straddle a second boundary → the observed 10–17% flake. All further hash
divergence (registry_hash, envelope_id/execution_id uuid5s, envelope_hash,
determinism_fingerprint, behavioral/golden/continuity) is cascade.
**Causation verdict: M.2 = visibility, not causation** — all five chain
surfaces (hub.py, governance_metadata_bridge.py, execution_envelope.py,
replay_engine.py, replay_contract.py) are XM8-pinned-and-matching and predate
M.2 (initial beta tree); the C-Q7 run was the first execution pair to straddle
a second boundary. **Fix proposed (Option 1: identity-hash boundary
normalisation in `_stable_meta` — lifecycle stamps excluded from replay
identity) — M-S7 PAUSE; tech-lead ruling requested; NO mutation executed.**
Side observation recorded (out of scope): `_collect_boundary_diagnostics`
unconditionally overwrites authored entry-level governance/precedence
contracts — governance-domain concern, distinct from determinism.

**EXECUTION (Q-M2.1-4 Option 1 APPROVED, §14.17.5): fix + regression guard
COMPLETE.**

1. **Fix implemented** (`chorais/scena/execution_envelope.py`, the ONLY
   sanctioned mutation): `_stable_meta` now normalises lifecycle stamps to a
   fixed epoch sentinel (`1970-01-01T00:00:00Z`, auditable in canonical JSON)
   for hashing purposes only, via frozen-dataclass `replace` (no mutation of
   originals), applied recursively at all depths. Lifecycle stamps remain on
   the envelope operationally (runtime metadata/diagnostics/observability/
   governance/envelope contents preserved). Other datetimes (e.g. authored
   `ScenaConfig.created_at`) remain in identity by design. No governance
   metadata, `governance_contract`, or lifecycle metadata removed; no envelope
   semantics changed.
2. **Vector-3 discovery during verification (recorded):** the first 30× loop
   still diverged — the lifecycle stamp also reaches identity nested TWO
   levels deep inside `enforcement_decisions[*].replay_metadata
   .governance_contract` (X9 trace snapshot, envelope build L586-590); the
   original shallow `_stable_meta` Mapping branch let it pass at depth.
   Instrumented diff (`x8133-vector3-capture.txt`): the ONLY remaining
   differing fields were the same `lifecycle.creation_timestamp/
   update_timestamp` stamps — the same approved surface, second path.
   `_stable_meta` recursion completes the approved fix; no new scope taken.
3. **Regression guard added** (not XM8-pinned):
   `test_replay_identity_hash_is_stable_across_fresh_hub_constructions`
   — fresh Hub A + Hub B, identical logical inputs, ~1.1 s pause guaranteeing
   a wall-clock second-boundary straddle → asserts identical `scena_hash` AND
   identical `registry_hash`. Fails deterministically against pre-fix
   behaviour; permanent protection per the ruling.
4. **Verification:** 30× loop (guard + canonicalization-stage test) 30/30
   green post-fix (pre-fix failed at iteration 6); x8133 unit file 12/12;
   targeted set (5 x8133 goldens + 3 governance-metadata-bridge + 3 envelope
   + cross-check/replay-semantics/sealing/security) 259/259; broad replay
   sweep (deterministic-replay/canonical-assertions/oracle/snapshots/contract/
   identity/harness/goldens/distributed/concurrency/cognition-replay) 171
   passed + 407 subtests; fastlane adjacent 45 passed + 4 subtests;
   fastlane hash-sensitive (determinism/no-drift/golden/governance/dark/
   conformance) 16/16. No unexpected reds; goldens unaffected (consistent
   with the `_EPHEMERAL_KEYS` lifecycle-stamp masking precedent in
   `regenerate_core_hashes.py` / `core_identity.py`).
5. **XM8:** targeted re-pin via `xm8-repin-x8133.py` — exactly 1 entry
   (`chorais/scena/execution_envelope.py`), NO epoch advance (scena_version
   X.M.3, ir_version HITL-3-BATCH-M), x8133 Closure Determination appended
   into the existing rebaseline object (append, not replace); pre-write
   full-tree verification; audit `xm8-hash-audit-post-repin-x8133.txt`:
   **403 pinned / 403 matching / 0 stale / 0 missing.** Lockdown test green
   (3 passed, 409 subtests).

---

## 6. C-Q6 return — R-H draft package

`docs/design/ir/round-trip-contract-draft.md` is submitted for tech-lead
review (non-binding; enforcement authority withheld). Its §7 checklist lists
the six decisions requested: J-subset (J1–J7) and X-register (X1–X6)
approval; the §4.3 classification rule; predicate clauses P1–P5; RS-U2/U3/U4
resolutions; N1–N3 dispositions; enforcement sequencing (proposed first pins:
J1/J4/J5). **No contract test enforces any clause today.**

---

## 7. M.2.0 → M.2.1 deliverable index

| Deliverable | Location | Status |
|---|---|---|
| IR state-of-the-union | `docs/design/ir/state-of-the-union.md` | M.2.0 CLOSED; M.2.1 execution noted |
| Canonicality matrix | `docs/design/ir/canonicality-matrix.md` | + §0.1 execution ledger; renamed rows updated |
| Semantic ownership map | `docs/design/ir/semantic-ownership-map.md` | + rename annotation |
| Round-trip seams | `docs/design/ir/round-trip-seams.md` | + M.2.1 update note (§6) |
| Round-trip contract draft | `docs/design/ir/round-trip-contract-draft.md` | DRAFT — C-Q6 return |
| Session log | `conversation_history/HITL-3/Batch-M/session-log.md` | §14.1–14.14 |

---

## 8. Closure gate — C-Q7 user-run full suite

**Run received 2026-09-28 15:09** (`tests/results/HITL-3/Batch-M/testsuite-M2.json`):
discovery 1,193 files · executed 17,424 · passed 17,420 · **failed 4**
(file-level entries) · skipped 17 · 280.73s. **Not green — M-S7 pause in
effect.**

| # | Failing entry | Disposition |
|---|---|---|
| 1 | `tests/mvp/test_xm8_lockdown.py` (39 subtests) | RESOLVED — Q-M2.1-5 re-pin executed + x8133 re-pin (§14.17.5); lockdown now green (3 passed, 409 subtests) |
| 2 | `tests/fastlane/cli_diagnostics/…::test_snapshot_scena_ir_and_effective_ir_dumps_are_stable` | RESOLVED — governed golden refresh per Q-M2.1-3 (R-C lineage) |
| 3 | `tests/mvp/onboarding/test_onboarding_golden_x108.py` (3 canonical digests) | RESOLVED — governed golden refresh per Q-M2.1-3 (R-C lineage) |
| 4 | `tests/unit/test_runtime_replay_engine_x8133.py::test_replay_canonicalization_stage_is_deterministic` | RESOLVED — root-caused (§14.17.4); Q-M2.1-4 Option 1 fix EXECUTED + regression guard (§14.17.5); 30× loop deterministically green |

Full evidence, digest census, and re-pin values: session log §14.16–14.17.
Q-M2.1-3 (governed golden refresh), Q-M2.1-5 (XM8 re-pin/prune) and
Q-M2.1-4 Option 1 (x8133 determinism-hygiene fix + regression guard) are ALL
EXECUTED and verified (§14.17.2/.3/.5); XM8 audit post-x8133-re-pin:
403/403, 0 stale, 0 missing.

Remaining closure gate: the C-Q7 user-run full-suite rerun
to `tests/results/HITL-3/Batch-M/testsuite-M2.json` (M-S1 — user-run).
A green rerun that reconciles cleanly against the recorded baseline closes:

- **M.2 CLOSED** (M.2.0 + M.2.1)
- **M.3 AUTHORISED TO COMMENCE** — Cognition Engine integration (unified
  grammar, unified IR, provider registry, cognition routing, model bindings,
  envelope surfaces, deterministic replay substrate)

**8.1 — C-Q7 RERUN RECEIVED — GREEN (2026-09-28)**

`tests/results/HITL-3/Batch-M/testsuite-M2.json`: discovery 1,193 files ·
**executed 17,443 · passed 17,443 · failed 0** · skipped 17 · 269.40s.
**GREEN.**

**Reconciliation — clean against the recorded M.2 baseline (zero
unexplained delta):**

Pre-fix run: 1,193 files / 17,424 executed (17,420 passed + 4 failed
file-level entries). Post-fix run: 1,193 / 17,443. Delta = +19, fully
explained by the runner's failing-file aggregation semantics
(`chord/tools/chord_test_runner.py` counts per-test for green files; a
failing file contributes ONE aggregated TestResult and its passing tests
are not counted):

| Previously-failing file | Per-test count | Aggregated contribution | Delta |
|---|---|---|---|
| `tests/mvp/test_xm8_lockdown.py` | 3 | 1 | +2 |
| `tests/unit/test_runtime_replay_engine_x8133.py` | 12 | 1 | +11 |
| `tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py` | 5 (verified live: `5 passed in 2.61s`) | 1 | +4 |
| `tests/mvp/onboarding/test_onboarding_golden_x108.py` | 3 | 1 | +2 |
| **Total** | | | **+19** |

17,424 + 19 = 17,443 — exact match. No file-count drift (1,193 = 1,193);
the +1 file vs the M.1 baseline (1,192) was already accounted (contract-pin
files added vs the R-D(b) deleted inheritance-consumer test file).

**Determination:** closure gate SATISFIED. Per the standing tech-lead
ruling (green + governed reconciliation → M.2 CLOSED, M.3 AUTHORISED):

- **M.2 CLOSED** (M.2.0 + M.2.1)
- **M.3 AUTHORISED TO COMMENCE** — awaiting the M.3 opening directive.
- C-Q4/x8133 final disposition is formally recorded at Batch M closure
  (M.6); R-H round-trip contract remains DRAFT pending C-Q6 review (not a
  closure blocker).

---

## 9. What M.2 does NOT close (deferred register intact)

pipeline_v2 full disposition (AF-7; R-A(c) unmasking only) · ADR-0078 ·
provider backend-authority/capability/selection unification ·
cognition-provider convergence · NC-3…NC-13 name-collision renames ·
`RuntimeTransition` re-declaration · `RuntimeLoopV2` typing ·
uses-family convergence · `ScenaIRWithPersonaMetadata` rename ·
`expanded.py` legacy twin · GraphNormalizer explicit validation surface ·
Chain A/B join infrastructure (pending R-H approval) · determinism hygiene
(Batch O) · documentation truthing items deferred to M.5 · x8133 final
disposition (M.6) · phase8b9 legacy file disposition (§3.2 option (a):
Known / Pre-existing / Out-of-scope / Deferred).

---

**Prepared By:** Zed (GC)
**For:** Calum (figurativelycthulhu, tech lead) — closure approval + C-Q7 run requested.