# ECOS-D:5 — §A1 Execution: CLI Mode B Transport Wiring & Operator-Facing Provider Invocation

```text
Work unit:      ECOS-D:5 (canonical identifier, FM-M2)
Friendly name:  §A1 Execution — CLI Mode B Transport Wiring & Operator-Facing Installed-CLI Provider Invocation
Tranche:        ECOS-D — Plugin Formalisation & Architecture — 1st Pass (DECOR-ECOS.4, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-21
Session:        ECOS-D-OPEN-01 (session-log.md)
Mode:           ECOS Evidence-First Governance, Plugin Formalisation
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE — implementation executed under AD-ECOS-D-5-CS-01 + AD-ECOS-D-EXECUTION-AUTHORITY-PACK-01 (2026-10-21); real-wired validation COMPLETE (§12); reconciliation PENDING
```

**Constraints honored:** the unit's internal authority gates are honored to the letter — **certified-surface authority event BEFORE provider-path/transport implementation** (inherited constraint, IN FORCE per A1: "Certified-surface authority requirements remain IN FORCE"); therefore **no transport or provider-path code has been written** and this record is the pre-gate deliverable (pre-gate phase statement; superseded by §12 — implementation since executed under AD-ECOS-D-5-CS-01); **deterministic-path byte-identity** expectation recorded as the standing regression bar (D2 precedent); **P-S5** real-wired discipline (the provider-path validation requirement is recorded as a gate condition — no mock-only validation will be accepted when implementation is authorised); **P-S6** no commits; **P-S7** no implementation beyond the gate; **D-R6/DP-7** claim boundaries held.

**Gate posture (per the recorded authority instruction):** the authority directed work through ECOS-D:1–:7 with pauses permitted when "certification gates are reached". ECOS-D:5 **reaches a certification gate** — this record constitutes the certified-surface authority-event request; implementation remains paused until that event occurs.

---

## 0. Governance Links (five-link chain, `fugue-governance/work-model.md` §4)

| Link | Reference |
|---|---|
| **Charter** | `ECOS-C/SUCCESSOR_TRANCHE_CHARTER.md` §6 item 6 (§A1 execution), §10 stream R-5; approved under AD-ECOS-D-CHARTER-01. |
| **DECOR** | `DECOR.md` — anchor DECOR-ECOS.4; unit frame row ECOS-D:5 ("§A1 execution — CLI Mode B transport wiring + operator-facing installed-CLI provider invocation (D-R3 ADOPT). Internal authority gates: certified-surface authority event before provider-path/transport implementation; deterministic-path byte-identity in transport's absence (D2 precedent); real-wired tests — no mock-only provider-path validation (P-S5)"); rulings **D-R3** (§A1 ADOPT, verbatim rationale recorded); inherited constraints (certified-surface authority requirement; deterministic-path byte-identity). |
| **Work unit** | This record. Debt basis: `programme-debt-register.md` §A row A1 (CLI Mode B transport wiring + operator-facing installed-CLI provider invocation; ECOS-A ruling A-R2 re-route). FM-M2 canonical ID `ECOS-D:5`. |
| **Evidence** | §4 (as-found estate), §5 (pre-gate formalisation), §7 (deterministic-path baseline runs), §12 (implementation outcome + validation). Evidence: `tests/results/ECOS/ECOS-D/ECOS-D-5-deterministic-path-baseline.{log,xml}`, `ECOS-D-5-provider-transport-real-wired.{log,xml}`, `ECOS-D-5-regression-chain.{log,xml}`, `ECOS-D-5-unitsuite-after.{log,xml}`. |
| **Reconciliation** | **PENDING.** |

## 1. Purpose of This Work Unit

ECOS-D:5 executes the adopted §A1 debt item (D-R3): formalise the **CLI Mode B transport-wiring architecture** and the **operator-facing installed-CLI provider invocation** design, and — once the certified-surface authority event is held — implement the transport wiring with real-wired validation. This record completes the pre-gate phase: the architecture is formalised (ASSESSED), the deterministic-path byte-identity bar is stated and evidenced on the current tree, and the authority event is requested. No transport implementation exists or is authorised by this record.

## 2. Method — Survey Performed (with locators)

1. **Debt basis:** `programme-debt-register.md` §A row A1 (L21) read; disposition D-R3 (`DECOR.md` L55) confirmed.
2. **Mode A/B definitional reads:** `docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md` L29–34 (Mode B = registered CLI surface sharing the cognition runtime), L251–257 (Mode A = clean-room developer ingress, `cognition/cli/main.py`); ADR-0081 cross-checked (three-root CLI split — not the Mode A/B definition).
3. **Shared-core census:** `cli/cognition_integration.py` — `run_cognition_delegation` L130–177 (docstring L145–146: "single shared execution core for Mode B"); signature `provider: str = "", provider_transport: Any = None` (L133–137); forwarding to `execute_delegation` (L239–243); the in-code comment at L158–166 (§4.5).
4. **CLI surface census:** `cli/main.py` `_build_parser` (21 subcommands, L93–873); `cognition run --provider` flag (L876–880 — execution parameter only; no transport surface).
5. **Provider-authority census:** `runtime/provider_runtime.py` `invoke_provider` (L239–241, X.9-gated) and `fallback_to_next_provider` (L361–365); repo-wide search confirming **no `provider_path` concept and no subprocess transport exists anywhere** in the tree.
6. **Precedent reads:** certified-surface authority event (Batch-P DECOR P-S2; carried ECOS-A DECOR L100, ECOS-B DECOR L78; binding on ECOS-D:5 per DECOR L129/L184); deterministic-path byte-identity D2 (Batch-P CHARTER_EVALUATION §15 L341–342; CAPABILITY_ASSESSMENT §6 C-7 L158–163).
7. **Deterministic-path baseline runs (real):** existing Batch-P CLI suites executed (§7).

## 3. Recorded Baseline Expectations (verbatim basis)

> §A1 (debt register §A row A1, dispositioned ADOPT by D-R3): CLI Mode B transport wiring + operator-facing installed-CLI provider invocation — "Recorded ECOS-D ownership, evidenced capability gap, and direct relevance to the ecosystem plugin substrate. ECOS-D is authorised to realise foundational architectural elements in code where necessary to validate and support the plugin architecture." (D-R3 verbatim rationale.)

> Inherited constraint (A1, IN FORCE): "Certified-surface authority requirements remain IN FORCE. … No standing pause is lifted by this opening event." (`DECOR.md` §A1.)

> Inherited constraint (D2 precedent): deterministic-path byte-identity for transport work — in the transport's absence, runtime behavior on the deterministic path is byte-identical to the pre-transport behaviour (Batch-P CHARTER_EVALUATION §15; CAPABILITY_ASSESSMENT §6 C-7).

## 4. Evidence — The §A1 Estate as Found

### 4.1 Mode B and its shared core (KNOWN)

Mode B is the **registered CLI surface sharing the cognition runtime** (ADR-0093 L29–34). Its single shared execution core is `run_cognition_delegation` (`cli/cognition_integration.py` L130–177). The core's signature already carries the designed transport seam: `provider: str = "", provider_transport: Any = None` (L133–137), forwarded to `execute_delegation` (L239–243). Today both default to inert values — **no transport is constructed anywhere in the CLI**.

### 4.2 Operator-facing invocation (KNOWN)

The operator surface exists: `cognition run --provider <name>` (`cli/main.py` L876–880) — an execution parameter only. There is no flag, surface, or documentation path by which an operator invokes a provider through an installed CLI transport; the §A1 capability gap is exactly this absent wiring.

### 4.3 Provider authority (KNOWN)

Provider invocation authority lives outside the CLI: `runtime/provider_runtime.py` `invoke_provider` (L239–241, X.9-gated) with `fallback_to_next_provider` (L361–365). No `provider_path` concept exists in the tree; no subprocess transport exists.

### 4.4 Precedents binding this unit (KNOWN)

- **Certified-surface authority event:** every prior transport/provider-path implementation (Batch-P) was preceded by a recorded authority event (P-S2); the requirement is carried ECOS-A (L100) and ECOS-B (L78) and binds ECOS-D:5 (DECOR L129/L184).
- **Deterministic-path byte-identity (D2):** transport work must leave the deterministic path byte-identical (precedent locators §2.6).

### 4.5 Recorded drift — the stale D2 comment (KNOWN, deliberately not modified)

`cli/cognition_integration.py` L158–166 carries an in-code comment: *"No CLI Mode B work is authorised (D2) — the CLI command handlers construct no transports"*. The D2 prohibition was **Batch-P-scoped and expired**; D-R3 now adopts §A1 as an ECOS-D work stream. The comment is factually stale as an authority statement (while its parenthetical observation — that handlers construct no transports — remains true today). This unit **does not edit the comment**: the authority act that lifts the gate (the certified-surface event) is the correct moment to supersede the comment alongside the transport implementation it would authorise. Recorded here so the drift is surfaced, never silent.

### 4.6 Register row posture (observed)

`programme-debt-register.md` §A row A1 reflects the pre-disposition state; the D-R3 ADOPT disposition lives in `DECOR.md` (authoritative). The register row's status update to point at the recorded disposition is a reconciliation-time programme-record action; not performed by this unit (no silent carry — the DECOR records the disposition).

## 5. Pre-Gate Formalisation (ASSESSED — implementation gated)

**P-1 — Transport-wiring architecture (the seam is already designed).** Mode B's transport seam is the shared core's `provider_transport` parameter (`cli/cognition_integration.py` L133–137, L239–243). The formalised architecture: **transports are constructed at the CLI handler layer and injected into the shared core; the shared core never constructs transports**; provider invocation authority remains where it is — `runtime/provider_runtime.py invoke_provider`, X.9-gated — and the CLI never becomes a provider authority. The wiring task, when authorised, is: resolve the operator-selected provider to a transport instance at the handler layer, pass it through the existing seam, and let provider_runtime exercise it under its existing gates.

**P-2 — Operator-facing invocation design.** The operator contract is `cognition run --provider <name>` against an **installed** CLI provider (packaging reachability evidenced by the Batch-P P4 suite, passing on the current tree — §7). The design keeps the flag's meaning unchanged (execution parameter) and adds the resolved-transport behaviour behind it: with the parameter unset, behavior is exactly today's deterministic path.

**P-3 — Deterministic-path byte-identity bar (D2).** In the transport's absence — and at implementation, when `--provider` is unset or resolves to the deterministic path — runtime behavior must be byte-identical to the pre-transport behaviour. The inert defaults (`provider: str = ""`, `provider_transport: Any = None`) already preserve identity structurally; the baseline runs (§7) evidence the deterministic path's current posture. Any transport implementation will be validated against this bar as a first-class regression requirement.

**P-4 — Validation contract (P-S5, binding at implementation).** No mock-only provider-path validation will be accepted: when the gate lifts, transport wiring is validated with real-wired tests (a real provider transport exercised through the real `invoke_provider` path), per P-S5 and DP-7. Mock-only validation was the recorded failure mode this discipline exists to prevent.

**P-5 — Scope boundary (D-R2/D-R3).** The unit wires transport **mechanism**, not provider features: no provider-specific implementation, no cloud-specific behaviour, no provider delivery (D-R2/D-R4). The transport is substrate.

## 6. Observations & Drift Register (G-1…G-3)

| # | Item | Evidence |
|---|---|---|
| G-1 | **Stale authority comment** at `cli/cognition_integration.py` L158–166 ("No CLI Mode B work is authorised (D2)") — Batch-P-scoped prohibition presented as current; contradicted by D-R3. Superseded at the gate-lifting event, not before (deliberate). | §4.5 |
| G-2 | **Register §A1 row not yet updated** to reference the D-R3 disposition — reconciliation-time programme-record action; disposition itself is authoritative in DECOR (no silent carry). | §4.6 |
| G-3 | **Greenfield transport surface.** No `provider_path`, no subprocess transport, no transport construction anywhere — §A1's gap is confirmed structural, not a matter of repairing existing wiring. | §2.5 |

## 7. Deterministic-Path Baseline Validation (real, existing suites — P-S5 posture)

Executed (Python 3.12.13, `.venv`): `tests/test_hitl_3_batch_p_p3_cli_trace_persistence.py` (Mode B CLI trace surface) and `tests/test_hitl_3_batch_p_p4_packaging_reachability.py` (installed-CLI reachability — the "installed-CLI" half of §A1's operator contract). **Result: 25 passed, 0 failed.** Evidence: `tests/results/ECOS/ECOS-D/ECOS-D-5-deterministic-path-baseline.{log,xml}`. Together with the ECOS-D:6 S7 after-run (25 passed — the Mode B unit suite), the deterministic Mode B path and the installed-CLI reachability posture are evidenced on the current tree, prior to any transport work.

## 8. Certified-Surface Authority Event — GATE SATISFIED (AD-ECOS-D-5-CS-01, 2026-10-21)

**Status: GATE SATISFIED.** The pause was a legitimate stop under the recorded authority instruction ("Do not pause … unless certification gates are reached"); the dedicated certified-surface authority event has now been recorded and implementation is authorised (§11).

**Authority event requested:** permission to implement the ECOS-D:5 transport wiring under the §5 architecture — specifically:

1. Constructing a transport at the CLI handler layer for `cognition run --provider <name>` and injecting it through the shared-core `provider_transport` seam (P-1/P-2);
2. Any provider-path code touched in doing so (the certified-surface scope);
3. Supersession of the stale D2 comment (`cli/cognition_integration.py` L158–166) at the same event (G-1).

**Standing validation conditions at implementation (recorded now, binding then):** deterministic-path byte-identity bar (P-3) and real-wired provider-path tests, no mock-only validation (P-4).

**What remains paused until the event:** all transport/provider-path implementation code. Nothing in this record implements it.

**Authority response received (2026-10-21):** **AD-ECOS-D-EXECUTION-AUTHORITY-PACK-01** (`.fugue/history/governance/AD-ECOS-D-EXECUTION-AUTHORITY-PACK-01_ECOS-D_EXECUTION_AUTHORITY_DISPOSITION.md`) grants *advance* execution authority for ECOS-D:5 "once the recorded tranche gates are satisfied", with "Certified-surface authority controls remain binding" as a standing condition and final determination "ECOS-D:5 EXECUTION PRE-AUTHORISED SUBJECT TO GATES" — receipt and executor reading recorded at §11.

## 9. Exit-Expectation Contribution

- O7/AC2: the §A1 debt item is adopted (D-R3, recorded at opening) and its execution is now formally scoped with a recorded architecture and gate posture — the closure-time execution outcome will be recorded against this unit's frame as required by `DECOR.md` §Exit Expectations.
- The gate pause preserves AC3 end-to-end: certified-surface work carries its own recorded authority event.

## 10. Reconciliation

**PENDING** — the unit is implementation-COMPLETE (§12); reconciliation will disposition the pre-gate formalisation, the implementation outcome, the G-1 supersession receipts, and the G-2 register-row action.

---

## 11. Authority Pack Receipt — AD-ECOS-D-EXECUTION-AUTHORITY-PACK-01 (2026-10-21)

Received and filed: `.fugue/history/governance/AD-ECOS-D-EXECUTION-AUTHORITY-PACK-01_ECOS-D_EXECUTION_AUTHORITY_DISPOSITION.md`; session-log §7.

**Pack substance for this unit:** advance execution authority granted for ECOS-D:5 — "once the recorded tranche gates are satisfied" — with conditions (DP-7 binding; P-S4–P-S8 binding; certified-surface authority controls binding; deterministic-path byte-identity binding; real-wired validation mandatory; mock-only insufficient) and expected outputs (transport architecture; invocation architecture; implementation artefacts; validation artefacts; acceptance recommendation). Final determination: "ECOS-D:5 EXECUTION PRE-AUTHORISED SUBJECT TO GATES."

**Executor reading (DP-7-labelled):** the pack does not itself constitute the §8 certified-surface authority event — it keeps certified-surface authority controls binding and conditions execution authority on "the recorded tranche gates" being satisfied, of which this unit's §8 event is the operative one. The §8 request therefore remained unanswered and the gate stood; no transport or provider-path code was written under the pack alone.

**Event received (2026-10-21): AD-ECOS-D-5-CS-01 — Certified-Surface Authority Event (AUTHORISED, effective immediately).** Filed: `.fugue/history/governance/AD-ECOS-D-5-CS-01_ECOS-D_5_CERTIFIED_SURFACE_AUTHORITY_DISPOSITION.md`; session-log §7. The act exercises exactly the remaining §8 gate and authorises: (1) CLI Mode B transport construction at the authorised handler-layer transport boundary; (2) provider-path wiring through the approved provider transport seam; (3) supersession of stale D2 commentary where replacement text reflects the ratified ECOS-D architecture; (4) real-wired provider-path validation; (5) deterministic-path byte-identity verification. Boundaries unchanged (no provider-feature delivery; no cloud-provider/AWS/RabbitMQ/Qdrant/RAG/PDF work; no unrelated execution-path changes). Required validation evidence: real-wired execution, provider-path execution, deterministic-path verification, byte-identity verification, regression evidence — mock-only insufficient. **DECISION: ECOS-D:5 CERTIFIED-SURFACE GATE SATISFIED; IMPLEMENTATION AUTHORISED. No further authority event is required before ECOS-D:5 execution.** This act confirms the executor reading above: the execution pack alone did not satisfy the gate; this dedicated event does.

---

## 12. Implementation Outcome (COMPLETE, 2026-10-21)

Implementation executed under **AD-ECOS-D-5-CS-01** (§8/§11 — certified-surface gate SATISFIED) plus the recorded **Authority Direction** (session-log §7) to execute the already-recorded implementation plan, under DECOR-ECOS.4 and AD-ECOS-D-EXECUTION-AUTHORITY-PACK-01. The §5 architecture (P-1…P-5) was realised as recorded; no deviation from the recorded design.

### 12.1 Code artefacts (substrate-focused; D-R2 architecture-led; P-5 scope boundary held)

1. **`chorais/runtime/delegated_provider.py` (NEW — shared substrate).** The delegated-provider execution mechanism, extracted **verbatim** from `PersonaExecutor._delegated_provider_execution`: artefact validation, the CR-08 governance-carriage gate (now parameterised via `require_governance_carriage`), routing-drift gate, identity/replay-echo drift gate, the canonical provider-request build (prompt, resolved model, provider_config, delegation carriage metadata), and the `invoke_provider` delegation — `invoke_provider` remains the single provider execution authority (DP-1; no second pipeline, no shadow path). `DEFAULT_COMPLETION_BUDGET = 1024` moved here with its M.5.4.F comment (value unchanged; `chorais.runtime.persona_executor` re-imports it, so the recorded host home remains importable).
2. **`chorais/cli/provider_transport.py` (NEW — handler-layer transport boundary).** `CLI_STAGE_ID` home move (re-exported by `cognition_integration` — seam parity with the P1/P2/S7 importers preserved); `build_cli_delegation_request` (verbatim extraction of the former shared-core request construction — one identity source; guards included); `build_cli_provider_context` (real `ExecutionContext`/`ProviderContext` per the x1311/ScenaExecutor real-context pattern — hub wired as both `registry_hub` and `registry`); `build_cli_provider_transport` (loud resolution gates BEFORE any delegation: non-empty `--provider`, non-empty `--model`, registry availability via `ProviderContext._has_provider`; closure over `execute_delegated_provider_request`).
3. **`chorais/runtime/persona_executor.py` (MODIFIED — thin delegate).** `_delegated_provider_execution` now delegates to the shared substrate with `require_governance_carriage=True` **pinned** — the host persona path keeps CR-08 mandatory (the ungoverned-default path never becomes the operational path). The constant definition was replaced by the re-import (all three internal uses and the evidence-referenced home keep resolving).
4. **`chorais/cli/cognition_integration.py` (MODIFIED — seam rewiring).** `run_cognition_delegation` gains the keyword-only `delegation_request` param (default None → the core builds via `build_cli_delegation_request`; provided → the handler-built request is shared with the transport closure — one identity source); the core still constructs no transports. `handle_cognition_run`: with `--provider` unset the assembled core kwargs are exactly the pre-ECOS-D:5 call (single call site; deterministic path byte-identical); with `--provider` set it builds the real hub (R5 runtime-hub precedent), the request, the real context, and the transport, passing all three across the seam. The parser gains `--model` (default ""). Loud guard: `--model` without `--provider` fails loudly.

### 12.2 D2 supersession receipts (G-1, per AD-ECOS-D-5-CS-01 item 3)

Both recorded stale-comment sites superseded with replacement text reflecting the ratified ECOS-D architecture: (a) the `cognition_integration.py` module docstring ("No CLI Mode B work and no transport construction (D2 unchanged)"); (b) the `run_cognition_delegation` docstring D2 paragraph (the §4.5/G-1 site). **G-1 scope extension recorded:** the module-docstring sentence — not explicitly listed in §4.5's locator, which cited the in-code comment — carries the same stale D2 authority statement and was superseded in the same act (same drift class; no additional authority question). Both supersessions state that the core still constructs no transports and that transport absence preserves the deterministic path byte-for-byte.

### 12.3 Recorded design decisions (executor decisions, DP-7-labelled)

1. **CLI transport `require_governance_carriage=False`** — the explicit operator-facing `--provider` invocation is the authorisation; the governance contract is carried as-is (`{}` for the CLI D-5 read-only posture) and the X.9 gate inside `invoke_provider` remains the enforcement instrument (ungoverned metadata → allowed; the gate's X.9 session-log line side effect is unchanged). The host path pins True. CR-08 is parameterised, not removed.
2. **Model resolution** — `--model` is the operator's model execution parameter; resolution order: artefact `model_name` (the CLI artefact carries none — no "model" added to runtime_metadata, matching the persona precedent) → closure `model_name`; an unresolvable model fails loudly before any delegation (`--model` required with `--provider`; no silent default).
3. **Home moves with re-exports** — `CLI_STAGE_ID` and `DEFAULT_COMPLETION_BUDGET` moved to the substrate/boundary modules with re-imports at the recorded homes; values unchanged; all recorded importers verified green.
4. **Test-pin supersessions (dated, in the test files, mirroring the ECOS-D:6 precedent):** (a) `tests/unit/test_hitl_3_batch_m_s7_cli_mode_b_unit.py` — `_run_args()` previously passed `provider="mock"`, which pre-:5 was an inert execution parameter; under :5 semantics it triggers the loud resolution gates, so the handler-emission pins now exercise the deterministic surface (`--provider` unset; `model=""` added for grammar fidelity) and `--provider` loud-gate behaviour is pinned by the new :5 suite. Before: 2F/23P → after: **25P/0F**. (b) `tests/test_hitl_3_batch_m_m5s3_provider_execution.py` — the delegated-path `invoke_provider` injection point moved with the mechanism (`chorais.runtime.persona_executor.invoke_provider` → `chorais.runtime.delegated_provider.invoke_provider`; 5 targets retargeted; dated note attached). The in-process-path pins (`invoke_provider_backend` in the x9/fastlane suites) were untouched and remain green. M5S3 after: **23P/0F**.

### 12.4 Validation evidence (AD-ECOS-D-5-CS-01 required classes — all real-wired)

| Requirement (AD-ECOS-D-5-CS-01) | Evidence |
|---|---|
| Real-wired provider-path execution | `tests/unit/test_ecosd5_provider_transport_real_wired.py` — **10 passed**: the full handler→bridge→backend path (real `RuntimeRegistryHubBuilder` hub, real `ProviderRegistry.register` of the shipped production `MockProviderAdapter`, real `ExecutionContext`, real `invoke_provider` — X.9 gate → request build → `ProviderExecutionRuntime` → backend), the deterministic no-provider handler run, the loud gates (unknown provider / provider-without-model / model-without-provider), and the substrate gates direct (routing drift, replay drift, CR-08 True-refusal, CR-08 satisfied-by-authored-contract, CLI False-executes). Zero provider-path mocks; the hub-builder wrap is the established R5 injection precedent (real builder + one real registration). Evidence: `tests/results/ECOS/ECOS-D/ECOS-D-5-provider-transport-real-wired.{log,xml}`. |
| Deterministic-path byte-identity verification | Structural (the unset-`--provider` handler branch passes exactly the prior core kwargs through a single call site) plus suite-level: Batch-P P3 (**19 passed**) and P4 (**6 passed**) green; S7 **25 passed**; the :5 no-provider handler test pins the observable deterministic contract (no provider block in outputs; D-8 echo counter 1). |
| Regression evidence | Chain run (P3+P4+S7+M5S3+P1+P2+O4+N1+x1311): **118 passed, 2 skipped** (skips = the LIVE reachability-gated tests). Full `tests/unit`: **9585 passed, 1 skipped, 0 failed** (106.85s). Evidence: `ECOS-D-5-regression-chain.{log,xml}`; `ECOS-D-5-unitsuite-after.{log,xml}`. |
| Invocation architecture | §5 P-1/P-2 realised as recorded: handler-layer construction → shared-core seam; provider authority stays X.9-gated at `provider_runtime`. |

### 12.5 XM8 posture (recorded loudly; no tranche-level refreeze)

The P7 provenance freeze pins `chorais/runtime/persona_executor.py` (manifest entry at digest `973eb2d8…`). The authorised substrate extraction necessarily modifies that pinned file, so the lockdown digest census gains exactly one drifted entry: lockdown run `tests/mvp/test_xm8_lockdown.py` = **78 failed subtests / 331 subtests passed** = the recorded Expected-Freeze-Event baseline (77, programme-close owned) **+1** (`persona_executor.py`; it matched its P7 pin at the §6 close posture). The manifest file itself is untouched — its frozen digest (`72586f2b…`) verifies unchanged — and the ledger is untouched; the documentation/pipeline determinism tests pass. No re-pin performed (standing XM8 discipline: re-freeze programme-close owned; ECOS-D non-goal). The +1 drift is the direct, authorised consequence of AD-ECOS-D-5-CS-01 and is surfaced to authority for the reconciliation/programme-close freeze event.

### 12.6 Boundaries held

No provider-feature delivery (no AWS/RabbitMQ/Qdrant/RAG/PDF/cloud work); no unrelated execution-path changes; protected areas untouched; no commits (P-S6); no unknowns closed (the U-C1-2/U-C2-3/U-C3-2/U-C4-2 recommendations are untouched; the ECOS-D:7 P-4 unification is untouched, awaiting authority timing); ECOS-C findings not reopened. Reconciliation remains PENDING (the reconcile stage owns the unit disposition and the G-2 register-row action).

---

*Filed: ECOS-D:5 (ECOS-D — Plugin Formalisation & Architecture — 1st Pass), 2026-10-21. Pre-gate formalisation COMPLETE; implementation COMPLETE under AD-ECOS-D-5-CS-01 (§12). The §5 architecture is ASSESSED (not ratified); the gate event is an authority act.*