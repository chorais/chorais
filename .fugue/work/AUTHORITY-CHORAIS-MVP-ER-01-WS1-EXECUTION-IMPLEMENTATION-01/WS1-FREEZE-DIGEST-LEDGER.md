# WS1-FREEZE-DIGEST-LEDGER

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
Executor: Zed
Tranche: CHORAIS-MVP-ER-01 · Workstream WS-1
Classification: Running XM8 freeze-evidence ledger (Addendum B §B.5)
Status: LIVE — updated as pinned modifications complete; feeds D2/D9 and the consolidated re-freeze request (C-O1)
Manifest: `tests/fixtures/mvp/lockdown_manifest.json` (397 entries) — **no manifest edit before the consolidated Authority re-freeze act (ST-11)**

---

## 1. Authorised pinned-surface modifications (I-3..I-8, I-10, I-11)

Per-file: original (pre-modification) digest → resulting digest, authorised change, applicable tests.

### I-6 · `chorais/scena/ast.py` — XM8-pinned, MODIFIED

- **Original digest (manifest-pinned, pre-modification):** `19844e11ae24e312c701821ef38e65ae5331048035b460ebabf49012f9310fd2`
- **Resulting digest (as of this ledger entry):** `503ff1704ff71adc929fa5df2c5a1aeb49dbe8fce4fce8d983869c0e9d2ffbc5`
- **Authorised change:** Class B areas 1a/1b/1c (L1 carriage: metadata providers/memory merge, raw-interpolation serialisation), 1d (entry-stage seeding — corrected: seed `ENTRY_STAGE_METADATA_KEY` only on non-default authored `entry_stage`, lazy import to avoid canonical↔ast cycle), 2a (interpolation serialisation to authored `${path}` form; heredoc-with-interpolations remains loud), 4a (authored `provider_id` extraction into invocation payloads + stage hoist), 6b at **Locus B** (per-stage scheduling-qualifier loud diagnostics, code `scena.materialisation.unsupported_scheduling_qualifier`).
- **Amendment (full-suite attribution, 1b seeding gate):** the first full unit-suite run of Phase 1 surfaced 8 failures in `tests/unit/test_chord_visualise_execution_plan_e3a.py` (`ChordIRError: assembly lowering would overwrite existing scena metadata`). Attribution (worktree at baseline `5ddbb88c`): **green at baseline → Phase-1-caused**. Mechanism: the 1b merge seeded `providers`/`memory_scopes` into scena metadata ahead of `lower_assembly_stages`, whose anti-clobber metadata guard (`assembly_lowering.py:491–495`) then refused; lowering derives the same keys from the **same authored scena blocks** (`_providers_metadata` reads `scena_ir.providers.values`), so the collision was redundancy, not conflicting semantics. Correction: the 1b merge is now gated on inline stage materialisation (`if stage_rows and effective_ir.providers.values` / `…memory…`). Rationale: when the scena has no inline stages, those metadata keys are owned by assembly lowering (ALPHA-DEMO:4 WP1, pre-existing ratified behaviour), which already fulfils the 1b wiring obligation; seeding ahead of lowering tripped the guard and broke accepted assembly-shaped compositions (sky_blue breakthrough fixture). Recorded limitation: for the empty-assembly corner (no inline stages, lowering inapplicable) the authored blocks reach metadata only via the pre-existing baseline pathway — unchanged from baseline. Fix confined to the authorised I-6 surface (`ast.py`); `assembly_lowering.py` untouched (ST-1 discipline). Recorded per ST-11/§3 discipline.
- **Applicable tests:** golden runtime ×6, xm7 golden variants, scena_library x103, query X.10, ECOs hello EH-06, `tests/unit/test_scena_effective_ir.py`, `tests/unit/test_chord_visualise_execution_plan_e3a.py` (18 passed post-amendment), `tests/unit/test_ws1_semantic_fidelity_x1a.py` (1b class unaffected — fixtures have inline stages).

### I-7 · `chorais/runtime/stage_executor.py` — XM8-pinned, MODIFIED

- **Original digest (manifest-pinned, pre-modification):** `40355060e8830cbff2d152d92d970b62c6d1c145ba51ff0f3dcc1c503957f349`
- **Resulting digest (as of this ledger entry):** `7168be3c06261aea761bbf3309c98bf7c45e1d16f9bedb81350e9cd340605b87`
- **Authorised change:** Class B areas 3a/5a (tool-stage consumes `config["invocations"]` authored arguments, binding precedence `{**authored, **resolved}`), 3b (invocation-bearing custom stages loud-fail `runtime.stage.invocations_unexecuted` — no silent no-op), and 3b-companion (mixed-row loud fix: non-tool invocation rows inside a tool-anchored stage — `persona|cluster|memory|custom` kinds, untyped or non-mapping rows — fail loudly before execution with the same stable code `runtime.stage.invocations_unexecuted`; closes the silent-skip gap where a tool stage holding only non-tool rows fell through to the empty fallback and reported success with zero execution).
- **Applicable tests:** golden runtime ×6, xm7 golden variants, query X.10 (2 recorded 3b-class expectation breaks), EH-06 replay digest, `tests/unit/test_run_chord_x5410c.py::test_run_chord_source_multi_stage` (1 recorded 3b-class expectation break — full-suite attribution: green at baseline `5ddbb88c` via worktree; the test composition `stage Init { tool setup(env: "prod") goto Process }` materialises as an invocation-bearing custom stage that previously passed **because of the silent-success defect 3b eliminates**; status is now `error` with `runtime.stage.invocations_unexecuted`, the mandated EBC-1 loudness. The lone-tool-statement one-stage test is unaffected — a single tool statement materialises as a dispatchable tool stage. Expectation update joins the pending recorded rewrite batch; never silent.)

### I-10 · `chorais/runtime/context_builder.py` — XM8-pinned, MODIFIED (conditional 4b EXERCISED)

- **Original digest (manifest-pinned, pre-modification):** `599f5b5f3716d7244abaa47e85c8342d684da7282b20591a67ff4ebe0a78fb53`
- **Resulting digest (as of this ledger entry):** `90fc99742f0dae84780223784bfda66389a97ee3e953095be7503bb4b4b845c9`
- **Authorised change:** Class B area 4b — explicit provider-reference loud validation extended to authored `provider_id` (invocation-level and stage-level, synthetic `"default"` exempt) against the declared scena registry; resolvable set = registry keys ∪ declared inner `entry["provider_id"]` values; `intrinsic*` prefix exempt (workspace-adapter seam convention). Registry-scoped (unchanged precondition). Justification: opening evidence A3-2 (unknown authored provider silently falls through to fabricated `"tool-provider"`, `stage_executor.py:305` region). Narrow purpose per SC-03: provider-reference validation only.
- **Amendment (8c test authoring, falsy-invocation exemption):** the x1b suite surfaced a false-positive diagnostic in the 4b validation: an invocation carrying **no** authored `provider_id` (the unauthored state — `invocation.get("provider_id") is None` after 4a materialisation, since 4a writes the per-invocation key only when authored) was diagnosed as `missing provider: 'None' selected in stage '…'`. The same authoring state is already exempt at stage level via the synthetic `"default"`; absence of authoring is not an authored reference to a provider named `'None'`. Correction: the invocation-level check now skips falsy values (`if invocation_provider_id and not _authored_provider_resolves(…)`). This is a diagnostic-accuracy correction within the same narrow 4b purpose (provider-reference validation only) — no new check scope, no loosening of the loud failure for genuinely unknown **authored** references. Recorded per ST-11/§3 discipline.
- **Applicable tests:** `tests/unit/test_runtime_context_builder_x5410b.py` (71 passed incl. E2/no-registry cases), `tests/examples/test_provider_scena_x142.py` (harness path bypasses `build_runtime_context` — verified), probe verification of 6 cases (positive/negative×2/synthetic-default/intrinsic/registry-key), `tests/unit/test_ws1_runtime_fidelity_x1b.py` (6-case 4b class incl. the falsy-exemption case `test_synthetic_default_is_exempt`).

### I-3 · `chorais/execution/admission.py` — XM8-pinned, MODIFIED (Phase 2, A-1) — re-freeze pending

- **Original digest (manifest-pinned, pre-modification):** `94c5e01664e69aeef08d54099d5d249412471b666bf9d4be305a09a4a6a10d0c`
- **Resulting digest (working tree, post-A-1):** `d66fdfa94ebf53abfebdf7d42966bcb8fb5854573eee90986e23f400ce0cdc7a`
- **Authorised change:** CS-P3 / A-1 three-source version carrier (see §I-3-A1 below).
- **Manifest status:** UNTOUCHED — both digests join the consolidated Authority re-freeze request.

#### I-3-A1 · A-1 three-source version-carrier change record

- **Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01 §3 (A-1); CS-P3 of the ratified CS-B grant.
- **Change summary:**
  - Added `split_name_and_version` to the `chorais.core_identity` import (unpinned module, unmodified).
  - Added module-level helper `_resolve_entry_point_identity_version(ep, *, subject)` implementing the three-source carrier: (1) `Name@Version` name-encoded declaration (authoritative), (2) `EntryPoint.dist.version` cross-validation by exact string equality, (3) manifest agreement deferred to CS-P2 loader / `admit_plugin` identity. Fail-closed `RegistryIdentityVersionError` on missing/empty/inconsistent; no default, no normalisation, no aliasing, no distribution-metadata substitution.
  - Replaced the version-sourcing expressions at both gate sites: `RegistryExtensionLoader._load_entry_point` (~`:612`, subject `"plugin"`) and `RegistryCategoryLoader.ingest_entry_points` (~`:953`, subject `"registry-provider"`).
  - Updated module docstring entry-point conventions to `Name@Version` form.
- **Error-message contract:** the substrings `"declares no version"` and `"fail-closed versioning"` are load-bearing — asserted by `tests/unit/test_ecosd_plugin_substrate_real_wired.py:166–167`; preserved.
- **Test-double updates (recorded batch, per ST-11 attribution):**
  - `tests/unit/test_registry_autoload.py` — `_make_ep`/`_make_ep_broken` now emit `Name@Version` names + `ep.dist = SimpleNamespace(version=…)`; `ep.version` attrs removed. 10 assertions updated to versioned bucket keys (`name@1.0.0`); `test_static_takes_precedence_over_admitted_same_name` restored to a real collision (static key `llm@1.0.0` with `identity_version="1.0.0"`) — previously vacuous because keys no longer collide without versions.
  - `tests/unit/test_pipe_admission_x81h.py` — `_make_ep`/`_make_broken_ep` now emit `name@1.0` + `ep.dist`; broken double keeps version-gate pass so failure surfaces at `.load()` (ImportError → X7B98) as designed. 4 assertion sites updated to versioned keys (`plugin.echo@1.0`); pipe payload `version: "1.0"` (read from payload, not `ep`) unaffected.
  - `tests/unit/test_registry_category_loader_x410.py` — `_make_ep` now emits `name@1.0` + `ep.dist`; 1 assertion updated (`load_errors[0].entry_point == "bad_provider@1.0"`). Category key derivation (`registries["tools"]`) already base-name-based — unaffected.
  - Double-update sweep: grep for `patch("chorais.execution.admission.entry_points")` across `tests/` confirms only these three files construct mocked entry points; no other doubles required updating.
  - `tests/unit/test_loader_admission_security_gate_authoritative_x841.py` — caught by the full unit suite (not by the sweep: it calls `_load_entry_point` directly without patching `entry_points`). Its double still used the old synthetic `ep.version = "1.0.0"` attribute with a versionless name; under A-1 the version gate fired first, converting the intended X8419 signature rejection into a version error. Updated per A-1 §3.5 to the canonical carrier (`unsafe_plugin@1.0.0` + `ep.dist`); `ep.version` attr removed. Test intent unchanged — X8419 signature-gate block before import still asserted (`ep.load` side-effect AssertionError proves no import). **Full-suite attribution: green at baseline (9858/0), Phase-2-caused, now green.**
- **Additive conformance tests (new, Class A):** `tests/unit/test_ws1_version_carrier.py` — 7 tests: exact-match admission under versioned identity (`probe@0.1.0`), no-normalisation (`carrier@1.0` never widened to `1.0.0`), and 5 fail-closed negatives (versionless name, empty `@` version, missing `dist.version`, exact-mismatch `1.0.0`/`1.0.1`, and no distribution-metadata substitution for an absent name declaration). All assert `RegistryIdentityVersionError` as cause plus load-bearing message substrings.
- **Validation:** `test_registry_autoload.py` 34 passed; `test_pipe_admission_x81h.py` + `test_registry_category_loader_x410.py` + `test_ecosd_plugin_substrate_real_wired.py` 52 passed combined; `test_ws1_version_carrier.py` 7 passed. **Full unit suite post-A-1: 9865 passed, 12 skipped, 0 failed** (9858 baseline + 7 new carrier tests). tests/mvp residual unchanged (14 expected: 13 XM8 + 1 xm7 fingerprints).

### I-11 · `chorais/execution/admission.py` — XM8-pinned, MODIFIED (Phase 2, I-11 loader disposition) — re-freeze pending

- **Original digest (post-I-3, pre-I-11):** `d66fdfa94ebf53abfebdf7d42966bcb8fb5854573eee90986e23f400ce0cdc7a` (recomputed and confirmed on disk before modification)
- **Resulting digest (working tree, post-I-11):** `1a8a8449ddd68896229ef8718153c91edded6b3c86c3f52ef09a8108fac3c272`
- **Authorised change:** I-11 bounded provider-loader extension (see §I-11 record below).
- **Manifest status:** UNTOUCHED — original and resulting digests join the consolidated Authority re-freeze request. I-11 is separately attributable from I-3 (distinct section, distinct digest chain).

#### I-11 · Bounded provider-loader disposition change record

- **Ruling:** AUTHORITY-CHORAIS-MVP-ER-01-WS1-X8419-LOADER-DISPOSITION-01 (recorded at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS1-X8419-LOADER-DISPOSITION-01.md`); D-OPT-1 selected with LOCAL-DEVELOPER restriction; Addendum I-11 acceptance matrix binding.
- **Change summary (permitted surface only — the provider entry-point loading branch and minimum associated logic in `chorais/execution/admission.py`):**
  - Module-level I-11 policy plumbing: `_LOCAL_DEVELOPMENT_PLUGIN_REQUIRED_FIELDS` (`distribution`, `version`, `basis`, `environment` — LD-1/LD-2/LD-4/LD-5), `_LOCAL_DEVELOPMENT_ENVELOPE_ATTRS` (signature/provenance attrs that force the strict pathway — authorisation never downgrades signature evidence), `_normalise_local_development_plugin_policy()` (malformed records fail closed loudly with `ValueError` at loader construction; absent policy = strict default, I11-25/I11-26), `_classify_local_development_provider_candidate()` (LD-1..LD-8 origin classification; eligibility requires exact-match distribution identity and zero envelope evidence on the entry point).
  - `RegistryExtensionLoader.__init__(…, *, local_development_plugins=None)` — minimal policy input; `RuntimeRegistryHubBuilder.ingest(…, local_development_plugins=None)` threads it through additively.
  - `_load_entry_point` else-branch (providers/memory/safety/scenas): eligible LOCAL-DEVELOPER **provider** candidates receive the pipes-precedent minimal shadow-compatible gate payload (four keys only, so the authoritative envelope gate never triggers; missing signature evidence stays recorded as missing via the shadow-gate X7402 warning — never claimed verified). Every other candidate keeps the strict payload byte-unchanged (strict X8419 refusal retained, I11-03/13/20/22). Ruling §7 scope: policy applies only to the providers category.
  - New `_record_local_development_loader_decision()` — I11-18 loading-decision auditability diagnostic `I11-LOCAL-DEV-LOAD` (severity warning, boundary `admission_ingestion`, category `providers`): origin classification, distribution identity, authorisation basis, environment scope, selected loader policy, outcome, `signature_evidence: "missing"`. Recorded for eligible candidates and for policy-named candidates that failed classification; no diagnostic changes for un-named candidates.
- **Not done (ruling §9 prohibitions honoured):** no `admission_security_gate.py` change; no signature/provenance/ownership fabrication anywhere (incl. tests); no general third-party warning-first loading; no workspace auto-discovery; no second registry; no governance bypass; no frozen-vocabulary change; no manifest re-pin.
- **Additive conformance tests (Class A, additive only):**
  - `tests/unit/test_ws1_i11_loader_disposition.py` — 23 tests covering I11-01..09, I11-12..14, I11-16 (workspace-version fail-closed), I11-18, I11-24..28 via synthetic doubles shaped like real EntryPoints (no envelope attrs); doubles WITH envelope attrs asserted to route strict even under policy.
  - `tests/unit/test_ws1_i11_real_distribution.py` — mandatory real-distribution tests RD-1..RD-3 (Addendum I-11 §3): real `chorais-probe` wheel + independently built third-party sentinel wheel installed into an isolated target dir; each canonical scan runs in a subprocess; no fabricated signature attributes.
- **Validation:** targeted files 66 passed (existing loader/pipes/carrier/manifest suites, unchanged); new files 26 passed. **Full unit suite post-I-11: 9945 passed, 12 skipped, 254 subtests, 0 failed** (9919 Phase-2 baseline + 26 new). tests/mvp residual unchanged (14 expected). Existing pipes-category behaviour (I11-19) and strict X8419 negative tests (I11-20) green unchanged.
- **Design gap recorded (Addendum I-11 §4, not fixed under I-11):** DG-I11-1 — two ADMITTED entry points with the same name silently overwrite (last-wins, `_providers[ep.name] = obj`), no explicit collision outcome; observed behaviour is pre-existing (strict path identical). Static-vs-admitted precedence is explicit (`override_precedence="static"`, existing collision test green). Reported to Authority in WS1-I11-LOADER-DISPOSITION-REPORT.md (I11-17) with a proposed narrow decision input; no precedence model invented.

### I-4 · `chord/bootstrap/run_chord.py` — XM8-pinned, MODIFIED (Phase 3, A2) — re-freeze pending

- **Original digest (manifest-pinned, pre-modification):** `2feeb1559aff37c4a3fd8184dc9ed6161d0bcbcb070dd6e200223c49ae19de48` — recorded 2026-12-12 immediately before Phase-3 modification, verified unchanged against the manifest pin.
- **Resulting digest (post-modification):** `862e99cda61a087fbe04232cf774b15e04f99b7b430f2e7dc222549bb5ea5a5b` — recorded 2026-12-12 after Phase-3 validation (full unit suite 9965 passed / 12 skipped / 0 failed).
- **Authorised change:** A2 bridge injection at `:672–687` region only. Verified confined: the git diff touches only the workspace-adapter construction region (function-local bridge import, type-union extension, both factory call sites). The `DefaultProviderAdapter` injection at `:716–723` required no change (the bridge becomes the workspace_adapter).

#### I-4 · Phase-4 sub-modification — authored `tool_denylist` tuple carriage

- **Original digest (Phase-3 resulting state, pre-sub-modification):** `862e99cda61a087fbe04232cf774b15e04f99b7b430f2e7dc222549bb5ea5a5b`
- **Resulting digest (post-sub-modification):** `a0c856178f281ccc5848a18196b6bb5cd0856e1293d22cd8ffe2cda200728178` — recorded 2026-12-12 after Phase-4 validation (full unit suite 9988 passed / 12 skipped / 0 failed).
- **Defect:** `_to_persona_runtime_context` (`:502–504`) accepted only `list` for authored `governance.tool_denylist`; authored Chord lists materialise as **tuples**, so every authored denylist was silently reset to `[]` — silent loss of executable governance semantics on the canonical pathway (exactly the prohibited class, Phase-4 §9 defect-correction authority within the authorised I-4 surface).
- **Correction:** accept `list | tuple` (attribute-preserving, single line region); no other change.
- **Evidence:** Phase-4 canonical conformance `tests/unit/test_ws1_phase4_canonical_execution.py` — SP-08B refusal now surfaces the typed `runtime.policy.tool_disallowed` (origin `tool_invoker`) with observer-proven zero subprocess starts; authorised control unchanged. Targeted tests `test_run_chord_x5410c.py`, `test_ws1_a2_plugin_invocation_bridge.py`, `test_bootstrap_governance_x881.py`, `test_behavioral_drift_governance_metadata_x563.py`: 57 passed.

### I-13 · `tests/golden/<fixture>/runtime_result.json` × 6 — XM8-pinned, MODIFIED (recorded batch I-13)

Authorised change: recorded expected-output rewrite (WS1-SCOPE-CONSISTENCY-RECORD-01 §4 item I-13; WS1-I13-FIXTURE-REWRITE-RECORD-01 steps (a)–(f)) — mandated 3b `runtime.stage.invocations_unexecuted` loudness in six golden runtime results. Every leaf delta attributed before overwrite (ST-11); no fixture input re-authored.

| File | Original (manifest-pinned) | Resulting (current disk) |
|---|---|---|
| `tests/golden/simple/runtime_result.json` | `0273406e2b30c9bc6f57e71b0489e8171161fffba6f52aeda7f0de4dee0e6193` | `983e689762bf8ac4bc81f016640ac3f39ea031a4a04f5dd38bcba598a169139d` |
| `tests/golden/multi_stage/runtime_result.json` | `2664f34f3309e683adbb381fb63c4ea981ee187876c213c4af26ecae35b3248a` | `1e7f84f0dbb80279f6b892d811acb1f835bd51c2c48cab9d338b13cfd4bd1adb` |
| `tests/golden/transitions/runtime_result.json` | `44cf6fbf979acf616c502d14dd45c903a36b436c05051471b7f744969adbb93b` | `d05903bf8ebb2bc46832fc9a5d4000b650c1790d46a6bc4169ab7999f74a0ffd` |
| `tests/golden/invocations/runtime_result.json` | `8002bdd6ed84bd55ec21d094117d4150a6f859b8775024bd5b9f11d9964eda21` | `f640da0773d45220b619cb93d91b70eeda46f1ff813584a3800ef744b2127b2f` |
| `tests/golden/governance/runtime_result.json` | `48388189094a70f0c8f109369d3364e568bed2d1b890fd78ccef8c92452d0d7d` | `117e618cbd2e7e9b2aa8bc9fa1fba70ca928f5de82d9a2f929050bfeac96ab76` |
| `tests/golden/expansions/runtime_result.json` | `a951285bc9f135c5bd7b96940c5e95125d773130c0d5bf939682e561f1e9be9d` | `db40bb56f6f92937a9f529c20206e1d289c086a092393aa94d792c5b379ed1e1` |

Applicable tests: `tests/test_golden_runtime.py` (6 passed, 48 subtests), `tests/mvp/test_xm8_lockdown.py` (6 of the 13 known subfails), xm7 golden variants.

### I-8 · `chord/ir/builder.py` — XM8-pinned, **NOT MODIFIED — recorded deviation**

- 6b (scheduling-qualifier diagnostics) was implemented at **Locus B** (`chorais/scena/ast.py` `from_effective_ir`) rather than `chord/ir/builder.py`. Evidence: audit line 344 sanctions materialisation-locus diagnostics; no runtime-executing test consumes qualifier compositions; `chord/ir/builder.py` parsing corpus is preserved unchanged for WS-4. The manifest entry for `chord/ir/builder.py` remains **stale at baseline** (opening §2) and enters the re-freeze request only as a pre-existing-drift repair, not as an authorised modification. **D2 must record this deviation.**

## 2. Pre-existing stale manifest entries (opening §2 — repair, not modification)

| File | On-disk SHA-256 at baseline | Disposition |
|---|---|---|
| `chorais/execution/node_executor.py` | `d35ac6640c752d4a2740d1aa07f454d719b73edbb25169a8ffc583f2f1ab9b6f` | Re-freeze request repair (stale at baseline) |
| `chord/emitter/common.py` | `97e89a4262553e5900e4b136e709815983d62e924884163d967bb6af4b73a374` | Re-freeze request repair (stale at baseline) |
| `chord/ir/builder.py` | `a1c2cbcbabacc7bae3d1d54a2ba3f055a7e1d79a617f4a7cca764a54d4020879` | Re-freeze request repair (stale at baseline; also Class-B surface — unmodified, see I-8) |
| `chord/ir/effective_builder.py` | `54cf3c6999a05187a3244e9f040a9338e515ddee4c7d656f96a8d81a770d6855` | Re-freeze request repair (stale at baseline) |

## 3.5 Phase-5 reconciliation (XM8 re-freeze assessment commission)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-XM8-REFREEZE-ASSESSMENT-01 (opened by Phase-5 acceptance disposition §10). Date: 2026-12-13. Evidence tree: commit `5ddbb88cb30ca26385314b6429d2b501a561ce1f`.

All WS-1 modified pinned files were re-verified by recomputation (`shasum -a 256`) at the evidence tree; every resulting digest matches the ledger and `WS1-XM8-CONSOLIDATED-REFREEZE-REQUEST-01.md` exactly — **zero drift since the Phase-5 reconciliation pass**. Current lockdown measurement (`tests/mvp/test_xm8_lockdown.py` re-run 2026-12-13): **15 failed subtests** (the earlier "13 known subfails" figure in the I-13 entry above was a point-in-time measurement taken before the A1/A2/A5 production-pin modifications; the current exhaustive set is 5 production pins A1–A5 + 6 golden fixtures A6–A11 + 4 pre-existing stale pins B1–B4 = **15**, mapping 1:1 onto the request with no unaccounted drift). Cross-references: request `WS1-XM8-CONSOLIDATED-REFREEZE-REQUEST-01.md`; validation report `WS1-XM8-REFREEZE-VALIDATION-REPORT-01.md` (determination: READY FOR REFREEZE with conditions); Authority re-freeze draft `WS1-XM8-REFREEZE-AUTHORITY-DRAFT-01.md` (DRAFT — NOT ISSUED, NOT EXECUTED). The manifest remains byte-identical to pre-WS-1 state (ST-11); this section adds evidence only and records no manifest modification.

## 3.6 Consolidated re-freeze EXECUTED (act AUTHORITY-CHORAIS-MVP-ER-01-WS1-XM8-CONSOLIDATED-REFREEZE-01)

Date: 2026-12-13. All preconditions verified (act §4): 15 digests recomputed and matching; zero unattributed drift (lockdown = exactly the 15 request rows); regression acceptable. Execution: exactly 15 pin values replaced inside the manifest's `"files"` section (A1–A11, B1–B4; line-scoped, path-keyed; historical `rebaseline`/`recovery_re_pinned` sections preserved verbatim); diff vs HEAD = 15 changed lines. **Post-execution manifest SHA-256: `704bf26deeba356d22476b42587c80271d7a0727b7e26687faf620a0595941b8`** (pre-execution: `4b16b117…`). Post-execution verification: `tests/mvp/test_xm8_lockdown.py` **fully green — 3 passed, 403 subtests, 0 failed**; `tests/test_golden_runtime.py` green (4 passed / 32 subtests). Per act §6 the WS-1 preservation population is reconciled and the 15 prepared re-pins may be closed. Execution record: `WS1-XM8-REFREEZE-EXECUTION-RECORD-01.md` (incl. the recorded X710 sequencing note: the X710 act's two authorised pinned-test-file changes lie outside the re-freeze scope and are routed as a narrow follow-up re-pin item, not executed here).

## 3.7 X710 re-baseline EXECUTED (act AUTHORITY-CHORAIS-MVP-ER-01-WS1-X710-REBASELINE-01)

Date: 2026-12-13. The Act-1 fixture re-baseline modified two XM8-pinned files (both previously matching their manifest pins — the re-baseline record §8 "Freeze impact: none" claim is hereby corrected: **both files ARE pinned**):

| File | Original (manifest pin) | Resulting (current disk) | Attribution |
|---|---|---|---|
| `tests/golden/x69_asset_generators.py` | `ba646f09ec93b44d946a7e61e2f18ff7cefe62d35d9458db4fdb3ce6560f4844` | `089f015b0d8e04359add140faf3b11fdc8f5cfc35807c81caa5d9c8801857db5` | Act-1 authorised (A-1 carrier re-expression in synthetic double) |
| `tests/golden/governance/test_x710_contract_wiring_golden.py` | `4e96d3ad493622cac67675a434705a665cb6b9c8445f8630c50421ffd05f562f` | `cbf363b2b75675be032670a1f3eeb50e3ff3b19c2d17f066ed8ce922e43e4a6e` | Act-1 authorised (EXPECTED_SNAPSHOT admitted-name carrier) |

These two pins are **stale-by-authorisation**: Act 2 §3 confines the executed consolidated re-freeze to A1–A11 + B1–B4, so the manifest rows for these two paths have NOT been updated and the Executor will not update them without a separate narrow Authority re-pin act (two-line `"files"`-section change). Until that act issues, `tests/mvp/test_xm8_lockdown.py` is expected to fail on exactly these 2 subtests (verified 2026-12-13: 3 passed, 401 subtests passed, 2 subtest failures mapping 1:1 onto this table). The Act-2 15 re-frozen pins remain fully green. Cross-reference: `WS1-X710-REBASELINE-EXECUTION-RECORD-01.md`.

## 3.8 Narrow X710 re-pin EXECUTED (act AUTHORITY-CHORAIS-MVP-ER-01-X710-REPIN-01)

Date: 2026-12-13. The §3.7 stale-by-authorisation population was reconciled by the issued narrow re-pin act: the two X710 manifest rows (lines 351 and 396, `"files"` section only — pre-edit grep confirmed no occurrences of the old digest values in the historical sections) were updated to the Act-1 resulting digests `089f015b…` (x69 generator) and `cbf363b2…` (X710 golden test). Identities/digests taken verbatim from `WS1-X710-REBASELINE-EXECUTION-RECORD-01.md` §5. Pre-act manifest digest `704bf26d…` → **final manifest digest `6e132f69a06802e425c009abf1d2366de8413d448c89576305c82de7b8e7e63e`**. Diff vs HEAD = 17 lines: 15 belonging to the executed consolidated re-freeze (§3.6, matching its record exactly) + exactly 2 belonging to this act. Post-execution: `tests/mvp/test_xm8_lockdown.py` **fully green — 3 passed, 403 subtests, 0 failed**; golden+ingestion+runtime suites 332 passed, 62 subtests, 0 failed. The WS-1 preservation population is fully reconciled; zero attributed drift outstanding. Execution record: `WS1-X710-REPIN-EXECUTION-RECORD-01.md`.

## 4. Ledger discipline

- Resulting digests are point-in-time; final values are confirmed at Phase 6 against the completion-state tree and copied into D2/D9.
- No pinned file outside I-3..I-8/I-10/I-11 has been modified.
- Frozen API/vocabulary surfaces verified untouched after each pinned edit (SC-08): `_TOOL_CAPABILITY_IDS`, `capability_for_tool_id`, `chorais.runtime.__all__`, `provider_backed_tools.py` literals.
