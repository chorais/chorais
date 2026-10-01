# M.4.2 — M.4 vs M.5 Boundary Analysis (WS G)

**Batch:** HITL-3 / Batch M · **Phase:** M.4.2 · **Executor:** Zed (GC)
**Status:** COMPLETE — PAUSED UNDER M-S7
**Companion:** `implementation-surface-ownership-review.md`

Directive requirement: classify every identified issue as —

- **Category A** — *Required for bridge integration* (M.4 scope), or
- **Category B** — *Cognition Engine internal defect / capability upgrade*
  (M.5 candidate scope).

Objective: prevent bridge implementation work from accidentally becoming a
cognition-engine rewrite.

---

## 1. Classification register

| # | Issue | Category | Evidence | Rationale |
|---|---|---|---|---|
| 1 | No delegation seam (Chorais cannot reach cognition) | **A** | `chorais/runtime/**` never constructs `CognitionEngineRuntime` (importer census) | This is the bridge itself — Stage 3 |
| 2 | No delegation contract family | **A** | Proof by elimination, review §1.2 | Stage 1 (D-3) |
| 3 | No NATOS delegation kinds | **A** | `natos_envelope.py:24-33` kinds list; no delegation entry | Stage 2 (Option C) |
| 4 | Dormant runtime-hub actor resolution | **A** (activation) | `cognition/registry/resolve.py:159-181` implemented, unwired | D-2; wiring only, no semantic change |
| 5 | Pseudo-envelope live in a dormant pipeline | **A** (retirement) | `execution_integration.py:247-275`; consumers unregistered/tests only | D-10; Stage 5 |
| 6 | D-8 determinism identity for delegation | **A** (gated) | `natos/execution_identity.py:1-37`; `runtime/determinism_contract.py:181-186,222-229` | Provisionally ruled; ratification at implementation review |
| 7 | **Fabricated execution** — persona results carry hardcoded confidence 0.5 / dissent False / score None; output_payload is the built prompt, not a provider result | **B** | `cognition/engine/orchestrator.py:200-204,230-231,237` | Cognition-internal defect; bridge does not require fixing it to exist, but every delegated result will expose it → early M.5 candidate |
| 8 | **Absent provider execution in engine** — orchestrator never invokes a provider; only CLI/simulation do | **B** | orchestrator stage list :35-56; provider call sites census (cli/main.py:141, simulation/persona_scoring.py:43) | Cognition-internal capability gap; the bridge makes it *visible* (delegated cluster run produces prompts, not answers) |
| 9 | **Inert consensus** — consensus computed from fabricated persona results | **B** | orchestrator `_aggregate_consensus` stage; engine contracts :125-141 | Follows #7 |
| 10 | **Inert arbitration** — authored arbiter cluster semantics not exercised end-to-end | **B** | `cognition/governance/arbiter.py:18-129,28-51` enforcement-only; M.3.2 arbitration-as-capability findings | Follows #7/#8 |
| 11 | **Adapter hardcoding** — chord_adapter materialisation hardcodes weights and hooks | **B** | `cognition/registry/chord_adapter.py:40-76,49,54-57,115-128,125,142` | Authored-semantic loss; M-S9-adjacent repair, not bridge work |
| 12 | **Hydration loss** — cognition→runtime hydration drops authored fields | **B** | M.3.x hydration findings (MP-6 context `runtime/hydration.py:900-958,929-941`) | Cognition/runtime boundary field mapping — deferred register |
| 13 | **Renderer query-key gap** — `render_text_prompt` never emits the query key → USER section empty | **B** (boundary case) | `cognition/provider/render.py:7-32,9,29-30` | Cognition-internal defect, BUT the E2E delegation demonstration through the harness is degraded without it → pull-forward risk; Stage 6 ruling required at implementation mode |
| 14 | **Memory write-path absence** — memory manager allocates scopes, writes nothing | **B** | `cognition/memory/manager.py:119-147` | D-4 makes this safe for the bridge (values-in-context); persistence wiring is separately ruled |
| 15 | **Governance annotation activation** — cognition may annotate/recommend but envelope is read-only (D-5); annotation surface not built | **B** | `governance/arbiter.py`; D-5 ruling | Enabled by boundary, not solved by it |
| 16 | **Tool-use activation** — tools unwired in engine execution | **B** | `cognition/tools/` is dev tooling; CTC-R 1.0 design-only (`contract-hardening-plan.md:20-37`) | Enabled by boundary |
| 17 | **Engine stub consolidation** — duplicate `CognitionEngineRuntime` + stub result in `engine/__init__.py` | **B** | `engine/__init__.py:3-10,92-97,455-513`; duplicate-intent matrix #1/#14 | Hygiene; not required for bridge |
| 18 | **TAB indentation defect** in `engine/runtime.py` | **B** (style) | `engine/runtime.py` (verified TABs) | Cosmetic; folded into first M.5 facade-touch |
| 19 | **CEIT chain disposition** (crc/invocation dormant family) | **A-adjacent → decision package** | review §3.3 | Its discipline (CEIT-1.8 deterministic core) is the response-contract model; its provider invoker duplicates runtime authority (#2 matrix) — disposition needs a ruling |
| 20 | **Which provider dispatch serves delegation** | **A-adjacent → decision package** | duplicate-intent matrix #8 | Bridge cannot be wired without answering; answer belongs to tech lead |
| 21 | **QNC activation at ingress** (query normalisation/hash for delegated requests) | **B** (deferred) | `cognition/query/query_runtime_integration.py:1-5` | Optional quality upgrade; not required for minimal bridge |
| 22 | **Governance-contract overwrite latent concern** (`_collect_boundary_diagnostics` overwriting authored governance_contract) | **B — deferred (Batch O)** | M.2 x8133 closure determination | Already classified by M.2 closure ruling — separate issue, separate tranche |

---

## 2. Category A — M.4 scope (bridge-required)

1. Delegation seam at the persona gate (D-1) — `persona_executor.py` X.9 region.
2. Delegation contract family (D-3) — new `cognition/delegation/contracts.py`.
3. NATOS delegation kinds + converters + identity (Option C) — `natos/` extension.
4. Runtime-hub resolution activation (D-2) — wiring, no semantic change.
5. D-8 determinism lifecycle (gated on ratification).
6. Pseudo-envelope retirement (D-10) + dead `cognition_commands.py` +
   `tests/phase8b9_integration_tests.py` (scope decision package).
7. Decision packages that block wiring: provider dispatch authority (#20),
   CEIT chain disposition (#19), Stage-6 A/B placement (#13).

**Deliberately excluded from A:** everything in the table marked **B**. The
bridge is wired against the engine *as it exists* — defects and all — because
the seam's job is to make cognition reachable, not to make it perfect. Making
it perfect is M.5.

## 3. Category B — M.5 candidate work (not required to wire the bridge)

Individually-ruled items (per M.4.1 deferred register), now evidence-anchored:

| M.5 candidate | Anchoring evidence | Gate |
|---|---|---|
| Fabricated execution repair (#7) | orchestrator :230-231,:237 | Requires provider-execution decision (#8) first |
| Provider execution inside engine (#8) | census: engine has zero provider calls | Depends on #20 ruling (dispatch authority) |
| Inert consensus repair (#9) | orchestrator stage | Depends on #7 |
| Inert arbitration / cognitive-arbitration activation (#10) | governance/arbiter.py; M.3.2 | Depends on #7/#8; D-9 mapping target |
| Adapter hardcoding removal (#11) | chord_adapter.py :49,:54-57,:125,:142 | M-S9 repair family |
| Hydration loss (#12) | runtime/hydration.py MP-6 region | Field-mapping repair |
| Renderer query wiring (#13) | render.py :29-30 | **Boundary case** — may be pulled into M.4 by ruling |
| Memory write-path persistence (#14) | memory/manager.py :119-147 | D-4-compatible design required first |
| Governance annotation surface (#15) | D-5 | Post-boundary |
| Tool-use activation (#16) | CTC-R design-only | Post-boundary |
| Engine stub consolidation (#17) | engine/__init__.py | Hygiene, individually ruled |
| TAB indentation (#18) | engine/runtime.py | Fold into first facade mutation |
| QNC ingress activation (#21) | query/ family | Optional |

## 4. Boundary test applied

The question used for every item: *if this were not fixed, would the bridge
still satisfy ADR-0092?*

- Items 1-6: without them, there is no bridge at all → **A**.
- Items 7-18, 21-22: bridge functions (delegated cognition executes and
  returns through the seam), but with known cognitive-quality deficiencies
  visible → **B**.
- Items 19-20: the bridge cannot be *wired correctly* without a ruling, but
  the ruling is a decision, not an implementation item → **A-adjacent decision
  packages**.

This is the firewall the directive demanded: **M.4 wires; M.5 repairs.** The
only trap is #13 (renderer), which is a genuine repair that the E2E
demonstration wants early — flagged for an explicit ruling rather than
silently absorbed into M.4.

**Status: PAUSED UNDER M-S7.**