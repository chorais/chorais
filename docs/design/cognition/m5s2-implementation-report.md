# M.5.2 Implementation Report — Prompt Projection and Provider Request Assembly

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-01 |
| Tranche | HITL-3 / Batch M — M.5 (Cognition Activation), stage M.5.2 |
| Status | COMPLETE — PAUSED FOR TRANCH REVIEW |
| Mode | Implementation under the M.5 authorisation package and the M.5.2 directive; requests only — no provider execution |

> **Path convention.** All paths are repository-relative; line references verified against the
> working tree on 2026-10-01. Authorisation basis: M.5 Authorisation Package (DP rulings,
> mandatory guards); stage directive: M.5.1 review report §7 (`m5s1-review-report.md`);
> discovery basis: `m5-candidate-structure.md` §M.5.2, `m5-discovery-report.md`.

---

## 1. Scope Executed

M.5.2 executed exactly as authorised: **prompt projection and provider request assembly —
requests only**. The deterministic chain

> Persona → materialised cognition model → prompt builder → prompt projection → provider
> request

is now producible for **any valid stdlib persona** through the delegated execution path,
without provider execution (no invocation, no transport, no retries, no fallback, no
shadow execution — DP-1/DP-5 binding).

| Criterion | Status |
|---|---|
| Builder-chain completeness | ✅ single shared prelude (`prepare_persona_prompt`); execution and assembly build byte-identical prompts (asserted) |
| Query-lineage preservation | ✅ `DelegationRequest.query` → `user_intent` → `prompt["query"]` → USER section verbatim (asserted end-to-end) |
| Request assembly correctness | ✅ `CognitionEngineRuntime.assemble_provider_request` through the shared ingress/resolution path |
| Provider request structure | ✅ artefact mirrors the canonical `ProviderRequest` field names; host-seam conversion to the typed contract proven |
| Contract completeness | ✅ D-8 identity echo, D-7 replay carriage, governance, routing, behaviour state, memory references, execution parameters all carried |
| Projection fidelity | ✅ structured prompt carried verbatim alongside its rendered projection |
| Behaviour-state carriage | ✅ `active_modes` carried; `triggered_modes` remain engine-derived (D-2 position) |
| Governance carriage | ✅ resolved profile/policy/risk + verbatim contract echo |
| No provider execution | ✅ zero invocation surfaces; artefact construction only |

**Scope clarification honoured:** projection was activated and hardened — not redesigned.
`PersonaPromptBuilder`, `render_text_prompt`, and `cognition/renderer/text_renderer.py`
(DR-S6-4/R2) are untouched.

---

## 2. Ruling Carriage

- **DP-1 (execution mechanism).** Provider-request construction is engine responsibility
  ("The cognition engine remains responsible for: capability construction, provider request
  construction, response interpretation"); provider execution authority remains with the
  host (`invoke_provider`). The delegated path consumes the existing runtime execution
  environment — no second execution pipeline, provider authority, provider protocol,
  routing authority, retry authority, or provider shadow path was created. M.5.2 built
  exactly the engine-side construction surface; M.5.3 will wire host consumption.
- **DP-4 (ingress lineage).** Assembly executes exclusively through the delegated path
  (envelope ingress → `DelegationRequest.from_dict` → resolver → shared prelude). No
  ingress-convergence work; LC-M4-S6-INGRESS untouched.
- **DP-5 (transport scope).** No transport path created; the artefact is the engine-native
  request plan, not a transport envelope (no NATOS wrapping — transport stays boundary/host
  at the M.5.3 seam).
- **DP-7 (grammar policy).** Routing remains contract-owned and host-owned: the artefact
  reads `runtime_metadata["provider"/"model"]` and neither selects nor defaults providers.
  Grammar, ProviderIR, and ProvenanceIR untouched.
- **DP-3 (memory).** `memory_outputs` untouched; memory carriage only (existing
  `memory_spec` → snapshot surface).
- **M-S9 loud-fail family.** Semantic violations fail loudly (`ValueError`): missing/blank
  provider routing; contract-shape violations (`TypeError`/`ValueError` per the S1 family);
  blank query rejected by the delegation contract (never silently normalised).
- **D-8 / DR-1.** Identity is echoed verbatim (`delegation_counter`/`delegation_identity`
  from `runtime_metadata`), never re-derived (S1 crossing freeze: no chorais imports).
  Wall-clock excluded from the artefact (`signal.timestamp` is `None`; host assigns at
  materialisation) — identical inputs produce byte-identical artefacts regardless of
  execution time.
- **D-7.** Replay metadata rides `metadata["replay_metadata"]` (echo-only, same keys as the
  response contract); assembly re-delegates nothing.
- **DR-S6-2 / DR-S6-3 / DR-S6-5.** Query is the canonical task input (`metadata["query"]`,
  `prompt["query"]`, USER section verbatim); permissive render untouched; USER section
  carries the query and nothing else (asserted).
- **CR-08.** Untouched: no provider-execution availability was added; the ungoverned-default
  question remains an M.5.3 gate.
- **EBA-P / ADR-0093.** Host owns authority (identity, governance, routing, execution);
  Boundary owns translation (envelope ingress validation + contract materialisation, shared
  single implementation); Engine owns capability (prompt construction, projection, request
  assembly). No responsibility crossed layers; the S1 cognition→chorais import set did not
  grow (cognition emits plain-dict contracts).
- **§16.25.2.** Cluster surfaces untouched; one dark test proves non-persona actors fail
  loudly at assembly (existing bridge check, unchanged).
- **No new architecture (M-S10/R12).** Two production files mutated, zero new modules, zero
  new contracts, zero new authority surfaces. ROE-P remains an independent future design
  note; not an M.5 dependency.

---

## 3. Mutation Inventory

| # | File | Change | Evidence |
|---|---|---|---|
| M1 | `cognition/engine/orchestrator.py` | Added `PersonaPromptStage` NamedTuple (:35–50) and `prepare_persona_prompt` (:135–177): the single shared prelude (memory scope → before hooks → behaviour → weights → prompt build). `_execute_personas` refactored to consume it — behaviour identical (verified: S3/S4/S7 + e2e green) | `test_execution_and_assembly_build_identical_prompts`; scoped §5 |
| M2 | `cognition/engine/runtime.py` | Extracted `_delegation_ingress` (:232–251) and `_resolve_delegation_actor` (:254–278) — single implementations of the S1 envelope validation and R5 resolution, shared by execution and assembly; `execute_delegation` refactored to consume them (behaviour identical); added `assemble_provider_request` (:281–425) — the M.5.2 assembly surface | scoped §5 (60 bridge/CLI tests pre-suite; 380 scoped) |
| M3 | `tests/test_hitl_3_batch_m_m5s2_request_assembly.py` | NEW — 26 tests: golden (analyst full-carriage, any-stdlib-persona breadth ×6, host-seam conversion, execution↔assembly prompt parity, identity-less permissive echo), determinism (×2), dark (×10 incl. parametrised), integration (real delegated envelope, Mode B shape unchanged) | §5 |

Not modified (assertion of scope discipline): prompt builder, renderer, `text_renderer.py`,
provider clients/dispatcher, delegation contracts, response contract (`DelegationResponse`
untouched — reserved fields gain semantics only in M.5.3+), registry surfaces, grammar,
stdlib sources, memory/behaviour/weights/consensus/arbiter engines, CLI registration,
ADRs.

**Design note (single implementation).** The prelude extraction exists so request assembly
cannot drift from execution: both paths call `prepare_persona_prompt`, which allocates the
memory scope, runs before hooks, evaluates pre-execution behaviour, composes effective
weights, and builds the structured prompt. Trace recording stays with the execution caller
— projection is not execution and records no trace events.

---

## 4. Request Artefact Contract (canonical assembly semantics)

`assemble_provider_request(envelope, *, repo_root, runtime_hub=None) -> dict` returns a
plain-dict artefact mirroring the canonical `ProviderRequest` field names
(`chorais/providers/models.py:115–173`); the host converts to the typed contract at the
M.5.3 seam. Field parity with `ProviderRequest.to_dict()` is proven against the real typed
model (`test_artefact_converts_to_canonical_provider_request`).

```
{
  provider_name,          # runtime_metadata["provider"]; REQUIRED non-empty (loud ValueError otherwise)
  model_name,             # runtime_metadata["model"] or None (contract-optional)
  signal: {
    text,                 # render_text_prompt(prompt) — SYSTEM persona/behaviour/context + USER query + ASSISTANT
    metadata: {persona_id, version, projection:{builder, renderer}},
    source: "system",     # engine-composed signal from a persona specification
    timestamp: None,      # HOST assigns wall-clock at ProviderRequest materialisation (M.5.3)
  },
  parameters,             # request.execution_parameters verbatim — cognition neither defaults nor interprets
  metadata: {
    execution_id, stage_id, actor_reference, actor_type,
    query,                # canonical task input, verbatim (DR-S6-2)
    replay_metadata,      # {delegation_counter?, delegation_identity?} echo-only (D-8/D-7)
    governance: {profile_id, policy_version, risk_level, governance_contract},
    routing,              # as-resolved provider/model (host-owned, echoed)
    behaviour_state,      # D-2 position: active_modes carried; triggers engine-derived
    memory_references,
    prompt,               # structured builder output verbatim (projection-fidelity surface)
  },
}
```

Canonical rules established by this stage (presented for ratification at pause):

| # | Rule | Rationale |
|---|---|---|
| **D-M5.2-1** | Provider-routing loud requirement: assembly raises `ValueError` when `runtime_metadata["provider"]` is absent/blank | A provider-ready request without a provider is semantically invalid (M-S9); cognition fabricating a default would create a routing authority (DP-1/DP-7 violation) and normalise an ungoverned-default path (CR-08 spirit). Mode B's `--provider ""` default is untouched (it does not call assembly; M.5.3 must rule Mode B routing) |
| **D-M5.2-2** | `signal.timestamp = None` with host-assignment at the M.5.3 seam | The artefact must be byte-identical for identical inputs regardless of execution time (D-8 wall-clock exclusion); wall-clock belongs to transport materialisation (host precedent: `persona_executor.py:850`) |
| (recorded) | `parameters` propagate `execution_parameters` verbatim; no cognition-owned provider defaults | Cognition does not interpret provider parameters (DP-1); the host seam governs them |
| (recorded) | `source: "system"` | The signal is engine-composed from a persona specification; the query inside it remains the user's task input (USER section) |

---

## 5. Validation Report

### 5.1 Scoped validation — GREEN

`FASTLANE_SLA_SEC=8`, direct pytest, 26 files spanning the mutated surfaces and every
direct consumer (new suite, M.5.1 suite, M.4 S1–S8 golden+dark waves, S1 integration,
Batch I runtime CLI, Batch K hydration, cognition e2e, contract runtime integration,
prompt-generation smoke, cognition end-to-end, registry resolution):

> **380 passed, 0 failed** (16.7s; warnings are the pre-existing `utcnow` deprecations)

Pre-suite refactor check: S3/S4/S7 golden+dark + cognition e2e (60 tests) ran green
immediately after the M1/M2 refactors, before the new suite was written.

### 5.2 Full-suite regression — GREEN (single clean run)

Runner configuration per the ratified M.4 terminal configuration
(`FASTLANE_SLA_SEC=8 ./scripts/chord-test-all --max-workers 4 --only-failures`):

> **17,982/17,982 passed, 0 failed, 0 timed out, 17 standing skips — 100.0%** (468.4s)

Artefact: `tests/results/HITL-3/Batch-M/testsuite-m5s2.json`. No x499 contention this run
(single clean pass; the M.5.1 two-run chain remains the standing classification evidence).

**Test-count accounting (exact):** M.5.1 terminal 17,956 passed + 17 standing skips →
M.5.2 terminal **17,982 passed + 17 standing skips**. Delta = **+26** — exactly the new
M.5.2 suite; zero tests removed, zero weakened, zero stale pins encountered (no
amendments required).

### 5.3 Classes delivered

Unit + integration + golden + dark (minimum per the authorisation package), plus
determinism and host-seam contract tests: all five validation classes present in §3/M3 and
green in §5.1/§5.2.

---

## 6. Rollback Verification

No destructive git operations (standing rule). The stage is two pure modifications of
tracked files and one pure addition; rollback is a reverse-apply of exactly M1–M3:

1. **`cognition/engine/orchestrator.py` (M1).** Reverse-apply: delete `PersonaPromptStage`
   and `prepare_persona_prompt`; restore the `typing` import to
   `from typing import Sequence`; restore `_execute_personas`'s inline prelude
   (`builder = PersonaPromptBuilder()` before the loop; per-model
   memory/hook/behaviour/weights/build calls, per the pre-stage form).
2. **`cognition/engine/runtime.py` (M2).** Reverse-apply: delete
   `assemble_provider_request`, `_delegation_ingress`, `_resolve_delegation_actor`; remove
   the `render_text_prompt` import; restore `execute_delegation`'s inline ingress
   validation and inline resolution (pre-stage form).
3. **`tests/test_hitl_3_batch_m_m5s2_request_assembly.py` (M3).** Pure addition — delete
   the file.
4. **Runner artefacts.** Delete `tests/results/HITL-3/Batch-M/testsuite-m5s2.json`.

Post-rollback verification path: re-run §5.1's scoped set (expect 354 passed, i.e. minus
the 26 M.5.2 tests) and confirm git shows only the pre-existing workspace state. The
working tree carries the standing pre-existing uncommitted tranche work, so HEAD-restoration
is not a valid rollback path — reverse-apply per above is authoritative (ratified S5
git-HEAD-drift caveat).

---

## 7. Recorded Observations (record-only; no mutation performed)

| # | Observation | Evidence | Disposition |
|---|---|---|---|
| O-1 | Mode B's default `--provider ""` cannot assemble (loud per D-M5.2-1); Mode B request assembly is not wired until M.5.3, which must rule Mode B provider-routing requirements | `cognition_integration.py:149–153` (Mode B `runtime_metadata`); assembly contract §4 | M.5.3 design input — recorded, not repaired |
| O-2 | The M.5.3 seam must assign the wall-clock `signal.timestamp` when converting the artefact to the typed `ProviderRequest`; artefact determinism depends on the host, not the engine, owning that field | §4 D-M5.2-2; `persona_executor.py:846–851` host precedent | M.5.3 design input |
| O-3 | Stdlib personas materialise the manifest version form (`"1.0"`), not the directory form (`"1.0.0"`); the artefact echoes the materialised model verbatim | test evidence (breadth parametrisation) | Pre-existing materialisation convention (M.5.1 territory); recorded only |
| O-4 | Effective weights in the artefact prompt carry the WeightComposition engine's fixed `intent_bias`/`risk_bias` (+0.1 each) — the M.3 finding resurfaces in the projected surface | `weights/engine.py:120–147`; test evidence | Future weights-activation concern (M.5.4-adjacent or later ruling) |
| O-5 | Assembly allocates the persona memory scope through the shared prelude, registering an ephemeral scope entry for the execution id; content is deterministic and re-allocation by a later real execution is idempotent; the manager is ephemeral and instance-scoped | `memory/manager.py:94–117` | Accepted consequence of single-prelude fidelity; recorded |
| O-6 | `DelegationResponse` untouched: reserved response fields (`adjudication_outcomes`, `memory_outputs`) keep their M.4 semantics; response-contract evolution begins only with M.5.3 interpretation work | `cognition/delegation/contracts.py:224–313` unchanged | Per the M.5.2 directive: requests only |

---

## 8. Decision Points for Tech-Lead Ratification

| # | Decision | Implemented position | Alternatives considered (and why rejected) |
|---|---|---|---|
| **D-M5.2-1** | Provider-routing requirement for assembly | Loud `ValueError` on absent/blank `runtime_metadata["provider"]` | (a) Permissive artefact with empty provider — would emit non-provider-ready requests and invite an ungoverned-default path (CR-08 spirit); (b) cognition-side provider default (e.g. "local") — creates a routing authority in the engine, violating DP-1/DP-7. Loud failure keeps routing contract-owned and host-owned. |
| **D-M5.2-2** | Signal timestamp carriage | `signal.timestamp = None`; host assigns wall-clock at `ProviderRequest` materialisation | (a) Engine-side `datetime.now()` — would make artefacts non-reproducible and violate D-8 wall-clock exclusion; (b) omit the key — breaks field parity with `ProviderRequest.to_dict()` and hides the host assignment obligation. `None` keeps parity, determinism, and an explicit seam contract. |

---

## 9. Pause Statement

M.5.2 is complete, validated (unit / integration / golden / dark / determinism at minimum,
per the authorisation package), and documented. Per the M.5 authorisation:

> No stage may self-authorise the next. Pause upon completion for review.

**Paused.** Awaiting tranche review of this report, the M.5.1 review report, the validation
artefact (`tests/results/HITL-3/Batch-M/testsuite-m5s2.json`), and the §8 decision points.
**M.5.3 (Provider Execution Wiring) is NOT self-authorised.**
