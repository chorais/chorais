# P-D2 — Release-Gate Assessment Matrix (SP-03, SP-04)

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01
**Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01
**Authority:** figurativelycthulhu · **Executor:** Zed (delegated sub-agent)
**Date:** 2026-12-15 · **Implementation authority:** NONE

> **Matrix fields per commission §3:** Pause ID / Origin (imposing Authority act) / Restriction (exact prohibited activity) / Release gate (original acceptance condition) / Current evidence (WS-1, WS-4, WS-3 or other evidence) / Gate result (Satisfied / Partial / Unsatisfied) / Recommendation (Lift / Narrow / Retain) / Successor (relevant programme or tranche) / Required act (separate Authority disposition).
>
> **Binding direction (commission §7):** "ALL THIRTEEN PAUSES REMAIN IN FORCE PENDING SEPARATE AUTHORITY DETERMINATION. The Executor SHALL not infer release from the accepted WS3-D implementation." Every row below is assessed independently; every recommendation is **RETAIN**. Where workstream evidence has satisfied part of a pause's original rationale, that is recorded as an **eligibility observation for a FUTURE separate Authority act** — it is not a release recommendation.
>
> **Release rules applied (commission §4):** a pause may be recommended for lifting only where (i) its original release condition is satisfied, (ii) no successor restriction supersedes it, (iii) relevant regression evidence is accepted, (iv) governance and preservation remain intact, (v) no standing architectural prohibition would be bypassed. "Completion of a workstream does not automatically lift a pause."

---

## Matrix — Thirteen Rows

### Row 1 — ADR-RX-01 implementation pause

| Field | Entry |
|---|---|
| **Pause ID** | ADR-RX-01 implementation pause |
| **Origin** | Batch-M session-log §39 (L8564–8566): "no Batch N, no ADR-RX-01 implementation, no cluster cognition work, no handoff-contract implementation"; ECOS debt-register §C1 |
| **Restriction** | ADR-RX-01 implementation, cluster cognition work, handoff-contract implementation |
| **Release gate** | Separate recorded Authority act authorising ADR-RX-01/cluster-cognition-family implementation; lift decision preserved for WS-5/WS-6 commissioning |
| **Current evidence** | WS-1 closed (System Probe R5 END-USER-REALISED WITH QUALIFICATIONS, `AUTHORITY-CHORAIS-MVP-ER-01-WS1-CLOSURE-DISPOSITION-01`, tranche L49–56) — did not touch ADR-RX-01, cluster cognition or handoff-contract surfaces. WS-4 closed R4 concurrency (`…WS4-CLOSURE-CONFIRMATION-01`, tranche L129–137) — scheduling machinery only, "NOT distributed execution, NOT persona/cluster cognition" (tranche L61). WS3-D accepted R4 (tranche L353–363) — memory/output surfaces only. No WS-5/WS-6 commission has ever been issued (tranche L137: "WS-5 NOT YET OPENED — pending its separate commission"; L153: "WS-5 NOT OPENED") |
| **Gate result** | **Unsatisfied** — WS-5/WS-6 were never commissioned, so the preserved lift decision point never matured |
| **Recommendation** | **RETAIN** |
| **Successor** | WS-5 Persona and Cognitive Execution / WS-6 Cluster and Collective Cognition (both unopened, serial-commissioned under R-17-4) |
| **Required act** | Separate Authority act at WS-5/WS-6 commissioning |

*Eligibility observation (not a release recommendation):* the cluster/consensus machinery of record remains R3 COMPONENT-REALISED (Decision-Package D2 §2.4) and no successor restriction has been created against it; nothing in WS-1/WS-4/WS-3 evidence degrades the pause's original rationale. The pause's lift review point (WS-5/WS-6 commissioning) is recorded and intact.

### Row 2 — Post-closure cluster execution/activation/unfencing authority ungranted

| Field | Entry |
|---|---|
| **Pause ID** | Post-closure cluster execution/activation/unfencing authority ungranted |
| **Origin** | Batch-P SUCCESSOR_INPUTS.md §5 item 2, §2 row 8; completion-authority-record §9(d); ECOS debt-register §C2 |
| **Restriction** | "Cluster execution, activation, unfencing — each requires separate recorded authority" |
| **Release gate** | Separate recorded authority grant for cluster execution, activation or unfencing, respectively |
| **Current evidence** | As Row 1: no WS-5/WS-6 commission issued; no unfencing grant exists anywhere in programme history. Tranche L20 (binding): "No persona or cluster stage-kind dispatch, no cluster activation or unfencing, no pause lift". P-S1/P-S2 expired 2026-10-13 with Batch P closure — expiry did not confer authority |
| **Gate result** | **Unsatisfied** — the separate recorded authority was never granted |
| **Recommendation** | **RETAIN** |
| **Successor** | WS-6 Cluster and Collective Cognition (unopened) |
| **Required act** | Separate Authority act granting cluster execution/activation/unfencing, if and when the Authority chooses to commission WS-6 |

*Eligibility observation (not a release recommendation):* the WS-4 scheduling substrate (R4, accepted) provides a proven coordination model that the Authority identified as a precondition for multi-persona cognition (tranche L60); this is successor-readying evidence, not release evidence.

### Row 3 — XM8 freeze discipline

| Field | Entry |
|---|---|
| **Pause ID** | XM8 freeze discipline |
| **Origin** | HITL-3/Batch-P/SUCCESSOR_INPUTS.md §7 item 7; re-frozen 2026-11-25 (`AUTHORITY-AD-XM8-REFREEZE-CLOSE-01`, digest `c9561e06…`) |
| **Restriction** | "Changes to hash-pinned files break pins loudly; require authority-owned re-freeze; new-module pins need their own ruling (RQ-D-3)" |
| **Release gate** | Authority-owned re-freeze of the manifest for any pinned-file change; the pause itself is freeze *discipline* — it persists as the standing rule that governs all re-freezes; it is not lifted by a re-freeze |
| **Current evidence** | Discipline honoured throughout the tranche, with every pinned-file modification authority-authorised and re-frozen: WS-1 closure re-freeze → `6e132f69…` (tranche L54); WS-4 consolidated re-freeze → `924b3c3f…` (tranche L133, "membership 397 → 397 never expanded"); RC-WS4-6 five-surface re-freeze → `c29c6aeb…` (tranche L150, ten-line diff, five entries re-pinned); consolidated re-freeze DEFERRED until WS-3 completion (`…WS3-TRANSITION-AND-XM8-DEFERRAL-01`, tranche L172–183); interim drift ledger with 18 attributed rows, zero unexplained (WS3-D acceptance, tranche L356); consolidated re-freeze preparation separately commissioned (`AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01`). Manifest untouched by this commission (read-only) |
| **Gate result** | **Partial** — the freeze discipline has been honoured flawlessly as process (every drift attributed and authorisation-owned), but the pause is a standing discipline, not a one-time gate: the consolidated re-freeze is commissioned-not-executed, and executing it does not lift the pause |
| **Recommendation** | **RETAIN** |
| **Successor** | CHORAIS-MVP-ER-01 (active tranche); consolidated re-freeze via `AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01` |
| **Required act** | None to retain. Executing the consolidated re-freeze preparation is authorised work under the freeze discipline and is expressly **not** a lift (commission §7 direction; tranche L361: "no manifest modification authorised by this disposition" — the WS3-D acceptance) |

### Row 4 — HITL-3 five-fixture reference-corpus sentinel

| Field | Entry |
|---|---|
| **Pause ID** | HITL-3 five-fixture reference-corpus sentinel |
| **Origin** | HITL-3/Batch-P/SUCCESSOR_INPUTS.md §7 item 8 (P-R9) |
| **Restriction** | "Grammar/parser work breaking the five fixtures is a loud intended signal requiring authority disposition, never patched around" |
| **Release gate** | The sentinel is a standing discipline: it releases never — breakage routes to authority disposition. Its original condition is that breakage is never silently patched around |
| **Current evidence** | No sentinel break recorded across WS-1, WS-4, WS-3, RC-WS4-6 language realisation, RC-FCP-1A aggregate-strategy realisation or C-7a correction. Grammar work in the tranche (RC-WS4-6 Level-S timeout; aggregate-strategy qualifier) executed G4-first with AST-preservation gates LST-AST-1..4 satisfied and round-trip/corpus tests green (tranche L148: 33/33 LST, 87 round-trip, tree-sitter corpus 8/8) |
| **Gate result** | **Satisfied-as-discipline** — the sentinel has never been breached or patched around; it remains in force as a standing rule |
| **Recommendation** | **RETAIN** |
| **Successor** | CHORAIS-MVP-ER-01 (active tranche); grammar-evolution successors (RC-WS4-6 Stream G, RC-FCP-1B) |
| **Required act** | None |

### Row 5 — O-R10 consensus-before-arbitration

| Field | Entry |
|---|---|
| **Pause ID** | O-R10 consensus-before-arbitration |
| **Origin** | `.fugue/history/HITL-3/Batch-O/DECOR.md` L21, L27 |
| **Restriction** | "Arbitration implementation/activation before consensus requires its own authority" |
| **Release gate** | Separate recorded authority for arbitration implementation/activation; the 2026-10-09 ordering-gate satisfaction is explicitly not an activation authority |
| **Current evidence** | No arbitration work commissioned anywhere in the tranche. O-R10 explicitly preserved by the G-14 A′+D ratification (Decision-Package D3 §3.4: "Satisfaction of the O-R10 ordering gate (2026-10-09) is not an activation authority; any arbitration work requires its own explicit recorded authority"). `ClusterExecutor.first_non_empty` is recorded as not cognitive consensus (prohibition recorded in code itself). WS-4's parallel coordination is scheduling, not arbitration |
| **Gate result** | **Unsatisfied** — no arbitration authority act has ever been recorded |
| **Recommendation** | **RETAIN** |
| **Successor** | WS-6 Cluster and Collective Cognition (review point: "whenever cluster/consensus work is commissioned") |
| **Required act** | Separate Authority act for any arbitration work |

### Row 6 — Certified-surface authority requirement (AD-ECOS-D-5-CS-01 pattern)

| Field | Entry |
|---|---|
| **Pause ID** | Certified-surface authority requirement (AD-ECOS-D-5-CS-01 pattern) |
| **Origin** | `AD-ECOS-D-5-CS-01_ECOS-D_5_CERTIFIED_SURFACE_AUTHORITY_DISPOSITION.md`; ECOS-C DECOR L71 |
| **Restriction** | "Provider-path/transport implementation work proceeds only through a certified-surface authority event" |
| **Release gate** | A certified-surface authority event for each provider-path/transport surface |
| **Current evidence** | The System Probe execution surface received its certified-surface authority event: CS-B ratified by `AUTHORITY-CHORAIS-MVP-ER-01-WS1-CERTIFIED-SURFACE-RATIFICATION-01` (2026-12-12; CS-P1..CS-P5 grant + exclusions + gates + stop conditions). The instrument records explicitly: "NO IMPLEMENTATION AUTHORISED. NO PAUSE LIFTED." Tranche L19: "execution itself still requires the R-17-4 commission". Tranche L127 (WS-4 acceptance): "no excluded certified surface touched". WS3-D accepted integrated System Probe execution within the CS-B envelope (tranche L356) |
| **Gate result** | **Partial** — the bounded CS-B exercise satisfied the gate for the one surface it named (the System Probe execution surface); the pause itself governs future provider-path/transport surfaces and was not lifted by the bounded exercise |
| **Recommendation** | **RETAIN** |
| **Successor** | CHORAIS-MVP-ER-01 (active tranche); future provider-path workstreams (WS-2, WS-8) |
| **Required act** | Separate certified-surface authority event per future provider-path/transport surface, per the established AD-ECOS-D-5-CS-01 pattern |

*Eligibility observation (not a release recommendation):* CS-B demonstrated a working narrow-authorisation pattern that a future Authority act could extend surface-by-surface; the pattern is bounded by design and its prior use does not generalise.

### Row 7 — Deterministic-path byte-identity expectation

| Field | Entry |
|---|---|
| **Pause ID** | Deterministic-path byte-identity expectation |
| **Origin** | `ECOS-C/DECOR.md` L71, L114; origin ECOS-A DECOR A-R2 (L16) |
| **Restriction** | "Deterministic-path executions reproduce byte-identical outputs" (standing expectation — deviation requires authority disposition) |
| **Release gate** | The expectation is a standing discipline; it releases never. Its original condition is continuous byte-identity on deterministic paths |
| **Current evidence** | Byte-identity maintained across all implementations. WS-1 System Probe determinism verified in the conformance estate (D5 condition column). WS-4: the double-execution regression (deferred marker's body executed twice) was corrected to exactly-once execution via `precomputed_result` (tranche L100 — "One-authored-body → at-most-one-execution is the replay/determinism-critical invariant"); P4-10 join-evidence replay stability and P4-12 repeated-execution stability pass (tranche L111); deterministic aggregation with merge order always authored source order, completion order never decision-bearing (tranche L99); replay assessment D9 (tranche L112). WS3-D: provenance and replay attribution within the accepted capability set (tranche L356) |
| **Gate result** | **Satisfied-as-discipline** — continuously evidenced and never breached |
| **Recommendation** | **RETAIN** |
| **Successor** | CHORAIS-MVP-ER-01 (active tranche); replay/conformance successor (RC-WS4-5) |
| **Required act** | None |

### Row 8 — Federated six-peer-root shape and frozen API surface

| Field | Entry |
|---|---|
| **Pause ID** | Federated six-peer-root shape and frozen API surface |
| **Origin** | `ECOS-A/DECOR.md` L99; carried ECOS-A..D closure records |
| **Restriction** | "Federated topology and API surface pinned; changes require authority" |
| **Release gate** | Separate authority for any change to the federated topology or API surface |
| **Current evidence** | No WS-1, WS-4 or WS-3 activity scoped any federated surface (D5: "None. WS-1 touches no federated surface"; WS-4 authorised runtime scope contained no federation surfaces; WS-3 surface = binding/memory/output). Untouched throughout the tranche |
| **Gate result** | **Satisfied-as-discipline** — surface untouched; the pin has never been tested by drift |
| **Recommendation** | **RETAIN** |
| **Successor** | Any future federation-scoped workstream (none currently commissioned in this tranche) |
| **Required act** | None |

### Row 9 — Protected-area rules (`docs/adr/`, `docs/design/`, `docs/architecture/`)

| Field | Entry |
|---|---|
| **Pause ID** | Protected-area rules (`docs/adr/`, `docs/design/`, `docs/architecture/`) |
| **Origin** | `.fugue/fugue-config.yaml` (`protected:`); governance core §9/§10 |
| **Restriction** | "Writes approval-gated; `archive/` always protected" |
| **Release gate** | The rules are standing governance; they release never. Their original condition is approval-gating of every protected-area write |
| **Current evidence** | Every protected-area write in the tranche was authority-approved: the ADR-0162 promotion executed "under the established ADR lifecycle skills and CM-1..CM-5 conventions only" via ADDENDUM ADR-0162-GOVERNANCE-01 (tranche L346–347), with `docs/adr/README.md` index updated additively and ADR-0161 left unallocated. The ADR-0151 erratum (identified at Decision-Package §12 NC-1/H-3) was **not** executed without approval — demonstrating the gate held |
| **Gate result** | **Satisfied-as-discipline** — approval-gating honoured on every write |
| **Recommendation** | **RETAIN** |
| **Successor** | CHORAIS-MVP-ER-01 (active tranche); ADR lifecycle successors |
| **Required act** | None |

### Row 10 — SD-1 PostgreSQL standing regression directive (ECOS-F:2:3 D-11)

| Field | Entry |
|---|---|
| **Pause ID** | SD-1 PostgreSQL standing regression directive (ECOS-F:2:3 D-11) |
| **Origin** | `ECOS-F-2-3-postgresql-persistence-provider-disposition.md` "D-11 Standing Regression Directive" (L457ff); re-adopted as P-CON-05 |
| **Restriction** | "PostgreSQL started and available whenever PostgreSQL-backed verification occurs; re-adopted as P-CON-05 (restart chain mandatory on store-semantics change)" |
| **Release gate** | The directive is standing, "obeyed not lifted"; it releases never. Its original condition is PostgreSQL availability whenever PostgreSQL-backed verification occurs |
| **Current evidence** | No store-semantics change performed by WS-1, WS-4 or WS-3 (WS-3 memory work executed through Execution Memory facility contracts; ADR-0113 binding; no persistence-provider surface scoped). The trigger condition ("triggers only if WS-1 verification later scopes persistence surfaces") never fired |
| **Gate result** | **Satisfied-as-discipline** — directive never triggered, never breached |
| **Recommendation** | **RETAIN** |
| **Successor** | Any future persistence-scoped workstream; P-CON-05 (programme-decor.md) |
| **Required act** | None |

### Row 11 — TA-01 D-7 sharding/relationships pause

| Field | Entry |
|---|---|
| **Pause ID** | TA-01 D-7 sharding/relationships pause |
| **Origin** | `ECOS-F-TA-01-tranche-a-opening-authority-act.md` "D-7 Explicit Exclusions" (L452–478) |
| **Restriction** | "Discovery/Understanding/Collections/Relationships/Governance Runtime/Federation/etc. excluded unless separately authorised" |
| **Release gate** | Separate authorisation for any excluded surface |
| **Current evidence** | No tranche workstream scoped any D-7 exclusion surface (WS-1 fidelity/probe; WS-4 scheduling; WS-3 binding/memory/output — none touch Discovery/Understanding/Collections/Relationships surfaces). The conditionality ("conditional on charter scoping those surfaces") has never activated |
| **Gate result** | **Satisfied-as-discipline** — exclusion never triggered |
| **Recommendation** | **RETAIN** |
| **Successor** | Any future repository-surface-scoping workstream (WS-10 Lattice Knowledge Integration is a plausible future trigger; unopened) |
| **Required act** | None |

### Row 12 — ADR-0137 snapshot/preservation pause

| Field | Entry |
|---|---|
| **Pause ID** | ADR-0137 snapshot/preservation pause |
| **Origin** | `docs/adr/ADR-0137-preservation-snapshot-backup-and-recovery.md` + ECOS-F tranche-register deferral rulings |
| **Restriction** | Runtime implementation of preservation/snapshot/recovery surfaces (deferred absent separate authorisation) |
| **Release gate** | Separate authorisation for runtime preservation/snapshot/recovery implementation |
| **Current evidence** | ADR-0162 (execution suspension, checkpointing, rehydration, recovery) was ratified and promoted 2026-12-15 — **architecture only**: "ACCEPTED / ARCHITECTURALLY RATIFIED — IMPLEMENTATION PENDING"; "no recovery implementation performed or authorised" (tranche L350); REC-01..REC-14 remain future acceptance requirements ("specified, not demonstrated"); RC-WS3D-1 (R-24) OPEN, DEFERRED TO RUNTIME RESILIENCE COMMISSIONING (D-7); the Runtime Resilience successor tranche is adopted but NOT opened (tranche L345). WS3-D acceptance §5 confirms: "no recovery implementation authorised" (tranche L359) |
| **Gate result** | **Unsatisfied** — the release condition (runtime implementation authorisation) has not occurred; only architecture exists |
| **Recommendation** | **RETAIN** |
| **Successor** | Chorais Runtime Resilience successor tranche (adopted, unopened; destination of RC-WS3D-1 / R-24) |
| **Required act** | Separate Authority act commissioning the Runtime Resilience tranche / authorising recovery implementation |

*Eligibility observation (not a release recommendation):* ADR-0162 provides the ratified architecture and the future acceptance baseline (REC-P1..P8, REC-01..REC-14, REC-G1..G12) that a future Runtime Resilience commission could consume; the pause remains intact until then.

### Row 13 — IA-01 optimistic-concurrency deferral

| Field | Entry |
|---|---|
| **Pause ID** | IA-01 optimistic-concurrency deferral |
| **Origin** | ECOS-F Tranche-3 closure-record L241/L279; OP-7 (tranche-map L7572) |
| **Restriction** | "Optimistic-concurrency repository surfaces deferred" |
| **Release gate** | Separate authorisation for optimistic-concurrency repository surfaces |
| **Current evidence** | No optimistic-concurrency repository work performed anywhere in the tranche. (WS-4's "concurrency" is runtime parallel coordination, not repository optimistic-concurrency — the surfaces are disjoint.) The conditionality has never activated |
| **Gate result** | **Unsatisfied** — no authorisation event and no relevant workstream evidence |
| **Recommendation** | **RETAIN** |
| **Successor** | Any future repository-surface workstream (none commissioned) |
| **Required act** | None |

---

## SP-03 / SP-04 satisfaction

- **SP-03 (every release gate assessed):** satisfied — all thirteen rows carry a Gate result (Satisfied-as-discipline ×6: rows 4, 7, 8, 9, 10, 11; Partial ×2: rows 3, 6; Unsatisfied ×5: rows 1, 2, 5, 12, 13).
- **SP-04 (relevant evidence linked):** satisfied — every row cites the specific programme-history instruments and tranche-record sections (lines cited per `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` as read 2026-12-15).

**Row count: 13 of 13. No Lift or Narrow recommendation is made in any row (SP-05 satisfied — no unsupported release recommendation, and no release recommendation at all).**
