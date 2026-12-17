# WS6-A IMPLEMENTATION EVIDENCE 01

**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Workstream:** WS-6, Cluster and Collective Cognition — Phase WS6-A, Canonical Authored Cluster Execution
**Governing commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS6A-CLUSTER-EXECUTION-AND-PAUSE-ADJUDICATION-01
**Repository HEAD (unchanged through implementation):** `6217047b1753cb224bf1e887cace9e41903f4dbe`
**Date:** 2026-12-16
**Classification:** WS6A-D1..D14 completion evidence for Authority review

---

## WS6A-D1 — Opening and Certified-Surface Compliance (CS-A01..CS-A16)

| ID | Requirement | Determination | Evidence |
| --- | --- | --- | --- |
| CS-A01 | Instrument recorded verbatim | PASS | `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS6A-CLUSTER-EXECUTION-AND-PAUSE-ADJUDICATION-01.md` |
| CS-A02 | HEAD and working-tree state recorded | PASS | HEAD `6217047b…` unchanged; working tree = accepted EMR-II-A estate + additive `.fugue` recording; no unrelated revert |
| CS-A03 | Eight-file schedule reconciled against WS6-R-D7 | PASS | Every implemented surface matched to `WS6-R-WS6A-OPENING-READINESS-EVIDENCE-01.md` §WS6-R-D7 (surfaces 1, 2, 5, 6, runtime loop) |
| CS-A04 | Every current digest recomputed | PASS | Pre-edit digests recomputed and recorded per ledger row before each edit |
| CS-A05 | Pinned/unpinned distinguished | PASS | 4 edits PINNED (`effective_builder.py`, `chord_to_scena.py`, `stage_executor.py`, `runtime_loop.py`); 1 UNPINNED (`assembly_lowering.py`) |
| CS-A06 | Every edit mapped to an authorised purpose | PASS | Ledger column "Authorised purpose (§5.1)" — all 5 rows map to a §5.1 candidate-surface purpose |
| CS-A07 | Pause #1 exception applicable | PASS | Work confined to §3.1-permitted activities (authored carriage, existing persona execution, WS-4 coordination, governance, `first_non_empty`, WS-3 publication) |
| CS-A08 | Pause #2 exception applicable | PASS | Activation only through the approved canonical pathway (authored source → lowering → canonical runtime → governed members → bounded arbitration → accepted output) |
| CS-A09 | Pause #5 unaffected | PASS | Consensus engine remains UNWIRED (O-R10); no consensus/arbitration delegation exists in the edit set |
| CS-A10 | Existing governance admission preserved | PASS | `_parallel_persona_work` → `_execute_persona_stage` admission unchanged; refusal evidence: CLU-A04 (mirror + component) |
| CS-A11 | Existing cluster ceilings preserved | PASS | `CeilingEvaluationEngine` reused unchanged via `_ws6a_evaluate_cluster_ceilings` (`stage_executor.py :2291-2355`); CLU-A05 |
| CS-A12 | No competing runtime architecture introduced | PASS | Option B composition — no second persona executor, coordinator, binding resolver, provider resolver, materialisation engine or collective pipeline |
| CS-A13 | XM8 interim drift ledger prepared | PASS | `.fugue/state/CHORAIS-MVP-ER/WS6A-XM8-INTERIM-DRIFT-LEDGER-01.md` — 5 attributed rows, pre/post digests per row |
| CS-A14 | Targeted regression baseline established | PASS | Cluster suites 41 passed + 4 subtests after edits 1–3; final targeted battery 117 + 4 (see D12) |
| CS-A15 | No unrelated protected surface requires modification | PASS | Edit set closed at exactly 5 files; no additional source file touched |
| CS-A16 | All thirteen standing pauses reconciled | PASS | Only the §3/§4 narrow exceptions exercised; #5 preserved; #3 interim-ledger discipline observed (re-freeze separately authorised); remaining pauses untouched by the edit set |

**CS-A01..CS-A16: 16/16 PASS.**

---

## WS6A-D2 — Cluster Lowering Implementation

**Edit set (exact, closed):**

| # | File | XM8 | Pre-edit SHA-256 | Post-edit SHA-256 | Purpose (§5.1) |
| --- | --- | --- | --- | --- | --- |
| 1 | `chord/ir/effective_builder.py` | PINNED | `67c8a4d7da09e4211d3c55a0e2684d2bbbc070ed165e492f13b525ccb80ec1f0` | `c0f33e9c949b85a1f3d8afbd650ab6ab1ce3b1a89f569d7ee11a61b8c3601ae4` | Cluster lowering integration — carriage key `__authored_cluster__` (`AUTHORED_CLUSTER_ARGUMENT_KEY`, :150), `ClusterCarriageError`, `_ws6a_cluster_carriage_arguments` (:3505–3575), `_copy_scena_stages` dispatch |
| 2 | `chord/bootstrap/chord_to_scena.py` | PINNED | `fc3ec6161f01315416185788814946f84bb7c95598e781dc6568578f3176e9e1` | `76ec5e1bfe3821541b689cab196fba94b1743aa71c2d2014417ecf9ce4373e23` | Wire `lower_cluster_stages` into `canonical_scena_from_file_ir` (after `lower_assembly_stages`, before `lower_scena_outputs`) |
| 3 | `chord/bootstrap/assembly_lowering.py` | UNPINNED | `b5861378cf04c017ab7b588c5763aaee12a4938180edf06f9dbaf68fe9d903ed` | `26187b5d7e313e80669b9a0f8d6325280a6285915c36da83c27d5594e217169d` | `lower_cluster_stages` module — conservative no-op unless cluster stages present; `_WS6A_CLUSTER_LOWERING_SCHEMA = "ws6a-cluster-lowering/1"` |
| 4 | `chorais/runtime/stage_executor.py` | PINNED | `3d98ec99b005a32a01ed160ab18cfff18ea684566bd82c947baa55da97d427cd` | `205132ef2b52f7de4836d98ee981311f40eec2f94d7793da09a1587c1462a0b2` | Canonical cluster-stage dispatch — `_execute_cluster_stage` (:2357–2813), `_ws6a_evaluate_cluster_ceilings` (:2291–2355), `runtime_governance_envelope` seam (:413–420), `WS6A_CLUSTER_PROVENANCE_KEY` popped into stage_end metadata (:519–521) |
| 5 | `chorais/runtime/runtime_loop.py` | PINNED | `f6aabb158a31a77d70dcaa85f81b6e2059d2b524d11594027b8a4f4e4bfc4ccc` | `703f13071175cdfb1918630c37094c1d59a720aaad57200d3f728b08dd03d8ae` | §5.2 bounded descriptive correction only — `personaClusterTransitionsDeclarativeOnly` descriptions around :118/:188/:216; contract bool stays `True`; no semantic change |

All digests verified against the working tree at closure. Ledger of record:
`.fugue/state/CHORAIS-MVP-ER/WS6A-XM8-INTERIM-DRIFT-LEDGER-01.md`.

**Naming note (constant vs string):** per Authority direction, the constant is
named `AUTHORED_CLUSTER_ARGUMENT_KEY` (no `WS6A_` prefix); the carriage string
value is the readable `"__authored_cluster__"`. The `WS5A_AUTHORED_PERSONA_ARGUMENT_KEY`
precedent retains its phase prefix, so the pair is intentionally asymmetric —
the string values (`"__authored_cluster__"`, `"__ws5a_authored_persona__"`)
remain the authoritative runtime surfaces. The reserved-key collision guard is
builder-internal defence-in-depth: the Chord grammar cannot author
`__authored_cluster__` as an invocation argument (parse error), so no
public-surface test exists; recorded here for D-13.

**Lowering contract:** authored `cluster > cognition` declarations are matched
by name+version against cluster-stage invocation rows; zero matches raise
`ClusterCarriageError` (normalised to `ChordIRError` with `__cause__`
preserved); multiple same-name declarations are an ambiguity (both versions
named in the error); memberless cluster stages are rejected at lowering
("declares no persona member invocation rows"). Evidence is metadata-only:
stage `cluster_lowering` = `{lowering_schema, stage_id, cluster, members,
member_count}` (deep-frozen payload: lists → tuples); scena
`cluster_lowering` = `{lowering_schema, clusters: ({stage, cluster,
member_count},…)}`.

---

## WS6A-D3 — Cluster Dispatch and Member Execution

`DefaultStageExecutor._execute_cluster_stage` (`chorais/runtime/stage_executor.py`
:2357–2813) implements the §7.3 dispatch contract:

- recognises the canonical `cluster` stage kind; ambiguity loudness:
  `invocations_unexecuted` (metadata `invocation_kinds`),
  `authored_cluster_invocation_ambiguous` (metadata `cluster_row_count`, 0 and
  >1 rows);
- carriage fidelity: `authored_cluster_membership_missing`,
  `authored_cluster_missing` (`carriage_key`),
  `authored_cluster_invalid` (`carriage_type`; missing version),
  `authored_cluster_carriage_invalid` (`cognition_type`) — all fail the stage
  before any member execution;
- member execution delegates through the EXISTING WS5-A pathway
  (`_parallel_persona_work` → `_execute_persona_stage` → accepted
  `PersonaExecutor`) and the EXISTING WS-4 coordinator — no second engine;
- member evidence: every member attributable (`participant_key`, status,
  outputs/errors per member); refused/failed members never enter the
  arbitration population.

**Member status semantics (verified by probe):** WS5-A Level-S flush mapping —
persona-stage success → `succeeded`; `runtime.policy.*` or
persona-site admission refusal (`persona_execution_failed` +
`refused_before_provider_execution`) → `refused`; all other failures →
`failed`. An empty provider output is an honest (empty) success at the WS5-A
component boundary and is skipped (never selected) by `first_non_empty`.

---

## WS6A-D4 — Governance and Ceiling Conformance

- **Effective ceiling values verified (§8):** `max_cluster_fanout = 50`,
  `max_spawned_clusters = 50` (`chorais/runtime/admissibility.py` :54/:60,
  `RuntimeCeilings` defaults — the canonical `run_chord` construction site
  takes the lazy-defaults path).
- **Ordering (A-G08/CLU-A05):** `_ws6a_evaluate_cluster_ceilings` runs the
  accepted `CeilingEvaluationEngine` (unchanged) BEFORE any member fan-out; a
  violating stage fails with `runtime_ceilings.cluster_fanout_exceeded`
  (metadata `field`/`expected`/`actual`/`cluster_member_count`) and **zero**
  member dispatches (counting executor asserts 0 dispatch calls).
- **Ceiling seam:** the test-only `runtime_governance_envelope` field
  (`stage_executor.py` :413–420) is the §5.1-authorised construction seam;
  canonical construction is unchanged.
- **Admission (A-G07/CLU-A04):** governance admission occurs inside the reused
  WS5-A persona pathway before provider execution; refused members are
  classified `refused`, excluded from arbitration, and preserved as evidence
  (provenance `refused_members`, join `terminal_status: refused`,
  per-member `error_raised` attribution).

---

## WS6A-D5 — Deterministic Arbitration Evidence

Accepted initial procedure: **`first_non_empty`** over succeeded members in
sorted participant-key order (semantic anchor `cluster_executor._arbitrate`),
selecting the first member whose `output` value is non-empty.

Result identity (provenance `arbitration`): `strategy: "first_non_empty"`,
`classification: "deterministic_minimal_arbitration"`, `members_considered`
(succeeded participant keys, sorted), `failed_members`, `refused_members`
(output keys), `selected_participant` (participant key),
`selected_output_key` (member output key). `first_non_empty` is recorded
honestly as **deterministic minimal arbitration** — never majority voting,
consensus, evidence synthesis, weighted deliberation or blocking veto.
O-R10 / pause #5: the existing consensus engine remains UNWIRED.

Selection semantics verified: an empty-output earlier member is skipped, the
next sorted member selected (`selected_participant: "persona:Skeptic#1"`,
`selected_output_key: "Skeptic"`); a population with no non-empty output fails
the stage loudly with `runtime.stage.cluster_arbitration_empty` (metadata
`cluster`, `member_statuses`; message counts succeeded/failed/refused).

**Test-only injection evidence (recorded for D-13):** the
`runtime.stage.cluster_selected_member_identity_missing` code is reachable
only by injecting a test double that strips the persona identity from a
succeeded outcome; the dispatch fails loudly rather than substituting the
output key as a synthetic identity.

---

## WS6A-D6 — Cluster Result and WS-3 Binding

Stage outputs (A-G11): `output` (selected value), `selected_persona`
(`{name, version}` from member identity), `cluster` (`{name, version}`),
`members` (per-member evidence), `arbitration` (D5). One attributable
collective result per stage.

Downstream consumption (A-G12/CLU-A06): the selected result is published
through the EXISTING generic WS-3 binding contract — a subsequent stage
consumed `outputs.result`/`outputs.selected`; the join record
`__ws3b_join_results__["Deliberate"]` carries `join_id`, `plan_stage_id`,
`decision_kind: complete`, `eligible_participants`, `selected`, and evidence
(`join_strategy: all`, `merge_order`, `deterministic_asserted` false by
default, per-participant `authored_order`/`terminal_status`/
`completion_order`/`attribution_codes`). The stage `deterministic` flag
passes through to the WS-4 coordinator unchanged and is never
decision-bearing. CLI composition output verified (A-G13). No
cluster-specific binding namespace exists.

---

## WS6A-D7 — Member Identity and Provenance

Member provenance (A-G14): each member entry carries `participant_key`
(`persona:{name}#{index}`), `status`, member outputs with the authored persona
identity `{name, version}` and provider metadata
(`{provider, model, invocation_count}`). Cluster provenance is carried in the
stage_end event metadata under `cluster_provenance` = `{cluster, source:
"authored_chord_cluster", arbitration, member_statuses, status}` with status
`executed` / `arbitration_empty` / `selected_member_identity_missing`
(test-only injection). Authored cluster identity and static membership
survive lowering and dispatch unchanged (A-G02/A-G03).

**Mirror-route trace note (recorded for D-13):** mirror-route trace events are
plain dicts (WS5-B precedent). Member refusals on the cluster route do NOT
reach `canonical_errors` (the only canonical error there is
`cluster_arbitration_empty`); attribution is via per-member `error_raised`
trace events (code `runtime.stage.persona_execution_failed`, metadata
`participant_key`), provenance `refused_members`, and join participants
(`terminal_status: refused`, `attribution_codes:
["runtime.stage.persona_execution_failed"]`). No X9.E002 diagnostic surfaces
on this route.

---

## WS6A-D8 — EMR Compatibility (CLU-A08)

A canonical CLI execution of `tests/fixtures/cluster/ws6a_cluster_execution.chord`
(scena `Demo@1.0.0`, execution identity `trace:Demo` — the deterministic
`trace:{scena_id}` anchor) journals exactly member-level accepted-output
records under the UNCHANGED EMR-I contract:

- records ≥ 2, `stage_id: "stage_Deliberate"`, personas `{Analyst, Skeptic}`,
  `invocation_index` ∈ {1, 2} (1-based);
- per record: `execution_id: "trace:Demo"`, `persona_version: "1.0.0"`,
  `materialisation: "opaque_text"`, `value: "mock-output"`,
  `provider: "mock-llm"`, `schema_identity: None`, `acceptance: "accepted"`;
- **no collective-output record exists** — every record is an ordinary
  member-level accepted-output record (commission §11 boundary honoured;
  record shapes and replay contracts untouched).

Test note: the journal registry is process-global and accumulates per owner
instance (EMR-I qualification Q1), so the test scopes assertions to the
journals created by its own run.

---

## WS6A-D9 — A-G01..A-G18 Acceptance Matrix

| Gate | Required outcome | Determination | Primary evidence |
| --- | --- | --- | --- |
| A-G01 | Authored cluster survives lowering | **PASS** | `TestWS6ALoweringAndCarriageBoundary.test_lowering_evidence_carried_in_metadata`; CLU-A01 CLI |
| A-G02 | Cluster identity/version preserved | **PASS** | `{"name": "DebateCluster", "version": "1.0.0"}` at lowering, dispatch and CLI outputs |
| A-G03 | Static member identities preserved | **PASS** | members `("Analyst", "Skeptic")` at lowering; `participant_key`s `persona:Analyst#0`/`persona:Skeptic#1` at dispatch |
| A-G04 | Canonical cluster stage dispatched | **PASS** | `test_happy_path_hand_built_dispatch`; CLI `stage_Deliberate` stage_end `cluster_provenance` |
| A-G05 | Existing PersonaExecutor reused | **PASS** | dispatch delegates via `_parallel_persona_work` → `_execute_persona_stage` → accepted `PersonaExecutor`; no second engine |
| A-G06 | Existing WS-4 fan-out reused | **PASS** | coordinator/join machinery unchanged; `join_evidence` metadata present |
| A-G07 | Governance admission enforced | **PASS** | CLU-A04 (mirror + component): refused members never execute to success or selection |
| A-G08 | Cluster ceilings enforced before fan-out | **PASS** | CLU-A05: `runtime_ceilings.cluster_fanout_exceeded` before dispatch; 0 dispatch calls |
| A-G09 | Deterministic first_non_empty arbitration | **PASS** | CLU-A03 + `test_first_non_empty_skips_empty_selects_sorted_next` |
| A-G10 | Failure/refusal remain explicit | **PASS** | loudness battery + empty-output test; no silent empty selection |
| A-G11 | One attributable collective result produced | **PASS** | stage outputs `output`/`selected_persona`/`cluster`/`members`/`arbitration` |
| A-G12 | Generic WS-3 downstream binding works | **PASS** | CLU-A06 join-record consumption of `outputs.result`/`outputs.selected` |
| A-G13 | CLI composition output correct | **PASS** | `TestWS6ACanonicalCLIConformance` (literal CLI, rc 0, `terminated`) |
| A-G14 | Member provenance preserved | **PASS** | `cluster_provenance` + per-member identity/provider metadata |
| A-G15 | Existing EMR compatibility preserved | **PASS** | CLU-A08 member-level journal unchanged |
| A-G16 | Existing persona/parallel regression green | **PASS** | D12 targeted + integration batteries; full suite 10,760/12 skipped/0 failed (pre-rename estate; post-rename re-validation targeted-only — see D12 rename note) |
| A-G17 | Grammar and parser unchanged | **PASS** | no grammar/parser file in the edit set; chord-sanity 166/166 |
| A-G18 | XM8 drift fully attributed | **PASS** | 5/5 ledger rows attributed; lockdown discrepancies = exactly the 4 pinned files, digests matching ledger post-edit values; zero unexplained drift |

**A-G01..A-G18: 18/18 PASS.**

---

## WS6A-D10 — A-CS01..A-CS04 Acceptance Matrix

| Gate | Required result | Determination |
| --- | --- | --- |
| A-CS01 | Every certified edit matches an approved purpose | **PASS** — 5/5 ledger rows mapped to §5.1 purposes; no edit outside the schedule |
| A-CS02 | Existing non-cluster execution unchanged | **PASS** — persona/parallel/block/tool stages untouched (targeted + full regression green; loudness battery proves cluster dispatch does not perturb other stage kinds) |
| A-CS03 | Governance ceilings enforced before member fan-out | **PASS** — CLU-A05 ordering + `CeilingEvaluationEngine` reused unchanged |
| A-CS04 | Runtime contract descriptions accurately reflect implemented behaviour | **PASS** — §5.2 bounded correction applied to `runtime_loop.py` declarative-only descriptions; no semantic change (contract bool `True` preserved) |

**A-CS01..A-CS04: 4/4 PASS.**

---

## WS6A-D11 — CLU-A01..A08 End-to-End Evidence

Fixtures: `tests/fixtures/cluster/ws6a_cluster_execution.chord` (scena
`Demo@1.0.0`), `ws6a_cluster_refusal.chord` (`WS6AClusterRefusal@1.0.0`),
`ws6a_cluster_unresolved.chord` (`WS6AClusterUnresolved@1.0.0`); suite
`tests/unit/test_ws6a_cluster_dispatch.py` (5 classes, 27 tests).

| Test | Requirement | Route | Determination |
| --- | --- | --- | --- |
| CLU-A01 | Successful cluster execution through canonical CLI | Literal CLI | **PASS** — status `terminated`, outputs result/selected |
| CLU-A02 | Cluster and member identities attributable | Literal CLI | **PASS** — cluster identity, member `participant_key`s, persona identities, provenance `source: "authored_chord_cluster"` / `status: "executed"` |
| CLU-A03 | Deterministic first_non_empty selection | Literal CLI | **PASS** — strategy/classification/selected participant+key |
| CLU-A04 | Governance refusal: prohibited member never selected | Literal CLI (mirror route, WS5-B E2E-B4-accepted narrowing injection) + component route | **PASS** — both members `refused`; `cluster_arbitration_empty` is the only canonical error; refusal attributable per member; join excludes refused members |
| CLU-A05 | Ceiling enforcement before fan-out | Component (counting executor + injected envelope) | **PASS** — fails before ANY dispatch |
| CLU-A06 | Downstream WS-3 binding consumption | Literal CLI | **PASS** — join record + `outputs.result`/`outputs.selected` consumed |
| CLU-A07 | Negative authoring fails explicitly | Literal CLI (rc≠0, stdout message) + lowering | **PASS** — "does not match any authored cluster declaration"; `__cause__` is `ClusterCarriageError` |
| CLU-A08 | EMR compatibility | Literal CLI + journal registry | **PASS** — member-level records only, contract unchanged |

**Component-only coverage is NOT relied upon for final acceptance**: CLU-A01,
A03, A04 and A06 exercise actual canonical Chord execution as §14 requires.
**Refusal-vocabulary note (recorded for D-13):** there is no authored refusal
vocabulary (RC-WS5A-P1); CLU-A04's refusal is a runtime governance outcome
produced by the accepted WS5-A admission gate, induced end-to-end via the
single WS5-B-accepted mirror injection (`persona_context_override` allowlist
narrowing) exactly as precedent E2E-B4.

---

## WS6A-D12 — Regression and XM8 Interim Preservation

**Tiered regression (§15):**

| Tier | Command | Result |
| --- | --- | --- |
| New suite | `pytest tests/unit/test_ws6a_cluster_dispatch.py -q -p no:warnings` | **27 passed** |
| Targeted | `pytest tests/unit/test_ws6a_cluster_dispatch.py test_cluster_executor.py test_ws5a_persona_dispatch.py test_ws5b_p4_e2e.py test_ws4_runtime_loop_parallel.py` | **117 passed, 4 subtests** |
| WS5-A/B/C + EMR + WS-3 + golden | 12-file battery incl. `test_emr_accepted_output_journal.py`, `test_emr_replay_reuse.py`, `test_ws5a_persona_e2e.py`, `test_ws5a_sf3b_cli_conformance.py`, `test_ws5c_*` (3), `test_ws3{a,b,c,d}*` fixtures/joins, `tests/golden/test_hitl_3_batch_m_s3_delegation_golden.py` | **190 passed, 36 subtests** |
| Chord sanity | `scripts/chord-sanity tests` | **166/166 files, 0 errors** (163 prior corpus + 3 new WS6-A fixtures) |
| XM8 lockdown | `pytest tests/mvp/test_xm8_lockdown.py` | **3 passed, 400 subtests; 4 expected SUBFAILs** = exactly the 4 pinned modified files, each digest matching its ledger post-edit value; membership 398 preserved; **zero unexplained drift** |
| **Full unit suite** | `pytest tests/unit -q -p no:warnings` | **10,760 passed, 12 skipped, 351 subtests, 0 failed** (436.67 s) — **+27 passing** over the accepted EMR closure baseline of 10,733 |
| Post-rename re-validation | targeted + sanity + lockdown (below) | **84 passed, 4 subtests; sanity 166/166; lockdown 4 attributed SUBFAILs, membership 398** — no full-suite re-run (Authority directed runtime conservation; see note) |

**Constant-rename validation note:** after the full-suite baseline was recorded,
the Authority directed renaming `WS6A_AUTHORED_CLUSTER_ARGUMENT_KEY` to
`AUTHORED_CLUSTER_ARGUMENT_KEY`. This is a mechanical Python identifier rename
across four files (`chord/ir/effective_builder.py`,
`chorais/runtime/stage_executor.py`, `chord/bootstrap/assembly_lowering.py`,
`tests/unit/test_ws6a_cluster_dispatch.py`); the carriage string value
`"__authored_cluster__"` is unchanged, so no runtime behaviour or frozen
surface changes. Post-rename re-validation: module imports verified;
targeted suites (`test_ws6a_cluster_dispatch.py` 27/27,
`test_ws5a_persona_dispatch.py`, `test_chord_sanity_negative_conformance.py`)
**84 passed, 4 subtests**; chord sanity **166/166**; XM8 lockdown **exactly the
4 expected attributed SUBFAILs** (membership 398, 400 subtests), with
`effective_builder.py` drift matching the updated ledger digest
`c0f33e9c949b85a1f3d8afbd650ab6ab1ce3b1a89f569d7ee11a61b8c3601ae4`. The
10,760 full-suite figures were recorded against the pre-rename estate and are
carried as the accepted baseline on the basis that an identifier rename cannot
alter test outcomes; the Authority may require one confirming full run before
WS6-A closure if it prefers strict baseline-to-closure digest identity.

**XM8 interim preservation:** baseline manifest
`tests/fixtures/mvp/lockdown_manifest.json` digest
`e900b64979b1772d4a3208f2be8d00e7894d9aba2073740e47499014f9f72e5b`,
membership 398 — UNCHANGED (no manifest modification, no new pin,
no re-freeze executed). Interim drift ledger:
`.fugue/state/CHORAIS-MVP-ER/WS6A-XM8-INTERIM-DRIFT-LEDGER-01.md` — 5
attributed rows (Seq 1–5), pre/post digests recorded and recomputed at
closure; every lockdown discrepancy reconciles to a ledger row.

**Re-freeze readiness (for the separate Authority act, disposition D-10):**
proposed re-pins — `chord/ir/effective_builder.py`
`67c8a4d7…`→`c0f33e9c…`; `chord/bootstrap/chord_to_scena.py`
`fc3ec616…`→`76ec5e1b…`; `chorais/runtime/stage_executor.py`
`3d98ec99…`→`205132ef…`; `chorais/runtime/runtime_loop.py`
`f6aabb15…`→`703f1307…`. Unpinned new-member question:
`chord/bootstrap/assembly_lowering.py` `b5861378…`→`26187b5d…` (new-pin
decision required). Manifest membership would remain 398 unless the Authority
grants a new pin.

---

## WS6A-D13 — Documentation and Future-Concern Reconciliation

**Standing-pause posture:** pauses #1/#2 narrow exceptions exercised strictly
within §3.1/§4.1; both remain RETAINED outside the exceptions and expire as
implementation permission upon WS6-A closure. Pause #5 / O-R10 preserved —
consensus engine UNWIRED. No standing pause is lifted by WS6-A.

**Future concerns (unchanged):** R-17 OPEN; R-27 OPEN; R-28 OPEN (cluster
multiplicity — WS6-B/C acceptance dependency, untouched by WS6-A); R-29 OPEN;
R-30 OPEN. No concern closed, merged or reassigned.

**Recorded boundaries and qualifications (for Authority visibility):**

1. **Reserved-key collision guard** (`__authored_cluster__` as authored
   invocation argument) is builder-internal defence-in-depth; the grammar
   cannot author the key (parse error), so no public-surface test exists.
2. **`cluster_selected_member_identity_missing`** is test-only-injection
   evidence; every publicly constructible path guarantees selected-member
   persona identity.
3. **Member refusal diagnostics on the cluster route** do not surface in
   `canonical_errors` (only `cluster_arbitration_empty` does); attribution
   lives in trace `error_raised` events, provenance `refused_members` and join
   participants. No X9.E002 diagnostic on this route.
4. **Empty provider outputs** are honest empty successes at the WS5-A
   component boundary; `first_non_empty` skips them and the stage fails
   loudly rather than publishing an empty selected value.
5. **Certified-surface seam:** `DefaultStageExecutor.runtime_governance_envelope`
   is the §5.1-authorised seam; canonical construction unchanged.
6. **`chord/conformance/dispositions.py` staleness** (REJECTED-LOUD
   `stage_type.cluster` rows) recorded as a separate maintenance matter; file
   NOT edited (outside the edit set).
7. **`runtime_loop.py` §5.2 correction** is descriptive-only; any semantic
   change beyond the approved cluster-execution purpose would require
   separate Authority (none made).

**WS6-B/C/D boundaries:** WS6-B/C remain MANDATORY but UNOPENED (collective
envelope, dissent structures and decision evidence are WS6-B responsibilities
— WS6-A deliberately implements only the minimal output representation); the
post-WS6-C PCR addendum and WS6-D0 decision gate remain binding; WS6-D and
WS-7 UNOPENED.

---

## WS6A-D14 — Authority Completion Recommendation

WS6-A is implemented, tested and preserved within the commission's bounds:

- All mandatory gates green: **CS-A01..A16 (16/16), A-G01..G18 (18/18),
  A-CS01..A-CS04 (4/4), CLU-A01..A08 (8/8)**.
- Full unit regression against the final implementation baseline:
  **10,760 passed, 12 skipped, 351 subtests, zero failed** (+27 over the
  accepted EMR baseline), chord sanity **166/166**, XM8 lockdown green except
  the **4 fully attributed** pinned-file interim drifts. Recorded against the
  pre-rename estate; the subsequent Authority-directed constant rename was
  re-validated by targeted suites, chord sanity and XM8 lockdown (D12 note).
- Option B honoured: no second persona engine, coordinator, resolver,
  transport or materialisation engine; existing governance and ceilings
  enforced; consensus remains unwired.
- No commit, no remote push, no `.fugue/work/` population, no grammar/parser
  change, no EMR record-shape change, no manifest modification.

**Recommended Authority acts (separate, in order):**

1. **Accept WS6A-D1..D14** and close WS6-A (with the D13 recorded
   qualifications carried forward).
2. **Execute the consolidated WS6-A XM8 re-freeze** (4 re-pins; new-pin
   decision for the unpinned `assembly_lowering.py`).
3. **Commission WS6-B** (collective results and bounded decision semantics)
   with R-28 reconciliation in scope.

## WS6-A CLOSURE READINESS — XM8-6A01..12 Preservation Execution (additive, 2026-12-16)

Executed under `AUTHORITY-CHORAIS-MVP-ER-01-WS6A-IMPLEMENTATION-ACCEPTANCE-AND-XM8-ISSUE-01` (WS6A-D1..D14 ACCEPTED; rename RATIFIED; four existing-entry re-pins CONDITIONALLY AUTHORISED; closure AUTHORITY-RESERVED).

**§6.3 pre-execution checklist: ALL PASS** — starting manifest independently recomputed `e900b64979b1772d4a3208f2be8d00e7894d9aba2073740e47499014f9f72e5b`, membership 398; all four original pins verified at ledger pre-edit values; all four resulting digests independently recomputed (complete values, rename-inclusive) matching the final ledger exactly; recoverable pre-edit manifest copy at `.fugue/preservation/manifest-snapshots/lockdown_manifest.pre-WS6A-REFREEZE-01.json`; no intervening implementation change.

**Re-freeze execution record:** the four pinned `files` entries were replaced by complete-value surgical line substitution. A first attempt using full JSON re-serialisation was REVERTED before acceptance (it reformatted 192 lines); the accepted execution yields a complete manifest diff of exactly four changed lines (manifest lines 172, 176, 257, 268). The manifest's `rebaseline` historical records were verified untouched (including a historical `"to": "fc3ec616…"` record sharing a value with a re-pinned digest).

**XM8-6A01..12 acceptance matrix:**

| Gate | Requirement | Result |
| --- | --- | --- |
| XM8-6A01 | Four authorised entries re-pinned | **PASS** — `effective_builder.py`→`c0f33e9c…`, `chord_to_scena.py`→`76ec5e1b…`, `stage_executor.py`→`205132ef…`, `runtime_loop.py`→`703f1307…` (complete values in the drift ledger §2a) |
| XM8-6A02 | Membership remains 398 | **PASS** — 398 before and after; status `locked`, version `X.M.8`, epochs and `locked_surfaces` unchanged |
| XM8-6A03 | No unrelated manifest changes | **PASS** — complete manifest diff = exactly 4 lines; rebaseline history untouched |
| XM8-6A04 | All resulting digests match | **PASS** — lockdown verifies all 398 members against the manifest; zero mismatches |
| XM8-6A05 | Lockdown fully green | **PASS** — 3 passed / 404 subtests / 0 failed, zero SUBFAILs |
| XM8-6A06 | No unexplained drift | **PASS** — zero unexplained drift; all five ledger rows reconciled |
| XM8-6A07 | Chord sanity remains green | **PASS** — 166/166 files, 0 errors |
| XM8-6A08 | Targeted regression remains green | **PASS** — 102 passed + 4 subtests (WS6-A dispatch, WS5-A dispatch, EMR journal + replay reuse) |
| XM8-6A09 | Final manifest digest recorded | **PASS** — `d7cfbe583140752753f630cf557bbf66c3cb32352ce1fefe7533a2fc2ac04c33` |
| XM8-6A10 | Interim ledger reconciled | **PASS** — `.fugue/state/CHORAIS-MVP-ER/WS6A-XM8-INTERIM-DRIFT-LEDGER-01.md` marked DISCHARGED; closed to further entries |
| XM8-6A11 | Unpinned lowering surface disposition recorded | **PASS** — see below |
| XM8-6A12 | Historical evidence preserved | **PASS** — all evidence additive; pre-edit manifest snapshot preserved; no retrospective rewrite |

**XM8-6A11 — unpinned `chord/bootstrap/assembly_lowering.py` disposition (D-7):** digest of record `26187b5d7e313e80669b9a0f8d6325280a6285915c36da83c27d5594e217169d`; remains OUTSIDE the manifest per D-7. Existing preservation protection: (a) attributed WS6-A drift-ledger row 3 with pre/post digests; (b) this evidence doc's digest of record; (c) targeted regression and chord-sanity coverage of the `lower_cluster_stages` pathway (module exercised by the 166-file sanity corpus). Reason for leaving unpinned: no new XM8 membership authorised by the acceptance act. **New-pin recommendation (Authority-reserved, separate decision):** pin the file at the next natural consolidation point (e.g. the WS6-B/C re-freeze) — it is an accepted certified implementation surface of the canonical cluster pathway; until pinned its protection is evidence-record-based rather than manifest-verified.

**Preservation chain of record:** WS-3 `0cb17142…` → WS5-A `761abb80…` → WS5-B `73988a1d…` → WS5-C `d04887dd…` → EMR-I `7c3451c5…` → EMR-II-A `e900b649…` → **WS6-A `d7cfbe58…`**.

**Closure-readiness posture (§9):** implementation ACCEPTED (D-2), preservation COMPLETE, lockdown fully green, accepted full-unit baseline 10,760/12/0 preserved with its attribution (D-8 — no rerun required for the mechanical rename), certified-surface compliance confirmed within its bounded authority, pause #1/#2 exceptions remain operative until formal closure and EXPIRE upon it (§10), D13 qualifications carried, R-17/R-27/R-28/R-29/R-30 OPEN and unchanged. **WS6-A closure recommendation: RETURNED FOR AUTHORITY CONFIRMATION — the Executor has not marked WS6-A CLOSED (D-10).**

End of WS6-A implementation evidence.
