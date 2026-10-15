# Capability Assessment — HITL-3 Batch P — Governed Cluster Capability Completion

**Tranche:** HITL-3 Batch P — Governed Cluster Capability Completion (ACTIVE; opened 2026-10-12; DECOR anchor DECOR-X.9.1 — Title: HITL-3 Batch P Governed Cluster Capability Completion; charter provenance TIER-1)
**Work stream:** P5 — Capability Re-Assessment (activation-sequence step 5; `CHARTER_EVALUATION.md` §8 row P5; charter §6.5/§11.5)
**Produced under:** session-log.md §12.2 — P5 execution (authority: figurativelycthulhu, Tech Lead; P-R9 — Batch P Work Session 4 Authority — received 2026-10-13, signed; verbatim at session-log.md §12.1 L1184–1328; DECOR.md P-R9 row L23)
**Date:** 2026-10-13
**Directive objectives (P-R9, verbatim):** "- assess realised capability / - reassess the chain question / - evaluate PC1–PC7 posture / - validate provider-backed cluster capability claims / - consume the HITL-3 reference corpus as supporting evidence"
**Mode:** assessment activity only within P-R9's bounds — "P5 shall not perform: / - reconciliation / - ratification / - closure / Those remain later lifecycle stages" and "No authority beyond P5 is granted by this ruling." No implementation work; no code, test, fixture, grammar, or configuration changes; no ADR activity ("no ADR-RX-01 implementation" in force, not lifted); no reconciliation, ratification, or closure activity.
**Execution format:** this record is the P5 exit evidence (charter §8 row P5: `BATCH_P_CAPABILITY_ASSESSMENT.md` — C8 pattern, §12-style claim triage); the P5 execution record is session-log.md §12.2. No further work-session entry is created by this assessment.
**Assessment posture:** the Batch-O O8 precedent ran no tests (assessment-only); P-R9 authorises P5 execution, and this session executed three fresh evidence re-verification captures (§Posture below). Every capability claim below is cited to the accepted P1–P4/P4.5 execution records (session-log.md §7.2, §8.2, §9.2, §10.2, §11.2) and their evidence artefacts; source-code locators are cited as recorded and verified at source by those accepted records, not re-opened by this assessment. This is an assessment of recorded capability, not a re-execution of the P1–P4 acts.

**Evidence re-verification captures executed this session (2026-10-13):**

| # | Capture | Artefact | Result |
|---|---|---|---|
| 1 | Corpus suite re-verification | `tests/results/HITL-3/Batch-P/p5-corpus-pytest.txt` | **5 passed, 25 subtests passed** in 0.41s (`tests/test_hitl_3_batch_p_p4_5_chord_reference_corpus.py`) |
| 2 | Recorded regression slice re-capture | `tests/results/HITL-3/Batch-P/p5-cluster-regression-pytest.txt` | **133 collected, 132 passed, 1 skipped** in 35.30s — the exact P4/P4.5 ten-file lineage (composition diff-verified against `p4-5-cluster-regression-pytest.txt`); the skip is the P2 live gate — skipped stays skipped |
| 3 | xm8 residual posture observation | `tests/results/HITL-3/Batch-P/p5-xm8-residual-posture-pytest.txt` | **6 failed, 3 passed, 403 subtests passed** in 3.77s — byte-identical to `p4-xm8-residual-posture-pytest.txt` except runtime; mismatch membership UNCHANGED (verified by direct diff) |

Capture 2 followed a recorded first-capture correction event (an incorrect 150-item file list was replaced by the exact recorded lineage; nothing was recorded as passed without execution on the recorded lineage) — recorded at session-log.md §12.2.

**Required inputs — P-R9 objectives → inputs consumed:**

| # | Required input | Consumed at |
|---|---|---|
| 1 | CHARTER_EVALUATION.md | conversation_history/HITL-3/Batch-P/CHARTER_EVALUATION.md (§8 work streams L184–193; §9 closure criteria L253–262; §13–§21 work-session dispositions) |
| 2 | Batch P DECOR | conversation_history/HITL-3/Batch-P/DECOR.md (P-S1–P-S3 L12–14; P-R1–P-R9 L15–23; mandate L41; non-goals L57–66; routed items L70–82; exit expectations L99–108) |
| 3 | P1–P4 execution records + evidence | session-log.md §7.2 (P1, L297–335), §8.2 (P2, L409–527), §9.2 (P3, L699–890), §10.2 (P4, L1009–1064); tests/results/HITL-3/Batch-P/p1*–p4* evidence artefacts |
| 4 | P4.5 corpus record + evidence | session-log.md §11.1–§11.2 (L1066–1178); tests/fixtures/hitl_3/reference_corpus/ (five fixtures + README); p4-5* evidence artefacts |
| 5 | Batch-O capability assessment (the "before" baseline) | conversation_history/HITL-3/Batch-O/BATCH_O_CAPABILITY_ASSESSMENT.md (§1, §4 C1–C8, §5, §7, §11) |
| 6 | Fresh P5 evidence captures | the three artefacts in the table above |

**Path convention:** code and artefact paths are cited repo-root-relative as they resolve on disk. Record citations use `path + locator` (section heading or verified line number).

**Citation discipline:** every capability claim in this record is cited. Where a claim rests on an accepted execution record's at-source verification, the record section is cited as the record of it; this assessment re-states, and does not re-derive, those verifications.

**Determination classifications (governance-core triad):** current programme state — KNOWN (active tranche; session-log.md §12); predecessor state — KNOWN (Batch O CLOSED and RATIFIED 2026-10-12; `Batch-O/closure-authority-record.md`, `ratification-record.md`); charter provenance — KNOWN (TIER-1; session-log.md §1 L25); preconditions and authority — KNOWN (P-S1–P-S3, P-R1–P-R9; DECOR.md L12–23); capability claims — KNOWN where cited to accepted records, QUALIFIED where marked (§5 boundary qualification; §8 triage), UNKNOWN carried deliberately (the xm8 manifest-owning authority identity — never silently resolved; Decision 2).

---

## Question → section map

| P-R9 objective (verbatim) | Section |
|---|---|
| assess realised capability | §1, §2, §3 |
| reassess the chain question | §5 |
| evaluate PC1–PC7 posture | §4 |
| validate provider-backed cluster capability claims | §6 |
| consume the HITL-3 reference corpus as supporting evidence | §7 |
| (C8 pattern) claim triage on the truth scale | §8 |
| (C8 pattern) remaining work / closure-readiness input | §9, §10 |

---

# 1 Executive Summary

**Headline: the Batch P mandate advanced from materialised-and-demonstrated to LLM-executing, evidence-reachable, and deployment-reachable. The ChorusExecutor fence is REMOVED under recorded authority (P-S1/A3.1); real provider fan-out executes inside the ONE authoritative governance pipeline — live-crossed against the recorded provider target — with governance, admissibility, ceilings-before-fan-out, consensus, and trace flow centralised and unchanged; every governed CLI run now persists per-run evidence retrievable by trace-hash identity with both trace-hash ↔ trace-content chains re-verified from stored content; `cognition*` is packaged and the installed surface executes the governed path end to end outside the repository context. The deterministic path is preserved byte-identically without transport. The HITL-3 Chord Reference Corpus stands as an accepted regression corpus. The xm8 residual stands OPEN / TRACKED / OWNED / VISIBLE with unchanged mismatch membership through P1–P5; the manifest freeze, reconciliation, ratification, and closure remain later lifecycle stages by recorded design.**

- **Before Batch P:** governed cluster cognition was deterministic-only behind an intact fence — "no provider execution occurs on any cluster path" (`BATCH_O_CAPABILITY_ASSESSMENT.md` §5 L123); provider-backed cluster delegation was refused loudly (runtime refusal; O1 pin); a bare CLI run left no on-disk per-run artefact and no retrieval mechanism existed (O §6–§7 items 1–2); installed reachability was INFERRED, not evidenced (O §11.8); the verbose/debug half of Q7 was UNKNOWN (O §7).
- **After Batch P:** every one of those states has an accepted, evidenced counter-record (§2): P1 (unfencing act + surface-change evidence), P2 (provider-backed governed route within the authoritative pipeline; live crossing), P3 (default per-run artefact persistence + trace-hash-driven retrieval + evidential verbose/debug characterisation), P4 (cognition* packaging + installed reachability from a non-repository cwd), P4.5 (standing reference corpus).
- **The decisive qualifications:** provider transport remains OPTIONAL and host-wired (P-R4 D2) — absence of transport preserves the deterministic path byte-identically; the installed evidence run exercised the transport-absent deterministic path, so an operator-facing provider invocation from the installed CLI is NOT evidenced (D2 excludes CLI Mode B; §8 Premature). The live crossing validates the recorded target (remote Ollama `gemma4:12b`, AC-1 posture), not arbitrary providers (DP-7: provider selection remains host-owned).
- **Reference corpus (P-R9 objective 5):** five tranche-representative fixtures (Batches L–P) accepted as a standing regression corpus; suite green twice (P4.5 and the P5 re-verification); chord-sanity 82/82; the Batch P member (`governed_cluster_capability_completion.chord`) exercises THIS tranche's capability against the unchanged grammar (§7).
- **Fence, pauses, residuals:** "no ADR-RX-01 implementation" honoured throughout (no ADR activity in any P record); protected areas untouched; O-R10 consensus-before-arbitration untouched (adjudication inert); the xm8 residual never silently corrected, ignored, or removed — membership diff-verified unchanged at every posture observation including P5 (§Posture; §8 False).

---

# 2 Before / After per Capability

Per capability area: state before Batch P (the Batch-O assessment, the "before" baseline), state after (accepted P1–P4.5 records), and the delta. One row per area the tranche's mandate and work units touched.

| Capability area | Before Batch P (O evidence) | After Batch P (P evidence) | Delta |
|---|---|---|---|
| Executor surface | `ChorusExecutor` fenced placeholder — `UnsupportedRuntimeSurfaceError` raised unconditionally; O-R9 unfencing authority available and unexercised (O §4 C1) | Fence removed under P-S1/A3.1 with surface-change evidence; `execute()` performs the governed cluster route through the ONE shared delegation bridge (R8 `run_cognition_delegation`); code docstring carries the authority citation (§7.2) | **Closed** (C1's unfencing half — the O-era blocker) |
| Provider-backed cluster execution | Refused loudly at the engine surface (runtime refusal; O1 pin `refusal_provider_transport`) | Governed provider route within the ONE authoritative pipeline (injectable fan-out stage; public `execute_personas_via_provider` mirroring the deterministic stages; D1/D2 applied); one real live crossing against the recorded Ollama target; blanket refusal superseded by the single-sourced M-S9 routing refusal (§8.2) | **New capability, evidenced** |
| Per-run evidence (traces) | A bare CLI run leaves no on-disk artefact; trace hash carried hash-only with no content access (O §6–§7 item 1) | Default per-run artefact `outputs/traces/<execution_id>.json` (real envelope + exported engine trace; both chains verified from content at write time; loud failure BEFORE persistence on chain break) + `--trace-out` operator override + `cognition trace --trace-hash` retrieval re-verifying both chains from stored content (§9.2) | **Closed** (the trace-hash ↔ trace-content gap) |
| Observability (verbose/debug) | UNKNOWN — "no verbose/debug surface exists in the cognition bridge module" (O §7) | Evidential characterisation record completed in D6's ruled order; the A3.3 bound NOT exercised (`p3-verbose-debug-characterisation.md`) | **Closed** (evidential) |
| Packaging / installed reachability | `cognition*` omitted from the wheel include; installed reachability INFERRED (O §11.8) | `cognition*` included (five published surfaces pinned); offline-built wheel carries `cognition/` with declared console scripts; fresh-venv install; installed `chorais cognition run` executed the governed path end to end from a NON-REPOSITORY cwd; both-hash retrieval on the installed surface; bare `cognition`/`cognition-ui` scripts execute (§10.2; `p4-installed-reachability.txt`) | **Closed** |
| Determinism / identity | G1–G3 guarantees; D-8 identity echo; double-run payload/trace-hash/envelope-id equality (O §4 C2) | Preserved — deterministic path pinned byte-identical without transport; payload determinism pins green through P1–P5 regression slices | **Preserved** |
| Governance carriage / ceilings / consensus | Authored carriage; ceilings BEFORE fan-out with loud refusals; six-key consensus record; O-R10 ordering (O §4 C3/C4) | Preserved on the provider route — admissibility enforced in `execute` BEFORE the fan-out stage and NOT re-checked inside it; governance, consensus, cluster-coordination, and trace modules unchanged; D1 centralisation pinned | **Preserved** |
| Regression corpus | 252-cell coverage corpus ledgered (o6) | Extended — HITL-3 Chord Reference Corpus: five tranche-representative fixtures with enforceable provenance invariants; accepted as a standing regression corpus (P-R9); chord-sanity 82/82 | **Extended** |
| xm8 residual | Entry-baseline R1 mismatch set (six files) | Membership UNCHANGED through P1–P5 — each posture observation diff-verified against its predecessor; P5 byte-identical to P4 except runtime | **Unchanged** (posture discipline held) |
| CLI Mode B | Excluded by recorded routing (ECOS entry-debt register) | Still excluded — "No CLI Mode B work is authorised. No ECOS-routed work is absorbed." (D2; no transport wiring on any CLI handler) | **Unchanged** (deliberately) |

---

# 3 Strategic and Capability Objective

**Recorded objective** (DECOR.md L41, the Batch P mandate): "Complete governed cluster cognition as LLM-executing and deployment-reachable while retiring remaining HITL-owned capability and governance debt prior to ECOS consideration (Decision 1 objective; charter §3–4) — advancing from materialised-and-demonstrated (deterministic, fenced, in-repo) to real LLM fan-out, retrievable per-run evidence, and installed-CLI reachability, under freshly recorded authority, without losing the governance-carriage, ceilings-before-fan-out, identity/determinism, and coverage guarantees Batch O established and ratified."

**Assessment: achieved within recorded boundaries, on the readings the records define.** The mandate's three advance verbs, each evidenced:

- **Real LLM fan-out** — P2: the provider-backed governed route executes within the ONE authoritative pipeline (injectable fan-out stage on `CognitionOrchestrator.execute`; public `execute_personas_via_provider` mirroring the deterministic stages; D1/D2 applied, §8.2), live-crossed against the recorded provider target (`p2-live-provider-crossing.txt`: 1 passed in 15.08s; remote Ollama `http://192.168.68.86:11434`, model `gemma4:12b`; AC-1 posture — remote, never localhost). Provider transport is optional and host-wired; the deterministic path is pinned byte-identical in its absence.
- **Retrievable per-run evidence** — P3: default persistence of the real response envelope plus the exported engine trace with both chains verified at write time, and trace-hash-driven retrieval re-verifying both chains from stored content (the P-R6 Additional Constraint), §9.2.
- **Installed-CLI reachability** — P4: `cognition*` packaged; the installed surface executes the governed cluster path end to end from a non-repository cwd with the same persistence and both-hash retrieval capability (D5 discharged), §10.2.

**The preserved-guarantees clause is evidenced, not claimed:** governance carriage, ceilings-before-fan-out, identity/determinism, and coverage guarantees stand unchanged (pinned) through every P regression slice — O1–O4, P1–P4, and the recorded Batch-M integration surfaces, 133 collected / 132 passed / 1 skipped at P4, P4.5, and the P5 re-verification.

**Qualification (recorded, not new):** the mandate's "deployment-reachable" is evidenced for the governed cluster path on the installed surface; the operator-facing provider invocation from the installed CLI is NOT a Batch P surface (D2: CLI handlers construct no transports; CLI Mode B excluded → ECOS entry-debt register). Provider-backed execution is evidenced at the engine/runtime level in-repo, including the live crossing (§8 Premature).

---

# 4 Capability Objective and PC1–PC7 Evidence Status

**Capability objective** (charter §6.5/§11.5): an updated capability assessment on the truth scale re-answering the chain question for the new surface — the assessment act THIS record performs (§5, §8).

**PC posture (charter §9 as set at `CHARTER_EVALUATION.md` §9 L253–262).** The table below reports the *evidence status* of each criterion as observed by this assessment. **It dispositions nothing:** criterion disposition belongs to reconciliation and closure, which P-R9 prohibits ("P5 shall not perform: reconciliation / ratification / closure"). "EVIDENCED" means the accepted tranche records contain cited demonstrations of the criterion's substance.

| # | Criterion (charter §9, condensed) | Evidence status | Evidence |
|---|---|---|---|
| PC1 | The ChorusExecutor fence is removed under a recorded authority confirmation (P-S1/A3.1 cited in the act's record), with the resulting surface change evidenced | **EVIDENCED** — accepted by P-R3 (§8.1) | §7.2 (before/after; authority citations; `p1-unfencing-act-pytest.txt` 25 passed + 12 subtests; `p1-cluster-regression-pytest.txt` 170 passed) |
| PC2 | At least one provider-backed, governance-carried cluster execution demonstrated end-to-end with evidence artefacts (declare → route → fan-out → coordinate → forward), carriage/ceilings preserved | **EVIDENCED** — accepted by P-R5 (§9.1) | §8.2 (surface-change record; `p2-provider-cluster-path-pytest.txt` 9 passed + 1 live-gated skip; `p2-live-provider-crossing.txt` 1 passed in 15.08s; `p2-cluster-regression-pytest.txt` 78 passed + 2 live-gated skips) |
| PC3 | A bare published-CLI cluster run yields retrievable per-run evidence (trace content), and the Q7 verbose/debug half becomes evidential or is explicitly bounded | **EVIDENCED** — accepted by P-R7 (§10.1); the bounding option was NOT needed | §9.2 (persistence + trace-hash-driven retrieval; `p3-cli-trace-persistence-pytest.txt` 19 passed; `p3-verbose-debug-characterisation.md`) |
| PC4 | Installed-script reachability of the cognition CLIs is evidenced (packaging gap closed; `cognition*` included) | **EVIDENCED** — accepted by P-R9 (§12.1) | §10.2 (`p4-packaging-pytest.txt` 6 passed; `p4-installed-reachability.txt` — installed run + both-hash retrieval from a non-repository cwd) |
| PC5 | An updated capability assessment on the truth scale re-answers the chain question for the new surface | **THIS RECORD** — §5 re-answers the chain question; §8 supplies the triage | this document; P5 evidence captures (§Posture) |
| PC6 | Governance obligations honoured and recorded: "no ADR-RX-01 implementation" honoured throughout; P-S1/P-S2 expiry respected; the xm8 residual corrected or explicitly ratified as recorded drift at reconciliation; R2/R3 residuals dispositioned in the reconciliation inventory; protected-area rules per interview item 12 | **PARTIALLY DISCHARGED — execution-side obligations honoured and evidenced; reconciliation-side acts remain by design.** No ADR activity in any P record; docs/ untouched; expiry bound recorded (DECOR.md L107); the xm8 residual stands OPEN/TRACKED/OWNED/VISIBLE with unchanged membership (its correction-or-ratification is the pre-reconciliation provenance-freeze + reconciliation act per P-R5 scheduling); R2/R3 inventory dispositions belong to reconciliation | Every P record's `not_touched` inventory (§7.2–§11.2); DECOR.md L84–97, L107; the P5 xm8 posture capture |
| PC7 | Every DECOR routed item and work item dispositioned at reconciliation; deferred items routed only to evidenced destinations; the census (SHOULD) executed or explicitly dispositioned | **NOT YET DUE** — the reconciliation act itself; P5 shall not perform it | DECOR.md routed-items table L70–82 (all destinations recorded); §9 below (remaining work) |

**Objectives achieved (summary):** all five charter §6 work items have executed, accepted records (P1–P4 under P-R3/P-R5/P-R7/P-R9; P4.5 under P-R9), plus the P5 assessment act itself (this record). Objectives remaining are reconciliation/lifecycle-stage acts and the SHOULD-scope census (§9).

---

# 5 Execution-Chain Assessment — the chain question re-answered for the new surface

**The chain question** (posed at `BATCH_N_CAPABILITY_ASSESSMENT.md` §7 L148 — "the Persona A + Persona B chain 'breaks at its first execution step, and every subsequent step has no surface to execute on'"; re-answered by Batch-O §5 L119–141 for the deterministic surface): **"Can governed cluster cognition now execute end-to-end?"** PC5 requires THIS record to re-answer it **for the new surface** — the chain must now hold with (i) real LLM fan-out on the governed route, (ii) persisted, retrievable per-run evidence, and (iii) installed-surface reachability.

**Answer: Yes — on the recorded readings, with the operator-invocation boundary stated.** Governed cluster cognition executes end-to-end today as LLM-executing (provider-backed), evidence-reachable (persisted and trace-hash-retrievable), and deployment-reachable (installed) cognition — with the provider route carrying OPTIONAL, host-wired transport inside the ONE authoritative pipeline, and the installed evidence run exercising the transport-absent deterministic path (§8 qualifies the operator-facing provider reading).

Chain walkthrough, each stage cited (record locators per the accepted §7.2/§8.2/§9.2/§10.2 records):

1. **Declare** — a cluster actor is addressed by reference or manifest; Batch P fixtures mirror the proven O1 structure: `tests/fixtures/hitl_3/batch_p/p1-cluster-manifest.json` (`p1_unfence_cluster`) and `tests/fixtures/hitl_3/batch_p/p2-provider-cluster-manifest.json` (`p2_provider_cluster`), members resolving through the single stdlib resolver path.
2. **Route** — the UNFENCED `ChorusExecutor.execute` (P1 surface change) routes through the ONE shared delegation bridge (`run_cognition_delegation`) to `CognitionEngineRuntime.execute_delegation`; the cluster branch routes on transport presence — transport present → `_execute_cluster_delegation_provider` (P2), transport absent → the deterministic cluster route unchanged (the O1-era blanket refusal removed; refusal now arises only from the single-sourced M-S9 routing check).
3. **Carry governance** — authored carriage applies envelope-borne > contract `governance_spec` > engine defaults; the admissibility ceiling is enforced in `execute` BEFORE any fan-out and is NOT re-checked inside the fan-out stage (ceilings-before-fan-out, O5 — preserved and pinned on the provider route).
4. **Fan out** — default `None` keeps the deterministic `_execute_personas` byte-identical; when a provider invocation is supplied, `execute_personas_via_provider` mirrors the deterministic stages stage-for-stage (shared pre-execution prompt stage reused verbatim; every post-execution stage identical); the provider payload is the deterministic base extended with the provider dict — provider-executed members satisfy exactly the same persona IO contract as deterministic members.
5. **Coordinate** — epistemic scoring, cluster weights, and consensus aggregation produce the first-class six-key consensus record (O3, unchanged); `consensus_aggregated` trace event unchanged; O-R10 holds (adjudication inert).
6. **Forward** — the response envelope returns the cluster output payload, governance outcomes, D-8 identity echo, empty adjudication outcomes, and both trace-hash references (envelope `trace_hash`; engine canonical hash as `payload.traces[0]`).
7. **Evidence** — `persist_run_trace_artefact` (P3): the REAL envelope as received plus the exported engine trace, both chains verified from the content at write time, loud failure BEFORE persistence on any chain break; default location `outputs/traces/<execution_id>.json` (D4, accepted P-R7/P-R9) with the `--trace-out` operator override; cwd-rooted on the installed surface (P4).
8. **Retrieve** — `cognition trace --trace-hash` (P3): trace-hash-driven per the P-R6 Additional Constraint; matches the recorded engine/envelope hashes and RE-verifies both chains from the stored content (recorded chain booleans never trusted; the engine chain must also agree with the stored response's reference); loud failure on no-match, ambiguity, or tampered content; the SAME retrieval capability evidenced on the installed surface by both hashes the run itself published (P4).

**Boundary conditions observed by the chain (recorded, loud):** delegated requests without provider routing refused loudly and single-sourced (M-S9, shared by the M.5.2 assembly path and the P2 cluster route); fan-out above ceiling refused pre-fan-out; unknown/ambiguous/tampered trace-hash retrieval refused; stdlib no-membership refused; governance denial refused.

**End-to-end runs on record:** (a) deterministic in-repo CLI — O1 e2e + P3 suite (the bare published-CLI run persists and retrieves); (b) **provider-backed live crossing** — `p2-live-provider-crossing.txt`: one real provider-backed, governance-carried cluster crossing against the recorded remote Ollama endpoint (model `gemma4:12b`), two real member generations through the same authoritative pipeline, the selected-output provider block evidencing `provider_name: "ollama"` / `model_name: "gemma4:12b"`; (c) provider-backed persistence loop at runtime level with a fixture transport (P3 suite — evidence persistence proven against provider-backed runs, not deterministic-only); (d) **installed surface** — `p4-installed-reachability.txt`: installed `chorais cognition run` governed deterministic cluster execution from a NON-REPOSITORY cwd (14 governed trace events; both chains verified at write time), per-run artefact persisted under the cwd-rooted default store, installed `cognition trace` retrieved the SAME artefact by BOTH published hashes with both chains re-verified. Determinism: payload, trace hash and envelope id equality pinned across runs.

**Boundary qualification (stated, never silent):** the installed-surface run exercised the transport-absent deterministic path (D2: CLI handlers construct no transports; CLI Mode B excluded). An operator-facing provider invocation from the installed CLI is therefore NOT evidenced — the provider capability ships in the packaged engine and is host-wired at the runtime surface (§6; §8 Premature).

---

# 6 Provider-Backed Cluster Capability Claim Validation

P-R9 objective: "validate provider-backed cluster capability claims." Each claim below is the recorded P2 claim (as accepted by P-R5, §9.1) with its validation status against the accepted evidence.

| # | Claim (as recorded/accepted) | Validation | Evidence |
|---|---|---|---|
| C-1 | Provider-backed governed cluster execution within the authoritative pipeline | **VALIDATED** — D1 applied: the fan-out stage is injectable on `CognitionOrchestrator.execute` (default `None` → deterministic path byte-identical); the provider fan-out is a public orchestrator method mirroring `_execute_personas` stage-for-stage; no alternative pipeline created | §8.2 surface-change record; P2 suite pins; deterministic pins green in every regression slice |
| C-2 | Governance-carried execution | **VALIDATED** — carriage precedence (envelope-borne > authored > default) and ceilings-before-fan-out pinned on the provider route; admissibility enforced in `execute` BEFORE the stage | §8.2; P2 suite ("the fan-out ceiling is enforced BEFORE fan-out on the provider route"; "governance carriage preserved") |
| C-3 | Preservation of admissibility, ceilings-before-fan-out, cluster coordination, consensus, and trace flow | **VALIDATED** — the governance, consensus, cluster-coordination, and trace modules are unchanged; the centralised stages are reused, not forked; D1 binds "authoritative and centralised" | §8.2 `not_touched` inventory; P2 pins; unchanged deterministic pins |
| C-4 | Successful live-provider execution against the recorded provider target | **VALIDATED** — 1 passed in 15.08s against the remote Ollama endpoint (`http://192.168.68.86:11434`, model `gemma4:12b`; AC-1 — remote, never localhost); two real member generations; the selected-output provider block evidences `provider_name`/`model_name`; governed and traced like any cluster execution | `p2-live-provider-crossing.txt`; risk PR4 discipline held (the suite-run skip recorded as a skip; nothing passed without execution) |
| C-5 | Loud refusal semantics retained where provider routing is absent | **VALIDATED (as superseded, recorded)** — the O1-era blanket refusal is superseded by the single-sourced M-S9 routing refusal (`_require_provider_routing`), shared by the M.5.2 assembly path and the P2 cluster route; the amended O1 pin preserves the loud-refusal-before-execution subject | §8.2 refusal-semantics change record; P2 suite M-S9 tests (cluster + persona routes) |
| C-6 | Provider member outputs satisfy the persona IO contract; per-member artefacts auditable | **VALIDATED** — payload = deterministic base extended with the provider dict; `validate_persona_output` passes (uniform contract across execution modes); provider block echoed into result metadata; per-member provider artefacts auditable and member-distinct | §8.2 implementation notes; P2 suite |
| C-7 | Provider transport OPTIONAL — absence preserves the deterministic path | **VALIDATED** — pinned: deterministic cluster route unchanged without transport; the core's response identical with and without the collector (P3); M.5.3 persona provider path unchanged | §8.2/§9.2 pins; regression slices |
| C-8 | Provider routing remains host-owned (DP-7); no CLI transport wiring | **VALIDATED (as boundary)** — cognition neither selects nor defaults providers; CLI command handlers construct no transports; no CLI Mode B work; no ECOS-routed work absorbed | D1/D2 (P-R4); §8.2 `not_touched` inventory |

**Claim boundaries (recorded, held):** the live crossing validates the recorded target and model, not arbitrary providers (DP-7); the installed provider-backed run is NOT evidenced (§5 qualification); the A3.3 verbose/debug bound was NOT exercised (evidential resolution completed); provider-backed execution is bounded to the Batch P authority frame — P-S2/A3.2 expires with Batch P closure.

---

# 7 HITL-3 Reference Corpus as Supporting Evidence

P-R9 objective: "consume the HITL-3 reference corpus as supporting evidence."

- **Corpus shape:** five tranche-representative Chord fixtures — one per directed Batch — under `tests/fixtures/hitl_3/reference_corpus/` (`batch_l/domain_remediation_contract_stabilisation.chord`, `batch_m/grammar_unification_ir_pipeline.chord`, `batch_n/production_governed_cognition.chord`, `batch_o/cluster_materialisation_consensus.chord`, `batch_p/governed_cluster_capability_completion.chord`) plus `README.md`; each fixture carries a provenance note (tranche represented; capability represented; expected parser/IR invariants) enforced by the corpus test `tests/test_hitl_3_batch_p_p4_5_chord_reference_corpus.py` (§11.2).
- **Standing:** accepted as a **standing regression corpus** by P-R9 with the four recorded purposes — parse validation; IR validation; language-evolution sentinel; tranche-capability exemplars (§12.1; DECOR.md P-R9 row).
- **Green twice:** P4.5 execution (`p4-5-corpus-pytest.txt`: 5 passed, 25 subtests passed) and the P5 re-verification this session (`p5-corpus-pytest.txt`: 5 passed, 25 subtests passed in 0.41s). Fixture sanity gate: `chord-sanity tests/` 82/82 (M.1 baseline 77/77 + 5 corpus fixtures — `p4-5-chord-sanity-tests-gate.txt`).
- **What it evidences for THIS assessment:** the Batch P member (`governed_cluster_capability_completion.chord`) represents THIS tranche's capability — governed cluster capability completion — and parses and generates IR successfully against the UNCHANGED grammar. This supports the claim that Batch P's capability work did not disturb the grammar surface (P4.5 `not_touched`: `spec/chord.ebnf`, `chord/grammar/`, `chord/parser/`), and it leaves the tranche-representative exemplars in place as language-evolution sentinels for post-Batch-P grammar work: any future grammar change that breaks these fixtures breaks a standing, accepted regression corpus.
- **Recorded event (accepted, not re-litigated):** a reported chord-sanity failure on the batch_p fixture (`ParseError: mismatched input near 'deterministic'`, L567) proved NON-REPRODUCIBLE on the recorded final fixture state; the gate re-verified 82/82; the finding was accepted by P-R9 as a **corpus-correction event** — "No grammar change was required. No grammar authority is created by this ruling." (§11.2; §12.1).
- **Bounds held:** corpus assets only; no grammar changes; no capability changes; the parser exercised read-only (§11.1 P-R8 bounds; §11.2 `not_touched` inventory).

---

# 8 Claim Triage (truth scale; §12-style)

The truth-scale triage of the tranche's capability claims, in the Batch-O §10 pattern (`BATCH_O_CAPABILITY_ASSESSMENT.md` §10 L238–274).

## Reasonable (supported by cited evidence)

- "Governed cluster cognition executes end-to-end — deterministic and, on the provider route, LLM-executing." (§5; O1/O7 + P1/P2 evidence)
- "The ChorusExecutor fence is removed under recorded authority, with the resulting surface change evidenced." (P1; P-S1/A3.1; §7.2)
- "Provider-backed cluster fan-out executes within the ONE authoritative pipeline, with governance, admissibility, ceilings, consensus, and trace flow centralised and unchanged." (P2; D1; §8.2; pins)
- "At least one real provider-backed, governance-carried cluster crossing is demonstrated against the recorded provider target." (`p2-live-provider-crossing.txt`; C-4)
- "Per-run evidence persists by default and is retrievable by trace-hash identity, with both trace-hash ↔ trace-content chains re-verified from stored content before emission." (P3; §9.2)
- "The installed surface exposes the governed cluster capability outside the repository context." (P4; `p4-installed-reachability.txt`)
- "`cognition*` is packaged; the five published surfaces are pinned; the wheel carries the declared console scripts." (P4; §10.2)
- "The verbose/debug question is resolved evidentially; the A3.3 bound was not exercised." (`p3-verbose-debug-characterisation.md`; D6)
- "The deterministic path is preserved byte-identically in the absence of transport." (D2; pins through P1–P5)
- "The HITL-3 Chord Reference Corpus is a standing regression corpus with enforceable provenance invariants, green twice." (P4.5; P-R9; §7)
- "Governance obligations were honoured throughout: no ADR activity; protected areas untouched; residuals never silently touched." (every P record's `not_touched` inventory; §4 PC6)

## Premature (some evidence exists, but depth or posture does not support the claim)

- "An operator can invoke provider-backed cluster cognition from the installed CLI." — the provider route is engine/runtime-surface wiring only (D2: CLI handlers construct no transports); the installed evidence run exercised the transport-absent deterministic path; CLI Mode B is excluded (ECOS register). Some evidence exists (the packaged engine carries the provider route; the installed CLI reaches the deterministic path) — the operator-facing provider invocation claim outruns the posture. (§5 qualification; C-8)
- "Batch P capability work is complete." — P5 is an assessment act; the xm8 Manifest Review and Provenance Freeze, reconciliation, ratification, and closure remain; the P6 census (SHOULD) remains scheduled after P5; acceptance of THIS record awaits a tech-lead ruling. (§9)
- "The xm8 residual is resolved." — it stands OPEN / TRACKED / OWNED / VISIBLE with unchanged membership; its correction-or-ratification-as-recorded-drift is a reconciliation act (Decision 2; P-R5 scheduling); the manifest-owning authority identity remains UNKNOWN. (§4 PC6; §Posture)
- "Provider-backed execution is validated for arbitrary providers and models." — the live crossing validates the recorded target (remote Ollama, `gemma4:12b`); provider selection remains host-owned (DP-7); no generalisation beyond the recorded target is evidenced. (C-4 boundary)
- "The chain question is closed." — PC5 re-answers it for THIS surface; any future surface change re-opens it. (§5)

## False (the records contradict them)

- "The provider route is a separate or alternative execution pipeline." — D1 binds the implementation to the existing authoritative pipeline; no alternative pipeline was created (pinned). (C-1)
- "Governance, admissibility, consensus, or trace logic moved into — or forked for — the provider path." — those modules are unchanged; the centralised stages are reused. (C-3; §8.2 `not_touched`)
- "The ChorusExecutor fence still stands." — removed under P-S1 (P1); the fencing pins were amended with provenance comments; the OTHER fences (factory async/distributed; discovery) remain intact and pinned. (§7.2)
- "The blanket cluster-route provider refusal remains in force." — superseded by the single-sourced M-S9 routing refusal; recorded; the amended O1 pin preserves the loud-refusal-before-execution subject. (C-5)
- "The recorded A3.3 bound was invoked for verbose/debug." — not exercised; the evidential resolution completed in D6's ruled order. (D6; §9.2)
- "The xm8 residual was silently corrected, ignored, or removed during Batch P." — membership unchanged through P1–P5, each posture observation diff-verified; P5 byte-identical to P4 except runtime. (§Posture; §11.2 residual record)

---

# 9 Incomplete Objectives and Remaining Work

| # | Item | Source | Status / destination |
|---|---|---|---|
| 1 | xm8 Manifest Review and Provenance Freeze | P-R5 scheduling (§9.1; DECOR.md P-R5 row) | PENDING — the late-stage Batch P provenance activity immediately prior to reconciliation; NOT re-frozen during P3/P4 (held); separate activity |
| 2 | Legacy governance-field census (P6, SHOULD) | A3.5; CHARTER_EVALUATION.md §8 row ("scheduled after P5") | Scheduled after P5; droppable only to an explicit reconciliation disposition (never silent); awaits direction per normal governance control |
| 3 | Reconciliation → Ratification → Closure | P-R5 recorded expected sequence; charter §8 | Later lifecycle stages; P5 shall not perform them (P-R9); closure and ratification are tech-lead authority decisions |
| 4 | CS5 activation decisions (consensus/response-contract placement; route-level dissent-sourcing mandate) | CHARTER_EVALUATION.md §12 standing item 2; DECOR.md L77 | Still open — requires its own recorded authority decisions; O-R10 consensus-before-arbitration binds if contemplated |
| 5 | Standing-rule re-adoption (P-S4–P-S8) | CHARTER_EVALUATION.md §12 standing item 4 | Still open — charter-evaluation matter; never silently resolved |
| 6 | Full-suite residuals R2/R3 (Batch-M M5S4A timeouts ×2; `tests/verification/test_fastlane_cli.py` intermittent) | Entry baseline via DECOR.md L81 | Reconciliation inventory dispositions; R3 routed to the verification-suite owning authority per Decision 2 discipline |
| 7 | CLI Mode B transport wiring | D2; A3.5; addendum §8 row 4 | Out of scope — destination unchanged: ECOS entry-debt register |
| 8 | xm8 residual correction-or-ratification | Decision 2; DECOR.md L80, L103 | Reconciliation act — corrected or explicitly ratified as recorded drift; manifest-owning authority identity UNKNOWN (never silently resolved) |
| 9 | Post-closure authority | DECOR.md L107; PC6 | P-S1/P-S2 expire with Batch P closure; post-closure cluster execution/activation and unfencing require separate recorded authority |

---

# 10 Closure-Readiness Input

- **Declared work units:** P1–P4 executed and accepted (P-R3, P-R5, P-R7, P-R9); P4.5 executed and accepted (P-R9); P5 executed — THIS record — with its acceptance reserved to the tech lead per normal governance control ("No authority beyond P5 is granted by this ruling").
- **PC posture at assessment close:** PC1–PC4 EVIDENCED (evidence packages accepted as recorded; formal disposition remains a reconciliation act); PC5 THIS RECORD; PC6 execution-side obligations honoured and evidenced, reconciliation-side acts pending by design; PC7 NOT YET DUE.
- **Recorded expected-sequence tail** (P-R5; ordering, not blanket authorisation): xm8 Manifest Review and Provenance Freeze → Reconciliation → Ratification → Closure.
- **Authority expiry:** P-S1/P-S2 (and every Batch P grant) expire with Batch P closure; the expiry is a recorded closure criterion (PC6; DECOR.md L107). No act in any P record relied on authority beyond its ruling's bound.
- **This assessment dispositions nothing:** criterion disposition belongs to reconciliation and closure, which P-R9 prohibits. The assessment's contribution to closure is the truth-scale re-answer of the chain question (§5), the PC posture table (§4), and the remaining-work inventory (§9) — all cited, none dispositioned.