# ALPHA-DEMO:1 — SUCCESSOR_INPUTS.md

**Generated:** 2026-11-22 · **Source tranche:** ALPHA-DEMO:1 (CLOSED PASS) · **Successor:** ALPHA-DEMO:2 (COMMISSIONED by authority act)

> Purpose: successor work must not rediscover known information. Every item
> below carries source, explanation, destination, rationale. All evidence
> citations are in `ALPHA-01-GAP-ASSESSMENT.md` unless noted.

## 1. Authoritative Findings Adopted by the Authority

- "Chorais already possesses the majority of the capabilities required for Alpha demonstration. Remaining work is concentrated in a limited set of wiring, integration, visibility and end-user experience activities rather than broad platform construction." (closure act, Authoritative Outcome — governs all subsequent ALPHA-DEMO planning)
- Sticky core across perspectives: "governed determinism you can watch" — build demonstrations around fail-closed compilation, visible consensus (rank/dissent/veto), and re-verifiable trace hashes; do not build incidental-technical showcases.

## 2. Work-Item Inputs for ALPHA-DEMO:2

### 2.1 Wiring batch (maps to AD2-WP1)

| # | Item | Source (assessment) | Destination | Rationale |
|---|---|---|---|---|
| W1 | Replay assertion wiring — `replay_validator.py` `is_valid=True` stub vs real `ReplayHarness` + mutation-detecting goldens | Matrix row 7; stubs register | AD2-WP1 "replay assertion wiring" | Developer AC-1 "Replay" leg must be evidence-producing |
| W2 | `lattice persist` CLI subcommand (absent while `fs.PersistAssertion` proven, `internal/store/fs/fs.go:101,139`) | Matrix row 5 | AD2-WP1 "lattice persist command" | Developer workflow completeness |
| W3 | Chord visualise path correction | Matrix row 1 evidence; runtime pass | AD2-WP1 | Developer surface correctness |
| W4 | X.9 session-log redirect | Matrix row 6 | AD2-WP1 | Operator governance-visibility leg |
| W5 | VITE_API_ENDPOINT consumption (set by `chorais/cli/presence_runner.py:86-101`, read by nothing) | Critical path D1 | AD2-WP1 + AD2-WP3 | UI↔backend addressing; dependency for D3 |
| W6 | Presence router mounting (`chorais/web/live/` backend complete, mounted nowhere, `app.py:74-84`) | Matrix row 4 | AD2-WP1 "Presence router mounting" | Operator execution visibility (AC-2) |
| W7 | Presence live endpoint integration; remove/replace/exclude fabricated metrics (`web/routes/runtime.py:31-105` fixtures; hardcoded presence metrics) | Matrix row 4; stubs register | AD2-WP1; AC-6 compliance | AP-1: no fabricated evidence in demonstrated path |
| W8 | Arbitration label correction | Runtime/chorus pass | AD2-WP1 | Truthful labelling; O-R10 unaffected (no consensus→arbitration wiring commissioned) |

### 2.2 Live cognition route (AD2-WP2)

- One authoritative provider-backed route via the certified cluster pathway (Batch P P2 live crossing passed on this machine — the rehearsal basis). **DP-7 boundary: remote Ollama `gemma4:12b` only.** Includes the CLI cluster+provider rehearsal and the OllamaClient `think`-parameter fix (Critical path D2; `m5s3-ac1-ollama-demo.py:84-94` empty-response risk; `cognition_integration.py:643-713` wired but never live-validated). Provider expansion NOT authorised.

### 2.3 End-user surface (AD2-WP3)

- One Svelte route over `sutarti POST /api/execute` + `GET /api/observe`: prompt → governed two-persona cluster → consensus ranking → governance outcomes + trace hash (Critical path D3→D4; explanation panel fed by `cognition_integration.py:361-386,962-990`; 96 real trace artefacts at `outputs/traces/`). Effort M. Optional v1 polish: congregation naming over `ClusterModel` (UX decision for the Authority, zero code referents today); synthesis voice deferred (:3).
- **Scoping warning carried:** one superb end-user journey, not a product (AD-SC-12 charter scope; Assessment Direction 01).

### 2.4 Lattice visualisation (AD2-WP4)

- DOT fabric visualisation (Build M) over real Lattice artefacts: discovery, governance denial (fail-closed Mesh denial live-verified), fabric relationships. `lattice persist` (W2) feeds real artefacts into the visualisation.

## 3. Exclusions (commissioning act, Out of Scope — binding)

Provider ecosystem expansion; governor-runtime activation; mesh federation; DF-B; DF-C; cross-node transparency work; certification systems; stability programmes; RC-focused activities; GOV scope; DX scope outside demonstration necessity.

## 4. Constraints Carried to :2

- AP-6 baseline preservation (additive, traceable, demonstration-justified); AP-1 truthfulness (retained stubs documented, isolated, excluded from claims — AC-6); AP-2 demonstration over completeness; DP-7; O-R10; XM8 (recommended :2 items avoid pinned surfaces); HITL-3 sentinels; protected areas; all standing pauses (debt-register §B).
- Suite-green (§A3) and XM8 reconciliation (§A4) ownership unchanged; not absorbed by :2.
- A2 corrected evidence base: real merge/conflict policies live in `DistributedRegistryTier.merge_snapshot`; `MeshPropagation.merge_peer_snapshot` is itself a stub (do not cite the earlier claim).

## 5. Deferred / Downstream

- ALPHA-DEMO:3 "Demonstration Readiness and Rehearsal" — recorded successor expectation after :2 completion (commissioning act, Completion Condition).
- Synthesis voice (single output voice), congregation naming, runbook production, scenario rehearsal — :3 territory.
- Dormancy marker promotion copy (ECOS programme record) and roadmap §13 reconciliation — programme-hygiene items outside :2 scope; flagged in closure record §9.

---

*End of successor inputs.*
