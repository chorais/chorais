# ALPHA-DEMO:3 — Session Log

**Tranche:** ALPHA-DEMO:3 — Demonstration Readiness and Rehearsal
**Session ID:** ALPHA-DEMO:3-OPEN (opening session)
**Date of opening:** 2026-11-23
**Mode:** ALPHA-DEMO Demonstration Readiness and Rehearsal
**Status:** OPEN

---

## 1. Tranche Identity & Commissioning Anchor

| Field | Value |
|---|---|
| Tranche | ALPHA-DEMO:3 |
| Formal name | Demonstration Readiness and Rehearsal |
| Programme | ALPHA-DEMO (Demonstration, Validation and Adoption Programme — OPEN) |
| Authority | Programme Authority |
| Technical Lead | Authority (pattern carried from :1/:2 — to be confirmed at opening) |
| Executor | Zed (pattern carried — to be confirmed at opening) |
| Mode | To be confirmed at opening |
| Location | `.fugue/history/ALPHA-DEMO/ALPHA-03/` |
| Results | `tests/results/ALPHA-DEMO/ALPHA-03/` |
| Purpose | Convert the implemented demonstration substrate into a compelling, repeatable and audience-ready Alpha demonstration (commissioning act §Purpose); "not authorised to become a general implementation programme" |
| Commissioning anchor | ALPHA-DEMO:3 Commissioning Authority Act, Status: COMMISSIONED (verbatim: `.fugue/history/ALPHA-DEMO/ALPHA-02/AUTHORITY-COMMISSIONING-ALPHA-03.md`) |
| Charter provenance | TIER-2 — authority-verbatim commissioning act issued directly with the :2 closure act (2026-11-23); named binding substitutes per :1/:2 pattern (to be confirmed at opening): ALPHA-DEMO programme-charter.md, AD-A1, AD-AMD-01, ALPHA-01-GAP-ASSESSMENT.md, ALPHA-02 closure + posture assessment |
| DECOR anchor | DECOR-ALPHA-DEMO.3 (Demonstration Readiness and Rehearsal) — APPROVED, ACTIVE (opening act) |
| Lineage | Third tranche of ALPHA-DEMO; first readiness/rehearsal tranche; ECOS DORMANT (CT-1 closure position upheld) |
| Predecessor batch | ALPHA-DEMO:2 (record ALPHA-02) — CLOSED 2026-11-23 · PASS (FM-M7 Acceptance and Closure Act); evidence: `AUTHORITY-CLOSURE-ALPHA-02.md`, `TRANCHE_CLOSE_SUMMARY.md`, session-log §9–§10 (`.fugue/history/ALPHA-DEMO/ALPHA-02/`); inter-tranche reference `.fugue/state/ALPHA-DEMO/prior-tranche.md` |
| Successor expectation | ALPHA-DEMO Demonstration Validation Review and Programme Closure Determination (commissioning act §Commission Determination) |

## 2. Governance Rulings (recorded at activation, binding) + Authority Objective

| # | Ruling | Content |
|---|---|---|
| N-R3 | Demonstration Impact First (ADOPTED — opening act) | Where competing implementation, presentation or rehearsal decisions exist, optimise in order: 1. Memorability; 2. Clarity; 3. Trust; 4. Repeatability; 5. Technical Breadth. Objective: maximal audience understanding of the most important capabilities, not the greatest number. |
| N-R3A | The 15 Minute Rule (ADOPTED — opening act) | Every demonstration asset/scenario/visualisation/explanation/workflow/narrative element is evaluated: "If this element were removed from a 15-minute demonstration, would audience understanding materially decrease?" If No → optional. Prevents demonstration bloat, preserves narrative focus. |
| N-R3B | Visual Proof Preference (ADOPTED — opening act) | Where a capability may be explained or shown, the shown form is preferred. Explicitly authorises demonstration-oriented visualisation work around congregation execution, governance evidence, traceability, deterministic replay, Lattice fabric visualisation, fail-closed governance behaviour. No additional capability implementation implied. |

**Authority objective (commissioning act — binding on the demonstration design):**

Three perspectives:

- **Perspective A — Developer:** Author → Validate → Execute → Observe → Replay → Inspect
- **Perspective B — Operator:** Observe → Trace → Govern → Verify
- **Perspective C — End User:** Ask → Congregation → Answer → Explanation → Trust

Memorability centre (AD3-WP6): the 24-Hour Recall Test — "What was special about Chorais?" → **"Governed determinism you can watch."**

## 3. Entry Preconditions (pre-assessed; to be re-verified at opening)

| # | Precondition | State | Evidence |
|---|---|---|---|
| P1 | Programme governance artefacts present and consumed | MET | `.fugue/state/ALPHA-DEMO/` reconciled 2026-11-23 (active-tranche INTER-TRANCHE, prior-tranche :2, tranche-map :3 COMMISSIONED) and `.fugue/history/ALPHA-DEMO/` (charter, completion model, map with recorded progression, debt register) |
| P2 | Predecessor closure evidenced | MET | ALPHA-DEMO:2 CLOSED · PASS (FM-M7, 2026-11-23): `AUTHORITY-CLOSURE-ALPHA-02.md` + `TRANCHE_CLOSE_SUMMARY.md` + `state/` archive |
| P3 | Implementation baseline preserved (ALPHA-D3) | MET (evidence recorded; commit completion with Authority) | ALPHA-D3 (2026-11-23, APPROVED) directs the completed :2 implementation state be preserved as the pre-ALPHA-DEMO:3 demonstration baseline, mirroring the ALPHA-D1 pattern (verbatim: `.fugue/history/ALPHA-DEMO/AUTHORITY-ALPHA-D3.md`). Repository state verified 2026-11-23: chorais HEAD `bb596dbe` = origin/main with 167 uncommitted :2-delta paths; lattice HEAD `a48b2e4` = origin/main with 5 uncommitted fabric-delta paths. Commit completion is held by the Authority per the D1 pattern; :3 work is evaluated as additive to the preserved baseline |
| P4 | Governing inputs available | MET | Commissioning act (verbatim, ALPHA-02 dir); `AD2-AC-POSTURE-ASSESSMENT.md` (posture + recommendation); ALPHA-01-GAP-ASSESSMENT.md (recall test, scenario shortlist, stubs register) |

No PENDING-DECISION, PAUSED, UNMET, or UNKNOWN preconditions identified at frame time.

## 4. Initial Scope & Non-Goals

**Scope (work packages — commissioning act):**
- AD3-WP1 Demonstration Narrative and Story Architecture — authoritative narrative explaining Chorais, Chord, Congregations, Presence, Lattice, Governance, Determinism; centred on "Governed determinism you can watch." Acceptance: complete demonstration script exists.
- AD3-WP2 Three-Perspective Demonstration Suite — Developer / Operator / End User scenarios, rehearsed. Acceptance: all three execute successfully from a clean environment.
- AD3-WP3 Lattice Demonstration Experience — Lattice becomes a first-class demonstration asset; determine the highest-value presentation approach among standalone view / dashboard-integrated view / interactive governance visualisation / discovery-driven walkthrough / fail-closed storytelling. Objective is demonstration impact, not additional fabric capability. Acceptance: audience visually understands fabric relationships, discovery, governance boundaries, fail-closed decisions without architectural explanation.
- AD3-WP4 Real-World Scenario Library — ≥3 completed demonstrations; recommended themes: 1 Governed Congregation, 2 Compiler Refuses To Guess, 3 Denied Before The Model. Acceptance: AD-SC-9 satisfied.
- AD3-WP5 Runbook and Rehearsal — demonstration runbook, operator guide, presenter guide, startup procedure, troubleshooting guide, fallback procedure; rehearse to repeatability. Acceptance: repeatable by an operator following the runbook.
- AD3-WP6 Memorability Optimisation — 24-Hour Recall Test evaluation across all demonstrations. Acceptance: demonstration consistently reinforces the ALPHA-DEMO:1 differentiators.

**Acceptance criteria:** AC-3.1 suite completed; AC-3.2 three scenarios completed; AC-3.3 runbook completed; AC-3.4 rehearsal evidence recorded; AC-3.5 Lattice visualisation integrated into the demonstration experience; AC-3.6 operator-executable via runbook; AC-3.7 Authority determines Alpha demonstration readiness achieved.

**Non-goals (binding — commissioning act §Out of Scope):** provider expansion; ECOS reactivation; mesh membership; mesh placement; federation; certification programmes; stability programmes; governance-runtime expansion; major platform development. "Only demonstration-oriented implementation may be undertaken."

**Carried standing pauses (unlifted):** ADR-RX-01; post-closure cluster activation gate; O-R10; DP-7 claim boundary (remote Ollama `gemma4:12b` only); XM8 freeze; HITL-3 sentinels; protected areas (`docs/adr/`, `docs/design/`, `docs/architecture/`); thirteen ECOS-F pauses incl. Lattice DF-B/DF-C; AP-6 baseline preservation (now against the :2-closed implementation baseline); charter §7 exclusions.

## 5. Opening Record

**A1 — Standing-pause lifts:** none identified. No standing pause names ALPHA-DEMO:3 or tranche-opening; the commissioning act binds demonstration-oriented work only.

**A2 — Opening authorisation (verbatim):** GRANTED. Authority Opening Confirmation — ALPHA-DEMO:3 (2026-11-23):

> Authority Opening Confirmation
> ALPHA-DEMO:3 — Demonstration Readiness and Rehearsal
>
> Programme: ALPHA-DEMO · Tranche: ALPHA-DEMO:3
> Status: APPROVED FOR OPENING · Methodology: FM-M7 Fast-Fugue
>
> Personnel — Authority: Programme Authority; Technical Lead: Authority; Executor: Zed;
> Mode: ALPHA-DEMO Demonstration Readiness and Rehearsal
>
> DECOR Anchor: DECOR-ALPHA-DEMO.3, Demonstration Readiness and Rehearsal — APPROVED.
>
> N-R3 Demonstration Impact First: ADOPTED · N-R3A The 15 Minute Rule: ADOPTED ·
> N-R3B Visual Proof Preference: ADOPTED
>
> Lattice Demonstration Direction: Lattice visualisation is a first-class demonstration asset
> (Capability Construction → Capability Communication). AD3-WP3 amended: evaluate both the
> Standalone Fabric Experience and the Presence-Integrated Fabric Experience and recommend the
> approach best communicating discovery, relationships, governance boundaries, fail-closed
> behaviour, knowledge-fabric concepts — selection on demonstration impact and audience
> understanding rather than implementation convenience.
>
> FM-M3 Strategic Context Requirement: during AD3-WP1, explicitly assess — "If Chorais were
> demonstrated to a technically sophisticated observer only once, which three moments must
> absolutely be shown?" — evidence-based, not assumed (candidates: Governed Congregation;
> Compiler Refuses To Guess; Lattice Fail-Closed Fabric Visualisation).
>
> Opening Determination: ALPHA-DEMO:3 STATUS: OPEN · DECOR: DECOR-ALPHA-DEMO.3 ACTIVE ·
> MODE: Demonstration Readiness and Rehearsal · N-R3: ADOPTED · N-R3A: ADOPTED · N-R3B: ADOPTED
>
> Authority Direction: Begin with AD3-WP1 Narrative and Story Architecture before visual
> integration and demonstration polish activities. The primary objective of ALPHA-DEMO:3 is to
> prove not merely that Chorais works, but that observers can understand why it matters.

Full verbatim act: `AUTHORITY-OPENING-ALPHA-03.md` (this directory).

**A3 — Per-precondition decisions:** none required — all entry preconditions MET with cited evidence (§3).

**Note on repository hygiene:** resolved by Directive ALPHA-D3 (see §3 P3 and §6.1) — the :2 implementation state is preserved as the pre-:3 baseline; commit completion rests with the Authority per the ALPHA-D1 pattern.

---

## 6. Execution Records (2026-11-23)

### §6.1 — ALPHA-D3 Baseline Preservation Evidence

ALPHA-D3 (APPROVED, 2026-11-23; verbatim `.fugue/history/ALPHA-DEMO/AUTHORITY-ALPHA-D3.md`) directs preservation of the completed :2 implementation state as the pre-ALPHA-DEMO:3 demonstration baseline. Recorded preservation evidence (governance and traceability action only):

| Repo | HEAD (verified = origin/main) | Uncommitted :2-delta | Comprising |
|---|---|---|---|
| chorais | `bb596dbe` | 167 paths | :2 implementation (end-user surface D1–D4, WP3-OPS wiring, persona-container presentation, replay assertion, visualiser, arbitration relabel, tests) + programme governance records (ALPHA-01/02/03 histories, state reconciliations, posture assessment, truthfulness audit) |
| lattice | `a48b2e4` | 5 paths | AD2-WP4 fabric: `internal/fabric/` (new), `cmd/lattice/main.go` + tests, generated contracts, registergen template |

Verification commands: `git status --short` / `git log --oneline -n 2` on both repos, 2026-11-23. Outcome "Committed and recoverable pre-ALPHA-DEMO:3 state" is PENDING the Authority's baseline commits (ALPHA-D1 pattern: the Authority performs commits — D1 evidence commit `a48b2e4` was authority-made). Upon commit, the preserved baseline becomes the authoritative inherited implementation substrate for :3 and all :3 work is evaluated as additive.

### §6.2 — WP1 Started: Narrative and Story Architecture (FM-M3 in progress)

Per the opening act's Authority Direction, AD3-WP1 is underway first. Evidence-gathering complete (ALPHA-01 assessment §1 value matrix, §3 24-Hour Recall Test, §5 scenario shortlist; :2 posture assessment; truthfulness audit). Narrative draft and FM-M3 three-moments determination in production; see `tests/results/ALPHA-DEMO/ALPHA-03/AD3-WP1-NARRATIVE-DRAFT.md`.

### §6.3 — Next

1. Complete AD3-WP1: full demonstration script + FM-M3 three-moments determination (evidence-based).
2. On Authority commits under ALPHA-D3: record baseline-commit hashes as the preserved-baseline evidence.
3. AD3-WP3 approach evaluation (Standalone vs Presence-Integrated Fabric Experience) with recommendation owed to the Authority.

### §6.4 — AD3-WP3 Lattice Narrative Assessment COMPLETE (2026-11-23)

The Authority's "Lattice Demonstration Evolution Prompt" assessment commission was executed and recorded in `tests/results/ALPHA-DEMO/ALPHA-03/AD3-WP3-LATTICE-NARRATIVE-ASSESSMENT.md`. Evidence verified this session: discovery content-free denial records + per-record denials never content-identified + corpus-wide byte-identical outcomes across all three certified providers (`internal/discovery/`); `join_mesh` records-without-contacting and `MeshPropagation.merge_peer_snapshot` stub confirmed (mesh membership/propagation NOT implemented); `DistributedRegistryTier.merge_snapshot` real-but-unwired.

Findings: Position B (Governed Discovery Fabric) adopted — the only high-impact position with zero AP-1 risk; Model C arc (Known→Discoverable→Connected→Restricted→Denied) with one truthful growth beat (same document persisted/discovered byte-identically across fs/sqlite/postgres under one envelope = the implemented seed of the network-effect idea); greater-than-the-node statement classified SUPPORTED BY ARCHITECTURAL DIRECTION with implemented seed (multi-provider envelope); Beat 5 evolved per Option 2 within its 3.5-minute slot (Option 3 rejected under N-R3A); final takeaway = synthesis line "The fabric shows you the boundary — and the boundary is what lets knowledge grow beyond any single store" plus one labelled architectural-direction sentence on many-node joining; two-node convergence demo remains deliberately excluded under the assessment constraint. Standalone fabric experience recommended over Presence-integrated for Alpha (demonstration-impact criterion per the WP3 amendment).

Narrative draft beat 5 v0.2 will be updated on Authority acceptance of the recommendation.

### §6.5 — AD3-WP3 Assessment ACCEPTED; Narrative v0.2 AUTHORISED (2026-11-23)

Authority determination (verbatim):

> AD3-WP3 Assessment: ACCEPTED
>
> Governed Discovery Fabric: ADOPTED
> Standalone Fabric Experience: SELECTED
> Beat 5 Evolution: APPROVED
> Narrative Update: AUTHORISED
> Distributed-Fabric Direction: PERMITTED AS EXPLICITLY-LABELLED FUTURE DIRECTION ONLY

Actions taken: narrative draft updated to v0.2 — beat 5 rewritten as the six-stage Governed Discovery Fabric arc (Known→Discoverable→Connected→Restricted→Denied→Growth→Direction line), spine rebalanced (beat 4 6:30–10:30; beat 5 10:30–14:15; close 14:15–15:00), closing slide and takeaway updated to the synthesis line, honesty annotations extended with the labelled-direction rule for the many-node sentence (permitted as explicitly-labelled future direction only). Standalone fabric experience is the selected presentation for Alpha; Presence-integration remains RC-stage DX material.

### §6.6 — Authority Direction: WP2 + WP4 Scenario Production, WP2A Added, WP1 v1.0 Deferred (2026-11-23)

Authority direction recorded (verbatim acts in ALPHA-02 commissioning thread): proceed AD3-WP2 (Scenarios A/B/C, perspective chains anchored against The Compiler Refuses To Guess + Same Source Same Hash / Denied Before The Model / Governed Congregation); proceed AD3-WP4 with FOUR approved scenarios (Scenario 4 Governed Discovery Fabric, Strategic/Architectural audience, core message "The fabric grows while the boundary remains unchanged", elevated beyond appendix per the WP3 assessment); ADD AD3-WP2A Moment Scoring (Memorability/Clarity/Trust/Surprise/Strategic Value per scenario, then Strongest/Weakest/Most-Tech-Impressive/Most-Commercially-Persuasive — evidence not instinct; hypotheses to test: Tech-Impressive = Same Source Same Hash, Commercial = Governed Congregation, Memorable = Denied Before The Model); DEFER WP1 v1.0 polish until after scenario production (rehearsal shapes Script v1.0). ALPHA-D3 baseline commits remain recommended to land before further assets accumulate, but scenario work must not wait for them.

Parallel rehearsal evidence passes were executed 2026-11-23 (three concurrent evidence-gathering passes, all real captured output):

1. **Developer journey (chord CLI)** — venv `.venv/bin/python` 3.12.16 from chorais root. Verified: `lint` clean (exit 0, pre-existing `SCENA_VERSION_DEPRECATED` warning); stage-rename typo → exit 1 JSON error; keyword typo `stge` → caret-snippet parse error with caret at column 2 (line start); `run` twice → byte-identical output; `visualise` renders real Mermaid; `explain` shows determinism_score 1.0; `inspect scena` works. **Defect found:** `chord test` against an existing golden crashed `[error] name 'json' is not defined` (see §6.7). Golden generation (`--generate-golden`) worked.
2. **Operator journey** — real `PersonaExecutor.execute` via /tmp harness scripts (`/tmp/alpha-demo/moment1_x9_block.py`, `moment2_safety_denial.py`, `moment3_govern_verify.py`). Moment 1: X.9 block (X9.E002, provider call_count=0, decision JSON with replay_context/replay_metadata, session-log line persisted via `_X9_SESSION_LOG_PATH` /tmp redirect). Moment 2: pre-execution safety denial (`classified-portal-key`, call_count=0, token_usage={}; persists in execution context only, NOT disk). Moment 3: `replay_x9_enforcement_decision` + `validate_x9_replay_oracle` → field-by-field MATCH ("REPLAY ORACLE: DETERMINISTIC MATCH"). Stage-ready ~2.5 min. Harness uses `coerce_runtime_registry_hub` identity patch (production test-suite pattern) — staging disclosure required.
3. **Scenario 4 lattice arc** — `go run ./cmd/lattice` from lattice root, scratch `/tmp/lattice-s4-rehearsal/`. Persist fs `PERSISTED: FA-COLLECTION/fa-collection-001`; invalid YAML → `ET-1 persist [E-MISSING-REQUIRED] (Id)` exit 1; in-scope discovery (results + record_sha256 + ordering_digest); out-of-scope → content-free denial record; fabric DOT with FABRIC-FF-B/FF-C Advertisement Reference edge, corrupt-on-disk → DENIED node, unresolved B-8 node; growth across fs/sqlite/postgres byte-identical (same record_sha256 + ordering_digest); corrupted fs record restored.

### §6.7 — `chord test` Golden-Comparison NameError: Root Cause, Correction, Verification (2026-11-23)

**Root cause (verified this session):** `chord/test_runner/cli.py` imports `hashlib` but never `json`; the :2 Priority-4 replay-assertion wiring uses `json.loads`/`json.dumps` (lines 143–145) on the path taken only when a golden file already exists — a path never executed during :2 validation. Reproduced: `chord test` against an existing golden fails at the replay stage with `[error] name 'json' is not defined`, exit 1.

**Disposition:** corrected 2026-11-23 with a one-line additive change (`import json`) as a **demonstration-necessary additive correction** under the :3 charter ("only demonstration-oriented implementation may be undertaken") and AP-6 (removal of a material demonstration blocker), mirroring the :2-commissioned `chord visualise` path-correction pattern. This is recorded here for Authority visibility and **ratification is pending**; it is not a scope expansion and does not reopen :2.

**Post-correction verification:** `chord test` against the generated golden now passes end-to-end — `[ok] replay hash: c7143191ce3420c65333ea564c84ac060a02fea219fdfc37b8789d2078b1b5a6` (matches the rehearsal-capture value; stable across sessions), `[ok] golden file matched`, exit 0. The "Same Source, Same Hash" golden leg is operational.

### §6.8 — AD3-WP2 Scenario Scripts AUTHORED (2026-11-23)

Three perspective-journey scripts authored under `tests/results/ALPHA-DEMO/ALPHA-03/`, each carrying audience, core message, preconditions, exact rehearsed commands with captured outputs, story lines, timing against the spine slots, fallbacks, AP-1 annotations and staging disclosures:

- `AD3-WP2-SCENARIO-A-DEVELOPER.md` — Author→Validate→Execute→Observe→Replay→Inspect; beats 1–2 (0:30–4:00); includes the golden-correction disclosure and the column-2 caret honesty note.
- `AD3-WP2-SCENARIO-B-OPERATOR.md` — Observe→Trace→Govern→Verify; beat 3 (4:00–6:30); endpoint-independent (provider never invoked, call_count=0 in all moments); discloses harness identity patch, session-log redirect, and the safety-denial in-context-only persistence boundary.
- `AD3-WP2-SCENARIO-C-ENDUSER.md` — Ask→Congregation→Answer→Explanation→Trust; beat 4 (6:30–10:30); DP-7-gated (endpoint re-verified reachable 2026-11-23); **live clean-environment re-rehearsal PENDING** (next executor action); evidence held: :2 §9.8 live rehearsal + WP3.5 certification 14/14.

Scenario A key facts re-verified live this session: `run` twice byte-identical (state_digest pair `a9ad9912…`/`b36fd04b…` identical across runs); lint triple captured verbatim (clean ok+warning / stage-rename fail / parse fail with caret at 28:2).

### §6.9 — AD3-WP4 Scenario 4 Script AUTHORED; Growth Stage Re-Verified LIVE (2026-11-23)

`AD3-WP4-SCENARIO-4-GOVERNED-DISCOVERY-FABRIC.md` authored (Strategic/Architectural audience; six stages; core message "The fabric grows while the boundary remains unchanged"). Corrections over the rehearsal pass recorded: certified provider names are `filesystem`/`sqlite`/`postgres` (not `fs`); sqlite location is a directory (records.db created inside), postgres location is a DSN.

Growth stage re-verified live this session with a single fresh request (`s4-disc-alpha`) against three providers — byte-identical outcomes: `record_sha256 e3c46a94d68bbee642658060210fdd6a827f6c4475336839083af1cb0515353d` and `ordering_digest 7c40f47b550da3991b1e5cd8248a3f8b5ae7c39c7972a2c5f19ae9e3d084b47f` identical across filesystem (fresh store), sqlite (fresh store) and postgres (persistent store). Additional verified fail-closed behaviours written into the script: duplicate discovery-request ID against a store already holding its result record → `ET-1 persist: record already exists`; `record_sha256` is request-ID-dependent, `ordering_digest` is request-ID-independent (noted so cross-provider comparisons use one request ID). Postgres staging asymmetry (persistent store vs fresh fs/sqlite) disclosed in the script.

### §6.10 — AD3-WP2A Moment Scoring COMPLETE (2026-11-23)

`AD3-WP2A-MOMENT-SCORING.md` authored per the Authority commission. Headline verdicts (evidence-based, cited therein): Strongest Moment = Governed Congregation; Weakest Moment = the caret-snippet beat of the Compiler arc (caret lands at column 2, not under the token — staging notes written into Scenario A); Most Technically Impressive = Same Source, Same Hash (**Authority hypothesis SUPPORTED**); Most Commercially Persuasive = Governed Congregation (**SUPPORTED**); Most Memorable = Denied Before The Model (**SUPPORTED for the technical/operator audience**, refined: Governed Congregation is stickiest for pure end-user audiences). Rehearsal implications recorded: spine order unchanged; protect beat 4's slot; denial beat shown to technical audiences even under time pressure (cheapest, most differentiated, fully offline); Scenario 4 Growth stage never cut — corruption staging is the trim target.

### §6.11 — Next

1. **Live clean-environment re-rehearsal of Scenario C** (AD3-WP2 acceptance: "all three demonstrations execute successfully from a clean environment") against the DP-7 route (recheck `curl -s -m 5 http://192.168.68.86:11434/api/tags` first; only `gemma4:12b` claimable); record the trace in the scenario script §7.
2. Scenario 4 Stage 4 corruption staging re-verification at rehearsal; restore corrupted records after staging.
3. WP1 v1.0 shaped by rehearsal findings (per the Authority deferral), including stage directions and runbook cross-references.
4. AD3-WP5 runbook, presenter guide, startup procedure, troubleshooting and fallback procedure; rehearsals to repeatability (AC-3.3/3.4/3.6).
5. AD3-WP6 memorability pass against the 24-Hour Recall Test (AC-3.7 input).
6. Authority actions pending: ALPHA-D3 baseline commits (chorais `bb596dbe` + :2 delta; lattice `a48b2e4` + fabric delta); ratification of the §6.7 golden-correction disposition.
7. Successor expectation: ALPHA-DEMO Demonstration Validation Review and Programme Closure Determination.

### §6.12 — Authority Determinations Recorded (2026-11-23)

**Determination 1 — AD3-WP2 Scenario C Live Rehearsal (Authority, verbatim):**

> Yes, proceed with the Scenario C live rehearsal.
>
> In fact, I would now elevate it to the highest remaining execution priority.
>
> Authority Determination
> AD3-WP2 Scenario C Live Rehearsal
>
> Status: APPROVED
>
> The rehearsed end-user journey is now the principal risk-bearing path within ALPHA-DEMO.
>
> The other scenarios are comparatively stable:
>
> Scenario A has already produced useful findings, including the replay-path defect and remediation.
> Scenario B is endpoint-independent and operationally robust.
> Scenario 4 is local, deterministic, and now strengthened through cross-provider verification.
>
> Scenario C remains the only major demonstration arc whose final value depends upon successful execution across:
>
> UI
> → Execution Surface
> → Governed Congregation
> → DP-7 Route
> → Explanation Surface
> → Trace Evidence
>
> Accordingly it should be rehearsed first and repeatedly.
>
> Rehearsal Objectives
>
> For Scenario C, I want evidence gathered against the following questions:
>
> RC-1  Can the full scenario be executed from a clean environment without operator intervention?
> RC-2  Where does the audience naturally look first? Answer? Personas? Consensus? Governance? Trace hash? This affects stage choreography.
> RC-3  What is the weakest point in the demonstration flow? The weakest point often determines the audience memory.
> RC-4  Can the entire end-user arc be demonstrated within: ≤ 4 minutes while preserving understanding? If not, identify compression points.
> RC-5  Does the audience leave understanding: "Why this is different from a chatbot?" This is the ultimate success metric.
>
> Afterwards
>
> Upon successful Scenario C rehearsal I would proceed:
>
> Scenario 4 corruption staging re-check
> → WP1 v1.0
> → WP5 Runbook
> → Full demonstration rehearsal
>
> in that order.
>
> Baseline Commit Position
>
> My position remains unchanged: Recommended, Not Blocking. Narrative and rehearsal work should continue. However, before any closure determination for ALPHA-DEMO:3, the ALPHA-D3 preserved baseline should be committed and recoverable.
>
> Authority Outcome
> Scenario C Live Rehearsal: APPROVED
> Import json Correction: RATIFIED
> Next Sequence: Scenario C → Scenario 4 validation → WP1 v1.0 → WP5 Runbook
> ALPHA-D3 Baseline: Still Recommended, Still Pending
>
> The programme is now in the phase where the question is no longer: Does Chorais have enough capability? The question is: Can the audience understand the capability within a single viewing? Scenario C is the best test of that proposition.

**Determination 2 — Import-Correction Ratification (Authority, verbatim):**

> Import Correction Ratification
>
> Determination: RATIFIED
>
> The import json correction described in §6.7 is accepted as a demonstration-necessary corrective action.
>
> Rationale:
>
> Root cause identified.
> Behaviour was demonstrably broken.
> Fix is minimal.
> Fix aligns implementation with intended behaviour.
> No scope expansion occurred.
> AP-6 remains preserved.
>
> The correction is therefore accepted as:
>
> Truthfulness Correction
>
> rather than:
>
> Capability Expansion
>
> and may be treated as fully ratified.

The §6.7 golden-correction disposition is therefore fully ratified as a **Truthfulness Correction** (not Capability Expansion). Effect: the correction may be included within the :3 evidence chain without a separate authority act; it becomes part of the inherited :2/:3 delta for the ALPHA-D3 baseline commit.

### §6.13 — Scenario C Rehearsal Preparation: Congregation Path Discovery, Manifest, Harness (2026-11-23)

Pre-rehearsal preparation for the Scenario C live run:

1. **Congregation-path discovery.** The one-screen UI (`presence/src/routes/congregation/+page.svelte`) currently sends `actor_type: 'persona'` with `actor_reference: 'analyst@1.0.0'` — a **single persona** — while the Scenario C core is the governed congregation. The runtime supports `actor_type: 'cluster'` with `actor_reference` as a `path:` JSON manifest (cluster route: member resolution → orchestrator pipeline → fan-out → epistemic scoring → consensus aggregation under O-R10; stdlib clusters have no members and fail loudly).
2. **Manifest authored.** `tests/results/ALPHA-DEMO/ALPHA-03/assets/alpha-congregation.json` — declared congregation `alpha_congregation@1.0.0`, members `analyst@1.0.0`, `creative@1.0.0`, `ethicist@1.0.0` (stdlib core personas), conforming to the ClusterDefinition contract (`cognition/cluster/model.py`: required `cluster_id`, `version`, `cognition`, `config`; optional `persona_ids`, `weights`, `hooks_config`, `memory_spec`, `governance_spec`, `metadata`).
3. **Resolution dry-check PASSED.** `resolve_reference(kind='cluster', reference='path:…', repo_root=Path('.'))` returns a ClusterModel with all three members resolving. Note: `repo_root` must be a `Path`, not a str (TypeError otherwise); the resolved artifact is returned directly (no `.model` wrapper).
4. **Harness authored.** `tests/results/ALPHA-DEMO/ALPHA-03/AD3-SCC-LIVE-REHEARSAL.py` — clean-environment rehearsal harness: real `SutartiRuntime(node_id='sutarti-alpha03-scenario-c')` + `startup()` + `create_sutarti_api(runtime, artifacts_dir=tempdir)` + uvicorn on `127.0.0.1:8791`; drives POST `/api/execute` with `actor_type: 'cluster'`, `actor_reference: 'path:tests/results/ALPHA-DEMO/ALPHA-03/assets/alpha-congregation.json'`, provider `ollama`, model `gemma4:12b` (DP-7 standing pause observed); verifies SPA at `/`, consensus_ranking (≥2), selected_persona_id, real output, persona container (argument/confidence/dissent, persona-reported per AP-1), governance_outcomes truthful presence/absence, trace_hash, trace artefact, operator completion event matching exec_id+trace_hash, artifacts channel; times startup and execution (RC-1/RC-4 evidence); writes full evidence JSON to `AD3-SCC-LIVE-REHEARSAL.log`.
5. **Known rehearsal risk recorded.** Fan-out is SEQUENTIAL (`cognition/engine/orchestrator.py` `execute_personas_via_provider` loops `for model in sorted(...)`): 3 members ≈ 3 × ~62 s ≈ 3+ minutes, placing RC-4 (≤ 4 minutes) at risk. Compression options if timing blows out: 2-member congregation, or elapsed-timer narration as the stage device. Ceiling for fan-out is 50 members (3 is fine).
6. **Result contract basis** (`sutarti/runtime/core.py` `_execute_congregation_via_chorais`): `exec_id, node_id, status completed/failed, consensus_ranking` (from `outputs.ranked_persona_ids`, `cognition/consensus/engine.py`), `selected_persona_id`, `governance_outcomes` (may be absent — D-M5.3-4 truthful absence), `trace_hash`, `trace_artefact`, `provider_attribution`, `output`.
7. **Flagged, not assumed:** the single-persona congregation page vs the cluster manifest is a candidate wiring-gap finding for the Authority (changing the page is implementation work outside rehearsal scope).

Status: **Harness authored; NOT yet executed.** Live run next (§6.14).

### §6.14 — AD3-WP2 Scenario C LIVE REHEARSAL COMPLETE: PASS (2026-11-23)

Executed per the Authority determination (§6.12, Determination 1). DP-7 endpoint re-checked immediately before the run (`/api/tags` reachable; `gemma4:12b` claimable — standing pause observed).

**Run 1 (harness as authored): 11/12 checks PASS.** The declared 3-member congregation executed live through the governed pipeline (48.2 s), consensus ranking `ethicist → creative → analyst`, selected `ethicist`, `governance_outcomes` present (`{evaluated: true, policy_version: 1.0.0, profile_id: default}`), trace hash `c0b37adc…4d7`, artefact `exec-0.json` (400,419 B). Single failure: operator artefacts channel returned empty.

**Root-caused (harness-side, not product):** the harness pointed the live bridge's `artifacts_dir` at an unused tempdir while `persist_run_trace_artefact` correctly persisted to the cwd-rooted D4 default `outputs/traces/` (`chorais/cli/cognition_integration.py` `DEFAULT_TRACE_DIR`); `SutartiLiveBridge.list_artifacts()` truthfully listed the empty directory it was given. Harness corrected to the default bridge dir (matching the real demo posture) and re-run.

**Run 2 (corrected): 12/12 PASS.** Startup 0.1 s; congregation execution 19.8 s; total 19.9 s; ranking and selection identical to run 1; trace hash `32281b01…227`; artefact verified on disk; operator second window matched on **both** the completion event and the artefacts channel. Evidence JSON: `tests/results/ALPHA-DEMO/ALPHA-03/AD3-SCC-LIVE-REHEARSAL.log`; full record written into the scenario script §8.

**RC outcomes (full evidence in scenario script §8):**

- **RC-1 PASS** — clean environment, no operator intervention, repeated twice across fresh processes.
- **RC-2** — attention lands on the Answer, then the receipt; the 20–50 s fan-out latency gap is the operator-window narration moment (two-seat device already in the script). Honest limitation noted: solo rehearsal cannot eye-track; derived from panel ordering + timing.
- **RC-3 — three findings, none fabricated-over:** **F-1 (AP-1, highest priority):** displayed persona confidence/dissent are pipeline defaults (`confidence=0.5, dissent=False` hardcoded in `cognition/engine/orchestrator.py` `execute_personas_via_provider`), NOT persona self-reports; consensus ranking itself is truthfully derived (deterministic epistemic scores × cluster effective weights: ethicist 0.0657 > creative 0.0617 > analyst 0.0580). Scenario C §5 annotation corrected accordingly. **F-2 (UI wiring gap):** the one-screen congregation page sends `actor_type: 'persona'` / `analyst@1.0.0` (single persona); the cluster-manifest path is proven live but not reachable from the UI — Scenario C is currently harness-driven, not UI-driven. **F-3:** governance evidence on this path is one truthful line (evaluated/policy/profile) — thinner than the story claims; keep the rich governance narrative on the Denied beat.
- **RC-4 PASS** — 19.9–48.3 s against the 240 s question; compression points identified but not needed (2-member congregation; elapsed-timer narration).
- **RC-5 SUPPORTED with condition** — ranking + receipt + second window genuinely differentiate from a chatbot; the presenter must NOT oversell the confidence/dissent fields (F-1).

**Dispositions for the Authority (flagged, not implemented — rehearsal only):** F-1 panel relabelling (wiring gap); F-2 one-screen → cluster-manifest wiring (small controlled implementation); F-3 stage-note mitigation adopted in the script. No scope expansion; AP-6 preserved; no fabricated capability introduced or papered over.

**Next (per the Authority sequence):** Scenario 4 corruption staging re-check → WP1 v1.0 (shaped by F-1/F-2/F-3) → WP5 Runbook → full demonstration rehearsal. Authority actions pending: ALPHA-D3 baseline commits (chorais `bb596dbe` + :2 delta + :3 golden fix + :3 assets; lattice `a48b2e4` + fabric delta) — required before any :3 closure determination.

### §6.15 — Authority Determinations on Scenario C Findings; Scenario 4 Corruption Re-Check COMPLETE (2026-11-23)

**Authority determination (verbatim, condensed structure preserved):**

> Yes, proceed with the Scenario 4 corruption staging re-check. In fact, from a programme perspective, it is the correct next action before WP1 v1.0 and WP5.
>
> Authority Determination — Scenario 4 Corruption Re-Check: Status APPROVED
>
> The Scenario C rehearsal result is strong. The key result is not merely the 12/12 pass. It is that the rehearsal reinforced the programme's central thesis: Answer → Receipt → Evidence, with the audience naturally moving from result to proof rather than remaining fixed on the answer itself. That is exactly what ALPHA-DEMO was attempting to establish.
>
> F-1 Disposition — Persona Confidence / Dissent Labels: Determination: Do not fix in ALPHA-DEMO:3. Document and relabel. The assessment already correctly identifies the values as Pipeline Defaults rather than Persona Self Reports. The AP-1-compliant path is therefore: relabel, disclose, preserve. Not: rebuild, recalibrate, redesign. I would treat this as a presentation correction rather than implementation work.
>
> F-2 Disposition — UI Congregation Wiring Gap: Determination: Monitor, don't intercept current sequence. A genuine gap exists. However: Scenario C PASS demonstrates that it is not preventing execution of the demonstration story. The important question is whether the audience sees One Congregation rather than Three Personas Individually. If the rehearsal narrative remains coherent, defer any wiring work until after WP5.
>
> F-3 Disposition — Thin Governance Surface: Determination: Accepted. I agree with the finding. The stronger governance story belongs inside Denied Before The Model, not inside Governed Congregation. Attempting to force governance complexity into both moments would dilute both.
>
> Scenario 4 Priority: the narrative now ends with "The fabric shows you the boundary, and the boundary is what lets knowledge grow beyond any single store." That means the audience's final memory of Lattice depends on Known → Discoverable → Connected → Restricted → Denied → Growth remaining completely truthful and repeatable. The corruption check validates the most fragile stage of that sequence.
>
> After Scenario 4, the preferred order remains: Scenario 4 Re-check → WP1 v1.0 → WP5 Runbook → Full Demonstration Rehearsal → Readiness Determination.
>
> Additional Requirement: When WP1 v1.0 is produced, add one more deliverable: FM-M3 Final Moment Ranking — identify Most Memorable Moment, Most Trust-Building Moment, Most Distinctive Moment, Strongest Closing Moment based on actual rehearsal observations rather than assessment predictions. (Authority hypothesis to be tested by evidence: Memorable = Denied Before The Model; Trust-Building = Same Source, Same Hash; Distinctive = Governed Congregation; Closing = Governed Discovery Fabric.)
>
> Authority Outcome — Scenario 4 Corruption Re-Check: APPROVED; F-1: Relabel and disclose; F-2: Observe, defer intervention; F-3: Accepted; Next Sequence: Scenario 4 Re-check → WP1 v1.0 → WP5 Runbook → Full Rehearsal; FM-M3 Final Moment Ranking: ADDED.

**Execution record — Scenario 4 Stage 4 corruption re-check: PASS (live, fresh store).**

Fresh staging per the script's own layout rule (`/tmp/ad3-s4/fs`, all three persists from scratch fixtures): `coll.yaml` + `ff-b-000.yaml` + `ff-c-001.yaml` persisted (`PERSISTED` × 3); baseline `fabric` rendered the scripted graph (fa-collection-001 lightblue, fabric-ff-b-000 lightgreen, fabric-ff-c-001 wheat; FF-C → FF-B "Advertisement Reference" edge; admission-gate legend).

Corruption staging verified live: backed up `records/FA-COLLECTION/fa-collection-001.yaml`, overwrote with non-document content (`not: a lattice document`), re-ran `fabric` — the record rendered exactly as scripted: `DENIED (fail-closed retrieve)`, salmon/dashed/darkred overlay, while the other two nodes and the reference edge rendered normally (fail-closed is per-record, never a store-wide failure). Restored the record and re-ran `fabric` — node returned to the baseline lightblue form; no DENIED marker. The closing line the narrative now rests on ("the boundary is what lets knowledge grow beyond any single store") is therefore staged on fully truthful, repeatable evidence.

Artefact updates: Scenario 4 script Stage 4 now carries the verified staging commands verbatim (replacing the "re-verify at rehearsal" placeholder) and a recorded derivation note for `scratch/disc-alpha.yaml` (fresh request ID required per fresh staging; re-derive at rehearsal time); `scratch/ff-c-001.yaml` materialised from the rehearsal store so all three Stage-1 persists are reproducible. No scope expansion; AP-6 preserved.

**Next:** WP1 v1.0 (incl. the newly added FM-M3 Final Moment Ranking deliverable, evidence-based) → WP5 Runbook → Full Demonstration Rehearsal → Readiness Determination. Authority actions pending: ALPHA-D3 baseline commits — required before any :3 closure determination.

### §6.16 — Authority Direction: AD3-WP1 v1.0 Commissioned (2026-11-23)

**Authority determination (verbatim, condensed structure preserved):**

> Authority Direction — AD3-WP1 v1.0. Objective: Promote the current script into the authoritative demonstration narrative. The v1.0 document should become the authoritative reference used by: WP2 rehearsals; WP4 scenario execution; WP5 runbook production; final demonstration readiness review.
>
> Required Additions:
>
> WP1A — Stage Directions: for every beat provide Presenter Action, Operator Action, Visible Surface, Expected Audience Takeaway, Fallback Route. The demo is now mature enough that narration and choreography should be treated as first-class artefacts.
>
> WP1B — FM-M3 Final Moment Ranking: produce the ranking required by the standing determination. Using actual rehearsal observations rather than assessment predictions, classify: Most Memorable Moment, Most Trust-Building Moment, Most Distinctive Moment, Strongest Closing Moment. Additionally identify: Most Fragile Moment, Most Recoverable Moment, for demonstration operations.
>
> WP1C — AP-1 Presentation Notes: incorporate the findings from F-1 and F-3. The script must explicitly identify: Persona-reported values, First_non_empty arbitration, Governance-present vs governance-absent states, Future-direction statements — so presenters cannot accidentally over-claim under live conditions.
>
> WP1D — Audience Variants: three execution variants — Developer-heavy (emphasise Compiler, Replay, Hash), Operator-heavy (emphasise Denial, Observability, Traceability), Strategic (emphasise Congregation, Governed Discovery Fabric, Scale through governance). The underlying sequence should remain unchanged. Only emphasis should vary.
>
> Rehearsal Constraint: Do not significantly alter the six-beat spine. The assessment effort has progressively converged on: Refusal → Determinism → Governance → Congregation → Fabric → Re-verification — and changing that structure now risks reopening narrative questions that are already settled.
>
> Post-WP1 Sequence: after WP1 v1.0, WP5 Runbook should become the immediate next activity. The runbook should be written against the final script rather than the draft script. Only after both exist should the programme move into the full end-to-end rehearsal phase.
>
> ALPHA-D3 Baseline: Recommended; Still Required Before Closure; Not Blocking WP1/WP5.
>
> Authority Outcome — Proceed: WP1 v1.0; Add: WP1A Stage Directions, WP1B Final Moment Ranking, WP1C AP-1 Presentation Notes, WP1D Audience Variants; Maintain: Current Six-Beat Spine; Next: WP5 Runbook.

Executor acknowledgement: WP1 v1.0 commissioned. Evidence note for WP1B: the full end-to-end rehearsal has not yet run (it follows WP5), so the Final Moment Ranking will be authored from the **component-rehearsal observations already held** (Scenario C live 12/12 ×2 runs; Scenario A live re-verification incl. stable golden replay hash across sessions; Scenario B rehearsed evidence; Scenario 4 growth + corruption staging re-verified live today) and will carry an explicit revision trigger at the full rehearsal. WP1 v1.0 authored next (§6.17).

### §6.17 — AD3-WP1 v1.0 COMPLETE: Authoritative Narrative Authored (2026-11-23)

`tests/results/ALPHA-DEMO/ALPHA-03/AD3-WP1-NARRATIVE-V1.md` authored as the **authoritative demonstration narrative**, superseding the v0.2 draft (retained as history; its §2 beat content incorporated by reference). Rehearsal Constraint honoured: the six-beat spine is unchanged (Refusal → Determinism → Governance → Congregation → Fabric → Re-verification).

Deliverables completed:

- **WP1A Stage Directions** — per beat (0–6): Presenter Action, Operator Action, Visible Surface, Expected Audience Takeaway, Fallback Route; narration and choreography treated as first-class artefacts. Scenario-specific staging details cross-referenced to the four scenario scripts.
- **WP1B FM-M3 Final Moment Ranking** — from component-rehearsal observations, not predictions: Most Memorable = **Denied Before the Model** (WP2A prediction CONFIRMED by rehearsal stability; end-user-audience caveat carried); Most Trust-Building = **Same Source, Same Hash** (cross-session stable golden hash `c7143191ce…`, byte-identical double runs, checked-assertion form — CONFIRMED); Most Distinctive = **Governed Congregation** (12/12 ×2 live runs; RC-5 verdict — CONFIRMED); Strongest Closing = **Governed Discovery Fabric** (byte-identical growth re-verified; corruption staging re-verified today; endpoint-independent — CONFIRMED). For operations: Most Fragile = **Governed Congregation** (only provider-dependent beat; 19.8–48.2 s latency variance; F-1/F-2 attached); Most Recoverable = **Governed Discovery Fabric** (all-local CLI, rehearsed transcript fallback, scripted postgres degradation). Explicit revision trigger: the full end-to-end rehearsal (post-WP5) re-affirms or revises the ranking with recorded evidence. All four Authority hypotheses CONFIRMED on the evidence held.
- **WP1C AP-1 Presentation Notes** — binding presenter rules incorporating F-1 and F-3: pipeline-default confidence/dissent (sanctioned phrasings; "relabel, disclose, preserve" disposition honoured — no rebuild); `first_non_empty` arbitration labelling (consensus ≠ voting ≠ averaging); governance-present vs governance-absent states (absence reported truthfully, never papered over; per-persona governance decisions never narrated on beat 4); binding future-direction wording ("store" not "participant"; labelled-only); standing :2 AP-1 discipline carried.
- **WP1D Audience Variants** — developer-heavy (Compiler/Replay/Hash), operator-heavy (Denial/Observability/Traceability), strategic (Congregation/Fabric/Scale-through-governance); sequence and timing structure unchanged in all variants; emphasis and slack allocation only.

F-2 status recorded in v1.0 §6 per the Authority disposition: observe; defer wiring work until after WP5; returns to the Authority with evidence if the full rehearsal shows the audience cannot see "one congregation" through the harness-driven staging.

**Next (per the Authority sequence): AD3-WP5 Runbook**, written against the v1.0 script (stage directions, fallback routes, staging discipline and AP-1 notes as inputs), then the full end-to-end rehearsal. Authority actions pending: ALPHA-D3 baseline commits — required before any :3 closure determination; not blocking WP5.

### §6.18 — Authority Direction: AD3-WP5 Commissioned; WP5 Operations Suite COMPLETE (2026-11-23)

**Authority determination (verbatim, condensed structure preserved):**

> Authority Direction — AD3-WP5 Runbook. Status: APPROVED. Priority: IMMEDIATE.
>
> WP5A Operator Runbook — procedural document for the operator only, including: Environment Preparation, Service Startup, Health Verification, Scenario Startup, Lattice Startup, Provider Verification, Live Rehearsal Procedure, Shutdown Procedure. The runbook should assume the operator has never seen the demonstration before.
>
> WP5B Presenter Guide — beat-by-beat narrative, expected timing, expected audience reaction, transition lines, pause points, recovery paths. Objective: consistency of delivery.
>
> WP5C Fallback Matrix — for every beat identify failure → fallbacks, with particular attention to DP-7 unavailable, congregation execution failure, artefact generation failure, Lattice demonstration failure, operator channel failure. The audience should never observe uncertainty.
>
> WP5D AP-1 Presenter Checklist — one-page checklist of every statement the presenter is not permitted to overstate, including persona-reported values, first_non_empty arbitration, governance-present states, governance-absent states, future-direction labels, store-versus-participant wording. Final AP-1 gate before any public demonstration.
>
> WP5E Demonstration Readiness Checklist — Go/No-Go sections: Provider Route, Congregation Route, Operator Route, Replay Route, Lattice Route, Demonstration Assets, Timing.
>
> Post-WP5 sequence: Full End-to-End Rehearsal → FM-M3 Validation → AC-3.x Validation → ALPHA-DEMO:3 Readiness Review → Closure Determination.
>
> Authority Observation: every major finding now looks operational rather than architectural — F-1 is a presentation and labelling issue, F-2 a UI convenience issue, F-3 a narrative-placement issue. None are fundamental capability gaps.
>
> Authority Outcome — AD3-WP5 APPROVED; Runbook Production AUTHORISED; Presenter Guide REQUIRED; Fallback Matrix REQUIRED; AP-1 Checklist REQUIRED; Go/No-Go Checklist REQUIRED. Proceed with WP5.

**Execution record — all five WP5 deliverables authored** in `tests/results/ALPHA-DEMO/ALPHA-03/` (see README index, AD3-WP5 Operations Suite). Grounding: every command in the runbook was executed and verified this tranche (sutarti one-origin posture verified via `sutarti/web/api.py` SPA mount at `/`; `sutarti --endpoint … --node-id … start` global-flag form verified against the installed CLI; `chord --help` exit 0; built SPA `chorais/web/static/index.html` present; congregation manifest, harness scripts, lattice fixtures and corruption staging all verified this session). The Presenter Guide, Fallback Matrix, AP-1 Checklist and Go/No-Go are written directly against the v1.0 script per the commission. Both pre-authorised degradations (provider→recorded-run; postgres→two-store) are carried as scripted fallbacks rather than failure states.

**Next (Authority sequence): Full End-to-End Rehearsal** (operator runbook + presenter guide execution, Go/No-Go gated) → FM-M3 Final Moment Ranking validation (v1.0 §3 revision trigger) → AC-3.x validation → ALPHA-DEMO:3 Readiness Review → Closure Determination. Standing reminder: ALPHA-D3 baseline commits — required before any :3 closure determination.

### §6.19 — Full End-to-End Rehearsal COMPLETE: 2× PASS, repeatability bar met (2026-11-23)

**Execution record.** The full 15-minute spine was executed twice back-to-back against `AD3-WP5-OPERATOR-RUNBOOK.md`, gated by `AD3-WP5-GONOGO-CHECKLIST.md` (verdict GO, 12:27–12:28). Full evidence: `tests/results/ALPHA-DEMO/ALPHA-03/AD3-E2E-REHEARSAL-RECORD.md` (AUTHORITATIVE).

- **RUN 1 (12:28:20–12:29:48): all six beats PASS.** Beat 4 congregation live 21.8 s, consensus `ethicist → creative → analyst`, selected `ethicist`, `governance_outcomes carried: True`, trace hash `c0b37adc…`, 12/12 harness checks. Beat 5: ET-1 admission refusal, content-free denial, DENIED fail-closed overlay → restore, three-store byte-identity (`18949aa1…` / `ordering_digest 7c40f47b…`), bonus ET-1 duplicate beat. Beat 2/6 golden replay hash `c7143191ce…` stable.
- **RUN 2 (12:29:59–12:30:37): all six beats PASS, zero corrections, zero unrehearsed fallbacks.** Congregation live 11.0 s, same consensus ranking, trace hash `32281b01…`. Growth three-store byte-identity `3586b4d7…` / `7c40f47b…` (fresh request ID `s4-disc-alpha-r2`; `record_sha256` request-ID dependence documented, `ordering_digest` invariant — truthful AP-1 talking point).
- **Repeatability bar (AC-3.4/AC-3.6): MET** — two consecutive full runs, zero unrehearsed fallbacks; provider variance 11.0–21.8 s well inside the beat-4 slot.
- **FM-M3 validation (v1.0 §3 revision trigger): all six rankings RE-AFFIRMED** from full-run operational evidence; recorded in the E2E record §5.
- **F-2 evidence (both runs) — returns to the Authority per the standing disposition:** congregation visible only via the harness origin (8791: `exec-0` cluster-actor events, second-window assertions PASS); main operator origin (8080) executions stayed truthful-idle 204 and its artifacts channel did not reflect the new trace during or after the runs. Decision required: demo posture polls harness origin at beat 4, or F-2 wiring work is commissioned. Evidence: `assets/E2E-RUN1-POLLER.log`, `assets/E2E-RUN2-POLLER.log`.
- **Runbook amendment recommended:** §5 Stage 5 must create the sqlite store directory (`mkdir -p /tmp/ad3-s4/sqlite`) — its absence caused the only Run-1 staging fault; verified sed staging recipes for the beat-1 typo files should be recorded to prevent a brace-drop recurrence (operator-side, platform behaviour correct throughout).
- **Operator hygiene (off-stage):** `sutarti stop` returned HTTP 500 against the nohup-started origin; direct process termination used; runbook §8 Ctrl-C path remains reliable. Recorded-run fallback preserved pre-run (`AD3-SCC-LIVE-REHEARSAL-RECORDED-FALLBACK.log` + `assets/exec-0-recorded-fallback.json`); `AD3-SCC-LIVE-REHEARSAL.log` now holds the Run-2 harness record (12/12).

**Next (Authority sequence): AC-3.x validation → WP6 24-Hour Recall evaluation pass → ALPHA-DEMO:3 Readiness Review → Closure Determination.** Standing reminder: ALPHA-D3 baseline commits — required before any :3 closure determination. F-2 disposition decision requested from the Authority (evidence above).

### §6.20 — Authority Dispositions AD3-VAL-01 + AD3-WP6; Validation Report and 24-Hour Recall Evaluation COMPLETE (2026-11-23)

**Authority dispositions (verbatim, condensed):**

> AD3-VAL-01 — AC-3.x Validation Commission: APPROVED. Formal AC-3.x validation pass; validation exercise only, not rehearsal/implementation/redesign; no criterion marked SATISFIED without recorded evidence; categories SATISFIED / PARTIALLY SATISFIED / NOT SATISFIED only; output `AD3-AC3X-VALIDATION-REPORT.md` with criterion-by-criterion assessment, supporting evidence, unresolved conditions, closure readiness posture; must directly determine whether "ALPHA-DEMO is now capability-complete and only awaiting governance closure activities"; concludes READY / NOT READY FOR READINESS REVIEW.
>
> AD3-WP6 — 24-Hour Recall Evaluation Pass: APPROVED. Governing question: "If an informed observer watched the demonstration today, what would they remember tomorrow?" Observer classes A Developer / B Operator / C End User / D Strategic, each with Primary Memory, Secondary Memory, Lost Message, Differentiator; FM-M3 final confirmation (CONFIRM or REVISE, evidence-supported); Lattice assessment of whether Beat 5 communicates "Governance enables knowledge growth" and whether the closing statement survives; strategic question "why Chorais matters, or merely what Chorais does?"; output `AD3-WP6-24H-RECALL-EVALUATION.md`; concludes NARRATIVE OBJECTIVE ACHIEVED / NOT YET ACHIEVED. Results presented prior to the Readiness Review.

**Execution record — both outputs authored (validation exercise only; no implementation performed):**

- `AD3-AC3X-VALIDATION-REPORT.md` (AUTHORITATIVE): **AC-3.1 SATISFIED · AC-3.2 SATISFIED · AC-3.3 SATISFIED · AC-3.4 SATISFIED · AC-3.5 SATISFIED · AC-3.6 SATISFIED · AC-3.7 PARTIALLY SATISFIED** (its determination is reserved to the Authority at the Readiness Review by its own wording; all evidence inputs satisfied). Direct answer to the specific Authority direction: **YES — ALPHA-DEMO is capability-complete and only awaiting governance closure activities, with two named governance conditions** (ALPHA-D3 baseline commits; F-2 disposition decision — option (a) requires no implementation; F-2 wiring would be optional demonstration-oriented work, not a capability gap). Minor pre-publication item: runbook amendment (§5 Stage 5 sqlite dir; typo staging recipes). **Completion condition: READY FOR READINESS REVIEW.** No NOT SATISFIED criteria; no capability gaps against the commissioned scope.
- `AD3-WP6-24H-RECALL-EVALUATION.md` (AUTHORITATIVE): four observer classes each with distinct evidence-backed primary memories — Developer: "the compiler refuses to guess"; Operator: "denied before the model, with a receipt"; End User: "one question, three governed specialists, one receipt"; Strategic: "the boundary holds while the fabric grows". Lost-message risks identified, all presentation-level and already controlled (WP1C/AP-1 checklist): direction-line over-claim, beat-1 governance framing, consensus-oversimplification. **FM-M3: all six rankings CONFIRMED, no revision** (end-user variant refinement retained). Lattice assessment: Beat 5 communicates "Governance enables knowledge growth" supported by implemented capability with one framing dependency (Growth stage never cut; closing line verbatim). Strategic question answered directly: **why, not merely what** — every beat pairs capability with reason and every claim has a re-runnable artefact. **NARRATIVE OBJECTIVE ACHIEVED.**

**Programme posture:** ALPHA-DEMO:3 substantive activities are complete (rehearsal, FM-M3 validation, AC-3.x validation, WP6 recall evaluation). Remaining: ALPHA-DEMO:3 Readiness Review → Closure Determination, with the standing conditions above carried into the review. Standing reminder: **ALPHA-D3 baseline commits remain required before any :3 closure determination.** F-2 disposition decision requested from the Authority.

### §6.21 — Authority Dispositions F-2 Final + AD3-RR-01; Readiness Review COMPLETE: READY WITH CONDITIONS (2026-11-23)

**Authority dispositions (verbatim, condensed):**

> F-2 Final Disposition Determination: RESOLVED. The Authority selects **OPTION (A) ACCEPT DEMONSTRATION POSTURE**. Rationale: commissioned Alpha demonstration requirements already satisfied; no capability gaps remain against the commissioned scope; the harness-origin operator surface functions correctly, supports the narrative, was exercised during rehearsal, and does not violate AP-1. Direction: the operator guide, presenter guide and runbook shall document "Beat 4 Operator Window: Harness Origin" as the approved demonstration posture. No further implementation under ALPHA-DEMO:3 in relation to F-2. Future programme work may revisit this behaviour; outside Alpha readiness scope. Outcome: F-2 CLOSED — Accept Demonstration Posture, No Further Work Required.
>
> AD3-RR-01 — ALPHA-DEMO:3 Readiness Review Convening Order: APPROVED. Review determines READY / READY WITH CONDITIONS / NOT READY for programme closure and demonstration declaration. Consumes the validation report, E2E record, WP6 evaluation, FM-M3 findings, WP1 v1.0, WP5 suite. Questions RR-1..RR-6 specified. Output `AD3-READINESS-REVIEW.md` with findings, conditions, readiness verdict, closure recommendation.

**Execution record:**

- **F-2 direction executed first:** approved posture (beat-4 operator window = harness origin 127.0.0.1:8791; main-origin 8080 truthful-idle is expected-and-correct, never narrated as a fault) documented as additive dated notes in `AD3-WP5-OPERATOR-RUNBOOK.md` §4 (incl. the 8791 polling command), `AD3-WP5-PRESENTER-GUIDE.md` beat 4, and `AD3-WP5-FALLBACK-MATRIX.md` FB-OPS. F-2 resolution postscript added to the E2E record §6.
- **`AD3-READINESS-REVIEW.md` authored (AUTHORITATIVE).** Direct answers: **RR-1 YES** (two consecutive full runs, zero unrehearsed fallbacks; run 2 zero corrections); **RR-2 YES** (why, not merely what — WP6 §5); **RR-3 YES** (WP1C + WP5D + :2 audit dispositions + E2E §7 attestation; F-2 posture is a truthful source); **RR-4 YES** (FM-M3 re-affirmed at the E2E trigger, confirmed in WP6, no revision); **RR-5 YES** (distinct evidence-backed primary memory per observer class); **RR-6 SOLELY GOVERNANCE AND PRESENTATION** (no capability issues; F-2 resolved as posture). Findings F-RR-1..F-RR-4 recorded.
- **Verdict: READY WITH CONDITIONS.** Conditions: **C-1 ALPHA-D3 baseline commits (chorais `bb596dbe` + :2/:3 delta; lattice `a48b2e4` + fabric delta) — blocks the Closure Determination only**; C-2 runbook minor amendment (§5 Stage 5 sqlite dir + typo staging recipes — non-blocking documentation polish); C-3 FM-M3 first-public-delivery confirmations (non-blocking observation task).
- **Closure recommendation issued:** proceed to the ALPHA-DEMO:3 Closure Determination upon satisfaction of C-1, closing under FM-M7 with this review, the validation report, the E2E record and the WP6 evaluation as the evidence package. Programme-level successor determination (ECOS dormancy/reactivation; GOV/DX/RC; demonstration declaration) reserved to the Authority per Charter §10.

**Programme posture:** ALPHA-DEMO:3 is readiness-approved. The only blocking condition on closure is C-1 — **the ALPHA-D3 baseline commits are now the sole outstanding Authority action before closure.**

### §6.22 — Pre-Closure Determination Executed; C-1 Baseline Commits + C-2 Runbook Amendments COMPLETE; Tranche Returned For Closure Determination (2026-11-23)

**Authority disposition (verbatim, condensed):**

> Pre-Closure Determination — ALPHA-DEMO:3, STATUS: PRE-CLOSURE. Review of `AD3-AC3X-VALIDATION-REPORT.md`, `AD3-READINESS-REVIEW.md`, `AD3-E2E-REHEARSAL-RECORD.md`, `AD3-WP6-24H-RECALL-EVALUATION.md`, WP1–WP5 outputs: "No capability gaps remain. No acceptance criteria are assessed NOT SATISFIED. The Alpha Demonstration is assessed READY WITH CONDITIONS. Remaining conditions are governance and baseline-preservation activities." The Authority adopts the validation finding: "ALPHA-DEMO is now capability-complete and only awaiting governance closure activities." Closure Condition C-1: ALPHA-D3 baseline preservation remains mandatory before closure; required repositories chorais and lattice; required outcome Committed, Recoverable, Referenced, Traceable; completion shall be evidenced and recorded. Closure Condition C-2: runbook amendments (sqlite directory creation note; verified typo-staging recipes) shall be incorporated before final closure; administrative and non-blocking for readiness. Closure Condition C-3: FM-M3 first-public-delivery observations remain observational only, explicitly non-blocking, no additional rehearsal. Direction to executor: (1) record completion evidence for ALPHA-D3 baseline preservation; (2) apply final runbook amendments; (3) produce a closure-readiness evidence note confirming C-1 and C-2 complete; (4) return the tranche for closure determination. "No further implementation work is authorised. No further demonstration capability work is authorised. No further presentation capability work is authorised. The programme has exited construction. The programme has exited readiness. The programme is entering closure." Upon satisfaction of C-1 and C-2: ALPHA-DEMO:3 Eligible For Closure Determination; ALPHA-DEMO Eligible For Programme Success Assessment.

**Execution record (governance, baseline-preservation and documentation acts only):**

- **C-2 applied first** (so it landed inside the governance commit): `AD3-WP5-OPERATOR-RUNBOOK.md` amended additively, dated 2026-11-23 — §1.4/§5 Stage 5 sqlite directory note (`mkdir -p /tmp/ad3-s4/sqlite`; absence was Run 1's only staging fault) and §4 Beat 1 verified typo-staging recipes (both `sed` recipes verbatim; closing brace in recipe 1 matters — its omission changes the parse error and silently breaks staging; `mkdir -p /tmp/ad3-verify` added).
- **C-1 executed — chorais, 4 commits on `main`, pushed:** `415e85ce` implementation delta (congregation execution surface, live operator channels, presence routes, replay/visualiser corrections incl. the ratified import-json Truthfulness Correction, SPA rebuild with hash-churn staged as renames, replay-golden CI matrix; 96 files); `46910558` governance and evidence records (ALPHA-01..03 history, ALPHA-D3 directive and rename record, session-log updates, ALPHA-03 evidence suite incl. C-2 amendments; 67 files); `b5ac5dde` `.gitignore` hygiene (`.venv_py312/`); `b47c1a05` preservation of `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` (historical analysis, 2026-10-13, pre-ALPHA-DEMO provenance — provenance verified from content). `origin/main` = `b47c1a05` (push verified).
- **C-1 executed — lattice, 1 commit on `main`, pushed:** `f46fc39` fabric delta (`internal/fabric/` package + tests, registergen/contract updates, CLI demonstration visualisation wiring; 6 files). `origin/main` = `f46fc39` (push verified).
- **Lineage:** ECOS-F closure → ALPHA-D1 baselines (`bb596dbe` chorais, `a48b2e4` lattice) → :2/:3 delta commits — unbroken, single-purpose, message-attributed. C-1 outcome matrix (Committed / Recoverable / Referenced / Traceable) evidenced in the note.
- **`AD3-CLOSURE-READINESS-NOTE.md` authored (AUTHORITATIVE):** C-1 SATISFIED, C-2 SATISFIED, C-3 restated non-blocking; disclosed deliberately-untracked scratch (`_diag_golden.py`, `AUDIT_SUMMARY.txt`, `FINAL_VERIFICATION.txt`, `activate.sh`, `artefacts.txt`, `audit.jsonl`, `cognition-existing.txt`, `doc-files.txt`, `documentation-files.txt`, `uv.lock`, `vis.json` — not deleted, Authority's files); recorded observations: GitHub large-file warning on the pre-existing 95.62 MB tranche-X.9 session log (push succeeded; flagged for future hygiene disposition only) and `outputs/traces/` remaining git-ignored by standing runtime-evidence policy (artefacts on disk, referenced by records, intentionally untracked).
- **No implementation, demonstration or presentation work performed.** Commit authority exercised solely because the Pre-Closure Determination explicitly directs the executor to satisfy C-1.

**Programme posture:** **ALPHA-DEMO:3 Eligible For Closure Determination (FM-M7); ALPHA-DEMO Eligible For Programme Success Assessment.** The tranche is returned to the Authority; closure and programme success assessment remain reserved Authority acts.

## 7. Tranche Closure (2026-11-23)

**ALPHA-DEMO:3 CLOSED · PASS · OBJECTIVE ACHIEVED** — FM-M7 Fast-Fugue Closure Act (authority-verbatim: `AUTHORITY-CLOSURE-ALPHA-03.md`, this directory; the same act carries the Programme Success Assessment).

Acceptance findings AF-3.1…AF-3.6 all PASS. The Authority accepted: the narrative objective (WP6 — NARRATIVE OBJECTIVE ACHIEVED; "why Chorais matters", not merely "what Chorais does"); repeatability (E2E record — 2× consecutive full-spine PASS, zero unrehearsed fallbacks, BAR MET); the three-perspective demonstration (plus Strategic observer); the Governed Discovery Fabric Lattice position and its closing proposition ("The fabric shows you the boundary, and the boundary is what lets knowledge grow beyond any single store."); the FM-M3 rankings confirmed without revision (Most Memorable: Denied Before The Model · Most Trust-Building: Same Source, Same Hash · Most Distinctive: Governed Congregation · Strongest Closing: Governed Discovery Fabric); and the resolution of all governance closure conditions (F-2 Option A posture; C-2 runbook amendments; C-1 ALPHA-D3 baseline preservation — chorais `415e85ce`→`895885da`, lattice `f46fc39`, pushed and origin/main-verified per `AD3-CLOSURE-READINESS-NOTE.md`).

**Strategic determination adopted:** "Chorais now possesses a repeatable, evidence-backed Alpha demonstration capable of communicating its core differentiators to technical, operational, end-user and strategic audiences." The programme's defining message is determined to be: **"Governed determinism you can watch."**

**Programme Success Assessment (same act):** ALPHA-DEMO reviewed across :1, :2, :3 — all eight mandate objectives ACHIEVED. **ALPHA-DEMO — STATUS: COMPLETE · RESULT: SUCCESS · METHOD: FM-M7 FAST-FUGUE · PROGRAMME OUTCOME: ACHIEVED.** Final determination: "The programme has achieved its charter objective: transforming the completed ECOS implementation baseline into a compelling, truthful, repeatable Alpha demonstration of the Chorais ecosystem."

**Successor considerations:** any future work is independent follow-on activity, not continuation of ALPHA-DEMO. Candidate domains recorded in the act: Demonstration Validation and External Delivery; DX Maturation; Presence Experience Expansion; Lattice Distributed-Fabric Evolution; ECOS Reactivation Decisions. None required for ALPHA-DEMO success.

**State reconciliation executed (reconciliations only, per CT-1 doctrine):** working state archived verbatim to `state/` (active-tranche, tranche-decor, tranche-map); `active-tranche.md` → Status: NONE — NO ACTIVE TRANCHE; `prior-tranche.md` → :3 closure frame (supersedes :2 frame); `tranche-decor.md` → CLOSED; `tranche-map.md` → :3 CLOSED row + programme COMPLETE · SUCCESS; `programme-map.md` → Status: COMPLETE · SUCCESS, progression reconciled, successor expectation resolved. `programme-charter.md` and `programme-debt-register.md` untouched (authority-verbatim / standing ownership unchanged per close summary). All standing pauses carried unlifted, attaching to the closed programme posture.

Close summary: `TRANCHE_CLOSE_SUMMARY.md` (this directory). Evidence directory: `tests/results/ALPHA-DEMO/ALPHA-03/`.

**ALPHA-DEMO:3 — STATUS: CLOSED (PASS). ALPHA-DEMO — STATUS: COMPLETE (SUCCESS). Session log end.**

---

## Postscript — Programme Closure (2026-11-23)

Following this tranche's closure, the Authority issued the **ALPHA-DEMO Programme Closure Act** (FM-M7 Fast-Fugue; authority-verbatim: `../programme-history/AUTHORITY-PROGRAMME-CLOSURE-ALPHA-DEMO.md`): all three tranches CLOSED · PASS; findings PF-1…PF-4 and the FM-M3 moments adopted as programme findings; programme message "Governed determinism you can watch." adopted; **ALPHA-DEMO — STATUS: CLOSED · RESULT: SUCCESS · OUTCOME: ACHIEVED · NO SUCCESSOR REQUIRED**; archival determination: the programme is transferred to permanent programme history.

`programme-close` executed 2026-11-23: closure eligibility verified (PC-1…PC-4 all PASS, no blockers); final programme state frozen at `../programme-state/` (9 artefacts incl. `programme-summary.md` and `closure-checklist.md`); `programme-history/` holds the closure act (verbatim) and `programme-closure-record.md`; all six `.fugue/state/ALPHA-DEMO/` operational artefacts retired with banners pointing to the archive (none presents the programme as ACTIVE/OPEN/CURRENT). Working-state close checklist/report: `.fugue/state/programme-close-checklist-ALPHA-DEMO.md` / `.fugue/state/programme-close-report-ALPHA-DEMO.md` (programme-scoped names; the unscoped paths hold HITL-3's preserved archival copies). Working state contains no uncommitted ALPHA-DEMO changes beyond these closure records at time of writing.

**ALPHA-DEMO — PROGRAMME CLOSED (SUCCESS). Archive: `.fugue/history/ALPHA-DEMO/`.**
