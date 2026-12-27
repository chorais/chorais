# ECOS-F-CLOSE-D4 — Origin-to-Current-State Reconciliation

| Field | Value |
|---|---|
| Deliverable ID | ECOS-F-CLOSE-D4 |
| Deliverable | Origin-to-current-state reconciliation (Instrument 2 §8) |
| Programme | ECOS — Ecosystem Expansion (`.fugue/history/ECOS-ecosystem-expansion/`) |
| Programme posture of record | ECOS programme OPEN · INTER-TRANCHE — ECOS-F:18 ACCEPTED GREEN AND CLOSED 2026-12-24 (refresh 495); STOP pending next authority commission. ECOS-G/H/I/J NOT OPENED / NOT CHARTERED. ECOS-F19 NOT OPENED. |
| Authority instrument | `AUTHORITY-ECOS-F-PROGRAMME-WIDE-FUTURE-CONCERN-RECONCILIATION-01` — ISSUED / OPERATIVE |
| Status | EVIDENCE-ONLY — read-only reconciliation; no register, dormancy record or historical authority record is modified; no destination invented; no disposition upgraded beyond what the extraction ledgers recorded |
| Extraction basis | `.fugue/work/ECOS-F-PROGRAMME-CLOSURE/D-EXTRACT-ECOS-F.md` (primary), `D-EXTRACT-PRE-F-TRANCHES.md` (pre-F historical lineage), `D-EXTRACT-ECOS-E.md` (ECOS-E lineage), `D-EXTRACT-FUTURE-REGISTERS.md` (live register state; governs current-state claims) |
| Companion deliverables | Live-estate snapshot: ECOS-F-CLOSE-D3.md · unassigned/conflicting destinations: ECOS-F-CLOSE-D9.md · security-risk reconciliation: ECOS-F-CLOSE-D6.md · bidirectional references: ECOS-F-CLOSE-D7.md |

**Classification vocabulary (exact):** CLOSED / EVIDENCED · OPEN / ALLOCATED · OPEN / DESTINATION PENDING · CARRIED / ALLOCATED · BLOCKED · DUPLICATE / LINKED · SUPERSEDED · NOT A FUTURE CONCERN. Recorded register labels (e.g. "RETIRED — SUBSTANTIALLY EXPLAINED") are reported verbatim alongside classifications.

**Rules of this reconciliation:**

1. Dispositions are stated **as recorded** in the extraction ledgers; no disposition is upgraded, and no destination is invented. ECOS-G/H/I/J are NOT OPENED / NOT CHARTERED — no concern is recorded as consumed by any of them.
2. No item listed below is closed by silence. Every required disposition carries its own subsection (§5..§16).
3. This EVIDENCE-ONLY deliverable performs no register mutation; where a disposition event is described, the event is the acceptance of the closure instrument, not an edit performed here.
4. Historical labels preserved verbatim under the P-3 no-rewrite rule remain the record of history; this document acknowledges conflicts rather than correcting them in place (CLOSE-AC-13).

---

## 2. Disposition matrix (summary)

| # | Item | Origin | Current live state | Classification |
|---|---|---|---|---|
| 1 | R-32 (FCQR Stream G row 20) | ECOS-F Stream G addendum, RC-CHORD-BLOCK-PRIMITIVE-ADMISSIBILITY | OPEN / DEFERRED, MEDIUM, deadline "ECOS programme completion" — deadline NOT reached | OPEN / ALLOCATED (FCQR-owned; explicitly not consumed by this closure) |
| 2 | DP-4 | `ecos/FUTURE-DOC-wsg-documentation-concerns.md` — PRIORITY CONCERN routed "ECOS-F closure/transition" | Transition point reached; successor route pending Authority determination | OPEN / DESTINATION PENDING |
| 3 | DP-6 | same register — historical access-control documentation, routed WS-S | Consumed by ECOS-F:18 | CLOSED / EVIDENCED |
| 4 | P3, P4, UTDS | CLARIFICATION-01 open-scope list | Explicit re-scope effected by closure-instrument acceptance; determination queue | CARRIED / ALLOCATED (determination queue) |
| 5 | DP-1, DP-2, DP-3, DP-5 | WSG DP register | PRESERVED; re-scoped by closure-instrument acceptance; determination queue | CARRIED / ALLOCATED (determination queue) |
| 6 | BC-5 | ECOS-F:8 charter / realignment / ECOS-G precondition P-2 | Recorded three ways; destination conflict unresolved | OPEN / DESTINATION PENDING |
| 7 | Dormancy-topology text | `PROGRAMME-DORMANCY-ECOS-01.md` | Superseded by ratified realignment; text preserved verbatim | SUPERSEDED |
| 8 | WS-S chain | REALIGNMENT-01 → CLARIFICATION-01 → F17-PRESERVATION → RATIFICATION-01 (SD-1/SD-2/SD-3) | Chain resolved; WS-S consumed by ECOS-F:18 | CLOSED / EVIDENCED |
| 9 | "WS-I" namespace | WSG-C7 register | F:18 workstream designator — PoC delivered; production mesh reserved | CLOSED / EVIDENCED (F:18) + CARRIED / ALLOCATED (production mesh standardisation) |
| 10 | FM-M6 | ECOS-CORE closure record | CONSUMED-BY-FM-M8; residual held in own record by design | CLOSED / EVIDENCED (work-state/tranche-lifecycle scope) + CARRIED / ALLOCATED (residual, in-record) |
| 11 | ECOSG-FC-01 | FCQR Stream H, 2026-12-16 | Pre-opening ECOS-G FCQR candidate; not absorbed by closure | OPEN / ALLOCATED (destination ECOS-G NOT OPENED) |
| 12 | Pre-F lineage potential drops (8 rows) | ECOS-A/B/C/D/CORE SUCCESSOR_INPUTS | Per-row; see §13 | OPEN / DESTINATION PENDING (most) · OPEN / ALLOCATED (E10) |
| 13 | O5 completion-model obligation | `programme-completion-model.md` §2 | Re-homed to ECOS-G/H/I remits by ratified realignment | CARRIED / ALLOCATED (successor obligations) |
| 14 | O9 completion-model obligation | `programme-completion-model.md` §2 | No observed closure disposition; HITL-4 hooks execution never commissioned | OPEN / ALLOCATED (successor governance) |
| 15 | X-5, X-6, G1, CF-SYN-1 | WSG-C7 + F17 closure §5.2 | Preserved pending Authority confirmation/reservation | OPEN / DESTINATION PENDING |
| 16 | R-33 / R-34 (MVP-21 ledger) | F18-D7 inherited-obligations register | PRESERVED WITHOUT ACTIVATION; owner designation pending | OPEN / DESTINATION PENDING |
| 17 | P5 / P5-R | F17 preservation; F18-3 | Service API posture (OUTCOME-C) behind AG-4; unlock path = AG-4 adjudication | BLOCKED |
| 18 | ED-29..ED-34 legacy mapping | `.fugue/future/future-concern-register.md` | Per-row; see §16 | Per-row (CLOSED / EVIDENCED, CARRIED / ALLOCATED, OPEN / DESTINATION PENDING) |

---

## 3. Programme posture predicate

The ECOS programme is **OPEN · INTER-TRANCHE** as of this closure: ECOS-F:18 was ACCEPTED GREEN AND CLOSED on 2026-12-24 (refresh 495), and the ECOS programme record survives with its STOP condition pending the next authority commission. ECOS-F programme closure is therefore **not** ECOS programme completion. Every deadline, precondition or destination keyed to "ECOS programme completion", "ECOS-F closure/transition" or "ECOS-G opening" is evaluated against this predicate in the subsections below.

---

## 4. Method

Every disposition below maps an historical origin record to its current live state using only the extraction ledgers (Phase A) as evidence. Live-state claims are cross-checked against the current-register extraction (`D-EXTRACT-FUTURE-REGISTERS.md`), which governs. Where two extraction ledgers classify the same item differently, both recorded classifications are reported and the divergence is stated rather than resolved silently. Nothing is inferred from tranche numbering; consumption is asserted only where a recorded disposition evidences it.

---

## 5. R-32 — FCQR Stream G row 20 (RC-CHORD-BLOCK-PRIMITIVE-ADMISSIBILITY)

| Field | Value |
|---|---|
| Origin | FCQR Stream G addendum rows (through 2026-12-22), `.fugue/future/fcqr/INDEX.md` — row 20: R-32, RC-CHORD-BLOCK-PRIMITIVE-ADMISSIBILITY |
| Recorded state | OPEN / DEFERRED, MEDIUM, deadline: **"ECOS programme completion"** |
| Deadline evaluation | **NOT reached.** The ECOS programme remains OPEN · INTER-TRANCHE. ECOS-F programme closure (this instrument) is not ECOS programme completion: the programme record survives closure with ECOS-G/H/I/J NOT OPENED / NOT CHARTERED and the STOP condition pending the next authority commission. The recorded deadline therefore has not arrived, and the row cannot be treated as due. |
| Disposition | **Stays OPEN / DEFERRED, FCQR-owned.** Explicitly **NOT consumed by this closure** — the closure acknowledges the deadline dependency visibly (here and in ECOS-F-CLOSE-D3.md §4.5) so it is not silently left pending, but performs no FCQR mutation and no admissibility determination. R-32's future disposition is an FCQR authority event triggered by actual ECOS programme completion, whenever the Authority records that completion. |
| Classification | OPEN / ALLOCATED (FCQR-owned, deferred) |

**Explicitly dispositioned, not closed by silence.** If the reader takes one fact from this deliverable: R-32's deadline did not fire, and nothing in the ECOS-F closure package discharges it.

---

## 6. DP-4 — Generated-corpus reconciliation, PRIORITY CONCERN

| Field | Value |
|---|---|
| Origin | `ecos/FUTURE-DOC-wsg-documentation-concerns.md` (FUTURE-DOC-DP-4); `Tranche-17-Applications-Trust/DP-D10-FUTURE-CONCERNS-REGISTER.md`; `ECOS-F17-REMAINING-WORK-AND-CLOSURE-OPTIONS-01.md` §1.1 |
| Recorded state at origin | PRIORITY CONCERN; routed **"ECOS-F closure/transition"**; explicit Authority phase determination required (closure/transition execution vs F:18 carry) — direct, named input to this closure milestone |
| Transition event | **This closure is the named transition point.** The route label "ECOS-F closure/transition" names exactly this instrument. The acceptance of the closure instrument is the recorded disposition event for the route: the ECOS-F closure/transition phase has now occurred, and the concern can no longer route to a phase that has ended. |
| Disposition | **OPEN / DESTINATION PENDING.** The concern remains visible in the WSG DP register and in the closure record; it is NOT closed by silence and NOT absorbed by FM-M8, FCQR, or any successor programme (ECOS-G/H/I/J are NOT OPENED / NOT CHARTERED — no successor route may be recorded by this deliverable). What remains for the Authority: determination of DP-4's successor route (the still-open phase question — closure/transition execution having reached its instrument — and where the generated-corpus reconciliation concern lives next). The destination is not invented here; it is queued for Authority determination (also visible in ECOS-F-CLOSE-D9.md). |
| Classification | OPEN / DESTINATION PENDING |

---

## 7. DP-6 — Historical access-control documentation

| Field | Value |
|---|---|
| Origin | `ecos/FUTURE-DOC-wsg-documentation-concerns.md` (FUTURE-DOC-DP-6); WSG-C7 chain |
| Recorded state | Routed WS-S (implementation-dependent) → ECOS-F:18 WS-S |
| Consumption evidence | WS-S (Trust Fabric) was realised by ECOS-F:18 — F18-2 Delegation & Trust Fabric; F18-3 P5-R secure-service foundation (per `AUTHORITY-ECOS-F-17-PRESERVATION-AND-TRANSITION-01.md` chain and the F17/F18 closure records). DP-6 rode the WS-S route and was consumed with it. |
| Disposition | **CLOSED / EVIDENCED (consumed by ECOS-F:18).** Residual security concerns arising from the trust-fabric realisation live in `.fugue/future/risks/LATTICE-F-18-SECURITY.md` (SEC-001..013), not in DP-6. |
| Classification | CLOSED / EVIDENCED |

---

## 8. P3, P4, UTDS, DP-1..DP-5 — the Tranche Completion Rule re-scope

`AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-CLARIFICATION-01.md` records the **Tranche Completion Rule**: ECOS-F is incomplete until WS-S / Trust Fabric / Identity / AuthN / AuthZ / RBAC / Secrets / Keys / Encryption / Governance Stewardship are complete **or explicitly re-scoped**, with open scope preserved: WS-S, **P3 (Operator Surface Completion)**, **P4 (Iceberg Preservation Package)**, **UTDS (Understanding Tension Derivation Surface)**, **DP-1..DP-6**.

State at closure: WS-S / Trust Fabric / Identity / AuthN / AuthZ / RBAC were consumed by ECOS-F:18 (with carried security risks — see §10). That leaves P3, P4, UTDS and DP-1..DP-6, of which DP-6 was consumed (§7). The rule therefore demands an explicit re-scope or disposition for the remainder **at this closure** — they may not ride past it.

**Disposition event:** the acceptance of this closure instrument **is the explicit re-scope required by the Tranche Completion Rule.** Each remaining item is recorded individually below — none is closed by silence:

| Item | Recorded state | Disposition at closure | Classification |
|---|---|---|---|
| P3 — Operator Surface Completion | Open scope preserved for ECOS-F completion (`CLARIFICATION-01` open-scope list) | ECOS-F completion scope closes with the programme; the concern is carried forward under the re-scope and queued for allocation by the successor-allocation determination | CARRIED / ALLOCATED (determination queue: successor allocation) |
| P4 — Iceberg Preservation Package | Open scope preserved (same source) | Same re-scope; carried forward; queued for allocation | CARRIED / ALLOCATED (determination queue: successor allocation) |
| UTDS — Understanding Tension Derivation Surface | Open scope preserved (same source) | Same re-scope; carried forward; queued for allocation | CARRIED / ALLOCATED (determination queue: successor allocation) |
| DP-1 — documentation concern 1 | PRESERVED (enrichment concern; does not block WS-G closure per CLOSURE-ASSESSMENT-DISPOSITION-01 §6.4) | Carried under the re-scope into the documentation-reconciliation estate; queued for allocation | CARRIED / ALLOCATED (determination queue: successor allocation) |
| DP-2 — documentation concern 2 | PRESERVED (same basis) | Same | CARRIED / ALLOCATED (determination queue) |
| DP-3 — documentation concern 3 | PRESERVED (same basis) | Same | CARRIED / ALLOCATED (determination queue) |
| DP-5 — documentation concern 5 | PRESERVED (same basis) | Same | CARRIED / ALLOCATED (determination queue) |
| DP-4 | PRIORITY CONCERN routed "ECOS-F closure/transition" | Separately dispositioned — see §6 | OPEN / DESTINATION PENDING |
| DP-6 | Routed WS-S | Consumed by ECOS-F:18 — see §7 | CLOSED / EVIDENCED |

**Note on classification:** the D-EXTRACT-ECOS-F ledger classified P3/P4/UTDS/DP-1..DP-5 as OPEN-ALLOCATED against the destination "ECOS-F completion / successor authority". With ECOS-F completion now closing, the live posture of this reconciliation is CARRIED / ALLOCATED with the determination queue (successor allocation) as the recorded next decision point. The open-scope preservation of record is not weakened: preservation continues until the Authority records the allocation.

---

## 9. BC-5 — provider onboarding reservation vs realignment routing (clearest recorded conflict in the corpus)

| Field | Value |
|---|---|
| Origin (three recorded ways) | (a) **ECOS-F:8 charter** (`ECOS-F-8-charter-approval-determination-authority-act.md`, BC-1..BC-8): "provider onboarding reserved to **ECOS-G**". (b) **Ratified realignment mapping** (`AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-01.md` ratified 2026-12-11; echoed by the clarification): "**BC-5 Resolution**" is a remit line of **ECOS-H** (Data & Flow). (c) **ECOS-G opening precondition P-2** ("BC-5 disposition") recorded **OUTSTANDING** (`ECOS-F17-STATE-OF-PLAY-BASELINE-AND-TRANCHE-INVENTORY-01.md`; `ECOS-F17-REMAINING-WORK-AND-CLOSURE-OPTIONS-01.md` §1.3). |
| Analysis | These are not necessarily contradictory as *activities* — an onboarding reservation (ECOS-G), a resolution remit (ECOS-H) and an opening precondition (P-2) can coexist — but the recorded **destination for the BC-5 concern itself diverges**: ECOS-G in the charter, ECOS-H in the realignment. A closure that picks one silently would rewrite the other record. This is the clearest recorded-destination-vs-realignment tension in the corpus (D-EXTRACT-ECOS-F §4.2 item 5). |
| Current live state | ECOS-G: NOT OPENED / NOT CHARTERED (refresh 495). ECOS-H: no destination records name it; collective NOT-OPENED statements only. P-2 remains OUTSTANDING as an ECOS-G opening precondition. |
| Disposition | **OPEN / DESTINATION PENDING — requiring Authority determination before ECOS-G opens.** The conflict is recorded here (and flows to ECOS-F-CLOSE-D9.md) rather than resolved by this closure. Neither ECOS-G nor ECOS-H is recorded as the destination by this deliverable; the Authority must determine which record governs before the ECOS-G opening precondition P-2 can be discharged. |
| Classification | OPEN / DESTINATION PENDING |

---

## 10. WS-S chain — three-way routing supersession, resolved

| Field | Value |
|---|---|
| Origin chain | `AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-01.md` routed WS-S → ECOS-I → `AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-CLARIFICATION-01.md` ruled WS-S remains ECOS-F scope → `AUTHORITY-ECOS-F-17-PRESERVATION-AND-TRANSITION-01.md` recorded WS-S PRESERVED · ROUTED TO ECOS-F:18 → `AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01.md` issued **SD-1 / SD-2 / SD-3 supersession rulings**, with doctrine: "ECOS-F completes the trust model. ECOS-I consumes and extends the trust model." |
| Consumption evidence | WS-S (Trust Fabric — Identity, AuthN, AuthZ, RBAC, Service Trust, Secrets, Keys, Encryption, Federated Trust) realised by ECOS-F:18: F18-2 Delegation & Trust Fabric; F18-3 P5-R secure-service foundation. |
| Disposition | **CLOSED / EVIDENCED (consumed by ECOS-F:18)** — citing RATIFICATION-01's SD-1/SD-2/SD-3 explicitly as the rulings that resolve the three-way supersession chain. Residual security concerns are carried in `.fugue/future/risks/LATTICE-F-18-SECURITY.md` (see ECOS-F-CLOSE-D6.md). |
| Classification | CLOSED / EVIDENCED |

---

## 11. "WS-I" namespace disambiguation — F:18 workstream vs programme ECOS-I

| Field | Value |
|---|---|
| The ambiguity | The WSG-C7 register routes **DR-1..DR-10** (distributed-registry consumption floor) and **FUTURE-IPD-003..005** to "WS-I". In that corpus "WS-I" denotes the **ECOS-F:18 workstream** (Initial Distributed Registry / PoC Mesh / Cross-System Call Semantics — charter ratified), **NOT programme ECOS-I**. Meanwhile SCD-PD-9 records "mesh reserved to ECOS-I", referring to the programme. Both statements are true simultaneously and must not be conflated. |
| F:18 workstream disposition | The PoC was delivered in F:18 (F18-4 Distributed Registry and PoC Mesh Direct Implementation Commission): DR-1..DR-10 and FUTURE-IPD-003..005 consumed by ECOS-F:18. **CLOSED / EVIDENCED (consumed by ECOS-F:18).** FUTURE-IPD-006 routed to the RC Programme — OPEN / ALLOCATED outside ECOS-F. |
| Programme ECOS-I disposition | **Production / federated mesh standardisation remains reserved** (SCD-PD-9; RATIFICATION-01 doctrine "ECOS-I consumes and extends the trust model"). CARRIED / ALLOCATED — destination recorded per the realignment as the ECOS-I remit (Identity & Trust), which is **NOT OPENED / NOT CHARTERED**; no consumption is recorded or implied. |
| Standing ambiguity note | The letter "ECOS-I" is also reused historical topology (original programme map); and "WS-I" appears in no other programme's records as a concern destination. Any future record citing "WS-I" or "ECOS-I" without a date inherits this ambiguity; this section is the disambiguation of record. |

---

## 12. FM-M6 — Project Scope formalisation

| Field | Value |
|---|---|
| Origin | ECOS-CORE closure session log recorded "FM-M6 Project Scope formalisation" as a future concern with **no recorded destination anywhere** (pre-F extraction drop flag). The standalone record now exists at `.fugue/future/FM-M6-CANDIDATE-project-scope-future-concern.md`. |
| Recorded current state | **CONSUMED-BY-FM-M8** for work-state and tranche-lifecycle scope (ADDENDUM 02, `AUTHORITY-FUGUE-FM-M8-RATIFICATION-AND-IMPLEMENTATION-DIRECTION-01` §4/§5; disposition record RAT-D3) **+ residual future concern preserved in the FM-M6 record itself** (Project Scope as first-class model; Themes; project-level ownership for cross-cutting outputs; cross-cutting ADR representation; project-level provenance/discovery surfaces). |
| Disposition | Work-state / tranche-lifecycle scope: **CLOSED / EVIDENCED** (consumed by FM-M8 ratification). Residual Project Scope concern: **CARRIED / ALLOCATED — held in its own record by design.** Per the disposition's anti-duplication instruction, **no covering concern exists elsewhere**; the residual is deliberately not duplicated into any directory view, and is not to be pursued pending the Recommended Future Trigger. The ECOS-CORE-era drop flag (no recorded destination) is superseded by the existence of the named record — no silent orphan remains. |
| Classification | CLOSED / EVIDENCED (consumed scope) · CARRIED / ALLOCATED (residual, in-record by design) |

---

## 13. ECOSG-FC-01 — pre-opening FCQR candidate for ECOS-G

| Field | Value |
|---|---|
| Origin | `FCQR-CANDIDATE-ECOS-G-INTERPOLATION-SEMANTICS-01.md` (authority direction 2026-12-16); entered FCQR Stream H |
| Recorded state | Structured provider-content binding (hosted structured-input carriage F-4 consolidated into the same single-point concern); destination **ECOS-G NOT OPENED**; the entry confers no implementation authority; language-level changes route via the Chord language-evolution path (RC-WS3C-2 family) |
| Disposition | **Not absorbed by this closure.** The record itself states no dormancy record is consumed and that opening ECOS-G remains a separate authority act. ECOS-F closure neither adopts the candidate as its own residual nor records ECOS-G as opened. The candidate remains a visible pre-opening FCQR concern (also inventoried in ECOS-F-CLOSE-D3.md §3.8) that the ECOS-G opening authority will encounter. |
| Classification | OPEN / ALLOCATED (recorded FCQR candidate; destination ECOS-G NOT OPENED / NOT CHARTERED) |

---

## 14. Pre-F lineage — potential drops from ECOS-A..ECOS-CORE (explicit rows; no disposition upgraded)

The pre-F extraction flagged chains with **no recorded consumption**. Each flagged item gets an explicit row here with the extraction ledger's own classification, unchanged. None is closed by silence; none is assigned a destination the ledgers did not record. Where a recorded ownership-fit class exists, it is reported as recorded (a class is not an allocation).

### 14.1 Explicit drop-register rows

| Row | Item | Origin & recorded chain | Current live state | Classification (as recorded in the extraction ledger) |
|---|---|---|---|---|
| 1 | ECOS-A uncommissioned candidate — **envelope-evidence surfacing** | `ECOS-A/SUCCESSOR_INPUTS.md`; carried explicitly by ECOS-B §5; **not re-carried** by ECOS-C, ECOS-D or ECOS-CORE | Potential drop between ECOS-B and ECOS-C; no pickup record exists anywhere in scope | OPEN / DESTINATION PENDING |
| 2 | ECOS-A uncommissioned candidate — **T2 classifier expansion** | Same chain (ECOS-A → ECOS-B §5; not re-carried by C/D/CORE) | Potential drop between ECOS-B and ECOS-C | OPEN / DESTINATION PENDING |
| 3 | **U-C3-1** (ECOS-C FS-5 unknown) | `ECOS-C/SUCCESSOR_INPUTS.md` FS-5 class — ownership-fit class only; **not re-carried** by ECOS-D/CORE | The pre-F extraction records this item as directly relevant to the current ECOS-F closure and surfaced to the closure authority — this row is that surfacing. The ownership-fit class is a class, not an allocation; no destination is asserted | OPEN / DESTINATION PENDING |
| 4 | **U-C3-3** (ECOS-C FS-5 unknown; recorded class "Future RC") | Same FS-5 ownership-fit-class-only chain; not re-carried | Recorded class "Future RC" is reported verbatim; no allocation to any RC record is asserted by this deliverable | OPEN / DESTINATION PENDING |
| 5 | **U-C3-4** (ECOS-C FS-5 unknown) | Ownership-fit class only (aligns ECOS-E per class, as recorded); not re-carried by ECOS-D/CORE | No consumption record; no allocation asserted | OPEN / DESTINATION PENDING |
| 6 | **U-C4-1** (ECOS-C FS-5 unknown) | Ownership-fit class only (aligns ECOS-E per class, as recorded); not re-carried by ECOS-D/CORE | No consumption record; no allocation asserted | OPEN / DESTINATION PENDING |
| 7 | **E10 draft-ADR filing** (ECOS-A) | `ECOS-A/SUCCESSOR_INPUTS.md` §1 row 8 — routed to the external ADR process | No consumption evidence found anywhere; the draft remains **DRAFT-NOT-RATIFIED** in the ECOS-A directory | OPEN / ALLOCATED (external ADR process — destination as recorded; consumption unverified) |
| 8 | **§E1 disposition note** (ECOS-D) | `ECOS-D/SUCCESSOR_INPUTS.md` — disposition note recorded as "proposed, never performed" | The programme-record governance action it proposes was never executed; no pickup record | OPEN / DESTINATION PENDING |
| 9 | **inheritance_sanity.py RETIRE CANDIDATE** (RET-1 doctrine) | `ECOS-B/SUCCESSOR_INPUTS.md` row 2; restated through ECOS-C and ECOS-D successor inputs (restatements are DUPLICATE / LINKED of one underlying concern) | Standing since ECOS-B; **never retired** in any in-scope record | OPEN / DESTINATION PENDING |
| 10 | **FM-M6 Project Scope formalisation** (ECOS-CORE drop flag) | ECOS-CORE closure session log — "no recorded destination anywhere" | **Superseded state:** the FM-M6-CANDIDATE record now exists (see §12) — the drop flag no longer describes the live estate | Resolved by §12 (CLOSED / EVIDENCED + CARRIED / ALLOCATED in-record) |

### 14.2 Related surfaced items (same pre-F extraction; recorded for completeness, not ECOS-F-origin)

- **Externally-owned items (E2, E4, E5, E7, E6 residuals, AD-63, DependencyGraphBuilder, HITL-3 Part 7)** — routed to external owners or pending authority; no ECOS-side pickup evidence. Not drops in the strict sense, but unverified; they remain with their recorded destinations.
- **ECOS-C closure reservations (5) + U-C5-1 (Authority Reserved)** — remain open at programme level per the pre-F extraction; surfaced alongside the drops above.
- **P-5/P-8 → DX Programme; P-6 → ECOS-E** — destinations recorded but outside ECOS-F scope; consumption unverifiable from in-scope records. Not dispositioned here beyond visibility.
- **Duplicate-restatement discipline:** the pre-F extraction records that P-5/P-8, P-6, `_diag_golden.py`, inheritance_sanity.py, §A5 suite-green and XM8 are restated across ECOS-B → ECOS-C → ECOS-D → ECOS-CORE successor inputs. These are DUPLICATE / LINKED restatements of single underlying concerns; any future dispositioning must count each underlying concern **once**.

---

## 15. Completion-model obligations and reserved-to-Authority items

### 15.1 O5 — provider implementations across four domain groups

| Field | Value |
|---|---|
| Origin | `programme-completion-model.md` §2 — "Provider implementations across all four recorded domain groups (cognition & memory; knowledge & content; data & flow; identity & trust)"; original tranche-frame loci ECOS-E…H |
| Re-homing | The ratified realignment (`AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-01.md`) re-mapped the realised topology: knowledge & content → **ECOS-G**; data & flow → **ECOS-H**; identity & trust → **ECOS-I** (cognition & memory was realised in the ECOS-E lineage). O5 is thus re-homed to the ECOS-G/H/I remits by the realignment — the original loci text is preserved verbatim under the P-3 no-rewrite rule. |
| Disposition | **CARRIED / ALLOCATED (successor obligations under the realignment).** ECOS-G/H/I are NOT OPENED / NOT CHARTERED; no successor obligation is discharged or assumed by this closure. The obligation travels with the realignment record. |
| Classification | CARRIED / ALLOCATED |

### 15.2 O9 — unified ecosystem discovery model / HITL-4 capability-negotiation hooks

| Field | Value |
|---|---|
| Origin | `programme-completion-model.md` §2 — "Unified ecosystem discovery model … capability negotiation hooks available for HITL-4 validation" |
| Recorded state | **No observed closure disposition in ECOS-F records.** Corroborating lineage: the ECOS-E extraction records the O9/HITL-4 residual reconciled **by mapping only** (five realised hook surfaces; six governance-facing HITL-4 input structures) with multi-node validation execution **never commissioned**, routed to GOV / a future HITL-4 programme. |
| Disposition | **OPEN / ALLOCATED — open completion-model obligation for successor governance.** Recorded visibly here so the obligation survives the closure; execution remains with successor governance, not with ECOS-F. |
| Classification | OPEN / ALLOCATED |

### 15.3 Reserved-to-Authority items — each visibly pending

| Item | Recorded state | Current live state | Classification |
|---|---|---|---|
| X-5 | PRESERVED PENDING AUTHORITY CONFIRMATION (WSG-C7 + F17 closure §5.2) | No commissioning instrument exists | OPEN / DESTINATION PENDING |
| X-6 | PRESERVED PENDING AUTHORITY CONFIRMATION (same sources) | No commissioning instrument exists | OPEN / DESTINATION PENDING |
| G1 | PRESERVED PENDING AUTHORITY CONFIRMATION (same sources) | No commissioning instrument exists | OPEN / DESTINATION PENDING |
| CF-SYN-1 — Synthesis Formation-Act SDK + Standalone Tension SDK | RESERVED TO AUTHORITY (WSG-C7) | No commissioning instrument exists | OPEN / DESTINATION PENDING |
| Formulate Contract Family | DEFERRED · NOT REJECTED (WSG-C7) — related family item, recorded for completeness | Authority commissioning pending | CARRIED / ALLOCATED |
| R-33 / R-34 (MVP-21 successor handover, 21-concern ledger) | PRESERVED WITHOUT ACTIVATION … **OWNER DESIGNATION PENDING** (`AUTHORITY-ECOS-F-18-OPENING-01/F18-D7-INHERITED-OBLIGATIONS-AND-DECISION-REGISTER-01.md`; separate governance lane MVP-CL-06; CHORAIS-MVP-ER-01 closure) | Lane exists; owner undesignated | OPEN / DESTINATION PENDING (owner designation pending) |
| WS-8 / WS-10 (related MVP-lane rows) | PRESERVED WITHOUT ACTIVATION; deferred / routed; Chorais-side consumer routing of record | Lane exists | CARRIED / ALLOCATED |
| WS-11 (MVP successor) | DEFERRED / ROUTED to MVP lane | Lane exists | CARRIED / ALLOCATED |
| P5 / P5-R — Service Interfaces | P5-D design complete; P5-R secure-service foundation implemented by ECOS-F:18 F18-3; Service API posture (registry write services, exchange import at scale, future Synthesis service — OUTCOME-C) **remains AG-4-gated** (`AUTHORITY-ECOS-F-17-PRESERVATION-AND-TRANSITION-01.md`; `ECOS-F17-WSG-RECONCILIATION-01.md` OSSD-RA-D6; SDK determination report) | Blocked at the AG-4 gate | **BLOCKED** — unlock path of record: **AG-4 governance adjudication** → future service commissioning |

None of the above is silently abandoned: each remains a visible, pending record with its recorded next decision (Authority confirmation/reservation, owner designation, or AG-4 adjudication).

---

## 16. ED-29..ED-34 — legacy mapping to current state

| ID | Recorded disposition | Current live state | Security linkage | Reciprocal status | Classification |
|---|---|---|---|---|---|
| ED-29 — Registry Family Federation Model | RETIRED — SUBSTANTIALLY EXPLAINED (AD-PRR-01-01 §4) | Substantive residue routed to the **Families ADR scope (ADR-FAM-01/02, Wave lineage)**. The destination record still names "ECOS-F Part Two" with release **Unassigned** — a lapsed destination (see ECOS-F-CLOSE-D9.md); the Families ADR routing is the operative residue path. Historical record **not rewritten**; the 2026-12-24 additive cross-reference note preserves original content (register mutation discipline). | SEC-001 (TM4-08), SEC-002 (TM4-10), SEC-006 (anti-entropy), SEC-007 (conflict-resolution) — additive cross-reference note added **2026-12-24** | Risk-register backlinks ADDED; ED-29 record carries the additive note — **reciprocal COMPLETE** | CARRIED / ALLOCATED (residue → ADR-FAM-01/02); disposition label of record: RETIRED — SUBSTANTIALLY EXPLAINED |
| ED-30 — Registry Identity / Addressability / Resolution | RETIRED — PARTIALLY RESOLVED (AD-PRR-01-01 §5) | Residue routed to **ADR-ID-01 / ADR-ADDR-01 / ADR-RES-01** (Families Wave 1); destination record release Unassigned | none | Yes — residue routed to named ADR records | CARRIED / ALLOCATED (residue → ADR-ID/ADDR/RES-01); disposition label of record: RETIRED — PARTIALLY RESOLVED |
| ED-31 — Stimulus Surface / Reinforcement / Memory Telemetry | OPEN — FUTURE CONCERN (Unresolved, Not Scheduled) | Depends on F12-FC1 (ECOS-F:12 forward concern 1, standing). Destination record names "ECOS-F Part Two" with release **Unassigned**; **no separate successor record exists beyond the register entry itself** (see ECOS-F-CLOSE-D9.md — destination Unassigned, authority determination required). The ECOS-F extract additionally records the destination as "future authority work" — reported without upgrade. | none | No destination record to reference back; the master-register entry is the only record | OPEN / DESTINATION PENDING |
| ED-32 — Chorais / Lattice Event Model Consolidation | OPEN — FUTURE CONCERN (cross-part) | Depends on F11-FC12 (ECOS-F:11 forward concern 12, standing). Cross-part; release **Unassigned**; **no separate successor record exists** (see ECOS-F-CLOSE-D9.md). | none | Same — register entry is the only record | OPEN / DESTINATION PENDING |
| ED-33 — Registry Precedence-Overlay Reconciliation | RETIRED — DISCHARGED (AD-ADR-RES-02-SUBMISSION-01 §17, via **ADR-0154**) | Discharged; **ADR-0154 is the disposition record**. The ECOS-F extraction separately records that the ED-33 dependency family's OB-2 / OB-4 / OB-7 deferred implementation-alignment items remain future authority work — carried as recorded, not part of the ED-33 discharge. | none | Yes — discharged via named ADR | CLOSED / EVIDENCED (discharge via ADR-0154); OB-2/OB-4/OB-7: OPEN / ALLOCATED (future authority work, as recorded) |
| ED-34 — Confidence Recommendation Carriage Hardening | OPEN — FUTURE CONCERN (Unresolved, Not Scheduled) | **Booked into the rc view 2026-12-11** (live, RC-owned) **+ POST-1.0 horizon as ECH-02**. Negative determination of record: recommendations remain optional. | none | Yes — rc view records the booking; post-1.0 lists ECH-02 | OPEN / ALLOCATED (RC + POST-1.0 horizon, as recorded) |

---

## 17. Reconciliation statement

1. **Not closed by silence:** R-32 (§5), DP-4 (§6), BC-5 (§9), the pre-F drop register (§14) and every reserved-to-Authority item (§15) carry explicit, individually-sectioned dispositions in this deliverable.
2. **Explicit re-scope effected:** the acceptance of this closure instrument is the explicit re-scope the Tranche Completion Rule requires for P3, P4, UTDS and DP-1..DP-5 (§8), with DP-6 evidenced as consumed (§7).
3. **Supersessions acknowledged, not rewritten:** the dormancy-topology text (PROGRAMME-DORMANCY-ECOS-01.md) is superseded by the ratified realignment and preserved verbatim under the P-3 no-rewrite rule; the conflict is acknowledged here only (§18). The WS-S chain resolves via RATIFICATION-01's SD-1/SD-2/SD-3 (§10).
4. **No invented destinations:** ECOS-G/H/I/J are NOT OPENED / NOT CHARTERED throughout; no concern is recorded as consumed by or allocated to any of them beyond the realignment's own recorded remit mappings (O5, production mesh, BC-5 pending determination).
5. **Completion-model obligations travel:** O5 re-homed by realignment (§15.1); O9 recorded as an open obligation for successor governance (§15.2).
6. **Cross-references:** destination-unassigned population (SEC-003/004/005/008/009/010/011; ED-31/ED-32; BC-5; DP-4 successor route) → ECOS-F-CLOSE-D9.md. Live-estate snapshot → ECOS-F-CLOSE-D3.md. Security-risk detail → ECOS-F-CLOSE-D6.md. Bidirectional-reference verification → ECOS-F-CLOSE-D7.md.

---

## 18. Dormancy-topology conflict — acknowledgement of record

`PROGRAMME-DORMANCY-ECOS-01.md` (2026-11-22) describes a topology in which ECOS-G = data & flow, ECOS-H = identity & trust, ECOS-I = second-pass plugin — the inverse of the ratified realignment mapping (`AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-01.md`, ratified 2026-12-11: ECOS-G = Knowledge & Content Providers; ECOS-H = Data & Flow; ECOS-I = Identity & Trust; ECOS-J = Plugin Formalisation).

- The realignment **supersedes** the dormancy text as a matter of authority precedence.
- The dormancy record's text is **not corrected** — it is preserved verbatim under the P-3 no-rewrite rule, per the register's mutation discipline and CLOSE-AC-13.
- The conflict is **acknowledged here only**; no dormancy-record edit is performed by this deliverable. **The dormancy text must not be consumed as current topology by any successor reader**; the ratified realignment governs.
- Related standing ambiguity (informational): the letter "ECOS-G" is reused — the original programme map records ECOS-F as "Provider Expansion: Knowledge & Content" and the realignment assigns a new ECOS-G remit (Knowledge & Content Providers). Not a live conflict (the realignment governs), but any record citing "ECOS-G" without a date inherits the letter-reuse ambiguity.

---

*ECOS-F-CLOSE-D4 complete. EVIDENCE-ONLY: read-only reconciliation under `AUTHORITY-ECOS-F-PROGRAMME-WIDE-FUTURE-CONCERN-RECONCILIATION-01`; no historical authority record rewritten; all recordings additive; no destination invented; ECOS-G/H/I/J NOT OPENED / NOT CHARTERED.*

**Sign-off: Zed (FM-M7 Fugue-Fast).**
