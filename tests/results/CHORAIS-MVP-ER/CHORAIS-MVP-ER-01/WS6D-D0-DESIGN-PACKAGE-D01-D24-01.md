# WS6D-D0-DESIGN-PACKAGE-D01-D24-01

**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Phase:** WS6-D, Advanced Collective and Institutional Intelligence — MILESTONE D0, ARCHITECTURAL AND CONTRACT READINESS
**Controlling commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D0-THREE-MODE-COLLECTIVE-DECISION-AND-INSTITUTIONAL-CONTRACT-DESIGN-COMMISSION-01
**Binding addendum:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D0-DECISION-OUTCOME-SCHEMA-SCENA-BINDING-AND-ACCEPTANCE-ADDENDUM-01
**Predecessor evidence:** `WS6D-AP-READINESS-PACKAGE-D01-D17-01.md` (AP01..AP24, D-CAP01..18, ARB-D01..10, AD-1..AD-9, thirteen-pause forecast)
**Executor:** Zed
**Execution model:** FM-M7 Fugue-Fast
**Nature:** EVIDENCE-ONLY DESIGN. No behavioural implementation, no grammar/parser/runtime/Registry/EMR modification, no CCE wiring, no XM8 manifest edit, no standing-pause lift or grant, no FCQR closure/reassignment, no new `.fugue/work/` population, no remote push.

**Both gate populations: D0-G01..G24 and D0-OUT01..OUT24 are evaluated as DESIGN gates per Addendum §8: "A design gate passes when the contract, compatibility approach and proposed acceptance fixture are fully specified. It does not imply implementation."**

---

## D01 — Governing Instrument and Baseline Reconciliation

### Governing instruments

| Instrument | Location | Role for D0 |
|---|---|---|
| AUTHORITY-CHORAIS-MVP-ER-01-WS6CD-TWO-PHASE-SCOPE-RATIFICATION-AND-ARBITER-ASSESSMENT-01 | programme-history | Two-phase WS6-C/WS6-D split; Arbiter framing |
| AUTHORITY-CHORAIS-MVP-ER-01-WS6CD-SCOPE-ALIGNMENT-ALIAS-BINDING-AND-WS6C-DESIGN-READINESS-01 | programme-history | Scope alignment; alias binding ownership |
| AUTHORITY-CHORAIS-MVP-ER-01-WS6C-FINAL-DESIGN-ACCEPTANCE-CANDIDATE-SELECTION-BOUNDARY-AND-IMPLEMENTATION-PROGRESSION-01 | programme-history | CSP boundary fixed as WS6-D design territory; Registry stewardship separation |
| AUTHORITY-CHORAIS-MVP-ER-01-WS6C-FINAL-CLOSURE-AND-WS6D-PROGRESSION-01 | programme-history | ACTIVATED; WS6-D successor scope; WS6-C handover |
| AUTHORITY-CHORAIS-MVP-ER-01-WS6D-IMPLEMENTATION-ENTRY-READINESS-FCQR-AND-STANDING-PAUSE-ASSESSMENT-01 | programme-history | Readiness baseline; AD-1..AD-9 register; pause forecast |
| AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D0-THREE-MODE-COLLECTIVE-DECISION-AND-INSTITUTIONAL-CONTRACT-DESIGN-COMMISSION-01 | programme-history (recorded verbatim with receipt banner this cycle) | CONTROLLING D0 commission |
| AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D0-DECISION-OUTCOME-SCHEMA-SCENA-BINDING-AND-ACCEPTANCE-ADDENDUM-01 | programme-history (recorded verbatim with receipt banner this cycle) | Binding addendum: structured outcomes, WS-3 addressability, OUT gates |

### Starting baseline verification

| Item | Required | Verified |
|---|---|---|
| Repository HEAD | `6217047b1753cb224bf1e887cace9e41903f4dbe` | PASS (verified at entry, mid-cycle and at package assembly) |
| XM8 manifest | `tests/fixtures/mvp/lockdown_manifest.json` | PASS |
| Manifest SHA-256 | `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` | PASS (recomputed at assembly) |
| Membership | 399 | PASS |
| Version / status | X.M.8 / `locked` | PASS |

Both instruments were recorded verbatim in programme-history before any inspection. No stop condition was triggered at any point in this cycle.

---

## D02 — WS6-C Accepted Capability and Qualification Handover

WS6-C is FORMALLY CLOSED WITH RECORDED QUALIFICATIONS. The full handover (capability table, Q1–Q4 qualifications, architectural boundary) is carried by `WS6D-AP-READINESS-PACKAGE-D01-D17-01.md` §D02 and is NOT restated or modified here. The obligations binding D0's design:

1. **Build upon, never replace**, the accepted WS6-C identity and resolution contracts (authored alias identity, PPRST, typed multiple outputs, deterministic agreement, governance/refusal, collective provenance, recorded replay).
2. **Q1** — the accepted EMR journal is in-memory; D0 designs replay from journalled records and does NOT assume durable restart.
3. **Q4** — truthy dissent classification is a bounded convention; D0's CCE adapter inherits it unchanged.
4. **The narrow WS6-C pause #1 exception EXPIRED** and is NOT reusable; WS6-D institutional cognition requires a NEW narrow exception at implementation (D16).
5. **Legacy WS6-C behaviour is a byte-identical compatibility obligation** — mode-absent clusters retain the accepted execution and `runtime.stage.agreement_not_reached` fail-explicit error path unchanged (D04/D22).

---

## D03 — Three-Mode Decision Architecture

The Authority's preferred Option C (three-mode configurable architecture using CCE and Equal-Voice independently) is adopted as the D0 design direction, subject to the contract assessment in D05.

### Mode definitions

| Mode | Semantics | Decision evidence |
|---|---|---|
| `cce_only` | Eligible contributions ranked by the CCE consensus engine (`ConsensusEngine.aggregate()`); veto evidence preserved; ranked outcome or explicit non-convergence | `evaluations.cce` |
| `equal_voice` | Eligible members' typed decision values evaluated under the accepted WS6-C agreement model (`unanimous_agreement` / `majority_agreement`); abstention-excluded denominator preserved | `evaluations.equal_voice` |
| `both` | Both evaluations execute independently; results compared through an explicit typed decision projection (D07); incompatible outcomes preserved as `MODEL_CONFLICT`; only an authorised conflict-resolution procedure (D09) reconciles them | `evaluations.cce` + `evaluations.equal_voice` |

### Binding rules (commission §3, §11 D-6)

- **CCE-Only:** a highest-ranked contribution SHALL NOT become an institutional decision without an authorised `ranking_policy` selection contract. The engine's `selected_persona_id` is treated by the adapter as RANKING EVIDENCE ONLY (D05).
- **Equal-Voice:** first_non_empty compatibility preserved for legacy agreement; typed equality preserved; explicit abstention and dissent preserved; 50/50 → `DEADLOCK` with no tie-break, no random selection, no implicit Arbiter, no fallback to first_non_empty.
- **Both:** CCE ranking SHALL NOT silently override Equal-Voice agreement; Equal-Voice majority SHALL NOT silently override a binding governance veto; the two models' outcomes remain independently attributable at all times.
- **One outcome contract:** all three modes produce the single versioned collective-outcome object (D19).

---

## D04 — Cluster/Configuration Authoring and Precedence Contract

### Carriage contract (proposed)

The decision mode is selectable **per authored cluster** — never globally imposed. D0 proposes carriage via a new closed-vocabulary sub-block of the existing `consensus_behaviour` mechanism (the M6 `consensus_behaviour.agreement` precedent), conceptually:

```
consensus_behaviour:
  collective_decision:
    mode: cce_only | equal_voice | both
    equal_voice:
      procedure: majority_agreement | unanimous_agreement
      decision_field: <authored field name, e.g. verdict>
    cce:
      ranking_policy: <referenced policy id>
    decision_projection:
      field: <field name>
      comparison: typed_exact
    conflict_resolution:
      strategy: fail_explicit | bounded_deliberation | appointed_arbiter | escalation
      arbiter: <authored member alias or null>
      max_rounds: <non-negative integer>
```

**Mandatory configuration requirements (commission §4.1) — all satisfied:**

| Requirement | Design answer |
|---|---|
| Mode explicit when WS6-D behaviour requested | `mode` is mandatory inside `collective_decision`; absent `collective_decision` → legacy WS6-C behaviour |
| Unknown modes fail before dispatch | Pre-dispatch validation against the closed three-value vocabulary |
| Incomplete mode-specific configuration fails explicitly | e.g. `both` without `decision_projection`, or `appointed_arbiter` without a resolvable `arbiter` reference → INVALID_CONFIGURATION pre-dispatch failure |
| Deterministic precedence | Documented single precedence: programmatic `config["collective_decision"]` > authored `consensus_behaviour.collective_decision` carriage; conflicting or duplicated sources fail explicitly, never silently merge |
| No silent conflict between declaration and configuration | Explicit failure on contradiction |
| Mode in provenance | `decision_mode` carried in the outcome object (D19) and the journalled record (D23) |
| Survives lowering and replay | Authored carriage flows through Effective IR/PPRST; replay reconstructs from journalled records without re-derivation |
| Legacy clusters unchanged | No `collective_decision` → accepted WS6-C path byte-identical (G03) |

**Certified-surface note (recorded honestly):** whether the existing `consensus_behaviour` closed vocabulary is exhaustively validated determines whether authored carriage of a new sub-block requires a validator/effective-builder surface change. The D17 schedule lists both possibilities; the programmatic `config["collective_decision"]` compatibility input permits implementation-entry testing either way. A dedicated grammar field is a separately authorised future surface and is NOT proposed here. This is an Authority decision point (Appendix D, AD-6 extension).

---

## D05 — CCE Input/Output and Adapter Assessment

Contracts verified directly from `cognition/engine/contracts.py` (authoritative doc: `docs/design/chorais/cognition-engine-api.md`).

### Engine contracts (verified)

| Type | Fields |
|---|---|
| `PersonaExecutionResult` | `persona_id`, `output_payload`, `metadata`, `confidence`, `dissent`, `trace_event_ids`, `behaviour_state`, `effective_weights`, `propagated_metadata`, `model_version`, `score` |
| `ExecutionContext` | `execution_id`, `request_id`, `input_payload`, `user_intent`, `risk_level`, `cluster_type`, `governance`, `determinism_seed`, `routing_metadata`, `metadata` |
| `ConsensusResult` | `ranked_persona_ids`, `ranked_candidates`, `veto_triggered`, `dissent_ratio`, `aggregation_mode`, `rationale`, `scores`, `selected_persona_id`, `metadata` |

Engine semantics (`cognition/consensus/engine.py`, XM8-pinned `e0ce4ec9…`, UNWIRED): deterministic sort key `(-score, dissent, persona_id)`; `score = result.score or result.confidence or 0.0`; **`veto_triggered = dissent_ratio > 0.66` (HARD-CODED)**; `selected_persona_id = None` on veto else `ranked[0]`; raises `ConsensusComputationError` on empty results / unknown `persona_id`. Docstring falsely claims a `NotImplementedError` skeleton — divergence already recorded in the readiness cycle; NOT corrected here (evidence-only).

### Adapter requirements (design)

| Gap | Adapter design |
|---|---|
| Engine keyed by `persona_id` | Map the WS6-C stable logical member id (`member_id`) as `persona_id`; alias and `output_index` carried in candidate `metadata` |
| Per-output-index candidates | R-28 members with multiple materialised outputs produce one `PersonaExecutionResult` per output index; each candidate's metadata records `{logical_member_id, output_index}` |
| Dataclass construction | `PersonaExecutionResult` built from WS6-C member results (`output_payload` from the typed output; `dissent` from the accepted truthy-field convention, Q4; `score`/`confidence` from authored/produced evidence; missing → `0.0` per engine fallback) |
| `ExecutionContext` construction | From the live execution context (`execution_id`, `request_id`, `input_payload`, governance profile, `determinism_seed`) |
| **No typed decision values in `ConsensusResult`** | The projection layer (D07) maps the ranked candidate to its typed decision value via the authored `decision_projection.field` |
| **No member/output identity linkage in result** | Restored in adapter evidence from candidate metadata — never inferred |
| **Hard-coded veto 0.66** | Treated as frozen engine behaviour; authored veto configuration is an adapter-level governance question or a separately authorised engine change. Recorded as a frozen-contract finding; NOT modified |
| **`selected_persona_id` implies top-rank selection** | Conflicts with commission §3.1. Adapter treats it as ranking evidence only; `DECIDED` requires the authored `ranking_policy` contract (D09 precedence) |
| Empty results / unknown id | `ConsensusComputationError` classified per D22 — invalid execution input, not valid non-convergence |

### D05-A — Candidate Multiplicity and Member-Participation Separation (Amendment 01, mandatory clarification)

The CCE engine is persona/document-oriented; WS6-C identity is member-instance-oriented. The adapter maps `logical_member_id → persona_id` and emits one `PersonaExecutionResult` per materialised output index (R-28). Without an explicit contract, a member producing three documents would silently gain three times the influence of a member producing one. The adapter therefore separates three operations and enforces member-level influence:

| Operation | Level | Rule |
|---|---|---|
| Ranking individual output candidates | DOCUMENT | Multiple outputs per member are legitimate ranking candidates; ranking determines which DOCUMENT ranks, never how much a member counts |
| Counting eligible member participation | MEMBER | Each eligible member contributes exactly one participation count per decision evaluation, regardless of output multiplicity |
| Evaluating collective agreement | MEMBER | Equal-Voice evaluates one typed decision value per member; candidate multiplicity never alters member weighting |

Adapter invariants (mandatory at implementation; INV-M1..M5):

- **INV-M1** — per decision evaluation, `member_participation_count[member] == 1` for every eligible member; violations fail explicitly (adapter validation), never silently.
- **INV-M2** — the engine's `dissent_ratio` is document-level by construction (computed over the result list it receives); the adapter ADDITIONALLY computes the member-level dissent ratio with per-member dissent DEDUPLICATED (a member dissenting in any of its outputs counts once), and the member-level ratio is authoritative for the `VETOED` classification. Both ratios are recorded in the outcome (`dissent_ratio_document_level` = engine value, `dissent_ratio_member_level` = authoritative governance value). The engine stays frozen; no engine change is required.
- **INV-M3** — the decision-value projection is member-level: per-output decision values are reconciled to exactly one typed value per member under the authored rule; where reconciliation is impossible the member is excluded with reason (`missing` / `unreconcilable decision field`), never double-counted.
- **INV-M4** — candidate multiplicity affects CCE ranking only. INV-M1..M3 hold for `cce_only` and `both` modes; Equal-Voice member weighting is invariant to output count by construction.
- **INV-M5** — the outcome records BOTH `eligible_member_count` and `candidate_count` (per evaluation where applicable) so downstream inspection can detect any divergence; the journalled record preserves both.

Fixture **F24** (Amendment 01): a member with three materialised outputs in a `both`-mode cluster — expected: 3 ranking candidates, participation count 1, at most one dissent classification, member weighting identical to a single-output member.

### O-R10 and pause #5 boundary (G20)

Option C (all modes using CCE) **requires engine wiring** → conditional pause #5 exception AND a separate explicit O-R10 activation-authority act. Equal-Voice alone (the WS6-C runtime-local model) requires neither. No wiring is authorised or performed by D0. This reconciles AD-1/AD-3 (Appendix D).

---

## D06 — Equal-Voice Compatibility Contract

- **first_non_empty compatibility:** the accepted WS6-C `first_non_empty` route remains the legacy default; Equal-Voice majority/unanimity semantics reuse the accepted WS6-C agreement evaluation logic unchanged.
- **Typed equality:** decision values compared under typed equality exactly as WS6-C `selected` typing (`"null"|"boolean"|"integer"|"number"|"string"|"object"|"array"`).
- **Eligibility:** the WS6-C eligible non-abstaining population; abstentions excluded from the denominator (accepted WS6-C majority model), preserved unless a separately authorised procedure defines otherwise.
- **Abstention and dissent:** explicit abstention counted (`abstained_count`); dissent preserved as attributable evidence (`dissent_references`).
- **Non-convergence:** where agreement is not reached, Equal-Voice returns a valid non-converged outcome (D08/D19) — never a fabricated decision, never (for mode-enabled clusters) a runtime error.
- **decision_field:** the authored `decision_field` names the typed output field evaluated; members lacking the field are classified per the projection rules (D07), never silently excluded.

---

## D07 — Shared Decision Projection

CCE ranks candidates; Equal-Voice evaluates typed values. Both must map onto one typed decision representation:

```
decision_projection:
  field: <field name>          # e.g. verdict
  comparison: typed_exact      # closed vocabulary; only typed_exact in v1.0
```

### Design determinations

| Question | Determination |
|---|---|
| How a CCE-ranked contribution maps to a typed value | The ranked candidate's `output_payload[field]` is extracted and typed under the WS6-C typing convention; the projection record carries `{selected_member_id, selected_output_index, value, value_type}` |
| Same decision schema for all eligible contributions | YES — contributions lacking the projection field are classified as missing-decision-field (recorded per member as excluded-with-reason); they do not abort the evaluation |
| Missing decision fields | Recorded in `evaluations.*.missing_decision_fields` (member + reason); excluded from the eligible decision population, not silently dropped |
| Incompatible typed values | In `both` mode, incompatible typed values between models → `MODEL_CONFLICT` (values preserved); within Equal-Voice, distinct typed values are simply competing groups (D08) |
| Ranking ties | Preserved as ranking evidence (`ranked_candidates` with equal scores); outcome classified per D08 (`NO_AGREEMENT` / `cce_ranking_tie`), never resolved silently |
| Ranked candidate → member/output identity | Via adapter candidate metadata `{logical_member_id, output_index}` (D05) |
| Projection evidence journalled | The full projection record is carried in the outcome object and journalled with it (D23) |

**No natural-language similarity or inferred semantic agreement is authorised** — `typed_exact` is the only v1.0 comparison; any future comparison strategy is a separate Authority act.

---

## D08 — Deadlock, Tie and Non-Convergence Semantics

### Equal-Voice 50/50 deadlock (G08; binding)

A two-way tie under majority agreement (1v1, 2v2, 3v3) → **`DEADLOCK`**:
- No arbitrary tie-break; no first-member selection; no silent majority rounding; no random selection; no implicit Chairman casting vote; no implicit Arbiter appointment.
- Abstention-excluded denominator preserved (WS6-C behaviour).
- The outcome preserves both competing groups with counts (D19 `evaluations.equal_voice.groups`).

### CCE unresolved outcomes (G09)

| Condition | Outcome | Reason code |
|---|---|---|
| Equal highest-ranked scores | `NO_AGREEMENT` | `cce_ranking_tie` |
| Missing/invalid ranking evidence | `NO_AGREEMENT` | `cce_ranking_evidence_invalid` |
| Insufficient candidate population | `NO_AGREEMENT` | `cce_insufficient_candidates` |
| Dissent-ratio veto (engine >0.66) | `VETOED` | `cce_dissent_veto` |
| Unavailable ranking policy | `NO_AGREEMENT` | `cce_ranking_policy_unavailable` |

**A CCE tie SHALL NOT be treated as Equal-Voice deadlock** — the two models have different semantics (commission §7.2); reason codes keep them independently attributable.

### Both-mode conflict taxonomy (G06/G10)

| Condition | Outcome |
|---|---|
| Equal-Voice cannot decide (tie/insufficient) while CCE ranking is valid | `DEADLOCK` (agreement deadlock), CCE evidence preserved |
| CCE cannot identify an authorised ranked outcome while Equal-Voice decides | `NO_AGREEMENT` (ranking ambiguity), Equal-Voice evidence preserved |
| Both models produce valid but incompatible outcomes | `MODEL_CONFLICT` — values from both preserved, no silent preference |
| An authorised blocking condition prevents decision | `VETOED` |

Each remains independently attributable through its evaluation sub-object and reason code.

---

## D09 — Conflict-Resolution Strategies and Precedence

### Strategies

| ID | Strategy | Conditions |
|---|---|---|
| CR-1 | `fail_explicit` | DEFAULT. Returns the valid non-converged outcome unchanged |
| CR-2 | `bounded_deliberation` | Requires authored round ceiling, governance revalidation per round, explicit termination, round-state provenance (D12). No uncontrolled retry |
| CR-3 | `appointed_arbiter` | Only under an explicit appointment contract (D10); no appointment inferred from persona name |
| CR-4 | `escalation` | Refers the unresolved decision to a separately authorised authority; never fabricates a completed decision |

### Proposed precedence contract (design decision per commission §8)

1. **Governance refusal** — error/refusal class; never disguised as a legitimate tie or non-convergence.
2. **Binding veto** — `VETOED` (authorised veto evidence preserved).
3. **Successful compatible decision** — `DECIDED` (both models agree, or single-mode decision reached under its authorised selection contract).
4. **Model conflict** — `MODEL_CONFLICT` (before any deliberation/arbitration, so conflict is inspectable first).
5. **Agreement deadlock / ranking ambiguity** — `DEADLOCK` / `NO_AGREEMENT` as classified (D08).
6. **CR-2 bounded deliberation** — if authored and ceiling not exhausted; exhaustion → `CEILING_EXCEEDED`.
7. **CR-3 appointed Arbiter adjudication** — if appointed and available; unavailable → `AUTHORITY_UNAVAILABLE`.
8. **CR-4 escalation** — `ESCALATED` with escalation reference.
9. **Final unresolved** — the non-converged outcome stands (CR-1 default).

The exact ordering above is D0's proposed contract for Authority ratification; it is not an implemented rule. INVALID_CONFIGURATION and governance refusal remain pre-dispatch/execution failures (D22), not outcomes.

---

## D10 — Arbiter Appointment and Institutional Authority (G14)

| Contract element | Design |
|---|---|
| Identity | An **authored member reference** (`conflict_resolution.arbiter` = authored member alias) |
| Appointment | Validated pre-dispatch: alias resolves to an eligible member; appointment is explicit and authored; **no member gains privilege because its persona name is "Arbiter"** (binding boundary) |
| Authority limits | Declared in the authored `conflict_resolution` contract: which conflict classes the Arbiter may resolve, and the admissible resolution values |
| Decision rationale | Preserved in the outcome (`resolution.arbiter.rationale`) |
| Governance refusal | The Arbiter remains subject to governance refusal; refusal is not overridden by appointment |
| Adjudication evidence | `{appointed_authority_identity, authority_contract, action, result, rationale, escalation_reference, governance_evidence}` (D23) |
| Unavailability | Missing, ineligible, refused or failed Arbiter → `AUTHORITY_UNAVAILABLE` outcome (fail-explicit; no default adjudication mechanism is introduced) |
| PPRST carriage | Appointment carried through Effective IR/PPRST as authored contract data; logical member identity remains the stable reference |
| Standing pauses | Institutional adjudication is pause #1 territory — implementation requires the NEW narrow WS6-D exception (AD-2); D0 grants nothing |

---

## D11 — Chairman Procedural Role/Facet (G15)

The Authority's preferred design is adopted: Chairman is a **procedural role/facet**, optional, authored.

A Chairman MAY: convene deliberation rounds; enforce procedural ceilings; manage authored deliberation order; record procedural outcomes.

A Chairman SHALL NOT automatically: cast a deciding vote; override agreement; exercise veto; appoint an Arbiter; escalate institutional authority. Any such capability requires an explicit authored and authorised contract.

Representation: an authored cluster-level declaration carried with the `collective_decision` configuration (e.g. `chairman: <member alias>`), validated like Arbiter appointment; procedural actions appear in the outcome's resolution/evidence blocks (OUT16). Clusters without appointment preserve accepted WS6-C semantics unchanged. No Chairman surface exists anywhere today (readiness finding) — this is wholly new design.

---

## D12 — Multi-Round Deliberation and Ceilings (G17)

- **Round identity:** the per-document provenance identity extends to `{member_id, output_index, round_index}` — additive to the accepted `{member_id, output_index}` WS6-C identity, which remains valid for single-round executions.
- **Round ceiling:** authored `max_rounds`; zero means no deliberation rounds permitted (matches the conceptual contract's `max_rounds: 0` default posture).
- **Governance revalidation:** every round revalidates governance before execution; ceilings-before-fan-out discipline preserved.
- **Explicit termination:** rounds terminate on decision, authorised resolution, exhaustion, or an authored termination condition; **no uncontrolled retry**.
- **Exhaustion:** `CEILING_EXCEEDED` — a valid non-converged outcome preserving all round evidence.
- **Round-state provenance:** each round's evaluations, revisions and attributed dissent carried in the outcome/journal (D23; OUT09/OUT23 apply per round).

---

## D13 — Predicate-Filtered uses and CSP (G18)

The accepted WS6-C boundary is preserved: **Registry stewardship / candidate discovery / predicate filtering / Candidate Selection Process are four distinct operations**, with governance authoritative over all four.

| Design element | Determination |
|---|---|
| Predicate-ready `uses` syntax | PROPOSED ONLY (e.g. a predicate-bearing form of `usesEntry`) — requires a grammar extension, which is a separately authorised future certified surface. D0 specifies the contract, not the syntax token |
| Predicate type checking | Authored predicates typed against Registry object metadata; type mismatch fails explicitly before discovery |
| Registry resolver compatibility | Registry untouched; predicates are consumer-side (readiness D-CAP10 finding: `uses` grammar is exact-name@version only) |
| Multi-object Candidate Sets | PPRST reserved fields already exist and are ready (readiness finding): `MEMBER_RESOLUTION_RESERVED_PREDICATES`, `MEMBER_RESOLUTION_SELECTION {"policy":"authored_exact_ref","policy_version":1}` |
| Candidate ordering | Deterministic, defined by the referenced selection policy — never inline ranking |
| Referenced selection-policy identity | `{policy, policy_version}` in PPRST; version-pinned |
| Deterministic selection | Same inputs → same Candidate Set → same selection, always |
| Ambiguous-selection failure | Explicit failure; no silent random selection, no implicit first-match (explicit restriction) |
| Resolution-event integrity | Resolution events recorded with candidate-set evidence and policy identity (D23) |
| PPRST compatibility | `ws6c-member-registry:1.0` schema unchanged; reserved fields activated by WS6-D implementation, not by D0 |
| Historical replay | Replay uses journalled resolution events; **no rediscovery** (D23) |
| Explicit restrictions honoured | No Registry modification; no general CSP execution; filtering (eligibility restriction) never conflated with ranking (policy application) |

---

## D14 — PPRST Identity and Resolution Compatibility (G19)

- `ws6c-member-registry:1.0` and Strategy-A stable logical member IDs (SHA-256 over programme scope + stage identity + authored symbol) remain the identity foundation for all three decision modes, rounds and institutional roles.
- The dormant-by-design PPRST reserved fields (predicate, selection, recovery `{"rediscovery_permitted":false}`) are the designated carriage for WS6-D discovery/selection/recovery semantics — activated at implementation, unchanged in D0.
- Resolution-event provenance extends the accepted collective provenance; multi-round identity per D12; institutional roles reference the same stable member identities (no parallel identity system is introduced).
- Q1 preserved: all PPRST/replay design remains within the in-memory journal; durable restart is out of scope (AD-9).

---

## D15 — Institutional Provenance and EMR Replay (G21)

- **Journal:** the accepted collective-result journal records (keyed `(execution_id, stage_id, decision_procedure)`) extend to a versioned collective-outcome record (D23) carrying the serialised outcome object including decision mode, status, evaluations, resolution and institutional evidence.
- **Replay:** recorded replay reconstructs multi-round, institutional and non-converged outcomes **from journalled records only — zero additional provider calls, no Registry rediscovery, no re-derivation** (OUT23). Historical WS6-C replay is unaffected.
- **Tamper/missing-record rejection:** the accepted replay-contract disciplines apply unchanged to the new record class.
- **Limitation preserved:** the journal remains in-memory (Q1); durable cross-process restart is NOT established by this design and is explicitly out of WS6-D scope (AD-9).

---

## D16 — FCQR and Standing-Pause Reconciliation (G20; D14 of the readiness register)

### FCQR statuses — PRESERVED, no closure/reassignment/renumbering

| Concern | Status (unchanged) | WS6-D D0 relationship |
|---|---|---|
| R-17 | OPEN | RETAIN OPEN — Level-S tool-work obligations; outside WS6-D (readiness allocation) |
| R-27 | OPEN | DEPENDENCY ONLY — round tooling dependency for multi-round deliberation (D12); implementation stays with the frozen-contract owner |
| R-28 | CLOSED | ALREADY CLOSED — closure verified valid; NOT reopened |
| R-29 | OPEN | DEPENDENCY ONLY — stage/member-level model provenance; WS-7 destination |
| R-30 | OPEN | DEFER TO SUCCESSOR — provider-identity representation |
| RC-WS3D-1 | DEFER | SHALL-NOT-BE-ABSORBED respected (recovery/rebinding outside WS6-D) |
| All other positions | As recorded in readiness D10 | Unchanged; the readiness package's complete ~63-position allocation remains authoritative |

### Thirteen standing pauses — ALL RETAINED, none lifted or excepted by D0

The readiness inventory (T = 1 mandatory + 1 conditional; F = 0, P = 3 (#1, #2, #5), R = 10; F + P + R = 13 ✓) remains the authoritative planning forecast. D0-specific posture:

- **Pause #1:** a NEW narrow WS6-D institutional-cognition exception is required **at implementation** (Arbiter adjudication, Chairman procedural activity, both-mode institutional resolution). The expired WS6-C exception is NOT reusable. **Not requested or granted here.**
- **Pause #2:** continuing-use permission assessed sufficient; no new activation authority needed for D0 design.
- **Pause #5:** conditional — required only if CCE integration proceeds (commission-preferred Option C makes this likely), alongside the separate O-R10 act. **Not requested or granted here.**
- **O-R10:** two separate requirements confirmed — (a) wiring requires its own authority event; (b) a separate explicit activation-authority act is required. Equal-Voice-only execution needs neither; both-mode/CCE-Only needs both.
- The remaining ten pauses operate as disciplines; none blocks D0 evidence work.

---

## D17 — Certified-Surface and XM8 Impact Schedule (G22) — PROPOSED ONLY

No surface is modified by D0. Current values XM8-pinned (digests independently recomputed in the readiness cycle; unchanged, HEAD `6217047b…` verified):

| Surface | Pinned digest | WS6-D implementation impact (forecast) | Alternative avoiding change? |
|---|---|---|---|
| `chorais/runtime/stage_executor.py` | `765b3518…` | Collective-outcome emission (additive outputs key, M6 precedent L4497–4504), mode resolution, outcome construction, WS-3 addressing of the new object | None — core integration surface |
| `chorus`/runtime agreement path | (within stage_executor) | Mode-enabled branch; legacy path byte-identical | Legacy path untouched by design |
| `chord/ir/effective_builder.py` | `65b7096e…` | Carriage of `consensus_behaviour.collective_decision` (and Arbiter/Chairman declarations) into Effective IR/PPRST | Programmatic config input avoids it for early milestones, at the cost of authored provenance |
| `chord/parser/*`, `chord/grammar/Chord.g4`, `spec/chord.ebnf` | `8d3d3ea3…` (g4) | NO grammar change in the D0 contract — closed-vocabulary sub-block rides existing `consensus_behaviour` carriage; predicate `uses` syntax is a separate future surface | Deferred to separate authority |
| `chorais/runtime/accepted_output_journal.py` | `d3f6394a…` | New versioned collective-outcome record class (D23) | None |
| `chorais/runtime/replay_contract.py` / `replay_harness.py` | `6ae005a0…` / `a73b397d…` | Replay of the new record class; tamper/missing-record rules extended | None |
| `cognition/consensus/engine.py` | `e0ce4ec9…` | **UNTOUCHED** under Option C adapter design; any authored-veto threshold change would be a separate authorised engine modification | Adapter keeps engine frozen |
| `chorais/runtime/persona_executor.py`, `chorus_executor` | `12490bbe…` / `3867767d…` | Expected untouched | — |

Any future implementation produces new pinned drift requiring an interim ledger plus an authority-owned re-freeze (accepted preservation discipline). No proposed schedule is approved by D0.

---

## D18 — Deterministic, Negative-Path and Live Acceptance Plan (G23)

- **Deterministic:** the full fixture population of D21 runs provider-free where the scenario permits (recorded replay) or against recorded/simulated outputs for evaluation-only scenarios; deterministic sort keys and typed equality make every outcome reproducible.
- **Negative-path classification:** every fixture carries an expected classification — valid collective outcome (including non-converged) vs execution failure vs governance refusal vs INVALID_CONFIGURATION (pre-dispatch). The OUT matrix's distinctions (OUT05/OUT12/OUT21/OUT24) are covered.
- **Live conformance:** governed live LLM tests follow the accepted WS5/WS6 LIVE-G discipline and are deferred to the implementation runbook's live milestone (D7-equivalent); D0 prepares the plan, executes nothing.
- **No full-suite rerun is proposed solely for design or (later) preservation-only edits** — the accepted preservation discipline applies.
- **Replay determinism:** replay of journalled unresolved outcomes reproduces status/evidence with zero provider calls (OUT23) — a mandatory acceptance assertion.

---

## D19 — Versioned Collective Outcome Schema (OUT01..OUT06, OUT07..OUT14)

### Schema version

`ws6d-collective-outcome:1.0` — versioned per the addendum; field names and serialisation validated against frozen WS-3 semantics below.

### Central frozen-contract finding (addendum §11 Q3/Q6 — explicit null is NOT representable)

Verified against the frozen WS-3 walk (`stage_executor.py` `_ws3b_resolve_stage_outputs` / `_lookup_path`, ~L6047): **an explicit `null` at ANY path position resolves as `binding.reference.unresolved_path` ERROR.** Explicit null is NOT distinguishable from a missing field under frozen public binding semantics. The addendum's illustrative JSON (`"value": null`, `"selected_member_id": null`, `"cce": null`, `"journal_reference": null`, `"decision_field": null`-style absentees) would therefore be UNADDRESSABLE at exactly the paths the addendum requires.

**D0 design rule (validated deviation, permitted by addendum §2.1 "Field names and serialisation remain subject to D0 design validation"):** within `collective_outcome`, **optional-null fields are OMITTED, never emitted as null; key presence = presence.** Discriminators carry the absence semantics:

- `decision.reached: false` + `value_present: false`, `decision.value` OMITTED.
- Model evaluations: `evaluations.cce` OMITTED in `equal_voice` mode; in `both` mode both keys always present with `evaluated: true|false` distinguishing unevaluated from evaluated-with-no-decision.
- `resolution.arbiter` present only when an Arbiter acted; `evidence.journal_reference` present only when journalled.

A proposed change to the WS-3 walk to make explicit null resolvable would alter public binding semantics and the WS6-C baseline — recorded as proposed new Authority decision **AD-10, recommendation: DECLINE** (Appendix D).

### Contract schema (validated design)

```json
{
  "schema_version": "ws6d-collective-outcome:1.0",
  "decision_mode": "equal_voice",
  "decision_status": "DEADLOCK",
  "decision": {
    "reached": false,
    "value_present": false,
    "selected_member_id": "m-b7f3…",
    "selected_output_index": 0
  },
  "reason": {
    "code": "equal_voice_tie",
    "description": "No decision value exceeded the required majority threshold."
  },
  "evaluations": {
    "equal_voice": {
      "procedure": "majority_agreement",
      "decision_field": "verdict",
      "eligible_count": 4,
      "abstained_count": 0,
      "threshold": {"type": "strict_majority", "required_count": 3},
      "groups": [
        {"value": "APPROVE", "value_type": "string", "count": 2,
         "member_references": ["m-a1…", "m-c3…"]},
        {"value": "REJECT", "value_type": "string", "count": 2,
         "member_references": ["m-b7f3…", "m-d4…"]}
      ],
      "missing_decision_fields": []
    }
  },
  "resolution": {
    "strategy": "fail_explicit",
    "attempted": false,
    "result": "unresolved"
  },
  "evidence": {
    "member_references": ["m-a1…", "m-b7f3…", "m-c3…", "m-d4…"],
    "dissent_references": ["m-b7f3…"],
    "round_index": 0
  }
}
```

Note: `selected_member_id`/`selected_output_index` above illustrate that when a ranking/selection produced a candidate identity without a reached decision (e.g. CCE-only ranking tie), the identity evidence may be present while `decision.reached` is false — the addendum's requirement that `reached = false` prohibits a successful **decision value** is satisfied because `value_present` is false and `decision.value` is omitted. Where no candidate identity exists, those keys are omitted.

### Closed decision-status vocabulary (OUT03)

`DECIDED` / `NO_AGREEMENT` / `DEADLOCK` / `MODEL_CONFLICT` / `VETOED` / `ESCALATED` / `AUTHORITY_UNAVAILABLE` / `CEILING_EXCEEDED`.

**INVALID_CONFIGURATION is EXCLUDED from the vocabulary** — it is a pre-dispatch contract/execution failure (frozen error taxonomy applies), not a collective outcome (commission §6.1 distinction; OUT24).

### Invariants (OUT02..OUT06, OUT24)

1. `decision.reached = false` → `value_present = false` and `decision.value` omitted. No decision value is ever fabricated.
2. `decision.reached = true` → `value_present = true`, `decision.value` + `decision.value_type` present (WS6-C typing convention; typed values preserved without stringification — OUT04).
3. `decision_status = DEADLOCK` (etc.) with correct evaluation → `execution_status` remains `"success"` for mode-enabled clusters (OUT02; D22).
4. `decision_mode = both` → both `evaluations.equal_voice` and `evaluations.cce` present (OUT09).
5. Omitted vs present model evaluation distinguishes not-evaluated from evaluated-no-decision (addendum §2.2 invariant 4, via the omission/`evaluated` design).
6. Invalid authored configuration fails before dispatch; governance refusal is never disguised as a legitimate tie (OUT12/OUT21).
7. Typed values preserved; no stringification (OUT04).
8. Optional-null fields omitted, never null (the WS-3 finding rule).

---

## D20 — Calling-Scena WS-3 Binding Contract (OUT17..OUT21, OUT24)

### Root addressing (addendum §4)

`${stages.<stage>.collective_outcome}` is a **new additive key in the cluster stage's outputs dict** — exactly the M6 `agreement`-key precedent (`stage_executor.py` L4497–4504: `if agreement_evidence is not None: outputs["agreement"] = agreement_evidence`). All required references resolve through the existing single WS-3 resolver and `stages.` root walk — **no second binding resolver is introduced** (OUT24; addendum §6 mandatory rules):

```
${stages.Deliberate.collective_outcome}
${stages.Deliberate.collective_outcome.decision_status}
${stages.Deliberate.collective_outcome.decision.reached}
${stages.Deliberate.collective_outcome.decision.value}          # present only when reached
${stages.Deliberate.collective_outcome.reason.code}
${stages.Deliberate.collective_outcome.evaluations.equal_voice}
${stages.Deliberate.collective_outcome.evaluations.cce}         # present in cce_only/both
${stages.Deliberate.collective_outcome.evaluations.cce.ranked_candidates}
${stages.Deliberate.collective_outcome.evaluations.equal_voice.groups}
${stages.Deliberate.collective_outcome.evaluations.equal_voice.abstained_count}
${stages.Deliberate.collective_outcome.evidence.dissent_references}
${stages.Deliberate.collective_outcome.evidence.journal_reference}
${stages.Deliberate.collective_outcome.decision.selected_member_id}
${stages.Deliberate.collective_outcome.decision.selected_output_index}
${stages.Deliberate.collective_outcome.resolution.result}
${stages.Deliberate.collective_outcome.resolution.arbiter.rationale}   # when an Arbiter acted
```

### Binding semantics (addendum §6)

| Rule | Design |
|---|---|
| Typed object, nested addressable | `collective_outcome` is a plain nested mapping; the existing walk resolves nested paths |
| Arrays zero-indexed | Existing semantics apply (e.g. `groups.0.value`) |
| Missing fields fail explicitly | Absent optional keys produce the loud `binding.reference.unresolved_path` — this IS the absence contract (D19 finding) |
| Non-convergence never fabricates a value | Invariant 1 |
| Explicit null vs missing | Indistinguishable under frozen semantics → omission design; Scena branches on `decision.reached` / `value_present` (Q3/Q4) |
| Backward compatibility | `selected.value`, `members.<alias>.outputs.<index>.<field>`, and `agreement` references untouched and unaffected (OUT20, Q11) |
| No second resolver, no silent first_non_empty fallback | Single authoritative resolver; no fallback |

### Downstream-consumer contract

A downstream Scena distinguishes decision status, decision value (when present), non-convergence reason, evaluations, resolution and evidence through the references above (addendum §1). **A missing `decision.value` reference resolves as an explicit binding failure — never as an approved decision value** (addendum §6.2 binding-downstream rule).

### Institutional resolution references (addendum §5.5)

When an authorised Arbiter or Chairman participates, the outcome exposes appointed-authority identity, applicable authority contract, resolution action, resolution result, rationale, escalation reference and governance evidence under `resolution.arbiter.*` / `resolution.chairman.*` (D10/D11/D23). Exact nesting as specified above; fixture OUT15/OUT16 cover it.

---

## D21 — Non-Convergence and Deadlock Fixture Specification (OUT07..OUT14, OUT21..OUT23)

Fixture population F01–F24: the twenty Addendum §9 scenarios (F01–F20), plus F21–F23 (legacy compatibility and bounded-deliberation cases) and the Amendment 01 additions F07a (abstention-adjusted tie) and F24 (multi-output member participation). Each: authored cluster/config, expected decision_status, expected key presence/omission, negative-path classification, and (where applicable) expected replay behaviour. Identities illustrative.

| # | Fixture | Mode | Expected outcome (status / reason.code) | Negative-path class |
|---|---|---|---|---|
| F01 | CCE-Only successful ranking | cce_only | `DECIDED` under authored ranking_policy | — |
| F02 | CCE-Only ranking tie | cce_only | `NO_AGREEMENT` / `cce_ranking_tie` | Valid non-convergence |
| F03 | CCE veto (dissent_ratio > 0.66) | cce_only/both | `VETOED` / `cce_dissent_veto` | Valid non-convergence |
| F04 | Equal-Voice unanimous | equal_voice | `DECIDED` (unanimous_agreement) | — |
| F05 | Equal-Voice strict majority | equal_voice | `DECIDED` (majority_agreement) | — |
| F06 | Equal-Voice 50/50 deadlock (2v2) | equal_voice | `DEADLOCK` / `equal_voice_tie`; both groups preserved; execution success | Valid non-convergence |
| F07 | Abstention-adjusted majority (2 approve / 1 reject / 1 abstain; non-abstaining denominator 3) | equal_voice | `DECIDED` — APPROVE holds strict majority 2/3; abstentions excluded from the denominator | — |
| F07a | Abstention-adjusted tie (1 approve / 1 reject / 2 abstain; non-abstaining denominator 2) — Amendment 01 correction of the original F07 figures | equal_voice | `DEADLOCK` / `equal_voice_tie` — neither competing value exceeds 1/2 of the non-abstaining population | Valid non-convergence |
| F08 | Both-mode compatible outcomes | both | `DECIDED`; both evaluations present | — |
| F09 | Both-mode model conflict | both | `MODEL_CONFLICT`; both values preserved; no silent preference | Valid non-convergence |
| F10 | Both-mode agreement deadlock + valid CCE ranking | both | `DEADLOCK`; CCE ranking evidence preserved | Valid non-convergence |
| F11 | Both-mode ranking ambiguity + valid Equal-Voice agreement | both | `NO_AGREEMENT` / `cce_ranking_tie`; Equal-Voice evidence preserved | Valid non-convergence |
| F12 | Valid unresolved outcome consumed downstream | equal_voice | Downstage reads `decision_status`, branches on `decision.reached`; absent `.decision.value` reference fails loudly | Valid non-convergence |
| F13 | Invalid configuration (unknown mode) | any | Pre-dispatch INVALID_CONFIGURATION; frozen error taxonomy; **no outcome object** | Execution failure |
| F14 | Invalid configuration (incomplete sub-config, e.g. both without projection) | both | Pre-dispatch INVALID_CONFIGURATION | Execution failure |
| F15 | Missing decision value reference addressed explicitly | equal_voice | `${…decision.value}` on a non-converged outcome → `binding.reference.unresolved_path` (loud) | Explicit absence |
| F16 | Journalled unresolved outcome | equal_voice | Outcome journalled; record carries full evidence | — |
| F17 | Replay of unresolved outcome | equal_voice | Status/evidence reproduced; **zero provider calls**; no rediscovery | — |
| F18 | Appointed Arbiter resolves authorised conflict | both + arbiter | `DECIDED` post-adjudication; full arbiter evidence block | — |
| F19 | Missing/refused Arbiter | both + arbiter | `AUTHORITY_UNAVAILABLE`; fail-explicit | Valid non-convergence (authority absence) |
| F20 | Chairman procedural action, no casting vote | both + chairman | Procedural evidence recorded; decision semantics unchanged by chairing | — |

Plus: F21 legacy WS6-C compatibility (no `collective_decision` → byte-identical accepted behaviour incl. `runtime.stage.agreement_not_reached` error path; no `collective_outcome` key emitted) — OUT24; F22 bounded deliberation reaching agreement and F23 ceiling exhaustion (`CEILING_EXCEEDED`) per commission §16 where authorised at implementation.

Fixtures are PROPOSED ONLY — no fixture file is created by D0 (no behavioural implementation, no new test population).

---

## D22 — Execution-versus-Decision Status Compatibility Assessment (OUT02, OUT12, OUT24)

| Class | Representation |
|---|---|
| Valid completed collective execution (incl. non-convergence) | Mode-enabled cluster: `StageResult(status="success")` + `outputs["collective_outcome"]` with non-decided status. The frozen runtime error taxonomy is NOT redefined — the existing codes remain valid for their existing conditions |
| Runtime error | Malformed provider output, integrity failure, missing required identity evidence, engine `ConsensusComputationError` (invalid evaluation input) — existing canonical errors unchanged |
| Governance refusal | Existing refusal semantics; never reclassified as a tie or non-convergence (OUT12) |
| Invalid authored contract | INVALID_CONFIGURATION — pre-dispatch validation failure, frozen taxonomy, no outcome object |
| Legacy WS6-C path | UNCHANGED byte-identically: no mode declaration → no `collective_outcome` key, `runtime.stage.agreement_not_reached` fail-explicit preserved (OUT24, G03) |

The addendum's decision/outcome distinction is achieved **additively**: mode-enabled clusters gain the outcome object; nothing existing changes meaning or serialisation.

---

## D23 — Institutional Outcome Provenance and Replay Schema (OUT15, OUT16, OUT22, OUT23)

- **New versioned collective-outcome journal record** (v3 extension of the accepted collective-result record family, or a sibling versioned record — implementation decides under the frozen journal-contract discipline): keyed `(execution_id, stage_id, decision_mode/procedure)`; carries the full serialised outcome object, round provenance (`{member_id, output_index, round_index}` where multi-round), and integrity fields under the accepted tamper/missing-record rejection disciplines.
- **Institutional evidence:** `resolution.arbiter.{appointed_authority_identity, authority_contract, action, result, rationale, escalation_reference, governance_evidence}` and `resolution.chairman.{procedural_actions, ceilings_enforced, order}` — attributable, journalled, replayable (OUT15/OUT16).
- **Replay:** reconstruction from journalled records only — zero provider calls, no Registry discovery/re-derivation, deterministic per the accepted replay contract (OUT23). Non-converged outcomes replay as non-converged (no fabricated decisions on replay).
- **Q1 limitation preserved:** in-memory journal; durable restart out of scope (AD-9).

---

## D24 — D0-OUT01..OUT24 Acceptance Matrix

See Appendix B.

---

## Appendix A — D0-G01..G24 Gate Matrix

| Gate | Requirement | Result | Evidence |
|---|---|---|---|
| D0-G01 | Three decision modes specified | **PASS** | D03 |
| D0-G02 | Cluster/config selection contract specified | **PASS** | D04 |
| D0-G03 | Legacy WS6-C default preserved | **PASS** | D04 precedence rules; D22 legacy row; F21 |
| D0-G04 | CCE-only ranking semantics specified | **PASS** | D03/D05/D08 (incl. ranking-policy requirement) |
| D0-G05 | Equal-Voice semantics specified | **PASS** | D06 |
| D0-G06 | Both-mode independent evaluation specified | **PASS** | D03/D08 both-mode taxonomy |
| D0-G07 | Shared typed decision projection specified | **PASS** | D07 |
| D0-G08 | 50/50 deadlock contract specified | **PASS** | D08 (binding, no tie-break) |
| D0-G09 | CCE tie/veto semantics specified | **PASS** | D08 CCE table |
| D0-G10 | Model-conflict detection specified | **PASS** | D08/D07 (typed_exact comparison) |
| D0-G11 | Valid non-convergence representation specified | **PASS** | D19 vocabulary + omission design; D22 |
| D0-G12 | Runtime failure vs unresolved decision distinguished | **PASS** | D22 classification table |
| D0-G13 | Conflict-resolution strategies specified | **PASS** | D09 CR-1..CR-4 + precedence |
| D0-G14 | Arbiter appointment and authority specified | **PASS** | D10 |
| D0-G15 | Chairman procedural role specified | **PASS** | D11 |
| D0-G16 | Governance/refusal precedence specified | **PASS** | D09 precedence item 1; D22 |
| D0-G17 | Round ceilings and termination specified | **PASS** | D12 |
| D0-G18 | Predicate-filtered uses contract specified | **PASS** | D13 |
| D0-G19 | CSP and PPRST compatibility specified | **PASS** | D13/D14 (reserved fields ready) |
| D0-G20 | CCE adapter and O-R10 boundaries specified | **PASS** | D05 adapter table; D16 pause/O-R10 posture |
| D0-G21 | EMR journalling and replay specified | **PASS** | D15/D23 |
| D0-G22 | Certified-surface and XM8 schedule proposed | **PASS** | D17 (proposal only; XM8 untouched) |
| D0-G23 | Deterministic/live acceptance plan prepared | **PASS** | D18 + D21 fixtures |
| D0-G24 | No behavioural implementation undertaken | **PASS** | Execution discipline: no source modified; baseline re-verified unchanged at assembly |

**24/24 PASS (design gates).**

## Appendix B — D0-OUT01..OUT24 Gate Matrix (Addendum 01)

| Gate | Requirement | Result | Evidence |
|---|---|---|---|
| D0-OUT01 | Versioned collective-outcome schema defined | **PASS** | D19 (`ws6d-collective-outcome:1.0`) |
| D0-OUT02 | Execution status separated from decision status | **PASS** | D19 invariant 3; D22 |
| D0-OUT03 | Closed decision-status vocabulary specified | **PASS** | D19 (8 statuses; INVALID_CONFIGURATION excluded as failure) |
| D0-OUT04 | Typed decision values preserved | **PASS** | D19 invariant 2/7; WS6-C typing convention |
| D0-OUT05 | No decision value fabricated for non-convergence | **PASS** | D19 invariant 1; F06/F09/F11 |
| D0-OUT06 | Explicit null versus absence contract defined | **PASS** | D19 central finding: omission + `value_present`/`evaluated` discriminators; AD-10 recorded |
| D0-OUT07 | CCE-Only outcome represented | **PASS** | D03/D05; F01/F02/F03 |
| D0-OUT08 | Equal-Voice outcome represented | **PASS** | D06; F04–F07 |
| D0-OUT09 | Both-mode outcome preserves both evaluations | **PASS** | D19 invariant 4; F08–F11 |
| D0-OUT10 | CCE ranking ties represented | **PASS** | D08; F02; ranking evidence preserved |
| D0-OUT11 | Equal-Voice 50/50 deadlock represented | **PASS** | D08; F06 |
| D0-OUT12 | Abstention-adjusted majority handled | **PASS** | D06 denominator; F07 |
| D0-OUT13 | Model conflict represented without silent preference | **PASS** | D08; F09 |
| D0-OUT14 | Authorised veto represented | **PASS** | D08 CCE veto; F03; D09 precedence item 2 |
| D0-OUT15 | Arbiter resolution attributable | **PASS** | D10 evidence block; F18/F19; D23 |
| D0-OUT16 | Chairman procedural activity attributable | **PASS** | D11; F20; D23 |
| D0-OUT17 | Calling Scena can inspect decision status | **PASS** | D20 reference list |
| D0-OUT18 | Calling Scena can inspect non-convergence reason | **PASS** | D20 `reason.code` |
| D0-OUT19 | Calling Scena can inspect both model evaluations | **PASS** | D20 `evaluations.*` references |
| D0-OUT20 | Alias-indexed member references remain compatible | **PASS** | D20 backward-compatibility row; members/selected/agreement untouched |
| D0-OUT21 | Missing references fail explicitly | **PASS** | D20; F15 (loud unresolved_path) |
| D0-OUT22 | Valid unresolved outcomes journalled | **PASS** | D23; F16 |
| D0-OUT23 | Recorded replay reproduces unresolved outcomes with zero provider calls | **PASS** | D23; F17 |
| D0-OUT24 | Existing WS6-C contracts remain compatible | **PASS** | D22 legacy row; F21; single-resolver rule |

**24/24 PASS (design gates).**

## Appendix C — Addendum §11 Design Questions Answered

| # | Question | Answer |
|---|---|---|
| Q1 | Can `collective_outcome` be added to the existing stage result without changing frozen public signatures? | **YES** — additive key in the cluster stage's outputs dict; exact M6 `agreement` precedent (stage_executor L4497–4504). Byte-identical when absent |
| Q2 | Can valid non-convergence be represented without raising a runtime error? | **YES** for mode-enabled clusters (`status="success"` + outcome object with non-decided status). Legacy WS6-C path unchanged |
| Q3 | Does WS-3 preserve explicit null distinctly from missing fields? | **NO — frozen-contract finding.** The walk treats any explicit null as `binding.reference.unresolved_path`. Design consequence: omission + discriminators (D19); AD-10 records the alternative and recommends declining it |
| Q4 | Can a calling Scena branch on `decision.reached`? | **YES** — `decision.reached` / `decision.value_present` are always-present booleans |
| Q5 | Can CCE ranking evidence be mapped to typed member/output identities? | **YES** — adapter candidate metadata `{logical_member_id, output_index}`; never inferred in the engine |
| Q6 | How should a CCE tie be represented? | `NO_AGREEMENT` + `reason.code = cce_ranking_tie`; NOT Equal-Voice deadlock (different semantics per commission §7.2) |
| Q7 | How should a CCE veto interact with Equal-Voice agreement? | CCE veto is evaluated at mode level → `VETOED`, checked before Equal-Voice agreement per the D09 precedence (binding veto precedes decision); Equal-Voice evidence preserved |
| Q8 | Precedence between governance refusal, veto, deadlock and Arbiter adjudication? | D09's nine-step proposed order; governance refusal and veto first; arbiter only after deadlock/model-conflict classification and authored bounded deliberation |
| Q9 | How should an unresolved result be journalled? | New versioned collective-outcome journal record (D23), keyed `(execution_id, stage_id, decision_mode/procedure)`, full serialised outcome + integrity fields |
| Q10 | Can historical replay reproduce the outcome without Registry discovery or provider calls? | **YES** — reconstruction from journalled records only; no rediscovery; tamper/missing-record disciplines preserved (OUT23) |
| Q11 | Can existing WS6-C `selected.value` consumers remain compatible? | **YES** — `selected`, `members`, and `agreement` outputs untouched; `collective_outcome` is purely additive |
| Q12 | Which certified surfaces require modification? | D17 forecast (stage_executor core; effective_builder carriage; journal/replay trio; NO grammar change in D0's contract) — proposal only |
| Q13 | Which standing-pause exceptions would be required for implementation? | Pause #1 NEW narrow exception (mandatory); pause #5 conditional (CCE wiring); separate O-R10 activation-authority act. None granted by D0 |
| Q14 | Does the proposed outcome schema require a new concern or Authority decision? | No new FCQR concern required. One new Authority decision proposed: **AD-10** (WS-3 explicit-null walk change — recommended DECLINE). The omission design needs no frozen-contract change |
| Q15 | Can the entire design be implemented without introducing a second binding resolver? | **YES** — single authoritative WS-3 resolver; `stages.` root walk reused unchanged |

## Appendix D — Authority Decision Register Reconciliation (AD-1..AD-9 + AD-10)

| AD | Subject | D0 disposition |
|---|---|---|
| AD-1 | O-R10 explicit activation-authority act | **STILL REQUIRED** for any CCE wiring (Option C cce_only/both). Equal-Voice-only needs neither AD-1 nor pause #5 |
| AD-2 | New narrow pause #1 WS6-D exception | **REQUIRED AT IMPLEMENTATION** (institutional cognition: Arbiter/Chairman/both-mode resolution). Expired WS6-C exception not reusable. Not granted here |
| AD-3 | Consensus model choice | **NARROWED by the commission** — Option C preferred and confirmed feasible with the D05 adapter (gaps specified; engine stays frozen). Contract ratification pending |
| AD-4 | Arbiter appointment/authority contract | **DESIGNED (D10)** — ratification pending |
| AD-5 | Chairman procedural role/facet | **DESIGNED (D11)** — ratification pending |
| AD-6 | CSP/predicate design ratification | **DESIGNED (D13/D14)** — includes the mode-carriage surface question (authored closed-vocabulary sub-block vs programmatic-only entry); ratification pending |
| AD-7 | Pause #2 continuing-use confirmation | **REAFFIRMED sufficient** — no new activation authority needed for D0 or Equal-Voice implementation |
| AD-8 | Round-ceiling policy | **DESIGNED (D12)** — authored ceiling, governance revalidation, explicit termination, CEILING_EXCEEDED |
| AD-9 | Durable restart | **OUT of WS6-D** — Q1 preserved; recovery/rebinding and Runtime Resilience territory (RC-WS3D-1 SHALL-NOT-BE-ABSORBED respected) |
| AD-10 | **NEW — proposed by D0** | WS-3 explicit-null walk change. The frozen walk cannot distinguish explicit null from missing; the addendum's illustrative null-valued fields are unaddressable. Options: (a) omission + discriminators — **RECOMMENDED**, no frozen-contract change; (b) modify the WS-3 walk to permit resolvable explicit null — NOT recommended (public binding-semantics change, WS6-C baseline drift, XM8-pinned surface). Awaiting Authority determination |

## Final Recommendation

**Classification: PASS** — all 48 gates (D0-G01..G24, D0-OUT01..OUT24) evaluated as design gates and evidenced.

- The three-mode architecture, configuration precedence, projection, deadlock/non-convergence semantics, resolution precedence, Arbiter/Chairman contracts, multi-round ceilings, predicate/CSP boundary, provenance/replay and acceptance plans are fully specified and **implementable without modifying any frozen public contract** — with one explicit exception honestly recorded: **the WS-3 explicit-null limitation (Q3)**, resolved by the omission/discriminator design (AD-10 recommended DECLINE of any walk change).
- **WS6-D is ready for detailed scoped design ratification and implementation-entry approval**, conditional on the Authority's determinations on AD-1 (O-R10 act), AD-2 (pause #1 exception), AD-3 (confirm Option C / pause #5), and AD-10.
- No behavioural implementation, certified-surface modification, XM8 edit, pause lift, FCQR change or remote push was performed or is authorised by this package. XM8 remains locked `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` / 399 / X.M.8; HEAD `6217047b1753cb224bf1e887cace9e41903f4dbe` unchanged.

**Awaiting the next Authority commission.**

---

## Amendment 01 — Authority Review Corrections (2026-12-17)

**Authority disposition:** `AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D0-AUTHORITY-REVIEW-AND-RECOMMENDED-DETERMINATIONS-01` (recorded verbatim in programme-history). **D0 ACCEPTED (PASS) SUBJECT TO TWO TARGETED CORRECTIONS**; AD-1..AD-10 determinations recorded, AD-10 resolved OPTION A (omission + presence indicators; WS-3 resolver untouched; WS6-C compatibility preserved).

**Correction 1 — F07 fixture (Authority §5).** The original F07 figures (1 APPROVE / 1 REJECT / 2 abstentions, expected `DECIDED` "2/2 non-abstaining") were numerically inconsistent: with a non-abstaining denominator of 2, neither competing value reaches a strict majority — the correct result is `DEADLOCK`, not `DECIDED`. F07 is corrected to a valid abstention-adjusted majority (2 APPROVE / 1 REJECT / 1 abstention; denominator 3; APPROVE 2/3 strict majority → `DECIDED`), and the original figures are preserved as new negative-path fixture **F07a** expecting `DEADLOCK` / `equal_voice_tie`. D0-OUT12 (abstention-adjusted majority handled) evidence is unchanged in intent and now correctly evidenced by F07 + F07a.

**Correction 2 — CCE candidate multiplicity (Authority §6, mandatory clarification).** Added **D05-A**: explicit separation of document-level ranking, member-level participation counting and member-level agreement evaluation, with adapter invariants INV-M1..M5 and fixture F24. A member with multiple materialised outputs cannot gain multiplied influence: participation and agreement are member-level by construction, dissent is deduplicated to member level with the member-level ratio authoritative for veto classification (the document-level engine ratio recorded alongside), and the outcome records both `eligible_member_count` and `candidate_count`. The engine remains frozen and unwired.

**Amendment gates (design):** AM-G01 F07 corrected + F07a added — **PASS**. AM-G02 multiplicity separation specified with invariants + fixture — **PASS**.

**Determination acceptance:** all AD-1..AD-10 determinations in the disposition are recorded as accepted design direction (AD-1 narrow O-R10 grant and AD-2 WS6-D-only pause #1 exception take effect AT IMPLEMENTATION; AD-3 three-mode Option C ratified; AD-4/AD-5/AD-6/AD-8 ratified as design contracts; AD-7 continuing-use confirmed; AD-9 durable restart excluded; AD-10 Option A). The Authority's essential invariant — **a valid unresolved decision is not a failed cluster execution** — is carried forward as a mandatory implementation acceptance gate. No pause lifted by D0 acceptance; XM8 untouched; no behavioural implementation.
