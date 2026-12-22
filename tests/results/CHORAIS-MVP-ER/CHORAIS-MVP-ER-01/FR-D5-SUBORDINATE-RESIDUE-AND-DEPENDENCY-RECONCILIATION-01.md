# D5 — Subordinate Residue and Dependency Reconciliation 01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-DESIRABLE-WORKSTREAM-ECOS-AND-FUTURE-CONCERN-ROUTING-COMMISSION-01 (ISSUED)
**Deliverable:** FR-D5
**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Executor:** Zed (FM-M7 Fugue-Fast)
**Date:** 2026-12-22
**Classification:** Governance/routing research — reconciliation only; no residue discharged, merged or implemented

---

## 1. Residue inventory (commission §B5)

Three subordinate residues were mandated for preservation and reconciliation:

| # | Residue | Original source | Recorded disposition to reconcile |
|---|---|---|---|
| 1 | **Option C knowledge-capability set** — Chorais-to-Lattice integration, knowledge discovery, assertion classification and admission, synthesis, Engram construction, understanding reuse | `.fugue/history/CHORAIS-MVP-ER/programme-charter.md` L30 (verbatim quote in FR-D3 §1) | "preserved as desirable late-stage extensions … SHALL NOT block acceptance of the core Chorais MVP"; inventoried in MVP-PC-D2 (desirable inventory + residue table) |
| 2 | **WS3-D advanced memory semantics** | MVP-PC-D2 residue table; WS-3 design evidence `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/workstreams/WS-3/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/D7-memory-persistence-integration-design.md` (existence verified; contents summarised per MVP-PC-D2) | "separate advanced-semantics concern" |
| 3 | **WS3-D Lattice admission** | MVP-PC-D2 residue table; same WS-3 design evidence | "outside mandatory WS-3 acceptance" → aligns to WS-10/ECOS-F |

## 2. Residue 1 — Option C knowledge-capability set reconciliation

Reconciled against the WS-10 and WS-11 mappings produced by this commission (FR-D3 §3, FR-D4 §2):

| Option C element | WS-10 coverage matrix outcome (FR-D3 §3) | WS-11 relationship (FR-D4 §2) | Reconciliation result |
|---|---|---|---|
| Chorais-to-Lattice integration | Consumer integration work NOT YET OWNED (§4 item 1) | Subject 1/9 adjacency (continuity boundaries) | Aligned — routed to WS-10 residual consumer work + WS-11 concern; no duplicate obligation created |
| Knowledge discovery | Already implemented (Lattice side) | — | Preserved as estate fact; Chorais-side invocation remains WS-10 residual (item 2) |
| Assertion classification and admission | Already implemented (Lattice side); refusal semantics → R-02/ECOS-J | Subject 3 (provenance/admission) | Split preserved: Lattice-side capability vs Chorais-side admission invocation; R-02 destination unchanged |
| Synthesis | Already implemented (Lattice side) | — | Preserved; WS-G Synthesis service noted |
| Engram construction | Already implemented (Lattice side) | Subject 4 (Lattice/Engram relationship) | Preserved; WS-G Engram candidates noted |
| Understanding reuse | Dependent on future knowledge/governance decisions | **Subject 2** (reuse) — core WS-11 subject | Preserved as WS-11 assessment subject; not an engineering item of WS-10 alone |

**Conclusion:** the Option C set is **fully reconciled** — every element maps into either the WS-10 coverage matrix or the WS-11 concern statement, with no element dropped, duplicated, or declared implemented on the Chorais side. The charter guardrail (Option C SHALL NOT block core-MVP acceptance) is preserved verbatim and unchanged.

## 3. Residue 2 — WS3-D advanced memory semantics

- Recorded disposition: **separate advanced-semantics concern** (MVP-PC-D2 residue table) — confirmed and preserved.
- Relationship to WS-11: persistent memory is WS-11 concern **subject 5**; the residue remains a *separate* concern. This commission does **not** merge the WS3-D advanced-memory residue into R-33: R-33 records the *understanding-continuity/reuse governance* concern; the advanced-memory semantics concern retains its independent identity and disposition. Cross-reference only (R-33 Origin/Reconsideration-trigger fields note the adjacency).
- No owner designated; no semantics defined; residue preserved unchanged.

## 4. Residue 3 — WS3-D Lattice admission

- Recorded disposition: outside mandatory WS-3 acceptance → aligns to WS-10/ECOS-F (MVP-PC-D2). Confirmed against FR-D3 §5: the Lattice-side admission capability is realised (ECOS-F/Lattice estate); the Chorais-side admission invocation is residual consumer work (FR-D3 §4 item 2); admission-refusal semantics on the Chorais side remain routed to R-02 (ECOS-J or corrective commission).
- **Alignment result: consistent, no conflict.** The WS3-D Lattice admission residue is absorbed into the WS-10 routing posture *as a cross-reference*, not as a transfer: WS-3 closure obligations remain unchanged, and the residue's recorded status is preserved.

## 5. Dependency reconciliation (WS-8 / WS-10 / WS-11)

| Dependency | Holder | Receiving workstream | Reconciliation |
|---|---|---|---|
| D10 same-resolution-path / no-vocabulary-bypass constraint | DECISION-PACKAGE L387 (ratified) | WS-8 (FR-D2 row 1) | Binding on any future WS-8 surface; carried verbatim |
| Certified-surface authority events per transport surface | Standing-pauses review Row 6; P-D2/P-D3 matrices | WS-8 (row 6) | Carried; WS-8 cannot enter without per-surface determination |
| R-27 RC-WS5A-TOOL-BINDING-01 (owner pending) | Register L720-735 | WS-8 (row 4) | Preserved distinct; WS-8 does not absorb R-27; owner designation remains with destination-establishing act |
| R-30 provider-identity representation | Register (2026-12-16) | WS-8 (row 5) | Preserved distinct (non-merge rule) |
| R-01 / R-02 → ECOS-J deferred destinations | Register L14-50 | WS-8 (row 3); WS-10 admission-refusal alignment | Preserved; ECOS-J unopened; no transfer |
| AG-4 service-interface gate | `AUTHORITY-ECOS-F-17-PRESERVATION-AND-TRANSITION-01.md` L251; F:15 SDK-SEAM-01 | WS-10 (network exposure row) | Preserved; no pre-commitment of P5 |
| F:17 D-5 pause (MVP acceptance gate) | `.fugue/state/ecos/active-tranche.md` L126-138 | WS-10 (estate resumption) | Preserved; F:17 resumption sequencing unaffected by this commission |
| WS-7 journal/replay guarantees (CLOSED) | WS-7 closure records; active-tranche `:23` | WS-11 subject 6 | WS-7 guarantees unchanged; WS-11 assessment is against, not over, them |
| WS3-D advanced-memory residue | MVP-PC-D2 | WS-11 subject 5 adjacency | Preserved separate (§3) |
| Option C guardrail | Charter L30 | WS-10 + WS-11 | Preserved verbatim (§2) |

## 6. Preservation rules (per commission and MVP-PC-D4 §5 conventions)

1. **No requirement silently retired:** all WS-8/WS-10/WS-11 requirement elements and all three residues remain of record, each mapped to a destination or an explicit Authority decision point (FR-D2 §4, FR-D3 §3-4, FR-D4 §2-4, §2-4 above).
2. **No requirement duplicated:** each element appears in exactly one receiving lane; cross-references are labelled as such (e.g. §3/§4 separations).
3. **No requirement declared implemented without evidence:** the only "already implemented" classifications in this commission are Lattice-side estate facts, each cited (FR-D3 §2-3); every Chorais-side consumption element is classified unowned/residual.
4. **No owner invented:** every unsettled owner is recorded as OWNER DESIGNATION PENDING (WS-8 rows 2-4; WS-10 residual consumer work; R-33 PRIMARY OWNER).
5. **No residue discharged or merged:** residues 1-3 preserved; R-33 is a new registration, not an absorption.

## 7. AC gate evidence

| Gate | Requirement (commission §B6) | Evidence section(s) |
|---|---|---|
| AC-07 | Subordinate residues (Option C set; WS3-D advanced memory; WS3-D Lattice admission) preserved and reconciled without discharge/merge | §1 (inventory), §2 (Option C × WS-10/WS-11 reconciliation table), §3 (advanced memory kept separate), §4 (Lattice admission alignment), §6 (preservation rules) |
| AC-08 | Dependencies reconciled; no requirement retired, duplicated or declared implemented | §5 (full dependency table), §6 (rules 1-3 with the implemented/unowned distinction) |

---

*End of FR-D5. Reconciliation only; residues, dependencies and recorded dispositions preserved unchanged.*
