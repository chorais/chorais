# AR-EMR-FC-REVIEW-EVIDENCE-01

**Authority instrument:** AUTHORITY-CHORAIS-MVP-ER-01-EMR-AND-FUTURE-CONCERN-REVIEW-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-EMR-AND-FUTURE-CONCERN-REVIEW-01.md` on receipt, 2026-12-16, before any recording act).

**Executor:** Zed. **Programme:** CHORAIS-MVP-ER. **Tranche:** CHORAIS-MVP-ER-01 (OPEN AND ACTIVE).

**Repository posture at execution:** HEAD `6217047b1753cb224bf1e887cace9e41903f4dbe`; uncommitted working tree as expected; no commits; no remote push.

**Accepted evidence consumed by reference:**
- `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/EMR-REPLAY-GAP-ASSESSMENT-EVIDENCE-01.md` (EMR-D1..D12, gates 12/12 PASS; verified at this HEAD)
- `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/FC-OWNERSHIP-AND-REGISTRATION-EVIDENCE-01.md` (FC-D1..D12, gates 14/14 PASS; verified at this HEAD)

---

## AR-D1 · Consolidated Authority Review Recording

The review instrument was recorded verbatim in programme history on receipt, before any assessment recording act:

- Record: `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-EMR-AND-FUTURE-CONCERN-REVIEW-01.md` (full verbatim text, Parts I–III, §1–§20, sign-off).

EMR-D1..D12 are recorded **ACCEPTED** (review §1/D-1). The exact EMR requirement classifications are preserved **verbatim and unmodified**:

| EMR | Classification | Preserved from |
|---|---|---|
| EMR-01 | ABSENT | EMR evidence D4 |
| EMR-02 | PARTIAL | EMR evidence D4 |
| EMR-03 | PARTIAL | EMR evidence D4 |
| EMR-04 | ABSENT | EMR evidence D4 |
| EMR-05 | SATISFIED STRUCTURALLY, NOT BY OUTPUT REUSE | EMR evidence D4 |
| EMR-06 | ABSENT | EMR evidence D4 |
| EMR-07 | PARTIAL | EMR evidence D4 |
| EMR-08 | SATISFIED | EMR evidence D4 |
| EMR-09 | PARTIAL | EMR evidence D4 |
| EMR-10 | SATISFIED | EMR evidence D4 |
| EMR-11 | SATISFIED | EMR evidence D4 |
| EMR-12 | SATISFIED | EMR evidence D4 |

These classifications remain visible until implementation evidence demonstrates otherwise (review §1).

FC-D1..D12 are recorded **ACCEPTED** (review §8/D-6), with the Authority confirmations: FC-1/FC-3 satisfied the reported registration conditions; FC-2 correctly retained without registration; no existing concern closed, merged or reassigned; registration opened no tranche and conferred no implementation authority.

---

## AR-D2 · ADR-0113 Interpretation and Compatibility Verification

**Commissioned verification (review §2):** the adopted interpretation — "deterministic reconstruction may select a previously accepted execution value from an authoritative execution record; it need not regenerate the original nondeterministic provider response" — SHALL be verified against the exact governing text of ADR-0113 P2, P3, P4 and P9 plus applicable execution-memory boundary rules. If a binding provision prohibits accepted-output selection, the exact conflict is returned and the affected activity stops.

### Verification result

**NO BINDING CONFLICT FOUND. The adopted interpretation is compatible with the exact ratified text of ADR-0113, subject to four compatibility conditions recorded below. No stop condition was triggered.**

### Exact governing text verified (verbatim, with locators)

Source: `docs/adr/ADR-0113-memory-lifecycle-persistence-recovery-model.md`. Status: **Ratified (Active)** (ADR-0113 :30-33; ratified by ECOS-E-ADR-0112-0113-RATIFICATION-AUTHORITY-ACT, 2026-11-06; Authority clarification recorded as interpretative programme guidance at :44-51).

- **P2 — Persistent Execution Memory** (:147-153): "Execution Snapshots, Execution Recovery, Execution Restoration, Execution Hibernation, and PersistentExecutionMemory are valid Execution Memory facilities. These facilities persist **through** Provider Memory and SHALL NOT become Provider Memory (AP-10; C-5); execution-private namespaces key on execution-unique identity outside L-2 shared space names; restored state re-enters through governance re-validation."
- **P3 — Replay Model** (:154-158): "Replay = Deterministic Reconstruction by Selection. Replay SHALL NOT be interpreted as Private-State Resume, Checkpoint Resurrection, or Execution Continuation. Replay reconstructs memory visibility through deterministic identity selection and does not inherit private execution memory state."
- **P4 — Recovery Authority** (:159-163): "Provider Memory is the sole authoritative recovery source; trace artefacts, replay envelopes, execution buffers, and transient runtime state are not authoritative. Recovery SHALL be Boundary-Owned and SHALL require: Attribution, Governance Validation, Valid Space, Reachable Substrate."
- **P9 — Continuity Classes** (:191-197): "The lattice Execution-Only ⊂ Restart-Survivable ⊂ Deployment-Survivable ⊆ Permanent, with Replay-Survivable defined as a distinct identity-carriage property. No recognised memory surface is currently Replay-Survivable until ADR-0111 carriage is populated during promotion."
- **P10 — Identity Allocation (per ADR-0111)** (:198-202): "Execution-Unique Identity governs Restore, Attribution, and Execution Isolation; Replay-Deterministic Identity governs Replay and Equivalent-Run Selection." (Boundary-rule adjacency: `docs/adr/ADR-0111-identity-carriage-model.md` exists and governs carriage.)

### Fact / Inference / Reasoning structure

**Fact:** P3 names replay's mechanism "Deterministic Reconstruction **by Selection**" and prohibits three specific interpretations: Private-State Resume, Checkpoint Resurrection, Execution Continuation. Regeneration of the original nondeterministic provider response is not among the required mechanisms, and none of the three prohibitions names accepted-output selection.

**Fact:** P2 expressly validates execution-private Execution Memory facilities persisting through (never becoming) Provider Memory, keyed on execution-unique identity outside L-2 shared space, with restored state re-entering **through governance re-validation**. This is the facility class an accepted-output journal would occupy; P2 authorises the class in principle.

**Fact:** P4 makes Provider Memory the sole authoritative **recovery** source. Recovery and replay are distinct activities (P3 defines replay independently of P4's recovery authority; REC-P2 of ADR-0162 is separately binding). An accepted-output journal consumed by replay is therefore not a competing recovery source, provided it is never routed into recovery.

**Fact:** P9 does not prohibit any surface; it defines the condition under which a surface becomes Replay-Survivable — ADR-0111 identity carriage populated during promotion. P10 assigns Replay-Deterministic Identity to Replay and Equivalent-Run Selection. Together P9+P10 specify the identity-carriage obligations any replay-consumable record must satisfy.

**Inference:** the adopted interpretation (accepted-output selection from an authoritative execution record) is compatible with every verified binding provision. Reasoning: (a) selection is P3's own named mechanism; (b) the journal fits the facility class P2 authorises; (c) replay reuse is not recovery, so P4's sole-recovery-source rule is not engaged; (d) P9/P10 impose identity-carriage conditions the implementation must meet, not prohibitions.

**Residual interpretive tension — recorded, not suppressed.** P3's closing phrase "does not inherit private execution memory state" is the nearest candidate for a prohibition and is recorded explicitly as the tension the EMR assessment flagged (EMR evidence D6). Resolution recorded: "inherit" denotes implicit private-state carry-over — exactly the Private-State Resume interpretation P3's first sentence prohibits — whereas journal reuse is explicit retrieval **through deterministic identity selection with governance re-validation**, which is the mechanism P3 endorses and P2's re-entry rule ("restored state re-enters through governance re-validation") already contemplates for restored execution state. The adopted interpretation stands **subject to the four compatibility conditions below being binding on any implementation**; this document does not amend ADR-0113, and the interpretation is recorded as review-level programme guidance consistent with the ADR's established interpretative-clarification pattern (ADR-0113 :44-51).

### Compatibility conditions (binding on any future journal implementation)

| # | Condition | Governing text |
|---|---|---|
| C-1 | Journal selection in replay occurs through deterministic identity (Replay-Deterministic Identity per P10), never through implicit private-state inheritance | P3; P10; ADR-0111 carriage |
| C-2 | The journal is an execution-private Execution Memory facility that never becomes Provider Memory, keyed on execution-unique identity outside L-2 shared space names | P2; AP-10; C-5 |
| C-3 | The journal is never a recovery source; recovery authority remains Provider Memory's alone; replay reuse and ADR-0162 recovery remain separately governed | P4; REC-P2; review §6 |
| C-4 | Re-entry of a journaled accepted value into an execution passes through governance re-validation | P2; EMR-08 |

Determination for review D-2: **compatibility verified; the four conditions are returned as the implementation-commission compatibility baseline.**

---

## AR-D3 · Accepted-Output Journal Implementation Preparation (J-D1..J-D8)

Preparation only. **No runtime modification is performed or authorised** (review §7 implementation boundary). No field below is an accepted frozen-contract requirement merely by appearing here (review §5 caveat).

### J-D1 · Exact ADR-0113 compatibility assessment

Complete — see AR-D2. Result: no binding conflict; four compatibility conditions (C-1..C-4) returned as the implementation baseline. This discharges the AR-02 verification duty and the EMR-D6 flagged P3 adjudication dependency at the direction level adopted by the review (D-2/D-3).

### J-D2 · Accepted-output write-boundary schedule

The authoritative acceptance boundary is precisely locatable from accepted WS5-A/WS5-C evidence (EMR evidence D2):

| Stage | Surface | Locator |
|---|---|---|
| Execution-result acceptance | `provenance["status"] = "executed"` | `chorais/runtime/stage_executor.py:869` |
| WS5-A materialisation entry | `_ws5a_materialise_persona_result` | `chorais/runtime/stage_executor.py:1112` |
| Accepted materialisation dict produced | `{persona, status, content, schema, trailing_prose}` | `chorais/runtime/stage_executor.py:1260-1266` |

**Write-boundary schedule (proposed):** exactly one journal write per accepted persona result, at the materialisation-success point (`:1260-1266` return path), recording the typed materialisation value and its identity composite. No write occurs for: parse failures (live-confirmed excluded: `WS5C-LIVE-RUNNER-01.log:337` `materialisation: "parse_failed"`), schema-invalid results, governance-refused executions, or failed invocations (EMR-10 exclusion by construction — review J-14). The write is additive and fail-open with respect to runtime execution (a journal-write failure MUST NOT alter the accepted execution result — otherwise the journal would become a runtime dependency; this is a proposed semantic for the implementation commission to assess, not an accepted contract).

### J-D3 · Journal identity and typed-record proposal

Identity composite (assembled from the verified EMR-D3 dimension table and the review §5 J-01..J-07 requirements):

| Dimension | Current substrate | Journal treatment (proposed) |
|---|---|---|
| Execution identity | `ExecutionIdentity` frozen dataclass exists but is UNWIRED into the canonical path (`chorais/natos/execution_identity.py:24-38`; unpinned); four disjoint identity families (EMR-D3) | Wire an execution identity into the composite; reconcile the four existing identity families (natos ExecutionIdentity, replay-synthesised identity `replay_harness.py:565-637`, CLI run uuid, provenance `trace_id`) rather than adding a fifth |
| Stage identifier | `stage:<id>` accumulator keys in provenance/binding | Direct carry |
| Persona identity and version | Accepted WS5-A provenance `{name, version}` (live-confirmed `WS5C-LIVE-RUNNER-01.log:337`) | Direct carry (J-03) |
| Provider and model attribution | Provider attributable (`WS5C-NSO-LIVE-RUNNER-01.log:67,136,215`); stage-provenance `model` null (Q3, R-29 separately dispositioned) | Record provider + model from request/wire attribution at the journal layer (J-04); does not modify R-29's separate provenance concern |
| Input identity | `compute_delegation_identity` wired (`persona_executor.py:12`); `compute_input_hash` exists unwired | Compose an input digest into the identity (J-05) |
| Schema identity | Materialisation carries `schema` key but no schema-identity digest | Derive a schema-identity digest for compatibility checking (J-05/J-11) |
| Plan identity | None exists; `ir_hash[:8]` linkage exists inside replay identity synthesis (EMR-D3) | Derive a plan-fingerprint basis; full plan identity is a design question for the commission (J-11) |
| Governance decision | `governance: "governed"/"ungoverned"` in provenance (NSO log :67) | Carry the governance decision in the composite (J-06); reuse inherits governance validity |
| Output digest | None (`PersonaResult` fields terminate `logs` at `persona_executor.py:76-82`) | Compute an output digest over the typed accepted value (J-07) |
| Acceptance status | `status: "executed"` at runtime | Carry acceptance attestation (J-06) |

Typed record (proposed): the accepted materialisation value preserved **with its type** (string/float/list/object — WS5-C accepted typed carriage through `${stages.<StageName>.structured.content.<FieldName>}`); no type coercion on write or read (J-02). Record-surface proposal: an additive, explicitly authorised execution-record surface (Option C shape per EMR-D8 — no new record class is created; the record-surface authorisation is a required Authority grant in the implementation commission; commission stop condition respected). Provider conversation memory (`chorais/memory/backends/`) is excluded as a substrate (ADR-0113 P2 distinction; EMR-D8 Option B rejection stands).

### J-D4 · Replay lookup and failure contract

Read-side contract (proposed, per review §4 Stages 2–3 and the EMR-D5 ten-case failure table):

1. `ReplayOrchestrator.run` (`chorais/runtime/replay_harness.py:166-503`) gains an accepted-output lookup step that **precedes** deterministic re-execution (J-08).
2. On a compatible record: consume the accepted typed value; record reuse as a distinct provenance class (J-12); no provider invocation (J-09).
3. On no record: fall back to the existing deterministic re-execution behaviour — preserving EMR-12 and every existing replay/golden test (EMR-D7; review J-13).
4. On a present-but-unusable record (missing, corrupted, digest mismatch, schema/plan/persona-version incompatible, governance-incompatible, partial evidence, duplicate conflict): **explicit failure naming the identified incompatibility** — never silent regeneration, never silent conflict resolution (J-10; EMR-D5 table; the `ProviderSimulationMissingAttemptError` shape at `replay_harness.py:339-352` is the in-repo precedent).
5. Any optional regeneration mode is separately identified, separately labelled and never presented as replay of the original execution (review §3 mandatory restriction).

### J-D5 · Governance and provenance matrix

| Dimension | Generation path | Reuse path (proposed) |
|---|---|---|
| Governance admission | Enforced before acceptance; fail-closed (accepted WS5-A; EMR-08) | Inherited via the governance decision carried in the identity composite; re-validation on re-entry per condition C-4 |
| Refusal | Fail-closed; produces no accepted output | Refused/failed values are excluded from the journal by construction (J-14; EMR-10) |
| Provenance class | Generation provenance (provider/model attribution; request and wire evidence) | Distinct replay-reuse provenance class; never presented as generation (J-12) |
| Type fidelity | WS5-C typed materialisation accepted | Typed value consumed without coercion (J-02) |
| Generation nondeterminism | Permitted (review §3) | Unaffected — nondeterminism governs generation only; reuse derives from the recorded accepted value (temperature-0/seed is NOT a substitute for preservation; EMR-D5 wire-log evidence `WS5C-NSO-LIVE-RUNNER-01.log:141,220,316`) |

### J-D6 · Certified-surface and frozen-contract impact assessment

**Fresh verification executed this session** against the live manifest (`tests/fixtures/mvp/lockdown_manifest.json`, digest recomputed `d04887ddef148c7ae61730e3651115361233331dbcf213e9caa89826eec72641`, membership 398 — exact match to the accepted WS-5 baseline, zero drift):

| Surface | Manifest status | Journal impact |
|---|---|---|
| `chorais/runtime/stage_executor.py` | **PINNED** | Write-side hook surface — any modification requires a certified-surface determination and XM8 re-freeze |
| `chorais/runtime/replay_harness.py` | **PINNED** | Read-side lookup surface — same requirement |
| `chorais/runtime/replay_contract.py` | **PINNED** | `ReplayContext` optional-field extension — same requirement |
| `chorais/runtime/persona_executor.py` | PINNED (`ad752a54…`, W5C-2) | Digest-composition touchpoint — same requirement if modified |
| `chorais/natos/execution_identity.py` | UNPINNED (absent) | Frozen dataclass, no XM8 re-pin required to wire it; its frozen status still requires authorised-use review |
| `chorais/providers/provider_binding_v1.py` | UNPINNED (absent) | Not a journal surface |

**Impact statement:** every primary implementation surface is XM8-pinned. The implementation commission MUST therefore be gated by a certified-surface determination (per the established WS5-B0/WS1 precedent) and include an XM8 re-freeze execution gate with the full WS5-C control pattern (pre-modification controls, single-authorised-change discipline, post-modification lockdown). **No manifest modification, re-freeze or protected-file change is performed or authorised by this review** (review §15). No frozen execution-memory contract is modified (none exists — EMR-D1). ADR-0162 remains untouched (AR-D2 condition C-3; review §6 restrictions all preserved).

### J-D7 · Regression and preservation plan

Per the accepted tiered testing policy (WS5-C closure §11; WS-5 closure §8) and the review's boundaries:

1. **Targeted tests during implementation:** write-side journaling tests (acceptance-boundary write, type fidelity, exclusion of failed/refused results); read-side tests (reuse-before-re-execution, explicit failure classes, fallback re-execution); provenance-class tests.
2. **Integration gates:** XM8 lockdown (3 checks / 404+ subtests pattern) after any re-freeze; replay/golden suites (x593/x595/x596/x597/x5912/x5919/x5910/x599 + 10 fixture-directory goldens — all must remain green via EMR-12 fallback semantics).
3. **Closure review:** full unit regression once against the final implementation baseline (WS5-C command pattern: `.venv/bin/python -m pytest tests/unit -q -p no:warnings`), with the WS3-D/WS5-C comparison discipline (delta attribution required).
4. **Preservation:** evidence under `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/`; ledger-based re-freeze with recoverable pre-edit manifest copy; additive session-log/Working-State recording; no historical rewriting.

### J-D8 · Draft implementation commission (PROPOSAL ONLY — UNISSUED)

**Proposed identifier:** AUTHORITY-CHORAIS-MVP-ER-01-EMR-ACCEPTED-OUTPUT-JOURNAL-IMPLEMENTATION-01 (name per review §7; supersedes the EMR-D12 draft name AUTHORITY-CHORAIS-MVP-ER-01-EXECUTION-OUTPUT-JOURNAL-IMPLEMENTATION-01, which remains recorded as the EMR assessment's unissued proposal — the relationship is disclosed additively; no historical record is rewritten).

**Draft shape (for Authority issue only — carries no authority until issued):**

1. **Basis:** review D-2/D-3/D-4/D-5; AR-D2 compatibility verification with conditions C-1..C-4; EMR-D1..D12 accepted classifications; J-D1..J-D7 preparation.
2. **Phase J1 — write-side:** journal the accepted typed output and its identity composite at the materialisation-success boundary (`stage_executor.py:1260-1266` path); exclusion of parse-failed/schema-invalid/refused results; fail-open journal-write semantics assessed.
3. **Phase J2 — read-side:** replay lookup preceding deterministic re-execution; typed consumption without coercion; reuse-provenance class; fallback preserving EMR-12.
4. **Phase J3 — explicit failure handling:** the ten-case failure table (EMR-D5) promoted to binding acceptance criteria; no silent regeneration; separately-identified regeneration modes only.
5. **Phase J4 — provenance:** generation-vs-reuse distinction binding.
6. **Acceptance gates:** J-01..J-15 (review §5), promoted from the EMR-D11 proposed targets; §5 caveat carried (no field accepted as a frozen-contract requirement merely by listing).
7. **Opening gates:** certified-surface determination (all primary surfaces pinned — J-D6); ADR-0113 compatibility conditions C-1..C-4 as design constraints; record-surface authorisation (additive, no new record class).
8. **Boundaries:** ADR-0162 recovery excluded (no checkpointing, rehydration, recovery-identity or budget change); WS-6 unopened; no cluster work; no competing replay engine; no provider-memory substitution; tiered regression (J-D7); no new `.fugue/work/` population; no remote push; all thirteen standing pauses in force.

---

## AR-D4 · R-28 Registration Acceptance Record

| Field | Determination |
|---|---|
| Identifier | RC-WS5C-CLUSTER-MULTIPLICITY-01 · register **R-28** |
| Status | OPEN, DEFERRED (review §9: REGISTRATION ACCEPTED) |
| Owner | CHORAIS-MVP-ER-01 |
| Destination | WS-6 cluster execution and cognition — **prospective only; WS-6 NOT OPENED** |
| Distinctness confirmed | Distinct from existing Level-S strategy and binding concerns (FC evidence D5) |
| Evidence preserved | WS5-C PMR multiplicity evidence authoritative; FC evidence FC-D1/D5/D7/D8 |
| Recording surfaces | Register addendum `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (:762-830); FCQR Stream G row 16 (`.fugue/future/fcqr/INDEX.md`); FCQR-CURRENT-STATE addendum |
| Boundary | Pauses #1/#2 REMAIN BINDING on any future cluster implementation; no cluster implementation authority granted (review §9) |

---

## AR-D5 · R-29 Registration Acceptance Record

| Field | Determination |
|---|---|
| Identifier | RC-WS5C-STAGE-MODEL-PROVENANCE-01 · register **R-29** |
| Status | OPEN, DEFERRED (review §10: REGISTRATION ACCEPTED) |
| Owner | CHORAIS-MVP-ER-01 |
| Destination | Provenance-governance successor, prospective WS-7 family — **no WS-7 programme or tranche opened** |
| Distinctness confirmed | Distinct from execution-memory replay reuse (review §10): the stage-provenance `model=null` attribution gap and the EMD-04/EMD-06 accepted-output preservation gap are separate obligations; R-29 does not own replay reuse and replay reuse does not resolve R-29 |
| Evidence preserved | Stage-provenance model=null live-confirmed (`WS5C-LIVE-RUNNER-01.log:337,349`); model identity attributable at request/wire level (`WS5C-NSO-LIVE-RUNNER-01.log:141,220,316`); accepted WS-5 provenance not invalidated |
| Recording surfaces | Register addendum (:762-830); FCQR Stream G row 17; FCQR-CURRENT-STATE addendum |
| Boundary | No provenance implementation authority granted (review §10) |

---

## AR-D6 · FC-2 Hold and R-27 Equivalence Record

| Field | Determination |
|---|---|
| Candidate | FC-2 — providers-block `@` capability/governance representation |
| Status | **HELD, NOT REGISTERED** (review §11/D-9) |
| Equivalence | E-2 PARTIAL OVERLAP with R-27 — related but non-equivalent obligations (review §11; FC evidence D4) |
| R-27 | OPEN — NOT merged, absorbed, extended or closed; distinct co-execution-impossibility concern (register R-27 · RC-WS5A-TOOL-BINDING-01, `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md:718-745`) |
| FC-2 identifier | NONE allocated until destination owner established (review §11; FC2-01 gate) |
| Preservation | Originating WS5-C PMR evidence preserved; hold tracking record at FC evidence FC-D10 and register :812; candidate preserved WITHOUT MUTATION |
| Forward routing | Conditional registration gates FC2-01..FC2-10 (review §13) govern any future registration; unresolved conditions return to Authority |

---

## AR-D7 · Provider-Binding Owner Assessment

**Commissioned determination (review §12):** bounded owner-resolution assessment covering R-27 and FC-2, answering the eight required questions. Restriction honoured: **no ownership inferred from directory proximity or the derived programme registry** — ownership evidence is drawn from Authority instruments and authoritative state-domain records only (FM-M8 O-1; the programme registry was consumed solely to locate the underlying instruments).

### Q1. Which authoritative programme owns the frozen provider-binding contracts?

**CHORAIS-MVP-ER (tranche CHORAIS-MVP-ER-01), acting through its ratified plugin/provider governance rulings and its XM8 freeze machinery.**

Evidence (Authority instruments and state-domain records):
- The affected frozen surfaces (`_TOOL_CAPABILITY_IDS`, `capability_for_tool_id`, `provider_backed_tools.py` literals, `provider_binding_v1.py`) are XM8-pinned frozen API/vocabulary surfaces governed under the CHORAIS-MVP-ER-01 Authority via the XM8 manifest governance machinery (R-27 register entry owner row with caveat, register :734; `WS1-XM8-CONSOLIDATED-REFREEZE-REQUEST-01.md` §4 as cited there).
- **D10 Tool-Capability Vocabulary Ruling** — ratified verbatim under the consolidated ratification act (`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-CONSOLIDATED-RATIFICATION-01.md:267-288`, "The Authority RATIFIES D10"): "Intrinsic tools retain their controlled identifier vocabulary. Plugin tools participate through registry-resolved capabilities. Plugin capability identities are namespaced and versioned. Capability declaration does not grant execution authority. Admission and governance remain authoritative. Unknown capabilities fail explicitly... Existing frozen execution symbols remain subject to freeze discipline." This is the governing model for precisely the surfaces FC-2's representation question concerns (capability profiles and governance allowlists).
- **D9 Plugin Version-Carrier Ruling** (same act :232-250): "Plugin identity includes namespace, name and version... Version comparison is exact-match... Validated identity participates in provenance and replay." The `@`-bearing deployment-form provider identity (entry-point name `Name@Version`) was subsequently authorised for implementation by WS1 determination A-1 (`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01.md:38`, "A-1 RESOLVED AND AUTHORISED FOR IMPLEMENTATION — three-source version-carrier interpretation of D9 (entry-point name `Name@Version`; ... exact string equality; fail-closed ...)"). **The `@` representation question FC-2 raises arises directly from a contract this programme's authority itself ratified and authorised.**

### Q2. Does an existing provider-governance successor already exist?

**No commissioned provider-governance successor owner exists.** Fact: R-27's recorded owner field carries the verification caveat "no separately established successor provider-binding governance owner was found in `.fugue/`" (register :734, 2026-12-15 verification). Re-verified this session: the only provider-governance lineage anywhere in the Fugue estate is the ECOS corpus's **GC-07 Provider Governance** — recorded as "future-concern records only — NOT commissioned, routed or scheduled; distinct GC-xx lineage" (`.fugue/state/ecos/tranche-map.md:1511-1515`). Under FM-M8 O-1 a future-concern record MAY inform a recommendation but SHALL NOT independently establish ownership. GC-07 is therefore a recommendation-informing alternative, not an established owner.

### Q3. Is R-27 correctly routed to that successor?

R-27's recorded owner is "Existing provider-binding and frozen-contract governance owner" with final designation expressly reserved to "the destination-establishing Authority act" (register :734). Routing R-27 to the CHORAIS-MVP-ER provider-binding/frozen-contract governance family identified in Q1 is **consistent with its recorded caveat**: the surfaces it names are XM8-governed under this programme's authority, and the capability-vocabulary model governing them was ratified by this programme's consolidated act. R-27's routing is correct **to the extent the Authority confirms the Q1 determination**; the reservation-of-designation caveat remains satisfied by exactly such an act.

### Q4. Does FC-2 share the same destination owner?

**Yes, on the recommended determination.** FC-2's subject — representation of `@`-bearing provider identities in capability profiles and governance allowlists — sits inside the D10 capability-vocabulary governance model and concerns the identity form created by D9/A-1 (Q1 evidence). Same contract family, same governing authority, same freeze machinery.

### Q5. Are the two concerns independently commissionable?

**Yes.** Different mechanisms (fixed registry identities + `mapKey` grammar + fixed capability IDs + unbound-target fallback vs `@`-identifier representation/derivation in capability profiles and allowlists), different consequences (co-execution impossibility vs representation mismatch), and fixing one does not resolve the other (FC evidence D4). Independent commissioning poses no duplication risk.

### Q6. Does Chord language governance own part of the @ representation problem?

**Partially adjacent, not an owner.** Fact: the Chord grammar surface (`mapKey : IDENTIFIER | PERSONA | CLUSTER`, `Chord.g4` L956-961) appears in R-27's mechanism list — language governance would enter any R-27 implementation that required authoring-form change. But FC-2's subject (capability-profile and governance-allowlist representation of `@`-bearing identities) is a runtime/governance representation question, not a grammar-authoring question; the `@` originates from the provider identity carrier (D9/A-1), not from Chord syntax. **No ownership transfer to Chord language governance is recommended**; the boundary is recorded so a future FC-2 implementation that touches authoring forms routes through the applicable language-governance process at that time.

### Q7. Would registration require receiving-programme approval?

**Not under the recommended determination:** FC-2 registration would remain programme-owned within CHORAIS-MVP-ER-01 (same owning programme as R-27), so no cross-programme approval is triggered. If the Authority instead designates the ECOS GC-07 lineage (or another successor) as destination owner, cross-programme approval WOULD be required (FC2-04 gate; commission §7 discipline).

### Q8. Can the two concerns remain separately traceable without duplicate implementation?

**Yes.** Distinct identifiers (R-27 existing; FC-2 to receive the next verified identifier at registration), distinct mechanism/consequence/closure-criterion sets, a shared destination owner that does not merge them, and an explicit equivalence record (AR-D6) preventing silent absorption. Shared-owner-does-not-mean-shared-concern is recorded as the traceability rule.

### Required recommendation

**RECOMMENDATION: ONE OWNER, TWO DISTINCT CONCERNS.**

- **Owner:** the CHORAIS-MVP-ER programme authority's provider-binding and frozen-contract governance — exercised through the ratified D9/D10/D11 rulings, the XM8 freeze machinery, and the destination-establishing Authority act this recommendation invites.
- **Concern 1:** R-27 · RC-WS5A-TOOL-BINDING-01 (persona and tool co-execution through canonical Chord provider binding) — OPEN, routing confirmed.
- **Concern 2:** FC-2 (providers-`@` capability/governance representation) — HELD until the Authority confirms the owner; upon confirmation it becomes eligible under FC2-01..FC2-10 for controlled registration with its own identifier.
- **Formal designation note:** R-27's recorded caveat reserves final designation to the destination-establishing Authority act. This assessment returns the recommendation; the Authority's disposition of this review is the natural such act. No ownership is transferred by this document.
- **Alternative recorded:** ECOS GC-07 Provider Governance (future-concern record, NOT commissioned/routed/scheduled — `.fugue/state/ecos/tranche-map.md:1511-1515`) is the only identified alternative lineage and would require cross-programme approval if selected.

---

## AR-D8 · Future-Concern and Programme-State Reconciliation

Concern posture after this review (all statuses verified against the register and FCQR records; no change made by this review):

| Concern | Status |
|---|---|
| R-17 | OPEN — original Level-S tool-work obligation preserved (register :745-758 split record) |
| C-7b | CLOSED with accepted qualification (register :751; FCQR Stream G closure annotation) |
| R-27 · RC-WS5A-TOOL-BINDING-01 | OPEN — routing recommendation returned (AR-D7) |
| R-28 · RC-WS5C-CLUSTER-MULTIPLICITY-01 | OPEN, DEFERRED — registration CONFIRMED (review D-7) |
| R-29 · RC-WS5C-STAGE-MODEL-PROVENANCE-01 | OPEN, DEFERRED — registration CONFIRMED (review D-8) |
| FC-2 | HELD, unregistered — FC2-01..FC2-10 gates govern future registration |
| RC-WS5A-P-1 | OPEN (provider/model authorability) |
| RC-WS5A-P-2 | Preserved narrowed limitation |
| RC-WS5A-P-3 | OPEN (CIET IOValidator integration) |
| RC-WS5A-P-4 | Preserved remaining limitation |
| EMD-04/EMD-06 | UNRESOLVED — journal commission prepared, UNISSUED (J-D8) |
| DOC-WT-006 / DOC-TUT-009 | EVIDENCE-PENDING (unchanged) |

No concern is closed, merged, reassigned, renumbered or absorbed by this review. Programme state: CHORAIS-MVP-ER-01 OPEN AND ACTIVE; WS-5 ACCEPTED AND CLOSED (WS5-A/B/C CLOSED); WS-6 NOT OPENED; no WS-7 programme or tranche opened; ECOS-F:17 independently OPEN AND ACTIVE — all unchanged.

---

## AR-D9 · Governance and Preservation Verification

| Control | Result |
|---|---|
| Instrument recorded verbatim before any act | PASS — `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-EMR-AND-FUTURE-CONCERN-REVIEW-01.md` |
| XM8 manifest digest recomputed this session | PASS — `d04887ddef148c7ae61730e3651115361233331dbcf213e9caa89826eec72641`, membership 398 (fresh recomputation for J-D6; zero drift vs accepted baseline) |
| Manifest modification / re-freeze / protected-file change | NONE performed (review §15) |
| Runtime, frozen-contract or replay-behaviour modification | NONE performed (review §7/§19) |
| ADR-0113 text amended | NO — interpretation recorded as review-level guidance; four compatibility conditions returned (AR-D2) |
| ADR-0162 boundary | PRESERVED — no checkpointing/recovery change; REC-P2 honoured; separation recorded (AR-D2 C-3, review §6) |
| Historical record rewritten | NO — all recording additive and attributable; the EMR-D12 draft-commission name supersession is disclosed additively (J-D8) |
| New record class created | NO — journal record-surface authorisation returned as a required Authority grant (J-D3/J-D8) |
| New `.fugue/work/` population | NONE (review §19) |
| Thirteen standing pauses | ALL IN FORCE (review D-15); pauses #1/#2 recorded as binding on cluster work under R-28 |
| WS-5 closure | PRESERVED |
| WS-6 / WS-7 | NOT OPENED |
| Remote push | NOT PERFORMED, NOT AUTHORISED |
| Commits | NONE (HEAD `6217047b…` unchanged; uncommitted working tree as expected) |

---

## AR-D10 · Authority Completion Recommendation

### Gate matrix

| Gate | Requirement | Result | Evidence |
|---|---|---|---|
| AR-01 | EMR-D1..D12 accepted | **PASS** | Recorded ACCEPTED with verbatim classification preservation (AR-D1) |
| AR-02 | ADR-0113 interpretation recorded | **PASS** | Interpretation recorded; exact P2/P3/P4/P9 text verified verbatim (AR-D2) |
| AR-03 | ADR-0162 boundary preserved | **PASS** | §6 restrictions all honoured; separation conditions recorded (AR-D2 C-3, AR-D9) |
| AR-04 | Journal implementation preparation commissioned | **PASS** | J-D1..J-D8 prepared; draft commission UNISSUED (AR-D3) |
| AR-05 | No runtime implementation performed | **PASS** | No runtime/frozen-contract/replay-behaviour change (AR-D9) |
| AR-06 | FC-D1..D12 accepted | **PASS** | Recorded ACCEPTED with Authority confirmations (AR-D1) |
| AR-07 | R-28 registration confirmed | **PASS** | AR-D4 |
| AR-08 | R-29 registration confirmed | **PASS** | AR-D5 |
| AR-09 | FC-2 held | **PASS** | AR-D6; FC2-01..FC2-10 recorded |
| AR-10 | R-27 overlap preserved | **PASS** | E-2 distinction preserved; no absorption (AR-D6) |
| AR-11 | Provider-binding owner assessment returned | **RETURNED — AUTHORITY DETERMINATION OUTSTANDING** | The owner-resolution return is complete (AR-D7: ONE OWNER, TWO DISTINCT CONCERNS) but per review §16 this gate SHALL NOT be marked PASS merely because the assessment was directed — the Authority's confirmation of the owner determination is the outstanding act |
| AR-12 | Existing programme and tranche states unchanged | **PASS** | AR-D8 |
| AR-13 | Standing pauses preserved | **PASS** | All thirteen IN FORCE (AR-D9) |
| AR-14 | No unauthorised registration or implementation | **PASS** | Only the previously-authorised R-28/R-29 registrations confirmed; nothing new registered or implemented |

**Gates: 13 PASS, 1 RETURNED-PENDING-AUTHORITY-CONFIRMATION (AR-11, by design).**

### Stop-condition check (review §18)

| Condition | Result |
|---|---|
| ADR-0113 binding text conflicts with the interpretation | NOT TRIGGERED — no conflict found (AR-D2); four compatibility conditions returned as the implementation baseline |
| Journal proposal requires implementation to complete its assessment | NOT TRIGGERED — J-D1..J-D8 complete without implementation |
| A frozen contract must be modified | NOT TRIGGERED — none modified; J-D6 records that future modification requires certified-surface determination + re-freeze |
| Replay and recovery ownership cannot be separated | NOT TRIGGERED — separation recorded (C-3) |
| Provider-binding ownership cannot be established without another Authority | NOT TRIGGERED — ownership evidence established from Authority instruments and state-domain records; the recommendation awaits only the Authority's own confirmation act |
| FC-2 registration would duplicate R-27 | NOT TRIGGERED — FC-2 not registered; E-2 distinction preserved |
| Receiving-programme approval missing | NOT TRIGGERED — no registration executed under this review |
| Historical record requires rewriting | NOT TRIGGERED — all recording additive |
| Existing concern silently reassigned | NOT TRIGGERED |
| Standing pause prohibits proposed action | NOT TRIGGERED |
| New tranche or record class required | NOT TRIGGERED — WS-6/WS-7 unopened; record-surface authorisation returned as an Authority grant, not executed |

### Completion recommendation

**COMPLETE — AWAITING TWO AUTHORITY DETERMINATIONS.**

1. **Confirm or overturn the AR-D7 owner recommendation** (ONE OWNER, TWO DISTINCT CONCERNS; owner = CHORAIS-MVP-ER provider-binding and frozen-contract governance). On confirmation: R-27's owner caveat is discharged, and FC-2 becomes eligible under FC2-01..FC2-10 for a controlled registration act.
2. **Issue (or withhold) the journal implementation commission** AUTHORITY-CHORAIS-MVP-ER-01-EMR-ACCEPTED-OUTPUT-JOURNAL-IMPLEMENTATION-01 — draft at J-D8, gated by the AR-D2 compatibility conditions C-1..C-4 and the J-D6 certified-surface/re-freeze requirements.

No further Executor action is required or authorised on the current instruments. WS-6 remains unopened; all thirteen standing pauses remain in force; no remote push.

---

*End of AR-EMR-FC-REVIEW-EVIDENCE-01.*
