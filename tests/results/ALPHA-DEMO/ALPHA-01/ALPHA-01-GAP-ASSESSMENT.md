# ALPHA-DEMO:1 — Demonstration Gap Assessment (ALPHA-01)

**Tranche:** ALPHA-DEMO:1 · **DECOR anchor:** DECOR-ALPHA-DEMO.1 · **Date:** 2026-11-22
**Baseline assessed (AP-6):** chorais `main` `bb596dbe`; lattice `main` `a48b2e4`
**Method:** seven parallel evidence-gathering passes (Chord; Chorais Runtime; Presence; Sutarti; Ensemble/DX; Cognition/Chorus; Lattice) + central synthesis. Every classification cites evidence gathered against the committed baseline; live CLI verifications are marked **[live]**.
**Binding rule:** N-R1 — Exists (demonstrably present within the committed AP-6 baseline) / Wiring Gap (exists, needs integration) / Controlled Implementation (new §6 work) / Deferred (owned by ECOS/GOV/DX/RC/successor).
**Related records:** session log, DECOR, ASSESSMENT-DIRECTION-01 (`.fugue/history/ALPHA-DEMO/ALPHA-01/`).

---

## 1. N-R1 Classification Matrix (WS-1) × Demonstration Value Score (WS-1A)

Value scores (WS-1A) are capability-level, independent of effort: 5 critical to audience understanding · 4 strongly improves · 3 useful/optional · 2 low · 1 invisible.

| # | Capability | A: Developer | B: Operator | C: End User | Value | Dominant evidence |
|---|---|---|---|---|---|---|
| 1 | Governed Chord execution path (AD-SC-1) | **Exists** | **Exists** (live view = Wiring Gap) | **Controlled Implementation** | 5 | `chord run examples/chord/basic.chord` [live] — governed staged pipeline, observability report (`chord/bootstrap/run_chord.py:584-749`); Sutarti `exec` runs real chords over HTTP (`sutarti/runtime/core.py:459-511`) |
| 2 | Multi-persona Chorus execution (AD-SC-2) | **Exists** (CLI route = Wiring S) | **Exists** (rendering = Wiring M) | **Controlled Implementation** | 5 | Batch P P2 live cluster crossing PASSED on this machine — 2 real gemma4:12b generations through declare→fan-out→consensus (`tests/test_hitl_3_batch_p_p2_provider_cluster_path.py:534-567`); host `chorus_executor` (`chorais/runtime/chorus_executor.py:44-84`) |
| 3 | Live provider-backed cognition (AD-SC-3) | **Exists** (DP-7-bounded; CLI = Wiring S) | **Wiring Gap** (provider surfaces unmounted) | **Controlled Implementation** | 5 | Remote Ollama `gemma4:12b` live-validated (`cognition/provider/ollama.py:15-244`); outside-boundary providers carry zero evidence — **not claimable** |
| 4 | Presence-based observability (AD-SC-4) | Exists (via `chord explain`/trace, not Presence) | **Wiring Gap** (routers unmounted, no event producers) | **Deferred** (operator idiom) | 4 | Complete `chorais/web/live/` backend exists, mounted **nowhere** (`app.py:74-84`); 4 FE WS clients are dead code; panels render **fabricated fixtures** (`web/routes/runtime.py:31-105`) |
| 5 | Lattice discovery & knowledge fabric (AD-SC-5) | **Exists** (`persist` = Wiring S) | **Exists** (visualisation = Controlled Impl, Build M) | Deferred (Value 3 for C) | 4 | 8-subcommand CLI [live]; discovery with fail-closed Mesh denial [live]; `lattice persist` absent from CLI while `fs.PersistAssertion` is proven (`internal/store/fs/fs.go:101,139`) |
| 6 | Fail-closed governance behaviour (AD-SC-6) | **Exists** | **Exists** (session-log redirect = Wiring S) | **Controlled Implementation** (trust surface) | 5 | X.9 denial + persisted decision record (`execution/x9_enforcement_runtime.py:36-89`); safety pre-execution denial (`safety/runtime.py:34-43`); envelope hard-block (X7C60); caret-snippet parse errors [live] |
| 7 | Deterministic replay (AD-SC-7) | **Wiring Gap** (hash stable; assertion stubbed) | Exists (golden suites green) | 2 (invisible) | 4 | `replay_validator.py:1` self-describes as stubs — `is_valid=True` hardcoded; runtime `ReplayHarness` + mutation-detecting goldens fully real (`chorais/runtime/replay_harness.py:60-124`; `tests/replay_golden/` 5 passed today) |
| 8 | Cohesive end-to-end narrative (AD-SC-8) | Controlled Impl (content) | Controlled Impl (content) | Controlled Impl (content) | 5 | No narrative artefact exists; all substrate evidence now in hand |
| 9 | ≥3 real-world scenarios (AD-SC-9) | Exists (candidates) | Exists (candidates) | Controlled Impl (needs C substrate) | 4 | Scenario shortlist §5 below; raw material verified live |
| 10 | Repeatable runbook (AD-SC-10) | Controlled Impl (content, S) | — | — | 3 | Nothing yet; straight authoring work |
| 11 | Developer workflow (AD-SC-11) | **Mostly Exists / Wiring** | n/a | n/a | 5 | Full CLI loop verified live: `ensemble onboard` [live] → fmt/lint/run/test/explain/graph [live] → docs site (29 pages) [live]; breaks: LSP has no stdio transport/`chord lsp`; VS Code ext uncompiled; Zed ext is a non-functional placeholder; tool execution invisible in `chord run` (`total_tool_invocations: 0`) |
| 12 | End-user workflow (AD-SC-12) | n/a | n/a | **Controlled Implementation** | 5 | **Zero substrate.** No user-initiated route anywhere; execution submission lives in sutarti API which no UI page addresses; realtime has no producers. Nearest seam: one Svelte page over `POST /api/execute` + `GET /api/observe` (`sutarti/web/api.py:152-156,240-244`) |

**Authority-hypothesis check (N-R1 framing):** confirmed with evidence —
- Developer → **mostly Exists / Wiring** (matrix rows 1,2,3,6,11; wiring items are S-effort).
- Operator → **mostly Exists / Wiring**, with one significant caveat: the demo-ready *look* of Presence is fixtures masquerading as live state (row 4; §4 stubs).
- End User → **Controlled Implementation** across every row it touches (rows 1,2,3,6,12) — formally evidenced per the Authority's requirement.

### WS-1A value-ranked early candidates

Controlled Implementation + Value 5 (early-candidate class): **end-user one-screen journey (row 12)** · **user-visible trust/explanation surface for governed denials & congregation answers (rows 2,3,6 C-cells)** · **narrative (row 8)**.
Exists + Value 1: none — no assessed capability is invisible; lowest values are replay-for-end-user (2) and runbook (3), both content/packaging concerns, not stage-time candidates.

---

## 2. Perspective C Critical Path (WS-2)

**Search target (per Assessment Direction 01):** *the smallest user experience that makes Chorais immediately understandable* — one screen, one prompt, one congregation, one result, one explanation. This is **not** product construction (Authority warning recorded; charter AP-2 supports the minimal form).

**Minimum user-facing experience (recommended v1):**
A single SvelteKit route in the existing Presence app: a prompt box → governed execution of a declared two-persona cluster against `gemma4:12b` → streaming/polled execution events → the selected answer → an explanation panel showing (a) which personas were consulted, (b) the consensus ranking with dissent/veto, (c) the governance outcomes record (`evaluated: true`, policy version), (d) the trace hash ("this answer is re-verifiable").

**Implementation effort (ordered dependency chain):**

| # | Item | Class | Effort | Evidence |
|---|---|---|---|---|
| D1 | UI can address a backend: consume `VITE_API_ENDPOINT` (set by `chorais/cli/presence_runner.py:86-101`, read by nothing) or add a Vite proxy | Wiring | S | Presence pass §stubs 6 |
| D2 | Real-LLM path exposed as one command / endpoint (CLI cluster+provider route rehearsed live; OllamaClient `think`-parameter gap fixed so gemma4:12b emits visible text) | Wiring | S–M | `cognition_integration.py:643-713` wired but never live-validated; `m5s3-ac1-ollama-demo.py:84-94` empty-response risk |
| D3 | Execution surface reachable from the page: `POST /api/execute` + `GET /api/observe` (sutarti) or a thin POST over `ExecutionEngine` (chorais-web has no submission endpoint) | Wiring | S–M | `sutarti/web/api.py:152-156,240-244`; runtime pass §4 (no HTTP submission in `chorais/web/routes/`) |
| D4 | Explanation panel fed by real artefacts: `governance_outcomes`, consensus ranking, trace hash (trace engine real; `outputs/traces/` has 96 real artefacts) | Wiring | M | `cognition_integration.py:361-386,962-990` |
| D5 | Optional v1 polish: "congregation" naming over `ClusterModel` (zero code referents today — grep confirmed); single synthesized voice absent (cluster output = ranked personas + selected member, honest as-is for v1) | Build | S (naming) / M (synthesis, deferrable) | Cognition pass §(b) |

**Dependencies:** D1→D3→D4; D2 independent; DP-7 boundary satisfied (`gemma4:12b` in-boundary); XM8 avoided (no pinned surfaces touched); congregation naming is a UX decision for the Authority, not a blocker.

**Blockers:** none hard. Risks: fabricated-metric endpoints (`/api/presence/health`, `/api/runtime/summary`) must not appear in the user journey (credibility); OllamaClient error-as-answer stub (`ollama.py:232-239`) must be surfaced as an error, not text.

**Estimated tranche placement:** **ALPHA-DEMO:2** for D1–D4 (+D5 naming) — approximately one focused work tranche; synthesis voice (D5 full) and journey polish fit **ALPHA-DEMO:3**. The Authority's hypothesis that AD-SC-12 is the dominant source of new §6 implementation work is **formally evidenced: CONFIRMED** — it is the only row whose C-cell is Controlled Implementation with zero substrate, and every other C-cell Controlled Implementation item routes through the same D1–D4 chain.

---

## 3. 24-Hour Recall Test (WS-3)

*"What was special about Chorais?" — answered the next day, per perspective. Sticky vs merely technically interesting.*

**Developer** — most probable answer: *"The compiler refuses to guess — every stage of a Chord program passes a governor, the same source always produces the same hash, and the evidence is an artifact (determinism score 1.0, per-element provenance), not a log."*
- Sticky: fail-closed caret-snippet errors [live]; replay-hash identity (once wired as a real assertion); `chord explain` governance envelope; one-binary lifecycle.
- Merely interesting: canonical `fmt`, inheritance machinery (shipped example doesn't even use `extends`), lint JSON, the 29-page docs site (supporting, not sticky).

**Operator** — most probable answer: *"I watched a request get denied before it ever reached a model — and there was a signed record of exactly why. And the dashboard actually showed the execution happening."* (The second clause is **conditional on wiring**; today the honest operator story is denial-with-evidence via CLI, and the Presence dashboard would undermine trust by displaying fabricated 0.95-confidence fixtures.)
- Sticky: X.9/safety denial with persisted decision record; Lattice's content-free Mesh denial ("denied, never content-identified"); watchable execution state.
- Merely interesting: chaos scenario pages, plugin registry, certification/stability surfaces (no backend exists), fabricated health/observability metrics (actively anti-sticky).

**End User** — most probable answer (contingent on the one-screen journey): *"I asked one question and a congregation of specialists answered as one — and it showed me who agreed, who dissented, and proof the rules were followed."*
- Sticky: multi-persona assistance made *visible* (ranked voices, dissent, veto); trustable answers with re-verifiable evidence.
- Merely interesting (without the explanation surface): "AI answered my question" — indistinguishable from any chatbot; the governance proof is the differentiator and must be on the same screen.

**Cross-cutting sticky core (all three perspectives converge on it):** *governed determinism you can watch* — the same hash, the same refusal, the same recorded reasons, every time. Differentiation lives in **visible governance evidence**, not in generation quality.

---

## 4. Stubs Masquerading as Implemented Capability (AP-1 risk register)

Consolidated across passes, ranked by demo credibility risk:

1. `/api/runtime/summary` + `/story` + `/artifacts` + `/operator` — fabricated `determinism_confidence=0.95`, `governance_approval=True` (`chorais/web/routes/runtime.py:31-105`) — **worst offender: looks like governance evidence, is fiction**
2. `chorais sutarti start` — banner-printing placeholder reporting success while starting nothing (`chorais/cli/sutarti_launcher.py:102-131`)
3. Sutarti `/api/presence/health` + `/observability` — hardcoded `avg_response_time_ms: 5.0`, `events_per_second: 10.0` (`sutarti/web/api.py:543-567`)
4. Sutarti `/api/registry/merge` + `/export` — canned receipts while real algorithms sit unwired (`api.py:211-238`; `registry/distributed.py:225-250,128-183`)
5. `chord test` replay stage — `is_valid=True` hardcoded; `[stage] replay [ok]` is unfalsifiable (`chord/test_runner/replay_validator.py:21-33`)
6. `OllamaClient.generate` returns the error string as the answer (`cognition/provider/ollama.py:232-239`); thinking-model silent-empty risk (no `think` param)
7. Consensus ranks on engine-stamped `confidence=0.5` — "epistemic scoring" is not model-derived on either fan-out (`cognition/engine/orchestrator.py:473-477,500,623`)
8. `chord visualise <file.chord>` — advertised, refuses `.chord` input (`chord/cli.py:567-575`); `inspect --round-trip` — dead flag, silent no-op
9. `join_mesh` records the peer without contacting it (`sutarti/runtime/core.py:346-357`); `MeshPropagation.merge_peer_snapshot` is **itself** a stub (`mesh/clustering.py:247-255`) — prior "real algorithm unwired" claim **refuted** for this one
10. Dead/unmounted surfaces: 4 Presence WS clients, `chorais/web/live/` package, mesh/performance/telemetry/providers routers, `auth_stub.py`, E2E specs asserting nonexistent `data-testid`s, `VITE_API_ENDPOINT` consumed by nothing
11. GovernorRegistry — conformance-tested, zero runtime call sites (token/rate/concurrency ceilings gate nothing)
12. Zed extension — `"enabled": false, "placeholder": true`; stale `ensemble/index.json`/freeze manifests referencing deleted `*_legacy` modules
13. Lattice `internal/record/` — empty directory still mapped in README (doc drift only)

**Governance note (O-R10, C5/B5):** default host arbitration is honestly first-non-empty but labelled `"first_success"` (`cluster_executor.py:85`) — relabel or implement; O-R10 forbids consensus-into-arbitration wiring without its own discipline; XM8 pinned surfaces untouched by every recommended item.

---

## 5. Demonstration Scenario Shortlist (WS-5, AP-1-verified)

Top five, ordered by expected observer impact (novelty · intelligence · orchestration · presence · emergence · collaboration):

1. **"Governed Congregation"** *(centerpiece; all perspectives)* — one command submits a query to a declared two-persona cluster; two real `gemma4:12b` generations fan out through the governed pipeline; consensus ranks the voices; the answer arrives with governance outcomes + trace hash. Exists in test form (P2 live crossing passed on this machine); requires D2 (CLI rehearsal + think param) to become stage-ready.
2. **"The Compiler Refuses to Guess"** *(developer)* — live typo → caret-snippet fail-closed error → `chord lint` machine-readable JSON → fixed → full pipeline + replay hash. Exists today [live].
3. **"Denied Before the Model"** *(operator/governance)* — unauthorised persona → X.9 block with persisted decision record; forbidden term → pre-execution safety denial, zero tokens spent; Lattice: Mesh-classified record excluded content-free + out-of-scope denial record. Exists today; needs session-log redirect (Wiring S) so evidence lands outside the repo tree.
4. **"Same Source, Same Hash"** *(developer/operator)* — run twice, hashes compared as a *checked assertion* (after Wiring S), then one governance decision mutated → replay reports the exact mismatch domain. Exists as machinery; needs the replay-assertion wiring.
5. **"One Screen, One Congregation"** *(end user)* — the WS-2 single screen: prompt → governed execution → answer → who-agreed/who-dissented → re-verifiable proof. Controlled Implementation, Build M, critical path §2.

Supporting cast ( Exists, low effort, high polish value): `chord graph` + wired `chord visualise`; `ensemble onboard` as the opening act; Lattice `lattice fabric` DOT visualisation with fail-closed governance overlay (Build M — makes the Mesh denial *visible*); deterministic docs site as closing artifact.

---

## 6. Debt §A Dispositions (WS-4)

| Row | Disposition | Destination |
|---|---|---|
| A1 Lattice 7:1 uncommitted | **CLOSED by Directive ALPHA-D1** (commit `a48b2e4` pushed; evidence in `DIRECTIVE-ALPHA-D1.md` §Execution Evidence) | — |
| A2 Sutarti cross-node stubs | **Dispositioned:** split into (i) wiring items — join handshake, `from_dict`, export/merge wiring, snapshot exchange (Wiring S–M, no new algorithms — real merge + conflict policies exist in `DistributedRegistryTier`); (ii) §6 Controlled Implementation if commissioned in :2; (iii) correction recorded: `MeshPropagation.merge_peer_snapshot` is itself a stub — the prior "algorithm exists unwired" claim held only for `DistributedRegistryTier.merge_snapshot` | ALPHA-DEMO:2 candidate pool (cluster demo scope, AP-1-honest framing) |
| A3 Suite-green | **Dispositioned:** unchanged owners (Batch-M legacy; verification-suite authority); ALPHA-DEMO pins its demo build at the known-good baseline and does not absorb ownership; the intermittent `test_fastlane_cli.py` is not on any demo path | Owners unchanged; carried in register |
| A4 XM8 reconciliation | **Dispositioned:** no action in :1; all recommended :2 items avoid pinned surfaces; re-freeze remains an Expected Freeze Event at ECOS programme closure; authority re-route only if a demo need touches a pinned file | ECOS closure destination unchanged |

---

## 7. Readiness Verdict for ALPHA-DEMO:2 Commissioning (WS-6)

**Verdict: READY.** The committed baseline contains a compelling demonstration *substrate*; the gap is concentrated, small, and precisely mapped:

- **Wiring batch (S-effort, high value):** replay-assertion wiring · `chord visualise .chord` · X.9 session-log redirect · `lattice persist` subcommand · CLI cluster+provider live rehearsal + `think` param · Presence router mounts + live endpoint + `VITE_API_ENDPOINT` consumption · arbitration label fix · fixture-metric removal/removal-from-demo-path.
- **Build batch (M-effort):** end-user one-screen journey (D1–D4, §2) · Lattice fabric DOT visualisation with governance overlay · Presence event producers (only if streaming is wanted; polling suffices for v1).
- **Content batch:** narrative (AD-SC-8), runbook (AD-SC-10), scenario scripts (AD-SC-9) — authored directly against the verified surfaces.
- **Recommended :2 shape:** one implementation tranche = wiring batch + end-user one-screen + Lattice visualisation; **:3** = scenario rehearsal, runbook, narrative, second/third scenario polish, truthful Sutarti two-node convergence demo (optional, wiring-only).
- **Do NOT commission in :2:** Governor runtime wiring (genuinely future-activation territory), transparent cross-node execution, provider boundary expansion (DP-7), congregation synthesis voice (optional, :3), mesh membership/placement (DF-B/DF-C uncommissioned), stability/certification surfaces.

**Strategic answer to the programme objective:** the shortest high-impact path is *wiring, not building* — roughly 2–3 weeks of focused work converts an already-impressive deterministic/governance substrate into a three-perspective demonstration, with the single new build (one screen) carrying the end-user story.

*End of assessment record.*
