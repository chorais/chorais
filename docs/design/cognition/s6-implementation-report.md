# S6 Implementation Report — Renderer Query Wiring (Query-Lineage Repair)

| | |
|---|---|
| **Authority** | Calum (Tech Lead) |
| **Executor** | Zed (GC) |
| **Batch / Tranche** | HITL-3 / Batch M — M.4.4 Implementation Mode |
| **Stage** | S6 — Renderer Query Wiring (pulled forward by R10, ahead of S4) |
| **Status** | COMPLETE — validation green — **PAUSED awaiting review** |
| **Date** | 2026-09-30 |
| **Authorisation** | M.4.4 execution plan (S1–S3 accepted; sequencing amendment S3 → S6 per tech-lead advancement ruling, session log §16.24.1; DR-S6 ruled 2026-09-30 and recorded in session log §16.24.2; S6 authorised under M-S7-lifted surfaces) |

---

## 1. Scope Executed

S6 executed exactly as authorised: the producer-side query-lineage repair
(DR-S6-1, Option P). One production file mutated (`cognition/prompt_builder/persona.py`).
The renderer (`cognition/provider/render.py`) is byte-untouched — its existing
contract is now satisfied by the producer instead of the renderer being taught
carrier-fallback semantics. Single canonical lineage established:

```
DelegationRequest.query
        → ExecutionContext.user_intent
        → prompt builder top-level "query" key
        → renderer USER section
```

Zero new production files (M-S10). S6 is an engine-wide repair (DR-S6-4):
every ingress path that builds persona prompts through
`PersonaPromptBuilder` benefits — delegation exposed the defect; the defect
predates delegation.

Success criteria check (directive + DR-S6 rulings):

| Criterion | Status |
|---|---|
| DR-S6-1 — Option P: producer emits the structure the renderer expects; renderer untouched; no fallback semantics taught | ✅ single-line production mutation; renderer byte-untouched; dark test pins that the renderer learned **no** fallbacks |
| DR-S6-2 — query source is `context.user_intent`, verbatim; `input_payload["query"]` is NOT the canonical source | ✅ lineage + verbatim-carriage tests; decoy `input_payload["query"]` test-pinned as never reaching USER |
| DR-S6-3 — permissive render: populate USER when a query exists, empty USER when not, never raise | ✅ dark tests: empty / whitespace-only / non-string `user_intent` carried verbatim without raising; `PromptBuildError` paths unchanged |
| DR-S6-4 — scope: `cognition/renderer/text_renderer.py` untouched (R2); repair is engine-wide, not delegation-only | ✅ CEIT surface untouched; repair applies through the shared builder |
| DR-S6-5 — USER section carries the query only, verbatim | ✅ USER-isolation test (no memory/governance/persona/behaviour/runtime carriers injected) |
| R10 — `DelegationRequest.query` reaches rendering (bridge fully demonstrable) | ✅ integration through the **real S3 seam**: delegated payload exposes the engine-built prompt at `selected_output.prompt` with USER = query |
| M-S8 — no renames; pre-S6 prompt key set preserved | ✅ key-set test pins the exact pre-S6 keys plus the additive `query` |
| M-S9 — preserve, canonicalise, or fail | ✅ query stored verbatim, never mutated or normalised |
| Determinism verification surface untouched | ✅ |
| Validation mandate (readiness §7): renderer USER-section test — delegation `query` flows through to rendered output; unit + golden + dark + integration through the S3 seam | ✅ 27/27 scoped |
| Validation green (regression chain) | ✅ golden census 340/340; cognition 3538/3538; XM8 3/3; full regression 17729/17729 (§4) |
| Rollback path documented | ✅ §6 |

---

## 2. Ruling Carriage

- **R10 (pull-forward).** Satisfied: the bridge is now demonstrable
  end-to-end. The integration suite proves `DelegationRequest.query` survives
  the real delegated path — seam → `ExecutionContext.user_intent` → builder
  `query` key → renderer USER — observable in the delegated result payload
  without test doubles.
- **DR-S6-1 — Option P, producer-side repair.** `PersonaPromptBuilder.build`
  emits the top-level `query` key; the renderer reads it through its
  existing contract. The renderer was NOT taught `query` →
  `input_payload["query"]` → `instructions["user_intent"]` fallback
  precedence — one truth location, no precedence ambiguity.
- **DR-S6-2 — query source = `context.user_intent`, verbatim.** The builder
  emits `context.user_intent` directly; `input_payload["query"]` is an
  ingress-specific placement and is explicitly NOT used as the source
  (decoy-tested). The query is one semantic element of the future prompt
  projection, not the prompt itself.
- **DR-S6-3 — permissive render.** No `ValueError` on missing/empty query;
  empty USER section rendered exactly as the query-less renderer use always
  did. The S1 loud-fail ruling applies to authority-boundary contracts;
  prompt rendering is not one. Existing `PromptBuildError` paths (missing
  `persona_id`, malformed context) are test-pinned unchanged.
- **DR-S6-4 — scope confirmation.** `cognition/renderer/text_renderer.py`
  (CEIT chain) untouched per R2 (preserve discipline, retire authority). The
  repair is engine-wide: CLI, simulation, delegation and future ingress
  paths converge on the canonical task-input abstraction at the builder.
- **DR-S6-5 — USER = query only.** No memory values, governance metadata,
  execution context, persona metadata, behaviour descriptors or runtime
  metadata enter USER; those remain in their existing structured locations.
- **M-S8 — no renames.** The `query` key is purely additive; no existing
  symbol renamed; the pre-S6 key set is pinned by test.
- **M-S9 — preserve, canonicalise, or fail.** Query carried verbatim —
  whitespace-only and empty values are stored as-is, never silently
  normalised.
- **Architectural observation recorded, not implemented:** Persona
  Specification → Cognition Context → Prompt Projection remains out of M.4
  scope (session log §16.24.2 closing note). S6 establishes only the
  canonical task-input lineage.

---

## 3. Mutation Inventory

### Production (1 file, extended)

| # | File | Mutation | Nature |
|---|---|---|---|
| 1 | `cognition/prompt_builder/persona.py` | **Extended** (DR-S6-1 Option P) | `PersonaPromptBuilder.build` emits the top-level `"query": context.user_intent` entry (immediately after `"prompt_type"`), with a 4-line lineage comment citing DR-S6-1/2. Renderer untouched. |

### Test (4 files new, 1 amended)

| # | File | Area |
|---|---|---|
| 2 | `tests/unit/test_hitl_3_batch_m_s6_renderer_query_unit.py` | Lineage source (`user_intent` canonical), `input_payload["query"]` decoy not canonical, verbatim carriage, USER renders query, query-less empty USER, USER isolation (DR-S6-5), determinism, pre-S6 key set preserved (M-S8) (8 tests) |
| 3 | `tests/golden/test_hitl_3_batch_m_s6_renderer_query_golden.py` | Happy paths: delegation-shaped context → USER = query; determinism; persona stays in SYSTEM; CLI-shape projection (records the §5.2 friction); simulation-shape; `LocalClient.generate_json` untruncated `rendered_prompt` USER = query; text-mode truncation documented (7 tests) |
| 4 | `tests/dark/test_hitl_3_batch_m_s6_renderer_query_dark.py` | Permissive render (empty / whitespace / non-string `user_intent` carried verbatim, no raise), query-less no-raise, decoy `input_payload` never reaches USER, renderer taught NO fallbacks, `PromptBuildError` paths unchanged (8 tests) |
| 5 | `tests/integration/test_hitl_3_batch_m_s6_renderer_query_integration.py` | Real S3 seam — delegated result payload exposes the engine-built prompt at `payload["selected_output"]["prompt"]` (no test doubles); lineage + verbatim carriage (padded query) through seam → renderer; in-process default path untouched (`MockProviderRegistry`, `backend.call_count == 1`, no `delegated` metadata) (4 tests) |
| 6 | `tests/smoke/test_prompt_generation_output.py` | **Amended** — prompt-key allowlist gains `"query"` with the DR-S6-1/2 ruling chain cited in-line (§5.1; ratification requested) |

### Governance artefacts (this stage)

| # | Artefact | Note |
|---|---|---|
| 7 | `conversation_history/HITL-3/Batch-M/session-log.md` | §16.24 (16.24.1 S3 review rulings, 16.24.2 DR-S6 ruling record, 16.24.3 execution record) |
| 8 | `docs/design/cognition/s6-implementation-report.md` | This report |

### Results artefacts (this stage)

- `tests/results/HITL-3/Batch-M/s6-validation.json` (scoped, final code state)
- `tests/results/HITL-3/Batch-M/s6-xm8-lockdown.json` (3 green — no re-pin required)
- `tests/results/HITL-3/Batch-M/s6-golden-census.json` (340 green)
- `tests/results/HITL-3/Batch-M/s6-cognition-regression.json` (3538 green)
- `tests/results/HITL-3/Batch-M/testsuite-M4.json` (tranche aggregation — final code state, 17729 green)

---

## 4. Validation Report

### 4.1 Scoped S6 validation — GREEN

`FASTLANE_SLA_SEC=8 chord_test_runner --pattern "test_hitl_3_batch_m_s6_*.py"`:
**27/27 passed** (unit 8, golden 7, dark 8, integration 4), 0 failed,
0 timeout. Run at the final code state (golden = happy paths, dark = failure
modes and bad inputs — actively both).

### 4.2 Regression chain — GREEN

| Run | Scope | Result |
|---|---|---|
| XM8 lockdown | `tests/mvp/test_xm8_lockdown.py` | **3 passed + subtests** — **no re-pin required**: neither `prompt_builder/persona.py` nor `provider/render.py` is manifest-pinned (verified before running) |
| Golden census (DR-2) | `tests/golden` (62 files) | **340/340 passed** — S3's 333 + exactly the 7 new S6 golden tests; no drift |
| Cognition regression | `tests/cognition` (130 files) | **3538/3538 passed** |
| Full regression (run 1) | whole `tests` tree, 4 workers | **17728/17729** — one failure: the smoke prompt-key allowlist predating `query` (§5.1) |
| Smoke re-run (post-amendment) | `tests/smoke/test_prompt_generation_output.py` | green |
| Full regression (final state) | whole `tests` tree, 4 workers | **17729/17729 passed**, 0 failed, 0 timeout, 17 standing skips |

Full regression delta vs the S3-recorded evidence (17702): **+27 = exactly
the new S6 tests**. x499 passed within the run (stochastic latent concern —
no action). The mutated production file is diagnostics-clean.

---

## 5. Recorded Observations

### 5.1 Smoke prompt-key allowlist amendment — DECISION REQUESTED

`tests/smoke/test_prompt_generation_output.py` pins a prompt-key allowlist
that predates the `query` key. Full-regression run 1 failed **1/17729** on
this pin (the persona prompt now legitimately carries `query`). Amended per
the S3 guard-amendment precedent (amend + ratification request): `"query"`
added to the allowlist with the DR-S6-1/2 ruling chain cited in-line. Smoke
re-run green; full regression re-run green.

**Ratification requested** for the amended allowlist (additive key, ruling
chain cited; no assertion weakened).

### 5.2 Ingress `user_intent="analysis"` hardcode friction — recorded, NOT repaired (surfaces outside S6 scope)

Six cognition tooling/ingress surfaces hardcode `user_intent="analysis"` in
their `_build_context` fixtures while the real query rides
`input_payload={"query": query}`:

| Surface | Anchor |
|---|---|
| `cognition/cli/main.py` | `_build_context` (~:60–70) |
| `cognition/simulation/cli.py` | `_build_context` (~:72–82) |
| `cognition/tools/benchmark.py` | `_build_context` (~:55–65) |
| `cognition/tools/debug_personas.py` | `_build_context` (~:72–82) |
| `cognition/ui/cluster_viewer.py` | `_build_context` (~:84–94) |
| `cognition/ui/persona_viewer.py` | `_build_context` (~:90–100) |

(and the smoke-test fixture context, `tests/smoke/test_prompt_generation_output.py`).

Under the ratified lineage (DR-S6-2) these ingress paths now render
`USER = "analysis"` rather than the actual CLI/UI query — the user-visible
consequence S6 exposed. The friction **predates S6**: the M.3 materialisation
analysis already recorded "Binding absent from the orchestrator (stub only);
callers hardcode `user_intent="analysis"`, `risk_level="medium"`".
DR-S6-2 states that CLI, simulation, delegation and future ingress paths
"converge on the same canonical task-input abstraction" — convergence for
these surfaces is a one-line-shaped repair per surface (`user_intent` ← the
real query) but the surfaces are **outside the S6 mutation scope** and
require a fresh tech-lead ruling. Flagged for disposition; no repair
attempted.

### 5.3 Delegated-path observability (positive result)

The delegated result payload exposes the engine-built prompt at
`payload["selected_output"]["prompt"]` — proven through the real S3 seam with
no test doubles. Query lineage is now observable end-to-end through the
bridge: request → seam → `ExecutionContext.user_intent` → builder `query` →
renderer USER. R10's "bridge not fully demonstrable until query reaches
rendering" is closed.

### 5.4 LocalClient text-mode truncation (test-strategy note)

`LocalClient.generate` truncates rendered prompts at 400 characters (the
USER section falls beyond the cut in long prompts); `generate_json`'s
`rendered_prompt` is untruncated. S6 asserts USER content via the latter;
the text-mode prefix behaviour is documented in the golden suite. Recorded
because it materially shaped the test strategy; no defect implied.

### 5.5 Renderer SYSTEM embedding of prompt context (test-strategy note, renderer untouched)

The renderer embeds the prompt `context` (including `input_payload`) as JSON
inside the SYSTEM section, so decoy carriers (e.g. `input_payload["query"]`)
legitimately appear in SYSTEM. Dark assertions are therefore USER-section
scoped. Recorded because it materially shaped the dark tests; renderer
untouched per DR-S6-1.

### 5.6 M.5 boundary unchanged

Fabricated execution, absent provider execution, inert consensus /
arbitration / traces are untouched by S6. S6 changes **what is observable**,
not **what is executed**. The M.4-vs-M.5 classification from M.4.2 stands.

---

## 6. Rollback Verification

Rollback is a reverse-apply of the documented mutations; no data migration
and no runtime state exist. The builder change is byte-reversible.

| Step | Action |
|---|---|
| 1 | Revert `cognition/prompt_builder/persona.py` — remove the 4-line lineage comment and the `"query"` entry (one contiguous block after `"prompt_type"`) |
| 2 | Revert `tests/smoke/test_prompt_generation_output.py` — remove `"query"` and its comment from the allowlist |
| 3 | Delete the four S6 test files (§3 rows 2–5) |
| 4 | Delete the `s6-*.json` result artefacts; re-run the full tree to regenerate `testsuite-M4.json` at the pre-S6 count (17,702 + S1–S3 evidence) |
| 5 | Re-run: smoke suite, golden census, XM8 lockdown — expect green at the pre-S6 state (the reverted allowlist again matches the query-less prompt) |

No runtime state exists to roll back: the mutation is a pure build-output
change; delegation default-off is unaffected; the behavioural surface is
limited to the prompt dict.

---

## 7. Behavioural Statement

Every persona prompt produced by `PersonaPromptBuilder.build` now carries a
top-level `query` key equal to `context.user_intent` verbatim. The renderer's
USER section — previously always empty on every ingress path — now carries
the canonical task input wherever `user_intent` is truthy, and renders an
empty USER section exactly as before when it is not (permissive, DR-S6-3).
No other prompt structure changed: the pre-S6 key set is preserved and
test-pinned (M-S8), and the determinism verification surface is untouched.

The repair is engine-wide (DR-S6-4): CLI, simulation, delegation, and any
future ingress path sharing the builder all carry the lineage. On the
delegated path, `DelegationRequest.query` → `ExecutionContext.user_intent` →
builder `query` → renderer USER is pinned end-to-end through the real seam —
the bridge is fully demonstrable (R10 satisfied). The in-process default
path is integration-pinned unchanged (same provider call, no `delegated`
metadata). The full regression (17,729 green) and golden census (340 green,
no drift) confirm no unintended behavioural change.

---

## 8. Pause Status

**S6 COMPLETE. PAUSED.** No further stages begun (S4 not started). Awaiting
tech-lead review of:

1. S6 stage acceptance.
2. §5.1 — smoke prompt-key allowlist amendment (ratification requested).
3. §5.2 — disposition of the ingress `user_intent="analysis"` convergence
   friction (six tooling/ingress surfaces + smoke fixture; future ruling
   required — DR-S6-2 names the convergence, the surfaces sit outside S6
   scope).
4. Confirmation of advancement to **S4 (D-8 identity lifecycle)** per the
   approved sequencing S1 → S2 → S3 → S6 → **S4** → S7 → S5 → S8.