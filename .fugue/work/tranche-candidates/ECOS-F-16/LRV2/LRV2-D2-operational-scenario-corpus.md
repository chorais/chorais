# LRV2-D2 — Operational Scenario Corpus

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-COMMISSION-01 + ADDENDUM-01
**Deliverable:** LRV2-D2 (Commission-01 §10)
**Companion:** LRV2-D1 Operational Understanding Descriptor Set (OD-1..OD-8)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-09

---

## 1. Purpose & Corpus Rules

This corpus defines the six operational validation scenarios of record
(Commission-01 §8) as **executable designs**: for each scenario, the concrete
lattice machinery, store backend, provider configuration, commands and
evidence-capture plan. Scenarios are executed in LRV2-P2; this pack defines,
it does not report. All execution results go to analysis packs LRV2-D3..D6
and are produced **only from real runs**.

Corpus rules of record:

1. **Explain Reality, not Eliminate Reality** (Commission-01 §14). A failed
   provider call, a refusal, a recovery, a drifted conclusion — each is
   evidence to be recorded and explained, never hidden or reshaped to
   resemble the clean-room.
2. **No fabricated results.** Any analysis claim must be backed by an estate
   locator. If a run fails, the failure is the finding.
3. **Write-once estates** (F:15 convention carried). Capture directories are
   never edited after creation; re-runs create new run directories, never
   overwrite.
4. **Descriptor evaluation.** Every scenario is evaluated against LRV2-D1
   OD-1..OD-8, AC-LRV2-1..20 and TD-LRV2-1..6.
5. **Foundations not re-proven** (ADDENDUM-01 §2 crosswalk); WS-F models not
   redesigned — exercised.
6. **No commits (G-12); no accepted-artefact mutation; protected areas
   untouched.**

**Evidence estate root:** `lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2/`
(one sub-estate per scenario: `OUV-1/` … `OUV-6/`).

## 2. Scenario Corpus

### OUV-1 — Persistent Knowledge

- **Question (ADDENDUM-01 §4, verbatim):** "What happens when understanding
  survives beyond a single runtime execution?"
- **Required elements:** Persistence · Reload · Continuation · Lineage
  Preservation. **Validation:** knowledge remains explainable after restart.
- **Executable design:**
  - Store: **postgres** backend (`internal/store/postgres`; live on :5432),
    fresh schema namespace per run; fs backend retained as the comparison
    baseline from F:15.
  - Phase A: execute an understanding cycle (`cmd/lrv`, provider
    `gemma4:e4b` @ localhost:11434, live transport) against the postgres
    store; record the pre-stop estate manifest.
  - Phase B: terminate the runtime process; cold start; reload via
    `internal/restart` machinery (determination/enumeration/query/discovery).
  - Phase C: continuation — run a follow-up understanding cycle against the
    reloaded estate; verify reload correctness against the pre-stop manifest
    (no lineage break, no unexplained mutation).
  - Evidence: `OUV-1/` — run manifests (pre/post), restart records, reload
    diff report, capture dirs write-once.
- **Descriptor domains:** OD-2 (primary), OD-8; foundation ACs AC-LRV2-6,
  AC-LRV2-3; deferred items X-1, X-2, X-3.
- **TD exposure:** TD-LRV2-1 (lineage-traceable), TD-LRV2-3 (0 unexplained
  mutations), TD-LRV2-4 (0 lineage breaks).

### OUV-2 — Knowledge Evolution

- **Question:** "What happens when evidence changes over time?"
- **Required elements:** New Evidence · Updated Conclusions · Version
  History · Evolution Trace. **Validation:** knowledge evolution remains
  auditable.
- **Executable design:**
  - Machinery: `internal/evolution` (foundation → execute → record →
    outcome) over a long-lived estate (postgres store, carried from OUV-1
    namespace).
  - Step 1: seed corpus; run understanding cycle; record conclusions v1.
  - Step 2: introduce new/updated evidence into the corpus (declared
    additions, write-once).
  - Step 3: re-run the understanding cycle; capture evolution record,
    version history and outcome (internal/evolution record/outcome).
  - Step 4: audit pass — every mutation must resolve to an evolution record
    (TD-LRV2-3); superseded knowledge versioned, never silently overwritten.
  - Evidence: `OUV-2/` — evolution records, version history, before/after
    estates, mutation audit table.
- **Descriptor domains:** OD-3 (primary), OD-8; ACs AC-LRV2-2, AC-LRV2-3;
  deferred items F12-OQ5 (drift observed and explained).
- **TD exposure:** TD-LRV2-1, TD-LRV2-3, TD-LRV2-4.

### OUV-3 — Real Provider Behaviour

- **Question:** "What happens when providers vary, fail, change or recover?"
- **Required elements:** Multiple Providers · Provider Change · Provider
  Failure · Provider Recovery. **Validation:** understanding remains
  explainable despite provider variance.
- **Executable design:**
  - Harness: `cmd/lrv` live-transport flags. Provider matrix (D1-OD2
    default): `gemma4:e4b` (posture model of record), `llama3.1:8b`,
    `qwen3.5:latest`, `granite4.1:8b` — all verified live on
    localhost:11434.
  - Provider change: run the same scenario descriptor across models; capture
    per-model outcomes; differences are recorded variance, evaluated under
    OD-1's explainable-variance rule (DEC-O2 posture carried).
  - Provider failure: induced failures — (a) endpoint down (ollama stopped /
    wrong port), (b) mid-stream interruption; bounded recovery loop exercised
    (`-llm-max-attempts`, salt-declared, ≤3 per F:15 posture).
  - Provider recovery: restore the endpoint mid-run and observe the recovery
    path record.
  - Evidence: `OUV-3/` — per-model run dirs (write-once), failure/recovery
    records, refusal taxonomy (F:15 PR taxonomy carried), variance report.
  - Non-goal guard: no model benchmarking, no performance tuning
    (Commission-01 §10) — variance is evaluated for explainability only.
- **Descriptor domains:** OD-1 (primary), OD-7, OD-5; ACs AC-LRV2-7,
  AC-LRV2-1, AC-LRV2-14; deferred item F12-OQ5.
- **TD exposure:** TD-LRV2-1, TD-LRV2-2 (all gate/refusal decisions
  attributable), TD-LRV2-6.

### OUV-4 — Cross-Service Understanding

- **Question:** "Can understanding survive movement across service
  boundaries?"
- **Required elements:** Service A · Service B · Knowledge Exchange ·
  Stewardship Transfer. **Validation:** lineage preserved end-to-end.
- **Executable design (WSF-D7-OD1 realisation of record — IMPLEMENT IN
  LATTICE, DISPOSITION-01 §5):**
  - **Prerequisite realisation** (scoped per LRV2-D1 §4/§7-OD1): minimal
    Model-1 two-participant reference fabric in `lattice/` —
    Participant A (exporting steward) exports governed knowledge artefacts
    as WSF-D4-compliant exchange records; Participant B (importing
    steward) imports under the `internal/authoritytrust` governance gate
    with a provenance extension recording origin steward, exchange record
    identity, and lineage continuation per WSF-D3 §4.2. No fused state; no
    shared database; independent processes (ADDENDUM-01 §7 — independent
    deployment/lifecycle/scaling principle; §8 — no uniformity requirement).
  - Execution: A holds an understanding estate (from OUV-1/OUV-2 output);
    export → governance gate at A → transfer (filesystem exchange point,
    declared in the exchange record) → governance gate at B → import → B
    queries/uses the imported understanding.
  - Audit: end-to-end lineage walk — artefact at A → exchange record → gate
    decisions at A and B → artefact at B; stewardship transfer visible at
    each step (AC-LRV2-13).
  - Evidence: `OUV-4/` — exchange records, gate decision records (both
    participants), import manifests, lineage-walk report, fabric DOT
    (`internal/fabric`) showing both participants.
  - Implementation honesty: capabilities claimed for OUV-4 exist only when
    the realisation lands and runs; until then the machinery-of-record map
    (LRV2-D1 §4) governs what may be claimed.
- **Descriptor domains:** OD-4 (primary), OD-5, OD-8; ACs AC-LRV2-11..15,
  ADDENDUM AC-16..20.
- **TD exposure:** TD-LRV2-1, TD-LRV2-2, TD-LRV2-4, TD-LRV2-5.

### OUV-5 — Operational Recovery

- **Question:** "Can recovery occur without losing understanding?"
- **Required elements:** Failure · Recovery · Replay · Operational Audit.
  **Validation:** recovery remains attributable.
- **Executable design:**
  - Failure injection: interrupt an in-flight live run mid-execution
    (process kill during provider streaming) against the persisted estate.
  - Recovery: cold restart; `internal/restart` reload; resume/redo the
    interrupted cycle; bounded recovery machinery applied where the run
    harness supports it (`-llm-max-attempts`, declared salts).
  - Replay: replay the interrupted-and-recovered run from its captured
    estate (OD-6 PASS rule); verify Known-As-At-Creation and capture-dir
    write-once integrity.
  - Operational audit: produce the recovery attribution record — what
    failed, why, how recovered, at which attempt, under which salt
    (AC-LRV2-14); verify 0 unexplained unrecoverable transitions
    (TD-LRV2-6).
  - Evidence: `OUV-5/` — interruption records, recovery records, replay
    journals, audit table.
- **Descriptor domains:** OD-7 (primary), OD-6, OD-2; ACs AC-LRV2-14,
  AC-LRV2-4, AC-LRV2-10; deferred items X-2.
- **TD exposure:** TD-LRV2-1, TD-LRV2-2, TD-LRV2-6.

### OUV-6 — Governed Runtime Behaviour

- **Question:** "Can long-lived operation remain governed?"
- **Required elements:** State Change · Governance Events · Operational
  Decisions · Recovery Actions. **Validation:** governance remains visible.
- **Executable design:**
  - Long-lived loop: a sequence of understanding cycles against the
    postgres-persisted estate with injected state changes between cycles
    (new evidence, provider switch, restart) — the estate accumulates
    history across multiple runs (long-lived state of record).
  - Governance observability: every gate decision (admission, refusal,
    acceptance) captured as an attributable record persisted to the store
    (X-4 governance decision execution over persisted artefacts); decision
    chain assembled per cycle (TD-LRV2-2 = 100%).
  - Recovery actions: any recovery event in the loop recorded into the same
    governance-visible record stream.
  - Verification: assemble the full decision ledger for the long-lived run;
    confirm 0 governance bypasses (TD-LRV2-5) and 100% attribution.
  - Evidence: `OUV-6/` — decision ledger, state-change log, per-cycle
    manifests.
- **Descriptor domains:** OD-5 (primary), OD-2, OD-7; ACs AC-LRV2-5,
  AC-LRV2-10, AC-LRV2-12; deferred item X-4.
- **TD exposure:** TD-LRV2-1, TD-LRV2-2, TD-LRV2-5, TD-LRV2-6.

## 3. AC/TD Coverage Matrix

### Acceptance criteria (AC-LRV2-1..20)

| AC | Statement (of record) | Primary scenario | Corroborating |
|---|---|---|---|
| 1 | Perspective conditioning remains observable | OUV-3 | OUV-1, OUV-2 |
| 2 | Knowledge evolution occurs against changing data | OUV-2 | OUV-6 |
| 3 | Understanding remains traceable | OUV-1 | all |
| 4 | Replay doctrine survives operationalisation | OUV-5 | OUV-3 |
| 5 | Governance survives operationalisation | OUV-6 | OUV-4 |
| 6 | Persistent storage does not invalidate lineage | OUV-1 | OUV-5 |
| 7 | Real-provider execution remains explainable | OUV-3 | OUV-1 |
| 8 | Independent reviewer: Operational Understanding → Tranche-15 Understanding without ambiguity | D7 comparative | all |
| 9 | No capability proven in LRV disappears under operational conditions | D7 comparative | all |
| 10 | Operational runtime behaviour remains auditable | OUV-6 | OUV-5 |
| 11 | Cross-service understanding remains traceable | OUV-4 | — |
| 12 | Knowledge exchange remains governed | OUV-4 | OUV-6 |
| 13 | Stewardship boundaries remain visible | OUV-4 | — |
| 14 | Operational recovery remains understandable | OUV-5 | OUV-3 |
| 15 | Independent reviewer: what changed / why / how / what remained stable, without reviewing implementation | D7 comparative | all |
| 16 | Service boundaries independently deployable | OUV-4 | — |
| 17 | Service boundaries independently evolvable | OUV-4 | — |
| 18 | Service boundaries independently scalable | OUV-4 (demonstrated by independent processes) | — |
| 19 | Knowledge exchange does not require service fusion | OUV-4 | — |
| 20 | Service classes may scale differently while preserving governance and lineage | OUV-4 (declared profiles per participant) | — |

### Quantitative thresholds (TD-LRV2-1..6)

| TD | Threshold | Scenarios measuring it |
|---|---|---|
| 1 | 100% of operational scenarios lineage-traceable | all (per-scenario lineage walk) |
| 2 | 100% of governance decisions attributable | OUV-3, OUV-4, OUV-5, OUV-6 |
| 3 | 0 unexplained knowledge mutations | OUV-1, OUV-2 |
| 4 | 0 lineage breaks | OUV-1, OUV-2, OUV-4 |
| 5 | 0 governance bypasses | OUV-4, OUV-6 (all gate-adjacent scenarios) |
| 6 | 0 unexplained unrecoverable state transitions without explanation | OUV-3, OUV-5, OUV-6 |

## 4. Execution Sequencing & Deliverable Mapping

| Phase | Activity | Produces |
|---|---|---|
| LRV2-P0 | Commission receipt + state recording | this filing; §12 session-log record |
| LRV2-P1 | Descriptor set + scenario corpus (design packs) | LRV2-D1, LRV2-D2 (this pack) |
| LRV2-P2 | Realisation (WSF-D7-OD1 exchange machinery) + scenario execution OUV-1..6 | run estates `OUV-1..6/`; evidence for D3..D6 |
| LRV2-P3 | Comparative analysis (LRV ↔ LRV2) | LRV2-D7 |
| LRV2-P4 | Operational understanding determination | LRV2-D8 |

Analysis-pack mapping: D3 Knowledge Evolution Analysis ← OUV-2 (+OUV-1/3/6
evolution evidence) · D4 Cross-Service Understanding Analysis ← OUV-4 ·
D5 Operational Replay & Recovery Analysis ← OUV-3/OUV-5 (+replay evidence
from all) · D6 Governance & Persistence Analysis ← OUV-1/OUV-6 (+gate
records from all) · D7 Comparative ← all estates vs LRV estates by locator ·
D8 Determination ← D1..D7.

## 5. Realisation Prerequisite & Honesty Posture

OUV-4 cannot execute until the Model-1 exchange realisation lands in
`lattice/` (WSF-D7-OD1). Scenarios OUV-1..3, 5, 6 run on machinery of
record that already exists (LRV2-D1 §4). No deliverable may report OUV-4
results before the realisation exists and runs. If any realisation step
fails or is descoped, that outcome is recorded honestly and routed to the
Authority — it is evidence, not embarrassment (Explain Reality).

## 6. Disclosures & Open Decisions

- This pack is a **design corpus**: it defines but does not execute.
  Execution results live only in LRV2-D3..D8 once runs occur.
- Provider matrix default: four text models (LRV2-D1-OD2). Widening/narrowing
  is an Authority adjustment; any failure encountered is evidence.
- OUV-4 scope default: minimum Model-1 realisation (LRV2-D1-OD1).
- Scenario descriptor digests and run manifest formats will be fixed at P2
  execution start and recorded in the session log before the first run
  (write-once discipline).
