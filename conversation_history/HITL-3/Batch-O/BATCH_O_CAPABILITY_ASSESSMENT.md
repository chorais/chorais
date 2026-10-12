# Capability Assessment — HITL-3 Batch O — Cluster Materialisation & Execution

**Tranche:** HITL-3 Batch O — Cluster Materialisation & Execution (ACTIVE; opened 2026-10-08; DECOR anchor DECOR-X.9.1; charter provenance TIER-2)
**Work stream:** O8 — Cluster Capability Assessment (the final stream of the approved ordering O4 → O1 → O2 → O5 → O3, O6 gate, O7 → O8 — CHARTER_EVALUATION.md §8 L264–276)
**Produced under:** §O.15 — O8 Execution Continuation (authority: figurativelycthulhu, Tech Lead; received 2026-10-12; directive verbatim in session-log.md §O.15 L1042–1126)
**Date:** 2026-10-12
**Directive question:** "Determine what capability now exists as a result of Batch O." (§O.15 L1054–1057)
**Mode:** assessment activity only. The directive's five restrictions are binding and observed throughout this record: no implementation work; no contract amendments; no governance-model amendments; no reconciliation activity; no closure activity (§O.15 L1105–1113). "O8 is an assessment activity only" (§O.15 L1113).
**Execution format:** this record is the session's sole artefact, following the Batch N precedent (conversation_history/HITL-3/Batch-N/session-log.md §9 "Sole artefact" record L793–794; recorded for O8 at session-log.md §O.15 L1123). No work-session entry is appended to the session log by this assessment; the next session-log entry is expected to be the tech-lead acceptance (§O.15 L1123).
**Assessment posture:** no CLI invocation, no producer, no test run, and no source read/write was performed under O8. Every executed behavioural claim below is cited to the accepted O1–O7 records and their evidence artefacts; source locators were re-verified at source on 2026-10-12. This is an assessment of the recorded evidence, not a re-execution of it.

**Required inputs — all six consumed (directive §O.15 L1068–1075):**

| # | Required input | Consumed at |
|---|---|---|
| 1 | CHARTER_EVALUATION.md | conversation_history/HITL-3/Batch-O/CHARTER_EVALUATION.md (§3–§12) |
| 2 | Batch O DECOR | conversation_history/HITL-3/Batch-O/DECOR.md (L1–142) |
| 3 | O1 through O7 records | session-log.md §O.3–§O.13; tests/results/HITL-3/Batch-O/o1–o7 evidence JSONs + transcripts |
| 4 | Batch O evidence corpus | tests/results/HITL-3/Batch-O/o6-coverage-corpus-evidence.json; materialisations/ (o6 corpus, o7-cluster-executions, o7-fresh-live) |
| 5 | Batch O validation results | the O-S1 scoped gates (§O.3–§O.13; §9 below) plus the unprovenanced full-suite artefact — see §9 caveat |
| 6 | Batch N capability assessment | conversation_history/HITL-3/Batch-N/BATCH_N_CAPABILITY_ASSESSMENT.md (the "before" baseline) |

Additional sources examined at locator level: `cognition/engine/runtime.py`, `cognition/engine/orchestrator.py`, `cognition/cli/main.py`, `chorais/chorais/cli/cognition_integration.py`, `pyproject.toml`, `tests/test_hitl_3_batch_o_o1_cluster_executor.py`, `tests/fixtures/hitl_3/batch_o/o1-cluster-manifest.json`, `fugue_docs/session_logs/tranche-X.9/2026-05-29-branch-0-x9-session-log.md`.

**Path convention:** code and artefact paths are cited repo-root-relative as they resolve on disk (the integrated-CLI module lives at `chorais/chorais/cli/cognition_integration.py` under the `chorais` package directory; the engine at `cognition/engine/…`). Record citations use `path + locator` (section heading or line number).

**Citation discipline:** every capability claim in this record is cited. Line numbers were verified at source on 2026-10-12; where a claim rests on a prior session's transcript verification, the session-log section is cited as the record of it.

---

## Question → section map

| §O.15 question (verbatim) | Section |
|---|---|
| 1. What capability existed before Batch O? | §2 (before column), §3 |
| 2. What capability exists after Batch O? | §1, §2 (after column) |
| 3. Which Batch O objectives were achieved? | §3, §4 |
| 4. Which objectives remain incomplete? | §11 |
| 5. Can governed cluster cognition now execute end-to-end? | §5 |
| 6. "Can an end user execute a cluster cognition now execute end-to-end via the published CLIs? Can they seen provable outputs?" (verbatim, §O.15 L1089–1090) | §6 |
| 7. "Are traces, verbose and debug output accurate, eveidential and empiricial outputs of a cluster execution throug the CLI, if requested by the user. Do they correlate directly to the execution run?" (verbatim, §O.15 L1092) | §7 |
| 8. What capability claims are: reasonable / premature / false | §10 |
| 9. What successor work remains, if any? | §11, §12 |

Q6 and Q7 are quoted with their original wording, including grammatical irregularities, per the faithful-capture discipline recorded at §O.15 L1121; the working interpretations recorded there (execution via published CLIs + provable outputs; accuracy/evidential/empirical character of traces and verbose/debug output + run correlation) are used below without emending the directive text.

**Determination classifications (governance-core triad):** current programme state — KNOWN (active tranche, session-log §O.14/§O.15); predecessor state — KNOWN (Batch N ratified 2026-10-08; N assessment); charter provenance — KNOWN (TIER-2, session-log §1 L25); preconditions and authority — KNOWN (session-log §5); capability claims — KNOWN where cited to accepted records, INFERRED where marked (§6 packaging consequence), UNKNOWN where marked (§7 verbose/debug half; Sutarti internals).

---

# 1 Executive Summary

**Headline: the strategic objective advanced from Batch N's PARTIALLY to executed-within-boundaries. Governed cluster cognition is now materialised and executes end-to-end — as a deterministic, prompt-level consensus pipeline — through both the engine delegation route and the published `chorais cognition run --cluster` CLI, with a first-class consensus record, pre-fan-out governance carriage and admissibility ceilings, ledgered coverage, and fresh-live + live-skip validation. The ChorusExecutor fence remains intact: O-R9 unfencing authority is available and unexercised, so closure criterion C1's unfencing half is unmet, and no LLM/provider execution exists anywhere on the governed cluster path.**

- **Before Batch O:** the Persona A + Persona B chain "breaks at its first execution step, and every subsequent step has no surface to execute on" (BATCH_N_CAPABILITY_ASSESSMENT.md §7 L148); cluster execution graded **Unproven** — "No behavioural surface exists" (§9 L247); distributed cognition objective graded **PARTIALLY** — "execution capability added: zero, by recorded design" (§11 L307–309; N session-log §9 L794).
- **After Batch O:** every blocker class of N §7 that Batch O addressed has an accepted, evidenced counter-record (§2). The governed cluster path executes declare → route → fan-out → coordinate → forward with C3 chain checks green (O7 envelope records, `c3_chain` L59–63) and the response envelope carries provable, replay-correlated outputs (§6).
- **The decisive qualification:** the materialised route is prompt-level deterministic — "no provider execution occurs on any cluster path" (`cognition/engine/runtime.py` L328–329, O1 docstring). Provider-backed cluster delegation is refused loudly (runtime L243–248; O7 `refusal_provider_transport` L159–163). "Governed cluster cognition executing end-to-end" is therefore TRUE for the deterministic consensus pipeline and FALSE for any LLM-executing fan-out reading (§5, §10).
- **End user (Q6):** qualified yes — the published CLI offers `--cluster` (cognition_integration.py L363–373), dispatches to the materialised route (L242–246), and emits the real delegation response envelope to stdout in json/yaml/text (emit_delegation_response L192–224). A bare CLI run leaves no on-disk artefact (trace engine in-memory; hash-only), and packaging omits `cognition*` from the wheel include (pyproject.toml L33–34) — both recorded as gaps (§6).
- **Observability (Q7):** correlation is evidenced — double-run determinism equalises payload, trace hash and envelope id (O7 `determinism.json` L2–21), and the trace hash is a real deterministic trace reference on the response (runtime L358–361). But a bare CLI run produces no per-run trace file, and no verbose/debug surface exists in the cognition bridge module — the verbose/debug half of Q7 is UNKNOWN (§7).
- **Fence and pauses:** O-R9 available and unexercised throughout (DECOR.md L20; every O-record `not_touched`); "no ADR-RX-01 implementation" honoured throughout (no ADR-RX work in any O record); O-R10 evidenced and satisfied (DECOR.md L27) — consensus implemented and validated before any arbitration, and arbitration remains inert (`adjudication_outcomes` `{}` on every record).

---

# 2 Before / After per Capability

Per capability area: state before Batch O (Batch N assessment, the "before" baseline), state after (accepted O records), and the delta. One row per area the tranche's six A1 objective areas and work streams touched.

| Capability area | Before Batch O (N evidence) | After Batch O (O evidence) | Delta |
|---|---|---|---|
| Cluster entry wiring | "CLI offers no `--cluster`; bridge PersonaModel check rejects non-persona actors" (N §7 blocker 4 L168); actor resolver refuses non-persona actors (N blocker 3 L167) | `--cluster` offered, mutually exclusive with `--persona`, actor_type validated loudly at the CLI entry (cognition_integration.py L363–373; o4 evidence modules_changed L22–32); resolver accepts cluster actors (`accept_cluster=True`, runtime L229–231); hub-miss fallback defect fixed in `cognition/registry/resolve.py` (o4 evidence L22–32) | Closed (N blockers 3–4) |
| Executor / cluster route | `ChorusExecutor` fenced placeholder — `UnsupportedRuntimeSurfaceError` at the surface fence (N blocker 2 L166); "No fan-out execution exists" (N blocker 7 L171) | `_execute_cluster_delegation` materialised on the engine: member resolution via the single resolver path → authored carriage → authoritative orchestrator pipeline → response mapping (runtime L312–369); CLI-visible route with e2e test (§6). The fence itself: INTACT (O-R9 unexercised) | Route materialised behind the fence; unfencing act not performed (C1 half) |
| CLI exposure | None — the chain fails before any user surface | `TestO1CLIEndToEnd`: path-manifest cluster delegation e2e, envelope asserted, handler exit 0 (tests/test_hitl_3_batch_o_o1_cluster_executor.py L528–575; session-log §O.4) | New — end-user reachable |
| Identity & determinism | Cluster-actor identity "explicitly deferred … a precondition for any replay guarantee" (N blocker 6 L170) | Semantics record: one identity per cluster delegation, seed carriage-only, replay guarantees G1–G3, D-8 echo verbatim; reference-scoping exclusion recorded and accepted (session-log §O.5; O-R12, DECOR.md L23); zero production mutation (o2 evidence L35–37) | Closed (semantics + guarantees stated) |
| Governance carriage | "Governance carriage + ceilings configuration for the intended fan-out" missing (N blocker 11 L175); no cluster path existed to extend the N2 pattern | Authored carriage (`_apply_authored_governance_carriage`; envelope > spec > default), admissibility ceiling stage enforced before fan-out with loud `OrchestrationError` naming cluster/fan-out/ceiling/source, `cluster_admissibility_validated` trace event (orchestrator L271–318; session-log §O.7); five-principle governance position accepted (DECOR.md L29–37) | Closed (O5) |
| Consensus surface | "No consensus surface over cognition outputs" (N blocker 8 L172); CR-11 ordering undefined (N blocker 9 L173) | First-class deterministic consensus record — exact six keys `ranked_persona_ids, selected_persona_id, dissent_ratio, veto_triggered, aggregation_mode, risk_level` (orchestrator L616–626; O7 orchestrator records `consensus_record` L74–84); `consensus_aggregated` trace payload (orchestrator L541–552); response contract NOT expanded; O-R10 ordering evidenced-satisfied (DECOR.md L27; §O.9) | Closed at engine-boundary scope (§11 item 4) |
| Coverage corpus | Coverage-before-activation corpus "does not exist" (N blockers 12–13 L176–177) | 252 stratum-D cells (685,842 bytes, sha256-ledgered, byte-faithful to certified Batch M sources) + 2 stratum-V single-persona-path validation cells (double-run deterministic); `coverage_complete: true`; certified census 16×21×2 = 672 ok rows (o6 evidence corpus_record L21–44; per_persona_validation L202–251; §O.11) | Closed (C5 substance) |
| Validation practices | Fresh-live replay "declared and never executed"; live-skip branch "declared twice and never executed" (N §9 L246; §12 L330) | 3 fresh live crossings + full consumer trio in one session (crossing_count: 3, o7 evidence L371; run window L433–436); live-skip both branches executed through pytest (o7-liveskip-branch.json L1–57); 12 cluster-execution records; 252/252 corpus cross-check (§O.13 L970–971) | Closed (C6 substance) |
| Arbitration | "Arbitrate / forward results — No surface" (N §7 L158) | Still absent **by recorded design**: O-R10 forbids arbitration-before-consensus; consensus is evidenced; arbitration requires its own authority — `adjudication_outcomes={}` pinned on every record (runtime L363–365; o6 L219/L243; §O.13 L970) | Unchanged — deliberately (§11) |
| Sutarti internals | "Existence-level grounding only" (N blocker 15 L179; charter R6) | No Batch O record touches Sutarti internals; adopted into O8 by charter §7 item 23 (L236) and addressed at assessment level only — the existence-level ceiling stands (§11 item 14) | Unchanged (UNKNOWN) |

---

# 3 Strategic Objective (Q3, part 1)

**Verbatim objective** (charter §3 L55–58): "Batch O exists to materialise and execute governed cluster cognition."

**Assessment: achieved within recorded boundaries, on the deterministic reading the tranche's own records define.** The objective's two verbs:

- **Materialise** — the governed cluster path exists in the shipping engine: entry (O4), delegation route (O1), identity semantics (O2), carriage/ceilings (O5), consensus (O3), all accepted and gate-validated (session-log §O.3–§O.9). This directly discharges the N-era finding that "what does not exist is any unfenced cluster-execution path through the MVP runtime" (N §1 L28, quoting foundations §2.2 L69) — a path now exists and executes; the *unfenced* qualifier is addressed in §4/C1.
- **Execute** — the path executes end-to-end, demonstrated through the engine route (O7 orchestrator records) and the published CLI (O1 e2e; §6), under governance carriage, producing the coordinated consensus output and carrying trace and identity references (§5–§7). Execution is prompt-level deterministic by recorded design (runtime L328–329); no LLM call occurs on any cluster path, and provider-backed cluster execution is refused loudly (runtime L243–248).

The programme problem the charter names — "Declaring a cluster is possible; executing one is impossible today" (charter §3 L60–63, quoting N §7 L148) — is resolved for the governed deterministic route: declaring and executing are both possible today, through recorded authority boundaries, with the LLM-execution frontier explicitly fenced (C1, §11).

---

# 4 Capability Objective and Closure-Criteria Evidence Status (Q3, part 2; Q4, part 1)

**Capability objective** (charter §4 L67–81): the full chain **Persona A + Persona B → cluster execution → coordinated outputs → forwarded results → governed traceability**, to be re-assessed on the truth scale (C8) rather than claimed.

**Chain status after Batch O:** every stage has a demonstrated, cited implementation — declared (CLI actor_reference + manifest), routed (`_execute_cluster_delegation` dispatch), fan-out (orchestrator pipeline; declared membership matched), coordinated (consensus record + selected output), forwarded (response envelope with identity echo), traceability (trace hash + `cluster_admissibility_validated` + `consensus_aggregated` events) — with the C3 chain recorded complete and consistent on O7 envelope records (envelope_o1_probe.json `c3_chain` L15–25, L59–63). The chain is deterministic; "forwarded results" terminates at the engine-boundary response (no downstream consumer exists yet — N §9 L794 "no orchestration consumer yet" remains true for cluster outputs).

**Closure-criteria evidence status (charter §9 L298–307).** The table below reports the *evidence status* of each criterion as observed by this assessment. **It dispositions nothing:** criterion disposition belongs to reconciliation and closure, which §O.15 prohibits (no reconciliation activity, no closure activity). "EVIDENCED" means the accepted tranche records contain cited demonstrations of the criterion's substance.

| # | Criterion (charter §9, condensed) | Evidence status | Evidence |
|---|---|---|---|
| C1 | Unfenced cluster-execution path: fence removed under its own authority confirmation + real cluster fan-out | **NOT EVIDENCED (unfencing half unmet)** — the ChorusExecutor surface fence is intact and O-R9 (the recorded unfencing authority) is available and unexercised; the executor performs deterministic fan-out behind the fence, and "real cluster fan-out" in the LLM sense is not wired (refused loudly) | DECOR.md O-R9 L20; o1/o3/o5/o7 `not_touched` records; runtime L243–248; O7 `refusal_provider_transport` L159–163 |
| C2 | Identity/determinism semantics; replay guarantees stated or explicitly excluded | **EVIDENCED** | O2 semantics record (§O.5); D-8 echo (runtime L342–349); G1–G3; reference-scoping exclusion accepted (O-R12, DECOR.md L23); determinism.json L2–21 |
| C3 | At least one end-to-end multi-persona cluster execution demonstrated (declare → route → fan-out → coordinate → forward) | **EVIDENCED (deterministic mode)** — demonstrated twice at envelope level + orchestrator level, C3 chains green; the multi-persona execution is the deterministic pipeline, not LLM calls | O1 e2e test L528–546; O7 envelope + orchestrator records; §O.13 L970 |
| C4 | Governance carriage operational per the N2 ingress posture, ceilings configured for the intended fan-out | **EVIDENCED** — carriage precedence implemented and accepted as the tranche governance position; ceilings enforced pre-fan-out with loud refusals and boundary-pass records | orchestrator L271–318; O5 records (§O.7); DECOR.md L29–37; O7 refusals L139–148 |
| C5 | Coverage-before-activation honoured; corpus exists | **EVIDENCED** — corpus ledgered, coverage_complete, sequencing honoured (corpus before execution testing), 252/252 cross-check | o6 evidence L21–44, L252; §O.11; O7 Phase D (§O.13 L971) |
| C6 | Validation evidence: fresh-live consumer-trio replay in one session; live-skip validated; cluster-adjacent regression green | **EVIDENCED** — 3 crossings one session (L371, L432); live-skip both branches (o7-liveskip-branch.json L1–57); cumulative gate 281/0 including Batch M certified surfaces (§O.13 L979) | o7 evidence L371–436, L829–836 |
| C7 | Authority items: CR-11 decision recorded before activation; unfencing under its own authority confirmation; ADR-RX-01 honoured | **PARTIALLY EVIDENCED** — CR-11: recorded (O-R10, 2026-10-08, before O3) and satisfied (DECOR.md L27); ADR-RX-01: honoured throughout; unfencing: the authority confirmation exists (O-R9) but the gated act was never performed or evidenced — its evidence cannot exist while the fence stands | DECOR.md L20, L27; every O record's standing-pause line |
| C8 | Updated capability assessment on the truth scale with §12-style triage, re-answering the §7 chain question | **THIS RECORD** — §10 supplies the triage; §5 re-answers the §7 chain question | this document |

**Objectives achieved (Q3 summary):** all six A1 objective areas have accepted, evidenced work under them (charter §5 L89–97 → streams O1–O8, all executed and accepted §O.3–§O.13). Objectives remaining incomplete are listed in §11; the principal one is C1's unfencing half.

---

# 5 Execution-Chain Assessment (Q5)

**Question: "Can governed cluster cognition now execute end-to-end?"**

**Yes — the governed cluster cognition that Batch O defines (a deterministic, governance-carried, consensus-aggregating pipeline) executes end-to-end today, through both the engine boundary and the published CLI. It is not LLM-executing cluster cognition; that reading is false on the current records (§10).**

Chain walkthrough, each stage cited:

1. **Declare** — a cluster actor is addressed by reference or manifest (`path:tests/fixtures/hitl_3/batch_o/o1-cluster-manifest.json`; fixture declares `o1_probe_cluster@1.0.0` with members `analyst@1.0.0`, `strategist@1.0.0` — fixture L2–18). The CLI offers this (`--cluster`, cognition_integration.py L363–373).
2. **Route** — `handle_cognition_run` dispatches cluster vs persona by `actor_type` (cognition_integration.py L242–246); the engine's `execute_delegation` resolves the cluster actor through the single resolver path and dispatches to `_execute_cluster_delegation` (runtime L228–251). Stdlib chord clusters with no declared membership fail loudly (runtime member resolution; O1 e2e loud-gap test L548–556).
3. **Carry governance** — authored carriage applies envelope-borne > contract `governance_spec` > engine defaults, and the admissibility ceiling is enforced **before** any fan-out (orchestrator L271–318); refusals name cluster, fan-out, ceiling and source (O7 L139–148).
4. **Fan out** — the authoritative orchestrator pipeline executes the declared membership (member resolution → orchestration); declared membership matched to the manifest (O7 envelope `c3_chain.fan_out` L15–25).
5. **Coordinate** — epistemic scoring, cluster weights, consensus aggregation produce the first-class consensus record (six keys, orchestrator L616–626; O7 `consensus_record`: ranked `[strategist, analyst]`, `aggregation_mode: weighted_persona`, `dissent_ratio: 0.0`, `veto_triggered: false`, `risk_level: low` — orchestrator_o1_probe.json L74–84) and the `consensus_aggregated` trace event (orchestrator L541–552).
6. **Forward** — the response envelope returns the cluster output payload (cluster_prompt, ranked_persona_ids, selected_output, selected_persona_id), governance outcomes, D-8 identity echo, empty adjudication outcomes, and the deterministic trace hash (runtime L350–368; O7 envelope records).
7. **Traceability** — `cluster_admissibility_validated` and `consensus_aggregated` events recorded on the engine trace (orchestrator L307–318, L541–552); the response carries `traces=(result.trace_hash,)` (runtime L358–361).

**Boundary conditions observed by the chain (recorded, loud):** provider-backed cluster delegation refused (runtime L243–248); fan-out above ceiling refused (orchestrator L300–306); governance denial refused (O7 `refusal_governance_denial`); stdlib no-membership refused (O1 L548–556).

**End-to-end runs on record:** engine route — O7 orchestrator-level executions with full engine-boundary evidence (o7 evidence `record_paths` L198–226); CLI route — `TestO1CLIEndToEnd` handler test: exit 0, stdout JSON envelope with asserted envelope type, actor reference, output keys and identity echo (test L558–575). Determinism across runs: payload, trace hash and envelope id all equal on double runs (determinism.json L2–21).

---

# 6 End-User CLI Reachability and Provable Outputs (Q6)

**Question (verbatim):** "Can an end user execute a cluster cognition now execute end-to-end via the published CLIs? Can they seen provable outputs?" (§O.15 L1089–1090; interpretation per §O.15 L1121)

**Answer: qualified yes.** The published route exists, executes, and emits provable outputs; two deployment-grade gaps (packaging, persistence) and the assessment-only posture bound the claim.

**The published route.** `chorais cognition run "<query>" --cluster path:tests/fixtures/hitl_3/batch_o/o1-cluster-manifest.json`:

- `--cluster` is first-class, mutually exclusive with `--persona`, with help text recording the materialised route (cognition_integration.py L363–373);
- the handler validates `actor_type` loudly and dispatches cluster vs persona (cognition_integration.py L242–246; o4 evidence L22–32);
- the module docstring records the O4/O1 supersession of the §16.25.2 cluster deferral (cognition_integration.py L25–29; S7 pin superseded — session-log §O.4; tests/test_hitl_3_batch_m_s7_cli_mode_b_unit.py L138–167).

**Provable outputs.** The response envelope is emitted verbatim to stdout — json/yaml print the envelope as received across the boundary; text prints key=value lines including `trace_hash` (emit_delegation_response, cognition_integration.py L192–224, L251–255). The envelope carries (asserted by the accepted O1 e2e suite, test L528–575, and recorded on O7 envelope artifacts):

- `envelope_type: delegation.response`, `execution_id`, `actor_reference`;
- `payload.outputs` — the consensus-bearing cluster output keys `cluster_prompt`, `ranked_persona_ids`, `selected_output`, `selected_persona_id` (test L541–542; envelope records `outputs_keys` L80–85);
- `replay_metadata` — the D-8 echo `{delegation_counter, delegation_identity}` (test L543–546; runtime L342–349);
- `traces` — the deterministic trace hash reference (runtime L358–361);
- `governance_outcomes` and `adjudication_outcomes: {}` (runtime L362–365).

These are the empirical, inspectable products of the execution run — the user sees the coordinated consensus decision (selected persona, ranking) and the identity that makes the run replay-addressable.

**Qualifications (recorded, not hidden):**

1. **No LLM output.** The cluster path performs zero provider calls (runtime L328–329); the outputs the user sees are deterministic prompt-level consensus artefacts. A user expecting model-generated text from `--cluster` will not get it — and the system refuses provider-backed cluster execution loudly rather than silently degrading (runtime L243–248). Real provider execution on the published surfaces exists only on the persona path (single post-consensus call in the separate `cognition` CLI, `cognition/cli/main.py` L139–141) and in the corpus machinery — outside the governed cluster route.
2. **Packaging (INFERRED consequence).** `pyproject.toml` declares the `cognition` and `cognition-ui` console scripts (L26–31) but the wheel/package include list omits `cognition*` (L33–34: `include = ["chord*", "chorais*", "sutarti*", "ensemble*"]`). The omission is verified at source; the consequence — installed console scripts requiring repo-root execution context (cwd/PYTHONPATH) — is INFERRED, not evidenced: no CLI execution was performed under O8 (assessment-only posture). The executed CLI evidence is the O1 e2e suite and O7 records.
3. **No persistence from a bare run.** A bare `chorais cognition run --cluster …` writes nothing to disk: the response goes to stdout, the trace engine is in-memory and only the hash is emitted, and no `--output`/per-run trace file exists on this surface. Run-correlated disk evidence exists only via the O6/O7 harness producers (materialisations/) and the X.9 seam-gate side channel (§7).
4. **Not re-executed under O8.** Consistent with the assessment-only restriction, this record does not run the CLI; §6's behavioural claims cite the accepted O1/O7 executed records.

---

# 7 Observability: Traces, Verbose/Debug, Correlation (Q7)

**Question (verbatim):** "Are traces, verbose and debug output accurate, eveidential and empiricial outputs of a cluster execution throug the CLI, if requested by the user. Do they correlate directly to the execution run?" (§O.15 L1092; interpretation per §O.15 L1121)

**Answer: correlation — yes, evidenced. Trace content accuracy — evidenced at the engine boundary. Verbose/debug output — UNKNOWN (no such surface exists on the cognition bridge module, and none was characterised by any Batch O record).**

**Correlation (the "do they correlate directly" half): evidenced, deterministically.**

- The response carries `traces=(result.trace_hash,)` — "the cluster route finalises a real deterministic trace; its canonical hash is carried as a string trace reference" (runtime L358–361).
- Double-run determinism equalises **payload, trace hash and envelope id** on both envelope-level clusters, and consensus, output and trace hash at orchestrator level (determinism.json L2–21). The trace hash is therefore a deterministic function of the execution — the same run yields the same hash, and the hash in the user's envelope is the hash of that run's trace.
- Fresh-hub stability was exercised live: the fresh-live crossings ran against a fresh hub in one session with all checks green (o7 evidence L371–436; one_session_property L432).

**Trace-event accuracy (engine boundary):** the O7 records inventory the trace events a governed cluster execution actually emits — including `cluster_admissibility_validated` (orchestrator L307–318) and `consensus_aggregated` (orchestrator L541–552) — and the 12-type trace-event inventory recorded at §O.13 L970. The events' payloads carry the execution id, ranking, veto flag and dissent ratio of that run (consensus trace payload, orchestrator_o1_probe.json L90–99) — empirically the run's own data, not static decoration.

**What the CLI does *not* yet give the user (recorded gaps):**

1. **No per-run trace file.** A bare CLI run emits the hash only; there is no `--output` flag and no on-disk trace artefact produced by the run itself (§6 item 3). The user cannot currently retrieve the trace *content* behind the hash from the CLI surface alone.
2. **Verbose/debug: UNKNOWN.** The cognition bridge module defines no `--verbose`/`--debug` surface for the run command (grep-verified across `chorais/chorais/cli/cognition_integration.py`: no verbose/debug definitions; parser block L355–394 read). No Batch O record characterises verbose or debug output. Any affirmative Q7 claim for verbose/debug would therefore be premature (§10). The global `chorais` CLI surface outside the cognition bridge was not characterised under O8.
3. **X.9 side channel is a seam record, not a cluster-run record.** The X.9 session log (`fugue_docs/session_logs/tranche-X.9/2026-05-29-branch-0-x9-session-log.md`; an archive copy exists at `archive/fugue_docs/…`) records persona-provider seam gate decisions (X9.E001–E005 lines, call sites loader/hub/envelope/discovery/provider — log L1–60). X.9 is "the persona-provider seam, upstream of the delegation seam … the cluster carriage is engine-side post-bridge. No X.9 extension required or made" (session-log §O.7 L628). The O7 live crossings' X.9 decisions were captured at both call sites with the log redirected into the O7 materialisations area (§O.13 L968). The X.9 log is therefore not a per-cluster-execution correlator; the correlator is the trace hash.

**Q7 verdict:** for traces — accurate, evidential, and correlating directly to the run, *as far as the hash-reference surface goes*; for verbose and debug output — no evidence exists either way (UNKNOWN), and the record treats any claim as premature. Closing this half is successor work (§11 item 7).

---

# 8 Governance-Chain Assessment

**The governed part of "governed cluster cognition" is operational and was validated as a chain, not as isolated flags:**

1. **Carriage precedence (accepted as the Batch O governance position — DECOR.md L29–37):** envelope-borne governance takes precedence; authored cluster governance is subordinate; engine defaults remain the final fallback; carriage does not expand rights outside the declared envelope. Implemented as rights > `governance_spec` > default (orchestrator L288–294) with the envelope-wins positive record and the envelope-precedes-authored refusal on record (O7 `envelope_wins_positive`, `refusal_envelope_precedes_authored` — record list L198–226).
2. **Admissibility ceilings before fan-out (binding principle):** the ceiling stage is the single enforcement point for every route into the pipeline and runs before any fan-out (orchestrator L277–286); refusals name cluster, fan-out, ceiling and source (O7 L139–148); boundary-pass events recorded (engine default 50; authored 2 with source `cluster.governance_spec` — §O.13 L970).
3. **Consensus-before-arbitration (O-R10, evidenced and satisfied):** the ordering decision was recorded 2026-10-08 (DECOR.md L21), before O3; consensus was implemented and validated (O3, gate 231/0, §O.9) while arbitration stayed inert — `adjudication_outcomes={}` on every record and no arbitration/adjudication trace event on any record (§O.13 L970). Satisfaction of the ordering gate is explicitly not an activation authority for arbitration (DECOR.md L27).
4. **Unfencing authority (O-R9) — available, unexercised:** the fence was never removed; no authority-controlled event arose in any stream (DECOR.md L20; every O record's `not_touched`).
5. **Standing pauses honoured:** "no ADR-RX-01 implementation" in force throughout — no ADR-RX work in any O record; the A1 cluster-activation lift was exercised strictly within its six enumerated areas (o6 authority chain L6–12 restates the posture per stream).
6. **Inherited constraints:** Activation Default OFF, coverage-before-activation, traceability-first, ADR-RX separation, pause-and-ask, drift-surfacing, no speculative implementation — carried per O-R5 (DECOR.md L119–123) and observable in the records (drifts surfaced at O6 L19; two producer false-starts disclosed at §O.13 L975; S7 supersession surfaced and dispositioned at §O.4).
7. **D-8 identity discipline:** the facade never re-derives identity; the delegation counter and identity are echoed verbatim from the request (runtime L342–349; O-R12 freezes the D-8 register, DECOR.md L23).

**Governance-chain verdict:** the chain ingress → carriage → ceiling → execution → consensus → response holds under both authored and envelope-borne governance, with loud refusal semantics at every gate. The one governance act that remains *available rather than performed* is unfencing (C1).

---

# 9 Validation Strength

**Scoped gates (O-S1 discipline — validation outputs under tests/results/HITL-3/Batch-O/):** the accepted chain reconciles exactly at each link:

| Gate | Result | Record |
|---|---|---|
| O4 entry wiring | 83 passed / 0 failed (7.72s) | session-log §O.3 |
| O1 executor materialisation | 559 passed / 0 failed pre-rejection; **515 / 0** revalidation after the inadvertent-rejection reconstruction (node-id recovery verified) | session-log §O.4 |
| O2 identity & determinism | 191 / 0 | session-log §O.5 |
| O5 governance carriage | 215 / 0 (= 191 + 24 O5, reconciled) | session-log §O.7 L634–635 |
| O3 consensus surface | 231 / 0 | session-log §O.9 |
| O6 coverage corpus | 247 / 0 | session-log §O.11 |
| O7 validation practices | 34 / 0 unit; **281 / 0 cumulative** (= 247 + 34, reconciled), including the Batch M certified surfaces (S3/S4/M.5.2/S7 — the item-23 regression half) | session-log §O.13 L979; o7 evidence L829–836 |

**Behavioural validation beyond the suites:** 252/252 corpus cells re-verified sha256-against-ledger and byte-faithful to certified sources (o7 evidence cluster_evidence L31–40; cross-check artefact `materialisations/o7-cluster-executions/o6-corpus-crosscheck.json` L6–15); double-run determinism green on all four equality dimensions (determinism.json); five loud refusals recorded; fresh-live trio replayed on fresh crossings in one session; live-skip branch executed end-to-end through pytest (probe exit 0, "1 skipped" — o7-liveskip-branch.json L16–23).

**Full-suite artefact — surfaced observation, NOT a Batch O gate.** `tests/results/HITL-3/Batch-O/testsuite-full.json` records a CHORD-runner pass over 1244 files / 18,611 tests: 18,608 passed, **1 failed**, 2 timed out, 17 skipped (head L5–13). The single failure is the xm8 lockdown frozen-hash check naming three pins — `chorais/governance_metadata_family.py`, `chorais/runtime/persona_executor.py`, `chord/parser/generated/ChordLexer.py` (failure block L18–51); the two timeouts are Batch M m5s4a materialisation suites (L53–63). Observations, recorded per O-S6 with no attribution to Batch O:

- The artefact carries **no date or provenance field** — it is not citable as a Batch O validation gate, and this record does not treat it as one.
- Batch O's recorded blast radius — `cognition/engine/runtime.py`, `cognition/engine/orchestrator.py`, `cognition/registry/resolve.py`, `chorais/chorais/cli/cognition_integration.py` (o1 evidence L45–55; o3 L36–46; o4 L22–32; o5 L28–38; o2/o6/o7 changed nothing) — is **disjoint** from all three failing pins. The failing hashes are consistent with Batch N-era changes to the pinned files (the governance-metadata family and persona-executor seam were Batch N work, N §2.2; the ChordLexer pin is parser tooling). The mismatches are therefore a repo-state observation for the xm8 lockdown owner, not a Batch O regression signal — but they are **surfaced, not absorbed**, and the xm8 manifest is due a re-freeze decision by whoever holds that authority.
- The 2 timeouts are Batch M suites exceeding the runner's 30s file timeout (L53–63); no Batch O suite timed out.

**Live-environment bound (R7 posture, still true):** one remote host (192.168.68.86:11434), both corpus models present at run time (o7 evidence `corpus_models_present` L426–429), live-skip semantics validated rather than assumed (o7-liveskip-branch.json). Live depth remains single-host, three crossings, one session.

---

# 10 Claim Triage (Q8)

**Question: what capability claims are reasonable, premature, false?** (Format per the N precedent, N §12 L313–340.) Each claim is triaged strictly on the cited records.

## Reasonable (supported by cited evidence)

1. **A governed cluster delegation route is materialised and executes end-to-end (declare → route → fan-out → coordinate → forward) as a deterministic, prompt-level consensus pipeline** — via the engine boundary and the published `chorais cognition run --cluster` CLI (runtime L312–369; test L528–575; O7 c3 chains L59–63; §5).
2. **The response envelope is provable and replay-correlated:** consensus-bearing outputs, D-8 identity echo, governance outcomes, empty adjudication outcomes, deterministic trace hash (runtime L350–368; test L537–546; determinism.json L2–21).
3. **A first-class consensus record exists with the exact six-key surface** (orchestrator L616–626; O7 consensus records; §O.9).
4. **Governance carriage and admissibility ceilings are enforced before fan-out, loudly, with source attribution** (orchestrator L271–318; O7 refusals L139–148; five-principle position, DECOR.md L29–37).
5. **Cluster-actor identity/determinism semantics are implemented with replay guarantees stated, one recorded exclusion (reference-scoping) accepted without amendment** (O2; O-R12 DECOR.md L23; runtime L342–349).
6. **The coverage-before-activation corpus exists, is ledgered, and cross-checks 252/252 against its certified sources** (o6 evidence L21–44, L252; O7 Phase D §O.13 L971).
7. **Fresh-live consumer-trio replay executed — 3 crossings, one session — and the live-skip branch was executed end-to-end, both gate branches** (o7 evidence L371–436; o7-liveskip-branch.json L1–57).
8. **O-R10 (consensus before arbitration) is evidenced and satisfied; arbitration is inert by design** (DECOR.md L27; adjudication outcomes `{}` everywhere).
9. **The cumulative scoped gate is green at 281/0 including the Batch M certified surfaces** (§O.13 L979).
10. **The N-era CLI gap is closed:** `--cluster` is offered and parses as first-class grammar (O4; cognition_integration.py L363–373; S7 pin superseded).

## Premature (some evidence exists, but depth or posture does not support the claim)

1. **"Cluster cognition" as LLM/multi-persona *model* execution on the governed path.** Zero provider calls occur on any cluster path (runtime L328–329); provider-backed cluster delegation is refused loudly (L243–248). The materialised capability is deterministic consensus over prompt-level member outputs — claiming model-driven fan-out awaits the unfencing act (C1) and a provider-backed cluster path that does not exist.
2. **"Published/production CLI" at deployment grade.** The route works in-repo (executed evidence: O1 e2e; O7), but the wheel include omits `cognition*` (pyproject.toml L33–34) and no installed-script execution was evidenced under O8; the installed-context consequence is INFERRED (§6 item 2).
3. **Per-run trace-file provenance via the CLI.** The trace *hash* is proven and deterministic; the trace *content* is not retrievable from a bare CLI run (no `--output`, no per-run file — §7 item 1). Claims of full trace provenance through the CLI are premature until persistence exists.
4. **Verbose/debug accuracy (the Q7 verbose/debug half).** No verbose/debug surface exists on the cognition bridge module and no record characterises one (§7 item 2 — UNKNOWN). Any affirmative claim would be premature.
5. **Sutarti internals capability.** Existence-level grounding only (N blocker 15 L179; charter R6); no Batch O record touches Sutarti; a `sutarti` console script is declared (pyproject.toml L28) but no internals assessment exists. The adopted charter item 23 (L236) arrives at O8 with no new evidence; the existence-level ceiling stands.
6. **Repo-wide generalisation of the coverage corpus.** The corpus is scoped to the declared membership of the Batch O target clusters per foundations D6-B (o6 evidence posture L15); the repo-wide reading rides the certified Batch M source census (672 rows), not new repo-wide execution.

## False (the records contradict them)

1. **Any claim that the governed cluster path performs provider/LLM execution or model-mediated fan-out** — contradicted by the O1 docstring (runtime L328–329) and the loud provider-transport refusal (L243–248; O7 `refusal_provider_transport` L159–163).
2. **Any claim of arbitration/adjudication capability, or of consensus fields added to the ratified eight-field response contract** — `adjudication_outcomes={}` on every record; the contract is explicitly not expanded (runtime L363–365; orchestrator L613–615; §O.9; DECOR.md L27).
3. **Any claim of an unfenced executor path or that the ChorusExecutor fence was removed** — the fence is intact; O-R9 is available and unexercised (DECOR.md L20; every O record `not_touched`).
4. **The N-era claim that "the integrated CLI does not offer `--cluster`"** — false for the current repository state: superseded by the O4 wiring and O1 route materialisation under the A1 lift + O-R11 (cognition_integration.py L25–29; S7 supersession pin, tests/test_hitl_3_batch_m_s7_cli_mode_b_unit.py L138–167). This is recorded as supersession drift of the N record, not a falsehood in N's own time frame.
5. **The N-era claim that the live-skip branch was "declared twice and never executed"** (N §12 L330) — false post-O7: both branches were executed and evidenced (o7-liveskip-branch.json L1–57). Again, supersession, not misstatement by N.

---

# 11 Incomplete Objectives and Successor Work (Q4, part 2; Q9)

**Which objectives remain incomplete (Q4):** the closure-criteria table (§4) shows C1's unfencing half as the single not-evidenced criterion substance, C7 partially evidenced for the same reason, and C8 completed by this record. Everything else the tranche scoped is evidenced within its recorded boundaries.

**Successor work inventory (Q9) — recorded destinations and open decisions, evidence-only; this list decides and routes nothing:**

**Authority-gated acts (decisions/confirmations recorded as required, not taken):**
1. **C1 unfencing act** — O-R9 authority is recorded and available (DECOR.md L20); the act, its evidence, and the resulting surface change remain unperformed. The natural first act of any successor execution stream.
2. **Provider-backed cluster path (real LLM fan-out on a governed route)** — currently not wired and refused loudly (runtime L243–248); M.5.3 keeps provider-backed delegation persona-only. Wiring it is a certified-surface behaviour change requiring its own authority event (D6-G posture; charter §6 item 1).
3. **Route-level dissent sourcing mandate** — none exists, so route-level veto is unreachable (posture recorded at O3, §O.9, O-S8 discipline); any dissent-carrying consensus requires a recorded mandate.
4. **Consensus/response-contract placement decision** — consensus is an engine-boundary surface; the eight-field response contract is unexpanded (orchestrator L613–615). Whether consensus fields migrate into the ratified contract is an open placement decision.
5. **Skeleton-docstring alignment grant** — still pending at first contact with `cognition/governance/arbiter.py` / `cognition/cluster/model.py` (charter §6 item 3, §12 L374–376; untouched by O1–O7 per each record's `not_touched`).
6. **Posture forks ×3 (runtime-carriage, runtime-normalisation, in-recovery)** — post-closure tech-lead decisions, not reopened by Batch O (DECOR.md L74; charter §5 L111–113, §7 rows 3–5).

**Implementation/engineering gaps (evidenced, unfenced by any standing pause):**
7. **CLI persistence + trace retrieval** — an `--output`-class flag and/or per-run trace artefact, closing the §7 gap between trace-hash correlation and trace-content access; include verbose/debug characterisation if the Q7 verbose/debug half is to become evidential.
8. **Packaging include** — add `cognition*` to `[tool.setuptools.packages.find] include` or otherwise evidence installed-script reachability (pyproject.toml L33–34).
9. **CLI Mode B transport wiring** — out-of-scope at charter evaluation (charter §7 row 1); recorded destination unchanged.
10. **Legacy governance-field census** — out-of-scope (charter §7 row 2); destination unchanged.
11. **Memory integration; retirement programmes (CR-12/CR-13/CR-06)** — non-goals, unchanged (DECOR.md L71–73).

**Programme-process items (due, unchanged):**
12. **Baseline Review Procedure** — the Batch N post-reconciliation baseline review remains due (O-R8, DECOR.md L19; charter R8).
13. **Foundations promotion into docs/design/** — gated, accepted post-ratification activity, still unperformed (charter §7 row 6; DECOR.md L75).
14. **Roadmap artefact divergence (R9)** — the RC-Journey plan still records the superseded Batch O definition; amending it is a separate-authority roadmap matter (charter R9 L326; O-R2).
15. **Sutarti internals assessment** — remains existence-level (§10 item 5); any real assessment is future-activation territory per the foundations posture (foundations §1 L30 via N §7 L179).
16. **xm8 lockdown manifest re-freeze** — the three failing frozen-hash pins (§9) require a re-freeze decision by the authority that owns the xm8 manifest; outside Batch O's blast radius and authority.

---

# 12 Closure-Readiness Input

This section supplies observations for the future closure decision, per C8. **It disposition nothing:** closure-criterion disposition, DECOR-item disposition, and routing are reconciliation and closure acts, prohibited here by §O.15.

- **C1 (unfencing half) is the outstanding criterion substance.** O-R9 is recorded and available; the act was never required by Batch O's deterministic scope and remains unperformed. A successor tranche inheriting the fence inherits a recorded, pre-authorised gate — the same posture Batch O inherited from Batch N's foundations, now one step advanced (authority exists, act pending).
- **All scoped validation is green and reconciled** (83 → 559/515 → 191 → 215 → 231 → 247 → 281, §9); the corpus cross-check is 252/252; determinism is green on all recorded equality dimensions.
- **The full-suite artefact is an unprovenanced repo-state observation** (§9): 18,608/18,611 with the single xm8 frozen-hash failure naming three files outside Batch O's recorded blast radius, and two Batch M suite timeouts. Surfaced per O-S6; no attribution to Batch O; the xm8 re-freeze is flagged (§11 item 16).
- **Authority posture at assessment time:** O-R10 evidenced and satisfied; O-R9 available and unexercised; "no ADR-RX-01 implementation" honoured throughout; the A1 lift expires with Batch O (O-R4) — post-closure cluster authority requires separate recorded authority.
- **Live validation remains bounded** (one host, both corpus models present at run time, three crossings, one session) — the R7 posture is materially improved (live-skip no longer unexecuted) but not eliminated.
- **Honesty notes carried:** the O1 inadvertent-rejection reconstruction (evidence-based, node-id recovered, revalidated 515/0 — §O.4) and the two O7 producer false-starts (disclosed, producer-internal, §O.13 L975) are part of the accepted record and were surfaced, never absorbed.

---

**Assessment complete.** Per §O.15, this record is the session's sole artefact: no tranche state was modified, no DECOR item re-dispositioned, no ruling minted or amended, no contract or governance model touched, no closure/reconciliation/ratification performed, no implementation carried out, and no CLI or producer executed. Every capability claim above is cited to accepted records at `path + locator`; the two INFERRED and three UNKNOWN determinations are marked where they occur (§1 classifications; §6 item 2; §7 item 2; §10 item 5). The session log was not appended, per the recorded O8 execution-format precedent (session-log.md §O.15 L1123). The next expected entry is the tech-lead acceptance of O8.