# WS6-R-D1..D10 — WS-6 Scope Ratification and WS6-A Opening-Readiness Evidence

- **Date**: 2026-12-16
- **Executor**: Zed
- **Authority**: figurativelycthulhu
- **Programme / tranche**: CHORAIS-MVP-ER · CHORAIS-MVP-ER-01
- **Workstream**: WS-6, Cluster and Collective Cognition
- **Governing instruments**:
  - `AUTHORITY-CHORAIS-MVP-ER-01-WS6-SCOPE-RATIFICATION-AND-WS6A-OPENING-READINESS-01` (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS6-SCOPE-RATIFICATION-AND-WS6A-OPENING-READINESS-01.md`)
  - ADDENDUM `AUTHORITY-CHORAIS-MVP-ER-01-WS6-POST-C-CERTIFIED-CAPABILITY-AND-STANDING-PAUSE-REVIEW-01` (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS6-POST-C-CERTIFIED-CAPABILITY-AND-STANDING-PAUSE-REVIEW-01.md`)
  - Parent commission: `AUTHORITY-CHORAIS-MVP-ER-01-WS6-OPENING-AND-HISTORICAL-COLLECTIVE-COGNITION-ASSESSMENT-01`
- **Repository state at production**: HEAD `6217047b1753cb224bf1e887cace9e41903f4dbe`; working tree = accepted EMR-II-A estate plus additive recording changes; no commits, no remote push.
- **XM8 baseline verified**: manifest `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `e900b64979b1772d4a3208f2be8d00e7894d9aba2073740e47499014f9f72e5b`, membership 398 — unchanged from the accepted EMR final closure record. No manifest modification performed.
- **Realisation-class key** (per WS6-0 §9): R1 canonical-realised · R2 component-realised · R3 integration-only · R4 contract gap · R5 new implementation · R6 governance-blocked.
- **Implementation status of this package**: READINESS EVIDENCE ONLY. Zero behavioural, certified-surface, XM8, EMR, grammar or parser modification. WS6-A implementation authority remains UNISSUED (disposition D-13).

---

## WS6-R-D1 — WS-6.0 Acceptance and Historical Scope Reconciliation

**Acceptance of record.** The Authority ACCEPTS WS6-0-D1..D16 (disposition D-1). Gates WS6-0-G01..G16: 16/16 PASS (assessment gates; no capability certified). Evidence: `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6-0-HISTORICAL-COLLECTIVE-COGNITION-ASSESSMENT-EVIDENCE-01.md`.

**Historical findings now carrying ratified status** (previously assessment findings; unchanged in content):

| Finding | Disposition status |
| --- | --- |
| Original cluster design = fixed persona membership, broadcast routing, minimal deterministic arbitration | Ratified historical baseline |
| Weighted/voting/scoring arbitration intentionally deferred at inception; voting structurally inactive today (`can_veto:"never"`, `can_cast_vote:false`) | Ratified; informs WS6-B/D boundaries |
| Clusters = governed cognitive assemblies, NOT institutions; collective identity = runtime envelope only; nesting grammar-prohibited | Ratified; WS6-D candidates remain unimplemented |
| 13 distinct cluster identities / 15 `cluster > cognition` declarations / 8 configs (5 stdlib: Arbiter, DivergentExplorer, Mediator, OutcomeReviewer, Synthesiser) | Ratified inventory |
| No cluster lowering; no authored cluster stage dispatch; `ClusterExecutor` R2, unreachable from canonical authored loop (`runtime_loop.py:118/:188/:216` pins clusters declarative-only) | Ratified gap baseline |
| WS-4 quorum = join-completion gate over statuses (`parallel_coordinator.py:381-406`), never cognitive consensus | Ratified distinction; pause #5 unaffected |
| Consensus machinery `cognition/consensus/engine.py:31-111` deliberately unwired under O-R10 (comment at `cluster_executor.py:85-91`) | Ratified; integration remains O-R10-reserved |
| R-28 cluster multiplicity concern OPEN | Carried into WS6-B/C reconciliation |

**Scope reconciliation.** The disposition converts the WS6-0 proposed scope (D14, "NOT ratified") into the ratified structure of §4: WS6-A/B/C mandatory MVP phases; WS6-D optional stretch; WS6-D0 decision gate. The WS6-0 recommendation "READY FOR IMPLEMENTATION COMMISSION WITH CONDITIONS" is superseded by the disposition's own entry-gate regime (A0-01..A0-12, §14).

---

## WS6-R-D2 — Ratified WS6-A/B/C Phase Matrix

| Phase | Classification | Scope summary | Key preconditions | Gates |
| --- | --- | --- | --- | --- |
| **WS6-A** — Canonical Authored Cluster Execution | MVP REQUIRED (first) | Authored cluster executes declared persona members through the canonical runtime; one attributable collective result; `first_non_empty` deterministic arbitration | Pauses #1/#2 narrow adjudication (A0-04); certified-surface schedule approval (A0-06); implementation commission (A0-12) | A-G01..G18 (§6) |
| **WS6-B** — Collective Results and Bounded Decision Semantics | MVP REQUIRED (after A) | Collective-result envelope, member contributions, decision attribution, dissent evidence, failure/refusal semantics, deterministic provenance, R-28 reconciliation, WS-3 consumption | WS6-A accepted; consensus wiring only after separate O-R10 determination | Per WS6-B commission (to be issued) |
| **WS6-C** — Collective Governance, Replay and End-to-End Acceptance | MVP REQUIRED (after B) | Admission/refusal integrity, collective provenance, decision evidence, structured collective output, downstream consumption, replay compatibility, negative paths, live-provider where authorised, final regression + XM8 | WS6-B accepted; **separate EMR commission for collective-output journalling** (EMR closure D-11 boundary) | Per WS6-C commission (to be issued) |
| **WS6-D** — Advanced Collective and Institutional Cognition | OPTIONAL STRETCH | Institutional models (expert panel, senate, republic, veto council, chair-led committee, consensus assembly, adversarial panel, nested collective) | WS6-C acceptance → WS6-D0 review; NOT MVP-blocking | D0-01..D0-16 then INS/DEC/GOV/REP populations if commissioned |

**Architectural restrictions (binding, §3)**: no second persona execution engine; no competing parallel coordinator; no second result-binding resolver; no new provider transport; no second materialisation engine; no alternative cluster runtime pipeline. The existing canonical execution pathway SHALL be extended, not replaced.

**Arbitration baseline (D-7)**: `first_non_empty` is the accepted initial arbitration procedure, recorded honestly as deterministic arbitration. It SHALL NOT be represented as majority voting, consensus, evidence synthesis, weighted deliberation or blocking veto. Existing `ClusterExecutor._arbitrate` (`cluster_executor.py:239-250`, first_non_empty semantics; `ClusterArbitrationError` on all-empty) is the reuse target.

---

## WS6-R-D3 — WS6-D Optional Stretch Scope

**Classification**: OPTIONAL STRETCH GOAL; not part of the mandatory MVP acceptance baseline; does not block MVP acceptance.

**Candidate capabilities** (proposed only, not ratified runtime semantics):

| Model | Candidate capability |
| --- | --- |
| Expert panel | Structured evidence synthesis and collective assessment |
| Senate | Majority, supermajority, unanimity, abstention |
| Republic | Delegated representation, bounded decision authority |
| Veto council | Explicit blocking veto |
| Chair-led committee | Procedural authority and deliberation control |
| Consensus assembly | Agreement, dissent, minority positions |
| Adversarial panel | Structured challenge and competing interpretations |
| Nested collective | Clusters participating within other clusters |

**Authority separation (binding for any future WS6-D implementation)**:
- *Epistemic authority* — expertise and evidence contributed by members.
- *Collective decision authority* — the right to participate in or determine an internal collective decision.
- *External governance authority* — the right to authorise consequences outside the collective.
- No internal vote, veto or arbitration result may bypass external governance admission.

**Proposed acceptance populations (design only, not executed)**: INS-01..06 (institutional membership), DEC-01..08 (collective decisions), GOV-01..06 (authority integrity), REP-01..06 (replay and evidence).

**Constraint**: WS6-D candidate models SHALL NOT automatically receive new future-concern identifiers; any future registration requires an equivalence and ownership review (§15).

---

## WS6-R-D4 — WS6-D0 Decision and Acceptance Gate Specification

**WS6-D0** is the mandatory STRETCH-GOAL REVIEW after WS6-C acceptance. Passing D0 does not automatically open WS6-D.

| Gate | Required determination |
| --- | --- |
| D0-01 | WS6-A accepted |
| D0-02 | WS6-B accepted |
| D0-03 | WS6-C accepted |
| D0-04 | Core cluster execution demonstrated |
| D0-05 | Collective materialisation accepted |
| D0-06 | Governance and replay conformance accepted |
| D0-07 | No unresolved critical regression |
| D0-08 | XM8 preservation reconciled |
| D0-09 | Existing cluster runtime reusable |
| D0-10 | Institutional semantic gaps inventoried |
| D0-11 | Grammar and frozen-contract implications assessed |
| D0-12 | Additional Authority and ADR requirements identified |
| D0-13 | MVP schedule and implementation impact assessed |
| D0-14 | Stretch-goal value and feasibility assessed |
| D0-15 | Standing pauses adjudicated where necessary |
| D0-16 | Decision-ready recommendation returned |

**Outcomes**: D-A IMPLEMENT WITHIN MVP (bounded implementation commission) · D-B DESIGN NOW, IMPLEMENT LATER (accept institutional architecture, route to successor — **preferred default** unless D-A is evidence-justified) · D-C DEFER ENTIRELY.

**Coordination with the PCR addendum**: the post-WS6-C standing-pause review (PCR-G01..G14, PCR-D1..D12) runs alongside WS6-D0; the two decisions remain distinct. Sequencing: the Authority first establishes the permitted cluster-governance baseline (pause dispositions), then assesses WS6-D against that baseline. A pause lift does not automatically commission WS6-D.

---

## WS6-R-D5 — WS6-A Minimum Implementation Contract

**Objective**: a Chord-authored cluster executes its declared persona members through the canonical runtime and returns one attributable collective result (§5).

**Contract clauses (all mandatory)**:

1. Cluster declaration carriage — `cluster > cognition` declarations survive Chord lowering into the canonical Scena representation.
2. Cluster identity and version preservation.
3. Static authored membership preservation — declared personas and roles exactly as authored.
4. Cluster-stage lowering — no lowering exists today (gap G1).
5. Canonical cluster-stage dispatch — no dispatch branch exists today (gap G2).
6. Existing PersonaExecutor delegation — members execute via the accepted WS-5 pathway.
7. Existing WS-4 member fan-out — reuse `parallel_coordinator.py` fan-out; WS-4 quorum (`:381-406`) remains a completion gate only, never consensus.
8. Governance admission before execution.
9. Cluster fan-out and spawned-cluster ceilings — enforced BEFORE fan-out (`admissibility.py:54-60`, `:935-956`; `RuntimeContext.cluster_fanout :241` / `spawned_clusters :247` currently never fed — gap G3).
10. Deterministic minimal arbitration — `first_non_empty` (reuse `cluster_executor.py:239-250`); honest labelling discipline absolute.
11. Explicit member failure and refusal handling.
12. Generic WS-3 result binding — downstream consumption via the existing resolver; no cluster-specific binding namespace.
13. Declared composition output.
14. Member-level provenance.
15. Existing EMR compatibility — member outputs remain journalled/replayable under the accepted EMR-I/II-A contracts without record-shape change.

**Gap-to-realisation map (from the ratified WS6-0 audit)**:

| # | Gap | Realisation class | Reuse anchor |
| --- | --- | --- | --- |
| G1 | Cluster-stage lowering | R5 (new implementation, in the accepted lowering pattern) | Analogue of `chord/bootstrap/assembly_lowering.py` wired at `canonical_scena_from_file_ir` (`chord/bootstrap/chord_to_scena.py:172-286`) |
| G2 | Canonical cluster-stage dispatch + ceilings carriage | R5 dispatch + R3 ceilings carriage | `DefaultStageExecutor._execute_stage` (`chorais/runtime/stage_executor.py:518-561` — no `cluster` branch today); `ClusterExecutor` (`chorais/runtime/cluster_executor.py:38`, R2) as the execution component |
| G3 | Decision-procedure contract | R4 (contract determination) | `first_non_empty` baseline ratified by this disposition (D-7); consensus wiring remains O-R10-reserved (R6) |
| G4 | Collective materialisation envelope | R4/R5 | Reuses WS5-A per-member materialisation (`stage_executor.py:1225`) — no second engine, resolver or namespace |
| G5 | Collective EMR record | R4 — **separate EMR commission required** | `accepted_output_journal.py:113` persona-only records; EMR closure D-11 forbids journal expansion within WS-6 |

**Explicitly out of WS6-A scope**: consensus-engine wiring, majority voting, veto, chairmanship, delegated representation, nesting, institutional authority (WS6-B/D territory).

---

## WS6-R-D6 — Pause #1/#2 Narrow-Adjudication Request (decision inputs; NOT a lift)

**Status of this section**: a REQUEST for the Authority's A0-04 act, prepared under §12. §12 is PROPOSED ONLY and not operative. The Executor issues no adjudication. All thirteen standing pauses remain IN FORCE (13 RETAIN · 0 LIFT). Authoritative pause register: `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01/P-D2-RELEASE-GATE-ASSESSMENT-MATRIX-01.md:18-210`.

**Pause #1 — Cluster cognition and handoff**

| Input | Content |
| --- | --- |
| Original restriction purpose | Prevent un-authorised cluster cognitive behaviour (cognition routing, handoff between cognitive actors) before WS-6 governance existed |
| Technical satisfaction evidence | None yet — no cluster behaviour is implemented; WS6-0 confirmed declarative-only status |
| What WS6-A needs | Permission for exactly: Chord-authored cluster execution; existing persona-member fan-out; existing governance admission; existing cluster ceilings; deterministic minimal arbitration (`first_non_empty`); generic WS-3 result publication |
| What remains restricted under the proposed exception | No general cluster unfencing; no consensus-engine wiring; no distributed mesh execution; no institutional authority; no new provider transport; no automatic XM8 re-freeze |
| Residual risk if narrowly adjudicated | Cluster stage becomes executable; mitigated by ceilings-before-fan-out, governance admission, explicit failure/refusal handling, and honest labelling of `first_non_empty` |
| Proposed revised wording | DRAFT FOR AUTHORITY CONSIDERATION ONLY: "Cluster cognition and handoff remain restricted. Narrow exception (WS6-A only): canonical execution of Chord-authored clusters with existing persona-member fan-out, existing governance admission and ceilings, deterministic `first_non_empty` arbitration and generic WS-3 result publication. Consensus wiring, mesh execution, institutional authority and any handoff semantics remain prohibited pending separate Authority determination." |
| Required Authority act | Explicit narrow-adjudication instrument = gate A0-04 |

**Pause #2 — Cluster activation and unfencing**

| Input | Content |
| --- | --- |
| Original restriction purpose | Prevent activation of cluster machinery (ClusterExecutor and related paths) outside recorded authority; clusters remain declarative-only in the canonical loop (`runtime_loop.py:118/:188/:216`, contract `personaClusterTransitionsDeclarativeOnly`) |
| Technical satisfaction evidence | None yet — same as #1 |
| What WS6-A needs | Recorded authority for bounded activation: the WS6-A implementation commission itself, plus per-surface certified-surface approval (A0-06) and a later XM8 re-freeze as separate authority (D-12) |
| What remains restricted | Unbounded activation; spawned-cluster mesh behaviour; any activation not covered by the WS6-A commission's exact surface schedule |
| Residual risk if narrowly adjudicated | Activation surface grows by one stage type; mitigated by the fan-out/spawned ceilings (currently unwired — gap G3 must close in the same commission) and canonical-dispatch confinement |
| Proposed revised wording | DRAFT FOR AUTHORITY CONSIDERATION ONLY: "Cluster activation requires recorded authority. Bounded activation is granted solely under the WS6-A implementation commission: cluster-stage dispatch, PersonaExecutor delegation, WS-4 fan-out, ceilings-before-fan-out and `first_non_empty` arbitration, confined to the approved certified-surface schedule. All other activation remains prohibited." |
| Required Authority act | Explicit narrow-adjudication instrument = gate A0-04 (may be combined with A0-06/A0-12 in one instrument at the Authority's discretion) |

**Sequencing note**: adjudication of #1/#2 is proposed narrowly for WS6-A only. WS6-B decision semantics and any WS6-D institutional capability remain under the existing restrictions and the O-R10 / pause #5 regime. The post-WS6-C PCR review will revisit all thirteen pauses with accepted implementation evidence.

---

## WS6-R-D7 — Certified-Surface and XM8 Impact Schedule

**Baseline verification (this session)**: manifest `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `e900b64979b1772d4a3208f2be8d00e7894d9aba2073740e47499014f9f72e5b`; membership 398; zero unexplained drift. All digests below recomputed from the working tree this session (2026-12-16).

**XM8 consequence rule**: modification of an XM8-pinned file requires an authorised digest re-pin (disposition D-12: separately authorised). Files currently NOT in the manifest would require new-pin decisions in a separate re-freeze act. No modification and no re-freeze is authorised by this package.

### Surface 1 — Cluster lowering integration

| Field | Record |
| --- | --- |
| Exact path | `chord/bootstrap/chord_to_scena.py` (integration point `canonical_scena_from_file_ir`, `:172-286`); lowering analogue extended in `chord/bootstrap/assembly_lowering.py` |
| Function | Carry `cluster > cognition` declarations from file IR into canonical Scena cluster stages |
| Current digest | `chord_to_scena.py` `fc3ec6161f01315416185788814946f84bb7c95598e781dc6568578f3176e9e1` (XM8); `assembly_lowering.py` `b5861378cf04c017ab7b588c5763aaee12a4938180edf06f9dbaf68fe9d903ed` (not in XM8) |
| XM8 membership | `chord_to_scena.py` PINNED; `assembly_lowering.py` UNPINNED |
| Frozen/certified status | `chord_to_scena.py` frozen under the accepted estate; `assembly_lowering.py` currently unpinned |
| Intended modification | Extend file-IR→Scena lowering with cluster-stage carriage; extend `chord/ir/effective_builder.py` (`67c8a4d7da09e4211d3c55a0e2684d2bbbc070ed165e492f13b525ccb80ec1f0`, XM8) if builder-side cluster declaration access requires it |
| Required tests | CLU-01 (authored carriage), A-G01..G03; chord-sanity corpus |
| Preservation impact | XM8 re-pin(s) required for pinned files; grammar/parser untouched |

### Surface 2 — Canonical stage dispatcher

| Field | Record |
| --- | --- |
| Exact path | `chorais/runtime/stage_executor.py` (`DefaultStageExecutor._execute_stage`, `:518-561`) |
| Function | Add canonical `cluster` stage branch delegating to the existing cluster execution pathway |
| Current digest | `3d98ec99b005a32a01ed160ab18cfff18ea684566bd82c947baa55da97d427cd` |
| XM8 membership | PINNED |
| Frozen/certified status | Frozen under the accepted estate |
| Intended modification | Additive `cluster` branch (no change to existing `persona`/parallel branches) |
| Required tests | CLU-02/03 (member identity/execution), A-G04..G06; persona and parallel regressions (A-G16) |
| Preservation impact | XM8 re-pin required |

### Surface 3 — Existing cluster execution machinery

| Field | Record |
| --- | --- |
| Exact path | `chorais/runtime/cluster_executor.py` (component entry `:38`; `_arbitrate` `:239-250`; O-R10 comment `:85-91`) |
| Function | Existing R2 ClusterExecutor — declared-member execution with `first_non_empty` arbitration and `ClusterArbitrationError` on all-empty |
| Current digest | `353c27f340841e6bd39d5d7148a7a3c4fbd305fa29ce1f0284968d10383672b8` |
| XM8 membership | PINNED |
| Frozen/certified status | Frozen under the accepted estate |
| Intended modification | Minimal adaptation for canonical dispatch and provenance/publication carriage; reuse as-is where behaviour already satisfies the WS6-A contract; no consensus wiring |
| Required tests | CLU-01..CLU-06 population |
| Preservation impact | XM8 re-pin if touched; O-R10 comment must remain intact until a separate O-R10 determination |

### Surface 4 — Existing runtime admission and ceilings

| Field | Record |
| --- | --- |
| Exact path | `chorais/runtime/admissibility.py` (`:54-60` ceilings, `:935-956` admission); `RuntimeContext` counters `cluster_fanout :241` / `spawned_clusters :247` |
| Function | Governance admission and cluster fan-out/spawned-cluster ceilings; counters defined but never fed today |
| Current digest | `ed242a1325051dbeed22d37a2dbd4aa446726814d6b644e8dc3f3145dde17aee` |
| XM8 membership | PINNED |
| Frozen/certified status | Frozen under the accepted estate |
| Intended modification | Feed cluster counters at the canonical fan-out point so ceilings are enforced BEFORE fan-out (A-G08); no ceiling-value change |
| Required tests | CLU-04 (governance admission), ceiling-exceedance negative tests, A-G07/G08 |
| Preservation impact | XM8 re-pin required; ceiling semantics unchanged |

### Surface 5 — Existing parallel coordination

| Field | Record |
| --- | --- |
| Exact path | `chorais/runtime/parallel_coordinator.py` (WS-4 fan-out; quorum completion gate `:381-406`) |
| Function | Reused member fan-out coordination for cluster stages |
| Current digest | `59cb23b7ad3465ef74910b4a477862881f558b5f45355a8667a81991c2ea650f` |
| XM8 membership | NOT PINNED |
| Frozen/certified status | Currently unpinned working file |
| Intended modification | Expected minimal or none (reuse as-is); any change must preserve quorum-as-completion-gate semantics |
| Required tests | A-G06, A-G16 (existing persona/parallel regressions green) |
| Preservation impact | None if unchanged; if touched, a new-pin decision belongs to a separate re-freeze act |

### Surface 6 — Generic result-binding integration and loop pins

| Field | Record |
| --- | --- |
| Exact path | WS-3 binding machinery (existing generic resolver); `chorais/runtime/runtime_loop.py` (`:118`, `:188`, `:216` declarative-only pins, contract string `personaClusterTransitionsDeclarativeOnly`); `chorais/runtime/execution_engine.py` |
| Function | Downstream consumption of the declared composition output via the existing WS-3 resolver; loop-level stage handling |
| Current digest | `runtime_loop.py` `f6aabb158a31a77d70dcaa85f81b6e2059d2b524d11594027b8a4f4e4bfc4ccc` (XM8); `execution_engine.py` `7cf47aa24b05f73b075c71c9169c222900895da62cfdc2b09b6ba03b0a431bcd` (XM8) |
| XM8 membership | Both PINNED |
| Frozen/certified status | Frozen under the accepted estate |
| Intended modification | Allow cluster stages to progress past the declarative-only pins; **the `personaClusterTransitionsDeclarativeOnly` contract string may require an additive change — flagged for explicit Authority attention in the implementation commission** (A-G17 prohibits unauthorised grammar/parser change; this is a runtime contract string, not grammar) |
| Required tests | CLU-05 (failure handling), CLU-06 (collective result publication), A-G11..G13 |
| Preservation impact | XM8 re-pins required; no second binding resolver permitted (§3) |

**Schedule-level note**: six surface areas, eight files, six currently XM8-pinned. A single consolidated re-freeze commission after implementation would follow the established pattern (cf. the EMR-II-A two-entry re-freeze). Membership count may grow only via a separately authorised re-freeze; nothing in this package modifies the manifest.

---

## WS6-R-D8 — WS6-A Acceptance-Test and Fixture Plan

**Gate-to-evidence mapping (A-G01..G18, §6)**:

| Gate | Evidence route |
| --- | --- |
| A-G01 Authored cluster survives Chord lowering | CLU-01: Chord-authored cluster fixture lowered through the canonical bootstrap path; assert cluster stage present with declared members |
| A-G02 Cluster identity/version preserved | CLU-01 assertions on identity/version fields end-to-end |
| A-G03 Static member identities preserved | CLU-02: declared personas/roles exactly match authored source |
| A-G04 Canonical cluster stage dispatched | CLU-03: canonical CLI run reaches the cluster branch (`stage_executor.py`) |
| A-G05 Existing PersonaExecutor reused | Code-path evidence + member execution via the accepted WS-5 pathway; no second engine |
| A-G06 Existing WS-4 fan-out reused | Code-path evidence; parallel coordinator statistics |
| A-G07 Governance admission enforced | CLU-04: admission/refusal exercised before member execution |
| A-G08 Ceilings enforced before fan-out | Negative test: ceiling-exceeding cluster refused before any member executes; counters fed |
| A-G09 Deterministic first_non_empty arbitration | CLU-03/06: first non-empty member result selected; all-empty → explicit `ClusterArbitrationError`-class failure; honest labelling asserted in output provenance |
| A-G10 Failed/refused members explicit | CLU-05: member failure and refusal produce explicit, non-silent outcomes |
| A-G11 One attributable collective result | CLU-06: exactly one collective result per cluster stage, attributable |
| A-G12 Generic WS-3 binding consumed downstream | Downstream stage binds the composition output through the existing resolver |
| A-G13 CLI composition output correct | Canonical CLI output shows the declared composition result |
| A-G14 Member provenance preserved | Each member contribution traceable in the result/provenance record |
| A-G15 Existing EMR compatibility demonstrated | Member outputs journalled/replayable under accepted EMR-I/II-A contracts, record shapes unchanged |
| A-G16 Existing persona/parallel regressions green | Targeted persona + parallel suites |
| A-G17 No unauthorised grammar or parser change | Zero-diff evidence on grammar/parser; the `personaClusterTransitionsDeclarativeOnly` runtime contract-string change (if approved) recorded separately as a runtime, not grammar, modification |
| A-G18 XM8 drift fully attributed | Drift ledger rows for every modified pinned file; re-freeze under separate authority |

**End-to-end requirement (binding)**: at least one test executes an ACTUAL Chord-authored cluster through the canonical CLI. Component-only `ClusterExecutor` tests are insufficient (§6).

**Fixture candidates (existing, to be authored as Chord sources where needed)**: the inventoried example and fixture clusters, including `DeliberationCouncil` and `GovernedDeliberation` (4 fixture identities per WS6-0-D3), plus stdlib clusters (Arbiter, DivergentExplorer, Mediator, OutcomeReviewer, Synthesiser) for membership/role coverage. Fixture authoring is Chord-authored content, not grammar change.

**Regression strategy (§16)**: during implementation — targeted cluster, persona, governance and binding tests; integration gates — chord sanity, cluster end-to-end, replay compatibility, XM8 lockdown; final WS6-A closure review — full unit regression once against the final WS6-A baseline. Live LLM tests separately attributable from deterministic conformance.

---

## WS6-R-D9 — Future-Concern and Successor Boundary Matrix

| Concern | Status | WS6-A treatment | WS6-B/C treatment | Successor boundary |
| --- | --- | --- | --- | --- |
| R-28 (cluster multiplicity, RC-WS5C-CLUSTER-MULTIPLICITY-01) | OPEN (register `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md:768-784`) | Monitor; no new multiplicity surface | **Reconciliation target** (WS6-B mandatory scope; WS6-C conformance) | Stays OPEN until reconciled; no closure in WS6-A |
| R-17 (original Level-S tool-work obligation) | OPEN | Unaffected | Unaffected | Original obligation remains OPEN (restated by EMR closure §10 and this disposition §15) |
| R-27 (persona/tool co-execution) | OPEN | Unaffected; personas execute via accepted WS-5 pathway | Unaffected | OPEN |
| R-29 (stage-level model provenance) | OPEN | Member provenance must not weaken stage-level attribution | Unaffected | OPEN |
| R-30 (provider-identity representation) | OPEN | Unaffected; no new provider transport permitted | Unaffected | OPEN |
| WS6-D candidate models | Not registered | n/a | n/a | **No new concern identifiers without an equivalence and ownership review** (§15); CB-28/29 namespace is a distinct domain |

No concern is closed, merged, reassigned or renumbered by this package. The PCR review (post-WS6-C) inherits this matrix unchanged.

---

## WS6-R-D10 — Authority Ratification and Implementation-Readiness Recommendation

**A0 entry-gate mapping (§14 opening rule: WS6-A behavioural implementation SHALL NOT commence until A0-01..A0-12 are satisfied)**:

| Gate | Requirement | Status |
| --- | --- | --- |
| A0-01 | WS-6.0 assessment accepted | **SATISFIED** (disposition D-1) |
| A0-02 | Option B adopted | **SATISFIED** (disposition D-2) |
| A0-03 | WS6-A scope ratified | **SATISFIED** (disposition D-6, §5) |
| A0-04 | Pauses #1/#2 narrowly adjudicated | **UNMET — Authority act required** (decision inputs in WS6-R-D6) |
| A0-05 | Pause #5 preserved | **SATISFIED/EVIDENCED** — untouched; O-R10 regime intact; `first_non_empty` never represented as consensus |
| A0-06 | Certified-surface schedule approved | **UNMET — Authority act required** (schedule in WS6-R-D7) |
| A0-07 | XM8 baseline verified | **SATISFIED/EVIDENCED** — `e900b649…`/398 verified this session |
| A0-08 | Member identity and governance contracts preserved | **SATISFIED/EVIDENCED** — static membership clause (D5 §3), admission-before-execution (D5 §8), concerns matrix (WS6-R-D9) |
| A0-09 | Existing WS-3/4/5/EMR reuse confirmed | **SATISFIED/EVIDENCED** — reuse map (D5) consistent with Option B restrictions (D2) |
| A0-10 | End-to-end acceptance fixtures specified | **SATISFIED/EVIDENCED** — WS6-R-D8 |
| A0-11 | No competing runtime architecture introduced | **SATISFIED/EVIDENCED** — §3 restrictions binding; Option C remains rejected |
| A0-12 | Authority implementation commission issued | **UNMET — Authority act required** |

**Recommendation (advisory; Authority-reserved)**: WS6-A is READY FOR IMPLEMENTATION COMMISSIONING subject to three outstanding Authority acts, which may be combined in a single instrument at the Authority's discretion:

1. **Narrow pause #1/#2 adjudication** (A0-04) — per the proposed exception scope and retained restrictions in WS6-R-D6; drafted wording included for Authority revision.
2. **Certified-surface schedule approval** (A0-06) — per WS6-R-D7, including explicit attention to the `personaClusterTransitionsDeclarativeOnly` runtime contract-string change and the new-pin question for currently unpinned files (`assembly_lowering.py`, `scena_output_lowering.py`, `parallel_coordinator.py`).
3. **WS6-A implementation commission** (A0-12) — realising the D5 contract against the D8 acceptance plan, with the consolidated XM8 re-freeze executed as a separate, later authority (D-12) after implementation digests stabilise.

**Executor posture**: no self-issued approval, adjudication, lift or commission. No behavioural implementation has been performed. The Executor will proceed to WS6-A implementation only upon receipt of the Authority instrument(s) satisfying A0-04, A0-06 and A0-12.

**Verification statement**: this package records readiness evidence only. Zero runtime, grammar, parser, certified-surface, XM8 manifest, EMR or `.fugue/work/` modification performed. All digests, membership counts and repository references verified against the working tree on 2026-12-16 at HEAD `6217047b1753cb224bf1e887cace9e41903f4dbe`.

End of WS6-R-D1..D10 evidence.
