# ADR-0104 Amendment Review

**Artefact:** ADR-0104-AMENDMENT-REVIEW.md
**Programme:** Plugin Architecture ADR Programme — ECOS-ecosystem-expansion
**Authority:** figurativelycthulhu (Tech Lead)
**Date:** 2026-10-27
**Disposition Type:** Post-Amendment Validation
**Amendment Commission:** A-1 through A-15 accepted for incorporation

---

# 1. Inputs Considered

## ADR Under Review

```text
docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md
Status: Draft (unchanged)
```

## Governing Review Artefact

```text
ADR-0104-DRAFT-REVIEW.md
Verdict: PASS WITH AMENDMENTS
5 ratification-material amendments
10 clarification amendments
```

## Commission

```text
00-COMMISSION-RECORD.md
ADR-0104 Amendment Commission (A-1 through A-15 accepted as given)
```

## Supporting Inputs

```text
RESOLUTION-SELECTION-AND-RUNTIME-ADMISSION-SHARED-UNDERSTANDING-01.md

CANDIDATE-SETS-AND-QUERY-SURFACES-SHARED-UNDERSTANDING-01.md

Ratified baseline:
ADR-0006
ADR-0095 ADR-0096 ADR-0097 ADR-0098 ADR-0099 ADR-0100
ADR-0101 ADR-0102 ADR-0103

PLUGIN-ARCHITECTURE-ADR-PROGRAMME-RECORD-01.md
```

---

# 2. Executive Summary

**Verdict: PASS**

All fifteen amendments authorised by the ADR-0104 Amendment Commission have been applied to `docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md` and verified as present, complete, and free of contradictory residue.

**Observed:**

```text
Amendments applied:        15 / 15
  Ratification-material:   A-1 through A-5
  Clarification:           A-6 through A-15

ADR size change:           943 → 1469 lines (+526)

Core architecture:         Unchanged
  §4, §4A, §5 untouched
  §22 RA-1 through RA-8 untouched

Header integrity:          Preserved
  Status: Draft (unchanged)
  Date: 2026-10-27 (unchanged)
  Depends On / Blocks: unchanged
```

**Observed:** No architectural redesign occurred. No scope expansion occurred. No new architectural concepts were created. No successor ADR boundaries were modified.

**Observed:** No contradiction was introduced against the ratified baseline (ADR-0006, ADR-0095 through ADR-0103). Boundaries against ADR-0101, ADR-0102, ADR-0103, ADR-0105 and ADR-0106 remain clean.

**Inferred:** The amended ADR faithfully incorporates the accepted review findings while remaining the convergence-point architecture validated by the draft review. The ADR is ready to proceed to ratification-package preparation.

---

# 3. Amendments Applied

All loci are line references into the amended ADR (1469-line state) and were verified during this review.

| ID | Class | Status | Primary Locus | Evidence |
|----|-------|--------|---------------|----------|
| A-1 | Material | Applied | `# 15A. Ratified Baseline Relationships` L992–1112 | Subsections: ADR-0095 L996; ADR-0096 L1016; ADR-0097 L1032; ADR-0098 L1042; ADR-0099 L1052; ADR-0100 L1078; ADR-0006 L1092; Positioning L1100. ADR-0099 subsection records the vocabulary admission (Candidate, Candidate Set, Admission, Outcome) and positions §5.1/§5.2 as admitting definitions of existing vocabulary, with no second Resolution introduced. ADR-0100 subsection records the A5 constraint posture. |
| A-2 | Material | Applied | `## 11.5 FB-3 Disposition` L782 + `# 16` L1114–1149 | §11.5 records that Resolution may fail; identifies the estate fallback synthesis (`runtime_hub_fallback`) as an FB-3 conflict routed to successor work; anchors loud failure at §11.3 L745; routes the ADR-0101 §13.3 outcome taxonomy to §12 / OQ-2; inherits §13.4 distinguishability. §16 consumes ADR-0101 §13.1–13.4 as binding inputs. |
| A-3 | Material | Applied | `## 7.3 Lifecycle` L446 + `## 7.4 Frozen-At-Selection` L470 | §7.3 defines Unrealised / Realised Empty / Realised. §7.4 defines frozen-at-selection posture: candidate ordering frozen at Selection, never refreshed mid-deterministic-stage; replay input at §13; persistence posture recorded (realised-snapshot first, unrealised deferred; rehydration under changed trust constitutes a new execution). |
| A-4 | Material | Applied | `## 8.4 Determinism Boundary` L589 | Explicitly states determinism begins at Selection; pre-selection stages sit outside the ADR-0096 chain; relates to NR-6, §7.4 and OQ-6. ADR-0096 not weakened. |
| A-5 | Material | Applied | `## 15.3 Future Direction` L939 (rewritten) + `## 15.4 Ownership Receipt` L949 | §15.3 now records the Scheduling model destination as unresolved while ownership is resolved. §15.4 records receipt of Scheduling ownership from ADR-0102 §17/§17A (BC-2) and ADR-0103 §14; ownership received and held; deferral applies to model/policy/algorithm only; Topic 5 "When" outcomes (Execute, Queue, Pause, Backoff, Retry, Federate, Fail) received-not-adopted; Scheduling ≠ Admission; relates to OQ-4. |
| A-6 | Clarification | Applied | `## 11.4 Candidate Failure versus Resolution Failure` L755 | Distinguishes candidate-level failure from resolution-level failure with a progression example; failure occurs only on Candidate Set Exhaustion; ordering frozen for replayable progression. |
| A-7 | Clarification | Applied | `## 8.5 Selection Policy Layers` L601 + `## OQ-7` L1427 | Policy layers (Scena Intent, Governance, Node Defaults, Runtime Fallback) recorded as received-not-mandated; precedence routed to new OQ-7; ties routed to OQ-6. OQ-7 requires precedence to be resolved and frozen before progression is deterministic; explicitly distinct from OQ-6. |
| A-8 | Clarification | Applied | `## 10.4 Admission Concerns` L687 | Admission concerns enumerated (Reachability, Existence, Resource Availability, Trust, Governance); inexpensive-first posture recorded as illustrative, not a mandatory ordering; basic-check short-circuit acknowledged; distinguished from resolution-time evaluator surfaces (§21). |
| A-9 | Clarification | Applied | `## 6.1 Canonical Stage Model` L366 | Canonical stage model recorded: Discovery → Matching (ADR-0102) → Filtering (ADR-0102/0103) → Candidate Set → Selection → Resolution → Admission (ADR-0104); Discovery positioned upstream and not owned; Scheduling follows Admission; Execution outside ADR-0104. |
| A-10 | Clarification | Applied | `## 7.1 Purpose` L406ff + §15A ADR-0099 L1052 | Candidate-production flow split: Matching (ADR-0102) → Trait Filtering (ADR-0102) → Resource Filtering (ADR-0103) → Candidate Set → Selection; ADR-0104 owns neither filter. ADR-0099 vocabulary relationship reinforced at §15A. |
| A-11 | Clarification | Applied | `# 18. Relationship To ADR-0103` L1169–1207 | Explicit acceptance of ADR-0103 §13A/§14/§14.1/§14.2 grants (frozen-selection composition, replay evidence, unrealised/realised candidate sets, rehydration, collection semantics); pipeline trust and governance-consequence ownership remains ADR-0105; replay identity remains ADR-0096. |
| A-12 | Clarification | Applied | `## 7.5 Interface Posture` L505 | Candidate Set interface operations (Realise, Refresh, Count, Select, Iterate, Aggregate, Map, Transform, traversal) recorded as anticipated-not-ratified; no API mandated; ordering by stable identity per ADR-0100/0101; naming not ratified per §3A; language surfaces deferred to ADR-0106 (§20). |
| A-13 | Clarification | Applied | `## Consumption Inventory Guardrail` (within `# 21`) L1277–1305 | Successor implementation work shall inventory existing selection, admission, compatibility, scheduling and outcome-recording surfaces before extending them (selection precedence, evaluator package and pipeline stop, hub evaluator gating, compatibility gate shadow mode, distributed scheduler modules, replay verify-equality, raise-based failure recording); consume-or-migrate; parallel mechanisms prohibited; architectural governance only. |
| A-14 | Clarification | Applied | `## OQ-6` L1415 (extended) | Tie-breaking now recorded as composing with ADR-0096 deterministic winner selection plus a recorded tie-break; recording the tie-break alongside frozen selection confirmed consistent. |
| A-15 | Clarification | Applied | `## 11.6 Prerequisites Unsatisfied Placement` L809 | Records the ADR-0102 §12 Topic 2 leaning (lowering-time failure, against late runtime discovery) as a received input; final placement remains open under OQ-2. |

**Observed:** No amendment was partially applied. No amendment required reinterpretation beyond the intent recorded in the draft review.

---

# 4. Review Objectives Validation

## 4.1 Phase 1 — Application

**Observed:** All amendments A-1 through A-15 are present in the live draft at the loci recorded in §3 above. Every ratification-material amendment (A-1 through A-5) is present with its full required content per the amendment checklist.

## 4.2 Phase 2 — Verification

**Observed:** Verification performed against the amended file (1469 lines):

```text
Structural:
  Heading outline           no duplicate sections; sequential numbering
                            (§6.1, §7.3–7.5, §8.4–8.5, §10.4,
                             §11.4–11.6, §15A, §16–§21, OQ-1–OQ-7)
  Fence integrity           spot-reads verified at §7.3–7.5 (L446–515),
                            §15.3/§15.4/§15A seam (L939–1015),
                            §16 (L1114–1149), §18 (L1169–1207),
                            §21 guardrail (L1277–1305)
  Cross-references          §7.4, §11.3–11.5, §13, §15, §20, §21,
                            NR-6, OQ-2/OQ-4/OQ-6/OQ-7 — all resolve
  Open Questions            OQ-1 through OQ-7 all present (L1375–1427),
                            all Deferred, coherent
```

**Observed:** No contradictory text remains. Consistency checks passed:

```text
§15.2 / §15.3 / §15.4 / §24   scheduling coherent — ownership received,
                              model deferred; §24 line remains accurate
§7.2                          consistent with §6.1 canonical stage model
§11.2 (L725)                  consistent with §11.5 / §11.6 — outcome
                              taxonomy remains open, inputs received
§13.3 (L869)                  consistent with §18 grant acceptance
§3A                           consistent with §7.5 interface posture
NR-3                          consistent with §7.1 flow split
§14.2 / §19                   trust ownership untouched (ADR-0105)
```

## 4.3 Scope Discipline

**Observed:**

```text
Core architecture sections    §4, §4A, §5, §22 (RA-1 through RA-8)
                              unchanged — no redesign
Ownership                     not revised
Scope                         not expanded
New concepts                  none created
Successor boundaries          not modified
ADR-0103                      not modified (grants accepted within
                              ADR-0104 §18 only)
Status                        remains Draft
Ratification                  none performed
README                        not updated
Commits                       none created
```

## 4.4 Repository State

**Observed:** `docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md` and `.fugue/history/ECOS-ecosystem-expansion/ADR-0104-DRAFTING/` are untracked in git. One unrelated pre-existing modification (`fugue_docs/session_logs/tranche-X.9/2026-05-29-branch-0-x9-session-log.md`) exists in the working tree and was not touched by this amendment cycle. No files were committed.

---

# 5. Remaining Concerns

All remaining concerns are recorded, non-blocking, and within the commission's design.

## RC-1 — Outcome taxonomy open by design

**Observed:** OQ-2 remains Deferred. A-2/§11.5 and A-15/§11.6 record the ADR-0101 §13.3 taxonomy and the ADR-0102 §12 Topic 2 leaning as received inputs; final placement of `Prerequisites Unsatisfied` and the full outcome taxonomy remains an open architectural question. **Inferred:** This is by design — the draft review recorded the taxonomy as unresolved-with-inputs, and the amendment package preserves that posture rather than inventing a premature determination.

## RC-2 — OQ-7 is a successor implementation obligation

**Observed:** OQ-7 (policy precedence) requires resolution and freezing before candidate progression is deterministic. **Inferred:** ADR-0104 records the obligation; it does not own the implementation of policy layers. The obligation must be discharged during successor implementation work, and the resolution must be frozen before any deterministic selection run depends on policy precedence.

## RC-3 — FB-3 estate conflict remains live

**Observed:** The estate fallback synthesis at `chorais/execution/hub.py` L394–405 (`RuntimeRegistryHub.get_entry`, `source="runtime_hub_fallback"`; ECOS-D records cite the same window as `hub.py` L395–417) conflicts with the §11.5 FB-3 disposition (no silent fallback identity synthesis at resolution time). **Recommended:** This conflict remains live until successor implementation work resolves it. ADR-0104 carries the disposition only; no implementation work was authorised by this commission, and none was performed.

## RC-4 — §24 scheduling line accurate as written

**Observed:** The existing §24 scheduling line remains accurate under the ownership-received / model-deferred posture established by A-5. No edit was required, and none was made.

## RC-5 — ADR-0006 status labelling

**Observed:** ADR-0006's status field reads `Proposed` while the programme treats it as ratified baseline. **Inferred:** Legacy labelling from before the current governance convention. **Recommended:** Programme housekeeping item, non-blocking, to be handled outside this amendment cycle.

---

# 6. Boundary Confirmation

**Observed:** All boundaries remain clean after amendment.

| Counterparty | Post-Amendment Relationship | Status |
|--------------|----------------------------|--------|
| ADR-0101 | Consumed (§16 L1114–1149; §13.1–13.4 as binding inputs; §13.4 distinguishability inherited at §11.5). Plugin / Manifest / Distribution / Identity / Registration not redefined. | Clean |
| ADR-0102 | Consumed (§17; matching and trait-filtering outputs consumed at §6.1/§7.1; capability dependencies consumed). Scheduling ownership receipt recorded at §15.4 per ADR-0102 §17/§17A BC-2. Matching not redefined. | Clean |
| ADR-0103 | Consumed (§18 L1169–1207; §13A/§14/§14.1/§14.2 grants explicitly accepted). Resource observation, filtering, federation, freshness not redefined. ADR-0103 file not edited. | Clean |
| ADR-0105 | Untouched (§19 L1209ff). Trust, integrity, governance consequences remain ADR-0105-owned; ADR-0104 provides participation surfaces only (§10.4, §15A). | Clean |
| ADR-0106 | Untouched (§20). Query syntax, collection syntax, grammar, operators not defined; language surfaces deferred (§7.5, §20). | Clean |
| ADR-0096 | Composed (§8.4: determinism begins at Selection; §7.4 frozen-at-selection; OQ-6/OQ-7 tie and precedence posture). ADR-0096 not weakened; replay identity remains ADR-0096-owned (§18). | Clean |
| ADR-0006 | Consumed (§15A L1092). Compatibility semantics not redefined. | Clean |
| ADR-0095–0100 | Consumed (§15A L992–1112: 0095 L996, 0096 L1016, 0097 L1032, 0098 L1042, 0099 L1052, 0100 L1078). Vocabulary admitted, not duplicated; A5 constraint recorded; no second Resolution introduced. | Clean |

---

# 7. Ratification Readiness Assessment

**Verdict: PASS**

**Inferred:** ADR-0104 is ready to proceed to ratification-package preparation.

Basis:

1. All 15 commissioned amendments are applied and verified present (A-1 through A-15; loci recorded with line references).
2. The core architecture validated by the draft review is unchanged — §4, §4A, §5 and §22 (RA-1 through RA-8) untouched; no redesign, no scope expansion, no new concepts.
3. No contradiction exists against the ratified baseline (ADR-0006, ADR-0095 through ADR-0103).
4. All boundaries (ADR-0101, ADR-0102, ADR-0103, ADR-0105, ADR-0106, ADR-0096, ADR-0006) are confirmed clean.
5. Structural integrity holds: heading outline unique and sequential, cross-references resolve, OQ-1 through OQ-7 coherent and Deferred.
6. Remaining concerns (RC-1 through RC-5) are recorded, non-blocking, and consistent with the commission's design.
7. Header integrity preserved: Status remains Draft; no ratification performed; no README change; no commits.

**Next lifecycle step:** Ratification-package preparation following the ADR-0101, ADR-0102 and ADR-0103 precedent — production of `ADR-0104-RATIFICATION-RECORD.md` and `ADR-0104-RATIFICATION-CHECKLIST.md` only. The ratification act itself remains with the authority.

---

# Amendment Review Scale

```text
PASS

PASS WITH MINOR AMENDMENTS   — not returned
REQUIRES REWORK              — not returned
```

Returned verdict: **PASS**