# S7 Implementation Report — Mode B CLI Uplift

| Field | Value |
|---|---|
| **Status** | S7 COMPLETE · PAUSED — awaiting tech-lead review; S5 not started, not self-authorised |
| **Date** | 2026-09-30 |
| **Batch / Tranche** | HITL-3 / Batch M — Phase M.4.4 (Implementation Mode) |
| **Stage** | S7 — Mode B CLI uplift (R6/R7/R8; M.4.3 authorisation package §2) |
| **Authority** | Calum (figurativelycthulhu, tech lead) |
| **Executor** | Zed (GC) |
| **Authorisation** | M.4.4 implementation directive (S4-acceptance advancement ruling, 2026-09-30): S7 authorised under the binding S7 clarification; M-S7 lifted for authorised surfaces only; M.4.2 ownership review authoritative |

---

## 1. Scope Executed

S7 uplifted the two pre-existing Chorais cognition CLI surfaces and wired them
into the standard CLI setup (`chorais/cli/main.py`), executing cognition
through the ONE ADR-0092 delegation bridge. The uplift is an **extraction**
per the binding S7 clarification: command ownership, CLI semantics and CLI
alignment patterns were extracted; fabricated handlers, fabricated traces,
fabricated registry output and fabricated replay paths were **discarded, not
preserved**.

### Success criteria

| Criterion | Result |
|---|---|
| `chorais cognition` registered in the standard CLI setup (`_build_parser` + `main()` dispatch) | ✅ |
| Mode B executes cognition via the ADR-0092 bridge (`CognitionEngineRuntime.execute_delegation` — the ONE bridge) | ✅ |
| Chorais passes parameters (query) to the cognition engine; engine receives and accesses them; output returns to the Chorais execution point | ✅ (facade-capture + hydrator evidence) |
| Chorais-side identity (D-8): request carries computed `delegation_identity` + counter; facade echoes verbatim; CLI never re-derives | ✅ |
| One cognition implementation / one runtime / one delegation bridge — no duplicated execution logic (R8) | ✅ (asserted by construction and by test) |
| Fabricated surfaces removed (S7 clarification) | ✅ (disposal register §5.5) |
| Mode A (`cognition/cli/main.py`) unchanged — clean-room harness, LC-M4-S6-INGRESS surface protected | ✅ (zero mutations) |
| No behavioural runtime change outside the newly registered CLI surface | ✅ (cognition regression + full regression green) |
| Validation green (unit, integration, golden, dark) | ✅ 53/53 |
| Rollback path documented and real | ✅ §6 |

## 2. Ruling Carriage

| Ruling | Carriage in S7 |
|---|---|
| **R6** | Both `cognition_commands.py` and `cognition_integration.py` retained (not retired); ownership directions honoured: `cognition_integration.py` (engine-runtime design) is the authoritative **registered** surface; `cognition_commands.py` (semantic-pipeline design) retains the file-ergonomics command surface with its stale stage replaced by the bridge call; final file-level disposition deferred to S5. |
| **R7** | Mode B = thin runtime-backed cognition command under `chorais/cli`: runtime registry access (hub built via the proven `workspace-overlays` pattern, passed through to resolution — R5), context assembly (CLI version context → contract fields), delegation boundary execution. NOT a workflow runner: no scena/assembly/cluster orchestration, no provider routing. Mode A untouched. |
| **R8** | One cognition implementation: both Mode B surfaces route through the single shared core `run_cognition_delegation` (identity → materialise → ONE bridge → dematerialise); `cognition_commands.py` imports the same core (`assert cognition_commands.run_cognition_delegation is cognition_integration.run_cognition_delegation`). |
| **R12** | Mutation only. Production file count unchanged: two existing CLI files rewritten in place, one existing file extended (`main.py`), one existing snapshot amended. **No new production files created.** |
| **R5** | The hub is passed through to `execute_delegation(..., runtime_hub=hub)`; resolution remains the single `cognition/registry/resolve.py` path (hub-first, stdlib fallback). Proven live through the CLI: the default persona (`analyst@1.0.0`) resolves via the stdlib fallback when the hub does not carry it (integration evidence). |
| **D-8** | Identity computed Chorais-side via the authoritative owner (`compute_delegation_identity`); counter = 1 for the fresh CLI execution (DR-1 fresh-context semantics: counter starts at zero, first delegated crossing is 1 — the CLI invocation is a fresh execution); facade echo verified (`replay_metadata` == request pair); envelope ids derive from the identity. |
| **D-2** | Registry-resolved actor references only — `--persona` carries `actor_reference`; no expanded actor definitions in payloads. |
| **D-5** | Read-only governance envelope: the CLI carries `{}` (no authored X.9 derivation exists on the CLI path); cognition may not widen — nothing to widen. Governance activation remains M.5 (Ruling 11). |
| **D-7** | No `cognition replay` command: replay never re-delegates; replay is Chorais-runtime owned (`chorais run --mode replay`). Fabricated replay path discarded. |
| **§16.25.2 (cluster deferral)** | No `--cluster` option, no `ActorType.CLUSTER` wiring, no cluster-scoped identity/counters. Non-persona actors are rejected loudly by the bridge's existing PersonaModel gate (dark-tested) — no new cluster semantics introduced. |
| **DR-S6-2** | `query` is the canonical task input, stored verbatim (M-S9): the query command passes the CLI argument verbatim; the file command passes file content verbatim; the contract's non-empty-after-strip validation is the only gate. |
| **R1** | One delegation representation: delegation output is the real V1 delegation response envelope; the V2 display wrapping is removed from both uplifted files (V2 code itself untouched — S2 pin still holds). |

## 3. Mutation Inventory

### 3.1 Production mutations (4 files; no new production files)

| File | Mutation | Substance |
|---|---|---|
| `chorais/cli/cognition_integration.py` | Rewritten in place (uplift) | Authoritative registered Mode B surface: `register_cognition_subcommand` (grammar: `run <query> --persona --provider`, `inspect {personas,clusters,providers}`); shared core `run_cognition_delegation` (contract build + Chorais-side identity + authoritative materialise/dematerialise + ONE bridge with hub pass-through); `emit_delegation_response` (real V1 response envelope; json/yaml/text); `handle_cognition_run` / `handle_cognition_inspect` / `handle_cognition_command` (exit-code convention; canonical error surface). |
| `chorais/cli/cognition_commands.py` | Rewritten in place (uplift) | Retained file-ergonomics surface: `handle_cognition_file_run` (file content → verbatim query → the SAME shared core); `setup_cognition_commands` retained as the unwired alternate registration (R6; S5 disposition). All stale 8B.9 pipeline content and fabricated surfaces removed. |
| `chorais/cli/main.py` | 3 surgical edits | Top-level import of `register_cognition_subcommand`; registration in `_build_parser` (after the governance group, before sutarti); dispatch block in `main()` between governance and abyss (`return handle_cognition_command(args, version_context=version_context)` — the standard version context, consistent with the run path). |
| `chorais/runtime/cli_lsp_schema_snapshot.json` | Additive snapshot amendment | `cli.commands` regenerated from the live parser (test's own algorithm): exactly one `cognition` entry added; **zero entries removed, zero drifted** (proven before write). Test not weakened. Ratification requested (§5.1). |

### 3.2 Test mutations (4 new files)

| File | Tests | Area |
|---|---|---|
| `tests/unit/test_hitl_3_batch_m_s7_cli_mode_b_unit.py` | 25 | Registration semantics; shared-core contract construction + identity; loud failures; file ergonomics (verbatim content; shared-core routing); fabricated-surface absence. |
| `tests/golden/test_hitl_3_batch_m_s7_cli_mode_b_golden.py` | 9 | Happy paths: real response envelope honesty; identity-derived envelope id; §9.5 fresh-hub determinism (CLI variant); text/yaml emission; inspect snapshots; file-run. |
| `tests/dark/test_hitl_3_batch_m_s7_cli_mode_b_dark.py` | 10 | Unresolvable actor (via `main`); non-PersonaModel actor rejection; blank query; missing execution identity; replay-echo drift; wrong envelope kind; inspect failures; fabricated subcommands rejected through `main`. |
| `tests/integration/test_hitl_3_batch_m_s7_cli_mode_b_integration.py` | 9 | `main()` end-to-end; parser registration; one-implementation assertion; SDK hydrator fidelity of both crossing envelopes; CLI-request materialisation round-trip; response origin from the ONE bridge; default-persona stdlib fallback; file-run end-to-end. |

### 3.3 Governance / results artefacts

`tests/results/HITL-3/Batch-M/`: `s7-validation.json`, `s7-xm8-repin.json`,
`s7-golden-census.json`, `s7-cognition-regression.json`,
`testsuite-M4.json` (tranche aggregation target, regenerated at S7 final
state). Session log §16.26 appended. No XM8 re-pin required (verified: no
manifest-pinned file mutated — `persona_executor.py` and `chord/cli.py`
untouched).

## 4. Validation Report

### 4.1 Scoped S7 validation

`FASTLANE_SLA_SEC=8 python3 chord/tools/chord_test_runner.py --test-dir tests --pattern "test_hitl_3_batch_m_s7_*.py" --json --output …/s7-validation.json --max-workers 4`

**53/53 passed** (unit 25 · golden 9 · dark 10 · integration 9), 0 failed,
0 errors, 0 skipped, 100% pass rate.

### 4.2 Regression chain

| Run | Command target | Result | Delta vs baseline |
|---|---|---|---|
| XM8 lockdown | `tests/mvp` `test_xm8_lockdown.py` → `s7-xm8-repin.json` | **PASS** | No re-pin: no pinned file mutated |
| Golden census | `tests/golden` → `s7-golden-census.json` | **357/357** | 348 + exactly the 9 new S7 goldens — no drift |
| Cognition regression | `tests/cognition` → `s7-cognition-regression.json` | **3538/3538** | Unchanged — Mode A and cognition internals untouched |
| Full regression | `tests` → `testsuite-M4.json` | **17849/17849** (17 standing skips) | 17796 + exactly the 53 new S7 tests; `--max-workers 4 --only-failures` |

During the first full-suite run, one pre-existing freeze guard failed:
`tests/unit/test_runtime_api_freeze_x141.py::test_cli_schema_snapshot_frozen`
— the CLI schema snapshot pins the parsed CLI command surface, and the
authorised registration added `cognition`. Disposition: additive snapshot
amendment (§3.1), after which the freeze test and the full suite are green.
Reported for ratification (§5.1) per the S6 smoke-amendment precedent.
x499 passed in-run (stochastic latent concern — no action; S2
worker-saturation and SDK-fallback observations remain recorded, non-blocking).

## 5. Recorded Observations and Ratification Requests

### 5.1 CLI schema snapshot amendment — RATIFICATION REQUESTED

`chorais/runtime/cli_lsp_schema_snapshot.json` (`cli.commands`) was amended
additively: one `cognition` entry reflecting the authorised registered
surface. Zero existing entries removed or drifted (verified before write);
the freeze test was not weakened. Precedent: the S6 smoke allowlist
amendment (ratified post-hoc, additive, no assertion weakened).

### 5.2 DR-S7-1 — Mode B delegation-policy consultation — DECISION REQUESTED

DR-S3 ruled `DelegationProfile` as the authoritative delegation-policy owner
**for the workflow seam** (X.9 gate → profile consult → authorised?), where
the authored PersonaIR (and its `governance_metadata['delegation']` rules)
is on-path. S7 introduces a second Chorais-side ingress (the CLI). Evidence:

- The CLI resolves actors through the single resolver path (R5); hub persona
  adapters are raw workspace payloads or engine `PersonaModel`s — the
  authored PersonaIR governance metadata the profile coercion requires is
  **not on the CLI resolution path** (verified: `resolve.py:_coerce_runtime_model`
  materialises to engine models; hub builders register raw payloads).
- Any CLI-side policy derivation would need a new authored-metadata access
  path on non-workflow ingresses — i.e. a new derivation surface, which R12
  and the M.4.4 directive require to be raised, not improvised.

Options:

- **(i) Consult when authored; CLI-authorised default.** When the target
  persona carries authored delegation rules, honour them (max_depth=0 → loud
  refusal; forbidden wins; exact allowed_targets; require_explicit satisfied
  by the command being an explicit delegation request). No authored profile →
  the explicit CLI command authorises the crossing. Implementation reuses
  `PersonaExecutor._delegation_policy`/`_delegation_authorised` (extension of
  the authoritative owner; no second policy system) but requires resolving
  how authored governance metadata is reached from the CLI path.
- **(ii) Strict seam parity.** No authored profile → refuse. Makes Mode B
  unusable for stdlib personas (no authored delegation rules) — contradicts
  R7's thin runtime-backed command and the M.4 demonstrability criterion.
- **(iii) No consultation in S7 (implemented).** The CLI command is itself
  the explicit delegation request; workflow-scoped policy does not gate it.
  Recorded here for a future ruling when a governance consultation surface
  for non-workflow ingresses is designed.

**S7 implements (iii)** and requests the tech lead's ruling. The S1 crossing
freeze is unaffected either way: consultation is Chorais-side; Cognition
never consults.

### 5.3 Duplicate-intent consolidation disposition — RATIFICATION REQUESTED

The M.4.2 HIGH-RISK duplicate-intent pair is resolved: **one registered
surface** (`cognition_integration.register_cognition_subcommand`, wired by
`main.py`). Dual registration is structurally impossible (argparse rejects a
second `cognition` subparser). `cognition_commands.py` retains its file
ergonomics with real bridge-backed handlers and an unwired alternate
registration (`setup_cognition_commands`) — R6's retention honoured; its
final disposition (register-alternate ergonomics / retire / merge) is an S5
decision per R9, now reviewable with the extraction complete. The
authorisation package's phrase "both files register into the standard CLI
setup" is interpreted as: both files' extracted semantics live in the
standard-setup registration chain; exactly one can own the registered parser.

### 5.4 Default-persona stdlib fallback — positive evidence (record only)

`chorais cognition run <query>` with no `--persona` resolves the default
`analyst@1.0.0` through the resolver's hub-first → stdlib-fallback chain.
This is live proof of the single resolution path (R5) operating through Mode
B; covered by an integration test.

### 5.5 Fabricated-surface disposal register (S7 clarification compliance)

| Surface | Origin | Disposition |
|---|---|---|
| `handle_cognition_explain` (both files) | fabricated steps / dormant pipeline | **Rejected** — no real capability; explain is a query variant of run |
| `handle_cognition_trace` + fabricated timestamps | fabricated | **Rejected** — real traces ride `DelegationResponse.traces` in run output |
| `handle_cognition_replay` + always-true determinism | fabricated | **Rejected** — D-7: replay is Chorais-runtime owned; never re-delegates |
| Fabricated registry data (analyst/researcher/engineer/arbiter/openai/anthropic) | fabricated | **Rejected** — inspect is backed by real hub snapshot surfaces (`get_persona_snapshot`/`get_cluster_snapshot`/`get_provider_snapshot`) |
| Hardcoded execution ids (`cognition-run-001`…) | fabricated identity | **Rejected** — identity comes from the standard CLI version context + D-8 identity |
| `_get_cognition_engine` (stub `cognition.engine` import trap) | M.4.2 finding #2 | **Removed** |
| `get_cognition_registry` / `CognitionSemanticPipeline` dependency | dormant 8B.9 (S5 target) | **Removed** from the CLI files |
| `execute_cognition_command` V2 wrapping + `envelope_formatter` display | stale 8B.10 | **Removed** — delegation output is the real V1 response envelope (R1) |
| `--cluster` option | workflow semantics | **Rejected** — cluster deferral §16.25.2; bridge PersonaModel gate rejects non-persona actors loudly |
| `--output` per-command flag | superseded convention | **Rejected** — standard global `--output-format` inherited (standard-setup alignment) |
| `CLIOutputWrapper` usage | Batch-F designed, zero live callers | **Rejected for S7** — the live standard CLI alignment (canonical JSON stdout + `format_cli_error_output`) is used; wrapper activation would be a new output-pattern ownership |
| `setup_cognition_standalone_commands` | duplicate of Mode A | **Rejected** — Mode A owns the standalone cognition CLI (R7) |

### 5.6 x499

Unchanged — latent concern, non-blocking, passed in-run; no diagnosis
tranche authorised (standing disposition).

## 6. Rollback Verification

| Step | Action | Verified |
|---|---|---|
| 1 | `git checkout -- chorais/cli/main.py` (restores pre-S7 parser/dispatch) | File is git-tracked (`M`) — reversible |
| 2 | `git checkout -- chorais/cli/cognition_integration.py chorais/cli/cognition_commands.py` (restores pre-S7 stale content) | Files git-tracked (`M`) — reversible |
| 3 | `git checkout -- chorais/runtime/cli_lsp_schema_snapshot.json` (restores the frozen CLI schema) | File git-tracked (`M`) — reversible |
| 4 | Delete the four new S7 test files (untracked) | Verified untracked (`??`) |
| 5 | Rerun scoped validation + freeze test to confirm restoration | Rollback state = pre-S7 state (unregistered CLI, dormant surfaces) |

No state migration, no data formats, no XM8 manifest changes — rollback is
purely file-level. No git operations were performed (dirty-tree discipline
held throughout).

## 7. Behavioural Statement

**Changed:** the `chorais` CLI now exposes `chorais cognition run <query>
--persona <ref> [--provider <name>]` and `chorais cognition inspect
{personas,clusters,providers}`. `run` builds a runtime-backed delegation
request (Chorais-side D-8 identity, counter = 1 fresh execution), crosses
the ONE ADR-0092 bridge (`CognitionEngineRuntime.execute_delegation`) with
the runtime hub passed through (R5), loudly validates the response echo, and
emits the real delegation response envelope (json/yaml/text). `inspect`
prints real hub snapshot surfaces. Failures emit canonical CLI error JSON
with exit 1; fabricated subcommands are parse-level rejects (exit 2).

**Unchanged:** Mode A (`cognition/cli/main.py`) — untouched, clean-room.
The workflow delegation seam (S3/S4) — untouched (its statics are *reused*,
not modified). NATOS V1/V2 taxonomy — untouched (S2 pins hold). All
cognition-internal behaviour — cognition regression unchanged (3538/3538).
Default-green everywhere: no in-process path behaviour changes; the CLI is
additive surface. Delegation counters in workflow executions are unaffected
(CLI executions are fresh contexts; per-scena counters untouched).

**M.5 boundary:** unchanged. The CLI surfaces the engine's existing outputs
(`selected_persona_id`/`selected_output`/`cluster_prompt` orchestrator
payload) — fabricated orchestration outputs, absent provider execution,
inert consensus/arbitration, hydration loss and activation gaps remain M.5
work (Ruling 11); S7 wires delivery, not cognition capability.

## 8. Status

**S7 COMPLETE. PAUSED** — S5 (pseudo-envelope retirement, amended sequencing
per R9) not started, not self-authorised. Awaiting tech-lead review of the
stage and the §5 ratification/decision requests (§5.1 snapshot amendment;
§5.2 DR-S7-1 policy consultation; §5.3 consolidation disposition), then
advancement per the approved sequencing (S1→S2→S3→S6→S4→S7→**S5**→S8).

---

**Prepared By:** Zed (GC)
**For:** Calum (figurativelycthulhu, tech lead)