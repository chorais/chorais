# CAND-0121 Readiness Determination — Relationship Storage Representation and Aggregates

**Determination type:** ADR Readiness Determination (ECOS-F Method, per the CAND-0121 Readiness Determination Commission)
**Candidate:** `CAND-0121-relationship-aggregates.md`
**Target ratification identifier:** ADR-0139
**Determination date:** 2026-11-12

---

## Path And Inputs

**Path used:** A — quality only.
**DECOR status:** No DECOR Assessment Present. (Optional per P-01; absence is not a gap.)

Inputs consumed by reference:

- Candidate ADR — `CAND-0121-relationship-aggregates.md` (read in full during this determination cycle)
- Quality assessment — `CAND-0121-relationship-aggregates-quality-review.md` (49/50, Strong ADR band, DR-01 PASS, verdict PASS)
- Original commission — ECOS-F Stage 1 Commission for CAND-0121 (CQ-01…CQ-10, AB-01…AB-05, anti-pattern set)
- Ratified corpus — ADR-0115…ADR-0138, with particular verification performed during quality review against ADR-0115, ADR-0118, ADR-0119, ADR-0120, ADR-0126, ADR-0128, ADR-0131, ADR-0136, ADR-0137 and ADR-0138 (promoted-text spot checks; all citations in the candidate verified accurate)
- Register sources — ECOS-F-01…05 (post-reconciliation state)

---

## Quality Result Summary

| Field | Value |
|---|---|
| Total score | 49 / 50 |
| Determination band | Strong ADR (48–49) |
| DR-01 | PASS |
| Critical findings | None |
| Major findings | None |
| Minor findings | F-1 (successor-contract numbering labels), F-2 (regeneration-recording qualifier wording), F-3 (typo "Staleness-markering") |
| Commission AP-01…AP-10 | None found |
| Standard AP catalogue | None found |
| Review recommendation | Proceed To Readiness Determination |

---

## Readiness Findings (RD-01…RD-08)

### RD-01 — Commission Completion

**Result: READY**

All ten commission questions CQ-01…CQ-10 are explicitly answered, one determination per question, mapped 1:1 (D-1…D-10). Verified against the Stage 1 Commission: aggregate identity (CQ-01), ownership (CQ-02), storage representation (CQ-03), lifecycle (CQ-04), materialisation (CQ-05), integrity (CQ-06), discovery/observation participation (CQ-07), lifecycle-and-preservation composition (CQ-08), F12-OQ2 disposition (CQ-09), successor/dependency disposition (CQ-10). All five authority boundaries AB-01…AB-05 are honoured (no redefinition of ADR-0118/0119/0120; no storage products, databases, protocols or languages; Representation ≠ Meaning preserved; no claim over schema, governance-mechanics or distributed-fabric scope). No commissioned concern remains unresolved.

### RD-02 — Review Finding Disposition

**Result: Finding Disposition Record (no finding blocks promotion)**

| Finding | Text | Class | Blocks Promotion? | Disposition Route |
|---|---|---|---|---|
| F-1 | Successor contracts cite CAND-0149/CAND-0150, whose register numbering assignment awaits the outstanding reconciliation record | **Administrative** | **No** | Discharge at the next Register Reconciliation Act (already committed by the candidate's Follow-On F-3 posture); alternatively dual-label (number + title) at promotion — a venue-label edit, not architectural substance |
| F-2 | "Where the estate records regeneration acts" qualifier in Determinations 6/8 could be misread as making recording optional | **Editorial (wording robustness)** | **No** | The text already concludes "never silent", so no contradiction exists with ADR-0136 D8 / ADR-0137 D5; a one-clause clarifying edit may be applied at promotion as a non-substantive clarification if the authority directs it — no remediation act is required |
| F-3 | Typo "Staleness-markering obligations" in Costs | **Editorial** | **No** | May be corrected at promotion; purely typographical, no architectural substance |

None of the three findings is architectural; none hides an unresolved concern (RAP-02 explicitly checked — F-1's substance is a register-administration dependency that the candidate itself records and routes; it is not a hidden defect).

### RD-03 — F12-OQ2 Closure Readiness

**Result: READY TO CLOSE**

Determination 9 dispositions F12-OQ2 explicitly: **Resolved upon ratification** — Relationship Aggregates are operational optimisations realised as derived materialised views over canonical relationship records; the first-class-artefact option is excluded. Every dimension the commission requires is dispositioned:

| Dimension | Dispositioned At |
|---|---|
| Classification | Determination 1 (derived material, ADR-0136 D3 materialised-forms family) |
| Ownership | Determination 2 (Synaptic operational stewardship; no new authority) |
| Integrity | Determination 6 (six invariants; canonical records always win) |
| Participation | Determination 7 (acceleration only; no ranking/observation pathway) |
| Recovery | Determination 8 (restore-last; not a recovery input; Recovery ≠ Recomputation) |
| Lifecycle | Determination 4 (no lifecycle state; disposal ≠ deletion; archive excluded) |

The closure carries complete lineage (posed → classification fixed by ADR-0120 D7 → model completion by this record → closure conditional on ratification), preserves the register route, and commits recording to the next reconciliation act — no silent closure. No residual portion is deferred, and no neighbouring open item is disturbed (CAND-0144-NQ1 remains Deferred/Unowned; F12-OQ1/OQ4, DA-FC1, F12-FC1…FC6, F11-OQ2 all stand untouched — verified in Determination 9's register posture).

### RD-04 — Relationship Family Completion Readiness

**Result: READY TO COMPLETE**

The four-record family — ADR-0118 (semantics), ADR-0119 (vocabulary), ADR-0120 (storage representation), ADR-0139 (aggregate model, subject to ratification) — exhausts the family's architectural scope. Verified:

- **No routed relationship concern remains unresolved.** F3-OQ10 (materialisation strategy) stands Resolved by ADR-0120 D7 and is restated, not reopened, by Determination 5. F12-OQ2 closes at this record's ratification (RD-03).
- **No hidden successor is required.** Determination 10's successor set (CAND-0150 schema, CAND-0149 governance, DF-A/B/C distributed fabric) is fully enumerated, read-only, and none of them owes or is owed relationship-family mechanics. Follow-Ons F-1…F-6 are explicit.
- **No dependency gap exists.** The candidate depends only on ratified ADRs (0115/0116/0118/0119/0120/0136/0137/0138 verified) and consumes shared understanding by reference without ratifying it.

The completion claim is correctly framed as ratification-conditional (Determination 10) — apparent completion is made actual at promotion (RAP-06 checked: the claim is evidenced, not asserted).

### RD-05 — Boundary Preservation Readiness

**Result: BOUNDARIES PRESERVED**

The candidate's Determination 10 boundary-preservation record enumerates sixteen consumed ADRs with per-ADR unchanged claims. Independent verification against promoted text (performed during quality review):

- **ADR-0118** — first-class independence and polymorphic-participant discipline unchanged; aggregates reference, never embed (AR-5 rejected).
- **ADR-0119** — Registry Owns Meaning unchanged; aggregate metadata inert.
- **ADR-0120** — Determination 7 elaborated, never redefined; ADR-0120 remains authoritative for record structure, storage invariants and the representation boundary.
- **ADR-0136** — record classification, storage tiers, recovery-state doctrine (never-recomputes consumed verbatim, boundary clarified not narrowed), retention doctrine and D11 governance-bound-transition doctrine unchanged.
- **ADR-0137** — snapshot/backup/recovery/archive/rehydration/regeneration/retention doctrine consumed verbatim; aggregates are pure acceleration.
- **ADR-0138** — no health indicators, metrics or risk constructs created; observation proceeds only under ratified disciplines.

Special verification: **no semantic reassignment** (aggregates never alter relationship meaning or vocabulary), **no authority reassignment** (no new authority; AR-2 rejects governance-gating), **no governance reassignment** (aggregate acts consume no governance), **no lifecycle reassignment** (no lifecycle state attaches; disposal ≠ knowledge deletion; archive never carried by derived material). All four confirmed absent.

### RD-06 — Successor Contract Readiness

**Result: SUCCESSOR SET ACCEPTABLE**

Determination 10's successor set is explicit, bounded, non-blocking and appropriately scoped:

| Successor | Scope | Posture |
|---|---|---|
| CAND-0150 (Canonical Lattice Object Schema) | Consumes Determination 3's six-field aggregate structure as an artefact-class contract; authors field-level schema without redefining aggregate semantics | Primary successor; read-bounded |
| CAND-0149 (Governance Framework Implementation Form) | Consumed read-only; no governance surface created for aggregates | Non-overlapping |
| DF-A (Distributed Fabric Foundations) | Consumed read-only; fabric identity refinement inherited through lineage, never retroactive rewrite | Non-overlapping |
| DF-B (Node And Mesh Membership Model) | Consumed read-only; replication/multi-instance convergence deferred | Non-overlapping |
| DF-C (Placement Policy Framework) | Consumed read-only; no placement semantics authored | Non-overlapping |

No implicit successor contract exists (RAP-04 checked — every obligation is named, including the optional candidates CAND-0116 / Collection Subscription and Eventing / RegistryHub Shared Ecosystem Fabric being explicitly *not* dependencies). The only successor-set caveat is quality finding F-1 (numbering labels pending reconciliation) — administrative, non-blocking (RD-02).

### RD-07 — Architectural Risk Assessment

**Result: LOW**

| Risk Surface | Assessment | Justification |
|---|---|---|
| Aggregate Authority Risk | **Mitigated structurally** | Derived/non-authoritative classification (D-1) anchored to ADR-0120 D7; non-authority-on-conflict invariant; AR-1 explicitly rejects cache-as-truth |
| Aggregate Truth Risk | **Mitigated structurally** | Completeness non-guarantee; semantic-indistinguishability rule makes any divergence a detectable defect, never a signal |
| Distributed Ambiguity Risk | **Correctly deferred, not ignored** | Multi-instance convergence is explicitly recorded as an open operational concern pending DF-A/B/C (Determination 5, Risks, F-2) — the candidate neither ratifies distributed doctrine nor leaves the seam silent |
| Recovery Risk | **None identified** | Never-recomputes list consumed verbatim; no gap-filling; restore-last; regeneration recorded — verified against ADR-0137 D5 promoted text |
| Family Completion Risk | **Low** | Claim is ratification-conditional with a full verification trail (RD-04); the candidate itself flags the claim as authority-verifiable, not self-executing |

No unresolved risk justifies return to authoring, additional review, or deferral.

### RD-08 — Promotion Readiness

**Result: READY FOR DISPOSITION**

| Criterion | Status |
|---|---|
| Architectural Completeness | Satisfied — ten determinations cover the commissioned scope; the problem statement's eight gaps are each answered |
| Evidence Sufficiency | Satisfied — every load-bearing claim carries a verified ratifying citation; shared understanding consumed by reference and labelled unratified |
| Review Sufficiency | Satisfied — 49/50 Strong ADR, DR-01 PASS, no Critical or Major findings, zero anti-pattern instances in both catalogues |
| Register Sufficiency | Satisfied at candidate grade — provenance complete, numbering lineage explicit (elaboration of ADR-0120's register entry, not a re-authoring), reconciliation commitments recorded in Follow-On F-3; F-1 discharges administratively |

**Promotion criteria check:** all satisfied — commission scope complete; quality passed; no Critical findings; no Major findings; minor findings non-blocking (RD-02); F12-OQ2 closure ready (RD-03); family completion ready (RD-04); boundaries preserved (RD-05); promotion risk LOW (RD-07). ADR-0139 is confirmed as the next free corpus identifier (highest ratified: ADR-0138).

---

## Readiness Anti-Pattern Assessment

| # | Pattern | Result | Evidence |
|---|---------|--------|----------|
| RAP-01 | Unresolved Commission Scope | **Absent** | RD-01: CQ-01…CQ-10 fully answered; AB-01…AB-05 honoured |
| RAP-02 | Review Findings Hidden As Editorial | **Absent** | RD-02: F-1 honestly classified administrative with a recorded discharge route; F-2/F-3 genuinely editorial |
| RAP-03 | Unowned Open Question | **Absent** | The candidate creates no new open question; F12-OQ2 closes here; distributed convergence is routed to DF-A/B/C by name; all neighbouring open items retain recorded ownership |
| RAP-04 | Implicit Successor Contract | **Absent** | RD-06: every successor named, scoped, read-only |
| RAP-05 | Boundary Regression | **Absent** | RD-05: sixteen-ADR boundary record verified against promoted text; no reassignment of any kind |
| RAP-06 | Apparent Family Completion Without Actual Completion | **Absent** | RD-04: completion evidenced record-by-record; F3-OQ10 and F12-OQ2 both genuinely dispositioned |
| RAP-07 | Promotion Despite Known Defect | **Absent** | All findings dispositioned with routes; no known defect is being waved through |

---

## Open Item Assessment

Open items **created** by this candidate: none.

Open items **carried unchanged** (verified in Determination 9's register posture):

- CAND-0144-NQ1 (drift quantitative standards) — Deferred, Unowned, Undischarged; no hidden claim
- F12-OQ1 (perspective-specific confidence) and F12-OQ4 (governance profile templates) — standing, jointly owned
- DA-FC1 (analytics-informed configuration feedback) — Deferred, owned by the ECOS-F Architecture Authority
- F12-FC1…FC6 — trigger-gated future concerns; in particular F12-FC3/F12-FC4 explicitly not discharged by this record
- F11-OQ2 — standing, untouched

Open items **receiving disposition** at ratification: F12-OQ2 (Resolved and Closed); family completion recorded (at the next Register Reconciliation Act per Follow-On F-3).

---

## Promotion Risk Assessment

**LOW.** The principal risks the commission names are all structurally closed in the candidate text (RD-07). Residual exposure is administrative only (F-1 venue labels), has a named discharge route, and cannot alter architectural meaning. Promotion would introduce no register inconsistency: ADR-0139 is the next free identifier, and the candidate's relationship to ADR-0120 is an explicit elaboration lineage rather than a supersession.

---

## Authority Questions (explicit answers)

1. **Is CAND-0121 ready for authority disposition?** **Yes.**
2. **Is ADR-0139 promotion justified?** **Yes** — architectural completeness, review sufficiency, boundary preservation and register consistency all verified.
3. **Can F12-OQ2 be closed?** **Yes** — RESOLVED, effective upon ratification, with the closure recorded at the next register reconciliation act.
4. **Can the relationship family be recorded as complete?** **Yes** — upon ratification of this record, the four-record family (ADR-0118, ADR-0119, ADR-0120, ADR-0139) is complete, with the completion recorded at the next register reconciliation act.
5. **Does anything require re-authoring?** **No.**

---

## Readiness Recommendation

```text
READY

Proceed To Authority Disposition
```

**Rationale.** The candidate is internally complete (every commissioned question answered), externally coherent (all ratified-corpus citations verified against promoted text; boundary-preservation record confirmed), free of unresolved architectural obligations (successors named and read-only; no new open questions; distributed seams explicitly routed), and free of unresolved review findings (three minor findings, all editorial/administrative, all with discharge routes, none blocking). Quality 49/50 Strong ADR with DR-01 PASS and zero anti-pattern instances; promotion risk LOW. Nothing must change to reach READY; F-1/F-2/F-3 may optionally be addressed at promotion as non-substantive edits.

This determination is advisory. Authority remains external: acceptance, ratification and promotion of ADR-0139 are authority acts and are not performed here.

---

## Determination Status

```text
CAND-0121
Relationship Storage Representation
and Aggregates

READINESS DETERMINATION COMPLETE

Path A — quality only
No DECOR Assessment Present

READINESS STATUS: READY
Promotion Target: ADR-0139 (next free corpus identifier)
Recommended Authority Action: Proceed To Authority Disposition
```
